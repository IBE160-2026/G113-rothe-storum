// Story 4.6: receives playtest records on the facilitator's laptop (spec-4-6
// → Sending the record to the laptop). A Vite plugin that is loaded only by
// `vite preview --mode playtest` (vite.config.ts). It adds one write-only
// endpoint to the preview server that already serves the game; nothing is
// sent to the internet (NFR-3, NFR-9).
// Guards, since the endpoint is reachable from the local network:
// - a random token, printed with the address; requests without it get 403;
// - a body over 64 kB gets 413; a body that is not a valid record gets 400;
// - the file name is built from the validated session id, never from the
//   request; there is no listing and no read.
import { randomBytes, timingSafeEqual } from "node:crypto";
import { mkdir, rename, writeFile } from "node:fs/promises";
import type { IncomingMessage, ServerResponse } from "node:http";
import { homedir } from "node:os";
import { join } from "node:path";
import type { Plugin } from "vite";
import {
  MAX_RECORD_BYTES,
  parseRecord,
  RECORD_PATH,
  TOKEN_PATTERN,
} from "../../src/playtest/record.ts";

/** Where records land: outside the repo, so they cannot be committed. */
export function defaultRecordDir(): string {
  return (
    process.env.PLAYTEST_DIR ??
    join(homedir(), "Documents", "Worldbound-playtest", "records")
  );
}

function sameToken(given: string | null, token: string): boolean {
  if (given === null) return false;
  const a = Buffer.from(given);
  const b = Buffer.from(token);
  return a.length === b.length && timingSafeEqual(a, b);
}

class TooLarge extends Error {}

function readBody(req: IncomingMessage, limit: number): Promise<string> {
  return new Promise((resolve, reject) => {
    const declared = Number(req.headers["content-length"] ?? 0);
    if (declared > limit) {
      reject(new TooLarge());
      req.resume();
      return;
    }
    const chunks: Buffer[] = [];
    let size = 0;
    req.on("data", (chunk: Buffer) => {
      size += chunk.length;
      if (size > limit) {
        reject(new TooLarge());
        req.resume();
        return;
      }
      chunks.push(chunk);
    });
    req.on("end", () => resolve(Buffer.concat(chunks).toString("utf8")));
    req.on("error", reject);
  });
}

type Next = (error?: unknown) => void;

/**
 * The endpoint as Connect middleware. Exported for the Vitest tests, which
 * call it with fake requests (spec-4-6 → Tests).
 */
export function createRecordMiddleware({
  dir,
  token,
}: {
  dir: string;
  token: string;
}) {
  return async (req: IncomingMessage, res: ServerResponse, next: Next) => {
    const url = new URL(req.url ?? "/", "http://localhost");
    if (url.pathname !== RECORD_PATH) return next();

    const reply = (status: number) => {
      res.statusCode = status;
      res.setHeader("Cache-Control", "no-store");
      res.end();
    };

    if (!sameToken(url.searchParams.get("k"), token)) return reply(403);
    if (req.method === "HEAD") return reply(204);
    if (req.method !== "PUT") return reply(405);

    let body: string;
    try {
      body = await readBody(req, MAX_RECORD_BYTES);
    } catch (error) {
      return reply(error instanceof TooLarge ? 413 : 400);
    }

    let record;
    try {
      record = parseRecord(JSON.parse(body));
    } catch {
      record = null;
    }
    if (!record) return reply(400);

    try {
      await mkdir(dir, { recursive: true });
      const file = join(dir, `${record.sessionId}.json`);
      // Write then rename, so a crash never leaves half a record. A random
      // temp name, so two requests for the same session never share one.
      const temp = `${file}.${randomBytes(6).toString("hex")}.tmp`;
      await writeFile(temp, JSON.stringify(record, null, 2) + "\n");
      await rename(temp, file);
    } catch {
      return reply(500);
    }
    return reply(204);
  };
}

/** The token printed with the address; PLAYTEST_TOKEN fixes it for tests. */
export function newToken(): string {
  const fixed = process.env.PLAYTEST_TOKEN;
  if (fixed === undefined) return randomBytes(16).toString("hex");
  // The phone accepts only this format and would silently never send.
  if (!TOKEN_PATTERN.test(fixed)) {
    throw new Error("PLAYTEST_TOKEN must be 16–128 lowercase hex characters");
  }
  return fixed;
}

/** The Vite plugin: active in `vite preview` only. */
export function playtestPreview(): Plugin {
  return {
    name: "worldbound-playtest-preview",
    apply: "serve",
    configurePreviewServer(server) {
      const token = newToken();
      const dir = defaultRecordDir();
      server.middlewares.use(createRecordMiddleware({ dir, token }));
      server.httpServer?.once("listening", () => {
        // After Vite has printed its own addresses.
        setTimeout(() => {
          const urls = server.resolvedUrls?.network ?? [];
          const local = server.resolvedUrls?.local ?? [];
          console.log("\n  Playtest: open this address on the phone:");
          for (const u of urls.length ? urls : local) {
            console.log(`    ${u}?k=${token}`);
          }
          console.log(`  Records are saved in ${dir}\n`);
        }, 50);
      });
    },
  };
}
