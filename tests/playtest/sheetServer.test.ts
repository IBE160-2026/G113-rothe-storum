// Story 4.6 part 2 (spec-4-6-digital-playtest): the sheet routes on the
// laptop with fake requests. Only the laptop itself (loopback) with the token
// gets an answer; the phone and the rest of the network get 403. The sheet is
// checked with its schema and size limit, needs an existing record, and is
// written atomically next to it.
import { mkdtemp, readdir, readFile, rm, writeFile } from "node:fs/promises";
import type { IncomingMessage, ServerResponse } from "node:http";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { Readable } from "node:stream";
import { afterEach, beforeEach, describe, expect, it } from "vitest";
import {
  createRecordMiddleware,
  createSheetMiddleware,
  isLoopback,
} from "../../tools/playtest/server.ts";

const TOKEN = "00112233445566778899aabbccddeeff";
const ID = "0123456789abcdef0123456789abcdef";
const RECORD = {
  version: 1,
  sessionId: ID,
  player: "P3",
  device: "own",
  phone: "iPhone",
  browser: "Safari",
  commit: "abc1234",
  startedAt: "2026-12-03T10:00:00.000Z",
  reloads: 0,
  events: [],
};
const SHEET = {
  version: 1,
  sessionId: ID,
  updatedAt: "2026-12-03T10:10:00.000Z",
  help: "none",
};
const PAGE = "<!doctype html><title>Playtest sheet</title>";

let dir: string;
let page: string;
beforeEach(async () => {
  dir = await mkdtemp(join(tmpdir(), "wb-sheet-"));
  page = join(await mkdtemp(join(tmpdir(), "wb-sheet-page-")), "sheet.html");
  await writeFile(page, PAGE);
});
afterEach(async () => {
  await rm(dir, { recursive: true, force: true });
});

const LAPTOP = "127.0.0.1";
const PHONE = "192.168.1.23";

async function call(
  method: string,
  url: string,
  { body, from = LAPTOP }: { body?: string; from?: string } = {},
): Promise<{ status: number; next: boolean; text: string }> {
  const req = Readable.from(
    body === undefined ? [] : [Buffer.from(body)],
  ) as Readable & Partial<IncomingMessage>;
  req.method = method;
  req.url = url;
  req.headers =
    body === undefined
      ? {}
      : { "content-length": String(Buffer.byteLength(body)) };
  Object.assign(req, { socket: { remoteAddress: from } });
  let status = 0;
  let text = "";
  const res = {
    statusCode: 200,
    setHeader() {},
    end(chunk?: string) {
      status = res.statusCode;
      text = chunk ?? "";
    },
  } as unknown as ServerResponse;
  let next = false;
  await createSheetMiddleware({ dir, token: TOKEN, page })(
    req as IncomingMessage,
    res,
    () => {
      next = true;
    },
  );
  return { status, next, text };
}

const k = `k=${TOKEN}`;

async function writeRecord() {
  await writeFile(join(dir, `${ID}.json`), JSON.stringify(RECORD));
}

