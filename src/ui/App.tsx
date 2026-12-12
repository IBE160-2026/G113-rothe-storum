// App shell: content, journey store and the screen flow of Story 1.5
// (EXPERIENCE → IA, Navigation model, State Patterns → First visit). No router.
// - Start → "New journey": through the intro on a first visit on this device,
//   otherwise straight to the journey (FR-2).
// - Start → "How to play": intro, back to Start.
// - Map → Menu → "How to play": intro, back to the journey.
// Story 6.1 (FR-20, AD-8, PRD Decision S): the normal build saves the game
// after every accepted action (JourneyProvider `onCommit`). On open, a valid
// save shows the Saved journey card on Start (the intro is skipped):
// "Continue journey" restores it through the store and lands on the Map (or
// the summary, after the Can't-continue sheet for a failed journey), with the
// Call home auto-open marked as done at that place, so it does not repeat.
// "New journey" asks first; "Start over" removes the save and shows the form
// with the name prefilled. An unreadable save is removed and Start shows the
// `start.unreadable` banner over an empty form; blocked storage shows the
// `start.storageOff` line. UI state (screen, sheets, drafts) is never saved.
// - Starting a journey goes to the Map only when the store shows that
//   `startJourney` was accepted; on a rejection the player stays on Start (#50).
// - Story 2.5: the Map's passport strip opens the Passport on the Stamps tab,
//   Menu → "Album" on the Album tab. "‹ Map", Esc and browser Back return to
//   the Map, with focus on the strip or the Menu button. (From Day complete
//   the Passport lives in CityDayFlow.)
// - Story 3.3: once the rules end the journey, the Journey summary replaces
//   the Map. Its "New journey" (and the reduced menu's, D5) goes to Start with
//   the last name prefilled from this component's own `name` state. The ended
//   game stays in the store until the next accepted `startJourney`.
// - Story 3.2: a journey that ended away from home (`outcome` "failed") first
//   shows the Can't-continue sheet over the inert Map; its "See your journey"
//   opens the summary. Kept here, so they survive the Map's remounts: whether
//   "See your journey" was pressed, and where the Call home sheet already
//   opened by itself during this stay. Both reset on every new journey.
// - Story 4.6: in the playtest build only (`vite build --mode playtest`), a
//   lazy-loaded PlaytestShell wraps the game, and "New journey" after the end
//   goes to its Export screen instead of Start. Vite replaces
//   `import.meta.env.MODE` at build time, so the normal bundle drops the
//   branch and the src/playtest/ chunk (AC 1).
// - #100 (D4 of Stories 1.6, 3.2, 3.3): one "journey guard" history entry,
//   the bottom useBackToClose instance, for as long as a journey runs or has
//   ended. Pushed when the player begins a journey, popped silently when the
//   screen becomes Start (or the playtest Export). A Back that pops it pushes
//   it again and changes nothing, so Back on the Map, the Can't-continue sheet
//   and the Journey summary keeps the player (EXPERIENCE → Back navigation).
//   On the in-journey Intro, Back returns to the Map. Sheets and screens push
//   their entries above it, so their own Back is unchanged. Chromium and
//   Safari skip a guard re-pushed from `popstate` (no user activation): a
//   second Back with no tap in between, however slow, leaves the page. Any
//   tap activates it again. Not worked around; autosave (6.1) is the real
//   mitigation (manual test 2026-12-07, #151). Confirmed on Android (Chrome
//   158, 2026-12-12, README run) and kept as a known limitation (#151).
import { lazy, Suspense, useEffect, useRef, useState } from "react";
import { flushSync } from "react-dom";
import { ContentProvider, useContent } from "../app/content";
import { parseSave, toSave } from "../app/save";
import { createDeviceStorage, type DeviceStorage } from "../app/storage";
import { JourneyProvider, useJourney } from "../app/store";
import { startJourney } from "../rules/apply";
import { normalizeName } from "../rules/journey";
import {
  callHomeStatus,
  daysRemaining,
  daysTotal,
  shiftStatus,
} from "../rules/queries";
import type { Content, GameState, PlaceId } from "../rules/types";
import { IntroScreen, type IntroVariant } from "./screens/IntroScreen";
import { CityDayFlow } from "./screens/CityDayFlow";
import { MapScreen } from "./screens/MapScreen";
import { JourneySummary } from "./screens/JourneySummary";
import { PassportScreen, type PassportTab } from "./screens/PassportScreen";
import { ShiftResultScreen } from "./screens/ShiftResultScreen";
import { ShiftScreen } from "./screens/ShiftScreen";
import type { ShiftRun } from "./screens/shiftRun";
import { savedSummary, StartScreen } from "./screens/StartScreen";
import { useBackToClose } from "./hooks/useBackToClose";
import {
  CantContinueSheet,
  type CantContinue,
} from "./sheets/CantContinueSheet";
import { MenuSheet } from "./sheets/MenuSheet";

