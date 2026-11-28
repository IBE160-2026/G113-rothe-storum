// EXPERIENCE → Focus on change: "On every screen change … focus moves to the
// new headline … and `document.title` updates ("Day complete — Worldbound")."
// Each screen sets its own title when it shows (Story 4.3). Sheets keep the
// title of the screen under them.
import { useEffect } from "react";

export function useDocumentTitle(title: string) {
  useEffect(() => {
    document.title = title;
  }, [title]);
}
