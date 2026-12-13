// Passport (Story 2.5; FR-1, FR-3, FR-10, FR-22, UX-DR1; EXPERIENCE →
// Passport, Stamp page, Tabs, Polaroid, Empty album, Empty stamps; DESIGN →
// Passport cover → Passport screen cover, Stamp page, Tabs; mockups
// screens-core P1, P2). A read-only screen: everything comes from the game
// state and content; nothing is dispatched (FR-22, Decision G).
// - Top row as City day (D4): "‹ Map" and the status line, no logo or menu.
// - Cover: the mode, the traveller name (FR-1, "Traveller" by default), the
//   count and the goal line. The mode is the focused `h1`.
// - Tabs (EXPERIENCE → Tabs): `tablist`, `aria-selected`, `aria-controls`,
//   arrow keys, Home and End. Opens on the tab the opener asked for.
// - Stamps: 80 px stamps in earn order with city and "Day N", then numbered
//   72 px slots with "Empty"; the next one says "Next city day". 0° until
//   #101 adds the stamp angle.
// - Album: one Polaroid per album entry, in album order, each opening the
//   Polaroid sheet; an entry whose sight is not in content is skipped. The
//   wide empty tile always ends the list (mockup P2); on an empty album it
//   is all there is.
// The opener handles "‹ Map", Esc and browser Back (`onBack`); an open
// Polaroid sheet stops its own Esc, so only the sheet closes.
import { useEffect, useRef, useState, type KeyboardEvent } from "react";
import { useContent } from "../../app/content";
import { daysTotal } from "../../rules/queries";
import type { GameState } from "../../rules/types";
import { Icon } from "../components/Icon";
import {
  EmptyPolaroid,
  Polaroid,
  resolveAlbumEntry,
} from "../components/Polaroid";
import { Stamp, StampSlot } from "../components/Stamp";
import { copy } from "../copy";
import { dayLabel } from "../dayLabel";
import { usePolaroidSheet } from "../hooks/usePolaroidSheet";
import controls from "../styles/controls.module.css";
import styles from "./PassportScreen.module.css";

export type PassportTab = "stamps" | "album";

const TABS: readonly PassportTab[] = ["stamps", "album"];

interface Props {
  game: GameState;
  /** The tab the opener asked for: the strip opens Stamps, the rest Album. */
  initialTab: PassportTab;
  /** "‹ Map" and Esc: back to the screen the Passport was opened from. */
  onBack: () => void;
  /**
   * Where "‹" returns to, for its label: the Map ("‹ Map", the default) or
   * Day complete ("‹ Back"). From Day complete the button returns there, so
   * "Map" promised the wrong screen (#194, README run 2026-12-12).
   */
  backTo?: "map" | "dayComplete";
}