type Screen =
  | { name: "start" }
  | { name: "intro"; variant: IntroVariant }
  /** `startJourney` was dispatched; resolved to "map" or "start" next render. */
  | { name: "starting" }
  | { name: "map" }
  /** Story 2.4: City day → Day complete, opened by "Plan the day". */
  | { name: "cityDay" }
  /** Story 2.5: opened from the strip (Stamps) or Menu → "Album" (Album). */
  | { name: "passport"; tab: PassportTab }
  /** Story 5.3: one question at a time, opened by "Start a shift". */
  | { name: "shift" }
  /** Story 5.3: after the shift's last answer. */
  | { name: "shiftResult" };

/** What Start shows on open (Story 6.1), read once when the app mounts. */
interface Opening {
  saved: GameState | null;
  notice: "unreadable" | "storageOff" | null;
}

/**
 * Reads the save without changing storage, so it is safe to run twice (React
 * StrictMode); an unreadable save is removed by an effect.
 */
function readOpening(storage: DeviceStorage, content: Content): Opening {
  if (!storage.persistent) return { saved: null, notice: "storageOff" };
  const raw = storage.loadJourney();
  if (raw === null) return { saved: null, notice: null };
  const saved = parseSave(raw, content);
  return saved === null
    ? { saved: null, notice: "unreadable" }
    : { saved, notice: null };
}

const NO_OPENING: Opening = { saved: null, notice: null };

const PlaytestShell =
  import.meta.env.MODE === "playtest"
    ? lazy(() => import("../playtest/PlaytestShell"))
    : null;

