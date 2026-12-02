// Story 4.6: the e2e tests of the playtest build (spec-4-6 → Tests). A
// separate config, so `npm run test:e2e` and its config stay unchanged
// (AC 1). It builds dist-playtest and serves it with `preview:playtest` on
// 4174, with a fixed token and a temporary record folder, which the tests
// read to check what reached the "laptop" (AC 10).
import { tmpdir } from "node:os";
import { join } from "node:path";
import { defineConfig, devices } from "@playwright/test";

const PORT = 4174;
// Set once in the main process; the workers inherit them.
process.env.PLAYTEST_DIR ??= join(
  tmpdir(),
  `worldbound-playtest-e2e-${process.pid}`,
);
process.env.PLAYTEST_TOKEN ??= "0123456789abcdef0123456789abcdef";

const webkit = !!process.env.CI || !!process.env.PW_WEBKIT;
const phone = { width: 375, height: 812 };

export default defineConfig({
  testDir: "tests/e2e-playtest",
  reporter: "list",
  // Its own folder under test-results/, so the CI artifact keeps the results
  // of both e2e runs (Playwright empties outputDir when a run starts).
  outputDir: "test-results/playtest",
  forbidOnly: !!process.env.CI,
  retries: 0,
  // The specs share one record folder and one server: run them in order.
  workers: 1,
  timeout: 60_000,
  expect: { timeout: 5_000 },
  use: {
    baseURL: `http://localhost:${PORT}`,
    screenshot: "only-on-failure",
    trace: "retain-on-failure",
  },
  projects: [
    {
      name: "playtest-chromium",
      use: {
        ...devices["Desktop Chrome"],
        channel: process.env.PW_CHANNEL,
        viewport: phone,
        isMobile: true,
        hasTouch: true,
      },
    },
    ...(webkit
      ? [
          {
            name: "playtest-webkit",
            use: { ...devices["iPhone 13"], viewport: phone },
          },
        ]
      : []),
  ],
  webServer: {
    command: "npm run build:playtest && npm run preview:playtest",
    url: `http://localhost:${PORT}`,
    timeout: 120_000,
    reuseExistingServer: false,
  },
});
