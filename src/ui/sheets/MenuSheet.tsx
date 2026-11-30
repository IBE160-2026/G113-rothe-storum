// Menu sheet, Story 1.5 part (EXPERIENCE → IA → Menu sheet; Component Patterns
// → Modal sheet). The "How to play" row (FR-2); "Album" while the journey
// runs (Story 2.5); after the journey has ended, "New journey" with no confirm
// (Story 3.3, D5: the reduced menu of the Journey summary, FR-13; nothing can
// be lost). The in-journey "New journey" with its confirm comes with the story
// that owns the running journey. Modal semantics: role="dialog", aria-modal,
// labelled by its title;
// initial focus on the title; Tab wraps inside over every focusable element
// (focusTrap.ts, #49); Esc, × and the scrim close it.
// The opener returns focus to its trigger and makes the background inert.
// Story 2.5: an "Album" row after "How to play" (EXPERIENCE → menu, mockup
// MENU) opens the Passport on the
// Album tab. The App passes `onAlbum` only while the journey runs, so the row
// is gone once it has ended (FR-13).
import { useEffect, useRef, type KeyboardEvent } from "react";
import { copy } from "../copy";
import controls from "../styles/controls.module.css";
import { wrapTab } from "./focusTrap";
import styles from "./MenuSheet.module.css";

interface Props {
  onClose: () => void;
  onHowToPlay: () => void;
  /** "Album": only while the journey runs (FR-13). */
  onAlbum?: () => void;
  /**
   * Shown only once the journey has ended (D5): goes straight to Start. The
   * caller passes it only then.
   */
  onNewJourney?: () => void;
}

export function MenuSheet({
  onClose,
  onHowToPlay,
  onAlbum,
  onNewJourney,
}: Props) {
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
        aria-labelledby="menu-title"
        // EC5: focusable, so a click on its text keeps focus in the sheet,
        // and Esc and Tab still reach onKeyDown (as PolaroidSheet).
        tabIndex={-1}
        onKeyDown={onKeyDown}
      >
        <div className={styles.header}>
          <h2
            id="menu-title"
            ref={titleRef}
            tabIndex={-1}
            className={styles.title}
          >
            {copy.menu.title}
          </h2>
          <button
            type="button"
            className={controls.iconButton}
            aria-label={copy.menu.close}
            onClick={onClose}
          >
            <svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true">
              <path
                d="M6 6l12 12M18 6L6 18"
                stroke="currentColor"
                strokeWidth="2"
                strokeLinecap="round"
              />
            </svg>
          </button>
        </div>
        <button type="button" className={styles.row} onClick={onHowToPlay}>
          {copy.menu.howToPlay}
        </button>
        {onAlbum && (
          <button type="button" className={styles.row} onClick={onAlbum}>
            {copy.menu.album}
          </button>
        )}
        {onNewJourney && (
          <button type="button" className={styles.row} onClick={onNewJourney}>
            {copy.menu.newJourney}
          </button>
        )}
      </div>
    </div>
  );
}
