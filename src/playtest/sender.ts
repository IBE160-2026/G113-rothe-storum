// Story 4.6: sends the whole record to the facilitator's laptop (spec-4-6 →
// Sending the record to the laptop). The playtest preview server receives it
// at RECORD_PATH; nothing is sent anywhere else. After every event the whole
// record is sent, so a lost request is repaired by the next one. Sends are
// serialised: only the newest record waits while one is in flight, so an
// older record never overwrites a newer one on the laptop.
import { RECORD_PATH, type PlaytestRecord } from "./record";

export type SendState =
  /** No token in the address: the page was not opened from the laptop's link. */
  | { kind: "noToken" }
  | { kind: "idle" }
  | { kind: "sent"; at: Date }
  | { kind: "failed" };

export interface Sender {
  send(record: PlaytestRecord): void;
  /** HEAD request: is the laptop reachable with this token? */
  probe(): Promise<boolean>;
  state(): SendState;
  subscribe(listener: () => void): () => void;
}

/** The token `k` from the address the laptop printed (read on every load). */
export function tokenFromLocation(search: string): string | null {
  const k = new URLSearchParams(search).get("k");
  return k && /^[0-9a-f]{16,128}$/.test(k) ? k : null;
}

export function createSender(
  token: string | null,
  fetchImpl: typeof fetch = (...args) => fetch(...args),
): Sender {
  let current: SendState = token ? { kind: "idle" } : { kind: "noToken" };
  let inFlight = false;
  let pending: PlaytestRecord | null = null;
  const listeners = new Set<() => void>();
  const url = token ? `${RECORD_PATH}?k=${token}` : "";

  const set = (next: SendState) => {
    current = next;
    for (const listener of listeners) listener();
  };

  async function flush() {
    while (pending !== null) {
      const record = pending;
      pending = null;
      inFlight = true;
      try {
        const response = await fetchImpl(url, {
          method: "PUT",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(record),
          keepalive: true,
        });
        set(
          response.ok ? { kind: "sent", at: new Date() } : { kind: "failed" },
        );
      } catch {
        set({ kind: "failed" });
      } finally {
        inFlight = false;
      }
    }
  }

  return {
    send(record) {
      if (!token) return;
      pending = record;
      if (!inFlight) void flush();
    },
    async probe() {
      if (!token) return false;
      try {
        const response = await fetchImpl(url, { method: "HEAD" });
        return response.ok;
      } catch {
        return false;
      }
    },
    state: () => current,
    subscribe(listener) {
      listeners.add(listener);
      return () => listeners.delete(listener);
    },
  };
}
