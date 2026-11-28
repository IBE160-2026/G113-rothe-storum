// App shell: content, journey store and the screen flow of Story 1.5
// (EXPERIENCE → IA, Navigation model, State Patterns → First visit). No router.
// - Start → "New journey": through the intro on a first visit on this device,
//   otherwise straight to the journey (FR-2).
// - Start → "How to play": intro, back to Start.
// - Map → Menu → "How to play": intro, back to the journey.
// The journey itself is never saved (PRD §9.7, Decision L); only the intro
// flag and the last name are kept on the device (AD-8).
// - Starting a journey goes to the Map only when the store shows that
//   `startJourney` was accepted; on a rejection the player stays on Start (#50).
// - Story 3.3: once the rules end the journey, the Journey summary replaces
//   the Map. Its "New journey" (and the reduced menu's, D5) goes to Start with
//   the last name prefilled from this component's own `name` state. The ended
//   game stays in the store until the next accepted `startJourney`.
// - Story 3.2: a journey that ended away from home (`outcome` "failed") first
//   shows the Can't-continue sheet over the inert Map; its "See your journey"
//   opens the summary. Kept here, so they survive the Map's remounts: whether
//   "See your journey" was pressed, and where the Call home sheet already
//   opened by itself during this stay. Both reset on every new journey.
import { useRef, useState } from "react";
import { flushSync } from "react-dom";
import { ContentProvider, useContent } from "../app/content";
import { createDeviceStorage, type DeviceStorage } from "../app/storage";
import { JourneyProvider, useJourney } from "../app/store";
import { startJourney } from "../rules/apply";
import { normalizeName } from "../rules/journey";
import { callHomeStatus, daysRemaining, daysTotal } from "../rules/queries";
import type { Content, GameState, PlaceId } from "../rules/types";
import { IntroScreen, type IntroVariant } from "./screens/IntroScreen";
import { MapScreen } from "./screens/MapScreen";
import { JourneySummary } from "./screens/JourneySummary";
import { StartScreen } from "./screens/StartScreen";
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
  | { name: "map" };

function Screens({ storage }: { storage: DeviceStorage }) {
  const { state, dispatch } = useJourney();
  const [screen, setScreen] = useState<Screen>({ name: "start" });
  const [name, setName] = useState(() => storage.lastName());
  const [menuOpen, setMenuOpen] = useState(false);
  const menuButtonRef = useRef<HTMLButtonElement>(null);
  const content = useContent();
  /** Story 3.2: "See your journey" pressed on the Can't-continue sheet. */
  const [endSeen, setEndSeen] = useState(false);
  /** Story 3.2: the Call home sheet opened by itself at this place. */
  const [callHomeAutoShownAt, setCallHomeAutoShownAt] =
    useState<PlaceId | null>(null);

  function beginJourney() {
    setEndSeen(false);
    setCallHomeAutoShownAt(null);
    dispatch(startJourney({ name }));
    setScreen({ name: "starting" });
  }

  function onNewJourney() {
    const normalized = normalizeName(name);
    storage.setLastName(normalized.nameGiven ? normalized.travellerName : "");
    if (storage.introSeen()) beginJourney();
    else setScreen({ name: "intro", variant: "firstVisit" });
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
    case "start":
      return (
        <StartScreen
          name={name}
          onNameChange={setName}
          onNewJourney={onNewJourney}
          onHowToPlay={() => setScreen({ name: "intro", variant: "fromStart" })}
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
    case "map": {
      const ended = state.game !== null && state.game.outcome !== null;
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
        setScreen({ name: "start" });
      };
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
              callHomeAutoShownAt={callHomeAutoShownAt}
              onCallHomeAutoShown={setCallHomeAutoShownAt}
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
  return (
    <ContentProvider>
      <JourneyProvider>
        <Screens storage={deviceStorage} />
      </JourneyProvider>
    </ContentProvider>
  );
}
