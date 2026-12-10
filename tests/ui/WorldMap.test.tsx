// @vitest-environment jsdom
// gh-160 (fixes #122): land shapes and the Europe inset on the Map. One
// describe per I/O matrix row, plus the label-overlap and hit-circle checks
// from the spec's Tasks. States are built from startJourney on the real
// content; label boxes are estimated from the rendered text (0.6 em per
// character, 0.8 em above to 0.2 em below the baseline), not from the
// component's own layout helpers.
import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import { loadContent } from "../../src/content/load";
import { apply, startJourney } from "../../src/rules/apply";
import { routesFrom } from "../../src/rules/queries";
import type { GameState, PlaceId } from "../../src/rules/types";
import {
  INSET_FRAME,
  inEurope,
  MARKER_RADIUS,
  projectPlaces,
  toInset,
  UNIT_PX,
  VIEW,
  WorldMap,
} from "../../src/ui/components/WorldMap";
import { copy } from "../../src/ui/copy";
import { EUROPE_LAND, WORLD_LAND } from "../../src/ui/map/land";

const content = loadContent();
const EUROPE: PlaceId[] = projectPlaces(content)
  .filter(inEurope)
  .map((p) => p.id);
const EUROPE_DESTINATIONS = EUROPE.filter((id) => id !== content.home.id);
const name = (id: PlaceId) =>
  id === content.home.id
    ? content.home.name
    : (content.destinations.find((d) => d.id === id)?.name ?? id);

function journey(overrides: Partial<GameState> = {}): GameState {
  const result = apply(null, startJourney({ name: "Ingrid" }), content);
  if (!result.ok) throw new Error("startJourney rejected");
  return { ...result.state, ...overrides };
}

const stampsFor = (ids: PlaceId[]) => ids.map((id, i) => ({ id, day: i + 2 }));

function renderMap(game: GameState) {
  const { unmount } = render(
    <WorldMap
      content={content}
      game={game}
      routes={routesFrom(game, content)}
      onSelect={() => {}}
    />,
  );
  return { map: screen.getByTestId("world-map"), unmount };
}

interface Box {
  x: number;
  y: number;
  width: number;
  height: number;
  what: string;
}

function textBox(t: SVGTextElement): Box {
  const size = Number(t.getAttribute("font-size"));
  const x = Number(t.getAttribute("x"));
  const y = Number(t.getAttribute("y"));
  const width = 0.6 * size * (t.textContent ?? "").length;
  const anchor = t.getAttribute("text-anchor");
  const left =
    anchor === "end" ? x - width : anchor === "middle" ? x - width / 2 : x;
  return {
    x: left,
    y: y - 0.8 * size,
    width,
    height: size,
    what: t.textContent ?? "",
  };
}

const overlap = (a: Box, b: Omit<Box, "what">) =>
  a.x < b.x + b.width &&
  b.x < a.x + a.width &&
  a.y < b.y + b.height &&
  b.y < a.y + a.height;

const inside = (a: Box, b: Omit<Box, "what">) =>
  a.x >= b.x &&
  a.y >= b.y &&
  a.x + a.width <= b.x + b.width &&
  a.y + a.height <= b.y + b.height;

function circleHitsBox(cx: number, cy: number, r: number, b: Box) {
  const dx = cx - Math.max(b.x, Math.min(cx, b.x + b.width));
  const dy = cy - Math.max(b.y, Math.min(cy, b.y + b.height));
  return Math.hypot(dx, dy) < r;
}

/** Marker centres in the inset, read from each marker's first shape. */
function insetMarkers(map: HTMLElement) {
  return [...map.querySelectorAll("[data-inset-place]")].map((g) => {
    const shape = g.querySelector("circle, rect") as SVGElement;
    const isRect = shape.tagName === "rect";
    const cx = isRect
      ? Number(shape.getAttribute("x")) +
        Number(shape.getAttribute("width")) / 2
      : Number(shape.getAttribute("cx"));
    const cy = isRect
      ? Number(shape.getAttribute("y")) +
        Number(shape.getAttribute("height")) / 2
      : Number(shape.getAttribute("cy"));
    return { id: g.getAttribute("data-inset-place") ?? "", cx, cy };
  });
}

