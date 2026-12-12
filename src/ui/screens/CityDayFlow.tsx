// City day → Day complete (Story 2.4). The one place that connects the two
// screens to the store: "End the day" dispatches `spendCityDay` and `apply`
// decides (AD-2). Once the game state has changed, the day was accepted and
// Day complete shows the result; a rejected day leaves the state unchanged and
// City day stays, with its draft. The App opens this flow from "Plan the day"
// (Story 2.3) and returns to the Map with `onDone`, also on Esc; the App
// handles browser Back (one history entry for the flow).
// Story 2.5: "View album" on Day complete opens the Passport on the Album
// tab here, not in the App, so `before` survives and "‹ Map", Esc and Back
// return to the same Day complete (spec-2-5, Design Notes). The Passport has
// its own history entry above the flow's; Day complete stays mounted but
// hidden under it, and focus returns to "View album".
import { useEffect, useRef, useState } from "react";
import { flushSync } from "react-dom";
import { useJourney } from "../../app/store";
import { spendCityDay } from "../../rules/apply";
import type { GameState } from "../../rules/types";
import { CityDayScreen } from "./CityDayScreen";
import { useBackToClose } from "../hooks/useBackToClose";
import { DayCompleteScreen } from "./DayCompleteScreen";
import { PassportScreen } from "./PassportScreen";

interface Props {
  /** "‹ Map" on City day and "Back to the map" on Day complete. */
  onDone: () => void;
}

export function CityDayFlow({ onDone }: Props) {
  const { state, dispatch } = useJourney();
  const [before, setBefore] = useState<GameState | null>(null);
  const [passportOpen, setPassportOpen] = useState(false);
  /** Set with the state, read by the Esc listener in the same event. */
  const passportOpenRef = useRef(false);
  const viewAlbumRef = useRef<HTMLButtonElement>(null);
  const onDoneRef = useRef(onDone);
  const game = state.game;

  useEffect(() => {
    onDoneRef.current = onDone;
  });

  function closePassport() {
    passportOpenRef.current = false;
    // Commit first: Day complete is hidden until then and ignores focus().
    flushSync(() => setPassportOpen(false));
    viewAlbumRef.current?.focus();
  }

  const passportBack = useBackToClose(closePassport);

  function openPassport() {
    passportOpenRef.current = true;
    passportBack.open();
    setPassportOpen(true);
  }

  /** "‹ Map" and Esc on the Passport: back to Day complete. */
  function leavePassport() {
    passportBack.close({ silent: true });
    closePassport();
  }

  // Esc returns to the Map from both screens (EXPERIENCE → Back navigation).
  // An open Polaroid sheet stops its own Esc, so it closes first. While the
  // Passport is open, its own Esc goes back to Day complete instead.
  useEffect(() => {
    function onKeyDown(event: KeyboardEvent) {
      if (passportOpenRef.current) return;
      if (event.key === "Escape") onDoneRef.current();
    }
    document.addEventListener("keydown", onKeyDown);
    return () => document.removeEventListener("keydown", onKeyDown);
  }, []);

  if (game === null) return null;

  if (before !== null && game !== before) {
    return (
      <>
        <DayCompleteScreen
          before={before}
          game={game}
          onDone={onDone}
          onViewAlbum={openPassport}
          viewAlbumRef={viewAlbumRef}
          hidden={passportOpen}
        />
        {passportOpen && (
          <PassportScreen
            game={game}
            initialTab="album"
            onBack={leavePassport}
            backTo="dayComplete"
          />
        )}
      </>
    );
  }
  return (
    <CityDayScreen
      game={game}
      onBack={onDone}
      onEnd={(sightIds) => {
        setBefore(game);
        dispatch(spendCityDay({ sightIds }));
      }}
    />
  );
}
