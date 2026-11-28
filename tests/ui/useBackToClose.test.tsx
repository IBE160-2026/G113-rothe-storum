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
});
