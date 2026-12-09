// Journey summary (Story 3.3; FR-7, FR-11, FR-13, FR-14; EXPERIENCE → Journey
// summary, Copy templates → sum.*; DESIGN → Journey summary). The terminal
// screen once the rules have ended the journey: it only reads what `apply`
// already decided (`outcome`, `failReason`, `calledHome`, stamps, album, days,
// money) and the content; it computes no rule (AD-2, AD-3).
// - The only actions are "New journey", the polaroids (Polaroid sheet) and the
//   reduced menu (D5). No travel, city-day or call-home control.
// - Back is not trapped (D4): it leaves the page, as on the Map, until the
//   navigation story gives both one history strategy.
// - Failed journeys show the Can't-continue sheet first (Story 3.2, App);
//   its "See your journey" opens this screen (D6).
// - Story 5.3 (FR-25, D4): a journey that reached the goal shows its rank
//   title from `rankTitle()` as a second mark, "Rank: {title}", next to the
//   goal line; any other outcome shows none.
import { useEffect, useRef, type Ref } from "react";
import { useContent } from "../../app/content";
import { daysTotal, rankTitle } from "../../rules/queries";
import type { GameState } from "../../rules/types";
import { Icon } from "../components/Icon";
import { Logo } from "../components/Logo";
import {
  EmptyPolaroid,
  Polaroid,
  resolveAlbumEntry,
} from "../components/Polaroid";
import { Stamp, StampSlot } from "../components/Stamp";
import { copy } from "../copy";
import { useDocumentTitle } from "../hooks/useDocumentTitle";
import { usePolaroidSheet } from "../hooks/usePolaroidSheet";
import controls from "../styles/controls.module.css";
import styles from "./JourneySummary.module.css";

interface Props {
  /** An ended journey (`outcome` set by the rules). */
  game: GameState;
  onNewJourney: () => void;
  onOpenMenu: () => void;
  /** The menu button, so focus can return to it when the menu closes. */
  menuButtonRef: Ref<HTMLButtonElement>;
  /** True while the menu sheet is open over the screen. */
  inert: boolean;
}