const insetTexts = (map: HTMLElement) => [
  ...map.querySelectorAll<SVGTextElement>('[data-inset="europe"] text'),
];

function insetLabel(map: HTMLElement, id: PlaceId) {
  return map.querySelector(`[data-inset-place="${id}"]`);
}

describe("gh-160 Start: in Bergen, no stamps", () => {
  it("draws land under the markers and keeps 9 world markers", () => {
    const { map } = renderMap(journey());
    expect(map).toHaveAttribute("aria-hidden", "true");
    expect(map.querySelectorAll("[data-place]")).toHaveLength(9);
    const world = map.querySelector('[data-land="world"]');
    const europe = map.querySelector('[data-land="europe"]');
    expect(world?.getAttribute("d")).toBe(WORLD_LAND);
    expect(europe?.getAttribute("d")).toBe(EUROPE_LAND);
    expect(WORLD_LAND.length).toBeGreaterThan(1000);
    expect(EUROPE_LAND.length).toBeGreaterThan(1000);
    // Land comes before every marker in paint order.
    const first = map.querySelector("[data-place]") as Element;
    expect(
      (world as Element).compareDocumentPosition(first) &
        Node.DOCUMENT_POSITION_FOLLOWING,
    ).toBeTruthy();
  });

  it("labels New York, Tokyo and Sydney as targets and leaves Europe's world markers unlabelled", () => {
    const { map } = renderMap(journey());
    for (const id of ["new-york", "tokyo", "sydney"]) {
      const g = map.querySelector(`[data-place="${id}"]`);
      expect(g).toHaveAttribute("data-target", "true");
      expect(g?.querySelector("text")?.textContent).toBe(name(id));
    }
    for (const id of EUROPE) {
      const g = map.querySelector(`[data-place="${id}"]`);
      expect(g).not.toHaveAttribute("data-target");
      expect(g?.querySelector("text")).toBeNull();
    }
  });

  it("labels all six Europe places in the inset, with Bergen as the current position", () => {
    const { map } = renderMap(journey());
    const inset = [...map.querySelectorAll("[data-inset-place]")];
    expect(inset.map((g) => g.getAttribute("data-inset-place")).sort()).toEqual(
      [...EUROPE].sort(),
    );
    for (const id of EUROPE) {
      const g = insetLabel(map, id);
      expect(g?.querySelector("text")?.textContent).toBe(name(id));
      expect(g?.querySelector("[data-sublabel]")).toBeNull();
    }
    expect(insetLabel(map, "home")).toHaveAttribute(
      "data-inset-state",
      "current",
    );
    expect(map.querySelector('[data-inset="europe"] [data-target]')).toBeNull();
    expect(map.querySelector("[data-inset-caption]")?.textContent).toBe(
      copy.map.europeInset,
    );
  });
});

describe("gh-160 Start: Europe routes in the inset", () => {
  it("draws one inset line per route from Bergen to a Europe place, between inset points", () => {
    const game = journey();
    const { map } = renderMap(game);
    const europeRoutes = routesFrom(game, content).filter((r) =>
      EUROPE.includes(r.to),
    );
    expect(europeRoutes.length).toBeGreaterThan(0);
    const lines = [...map.querySelectorAll('[data-inset="europe"] line')];
    expect(lines).toHaveLength(europeRoutes.length);
    const places = projectPlaces(content);
    const at = (id: PlaceId) =>
      toInset(places.find((p) => p.id === id) as (typeof places)[number]);
    const from = at(content.home.id);
    const to = at("copenhagen");
    const coords = lines.map((l) =>
      ["x1", "y1", "x2", "y2"].map((a) => Number(l.getAttribute(a))),
    );
    expect(coords).toContainEqual([from.x, from.y, to.x, to.y]);
  });
});

