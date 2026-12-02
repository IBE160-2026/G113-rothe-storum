import { execSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import react from "@vitejs/plugin-react";
import { defineConfig } from "vitest/config";

/**
 * Story 4.6: the commit the playtest build was made from, shown on its
 * Setup and Export screens and stored in each record. "-dirty" when the
 * working tree had changes, so a build from an unfrozen tree is visible.
 */
function commitOfBuild(): string {
  try {
    const hash = execSync("git rev-parse --short HEAD").toString().trim();
    const dirty = execSync("git status --porcelain").toString().trim() !== "";
    return dirty ? `${hash}-dirty` : hash;
  } catch {
    return "unknown";
  }
}

export default defineConfig(async ({ mode }) => ({
  // Story 4.6: only `--mode playtest` loads the record endpoint and the
  // commit; `build`, `dev`, `preview` and Vitest never import it.
  plugins:
    mode === "playtest"
      ? [
          react(),
          (await import("./tools/playtest/server.ts")).playtestPreview(),
        ]
      : [react()],
  ...(mode === "playtest"
    ? {
        define: {
          "import.meta.env.VITE_COMMIT": JSON.stringify(commitOfBuild()),
        },
        // Part 2 (spec-4-6-digital-playtest): the facilitator's observation
        // sheet is a second page, in the playtest build only. The normal
        // build keeps index.html as its only entry.
        build: {
          rolldownOptions: {
            input: {
              main: fileURLToPath(new URL("index.html", import.meta.url)),
              sheet: fileURLToPath(new URL("sheet.html", import.meta.url)),
            },
          },
        },
      }
    : {}),
  test: {
    include: ["tests/**/*.test.{ts,tsx}"],
    exclude: ["tests/e2e/**", "node_modules/**"],
    environment: "node",
    setupFiles: ["tests/setup.ts"],
  },
}));
