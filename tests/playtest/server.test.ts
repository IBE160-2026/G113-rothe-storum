// Story 4.6 (AC 10, AC 12, spec-4-6 → Tests): the laptop endpoint with fake
// requests: the token, the size limit, the schema, the file name from the
// session id, and overwriting the same session's file.
import { mkdtemp, readdir, readFile, rm } from "node:fs/promises";
import type { IncomingMessage, ServerResponse } from "node:http";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { Readable } from "node:stream";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import {
  createRecordMiddleware,
  newToken,
} from "../../tools/playtest/server.ts";

const TOKEN = "00112233445566778899aabbccddeeff";
const RECORD = {
  version: 1,
  sessionId: "0123456789abcdef0123456789abcdef",
  player: "P3",
  device: "own",
  phone: "iPhone",
  browser: "Safari",
  commit: "abc1234",
  startedAt: "2026-12-03T10:00:00.000Z",
  reloads: 0,
  events: [],
};

let dir: string;
beforeEach(async () => {
  dir = await mkdtemp(join(tmpdir(), "wb-playtest-"));
});
afterEach(async () => {
  await rm(dir, { recursive: true, force: true });
});

async function call(
  method: string,
  url: string,
  body?: string,
  { declareLength = true } = {},
): Promise<{ status: number; next: boolean }> {
  const req = Readable.from(
    body === undefined ? [] : [Buffer.from(body)],
  ) as Readable & Partial<IncomingMessage>;
  req.method = method;
  req.url = url;
  req.headers =
    body === undefined || !declareLength
      ? {}
      : { "content-length": String(Buffer.byteLength(body)) };
  let status = 0;
  const res = {
    statusCode: 200,
    setHeader() {},
    end() {
      status = res.statusCode;
    },
  } as unknown as ServerResponse;
  let next = false;
  await createRecordMiddleware({ dir, token: TOKEN })(
    req as IncomingMessage,
    res,
    () => {
      next = true;
    },
  );
  return { status, next };
}

const url = (token = TOKEN) => `/__playtest/record?k=${token}`;

describe("Story 4.6 laptop endpoint", () => {
  it("passes other paths on to the preview server", async () => {
    expect((await call("GET", "/index.html")).next).toBe(true);
  });

  it("403 without the token or with a wrong one", async () => {
    expect((await call("PUT", "/__playtest/record", "{}")).status).toBe(403);
    expect((await call("PUT", url("ff".repeat(16)), "{}")).status).toBe(403);
    expect((await call("HEAD", "/__playtest/record")).status).toBe(403);
  });

  it("HEAD with the token says the laptop is reachable; GET reads nothing", async () => {
    expect((await call("HEAD", url())).status).toBe(204);
    expect((await call("GET", url())).status).toBe(405);
  });

  it("413 for a body over 64 kB, 400 for an invalid record", async () => {
    expect((await call("PUT", url(), "x".repeat(65 * 1024))).status).toBe(413);
    expect((await call("PUT", url(), "not json")).status).toBe(400);
    expect(
      (await call("PUT", url(), JSON.stringify({ ...RECORD, player: "P9" })))
        .status,
    ).toBe(400);
    // A path in the session id is refused by the schema.
    expect(
      (
        await call(
          "PUT",
          url(),
          JSON.stringify({ ...RECORD, sessionId: "../../etc/passwd" }),
        )
      ).status,
    ).toBe(400);
    expect(await readdir(dir)).toEqual([]);
  });

  it("writes <sessionId>.json and overwrites it with the next send", async () => {
    expect((await call("PUT", url(), JSON.stringify(RECORD))).status).toBe(204);
    const next = { ...RECORD, reloads: 1 };
    expect((await call("PUT", url(), JSON.stringify(next))).status).toBe(204);
    expect(await readdir(dir)).toEqual([`${RECORD.sessionId}.json`]);
    const saved = JSON.parse(
      await readFile(join(dir, `${RECORD.sessionId}.json`), "utf8"),
    );
    expect(saved).toEqual(next);
  });

  it("413 also for a large body that does not declare its length (P14)", async () => {
    const big = JSON.stringify({ ...RECORD, commit: "a".repeat(70_000) });
    expect(
      (await call("PUT", url(), big, { declareLength: false })).status,
    ).toBe(413);
    expect(await readdir(dir)).toEqual([]);
  });

  it("two sends for one session at the same time both succeed (P3)", async () => {
    const results = await Promise.all(
      [0, 1, 2, 3].map((reloads) =>
        call("PUT", url(), JSON.stringify({ ...RECORD, reloads })),
      ),
    );
    expect(results.map((r) => r.status)).toEqual([204, 204, 204, 204]);
    // No temp file is left behind.
    expect(await readdir(dir)).toEqual([`${RECORD.sessionId}.json`]);
  });
});

describe("Story 4.6 token (P5)", () => {
  afterEach(() => {
    vi.unstubAllEnvs();
  });

  it("is random hex by default, as the phone expects", () => {
    expect(newToken()).toMatch(/^[0-9a-f]{32}$/);
    expect(newToken()).not.toBe(newToken());
  });

  it("refuses a PLAYTEST_TOKEN the phone would ignore", () => {
    vi.stubEnv("PLAYTEST_TOKEN", "not-hex-at-all-here");
    expect(() => newToken()).toThrow(/PLAYTEST_TOKEN/);
    vi.stubEnv("PLAYTEST_TOKEN", TOKEN);
    expect(newToken()).toBe(TOKEN);
  });
});
