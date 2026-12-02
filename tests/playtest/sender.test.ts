// Story 4.6 (AC 10, review findings P1 and P2): the sender with a fake fetch.
// Sends are serialised and only the newest record waits, so an older record
// never reaches the laptop after a newer one; "sent" names the record the
// laptop confirmed.
import { describe, expect, it, vi } from "vitest";
import type { PlaytestRecord } from "../../src/playtest/record";
import { createSender, tokenFromLocation } from "../../src/playtest/sender";

const TOKEN = "00112233445566778899aabbccddeeff";

const record = (reloads: number): PlaytestRecord => ({
  version: 1,
  sessionId: "0123456789abcdef0123456789abcdef",
  player: "P1",
  device: "own",
  phone: "iPhone",
  browser: "Safari",
  commit: "abc1234",
  startedAt: "2026-12-03T10:00:00.000Z",
  reloads,
  events: [],
});

/** A fetch whose replies the test releases one by one. */
function heldFetch() {
  const bodies: string[] = [];
  const replies: ((ok: boolean) => void)[] = [];
  const fetchImpl = vi.fn(
    (_url: string | URL | Request, init?: RequestInit) =>
      new Promise<Response>((resolve) => {
        bodies.push(String(init?.body));
        replies.push((ok) =>
          resolve(new Response(null, { status: ok ? 204 : 500 })),
        );
      }),
  );
  return { fetchImpl, bodies, replies };
}

/** Lets the sender's awaits run. */
const settle = () => new Promise((resolve) => setTimeout(resolve, 0));

describe("Story 4.6 sender", () => {
  it("tokenFromLocation accepts only the laptop's hex token", () => {
    expect(tokenFromLocation(`?k=${TOKEN}`)).toBe(TOKEN);
    expect(tokenFromLocation("")).toBeNull();
    expect(tokenFromLocation("?k=abc")).toBeNull();
    expect(tokenFromLocation(`?k=${TOKEN.toUpperCase()}`)).toBeNull();
    expect(tokenFromLocation("?k=not-hex-not-hex-not-hex")).toBeNull();
  });

  it("without a token nothing is sent and the probe says no", async () => {
    const fetchImpl = vi.fn();
    const sender = createSender(null, fetchImpl);
    sender.send(record(0));
    expect(await sender.probe()).toBe(false);
    expect(fetchImpl).not.toHaveBeenCalled();
    expect(sender.state()).toEqual({ kind: "noToken" });
  });

  it("one request at a time; only the newest waiting record is sent next", async () => {
    const { fetchImpl, bodies, replies } = heldFetch();
    const sender = createSender(TOKEN, fetchImpl);
    const [first, second, third] = [record(0), record(1), record(2)];
    sender.send(first);
    sender.send(second);
    sender.send(third);
    expect(fetchImpl).toHaveBeenCalledTimes(1);
    expect(sender.state()).toEqual({ kind: "sending" });

    replies[0]!(true);
    await settle();
    // The first is confirmed, but a newer one is on its way: still sending.
    expect(sender.state()).toEqual({ kind: "sending" });
    expect(fetchImpl).toHaveBeenCalledTimes(2);
    expect(JSON.parse(bodies[1]!).reloads).toBe(2);

    replies[1]!(true);
    await settle();
    expect(fetchImpl).toHaveBeenCalledTimes(2);
    const state = sender.state();
    expect(state.kind).toBe("sent");
    expect(state.kind === "sent" && state.record).toBe(third);
    expect(fetchImpl.mock.calls[0]![0]).toBe(`/__playtest/record?k=${TOKEN}`);
    expect(fetchImpl.mock.calls[0]![1]).toMatchObject({
      method: "PUT",
      keepalive: true,
    });
  });

  it("failed after a refused or lost request, sent again after a later success", async () => {
    const { fetchImpl, replies } = heldFetch();
    const sender = createSender(TOKEN, fetchImpl);
    sender.send(record(0));
    replies[0]!(false);
    await settle();
    expect(sender.state()).toEqual({ kind: "failed" });

    const lost = createSender(
      TOKEN,
      vi.fn(() => Promise.reject(new Error("offline"))),
    );
    lost.send(record(0));
    await settle();
    expect(lost.state()).toEqual({ kind: "failed" });

    const next = record(1);
    sender.send(next);
    replies[1]!(true);
    await settle();
    const state = sender.state();
    expect(state.kind === "sent" && state.record).toBe(next);
  });

  it("tells listeners about every change", async () => {
    const { fetchImpl, replies } = heldFetch();
    const sender = createSender(TOKEN, fetchImpl);
    const listener = vi.fn();
    const stop = sender.subscribe(listener);
    sender.send(record(0));
    replies[0]!(true);
    await settle();
    expect(listener).toHaveBeenCalledTimes(2); // sending, sent
    stop();
    sender.send(record(1));
    expect(listener).toHaveBeenCalledTimes(2);
  });
});
