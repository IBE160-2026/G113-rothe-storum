// Inline stand-ins for the icon set (EXPERIENCE → Content Assets → Icons:
// 24 × 24 grid, single colour, `currentColor`, `aria-hidden`) until
// `assets/icons/*.svg` exists. The control that holds an icon carries the name.
import type { TransportMode } from "../../rules/types";

const PATHS = {
  plane: "M2 13l8-2 4-8h2l-2 8 6 1 2-2h2l-1 4 1 4h-2l-2-2-6 1 2 8h-2l-4-8-8-2z",
  train:
    "M7 3h10a3 3 0 013 3v9a3 3 0 01-3 3H7a3 3 0 01-3-3V6a3 3 0 013-3zm0 3v5h10V6zM8 14a1 1 0 100 2 1 1 0 000-2zm8 0a1 1 0 100 2 1 1 0 000-2zM7 18l-2 3m12-3l2 3",
  bus: "M6 3h12a2 2 0 012 2v11a2 2 0 01-2 2H6a2 2 0 01-2-2V5a2 2 0 012-2zm0 3v5h12V6zM8 14a1 1 0 100 2 1 1 0 000-2zm8 0a1 1 0 100 2 1 1 0 000-2zM7 18v3m10-3v3",
  block: "M12 3a9 9 0 110 18 9 9 0 010-18zM5.6 5.6l12.8 12.8",
  warning: "M12 3l10 18H2zM12 10v5m0 3v.5",
  calendar: "M4 6h16v14H4zM4 10h16M8 3v5m8-5v5",
  coin: "M12 3a9 9 0 110 18 9 9 0 010-18zM9 9h5a2 2 0 010 4h-4a2 2 0 000 4h5M12 6v2m0 9v1",
  close: "M6 6l12 12M18 6L6 18",
  // Story 1.7 goal line: check (will be reached) and an open slot (not).
  check: "M5 12.5l4.5 4.5L19 7",
  open: "M12 3a9 9 0 110 18 9 9 0 010-18z",
  photo: "M4 7h4l2-3h4l2 3h4v12H4zM12 10a3 3 0 110 6 3 3 0 010-6z",
  // Story 3.3 Journey summary: the Called home tag and the tip. The Explorer
  // cover glyph (`compass`) is shared with Story 2.5 below.
  phone:
    "M6 3h3l2 5-2.5 1.5a11 11 0 006 6L16 13l5 2v3a2 2 0 01-2 2A16 16 0 014 5a2 2 0 012-2z",
  info: "M12 3a9 9 0 110 18 9 9 0 010-18zM12 11v6m0-9.5v.5",
  // Story 3.2 Call home cost block: "Fly home to Bergen".
  home: "M4 11l8-7 8 7M6 9.5V20h12V9.5M10 20v-5h4v5",
  stamp:
    "M12 3a9 9 0 110 18 9 9 0 010-18zM12 6.5a5.5 5.5 0 110 11 5.5 5.5 0 010-11zM9.5 12l1.8 1.8 3.2-3.6",
  // Story 2.5: the Explorer glyph on the passport and the Journey summary
  // cover (DESIGN → Passport cover, `i-compass` in screens-core) and the
  // strip's chevron. The rule note uses `info` above.
  compass: "M12 3a9 9 0 110 18 9 9 0 010-18zM16 8l-2.6 5.4L8 16l2.6-5.4z",
  chevron: "M10 7l5 5-5 5",
  // Story 6.1 saved journey card and banner (mockup X1b/X1c `i-pin`,
  // `i-restart`).
  pin: "M12 21s-7-6.2-7-11a7 7 0 0114 0c0 4.8-7 11-7 11zM12 7.5a2.5 2.5 0 110 5 2.5 2.5 0 010-5z",
  restart: "M4 12a8 8 0 108-8 8 8 0 00-6.4 3.2M5 3.5V8h4.5",
} as const;

export type IconName = keyof typeof PATHS | TransportMode;

export function Icon({
  name,
  size = 20,
  className,
}: {
  name: IconName;
  size?: number;
  className?: string;
}) {
  const filled = name === "plane";
  return (
    <svg
      className={className}
      viewBox="0 0 24 24"
      width={size}
      height={size}
      aria-hidden="true"
      focusable="false"
    >
      <path
        d={PATHS[name]}
        fill={filled ? "currentColor" : "none"}
        stroke={filled ? "none" : "currentColor"}
        strokeWidth="2"
        strokeLinecap="round"
        strokeLinejoin="round"
      />
    </svg>
  );
}
