// @vitest-environment jsdom
// Story 4.6 (AC 1, AC 2, AC 5): the gate in App.tsx and the Setup screen.
// With MODE "playtest" the App renders the lazy PlaytestShell; with any other
// mode (the normal build, and every other test) it renders Start as before.
import { act, fireEvent, render, screen } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";

async function renderApp() {
  vi.resetModules();
  const { App } = await import("../../src/ui/App");
  await act(async () => {
    render(<App />);
  });
}

beforeEach(() => {
  window.localStorage.clear();
  // The laptop is not reachable in these tests.
  vi.stubGlobal(
    "fetch",
    vi.fn(() => Promise.reject(new Error("offline"))),
  );
});

afterEach(() => {
  vi.unstubAllEnvs();
  vi.unstubAllGlobals();
});

describe("Story 4.6 playtest gate and Setup", () => {
  it("AC 1: without the playtest mode, the App opens on Start", async () => {
    await renderApp();
    expect(
      screen.getByRole("button", { name: "New journey" }),
    ).toBeInTheDocument();
    expect(screen.queryByText("Playtest setup")).toBeNull();
  });

  it("AC 2: the playtest build opens on Setup and starts only when all is chosen", async () => {
    vi.stubEnv("MODE", "playtest");
    await renderApp();
    expect(
      await screen.findByRole("heading", { name: "Playtest setup" }),
    ).toBeInTheDocument();
    // No token in the address: the record stays on this phone.
    expect(await screen.findByText(/Laptop not reachable/)).toBeVisible();
    const handOver = screen.getByRole("button", { name: "Hand over" });
    expect(handOver).toHaveAttribute("aria-disabled", "true");

    fireEvent.click(screen.getByRole("radio", { name: "P3" }));
    fireEvent.click(screen.getByRole("radio", { name: "Player's own" }));
    fireEvent.click(screen.getByRole("radio", { name: "iPhone" }));
    fireEvent.click(handOver);
    // The browser is still missing: still on Setup.
    expect(
      screen.getByRole("heading", { name: "Playtest setup" }),
    ).toBeVisible();

    fireEvent.click(screen.getByRole("radio", { name: "Safari" }));
    expect(handOver).toHaveAttribute("aria-disabled", "false");
    fireEvent.click(handOver);
    expect(
      screen.getByRole("button", { name: "New journey" }),
    ).toBeInTheDocument();
    const stored = JSON.parse(
      window.localStorage.getItem("worldbound.playtest.record") ?? "null",
    );
    expect(stored).toMatchObject({
      player: "P3",
      device: "own",
      phone: "iPhone",
      browser: "Safari",
      reloads: 0,
    });
  });

  it("AC 5: a record without an end at load shows Interrupted, with the reload counted", async () => {
    window.localStorage.setItem(
      "worldbound.playtest.record",
      JSON.stringify({
        version: 1,
        sessionId: "0123456789abcdef0123456789abcdef",
        player: "P4",
        device: "facilitator",
        phone: "Android",
        browser: "Chrome",
        commit: "abc1234",
        startedAt: "2026-12-03T10:00:00.000Z",
        reloads: 0,
        events: [],
      }),
    );
    vi.stubEnv("MODE", "playtest");
    await renderApp();
    expect(
      await screen.findByRole("heading", {
        name: "Session P4 was interrupted",
      }),
    ).toBeInTheDocument();
    expect(screen.getByText(/Reloads: 1/)).toBeInTheDocument();
    fireEvent.click(screen.getByRole("button", { name: "Discard" }));
    expect(
      screen.getByRole("heading", { name: "Playtest setup" }),
    ).toBeInTheDocument();
    expect(
      window.localStorage.getItem("worldbound.playtest.record"),
    ).toBeNull();
  });
});