export function JourneySummary({
  game,
  onNewJourney,
  onOpenMenu,
  menuButtonRef,
  inert,
}: Props) {
  const content = useContent();
  const polaroid = usePolaroidSheet();
  const headingRef = useRef<HTMLHeadingElement>(null);
  // Story 4.3 (#105): the screen's own title.
  useDocumentTitle(copy.titles.journeySummary);

  useEffect(() => {
    headingRef.current?.focus();
  }, []);

  const { config } = content;
  const goal = config.goalStamps;
  const total = daysTotal(game, content);
  const destinations = new Map(content.destinations.map((d) => [d.id, d]));
  const city =
    game.position === content.home.id
      ? content.home.name
      : (destinations.get(game.position)?.name ?? game.position);
  const n = game.stamps.length;
  const reached = game.outcome === "goalReached";
  const failed = game.outcome === "failed";
  const modeWord = copy.sum.modeWord[game.mode];
  const rank = rankTitle(game, content);

  const headline = reached
    ? copy.sum.reached.headline(game.nameGiven ? game.travellerName : null)
    : failed
      ? copy.sum.failed.headline
      : copy.sum.notReached.headline;

  const reason =
    game.failReason === "stranded"
      ? copy.sum.failed.stranded(city)
      : copy.sum.failed.outOfDays(city);
  const lede = reached
    ? copy.sum.reached.lede(game.daysUsed, n, modeWord)
    : failed
      ? copy.sum.failed.lede(reason)
      : game.calledHome
        ? copy.sum.notReached.calledHomeLede(n)
        : copy.sum.notReached.lede(n, Math.max(goal - n, 0));

  // At most one tip, chosen by outcome (EXPERIENCE → Tip, sum.tip).
  const callHomeDays = config.callHome.days;
  const tip = game.calledHome
    ? copy.sum.tip.calledHome
    : game.failReason === "stranded"
      ? copy.sum.tip.stranded(callHomeDays, total - callHomeDays + 1)
      : null;

  const prints = game.album.flatMap((entry) => {
    const print = resolveAlbumEntry(entry, content);
    return print === null ? [] : [{ entry, print }];
  });

  return (
    <>
      <main
        className={styles.screen}
        aria-label={copy.sum.stats.journey(
          game.nameGiven ? game.travellerName : null,
        )}
        inert={inert || polaroid.isOpen}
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

        <p className={styles.eyebrow}>
          {failed ? copy.sum.eyebrow.failed(city) : copy.sum.eyebrow.home}
        </p>
        <div className={styles.headline}>
          <Icon
            name={reached ? "check" : "open"}
            size={30}
            className={reached ? styles.headlineIcon : styles.headlineIconMuted}
          />
          <h1 ref={headingRef} tabIndex={-1} className={styles.title}>
            {headline}
          </h1>
        </div>
        <p className={styles.lede}>{lede}</p>

        <div className={styles.marks}>
          <p
            className={reached ? styles.goalReached : styles.goalNotReached}
            data-goal={reached ? "reached" : "notReached"}
          >
            <Icon name={reached ? "check" : "open"} size={18} />
            {reached ? copy.sum.reached.goal : copy.sum.notReached.goal}
          </p>
          {rank !== null && (
            <p className={styles.rank} data-rank={rank}>
              <Icon name="stamp" size={14} />
              {copy.rank.label(copy.rank.title[rank])}
            </p>
          )}
          {game.calledHome && (
            <p className={styles.calledHome}>
              <Icon name="phone" size={14} />
              {copy.sum.notReached.calledHome}
            </p>
          )}
        </div>

        <div className={styles.passport}>
          <div
            className={
              game.mode === "nomad" ? styles.bandNomad : styles.bandExplorer
            }
          >
            <span className={styles.bandMode}>
              <Icon name="compass" size={12} />
              {copy.sum.passport.mode[game.mode]}
            </span>
            <span className={styles.bandName}>{game.travellerName}</span>
            <span className={styles.bandCount}>
              {copy.sum.passport.count(n, goal)}
            </span>
          </div>
          <ol className={styles.stamps} data-testid="summary-stamps">
            {Array.from({ length: Math.max(goal, n) }, (_, i) => {
              const stamp = game.stamps[i];
              if (stamp === undefined) {
                return (
                  <li
                    key={`slot-${i}`}
                    className={styles.place}
                    aria-hidden="true"
                  >
                    <StampSlot numeral={i + 1} size={50} />
                  </li>
                );
              }
              const dest = destinations.get(stamp.id);
              const name = dest?.name ?? stamp.id;
              return (
                <li key={stamp.id} className={styles.place}>
                  <Stamp
                    code={dest?.iata ?? stamp.id.slice(0, 3).toUpperCase()}
                    label={copy.sum.passport.stamp(name)}
                    angle={dest?.stampAngle ?? 0}
                    size={50}
                  />
                  {/* The stamp's label names the city already. */}
                  <span className={styles.placeName} aria-hidden="true">
                    {name}
                  </span>
                </li>
              );
            })}
          </ol>
        </div>

        <div className={styles.stats}>
          <p className={styles.stat}>
            <Icon name="calendar" size={20} />
            <span>
              <span className={styles.statValue}>
                {copy.sum.stats.daysUsed(game.daysUsed)}
              </span>{" "}
              <span className={styles.statLabel}>
                {copy.sum.stats.ofTotal(total)}
              </span>
            </span>
          </p>
          <p className={styles.stat}>
            <Icon name="coin" size={20} />
            <span>
              <span className={styles.statValue}>
                {copy.sum.stats.money(game.money)}
              </span>{" "}
              <span className={styles.statLabel}>
                {copy.sum.stats.leftOver}
              </span>
            </span>
          </p>
        </div>

        {prints.length === 0 ? (
          <div className={styles.albumEmpty}>
            <EmptyPolaroid text={copy.sum.album} />
          </div>
        ) : (
          <ul className={styles.album}>
            {prints.map(({ entry, print }, i) => (
              <li key={entry.id}>
                <Polaroid
                  {...print}
                  size="summary"
                  tilt={i % 2 === 0 ? "left" : "right"}
                  onOpen={(el) => polaroid.open(entry, el)}
                />
              </li>
            ))}
          </ul>
        )}

        {tip !== null && (
          <p className={styles.tip}>
            <Icon name="info" size={16} />
            <span>{tip}</span>
          </p>
        )}

        <div className={styles.footer}>
          <button
            type="button"
            className={controls.primary}
            onClick={onNewJourney}
          >
            {copy.sum.footer.newJourney}
          </button>
          <p className={styles.footerLine}>
            {copy.sum.footer.line(config.modes.explorer.startMoney)}
          </p>
        </div>
      </main>
      {polaroid.sheet}
    </>
  );
}
