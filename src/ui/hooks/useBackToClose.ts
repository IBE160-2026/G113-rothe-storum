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
// Story 2.4 (#91, found by the keyboard e2e test of Story 4.2): a popstate
// reaches every instance, so closing a Polaroid sheet on Day complete also
// counted as Back for the City day flow and left for the Map. Each popstate
// now belongs to exactly one instance: the oldest pending close() (it caused
// the popstate), or else the instance whose entry is on top (a real Back).
// A push waits while any close() is pending, in any instance, so a late
// popstate cannot pop a newer entry.
import { useCallback, useEffect, useRef, useState } from "react";

/** Instances with an entry on the history stack, oldest first. */
const stack: symbol[] = [];
/** Instances whose back() has not popped yet, in call order. */
const pending: symbol[] = [];
/** The instance each popstate belongs to, decided once per event. */
const owners = new WeakMap<Event, symbol | null>();

function ownerOf(event: Event): symbol | null {
  if (!owners.has(event)) {
    owners.set(event, pending.shift() ?? stack.at(-1) ?? null);
  }
  return owners.get(event) ?? null;
}

// #100: every popstate settles its owner, even when no instance is mounted to
// hear it. The playtest Export unmounts the game right after "New journey"
// closed the journey guard; without this its id stayed in `pending`, and every
// later open() waited for a popstate that never came. Registered once, before
// any instance's listener; ownerOf() decides once per event, so the instances
// see the same owner.
if (typeof window !== "undefined") {
  window.addEventListener("popstate", (event) => {
    ownerOf(event);
  });
}

function remove(list: symbol[], id: symbol) {
  const i = list.lastIndexOf(id);
  if (i >= 0) list.splice(i, 1);
}

/** Tests only: forget entries whose popstate a stubbed back() never sent. */
export function resetBackToClose() {
  stack.length = 0;
  pending.length = 0;
}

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
  const [id] = useState(() => Symbol("backToClose"));
  const onBackRef = useRef(onBack);
  /** Our entry is on the history stack and not yet being popped. */
  const pushed = useRef(false);
  /** `close()` called `history.back()`; its `popstate` has not arrived yet. */
  const closing = useRef<{ silent: boolean } | null>(null);
  /** `open()` while a close is pending: push once no popstate is pending. */
  const pushLater = useRef(false);
  /** Callbacks waiting for our pending `popstate` (whenSettled). */
  const settled = useRef<(() => void)[]>([]);

  useEffect(() => {
    onBackRef.current = onBack;
  });

  const push = useCallback(() => {
    window.history.pushState({ worldboundSheet: true }, "");
    pushed.current = true;
    stack.push(id);
  }, [id]);

  useEffect(() => {
    function onPopState(event: PopStateEvent) {
      const owner = ownerOf(event);
      if (owner === id && closing.current) {
        const { silent } = closing.current;
        closing.current = null;
        // Reopened before this popstate came: the new sheet stays open.
        if (!silent && !pushLater.current) onBackRef.current();
        const waiting = settled.current;
        settled.current = [];
        for (const callback of waiting) callback();
      } else if (owner === id && pushed.current) {
        // A real Back on our entry, the topmost.
        pushed.current = false;
        remove(stack, id);
        onBackRef.current();
      }
      if (pushLater.current && pending.length === 0) {
        pushLater.current = false;
        push();
      }
    }
    window.addEventListener("popstate", onPopState);
    return () => {
      window.removeEventListener("popstate", onPopState);
      // #65: unmounting with a sheet still open (for example a confirmed trip
      // that ends the journey) would leave the entry behind, and the next
      // Back would seem to do nothing. Pop it; its popstate belongs to this
      // departed instance, so no other one reacts. Not when close() already
      // popped it: that would go back twice.
      if (pushed.current) {
        pushed.current = false;
        remove(stack, id);
        pending.push(id);
        window.history.back();
      }
    };
  }, [id, push]);

  const open = useCallback(() => {
    if (pushed.current || pushLater.current) return;
    if (pending.length > 0) {
      pushLater.current = true;
      return;
    }
    push();
  }, [push]);

  const close = useCallback(
    ({ silent = false } = {}) => {
      if (pushLater.current) {
        // Opened and closed before its entry was pushed: nothing to pop.
        pushLater.current = false;
        return false;
      }
      if (!pushed.current) return false;
      pushed.current = false;
      remove(stack, id);
      closing.current = { silent };
      pending.push(id);
      window.history.back();
      return true;
    },
    [id],
  );

  const whenSettled = useCallback((callback: () => void) => {
    if (closing.current) settled.current.push(callback);
    else callback();
  }, []);

  return { open, close, whenSettled };
}