function Screens({
  storage,
  onJourneyOver,
  autosave = false,
}: {
  storage: DeviceStorage;
  /** Story 4.6: the playtest build's Export, instead of Start after the end. */
  onJourneyOver?: () => void;
  /** Story 6.1: the normal build reads the saved journey; playtest does not. */
  autosave?: boolean;
}) {
  const { state, dispatch } = useJourney();
  const content = useContent();
  const [opening] = useState(() =>
    autosave ? readOpening(storage, content) : NO_OPENING,
  );
  const [saved, setSaved] = useState(opening.saved);
  const [notice, setNotice] = useState(opening.notice);
  const [screen, setScreen] = useState<Screen>({ name: "start" });
  // X1c: after an unreadable save the form starts empty; the stored name is
  // kept, not guessed into the field.
  const [name, setName] = useState(() =>
    opening.notice === "unreadable" ? "" : storage.lastName(),
  );
  const [menuOpen, setMenuOpen] = useState(false);
  const menuButtonRef = useRef<HTMLButtonElement>(null);

  // An unreadable save is removed once (FR-20); the intro flag and the name
  // stay. Idempotent, so StrictMode's second run changes nothing.
  useEffect(() => {
    if (opening.notice === "unreadable") storage.clearJourney();
  }, [opening, storage]);
  /** Story 3.2: "See your journey" pressed on the Can't-continue sheet. */
  const [endSeen, setEndSeen] = useState(false);
  /** Story 3.2: the Call home sheet opened by itself at this place. */
  const [callHomeAutoShownAt, setCallHomeAutoShownAt] =
    useState<PlaceId | null>(null);
  // Story 2.4: City day and Day complete are screens with one history entry,
  // so browser Back and Esc return to the Map (EXPERIENCE → Back navigation).
  const cityDayBack = useBackToClose(() => setScreen({ name: "map" }));
  // Story 2.5: the Passport has one history entry too. Focus goes back to
  // its opener once the Map is back; the Map focuses its headline when it
  // mounts, and this effect runs after the Map's own.
  const passportButtonRef = useRef<HTMLButtonElement>(null);
  const returnFocus = useRef<"passport" | "menu" | null>(null);
  const passportBack = useBackToClose(() => backToMap());
  // Story 5.3: the shift's snapshot and its one history entry. On the
  // question screen a Back pops the entry and `reopenShift` pushes it again,
  // so Back does nothing; on the result it returns to the Map.
  const [shiftRun, setShiftRun] = useState<ShiftRun | null>(null);
  const reopenShift = useRef<() => void>(() => undefined);
  const shiftBack = useBackToClose(() => {
    if (screen.name === "shift") reopenShift.current();
    else leaveShiftResult();
  });
  const openShiftBack = shiftBack.open;
  useEffect(() => {
    reopenShift.current = openShiftBack;
  }, [openShiftBack]);

  // #100: the journey guard (see the header). Its Back re-pushes it at once.
  const journeyGuard = useBackToClose(() => onGuardBack());

  function onGuardBack() {
    journeyGuard.open();
    // The Menu sheet has no history entry of its own, so its Back lands here:
    // close it, the topmost sheet (EXPERIENCE → Back navigation).
    if (menuOpen) {
      closeMenu();
      return;
    }
    if (screen.name === "intro" && screen.variant === "inJourney") {
      setScreen({ name: "map" });
    }
  }

  // #100: on Start the guard is gone, so Back keeps the browser default. Covers
  // "New journey" after the end (toStart) and a rejected start (#50), which
  // opened the guard in beginJourney. Keyed on the screen object, not its
  // name: a rejected start goes Start → "starting" → Start within one render
  // pass, so the name never changes in a commit. A second call is a no-op.
  const closeJourneyGuard = journeyGuard.close;
  useEffect(() => {
    if (screen.name === "start") closeJourneyGuard({ silent: true });
  }, [screen, closeJourneyGuard]);

  useEffect(() => {
    if (screen.name !== "map" || returnFocus.current === null) return;
    const target =
      returnFocus.current === "menu"
        ? menuButtonRef.current
        : passportButtonRef.current;
    returnFocus.current = null;
    target?.focus();
  }, [screen]);

  function backToMap() {
    setScreen({ name: "map" });
  }

  function openPassport(tab: PassportTab, from: "passport" | "menu") {
    returnFocus.current = from;
    passportBack.open();
    setScreen({ name: "passport", tab });
  }

  function leavePassport() {
    passportBack.close({ silent: true });
    backToMap();
  }

  function openCityDay() {
    cityDayBack.open();
    setScreen({ name: "cityDay" });
  }

  function leaveCityDay() {
    cityDayBack.close({ silent: true });
    setScreen({ name: "map" });
  }

  // #91 review (Christian, finding 1): a city day can end the journey (out of
  // days, or stranded). The end screen then replaces the flow, but City day's
  // history entry was still there: the next Back (on the end screen, on Start
  // or in the next journey) ran `setScreen("map")`. Pop it silently, as a
  // confirmed trip pops its sheet's entry (#65). A second call is a no-op.
  const ended = state.game !== null && state.game.outcome !== null;
  const closeCityDayBack = cityDayBack.close;
  useEffect(() => {
    if (screen.name === "cityDay" && ended) {
      closeCityDayBack({ silent: true });
    }
  }, [screen.name, ended, closeCityDayBack]);

  /** "Start a shift" / "Continue the shift" on the city-day card. */
  function openShift() {
    if (state.game === null) return;
    const status = shiftStatus(state.game, content);
    if (!status.available) return;
    setShiftRun({
      moneyBefore: state.game.money,
      daysUsedBefore: state.game.daysUsed,
      // A shift that is already open (6.1 reload) has answers this screen
      // never saw: neutral "Answered" dots (Design Notes).
      results: Array.from({ length: status.answeredInShift }, () => null),
      resumed: status.open,
    });
    shiftBack.open();
    setScreen({ name: "shift" });
  }

  function recordAnswer(correct: boolean) {
    setShiftRun((run) =>
      run === null ? run : { ...run, results: [...run.results, correct] },
    );
  }

  /** "Back to the map" (and Esc, Back) on the Shift result. */
  function leaveShiftResult() {
    shiftBack.close({ silent: true });
    setShiftRun(null);
    setScreen({ name: "map" });
  }

  function beginJourney() {
    setShiftRun(null);
    // The info banner stays until dismissed or a journey starts.
    if (notice === "unreadable") setNotice(null);
    setEndSeen(false);
    setCallHomeAutoShownAt(null);
    // From the click handler, so Chromium counts it as user-activated (#100).
    journeyGuard.open();
    dispatch(startJourney({ name }));
    setScreen({ name: "starting" });
  }

  function onNewJourney() {
    const normalized = normalizeName(name);
    storage.setLastName(normalized.nameGiven ? normalized.travellerName : "");
    if (storage.introSeen()) beginJourney();
    else setScreen({ name: "intro", variant: "firstVisit" });
  }

  /** Story 6.1: "Continue journey" on the Saved journey card. */
  function continueJourney() {
    if (saved === null) return;
    // A returning player: the intro stays skipped from now on.
    storage.markIntroSeen();
    setEndSeen(false);
    // The Call home sheet opened by itself here before the reload, if it was
    // offered at all; it does not open again (spec 6.1, I/O matrix).
    setCallHomeAutoShownAt(saved.position);
    dispatch({ type: "restore", game: saved });
    setSaved(null);
    setScreen({ name: "map" });
  }

  /** Story 6.1: "Start over" in Start's confirm. */
  function startOver() {
    if (saved === null) return;
    storage.clearJourney();
    storage.markIntroSeen();
    setName(saved.nameGiven ? saved.travellerName : "");
    setSaved(null);
  }

  function leaveIntro(variant: IntroVariant) {
    storage.markIntroSeen();
    if (variant === "firstVisit") beginJourney();
    else if (variant === "fromStart") setScreen({ name: "start" });
    else setScreen({ name: "map" });
  }

  function closeMenu() {
    // Commit the close first: until then the Map is still `inert`, and the
    // browser ignores focus() on an inert element (focus would land on body).
    flushSync(() => setMenuOpen(false));
    menuButtonRef.current?.focus();
  }

  // The dispatch and the screen change are batched, so this render already
  // sees the store's answer to startJourney. An accepted action clears
  // `rejection` and sets `game`; a rejected one sets `rejection` and leaves
  // `game` as it was. Adjusting state during render (no effect, no extra
  // commit): React re-renders at once with the resolved screen.
  if (screen.name === "starting") {
    const accepted = state.rejection === null && state.game !== null;
    setScreen(accepted ? { name: "map" } : { name: "start" });
    return null;
  }

  switch (screen.name) {
    case "shift":
      if (shiftRun === null) return null;
      return (
        <ShiftScreen
          run={shiftRun}
          onNext={recordAnswer}
          onFinish={(correct) => {
            recordAnswer(correct);
            setScreen({ name: "shiftResult" });
          }}
        />
      );
    case "shiftResult":
      if (shiftRun === null || state.game === null) return null;
      return (
        <ShiftResultScreen
          game={state.game}
          run={shiftRun}
          onDone={leaveShiftResult}
        />
      );
    case "start":
      return (
        <StartScreen
          name={name}
          onNameChange={setName}
          onNewJourney={onNewJourney}
          onHowToPlay={() => setScreen({ name: "intro", variant: "fromStart" })}
          saved={saved === null ? undefined : savedSummary(saved, content)}
          onContinue={continueJourney}
          onStartOver={startOver}
          notice={notice ?? undefined}
          onDismissNotice={() => setNotice(null)}
        />
      );
    case "intro":
      return (
        <IntroScreen
          variant={screen.variant}
          onContinue={() => leaveIntro(screen.variant)}
          onClose={() => leaveIntro(screen.variant)}
        />
      );
    case "map":
    case "cityDay":
    case "passport": {
      const cantContinue =
        state.game !== null && !endSeen
          ? cantContinueOf(state.game, content)
          : null;
      const howToPlay = () => {
        setMenuOpen(false);
        setScreen({ name: "intro", variant: "inJourney" });
      };
      const toStart = () => {
        setMenuOpen(false);
        // #100: Start and the playtest Export are outside the journey.
        journeyGuard.close({ silent: true });
        if (onJourneyOver) onJourneyOver();
        else setScreen({ name: "start" });
      };
      // Story 2.4: "‹ Map" and "Back to the map" return to the Map, which
      // focuses its headline when it mounts. Once the rules end the journey
      // (also by a city day), the Journey summary replaces both (Story 3.3).
      if (screen.name === "cityDay" && !ended) {
        return <CityDayFlow onDone={leaveCityDay} />;
      }
      if (screen.name === "passport" && state.game !== null && !ended) {
        return (
          <PassportScreen
            game={state.game}
            initialTab={screen.tab}
            onBack={leavePassport}
          />
        );
      }
      return (
        <>
          {state.game !== null && ended && cantContinue === null ? (
            <JourneySummary
              game={state.game}
              onNewJourney={toStart}
              onOpenMenu={() => setMenuOpen(true)}
              menuButtonRef={menuButtonRef}
              inert={menuOpen}
            />
          ) : (
            <MapScreen
              onOpenMenu={() => setMenuOpen(true)}
              menuButtonRef={menuButtonRef}
              inert={menuOpen || cantContinue !== null}
              onPlanDay={openCityDay}
              onOpenPassport={() => openPassport("stamps", "passport")}
              passportButtonRef={passportButtonRef}
              callHomeAutoShownAt={callHomeAutoShownAt}
              onCallHomeAutoShown={setCallHomeAutoShownAt}
              onStartShift={openShift}
            />
          )}
          {cantContinue !== null && (
            <CantContinueSheet
              end={cantContinue}
              onSeeJourney={() => setEndSeen(true)}
            />
          )}
          {menuOpen && (
            <MenuSheet
              onClose={closeMenu}
              onHowToPlay={howToPlay}
              onAlbum={
                state.game !== null && !ended
                  ? () => {
                      setMenuOpen(false);
                      openPassport("album", "menu");
                    }
                  : undefined
              }
              onNewJourney={ended ? toStart : undefined}
            />
          )}
        </>
      );
    }
  }
}

