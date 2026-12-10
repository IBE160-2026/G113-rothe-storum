// Builds src/ui/map/land.ts, the land shapes under the Map (gh-160, #122).
//
// Source: Natural Earth land polygons, release v5.1.2 (public domain).
//   https://raw.githubusercontent.com/nvkelso/natural-earth-vector/v5.1.2/geojson/ne_110m_land.geojson
//   https://raw.githubusercontent.com/nvkelso/natural-earth-vector/v5.1.2/geojson/ne_50m_land.geojson
//
// Usage (from the project root):
//   node tools/map/build-land.mjs [download-dir]
// The GeoJSON files are read from download-dir (default: <os tmpdir>/natural-earth)
// and fetched there first if they are missing. They are never committed.
//
// Steps: project to the Map's degree units (x = lon + 180, y = 90 − lat,
// EXPERIENCE → Map Data), simplify each ring (Douglas–Peucker), clip it to a
// box with Sutherland–Hodgman, round, and write SVG path strings. The world
// layer (110m) is clipped to WorldMap's VIEW + 2°, the Europe inset layer
// (50m) to the Europe source box + 1°. The margins keep the straight edges
// that clipping adds outside what is drawn. No dependencies.
import {
  existsSync,
  mkdirSync,
  readFileSync,
  statSync,
  writeFileSync,
} from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const RELEASE = "v5.1.2";
const BASE = `https://raw.githubusercontent.com/nvkelso/natural-earth-vector/${RELEASE}/geojson`;

// Must match src/ui/components/WorldMap.tsx (VIEW and EUROPE_BOX).
const VIEW = { x: 98, y: 21, width: 241, height: 111 };
const EUROPE = { x: 172, y: 26.5, width: 112 / (75 / 27), height: 27 };

// Tolerances chosen by measurement (gh-160, 2026-12-10). Path data for both
// layers at world / Europe tolerance: 0.1° / 0.03° → 57.9 kB, 0.15° / 0.04°
// → 49.5 kB, 0.25° / 0.06° → 37.4 kB, 0.4° / 0.1° → 25.2 kB. 0.25° is about
// 0.35 px on the world map and 0.06° about 0.23 px in the inset (about 3.86 px per
// degree) at the 335 px map width; 0.4° / 0.1° drops small islands (world
// rings 65 → 60, Europe rings 109 → 63).
const LAYERS = [
  {
    name: "WORLD_LAND",
    file: "ne_110m_land.geojson",
    box: grow(VIEW, 2),
    tolerance: 0.25,
    decimals: 1,
  },
  {
    name: "EUROPE_LAND",
    file: "ne_50m_land.geojson",
    box: grow(EUROPE, 1),
    tolerance: 0.06,
    decimals: 2,
  },
];

function grow(b, m) {
  return {
    x: b.x - m,
    y: b.y - m,
    width: b.width + 2 * m,
    height: b.height + 2 * m,
  };
}

async function load(dir, file) {
  const path = join(dir, file);
  if (!existsSync(path)) {
    mkdirSync(dir, { recursive: true });
    const res = await fetch(`${BASE}/${file}`);
    if (!res.ok) throw new Error(`${file}: HTTP ${res.status}`);
    writeFileSync(path, await res.text());
  }
  return JSON.parse(readFileSync(path, "utf8"));
}

/** Every ring of every (Multi)Polygon, projected to degree units. */
function rings(geojson) {
  const out = [];
  for (const f of geojson.features) {
    const g = f.geometry;
    const polys = g.type === "Polygon" ? [g.coordinates] : g.coordinates;
    for (const poly of polys)
      for (const ring of poly)
        out.push(ring.map(([lon, lat]) => [lon + 180, 90 - lat]));
  }
  return out;
}

function segDist(p, a, b) {
  const dx = b[0] - a[0];
  const dy = b[1] - a[1];
  const len = dx * dx + dy * dy;
  const t =
    len === 0
      ? 0
      : Math.max(
          0,
          Math.min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / len),
        );
  return Math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy);
}

function douglasPeucker(pts, tol) {
  if (pts.length < 3) return pts;
  const keep = new Uint8Array(pts.length);
  keep[0] = keep[pts.length - 1] = 1;
  const stack = [[0, pts.length - 1]];
  while (stack.length) {
    const [i, j] = stack.pop();
    let max = 0;
    let at = -1;
    for (let k = i + 1; k < j; k++) {
      const d = segDist(pts[k], pts[i], pts[j]);
      if (d > max) {
        max = d;
        at = k;
      }
    }
    if (max > tol) {
      keep[at] = 1;
      stack.push([i, at], [at, j]);
    }
  }
  return pts.filter((_, k) => keep[k]);
}

