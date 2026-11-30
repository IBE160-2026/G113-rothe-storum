// Call home sheet (Story 3.2, FR-12; EXPERIENCE → Call home sheet, Modal
// sheet; DESIGN → Call home sheet). The modal sheet around the CallHome
// content, on the shared shell (sheet.module.css). The Map opens it by itself
// once per stay, and again from "Call home" on the city-day card; from the
// route sheet the same content swaps in there instead (spec-3-2, D1), so no
// sheet stacks over another.
// Dialog: role="dialog", aria-modal, labelled by the headline, initial focus
// on the headline, Tab wraps inside (wrapTab), Esc, ×, scrim and Back close
// it (the Map's useBackToClose), as "Not now" does.
import { useEffect, useId, useRef, type KeyboardEvent } from "react";
import type { CallHomeStatus } from "../../rules/types";
import { Icon } from "../components/Icon";
import { copy } from "../copy";
import controls from "../styles/controls.module.css";
import { CallHome, type StampView } from "./CallHome";
import { wrapTab } from "./focusTrap";
import styles from "./sheet.module.css";

interface Props {
  status: CallHomeStatus;
  daysUsed: number;
  daysTotal: number;
  stamps: readonly StampView[];
  goalStamps: number;
  homeName: string;
  money: number;
  /** ×, Esc, scrim and "Not now". */
  onClose: () => void;
  onConfirm: () => void;
}

export function CallHomeSheet({ onClose, ...content }: Props) {
  const id = useId();
  const titleId = `${id}-title`;
  const sheetRef = useRef<HTMLDivElement>(null);
  const titleRef = useRef<HTMLHeadingElement>(null);

  useEffect(() => {
    titleRef.current?.focus();
  }, []);

  function onKeyDown(event: KeyboardEvent<HTMLDivElement>) {
    if (event.key === "Escape") {
      event.stopPropagation();
      onClose();
      return;
    }
    if (sheetRef.current) wrapTab(event, sheetRef.current, titleRef.current);
  }

  return (
    <div className={styles.layer}>
      <div className={styles.scrim} aria-hidden="true" onClick={onClose} />
      <div
        ref={sheetRef}
        className={styles.sheet}
        role="dialog"
        aria-modal="true"
        aria-labelledby={titleId}
        data-sheet="call-home"
        // EC5: focusable, so a click on its text keeps focus in the sheet,
        // and Esc and Tab still reach onKeyDown (as PolaroidSheet).
        tabIndex={-1}
        onKeyDown={onKeyDown}
      >
        <div className={styles.header}>
          <span />
          <button
            type="button"
            className={controls.iconButton}
            aria-label={copy.call.close}
            onClick={onClose}
          >
            <Icon name="close" size={22} />
          </button>
        </div>
        <CallHome
          {...content}
          titleId={titleId}
          titleRef={titleRef}
          onNotNow={onClose}
        />
      </div>
    </div>
  );
}