export function PassportScreen({
  game,
  initialTab,
  onBack,
  backTo = "map",
}: Props) {
  const content = useContent();
  const [tab, setTab] = useState<PassportTab>(initialTab);
  const headingRef = useRef<HTMLHeadingElement>(null);
  const tabRefs = useRef<Record<PassportTab, HTMLButtonElement | null>>({
    stamps: null,
    album: null,
  });
  const onBackRef = useRef(onBack);
  const polaroid = usePolaroidSheet();

  useEffect(() => {
    onBackRef.current = onBack;
  });

  useEffect(() => {
    headingRef.current?.focus();
    const previous = document.title;
    document.title = copy.passport.pageTitle;
    return () => {
      document.title = previous;
    };
  }, []);

  // Esc acts as Back (EXPERIENCE → Back navigation). The Polaroid sheet
  // stops its own Esc, so it never reaches this listener.
  useEffect(() => {
    function onKeyDown(event: globalThis.KeyboardEvent) {
      if (event.key === "Escape") onBackRef.current();
    }
    document.addEventListener("keydown", onKeyDown);
    return () => document.removeEventListener("keydown", onKeyDown);
  }, []);

  const total = daysTotal(game, content);
  const goal = content.config.goalStamps;
  const stamps = game.stamps.length;
  const byId = new Map(content.destinations.map((d) => [d.id, d]));
  const prints = game.album.flatMap((entry) => {
    const print = resolveAlbumEntry(entry, content);
    return print === null ? [] : [{ entry, print }];
  });
  const slots = Math.max(goal, stamps);
  const counts: Record<PassportTab, number> = {
    stamps,
    album: prints.length,
  };

  function select(next: PassportTab) {
    setTab(next);
    tabRefs.current[next]?.focus();
  }

  function onTabKeyDown(event: KeyboardEvent<HTMLDivElement>) {
    const i = TABS.indexOf(tab);
    const last = TABS.length - 1;
    const to =
      event.key === "ArrowRight"
        ? (i + 1) % TABS.length
        : event.key === "ArrowLeft"
          ? (i + last) % TABS.length
          : event.key === "Home"
            ? 0
            : event.key === "End"
              ? last
              : null;
    if (to === null) return;
    event.preventDefault();
    const next = TABS[to];
    if (next) select(next);
  }

  return (
    <>
      <main className={styles.screen} inert={polaroid.isOpen}>
        <div className={styles.top}>
          <button
            type="button"
            className={`${controls.textLink} ${styles.back}`}
            onClick={onBack}
          >
            <span aria-hidden="true">‹</span>
            {backTo === "dayComplete"
              ? copy.passport.backDayComplete
              : copy.passport.back}
          </button>
          <p className={styles.status}>
            {copy.passport.statusLine(
              dayLabel(game.daysUsed, total),
              total,
              game.money,
            )}
          </p>
        </div>

        <div className={styles.cover}>
          <span className={styles.emblem} aria-hidden="true">
            <Icon name="compass" size={36} />
          </span>
          <div className={styles.coverText}>
            <h1 ref={headingRef} tabIndex={-1} className={styles.mode}>
              {copy.passport.mode[game.mode]}
            </h1>
            <p className={styles.name}>{game.travellerName}</p>
            <p className={styles.count}>
              {copy.passport.count}{" "}
              <b>{copy.passport.countValue(stamps, goal)}</b>
            </p>
            <p className={styles.goal}>
              {copy.passport.goal(goal, content.home.name, total)}
            </p>
          </div>
        </div>

        <div
          className={styles.tabs}
          role="tablist"
          aria-label={copy.passport.tabList}
          onKeyDown={onTabKeyDown}
        >
          {TABS.map((t) => (
            <button
              key={t}
              ref={(el) => {
                tabRefs.current[t] = el;
              }}
              type="button"
              role="tab"
              id={`passport-tab-${t}`}
              aria-selected={tab === t}
              aria-controls={`passport-panel-${t}`}
              tabIndex={tab === t ? 0 : -1}
              className={styles.tab}
              onClick={() => select(t)}
            >
              <Icon name={t === "stamps" ? "stamp" : "photo"} size={16} />
              {copy.passport.tab[t]}
              <span className={styles.badge}>{counts[t]}</span>
            </button>
          ))}
        </div>

        <section
          id="passport-panel-stamps"
          role="tabpanel"
          aria-labelledby="passport-tab-stamps"
          tabIndex={0}
          hidden={tab !== "stamps"}
          className={`${styles.page} ${styles.lined}`}
        >
          <div className={styles.pageHead}>
            <h2>{copy.passport.stampsTitle}</h2>
            <span>{copy.passport.toGo(goal - stamps)}</span>
          </div>
          <ul className={styles.stampGrid}>
            {Array.from({ length: slots }, (_, i) => {
              const stamp = game.stamps[i];
              if (stamp !== undefined) {
                const destination = byId.get(stamp.id);
                const city = destination?.name ?? stamp.id;
                return (
                  <li key={stamp.id} className={styles.cell}>
                    <Stamp
                      code={destination?.iata ?? ""}
                      label={copy.passport.stampLabel(city)}
                      size={80}
                      angle={destination?.stampAngle ?? 0}
                    />
                    <span className={styles.city}>{city}</span>
                    <span className={styles.day}>
                      <Icon name="calendar" size={12} />
                      {copy.passport.stampDay(stamp.day)}
                    </span>
                  </li>
                );
              }
              const next = i === stamps;
              return (
                <li key={`slot-${i}`} className={styles.cell}>
                  <span className={styles.slotBox}>
                    <StampSlot
                      numeral={i + 1}
                      size={72}
                      next={next}
                      label={copy.passport.slotLabel(i + 1)}
                    />
                  </span>
                  <span className={styles.empty}>{copy.passport.empty}</span>
                  {next && (
                    <span className={styles.day}>{copy.passport.next}</span>
                  )}
                </li>
              );
            })}
          </ul>
          <p className={styles.note}>
            <Icon name="info" size={16} />
            {copy.passport.rule}
          </p>
        </section>

        <section
          id="passport-panel-album"
          role="tabpanel"
          aria-labelledby="passport-tab-album"
          tabIndex={0}
          hidden={tab !== "album"}
          className={styles.page}
        >
          <div className={styles.pageHead}>
            <h2>{copy.passport.albumTitle}</h2>
            <span>{copy.passport.photos(prints.length)}</span>
          </div>
          <ul className={styles.albumGrid}>
            {prints.map(({ entry, print }, i) => (
              <li key={entry.id}>
                <Polaroid
                  {...print}
                  size="album"
                  tilt={i % 2 === 0 ? "left" : "right"}
                  onOpen={(el) => polaroid.open(entry, el)}
                />
              </li>
            ))}
            <li className={styles.emptyTile}>
              <EmptyPolaroid />
              <p>{copy.passport.emptyAlbumHint}</p>
            </li>
          </ul>
        </section>
      </main>
      {polaroid.sheet}
    </>
  );
}
