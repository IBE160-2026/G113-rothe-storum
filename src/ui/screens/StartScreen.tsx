// Start screen (FR-1; EXPERIENCE → IA → Start screen, mockups S1 and X1a).
// Logo, tagline, optional name, "New journey" and "How to play". The screen
// only reports what the player chose; App decides where to go next.
// Story 6.1 (FR-20, mockups X1b and X1c):
// - With a saved journey: "Welcome back", the read-only Saved journey card,
//   "Continue journey" (primary) and "New journey" with the line "Starting
//   over replaces this journey. We'll ask first." "New journey" replaces the
//   buttons with the Confirm block (focus on its title, never on a button);
//   "Keep my journey" brings the buttons back, "Start over" is App's.
// - `notice` "unreadable": an info banner, inserted into a polite live region
//   after the first paint so it is announced; it stays until dismissed or a
//   journey starts. `notice` "storageOff": one calm line.
import { useEffect, useRef, useState } from "react";
import { dayLabel } from "../dayLabel";
import { daysTotal } from "../../rules/queries";
import type { Content, GameState, JourneyMode } from "../../rules/types";
import { Icon } from "../components/Icon";
import { Logo } from "../components/Logo";
import { NameField } from "../components/NameField";
import { Stamp, StampSlot } from "../components/Stamp";
import { copy } from "../copy";
import { useDocumentTitle } from "../hooks/useDocumentTitle";
import controls from "../styles/controls.module.css";
import styles from "./StartScreen.module.css";

/** What the Saved journey card shows, read from the game and the content. */
export interface SavedSummary {
  mode: JourneyMode;
  /** As on the passport: "Traveller" when no name was given. */
  travellerName: string;
  /** For `{journeyRef}`: the name only when one was given. */
  givenName: string | null;
  city: string;
  /** The "Day X" label (dayLabel). */
  day: number;
  total: number;
  money: number;
  stamps: { code: string; label: string; angle: number }[];
  goal: number;
}

/** The card's values for a saved game; every number comes from the game. */
export function savedSummary(game: GameState, content: Content): SavedSummary {
  const total = daysTotal(game, content);
  const destinations = new Map(content.destinations.map((d) => [d.id, d]));
  const city =
    game.position === content.home.id
      ? content.home.name
      : (destinations.get(game.position)?.name ?? game.position);
  return {
    mode: game.mode,
    travellerName: game.travellerName,
    givenName: game.nameGiven ? game.travellerName : null,
    city,
    day: dayLabel(game.daysUsed, total),
    total,
    money: game.money,
    stamps: game.stamps.map((stamp) => {
      const dest = destinations.get(stamp.id);
      return {
        code: dest?.iata ?? stamp.id.slice(0, 3).toUpperCase(),
        label: copy.sum.passport.stamp(dest?.name ?? stamp.id),
        angle: dest?.stampAngle ?? 0,
      };
    }),
    goal: content.config.goalStamps,
  };
}

interface Props {
  name: string;
  onNameChange: (name: string) => void;
  onNewJourney: () => void;
  onHowToPlay: () => void;
  /** Story 6.1: a valid saved journey; shows the card instead of the form. */
  saved?: SavedSummary;
  onContinue?: () => void;
  /** "Start over" in the confirm: App removes the save and shows the form. */
  onStartOver?: () => void;
  notice?: "unreadable" | "storageOff";
  onDismissNotice?: () => void;
}

