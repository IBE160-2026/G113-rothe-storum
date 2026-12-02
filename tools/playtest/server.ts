// Story 4.6: receives playtest records on the facilitator's laptop (spec-4-6
// → Sending the record to the laptop). A Vite plugin that is loaded only by
// `vite preview --mode playtest` (vite.config.ts). It adds one write-only
// endpoint to the preview server that already serves the game; nothing is
// sent to the internet (NFR-3, NFR-9).
// Guards, since the endpoint is reachable from the local network:
// - a random token, printed with the address; requests without it get 403;
// - a body over 64 kB gets 413; a body that is not a valid record gets 400;
// - the file name is built from the validated session id, never from the
//   request; the record endpoint has no listing and no read.
//
// Part 2 (spec-4-6-digital-playtest): the facilitator's observation sheet.
// `GET /__playtest/sheet` (the page), `GET /__playtest/sessions` (records and
// sheets as JSON) and `PUT /__playtest/sheet?s=<sessionId>` answer only the
// laptop itself (a loopback address) with the token; everything else gets
// 403, and so does `/sheet.html`. The page's JS bundle under `/assets/` is
// public: it holds no data.
import { randomBytes, timingSafeEqual } from "node:crypto";
import {
  mkdir,
  readdir,
  readFile,
  rename,
  stat,
  writeFile,
} from "node:fs/promises";
import type { IncomingMessage, ServerResponse } from "node:http";
import { homedir } from "node:os";
import { join, resolve } from "node:path";
import type { Plugin } from "vite";
import {
  MAX_RECORD_BYTES,
  MAX_SHEET_BYTES,
  parseRecord,
  parseSheet,
  RECORD_PATH,
  SESSIONS_PATH,
  SHEET_PATH,
  sessionIdSchema,
  TOKEN_PATTERN,
  type PlaytestRecord,
  type PlaytestSheet,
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
 * The request's URL. Leading slashes are collapsed first: `//sheet.html`
 * would otherwise parse as host `sheet.html` with path `/`, and skip the
 * guards (review finding).
 */
function requestUrl(raw: string | undefined): URL {
  return new URL((raw ?? "/").replace(/^\/{2,}/, "/"), "http://localhost");
}

/** Write then rename, so a crash never leaves half a file. A random temp
 * name, so two requests for the same file never share one. */
async function writeAtomic(file: string, data: unknown): Promise<void> {
  const temp = `${file}.${randomBytes(6).toString("hex")}.tmp`;
  await writeFile(temp, JSON.stringify(data, null, 2) + "\n");
  await rename(temp, file);
}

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
    const url = requestUrl(req.url);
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
      await writeAtomic(join(dir, `${record.sessionId}.json`), record);
    } catch {
      return reply(500);
    }
    return reply(204);
  };
}

/** The laptop itself: IPv4 and IPv6 loopback, also IPv4-mapped. */
export function isLoopback(address: string | undefined): boolean {
  return (
    address === "127.0.0.1" ||
    address === "::1" ||
    address === "::ffff:127.0.0.1"
  );
}

/** Every record and sheet in `dir`, for the sheet page. Invalid files are skipped. */
export async function readSessions(dir: string): Promise<{
  sessions: { record: PlaytestRecord; sheet: PlaytestSheet | null }[];
}> {
  let files: string[];
  try {
    files = await readdir(dir);
  } catch {
    return { sessions: [] };
  }
  const read = async (file: string) => {
    try {
      return JSON.parse(await readFile(join(dir, file), "utf8")) as unknown;
    } catch {
      return null;
    }
  };
  const sessions = [];
  for (const file of files) {
    if (!file.endsWith(".json") || file.endsWith(".sheet.json")) continue;
    const record = parseRecord(await read(file));
    if (!record) continue;
    const sheet = files.includes(`${record.sessionId}.sheet.json`)
      ? parseSheet(await read(`${record.sessionId}.sheet.json`))
      : null;
    sessions.push({
      record,
      sheet: sheet && sheet.sessionId === record.sessionId ? sheet : null,
    });
  }
  sessions.sort((a, b) => b.record.startedAt.localeCompare(a.record.startedAt));
  return { sessions };
}

/** The sheet page's paths, and the built page file itself. */
const SHEET_PAGE_PATHS = new Set(["/sheet.html", "/sheet", "/sheet/"]);

/**
 * The sheet routes as Connect middleware (part 2). Only the laptop itself
 * (loopback) with the token gets an answer; the phone and the rest of the
 * network get 403. `page` is the built `sheet.html`.
 */
export function createSheetMiddleware({
  dir,
  token,
  page,
}: {
  dir: string;
  token: string;
  page: string;
}) {
  return async (req: IncomingMessage, res: ServerResponse, next: Next) => {
    const url = requestUrl(req.url);
    // Decoded and in lower case, so `/SHEET.HTML` or `/sheet%2Ehtml` is
    // blocked as well (the laptop's file system ignores case).
    let path: string;
    try {
      path = decodeURIComponent(url.pathname).toLowerCase();
    } catch {
      path = url.pathname.toLowerCase();
    }
    const isPage = path === SHEET_PATH || SHEET_PAGE_PATHS.has(path);
    if (!isPage && path !== SESSIONS_PATH) return next();

    const reply = (status: number, body?: string, type?: string) => {
      res.statusCode = status;
      res.setHeader("Cache-Control", "no-store");
      if (type) res.setHeader("Content-Type", type);
      res.end(body);
    };

    if (
      !isLoopback(req.socket?.remoteAddress) ||
      !sameToken(url.searchParams.get("k"), token)
    ) {
      return reply(403);
    }
    // The built file is served only through SHEET_PATH.
    if (SHEET_PAGE_PATHS.has(path)) return reply(404);

    if (path === SESSIONS_PATH) {
      if (req.method !== "GET") return reply(405);
      return reply(
        200,
        JSON.stringify(await readSessions(dir)),
        "application/json; charset=utf-8",
      );
    }

    // SHEET_PATH: GET is the page, PUT saves a sheet.
    if (req.method === "GET") {
      try {
        return reply(
          200,
          await readFile(page, "utf8"),
          "text/html; charset=utf-8",
        );
      } catch {
        return reply(404);
      }
    }
    if (req.method !== "PUT") return reply(405);

    const id = sessionIdSchema.safeParse(url.searchParams.get("s"));
    if (!id.success) return reply(400);
    let body: string;
    try {
      body = await readBody(req, MAX_SHEET_BYTES);
    } catch (error) {
      return reply(error instanceof TooLarge ? 413 : 400);
    }
    let sheet;
    try {
      sheet = parseSheet(JSON.parse(body));
    } catch {
      sheet = null;
    }
    if (!sheet || sheet.sessionId !== id.data) return reply(400);
    try {
      await stat(join(dir, `${id.data}.json`));
    } catch {
      return reply(404);
    }
    try {
      await writeAtomic(join(dir, `${id.data}.sheet.json`), sheet);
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
      const page = resolve(
        server.config.root,
        server.config.build.outDir,
        "sheet.html",
      );
      server.middlewares.use(createSheetMiddleware({ dir, token, page }));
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
          const port = server.config.preview.port ?? 4174;
          console.log(
            `  Observation sheet (this laptop only): http://localhost:${port}${SHEET_PATH}?k=${token}`,
          );
          console.log(`  Records are saved in ${dir}\n`);
        }, 50);
      });
    },
  };
}
