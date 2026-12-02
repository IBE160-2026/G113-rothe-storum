// @vitest-environment jsdom
// Story 4.6 part 2 (spec-4-6-digital-playtest): the player's screens on the
// phone in jsdom. The consent and seen-before question before the game, the
// stop control, Q1–Q4 after it with their rules, and where a reload lands.
import {
  act,
  cleanup,
  fireEvent,
  render,
  screen,
} from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { toggleQ3 } from "../../src/playtest/Questions";
import { Q3_OPTIONS } from "../../src/playtest/record";

const KEY = "worldbound.playtest.record";
const stored = () =>
  JSON.parse(window.localStorage.getItem(KEY) ?? "null") as Record<
    string,
    // eslint-disable-next-line @typescript-eslint/no-explicit-any
    any
  >;
const BASE = {
  version: 1,
  sessionId: "0123456789abcdef0123456789abcdef",
  player: "P2",
  device: "own",
  phone: "iPhone",
  browser: "Safari",
  commit: "abc1234",
  startedAt: "2026-12-03T10:00:00.000Z",
  reloads: 0,
  events: [],
};
const ENDED = {
  ...BASE,
  consentAt: "2026-12-03T10:00:20.000Z",
  seenBefore: false,
  journeyStartedAt: "2026-12-03T10:01:00.000Z",
  endedAt: "2026-12-03T10:10:00.000Z",
  events: [
    {
      type: "leg",
      t: 10,
      from: "home",
      to: "copenhagen",
      mode: "bus",
      price: 70,
      days: 1,
    },
    { type: "cityDay", t: 20, at: "copenhagen", sights: 1 },
    {
      type: "leg",
      t: 30,
      from: "copenhagen",
      to: "home",
      mode: "train",
      price: 110,
      days: 1,
    },
  ],
  result: {
    outcome: "goalNotReached",
    stamps: 1,
    daysUsed: 3,
    moneyLeft: 1230,
  },
};

async function renderApp() {
  vi.resetModules();
  vi.stubEnv("MODE", "playtest");
  const { App } = await import("../../src/ui/App");
  await act(async () => {
    render(<App />);
  });
}

async function reload() {
  cleanup();
  await renderApp();
}

const heading = (name: string | RegExp) =>
  screen.findByRole("heading", { level: 1, name });
const button = (name: string | RegExp) => screen.getByRole("button", { name });

async function handOver() {
  await heading("Playtest setup");
  for (const name of ["P2", "Player's own", "iPhone", "Safari"]) {
    fireEvent.click(screen.getByRole("radio", { name }));
  }
  fireEvent.click(button("Hand over"));
}

beforeEach(() => {
  window.localStorage.clear();
  vi.stubGlobal(
    "fetch",
    vi.fn(() => Promise.reject(new Error("offline"))),
  );
});

afterEach(() => {
  cleanup();
  vi.unstubAllEnvs();
  vi.unstubAllGlobals();
});