export function StartScreen({
  name,
  onNameChange,
  onNewJourney,
  onHowToPlay,
  saved,
  onContinue,
  onStartOver,
  notice,
  onDismissNotice,
}: Props) {
  useDocumentTitle(copy.start.title);
  const [confirming, setConfirming] = useState(false);
  const confirmTitleRef = useRef<HTMLHeadingElement>(null);
  const newJourneyRef = useRef<HTMLButtonElement>(null);
  const formRef = useRef<HTMLFormElement>(null);
  // The banner goes into the live region after the first paint (EXPERIENCE →
  // Info banner), so screen readers announce it.
  const [bannerPainted, setBannerPainted] = useState(false);
  const focusAfter = useRef<"confirm" | "newJourney" | "name" | null>(null);
  const hadSaved = useRef(saved !== undefined);

  useEffect(() => {
    if (notice !== "unreadable") return;
    const frame = requestAnimationFrame(() => setBannerPainted(true));
    return () => cancelAnimationFrame(frame);
  }, [notice]);

  // Focus after the confirm opens or closes, and after "Start over" (the
  // card is gone, so focus goes to the name field of the form).
  useEffect(() => {
    if (hadSaved.current && saved === undefined) focusAfter.current = "name";
    hadSaved.current = saved !== undefined;
    const target = focusAfter.current;
    focusAfter.current = null;
    if (target === "confirm") confirmTitleRef.current?.focus();
    else if (target === "newJourney") newJourneyRef.current?.focus();
    else if (target === "name")
      formRef.current?.querySelector("input")?.focus();
  }, [confirming, saved]);

  const showBanner = notice === "unreadable" && bannerPainted;

  return (
    <main className={styles.screen}>
      {/* Rendered only with an unreadable save, empty at first (no gap on a
          normal Start); the banner is added after the first paint. */}
      {notice === "unreadable" && (
        <div className={styles.live} role="status">
          {showBanner && (
            <div className={styles.banner}>
              <Icon name="restart" size={20} className={styles.bannerIcon} />
              <p className={styles.bannerText}>
                {copy.start.unreadable.text}{" "}
                <strong>{copy.start.unreadable.fresh}</strong>
              </p>
              <button
                type="button"
                className={controls.iconButton}
                aria-label={copy.start.unreadable.dismiss}
                onClick={() => {
                  onDismissNotice?.();
                  // The button removes itself; focus goes to the name field
                  // instead of falling to <body>.
                  formRef.current?.querySelector("input")?.focus();
                }}
              >
                <Icon name="close" size={20} />
              </button>
            </div>
          )}
        </div>
      )}
      <h1 className={styles.title}>
        <Logo size="large" />
        <span className={controls.visuallyHidden}>{copy.start.title}</span>
      </h1>
      <p className={styles.tagline}>{copy.start.tagline}</p>
      {saved ? (
        <div className={styles.form}>
          <p className={styles.eyebrow}>{copy.start.welcomeBack}</p>
          <SavedCard saved={saved} />
          {confirming ? (
            <div
              className={styles.confirm}
              role="group"
              aria-labelledby="start-confirm-title"
              aria-describedby="start-confirm-body"
            >
              <h2
                id="start-confirm-title"
                ref={confirmTitleRef}
                tabIndex={-1}
                className={styles.confirmTitle}
              >
                {copy.menu.confirm.title}
              </h2>
              <p id="start-confirm-body" className={styles.confirmBody}>
                {copy.menu.confirm.body(
                  copy.menu.confirm.journeyRef(saved.givenName),
                  saved.city,
                  saved.day,
                  saved.stamps.length,
                )}
              </p>
              <button
                type="button"
                className={controls.primary}
                onClick={() => {
                  focusAfter.current = "newJourney";
                  setConfirming(false);
                }}
              >
                {copy.menu.confirm.keep}
              </button>
              <button
                type="button"
                className={styles.secondary}
                onClick={onStartOver}
              >
                {copy.menu.confirm.startOver}
              </button>
            </div>
          ) : (
            <>
              <button
                type="button"
                className={controls.primary}
                onClick={onContinue}
              >
                {copy.start.continueJourney}
              </button>
              <button
                ref={newJourneyRef}
                type="button"
                className={styles.secondary}
                onClick={() => {
                  focusAfter.current = "confirm";
                  setConfirming(true);
                }}
              >
                <Icon name="restart" size={18} />
                {copy.start.newJourney}
              </button>
              <p className={styles.consequence}>
                {copy.start.replaces} <strong>{copy.start.askFirst}</strong>
              </p>
            </>
          )}
        </div>
      ) : (
        <form
          ref={formRef}
          className={styles.form}
          onSubmit={(event) => {
            event.preventDefault();
            onNewJourney();
          }}
        >
          <NameField value={name} onChange={onNameChange} />
          <button type="submit" className={controls.primary}>
            {copy.start.newJourney}
          </button>
        </form>
      )}
      {notice === "storageOff" && (
        <p className={styles.storageOff}>{copy.start.storageOff}</p>
      )}
      <button type="button" className={controls.textLink} onClick={onHowToPlay}>
        {copy.start.howToPlay}
      </button>
    </main>
  );
}

/** The read-only Saved journey card (DESIGN → Saved journey card [EXT]). */
function SavedCard({ saved }: { saved: SavedSummary }) {
  const n = saved.stamps.length;
  return (
    <div
      className={styles.card}
      role="group"
      aria-label={copy.start.saved.label(
        saved.travellerName,
        copy.start.saved.modeWord[saved.mode],
        saved.day,
        saved.total,
        saved.city,
        saved.money,
        n,
        saved.goal,
      )}
    >
      <div
        className={
          saved.mode === "nomad" ? styles.bandNomad : styles.bandExplorer
        }
        aria-hidden="true"
      >
        <span className={styles.bandMode}>
          <Icon name="compass" size={12} />
          {copy.sum.passport.mode[saved.mode]}
        </span>
        <span className={styles.bandName}>{saved.travellerName}</span>
        <span className={styles.bandCount}>
          {copy.sum.passport.count(n, saved.goal)}
        </span>
      </div>
      <p className={styles.detail} aria-hidden="true">
        <span className={styles.detailItem}>
          <Icon name="pin" size={16} />
          <b>{saved.city}</b>
        </span>
        <span className={styles.detailItem}>
          <Icon name="calendar" size={16} />
          <span>
            <b>{copy.start.saved.day(saved.day)}</b>
            {" "}
            {copy.start.saved.ofTotal(saved.total)}
          </span>
        </span>
        <span className={styles.detailItem}>
          <Icon name="coin" size={16} />
          <b>{copy.start.saved.money(saved.money)}</b>
        </span>
      </p>
      <div className={styles.slots} aria-hidden="true">
        {Array.from({ length: Math.max(saved.goal, n) }, (_, i) => {
          const stamp = saved.stamps[i];
          return stamp === undefined ? (
            <StampSlot key={`slot-${i}`} numeral={i + 1} size={26} />
          ) : (
            <Stamp
              key={`stamp-${i}`}
              code={stamp.code}
              label={stamp.label}
              angle={stamp.angle}
              size={26}
            />
          );
        })}
        <span className={styles.slotsCount}>
          {copy.start.saved.stamps(n, saved.goal)}
        </span>
      </div>
    </div>
  );
}
