// Browser and Android Back close the topmost sheet, the same as Esc
// (EXPERIENCE → Back navigation, UX-DR2). Opening a sheet pushes one history
// entry; Back pops it and the `popstate` listener closes the sheet. Closing
// from the UI (×, scrim, Esc) calls `history.back()`, so the entry is removed
// and the history never grows. The entry is pushed from the event handler
// that opens the sheet, never from an effect, so StrictMode's double effects
// cannot push twice.
// #73 review (Christian, findings 1 and 2): `history.back()` is async, so its
// `popstate` arrives a few ms later (30 ms on an iPhone). A silent close
// (the screen already closed the sheet, e.g. a confirmed trip) skips
// `onBack` on that popstate, so it cannot move focus; and a sheet opened
// before it arrives pushes its entry only after it, so the late popstate
// cannot close the new sheet.
// Story 2.4: `whenSettled` runs a callback once the pending popstate has
// arrived (at once if none is pending). Another screen that pushes its own
// entry (City day, after "Plan the day" closes the arrival card) waits for
// it; otherwise that late back() would pop the new screen's entry instead.
import { useCallback, useEffect, useRef } from "react";

export interface BackToClose {
  /** Call when the sheet opens. */
  open: () => void;
  /**
   * Call to close from the UI. Returns true when a history entry is being
   * popped (`onBack` then runs on `popstate`, unless `silent`); false when
   * there is none, so the caller closes directly. `silent`: the caller has
   * closed the sheet itself and `onBack` must not run.
   */
  close: (options?: { silent?: boolean }) => boolean;
  /** Runs `callback` after a pending `close()`'s popstate, or at once. */
  whenSettled: (callback: () => void) => void;
}

export function useBackToClose(onBack: () => void): BackToClose {
  const onBackRef = useRef(onBack);
  /** Our entry is on the history stack and not yet being popped. */
  const pushed = useRef(false);
  /** `close()` called `history.back()`; its `popstate` has not arrived yet. */
  const closing = useRef<{ silent: boolean } | null>(null);
  /** `open()` while closing: push once that `popstate` has arrived. */
  const pushLater = useRef(false);
  /** Callbacks waiting for the pending `popstate` (whenSettled). */
  const settled = useRef<(() => void)[]>([]);

  useEffect(() => {
    onBackRef.current = onBack;
  });

  useEffect(() => {
    function onPopState() {
      if (closing.current) {
        const { silent } = closing.current;
        closing.current = null;
        if (pushLater.current) {
          // A new sheet is open; this popstate belongs to the old one.
          pushLater.current = false;
          window.history.pushState({ worldboundSheet: true }, "");
          pushed.current = true;
        } else if (!silent) {
          onBackRef.current();
        }
        const waiting = settled.current;
        settled.current = [];
        for (const callback of waiting) callback();
        return;
      }
      if (!pushed.current) return;
      pushed.current = false;
      onBackRef.current();
    }
    window.addEventListener("popstate", onPopState);
    return () => {
      window.removeEventListener("popstate", onPopState);
      // #65: unmounting with a sheet still open (for example a confirmed trip
      // that ends the journey) would leave the entry behind, and the next
      // Back would seem to do nothing. Pop it; no listener is left to react.
      // Not when close() already popped it: that would go back twice.
      if (pushed.current) {
        pushed.current = false;
        window.history.back();
      }
    };
  }, []);

  const open = useCallback(() => {
    if (pushed.current || pushLater.current) return;
    if (closing.current) {
      pushLater.current = true;
      return;
    }
    window.history.pushState({ worldboundSheet: true }, "");
    pushed.current = true;
  }, []);

  const close = useCallback(({ silent = false } = {}) => {
    if (pushLater.current) {
      // Opened and closed before its entry was pushed: nothing to pop.
      pushLater.current = false;
      return false;
    }
    if (!pushed.current) return false;
    pushed.current = false;
    closing.current = { silent };
    window.history.back();
    return true;
  }, []);

  const whenSettled = useCallback((callback: () => void) => {
    if (closing.current) settled.current.push(callback);
    else callback();
  }, []);

  return { open, close, whenSettled };
}
