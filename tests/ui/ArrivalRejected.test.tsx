// @vitest-environment jsdom
// #83 review (Christian, finding 1): if the rules reject a confirmed trip,
// the Map must not open the arrival card, stay inert or move off its
// headline. A rejection cannot be reached through the UI (only available
// options can be confirmed), so `apply` is mocked to reject every `travel`;
// every other action goes through the real rules.
import { fireEvent, render, screen } from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";
import { createDeviceStorage } from "../../src/app/storage";
import type * as Apply from "../../src/rules/apply";
import { App } from "../../src/ui/App";
import { copy } from "../../src/ui/copy";

vi.mock("../../src/rules/apply", async (importActual) => {
  const actual = await importActual<typeof Apply>();
  return {
    ...actual,
    apply: ((state, action, content) =>
      action.type === "travel"
        ? { ok: false, reason: "NO_ROUTE" }
        : actual.apply(state, action, content)) as typeof actual.apply,
  };
});

beforeEach(() => {
  window.history.replaceState(null, "");
});

describe("#83 review: a rejected trip leaves the Map usable", () => {
  it("opens no arrival card, keeps the Map interactive and focuses its headline", () => {
    window.localStorage.clear();
    const storage = createDeviceStorage(window.localStorage);
    storage.markIntroSeen();
    render(<App storage={storage} />);
    fireEvent.click(
      screen.getByRole("button", { name: copy.start.newJourney }),
    );

    fireEvent.click(screen.getByRole("button", { name: /^Copenhagen/ }));
    fireEvent.click(screen.getByRole("radio", { name: /^Bus/ }));
    fireEvent.click(
      screen.getByRole("button", {
        name: copy.route.primary(copy.route.verb.bus, 70),
      }),
    );

    expect(screen.queryByRole("dialog")).not.toBeInTheDocument();
    expect(screen.getByRole("main")).not.toHaveAttribute("inert");
    expect(
      screen.getByRole("heading", { level: 1, name: copy.map.heading }),
    ).toHaveFocus();
    // Nothing changed: still in Bergen on Day 1 with €1,500.
    expect(screen.getByText(copy.status.day(1, 30))).toBeInTheDocument();
    expect(screen.getByText("€1,500")).toBeInTheDocument();
  });
});