describe("gh-160 #122 case: in Paris or Copenhagen, both stamped", () => {
  it.each(["paris", "copenhagen"])(
    "in %s, the inset shows Paris and Copenhagen, each with stamped under it",
    (position) => {
      const { map } = renderMap(
        journey({
          position,
          stamps: stampsFor(["copenhagen", "paris"]),
        }),
      );
      for (const id of ["paris", "copenhagen"]) {
        const g = insetLabel(map, id);
        const texts = [...(g?.querySelectorAll("text") ?? [])];
        expect(texts.map((t) => t.textContent)).toEqual([
          name(id),
          copy.map.stampedLabel,
        ]);
        // "stamped" sits under the name.
        expect(Number(texts[1].getAttribute("y"))).toBeGreaterThan(
          Number(texts[0].getAttribute("y")),
        );
      }
      expect(insetLabel(map, position)).toHaveAttribute(
        "data-inset-state",
        "current",
      );
    },
  );
});

describe("gh-160 Outside Europe: in Tokyo with 4 Europe stamps", () => {
  it("still shows the inset with its stamps, and labels Tokyo on the world map", () => {
    const four = ["copenhagen", "paris", "london", "rome"];
    const { map } = renderMap(
      journey({ position: "tokyo", stamps: stampsFor(four) }),
    );
    expect(map.querySelector('[data-inset="europe"]')).not.toBeNull();
    for (const id of four) {
      expect(insetLabel(map, id)).toHaveAttribute(
        "data-inset-state",
        "stamped",
      );
      expect(
        insetLabel(map, id)?.querySelector("[data-sublabel]")?.textContent,
      ).toBe(copy.map.stampedLabel);
    }
    expect(
      insetLabel(map, "istanbul")?.querySelector("[data-sublabel]"),
    ).toBeNull();
    const tokyo = map.querySelector('[data-place="tokyo"]');
    expect(tokyo).toHaveAttribute("data-state", "current");
    expect(tokyo?.querySelector("text")?.textContent).toBe(name("tokyo"));
    // No Europe routes in the inset when the traveller is outside Europe.
    expect(map.querySelectorAll('[data-inset="europe"] line').length).toBe(0);
  });
});

describe("gh-160 inset labels never overlap (every Europe position × all stamped)", () => {
  const cases = EUROPE.flatMap((position) => [
    { position, stamped: false },
    { position, stamped: true },
  ]);

  it.each(cases)(
    "in $position, all stamped: $stamped",
    ({ position, stamped }) => {
      const { map, unmount } = renderMap(
        journey({
          position,
          stamps: stamped ? stampsFor(EUROPE_DESTINATIONS) : [],
        }),
      );
      const boxes = insetTexts(map).map(textBox);
      const markers = insetMarkers(map);
      // Every Europe name, the caption, and "stamped" for every stamped place.
      expect(boxes).toHaveLength(
        EUROPE.length + 1 + (stamped ? EUROPE_DESTINATIONS.length : 0),
      );
      const frame = { ...INSET_FRAME, what: "frame" };
      for (const [i, a] of boxes.entries()) {
        expect(inside(a, frame), `${a.what} inside the frame`).toBe(true);
        for (const b of boxes.slice(i + 1))
          expect(overlap(a, b), `${a.what} × ${b.what}`).toBe(false);
        for (const m of markers) {
          // The marker shape itself. The current position's 20 % halo
          // (2 × radius) is a tint that labels may touch; their paper halo
          // keeps them readable.
          expect(
            circleHitsBox(m.cx, m.cy, MARKER_RADIUS, a),
            `${a.what} × marker ${m.id}`,
          ).toBe(false);
        }
      }
      unmount();
    },
  );
});