describe("Story 4.6 part 2 consent on the phone", () => {
  it("Nei → «Takk likevel», then Export; excluded, no game", async () => {
    await renderApp();
    await handOver();
    const consent = await heading(/^Vi tester spillet, ikke deg\./);
    expect(document.activeElement).toBe(consent);
    expect(consent.closest("main")).toHaveAttribute("lang", "nb");
    // The two data sentences are shown before the player answers.
    expect(
      screen.getByText(/^Spillet registrerer selv hvilke ruter du velger/),
    ).toBeVisible();
    expect(
      screen.getByText(/^Svarene dine på spørsmålene etter spillet/),
    ).toBeVisible();
    fireEvent.click(button("Nei"));
    expect(await heading("Takk likevel")).toBeVisible();
    expect(screen.getByText("Gi telefonen tilbake")).toBeVisible();
    expect(stored().excluded).toBe("noConsent");
    expect(stored().consentAt).toBeUndefined();
    // A reload on the hand-back stays there, never on the facilitator's Export.
    await reload();
    expect(await heading("Takk likevel")).toBeVisible();
    expect(screen.queryByRole("heading", { name: /: export$/ })).toBeNull();
    expect(stored().reloads).toBe(0);
    fireEvent.click(button("Facilitator: open Export"));
    expect(await heading("Session P2: export")).toBeVisible();
    expect(
      screen.getByText(/Not tested, not counted as a player: no consent/),
    ).toBeVisible();
  });

  it("seen before Ja → «Takk!», «Gi telefonen tilbake»; excluded", async () => {
    await renderApp();
    await handOver();
    fireEvent.click(button("Ja"));
    expect(
      await heading("Har du sett eller spilt Worldbound før?"),
    ).toBeVisible();
    expect(stored().consentAt).toEqual(expect.any(String));
    fireEvent.click(button("Ja"));
    expect(await heading("Takk!")).toBeVisible();
    expect(screen.getByText("Gi telefonen tilbake")).toBeVisible();
    expect(stored()).toMatchObject({
      seenBefore: true,
      excluded: "seenBefore",
    });
  });

  it("a reload on consent or seen-before returns there, not counted", async () => {
    window.localStorage.setItem(KEY, JSON.stringify(BASE));
    await renderApp();
    expect(await heading(/^Vi tester spillet/)).toBeVisible();
    fireEvent.click(button("Ja"));
    await reload();
    expect(
      await heading("Har du sett eller spilt Worldbound før?"),
    ).toBeVisible();
    expect(stored().reloads).toBe(0);
    fireEvent.click(button("Nei"));
    expect(button("New journey")).toBeInTheDocument();
    expect(stored().seenBefore).toBe(false);
  });

  it("Stop session → questions: a confirm step, then Q1; endedAt, no result", async () => {
    await renderApp();
    await handOver();
    fireEvent.click(button("Ja"));
    fireEvent.click(button("Nei"));
    fireEvent.click(button("Stop session → questions (facilitator)"));
    const stop = button("Stop → questions");
    expect(stop).toHaveAttribute("aria-disabled", "true");
    fireEvent.click(stop);
    expect(screen.getByRole("dialog")).toBeVisible();
    // Cancel keeps the game.
    fireEvent.click(button("Cancel"));
    expect(screen.queryByRole("dialog")).toBeNull();
    fireEvent.click(button("Stop session → questions (facilitator)"));
    fireEvent.click(screen.getByRole("radio", { name: "asked to stop" }));
    fireEvent.click(button("Stop → questions"));
    expect(await heading("Hva var målet med spillet?")).toBeVisible();
    expect(stored().endedAt).toEqual(expect.any(String));
    expect(stored().stoppedEarly).toBe("askedToStop");
    expect(stored().result).toBeUndefined();
  });
});

