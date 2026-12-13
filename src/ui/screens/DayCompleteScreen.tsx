// Day complete (Story 2.4; FR-10, FR-22, UX-DR6, UX-DR7; EXPERIENCE → Day
// complete, Motion → Stamp lands, Copy → dc.*; DESIGN → Day complete; mockup
// city-day CD2). Shown after an accepted `spendCityDay`. Everything comes from
// the game state before and after the city day, which the rules decided:
// - First city day here (a new stamp): the 96 px stamp lands (at most 600 ms,
//   skipped with reduced motion, `aria-hidden`); the focused headline
//   announces it. Repeat visit: no stamp moment and the repeat copy.
// - The summary card: spent today (the stay from cityDayStatus() before the
//   day, plus the new album entries' prices), money left, the day now.
// - "New in album": one Polaroid per new album entry, which opens the
//   Polaroid sheet; omitted when no sight was chosen.
// - Story 2.5: "View album" opens the Passport on the Album tab, which the
//   flow shows over this screen while it stays mounted (hidden), so the
//   stamp moment does not replay on the way back.
// Not here: the stamp's rest angle from `stampAngle` (#78 part 2, #101).
import { useEffect, useRef, useState, type Ref } from "react";
import { useContent } from "../../app/content";
import { cityDayStatus, daysRemaining, daysTotal } from "../../rules/queries";
import type { GameState } from "../../rules/types";
import { Polaroid, resolveAlbumEntry } from "../components/Polaroid";
import { Stamp } from "../components/Stamp";
import { StatusBar } from "../components/StatusBar";
import { copy } from "../copy";
import { dayLabel } from "../dayLabel";
import { useDocumentTitle } from "../hooks/useDocumentTitle";
import { usePolaroidSheet } from "../hooks/usePolaroidSheet";
import controls from "../styles/controls.module.css";
import styles from "./DayCompleteScreen.module.css";

interface Props {
  /** The game state before the city day. */
  before: GameState;
  /** The game state after it. */
  game: GameState;
  /** "Back to the map". */
  onDone: () => void;
  /** "View album": opens the Passport on the Album tab (Story 2.5). */
  onViewAlbum?: () => void;
  /** The "View album" button, so focus can return to it. */
  viewAlbumRef?: Ref<HTMLButtonElement>;
  /** True while the Passport is shown over this screen. */
  hidden?: boolean;
}

export function DayCompleteScreen({
  before,
  game,
  onDone,
  onViewAlbum,
  viewAlbumRef,
  hidden = false,
}: Props) {
  const content = useContent();
  const headingRef = useRef<HTMLHeadingElement>(null);
  const polaroid = usePolaroidSheet();
  // The stamp lands once: a hidden screen that is shown again would restart
  // a CSS animation, so the class goes once it has ended.
  const [landed, setLanded] = useState(false);

  useEffect(() => {
    headingRef.current?.focus();
  }, []);
  useDocumentTitle(copy.titles.dayComplete);

  const destination = content.destinations.find((d) => d.id === game.position);
  if (destination === undefined) return null;
  const city = destination.name;
  const goal = content.config.goalStamps;
  const stamps = game.stamps.length;
  const firstDay = stamps > before.stamps.length;
  const stay = cityDayStatus(before, content).stayPrice ?? 0;
  const newEntries = game.album.slice(before.album.length);
  const prints = newEntries
    .map((entry) => ({ entry, print: resolveAlbumEntry(entry, content) }))
    .filter((p) => p.print !== null);
  const sights = prints.map(({ print }) => ({
    name: print?.sight.name ?? "",
    price: print?.sight.price ?? 0,
  }));
  const total = daysTotal(game, content);

  return (
    <>
      <main className={styles.screen} inert={polaroid.isOpen} hidden={hidden}>
        <StatusBar game={game} />

        <div className={styles.landed}>
          {firstDay && (
            <div
              className={landed ? styles.stampLanded : styles.stamp}
              aria-hidden="true"
              onAnimationEnd={() => setLanded(true)}
            >
              <Stamp
                code={destination.iata}
                label={copy.dayComplete.titleFirst(city)}
                size={96}
              />
            </div>
          )}
          {/* On a first day the headline already announces the stamp to a
              screen reader (titleFirstSr), so the eyebrow is hidden from it:
              VoiceOver read the sentence twice (UJ-1 pass, 2026-12-12). */}
          <p className={styles.eyebrow} aria-hidden={firstDay || undefined}>
            {firstDay
              ? copy.dayComplete.eyebrowFirst(city)
              : copy.dayComplete.eyebrowRepeat}
          </p>
          <h1 ref={headingRef} tabIndex={-1} className={styles.title}>
            {firstDay
              ? copy.dayComplete.titleFirst(city)
              : copy.dayComplete.titleRepeat(city)}
            {firstDay && (
              <span className={controls.visuallyHidden}>
                {copy.dayComplete.titleFirstSr(city, stamps, goal)}
              </span>
            )}
          </h1>
          <p className={styles.lede}>
            {!firstDay
              ? copy.dayComplete.ledeRepeat
              : stamps >= goal
                ? copy.dayComplete.ledeFifth(goal)
                : copy.dayComplete.ledeFirst(stamps, goal)}
          </p>
        </div>

        <dl className={styles.summary}>
          <div className={styles.row}>
            <dt>
              {copy.dayComplete.spent}
              <small>{copy.dayComplete.spentDetail(stay, sights)}</small>
            </dt>
            <dd>{copy.dayComplete.amount(before.money - game.money)}</dd>
          </div>
          <div className={styles.row}>
            <dt>{copy.dayComplete.moneyLeft}</dt>
            <dd>{copy.dayComplete.amount(game.money)}</dd>
          </div>
          <div className={styles.row}>
            <dt>
              {copy.dayComplete.now}
              <small>
                {copy.dayComplete.daysLeft(daysRemaining(game, content))}
              </small>
            </dt>
            <dd>{copy.dayComplete.day(dayLabel(game.daysUsed, total))}</dd>
          </div>
        </dl>

        {prints.length > 0 && (
          <section
            className={styles.album}
            aria-labelledby="day-complete-album"
          >
            <h2 id="day-complete-album" className={styles.eyebrow}>
              {copy.dayComplete.newInAlbum}
            </h2>
            <div className={styles.prints}>
              {prints.map(({ entry, print }, i) =>
                print === null ? null : (
                  <Polaroid
                    key={entry.id}
                    {...print}
                    size="dayComplete"
                    tilt={i % 2 === 0 ? "left" : "right"}
                    onOpen={(el) => polaroid.open(entry, el)}
                  />
                ),
              )}
            </div>
          </section>
        )}

        <div className={styles.foot}>
          <button type="button" className={controls.primary} onClick={onDone}>
            {copy.dayComplete.backToMap}
          </button>
          {onViewAlbum && (
            <button
              ref={viewAlbumRef}
              type="button"
              className={`${controls.textLink} ${styles.viewAlbum}`}
              onClick={() => {
                // Hiding the screen cancels a running land animation, so
                // `animationend` may never come: mark it landed first.
                setLanded(true);
                onViewAlbum();
              }}
            >
              {copy.dayComplete.viewAlbum}
            </button>
          )}
        </div>
      </main>
      {polaroid.sheet}
    </>
  );
}