describe("Story 4.6 part 2 sheet routes", () => {
  it("knows the laptop's own addresses", () => {
    expect(isLoopback("127.0.0.1")).toBe(true);
    expect(isLoopback("::1")).toBe(true);
    expect(isLoopback("::ffff:127.0.0.1")).toBe(true);
    expect(isLoopback("192.168.1.23")).toBe(false);
    expect(isLoopback("::ffff:192.168.1.23")).toBe(false);
    expect(isLoopback(undefined)).toBe(false);
  });

  it("passes the game's own paths on", async () => {
    expect((await call("GET", "/")).next).toBe(true);
    expect((await call("GET", "/assets/sheet-abc.js")).next).toBe(true);
    expect((await call("PUT", `/__playtest/record?${k}`)).next).toBe(true);
  });

  it("serves the page and the sessions to the laptop with the token", async () => {
    const pageReply = await call("GET", `/__playtest/sheet?${k}`);
    expect(pageReply.status).toBe(200);
    expect(pageReply.text).toBe(PAGE);
    await writeRecord();
    await writeFile(join(dir, `${ID}.sheet.json`), JSON.stringify(SHEET));
    // An invalid file is skipped, not served.
    await writeFile(join(dir, "ffffffffffffffffffffffffffffffff.json"), "{}");
    const sessions = await call("GET", `/__playtest/sessions?${k}`);
    expect(sessions.status).toBe(200);
    expect(JSON.parse(sessions.text)).toEqual({
      sessions: [{ record: RECORD, sheet: SHEET }],
    });
  });

  it("403 from the phone (another address), or without the right token", async () => {
    await writeRecord();
    for (const path of [
      `/__playtest/sheet?${k}`,
      `/__playtest/sessions?${k}`,
      `/sheet.html?${k}`,
      `/SHEET.HTML`,
      `/sheet%2Ehtml`,
      `/sheet`,
      `//sheet.html`,
      `///__playtest/sessions?${k}`,
    ]) {
      expect((await call("GET", path, { from: PHONE })).status, path).toBe(403);
    }
    expect(
      (
        await call("PUT", `/__playtest/sheet?${k}&s=${ID}`, {
          body: JSON.stringify(SHEET),
          from: PHONE,
        })
      ).status,
    ).toBe(403);
    expect((await call("GET", "/__playtest/sessions")).status).toBe(403);
    expect(
      (await call("GET", `/__playtest/sheet?k=${"ff".repeat(16)}`)).status,
    ).toBe(403);
    // The built file itself is never served directly, even to the laptop.
    expect((await call("GET", `/sheet.html?${k}`)).status).toBe(404);
    expect(await readdir(dir)).toEqual([`${ID}.json`]);
  });

  it("PUT writes <sessionId>.sheet.json, and overwrites it", async () => {
    await writeRecord();
    const url = `/__playtest/sheet?${k}&s=${ID}`;
    expect(
      (await call("PUT", url, { body: JSON.stringify(SHEET) })).status,
    ).toBe(204);
    const next = { ...SHEET, help: "given" };
    expect(
      (await call("PUT", url, { body: JSON.stringify(next) })).status,
    ).toBe(204);
    expect((await readdir(dir)).sort()).toEqual([
      `${ID}.json`,
      `${ID}.sheet.json`,
    ]);
    expect(
      JSON.parse(await readFile(join(dir, `${ID}.sheet.json`), "utf8")),
    ).toEqual(next);
  });

  it("PUT: 404 without the record, 400 for a bad sheet or id, 413 when too large", async () => {
    const url = `/__playtest/sheet?${k}&s=${ID}`;
    expect(
      (await call("PUT", url, { body: JSON.stringify(SHEET) })).status,
    ).toBe(404);
    await writeRecord();
    expect(
      (
        await call("PUT", url, {
          body: JSON.stringify({ ...SHEET, name: "x" }),
        })
      ).status,
    ).toBe(400);
    expect((await call("PUT", url, { body: "not json" })).status).toBe(400);
    // The id in the address must be the sheet's.
    const other = "f".repeat(32);
    expect(
      (
        await call("PUT", `/__playtest/sheet?${k}&s=${other}`, {
          body: JSON.stringify(SHEET),
        })
      ).status,
    ).toBe(400);
    expect(
      (
        await call("PUT", `/__playtest/sheet?${k}&s=../../etc`, {
          body: JSON.stringify(SHEET),
        })
      ).status,
    ).toBe(400);
    expect(
      (await call("PUT", url, { body: "x".repeat(40 * 1024) })).status,
    ).toBe(413);
    expect(await readdir(dir)).toEqual([`${ID}.json`]);
  });

  it("the record endpoint is unchanged next to it: write-only", async () => {
    // A normal preview has neither middleware (AC 12, AC 16 → 404, e2e).
    let status = 0;
    const req = Readable.from([]) as Readable & Partial<IncomingMessage>;
    req.method = "GET";
    req.url = `/__playtest/record?${k}`;
    req.headers = {};
    const res = {
      statusCode: 200,
      setHeader() {},
      end() {
        status = res.statusCode;
      },
    } as unknown as ServerResponse;
    await createRecordMiddleware({ dir, token: TOKEN })(
      req as IncomingMessage,
      res,
      () => {},
    );
    expect(status).toBe(405);
  });
});
