// Story 4.6 part 2: saves the facilitator's sheet on the laptop. As the
// phone's sender: one request at a time per session, and only the newest
// sheet waits, so an older sheet never overwrites a newer one.
import { SHEET_PATH, type PlaytestSheet } from "../record";

export type SaveState =
  | { kind: "idle" }
  | { kind: "saving" }
  | { kind: "saved"; at: Date }
  | { kind: "failed" };

export function createSheetSaver(
  token: string,
  onState: (sessionId: string, state: SaveState) => void,
  fetchImpl: typeof fetch = (...args) => fetch(...args),
) {
  const pending = new Map<string, PlaytestSheet>();
  const inFlight = new Set<string>();

  async function flush(id: string) {
    inFlight.add(id);
    try {
      while (pending.has(id)) {
        const sheet = pending.get(id)!;
        pending.delete(id);
        let ok = false;
        try {
          const response = await fetchImpl(`${SHEET_PATH}?k=${token}&s=${id}`, {
            method: "PUT",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(sheet),
          });
          ok = response.ok;
        } catch {
          ok = false;
        }
        if (!pending.has(id)) {
          onState(
            id,
            ok ? { kind: "saved", at: new Date() } : { kind: "failed" },
          );
        }
      }
    } finally {
      inFlight.delete(id);
    }
  }

  return {
    save(sheet: PlaytestSheet) {
      pending.set(sheet.sessionId, sheet);
      onState(sheet.sessionId, { kind: "saving" });
      if (!inFlight.has(sheet.sessionId)) void flush(sheet.sessionId);
    },
  };
}
