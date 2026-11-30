// EXPERIENCE → Focus on change: "On every screen change … focus moves to the
// new headline … and `document.title` updates ("Day complete — Worldbound")."
// Each screen sets its own title when it shows (Story 4.3). Sheets keep the
// title of the screen under them. Call it only from top-level screens, never
// from a sheet: with two callers mounted, the last effect wins (#105 review).
import { useEffect } from "react";

export function useDocumentTitle(title: string) {
  useEffect(() => {
    document.title = title;
  }, [title]);
}