/**
 * The Can't-continue sheet's content for a journey the rules ended away from
 * home, or null. Every number is a rules query (AD-3): left = daysRemaining(),
 * the call home days from callHomeStatus(), the last day = daysTotal().
 */
function cantContinueOf(
  game: GameState,
  content: Content,
): CantContinue | null {
  if (game.outcome !== "failed") return null;
  if (game.failReason === "stranded") {
    return {
      reason: "stranded",
      callHomeDays: callHomeStatus(game, content).days,
      left: daysRemaining(game, content),
      lastDay: daysTotal(game, content),
    };
  }
  const city =
    content.destinations.find((d) => d.id === game.position)?.name ??
    game.position;
  return { reason: "outOfDays", city };
}

/** `storage` is injectable for tests; the app uses the browser's storage. */
export function App({ storage }: { storage?: DeviceStorage }) {
  const [deviceStorage] = useState(() => storage ?? createDeviceStorage());
  // Story 6.1: save the game after every accepted action. A write that throws
  // is caught by the adapter, so the game keeps running.
  const [saveGame] = useState(
    () => (game: GameState) => deviceStorage.saveJourney(toSave(game)),
  );
  if (PlaytestShell) {
    // A new JourneyProvider and device storage for every player, so nothing
    // from the previous session (journey, name, intro flag) carries over.
    return (
      <ContentProvider>
        <Suspense fallback={null}>
          <PlaytestShell
            renderGame={({ storage: gameStorage, onJourneyOver, recorder }) => (
              <JourneyProvider>
                {recorder}
                <Screens storage={gameStorage} onJourneyOver={onJourneyOver} />
              </JourneyProvider>
            )}
          />
        </Suspense>
      </ContentProvider>
    );
  }
  return (
    <ContentProvider>
      <JourneyProvider onCommit={saveGame}>
        <Screens storage={deviceStorage} autosave />
      </JourneyProvider>
    </ContentProvider>
  );
}
