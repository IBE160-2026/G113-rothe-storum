// @vitest-environment jsdom
// UX-DR2: one history entry per open sheet; Back closes it; closing from the
// UI pops the entry, so the history does not grow.
import { act, renderHook } from "@testing-library/react";
import { describe, expect, it, vi } from "vitest";
import { useBackToClose } from "../../src/ui/hooks/useBackToClose";

const pop = () =>
  act(() => {
    window.dispatchEvent(new PopStateEvent("popstate"));
  });

describe("UX-DR2 useBackToClose", () => {
  it("pushes one entry on open and calls onBack on popstate", () => {
    const onBack = vi.fn();
    const push = vi.spyOn(window.history, "pushState");
    const { result } = renderHook(() => useBackToClose(onBack));

    act(() => {
      result.current.open();
      result.current.open();
    });
    expect(push).toHaveBeenCalledTimes(1);

    pop();
    expect(onBack).toHaveBeenCalledTimes(1);
    push.mockRestore();
  });

  it("ignores popstate when no sheet entry is open", () => {
    const onBack = vi.fn();
    renderHook(() => useBackToClose(onBack));
    pop();
    expect(onBack).not.toHaveBeenCalled();
  });

  it("close() goes back one entry when open, and reports false otherwise", () => {
    const back = vi.spyOn(window.history, "back").mockImplementation(() => {});
    const { result } = renderHook(() => useBackToClose(() => {}));

    expect(result.current.close()).toBe(false);
    act(() => result.current.open());
    expect(result.current.close()).toBe(true);
    expect(back).toHaveBeenCalledTimes(1);
    back.mockRestore();
  });

  it("#65: unmounting with an entry still open pops it once", () => {
    const back = vi.spyOn(window.history, "back").mockImplementation(() => {});
    const { result, unmount } = renderHook(() => useBackToClose(() => {}));
    act(() => result.current.open());

    unmount();
    expect(back).toHaveBeenCalledTimes(1);
    back.mockRestore();
  });

  it("#65: close() then unmount before popstate goes back only once", () => {
    const back = vi.spyOn(window.history, "back").mockImplementation(() => {});
    const { result, unmount } = renderHook(() => useBackToClose(() => {}));
    act(() => result.current.open());
    expect(result.current.close()).toBe(true);

    unmount();
    expect(back).toHaveBeenCalledTimes(1);
    back.mockRestore();
  });

  it("calls onBack once when the popstate for close() arrives", () => {
    const back = vi.spyOn(window.history, "back").mockImplementation(() => {});
    const onBack = vi.fn();
    const { result } = renderHook(() => useBackToClose(onBack));
    act(() => result.current.open());
    result.current.close();

    pop();
    pop();
    expect(onBack).toHaveBeenCalledTimes(1);
    back.mockRestore();
  });

  it("#73 review: a silent close skips onBack on its popstate", () => {
    const back = vi.spyOn(window.history, "back").mockImplementation(() => {});
    const onBack = vi.fn();
    const { result } = renderHook(() => useBackToClose(onBack));
    act(() => result.current.open());
    expect(result.current.close({ silent: true })).toBe(true);

    pop();
    expect(onBack).not.toHaveBeenCalled();
    back.mockRestore();
  });

  it("#73 review: open() before the pending popstate pushes after it", () => {
    const back = vi.spyOn(window.history, "back").mockImplementation(() => {});
    const push = vi.spyOn(window.history, "pushState");
    const onBack = vi.fn();
    const { result } = renderHook(() => useBackToClose(onBack));
    act(() => result.current.open());
    result.current.close({ silent: true });

    act(() => result.current.open());
    expect(push).toHaveBeenCalledTimes(1);
    pop(); // the old sheet's popstate: pushes the new entry, closes nothing
    expect(push).toHaveBeenCalledTimes(2);
    expect(onBack).not.toHaveBeenCalled();
    pop(); // Back on the new sheet
    expect(onBack).toHaveBeenCalledTimes(1);
    push.mockRestore();
    back.mockRestore();
  });

  it("#73 review: open() then close() before the popstate pushes nothing", () => {
    const back = vi.spyOn(window.history, "back").mockImplementation(() => {});
    const push = vi.spyOn(window.history, "pushState");
    const { result } = renderHook(() => useBackToClose(() => {}));
    act(() => result.current.open());
    result.current.close({ silent: true });
    act(() => result.current.open());

    expect(result.current.close()).toBe(false);
    pop();
    expect(push).toHaveBeenCalledTimes(1);
    expect(back).toHaveBeenCalledTimes(1);
    push.mockRestore();
    back.mockRestore();
  });

  it("Story 2.4: whenSettled waits for a pending popstate, or runs at once", () => {
    const back = vi.spyOn(window.history, "back").mockImplementation(() => {});
    const { result } = renderHook(() => useBackToClose(() => {}));
    const now = vi.fn();
    result.current.whenSettled(now);
    expect(now).toHaveBeenCalledTimes(1);

    act(() => result.current.open());
    result.current.close({ silent: true });
    const later = vi.fn();
    result.current.whenSettled(later);
    expect(later).not.toHaveBeenCalled();
    pop();
    expect(later).toHaveBeenCalledTimes(1);
    back.mockRestore();
  });

  it("#91: a popstate belongs to one instance — the closer, or the topmost on a real Back", () => {
    const back = vi.spyOn(window.history, "back").mockImplementation(() => {});
    const screenBack = vi.fn();
    const sheetBack = vi.fn();
    const screenHook = renderHook(() => useBackToClose(screenBack));
    const sheetHook = renderHook(() => useBackToClose(sheetBack));
    act(() => screenHook.result.current.open());
    act(() => sheetHook.result.current.open());

    // The sheet closes from the UI: its popstate is not a Back for the screen.
    expect(sheetHook.result.current.close()).toBe(true);
    pop();
    expect(sheetBack).toHaveBeenCalledTimes(1);
    expect(screenBack).not.toHaveBeenCalled();

    // A real Back now closes the screen, the topmost entry left.
    pop();
    expect(screenBack).toHaveBeenCalledTimes(1);
    back.mockRestore();
  });

  it("#91: a real Back with two entries closes only the topmost", () => {
    const lower = vi.fn();
    const upper = vi.fn();
    const lowerHook = renderHook(() => useBackToClose(lower));
    const upperHook = renderHook(() => useBackToClose(upper));
    act(() => lowerHook.result.current.open());
    act(() => upperHook.result.current.open());
    pop();
    expect(upper).toHaveBeenCalledTimes(1);
    expect(lower).not.toHaveBeenCalled();
  });

  it("#100: a popstate after every instance unmounted still settles the close, so the next open() pushes", () => {
    // The playtest Export unmounts the game right after "New journey" closed
    // the journey guard: its popstate reaches no instance.
    const back = vi.spyOn(window.history, "back").mockImplementation(() => {});
    const push = vi.spyOn(window.history, "pushState");
    const first = renderHook(() => useBackToClose(() => {}));
    act(() => first.result.current.open());
    act(() => {
      first.result.current.close({ silent: true });
    });
    first.unmount();
    pop(); // the close's popstate, with no instance mounted

    push.mockClear();
    const next = renderHook(() => useBackToClose(() => {}));
    act(() => next.result.current.open());
    expect(push).toHaveBeenCalledTimes(1);
    back.mockRestore();
    push.mockRestore();
  });
});
