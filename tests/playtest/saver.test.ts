// Story 4.6 part 2 (spec-4-6-digital-playtest): the laptop sheet's saver
// with a fake fetch. One PUT at a time per session, and only the newest sheet
// waits, so an older sheet never overwrites a newer one on disk.
import { describe, expect, it, vi } from "vitest";
import type { PlaytestSheet } from "../../src/playtest/record";
import {
  createSheetSaver,
  type SaveState,
} from "../../src/playtest/sheet/saver";

const TOKEN = "00112233445566778899aabbccddeeff";
const ID = "0123456789abcdef0123456789abcdef";

const sheet = (help: "none" | "given" | undefined): PlaytestSheet => ({
  version: 1,
  sessionId: ID,
  updatedAt: "2026-12-03T10:10:00.000Z",
  ...(help ? { help } : {}),
});

/** A fetch whose replies the test releases one by one. */
function heldFetch() {
  const calls: { url: string; body: string }[] = [];
  const replies: ((ok: boolean) => void)[] = [];
  const fetchImpl = vi.fn(
    (url: string | URL | Request, init?: RequestInit) =>
      new Promise<Response>((resolve) => {
        calls.push({ url: String(url), body: String(init?.body) });
        replies.push((ok) =>
          resolve(new Response(null, { status: ok ? 204 : 500 })),
        );
      }),
  );
  return { fetchImpl, calls, replies };
}

const settle = () => new Promise((resolve) => setTimeout(resolve, 0));

describe("Story 4.6 part 2 sheet saver", () => {
  it("A, B and C while A is in flight: two PUTs, A then C; B is never sent", async () => {
    const { fetchImpl, calls, replies } = heldFetch();
    const states: SaveState["kind"][] = [];
    const saver = createSheetSaver(
      TOKEN,
      (_, state) => states.push(state.kind),
      fetchImpl as unknown as typeof fetch,
    );
    const [a, b, c] = [sheet(undefined), sheet("given"), sheet("none")];
    saver.save(a);
    saver.save(b);
    saver.save(c);
    await settle();
    expect(calls).toHaveLength(1);
    expect(calls[0].url).toBe(`/__playtest/sheet?k=${TOKEN}&s=${ID}`);
    expect(JSON.parse(calls[0].body)).toEqual(a);

    replies[0](true);
    await settle();
    expect(calls).toHaveLength(2);
    expect(JSON.parse(calls[1].body)).toEqual(c);
    // A's reply did not say "saved": a newer sheet was waiting.
    expect(states).not.toContain("saved");

    replies[1](true);
    await settle();
    expect(calls).toHaveLength(2);
    expect(calls.map((x) => JSON.parse(x.body))).not.toContainEqual(b);
    expect(states.at(-1)).toBe("saved");
  });

  it("the state is failed when the last PUT fails, or the laptop is gone", async () => {
    const { fetchImpl, replies } = heldFetch();
    let last: SaveState = { kind: "idle" };
    const saver = createSheetSaver(
      TOKEN,
      (_, state) => (last = state),
      fetchImpl as unknown as typeof fetch,
    );
    saver.save(sheet("none"));
    await settle();
    expect(last.kind).toBe("saving");
    replies[0](false);
    await settle();
    expect(last.kind).toBe("failed");

    const offline = createSheetSaver(TOKEN, (_, state) => (last = state), (() =>
      Promise.reject(new Error("offline"))) as typeof fetch);
    offline.save(sheet("given"));
    await settle();
    expect(last.kind).toBe("failed");
  });
});
