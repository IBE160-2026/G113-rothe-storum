import { defineConfig, devices } from "@playwright/test";

const PORT = 4173;
const baseURL = `http://localhost:${PORT}`;

// #95 review (Christian, findings 8 and 9):
// - `forbidOnly` on CI, so a stray `test.only` fails the run instead of
//   silently skipping the rest; `retries: 0`, so a flaky test is seen.
// - Explicit time limits instead of the defaults.
// - WebKit (iOS Safari's engine, the main target) runs the whole journeys on
//   CI (Ubuntu). Playwright has no WebKit for macOS 13, so locally it runs
//   only with PW_WEBKIT=1 on a system that has it.
const webkit = !!process.env.CI || !!process.env.PW_WEBKIT;

export default defineConfig({
  testDir: "tests/e2e",
  reporter: "list",
  forbidOnly: !!process.env.CI,
  retries: 0,
  timeout: 60_000,
  expect: { timeout: 5_000 },
  use: {
    baseURL,
    screenshot: "only-on-failure",
    trace: "retain-on-failure",
  },
  projects: [
    {
      name: "chromium",
      // Chromium with a phone-sized, touch-enabled viewport (mobile first).
      use: {
        ...devices["Desktop Chrome"],
        // PW_CHANNEL=chrome uses the locally installed Google Chrome, for
        // systems where Playwright has no Chromium build, e.g. macOS 13 (#22).
        channel: process.env.PW_CHANNEL,
        viewport: { width: 375, height: 812 },
        isMobile: true,
        hasTouch: true,
      },
    },
    {
      // Story 4.2: the whole journeys also on a desktop window (mouse, no
      // touch). The other specs are written for the phone layout.
      name: "desktop",
      testMatch: /journeys\.spec\.ts/,
      use: {
        ...devices["Desktop Chrome"],
        channel: process.env.PW_CHANNEL,
        viewport: { width: 1280, height: 800 },
      },
    },
    ...(webkit
      ? [
          {
            name: "webkit-phone",
            testMatch: /journeys\.spec\.ts/,
            use: {
              ...devices["iPhone 13"],
              viewport: { width: 375, height: 812 },
            },
          },
        ]
      : []),
  ],
  webServer: {
    command: `npm run build && npm run preview -- --port ${PORT} --strictPort`,
    url: baseURL,
    timeout: 120_000,
    reuseExistingServer: false,
  },
});
