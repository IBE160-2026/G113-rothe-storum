// Map screen (Story 1.6; FR-3, FR-4, UX-DR2 – UX-DR4, NFR-4, NFR-5). The Map
// is the root while a journey runs (EXPERIENCE → IA, Navigation model).
// - Top bar (logo, menu), status chips and passport strip (StatusBar).
// - Simple SVG world map (WorldMap; MVP option A, see spec-1-6).
// - Resting panel with destination chips, the complete non-map path.
// - Route sheet for the chosen destination. Esc, ×, scrim and browser Back
//   close it, and focus returns to the control that opened it; a pointer-only
//   map marker hands focus to the same city's chip.
// Every route value comes from routesFrom(), and the money and day after a
// trip from travelPreview() (#71) (AD-3).
// Story 1.7: confirming a trip dispatches `travel` (apply decides, AD-2) and
// closes the sheet through history (#65); focus goes to the Map headline, as
// the chips now list routes from the new place. The status chips, strip and
// map follow the new game state. A trip that ends the journey leaves the Map
// for the Journey summary (App, Story 3.3).
// Story 2.3: a trip to a destination opens the Arrival fact card (FR-5); at
// a destination the city-day card sits above the resting panel, and "About
// {city}" reopens the fact card in read mode. "Plan the day" (on either)
// leaves the Map through `onPlanDay` (City day, Story 2.4). All of the Map's
// sheets share one useBackToClose, so the late popstate of the route sheet
// that a trip closes cannot close the arrival card that replaces it (the
// deferred push from the #73 review, finding 1).
// Story 2.5: the passport strip is a button that opens the Passport on the
// Stamps tab (`onOpenPassport`); the App returns focus to it on the way back.
import { useEffect, useRef, useState, type Ref } from "react";
import { flushSync } from "react-dom";
import { useContent } from "../../app/content";
import { useJourney } from "../../app/store";
import { apply, travel } from "../../rules/apply";
import {
  cityDayStatus,
  daysTotal,
  routesFrom,
  travelPreview,
} from "../../rules/queries";
import type { PlaceId, TransportMode } from "../../rules/types";
import { CityDayCard } from "../components/CityDayCard";
import { Logo } from "../components/Logo";
import { RestingPanel } from "../components/RestingPanel";
import { StatusBar } from "../components/StatusBar";
import { WorldMap } from "../components/WorldMap";
import { copy } from "../copy";
import { dayLabel } from "../dayLabel";
import { useBackToClose } from "../hooks/useBackToClose";
import { useDocumentTitle } from "../hooks/useDocumentTitle";
import { ArrivalSheet, type ArrivalTrip } from "../sheets/ArrivalSheet";
import { RouteSheet } from "../sheets/RouteSheet";
import controls from "../styles/controls.module.css";
import styles from "./MapScreen.module.css";

interface Props {
  onOpenMenu: () => void;
  /** The menu button, so focus can return to it when the menu closes. */
  menuButtonRef: Ref<HTMLButtonElement>;
  /** True while the menu sheet is open over the screen. */
  inert: boolean;
  /** "Plan the day": opens City day (Story 2.4). */
  onPlanDay?: () => void;
  /** The passport strip: opens the Passport on the Stamps tab (Story 2.5). */
  onOpenPassport?: () => void;
  /** The strip button, so focus can return to it from the Passport. */
  passportButtonRef?: Ref<HTMLButtonElement>;
}

/** The one sheet open over the Map, if any. */
type Sheet =
  | { kind: "route"; to: PlaceId }
  | { kind: "arrival"; trip: ArrivalTrip }
  | { kind: "about" };

