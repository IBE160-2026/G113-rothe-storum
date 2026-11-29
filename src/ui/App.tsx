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
import { useEffect, useRef, useState } from "react";
import { flushSync } from "react-dom";
import { ContentProvider } from "../app/content";
import { createDeviceStorage, type DeviceStorage } from "../app/storage";
import { JourneyProvider, useJourney } from "../app/store";
import { startJourney } from "../rules/apply";
import { normalizeName } from "../rules/journey";
import { IntroScreen, type IntroVariant } from "./screens/IntroScreen";
import { CityDayFlow } from "./screens/CityDayFlow";
import { MapScreen } from "./screens/MapScreen";
import { JourneySummary } from "./screens/JourneySummary";
import { StartScreen } from "./screens/StartScreen";
import { useBackToClose } from "./hooks/useBackToClose";
import { MenuSheet } from "./sheets/MenuSheet";

type Screen =
  | { name: "start" }
  | { name: "intro"; variant: IntroVariant }
  /** `startJourney` was dispatched; resolved to "map" or "start" next render. */
  | { name: "starting" }
  | { name: "map" }
  /** Story 2.4: City day → Day complete, opened by "Plan the day". */
  | { name: "cityDay" };

function Screens({ storage }: { storage: DeviceStorage }) {
  const { state, dispatch } = useJourney();
  const [screen, setScreen] = useState<Screen>({ name: "start" });
  const [name, setName] = useState(() => storage.lastName());
  const [menuOpen, setMenuOpen] = useState(false);
  const menuButtonRef = useRef<HTMLButtonElement>(null);
  // Story 2.4: City day and Day complete are screens with one history entry,
  // so browser Back and Esc return to the Map (EXPERIENCE → Back navigation).
  const cityDayBack = useBackToClose(() => setScreen({ name: "map" }));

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

  function beginJourney() {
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
    case "map":
    case "cityDay": {
      const howToPlay = () => {
        setMenuOpen(false);
        setScreen({ name: "intro", variant: "inJourney" });
      };
      const toStart = () => {
        setMenuOpen(false);
        setScreen({ name: "start" });
      };
      // Story 2.4: "‹ Map" and "Back to the map" return to the Map, which
      // focuses its headline when it mounts. Once the rules end the journey
      // (also by a city day), the Journey summary replaces both (Story 3.3).
      if (screen.name === "cityDay" && !ended) {
        return <CityDayFlow onDone={leaveCityDay} />;
      }
      return (
        <>
          {state.game !== null && ended ? (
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
              inert={menuOpen}
              onPlanDay={openCityDay}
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