describe("Story 4.6 part 2 questions on the phone", () => {
  it("Q1–Q4 in order, each saved at once; a reload resumes at the next one", async () => {
    window.localStorage.setItem(KEY, JSON.stringify(ENDED));
    await renderApp();

    // Q1: Next needs text; the hint says no names; 200 characters at most.
    expect(await heading("Hva var målet med spillet?")).toBeVisible();
    const input = screen.getByRole("textbox", {
      name: "Hva var målet med spillet?",
    });
    expect(input).toHaveAttribute("maxLength", "200");
    expect(input).toHaveAccessibleDescription("Ikke skriv navnet ditt");
    expect(button("Neste")).toHaveAttribute("aria-disabled", "true");
    fireEvent.change(input, { target: { value: "  Samle stempler " } });
    fireEvent.click(button("Neste"));
    expect(stored().answers).toEqual({ q1: "Samle stempler" });

    // Q2: «Ja» shows the player's own legs in Norwegian; one must be ticked.
    expect(await heading(/^Valgte du minst én gang/)).toBeVisible();
    expect(screen.queryByText(/= ?nei/)).toBeNull();
    fireEvent.click(screen.getByRole("radio", { name: "Ja" }));
    expect(screen.getByText("Når? Hvilken rute?")).toBeVisible();
    const legs = screen
      .getAllByRole("checkbox")
      .map((c) => c.closest("label")!.textContent);
    expect(legs).toEqual([
      "Bergen → København, buss",
      "København → Bergen, tog",
    ]);
    expect(button("Neste")).toHaveAttribute("aria-disabled", "true");
    fireEvent.click(button("Neste"));
    expect(stored().answers.sm2b).toBeUndefined();
    fireEvent.click(
      screen.getByRole("checkbox", { name: "København → Bergen, tog" }),
    );
    fireEvent.click(button("Neste"));
    expect(stored().answers).toMatchObject({ sm2b: "yes", sm2bLegs: [2] });

    // A reload after Q2: Q3a, with Q1–Q2 kept and no reload counted.
    await reload();
    expect(
      await heading("Var noe forvirrende eller vanskelig å finne?"),
    ).toBeVisible();
    expect(stored().reloads).toBe(0);
    expect(stored().answers).toMatchObject({
      q1: "Samle stempler",
      sm2b: "yes",
    });

    // Q3a: the open question alone. No option is in the DOM before the
    // player has answered, and there is no «Vet ikke» (decision 3).
    expect(screen.queryAllByRole("checkbox")).toEqual([]);
    for (const option of Q3_OPTIONS) {
      expect(screen.queryByText(option.label)).toBeNull();
    }
    expect(screen.queryByRole("button", { name: "Vet ikke" })).toBeNull();
    const open = screen.getByRole("textbox", {
      name: "Var noe forvirrende eller vanskelig å finne?",
    });
    expect(open).toHaveAttribute("maxLength", "200");
    expect(open).toHaveAccessibleDescription("Ikke skriv navnet ditt");
    expect(button("Neste")).toHaveAttribute("aria-disabled", "true");
    fireEvent.change(open, { target: { value: "   " } });
    fireEvent.click(button("Neste"));
    expect(stored().answers.q3Open).toBeUndefined();
    fireEvent.change(open, {
      target: { value: " det var vanskelig å finne kartet " },
    });
    fireEvent.click(button("Neste"));
    expect(stored().answers).toMatchObject({
      q3Open: "det var vanskelig å finne kartet",
    });
    expect(stored().answers.q3).toBeUndefined();

    // A reload between Q3a and Q3b resumes at Q3b, the open answer kept.
    await reload();
    expect(
      await heading("Hva handlet det om? Kryss av alt som passer."),
    ).toBeVisible();
    expect(stored().reloads).toBe(0);
    expect(stored().answers.q3Open).toBe("det var vanskelig å finne kartet");

    // Q3b: «Nei, ingenting» and the other ticks clear each other.
    const tick = (name: string) => screen.getByRole("checkbox", { name });
    expect(screen.getAllByRole("checkbox")).toHaveLength(Q3_OPTIONS.length);
    expect(button("Neste")).toHaveAttribute("aria-disabled", "true");
    fireEvent.click(tick("Kartet"));
    fireEvent.click(tick("Nei, ingenting"));
    expect(tick("Kartet")).not.toBeChecked();
    expect(tick("Nei, ingenting")).toBeChecked();
    fireEvent.click(tick("Pengene"));
    expect(tick("Nei, ingenting")).not.toBeChecked();
    fireEvent.click(tick("Annet"));
    const other = screen.getByRole("textbox", { name: "Annet" });
    expect(other).toHaveAttribute("maxLength", "200");
    expect(other).toHaveAccessibleDescription("Ikke skriv navnet ditt");
    fireEvent.change(other, { target: { value: "Ikonene" } });
    fireEvent.click(button("Neste"));
    expect(stored().answers).toMatchObject({
      q3Open: "det var vanskelig å finne kartet",
      q3: ["money", "other"],
      q3Other: "Ikonene",
    });

    // Q4: tap a number, then Next; then the hand-back.
    expect(await heading("Hvor gjerne ville du spilt igjen?")).toBeVisible();
    expect(screen.getByText("1 = ikke i det hele tatt")).toBeVisible();
    expect(screen.getByText("5 = veldig gjerne")).toBeVisible();
    expect(button("Neste")).toHaveAttribute("aria-disabled", "true");
    fireEvent.click(button("4"));
    expect(button("4")).toHaveAttribute("aria-pressed", "true");
    fireEvent.click(button("Neste"));
    expect(await heading("Takk!")).toBeVisible();
    expect(stored().answers).toMatchObject({
      q4: 4,
      doneAt: expect.any(String),
    });
    // A reload after Q4 returns to the hand-back, not to Export.
    await reload();
    expect(await heading("Takk!")).toBeVisible();
    expect(stored().handedBackAt).toBeUndefined();

    // Export shows the answers; Delete and finish clears them.
    fireEvent.click(button("Facilitator: open Export"));
    expect(await heading("Session P2: export")).toBeVisible();
    expect(stored().handedBackAt).toEqual(expect.any(String));
    // From now on a reload opens Export.
    await reload();
    expect(await heading("Session P2: export")).toBeVisible();
    expect(screen.getByText("«Samle stempler»")).toBeVisible();
    expect(screen.getByText("yes; Copenhagen → Bergen train")).toBeVisible();
    // Q3: the open answer first, word for word, then the categories.
    expect(
      screen.getByText(
        "«det var vanskelig å finne kartet» — the money, other: «Ikonene»",
      ),
    ).toBeVisible();
    fireEvent.click(button("Delete and finish"));
    expect(window.localStorage.getItem(KEY)).toBeNull();
  });

  it("Q1 «Vet ikke» goes on without text; Q2 «Ja» without legs needs no tick", async () => {
    window.localStorage.setItem(
      KEY,
      JSON.stringify({
        ...ENDED,
        events: [],
        result: undefined,
        stoppedEarly: "total25",
      }),
    );
    await renderApp();
    await heading("Hva var målet med spillet?");
    fireEvent.click(button("Vet ikke"));
    expect(stored().answers).toEqual({ q1DontKnow: true });
    await heading(/^Valgte du minst én gang/);
    fireEvent.click(screen.getByRole("radio", { name: "Ja" }));
    expect(screen.queryByText("Når? Hvilken rute?")).toBeNull();
    fireEvent.click(button("Neste"));
    expect(stored().answers).toEqual({ q1DontKnow: true, sm2b: "yes" });
  });

  it("Q3a saves «nei» word for word, then Q3b; no «Vet ikke» on Q3a", async () => {
    window.localStorage.setItem(
      KEY,
      JSON.stringify({ ...ENDED, answers: { q1: "x", sm2b: "no" } }),
    );
    await renderApp();
    await heading("Var noe forvirrende eller vanskelig å finne?");
    expect(screen.queryByRole("button", { name: "Vet ikke" })).toBeNull();
    fireEvent.change(screen.getByRole("textbox"), { target: { value: "nei" } });
    fireEvent.click(button("Neste"));
    expect(stored().answers).toEqual({ q1: "x", sm2b: "no", q3Open: "nei" });
    await heading("Hva handlet det om? Kryss av alt som passer.");
    fireEvent.click(screen.getByRole("checkbox", { name: "Nei, ingenting" }));
    fireEvent.click(button("Neste"));
    expect(stored().answers).toEqual({
      q1: "x",
      sm2b: "no",
      q3Open: "nei",
      q3: ["nothing"],
    });
    expect(await heading("Hvor gjerne ville du spilt igjen?")).toBeVisible();
  });

  it("Q3 rule as a function: «Nei, ingenting» stands alone", () => {
    expect(toggleQ3(["map", "money"], "nothing", true)).toEqual(["nothing"]);
    expect(toggleQ3(["nothing"], "map", true)).toEqual(["map"]);
    expect(toggleQ3(["other"], "map", true)).toEqual(["map", "other"]);
    expect(toggleQ3(["map", "other"], "map", false)).toEqual(["other"]);
  });
});
