// Status chips and passport strip (FR-3; EXPERIENCE → Status chip, Passport
// strip; DESIGN → Status chip, Passport cover → Slim strip). Values come from
// the game state and the rules queries; the UI only formats them. Not a live
// region: values change only after a committed action.
// Story 2.5 (#79): the strip is drawn from `StampSlot` and `Stamp`: a cover
// tab with the mode word and the count, five 28 px slots or 30 px stamps,
// and on the Map a chevron. On the Map the whole strip is one 46 px button
// that opens the Passport on the Stamps tab (`onOpenPassport`); on City day
// and Day complete it is not a button. Either way its name lists the
// stamped cities (EXPERIENCE → a11y), and the slots are hidden from screen
// readers. Each stamp is drawn at its destination's `stampAngle` (#123).
import type { Ref } from "react";
import { useContent } from "../../app/content";
import { daysRemaining, daysTotal } from "../../rules/queries";
import type { GameState } from "../../rules/types";
import { copy } from "../copy";
import { dayLabel } from "../dayLabel";
import { Icon } from "./Icon";
import { Stamp, StampSlot } from "./Stamp";
import styles from "./StatusBar.module.css";

interface Props {
  game: GameState;
  /** Makes the strip a button that opens the Passport (the Map only). */
  onOpenPassport?: () => void;
  /** The strip button, so focus can return to it from the Passport. */
  passportButtonRef?: Ref<HTMLButtonElement>;
}

export function StatusBar({ game, onOpenPassport, passportButtonRef }: Props) {
  const content = useContent();
  const total = daysTotal(game, content);
  const left = daysRemaining(game, content);
  const day = dayLabel(game.daysUsed, total);
  const goal = content.config.goalStamps;
  const byId = new Map(content.destinations.map((d) => [d.id, d]));
  const stampedCities = game.stamps.map((s) => byId.get(s.id)?.name ?? s.id);
  const stripLabel = copy.status.stripLabel(
    game.stamps.length,
    goal,
    stampedCities,
  );

  const strip = (
    <>
      <span className={styles.stripMode} aria-hidden="true">
        <Icon name="compass" size={14} />
        {copy.status.strip(game.stamps.length, goal)}
      </span>
      <span className={styles.slotRow}>
        <span className={styles.slots} aria-hidden="true">
          {Array.from({ length: goal }, (_, i) => {
            const stamp = game.stamps[i];
            const destination = stamp && byId.get(stamp.id);
            return destination ? (
              <Stamp
                key={i}
                code={destination.iata}
                label={copy.passport.stampLabel(destination.name)}
                size={30}
                angle={destination.stampAngle}
              />
            ) : (
              <StampSlot key={i} numeral={i + 1} size={28} />
            );
          })}
        </span>
        {onOpenPassport && (
          <Icon name="chevron" size={16} className={styles.chevron} />
        )}
      </span>
    </>
  );

  return (
    <div className={styles.bar}>
      <div className={styles.chips}>
        <p className={`${styles.chip} ${styles.dayChip}`}>
          <Icon name="calendar" size={18} className={styles.icon} />
          <span className={styles.text}>
            <span className={styles.value}>{copy.status.day(day, total)}</span>
            <span className={styles.label}>{copy.status.left(left)}</span>
          </span>
        </p>
        <p className={styles.chip}>
          <Icon name="coin" size={18} className={styles.icon} />
          <span className={styles.text}>
            <span className={styles.value}>
              {copy.status.moneyValue(game.money)}
            </span>
            <span className={styles.label}>{copy.status.money}</span>
          </span>
        </p>
      </div>
      {onOpenPassport ? (
        <button
          ref={passportButtonRef}
          type="button"
          className={`${styles.strip} ${styles.stripButton}`}
          aria-label={stripLabel}
          onClick={onOpenPassport}
        >
          {strip}
        </button>
      ) : (
        <div className={styles.strip} role="img" aria-label={stripLabel}>
          {strip}
        </div>
      )}
    </div>
  );
}