describe("gh-160 world labels, hit circles and text size", () => {
  const positions: GameState[] = [
    journey(),
    journey({ position: "paris", stamps: stampsFor(["paris"]) }),
    journey({
      position: "tokyo",
      stamps: stampsFor(["new-york", "sydney", "tokyo"]),
    }),
    journey({
      position: "new-york",
      stamps: stampsFor(["new-york", "tokyo", "sydney"]),
    }),
    journey({
      position: "sydney",
      stamps: stampsFor(["new-york", "tokyo", "sydney"]),
    }),
  ];

  it.each(positions.map((game) => ({ game, at: game.position })))(
    "in $at: world labels stay in the view and off the inset",
    ({ game }) => {
      const { map, unmount } = renderMap(game);
      const texts = [
        ...map.querySelectorAll<SVGTextElement>("[data-place] text"),
      ];
      expect(texts.length).toBeGreaterThan(0);
      const view = { ...VIEW, what: "view" };
      const frame = { ...INSET_FRAME, what: "inset" };
      for (const box of texts.map(textBox)) {
        expect(inside(box, view), `${box.what} inside the view`).toBe(true);
        expect(overlap(box, frame), `${box.what} off the inset`).toBe(false);
      }
      unmount();
    },
  );

  it("New York's label moves above its marker so it stays off the inset", () => {
    const { map } = renderMap(journey());
    const ny = map.querySelector('[data-place="new-york"]');
    const label = ny?.querySelector("text");
    const marker = ny?.querySelector("circle:not([r='0'])");
    expect(Number(label?.getAttribute("y"))).toBeLessThan(
      Number(marker?.getAttribute("cy")),
    );
  });

  it.each(positions.map((game) => ({ game, at: game.position })))(
    "in $at: every hit circle is at least 44 px, apart, and off the inset",
    ({ game }) => {
      const { map, unmount } = renderMap(game);
      const hits = [...map.querySelectorAll("[data-target] > circle")]
        .filter((c) => c === c.parentElement?.firstElementChild)
        .map((c) => ({
          cx: Number(c.getAttribute("cx")),
          cy: Number(c.getAttribute("cy")),
          r: Number(c.getAttribute("r")),
        }));
      expect(hits.length).toBe(map.querySelectorAll("[data-target]").length);
      const frame = { ...INSET_FRAME, what: "inset" };
      for (const [i, h] of hits.entries()) {
        expect(2 * h.r * UNIT_PX).toBeGreaterThanOrEqual(44);
        expect(circleHitsBox(h.cx, h.cy, h.r, frame)).toBe(false);
        for (const o of hits.slice(i + 1))
          expect(Math.hypot(o.cx - h.cx, o.cy - h.cy)).toBeGreaterThanOrEqual(
            h.r + o.r,
          );
      }
      unmount();
    },
  );

  it("every map text is at least 11 px at the 335 px reference width (NFR-5)", () => {
    const { map } = renderMap(
      journey({ position: "paris", stamps: stampsFor(EUROPE_DESTINATIONS) }),
    );
    const texts = [...map.querySelectorAll("text")];
    expect(texts.length).toBeGreaterThan(7);
    for (const t of texts)
      expect(
        Number(t.getAttribute("font-size")) * UNIT_PX,
      ).toBeGreaterThanOrEqual(11);
  });
});

describe("gh-160 Narrow / wide: the inset scales with the SVG", () => {
  it("keeps the inset frame inside the view box, so nothing is clipped at any width", () => {
    const { map } = renderMap(journey());
    const [vx, vy, vw, vh] = (map.getAttribute("viewBox") ?? "")
      .split(" ")
      .map(Number);
    expect({ x: vx, y: vy, width: vw, height: vh }).toEqual({ ...VIEW });
    expect(inside({ ...INSET_FRAME, what: "inset" }, { ...VIEW })).toBe(true);
    // One viewBox, no fixed pixel size: CSS scales the whole map.
    expect(map).not.toHaveAttribute("width");
    expect(map).not.toHaveAttribute("height");
  });
});