export function MapScreen({
  onOpenMenu,
  menuButtonRef,
  inert,
  onPlanDay,
  onOpenPassport,
  passportButtonRef,
}: Props) {
  const content = useContent();
  const { state, dispatch } = useJourney();
  const game = state.game;
  const headingRef = useRef<HTMLHeadingElement>(null);
  const mainRef = useRef<HTMLElement>(null);
  const openerRef = useRef<HTMLElement | null>(null);
  const [sheet, setSheet] = useState<Sheet | null>(null);

  function closeSheet() {
    // Commit first: until then the Map is inert and ignores focus().
    flushSync(() => setSheet(null));
    openerRef.current?.focus();
  }

  const back = useBackToClose(closeSheet);

  useEffect(() => {
    headingRef.current?.focus();
  }, []);
  useDocumentTitle(copy.titles.map);

  if (game === null) return null;

  const routes = routesFrom(game, content);
  const names = new Map<PlaceId, string>([
    [content.home.id, content.home.name],
    ...content.destinations.map((d): [PlaceId, string] => [d.id, d.name]),
  ]);
  const nameOf = (id: PlaceId) => names.get(id) ?? id;
  const here = nameOf(game.position);
  const openRoute =
    sheet?.kind === "route" ? routes.find((r) => r.to === sheet.to) : undefined;
  const destination = content.destinations.find((d) => d.id === game.position);
  const cityDay = cityDayStatus(game, content);
  const stampedHere = game.stamps.some((s) => s.id === game.position);
  const total = daysTotal(game, content);

  function open(to: PlaceId, opener: HTMLElement | null) {
    openerRef.current = opener;
    back.open();
    setSheet({ kind: "route", to });
  }

  function openAbout(opener: HTMLElement) {
    openerRef.current = opener;
    back.open();
    setSheet({ kind: "about" });
  }

  /**
   * "Plan the day" on the arrival card: close it silently, then leave once
   * its back() has popped, so City day's own history entry is not the one
   * that late popstate removes (Story 2.4, UX-DR2).
   */
  function planDay() {
    back.close({ silent: true });
    flushSync(() => setSheet(null));
    back.whenSettled(() => onPlanDay?.());
  }

  function requestClose() {
    if (!back.close()) closeSheet();
  }

  /**
   * Commits the trip. Only available options can be confirmed, and they are
   * exactly what `apply` accepts (routesFrom shares its check, AD-3).
   */
  function confirmTravel(to: PlaceId, mode: TransportMode) {
    if (game === null) return;
    const option = openRoute?.options.find((o) => o.mode === mode);
    const toHome = to === content.home.id;
    // #83 review (Christian, finding 1): the same check as the reducer
    // (apply, AD-3), so the arrival card opens only for a trip the rules
    // accept. A rejected trip must not leave the Map inert with no sheet, or
    // show an arrival card for a trip that did not happen.
    const accepted = apply(game, travel({ to, mode }), content).ok;
    const arrival: ArrivalTrip | null =
      accepted && !toHome && option !== undefined
        ? { mode, from: here, days: option.days, price: option.price }
        : null;
    openerRef.current = headingRef.current;
    // Pop the sheet's history entry (#65), then close at once: after the
    // trip the route is gone, so waiting for popstate would leave the Map
    // inert and focus nowhere in between. Silent: the late popstate must not
    // close again or move focus (#73 review, finding 2).
    back.close({ silent: true });
    flushSync(() => {
      dispatch(travel({ to, mode }));
      // Story 2.3: a trip to a destination opens the arrival card at once.
      setSheet(arrival ? { kind: "arrival", trip: arrival } : null);
    });
    // A trip that ends the journey has replaced the Map (refs are null).
    if (headingRef.current === null) return;
    if (arrival === null) headingRef.current.focus();
    // The arrival card's entry; pushed after the route sheet's popstate.
    else back.open();
  }

  return (
    <>
      <main
        ref={mainRef}
        className={styles.screen}
        inert={inert || sheet !== null}
      >
        <div className={styles.topBar}>
          <Logo />
          <button
            ref={menuButtonRef}
            type="button"
            className={controls.iconButton}
            aria-label={copy.menu.open}
            aria-haspopup="dialog"
            onClick={onOpenMenu}
          >
            <svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true">
              <path
                d="M4 7h16M4 12h16M4 17h16"
                stroke="currentColor"
                strokeWidth="2"
                strokeLinecap="round"
              />
            </svg>
          </button>
        </div>
        <h1 ref={headingRef} tabIndex={-1} className={controls.visuallyHidden}>
          {copy.map.heading}
        </h1>
        <p className={controls.visuallyHidden}>{copy.map.srWhere(here)}</p>
        <StatusBar
          game={game}
          onOpenPassport={onOpenPassport}
          passportButtonRef={passportButtonRef}
        />
        <WorldMap
          content={content}
          game={game}
          routes={routes}
          onSelect={(to) =>
            open(
              to,
              mainRef.current?.querySelector<HTMLElement>(
                `[data-chip="${to}"]`,
              ) ?? null,
            )
          }
        />
        {destination && (
          <CityDayCard
            city={destination.name}
            cityDay={cityDay}
            stamped={stampedHere}
            money={game.money}
            onPlanDay={onPlanDay}
            onAbout={openAbout}
          />
        )}
        <RestingPanel
          place={here}
          routes={routes}
          nameOf={nameOf}
          homeId={content.home.id}
          onOpen={open}
        />
      </main>
      {openRoute && (
        <RouteSheet
          key={openRoute.to}
          route={openRoute}
          fromName={here}
          toName={nameOf(openRoute.to)}
          toIsHome={openRoute.to === content.home.id}
          toStamped={game.stamps.some((s) => s.id === openRoute.to)}
          money={game.money}
          daysUsed={game.daysUsed}
          daysTotal={daysTotal(game, content)}
          previewOf={(mode) => travelPreview(game, openRoute.to, mode, content)}
          stamps={game.stamps.length}
          goalStamps={content.config.goalStamps}
          onRequestClose={requestClose}
          onConfirm={(mode) => confirmTravel(openRoute.to, mode)}
        />
      )}
      {destination &&
        (sheet?.kind === "arrival" || sheet?.kind === "about") && (
          <ArrivalSheet
            mode={sheet.kind === "arrival" ? "arrival" : "read"}
            city={destination.name}
            fact={destination.fact}
            cityDay={cityDay}
            stamped={stampedHere}
            day={dayLabel(game.daysUsed, total)}
            daysTotal={total}
            money={game.money}
            trip={sheet.kind === "arrival" ? sheet.trip : undefined}
            onPlanDay={onPlanDay ? planDay : undefined}
            onClose={requestClose}
          />
        )}
    </>
  );
}
