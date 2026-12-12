// Inline stand-ins for the icon set (EXPERIENCE → Content Assets → Icons:
// 24 × 24 grid, single colour, `currentColor`, `aria-hidden`) until
// `assets/icons/*.svg` exists. The control that holds an icon carries the name.
// Story 5.3: plane, train and bus are the chosen small icons (see TRANSPORT);
// the filled stand-in plane is gone, so every icon is stroked.
import type { TransportMode } from "../../rules/types";

// Story 5.3 (D2): the chosen small transport icons from the style test
// (`.docs/content-review/style-test-transport-icons/final/{plane,train,bus}.svg`
// on the 5.2 branch): several stroked paths on the 24 grid, stroke 1.5, round
// caps and joins. Each `<circle>` (the wheels) is written as two arcs.
const TRANSPORT: Record<TransportMode, readonly string[]> = {
  plane: [
    "M4.9 14.6H17.2C20.3 14.6 21.9 13.4 21.9 12.05S20.3 9.5 17.2 9.5H8.2L5.1 5H2.9L3.5 11.9C3.65 13.6 4.1 14.6 4.9 14.6Z",
    "M9.2 14.6L6.5 19.4H8.8L14.2 14.6",
    "M10.4 9.5L9.3 7.5H10.8L13 9.5",
  ],
  train: [
    "M2.5 16V7.5H14C18.4 7.5 21.5 11 21.5 16Z",
    "M8 7.5L9.6 5H11.4",
    "M16 10H17.6C18.6 10.6 19.2 11.4 19.5 12.4",
    "M4.6 9.8H13.2V12.4H4.6ZM8.9 9.8V12.4",
    "M4.95 17.6a1.25 1.25 0 1 0 2.5 0a1.25 1.25 0 1 0 -2.5 0",
    "M15.75 17.6a1.25 1.25 0 1 0 2.5 0a1.25 1.25 0 1 0 -2.5 0",
    "M1.5 19.8H22.5",
  ],
  bus: [
    "M21.5 16H19.3A2.3 2.3 0 0 0 14.7 16H9.3A2.3 2.3 0 0 0 4.7 16H2.5V8.5C2.5 7.4 3.4 6.5 4.5 6.5H18.2C19.4 6.5 20.3 7.2 20.6 8.4L21.5 12Z",
    "M4.6 9H17.6V12H4.6ZM11.1 9V12",
    "M5.6 16.4a1.4 1.4 0 1 0 2.8 0a1.4 1.4 0 1 0 -2.8 0",
    "M15.6 16.4a1.4 1.4 0 1 0 2.8 0a1.4 1.4 0 1 0 -2.8 0",
  ],
};

const PATHS = {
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

const isTransport = (name: IconName): name is TransportMode =>
  name in TRANSPORT;

export function Icon({
  name,
  size = 20,
  className,
}: {
  name: IconName;
  size?: number;
  className?: string;
}) {
  const transport = isTransport(name);
  const paths = transport ? TRANSPORT[name] : [PATHS[name]];
  return (
    <svg
      className={className}
      viewBox="0 0 24 24"
      width={size}
      height={size}
      aria-hidden="true"
      focusable="false"
      fill="none"
      stroke="currentColor"
      strokeWidth={transport ? 1.5 : 2}
      strokeLinecap="round"
      strokeLinejoin="round"
    >
      {paths.map((d) => (
        <path key={d} d={d} />
      ))}
    </svg>
  );
}