/** A closed ring (first point repeated last in GeoJSON), simplified. */
function simplifyRing(ring, tol) {
  const open = ring.slice(0, -1);
  if (open.length < 4) return open;
  // Split at the point farthest from the first so both halves keep shape.
  let far = 0;
  let max = -1;
  for (let k = 1; k < open.length; k++) {
    const d = Math.hypot(open[k][0] - open[0][0], open[k][1] - open[0][1]);
    if (d > max) {
      max = d;
      far = k;
    }
  }
  const a = douglasPeucker(open.slice(0, far + 1), tol);
  const b = douglasPeucker([...open.slice(far), open[0]], tol);
  return [...a, ...b.slice(1, -1)];
}

/** Sutherland–Hodgman against an axis-aligned box. */
function clip(poly, box) {
  const edges = [
    (p) => p[0] >= box.x,
    (p) => p[0] <= box.x + box.width,
    (p) => p[1] >= box.y,
    (p) => p[1] <= box.y + box.height,
  ];
  const cut = [
    (a, b) => at(a, b, 0, box.x),
    (a, b) => at(a, b, 0, box.x + box.width),
    (a, b) => at(a, b, 1, box.y),
    (a, b) => at(a, b, 1, box.y + box.height),
  ];
  let out = poly;
  for (let e = 0; e < 4 && out.length; e++) {
    const input = out;
    out = [];
    for (let k = 0; k < input.length; k++) {
      const cur = input[k];
      const prev = input[(k + input.length - 1) % input.length];
      const curIn = edges[e](cur);
      const prevIn = edges[e](prev);
      if (curIn) {
        if (!prevIn) out.push(cut[e](prev, cur));
        out.push(cur);
      } else if (prevIn) {
        out.push(cut[e](prev, cur));
      }
    }
  }
  return out;
}

function at(a, b, axis, v) {
  const t = (v - a[axis]) / (b[axis] - a[axis]);
  return axis === 0
    ? [v, a[1] + t * (b[1] - a[1])]
    : [a[0] + t * (b[0] - a[0]), v];
}

function area(poly) {
  let s = 0;
  for (let k = 0; k < poly.length; k++) {
    const [x1, y1] = poly[k];
    const [x2, y2] = poly[(k + 1) % poly.length];
    s += x1 * y2 - x2 * y1;
  }
  return Math.abs(s) / 2;
}

function toPath(poly, decimals) {
  const f = 10 ** decimals;
  const num = (v) => String(Math.round(v * f) / f);
  const pts = [];
  for (const [x, y] of poly) {
    const p = [num(x), num(y)];
    const last = pts[pts.length - 1];
    if (!last || last[0] !== p[0] || last[1] !== p[1]) pts.push(p);
  }
  if (pts.length > 1) {
    const [a, b] = [pts[0], pts[pts.length - 1]];
    if (a[0] === b[0] && a[1] === b[1]) pts.pop();
  }
  if (pts.length < 3) return "";
  return `M${pts.map(([x, y]) => `${x} ${y}`).join("L")}Z`;
}

function build(geojson, layer) {
  // Rings with an area under the tolerance squared vanish at the drawn size.
  const minArea = layer.tolerance ** 2;
  let count = 0;
  const d = rings(geojson)
    .map((ring) => clip(simplifyRing(ring, layer.tolerance), layer.box))
    .filter((poly) => poly.length >= 3 && area(poly) > minArea)
    .map((poly) => toPath(poly, layer.decimals))
    .filter((path) => {
      if (path) count++;
      return path;
    })
    .join("");
  return { d, count };
}

const root = resolve(dirname(fileURLToPath(import.meta.url)), "../..");
const dir = process.argv[2] ?? join(tmpdir(), "natural-earth");
const parts = [];
const sizes = [];
for (const layer of LAYERS) {
  const { d, count } = build(await load(dir, layer.file), layer);
  const size = `${layer.name}: ${count} rings, ${d.length} bytes (tolerance ${layer.tolerance}°)`;
  console.log(size);
  sizes.push(size);
  parts.push(`export const ${layer.name} =\n  "${d}";\n`);
}

const header = `// Generated by tools/map/build-land.mjs. Do not edit by hand.
// Land shapes from Natural Earth ${RELEASE} (public domain, naturalearthdata.com):
// WORLD_LAND from ne_110m_land, EUROPE_LAND from ne_50m_land. SVG path data in
// the Map's degree units: x = lon + 180, y = 90 − lat (EXPERIENCE → Map Data).
// Measured path data (the file is under 60 kB, spec gh-160):
// ${sizes.join("\n// ")}.
`;
const out = join(root, "src/ui/map/land.ts");
mkdirSync(dirname(out), { recursive: true });
writeFileSync(
  out,
  `${header}\n/** ne_110m_land, clipped to the world view + 2°. */\n${parts[0]}\n/** ne_50m_land, clipped to the Europe source box + 1°. */\n${parts[1]}`,
);
console.log(`wrote ${out} (${statSync(out).size} bytes)`);
