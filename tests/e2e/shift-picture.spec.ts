// #179 (spec 5.2 D1, decision B) in the browser at 375 × 812, on the real
// Copenhagen file: question 2 shows Tivoli's polaroid, and question 5
// (copenhagen-q05) shows the deer drawing on the
// card with the question, before the answer, loaded as an <img> with its
// imageAlt. The drawing pushes the feedback box below the fold, so focus
// must scroll it into view above the pinned button, not under it.
import { expect, test } from "@playwright/test";
import { noHorizontalScroll, start, travel } from "./helpers";

const DEER_ALT =
  "Line drawing of a spotted animal with broad antlers standing in tall grass, a tree behind.";

test("FR-15 the quiz drawing on the card, and the feedback above the pinned button", async ({
  page,
}) => {
  await page.setViewportSize({ width: 375, height: 812 });
  await start(page, "Ada");
  await travel(page, "Copenhagen", "Bus", 70);
  await page
    .getByRole("dialog", { name: "Welcome to Copenhagen" })
    .getByRole("button", { name: "Plan the day" })
    .click();
  await page.getByRole("button", { name: "End the day — €90" }).click();
  await page.getByRole("button", { name: "Back to the map" }).click();
  await page.getByRole("button", { name: "Start a shift" }).click();

  // q01, q03 and q04 have no picture; q02 is about Tivoli, so it shows
  // Tivoli's polaroid (D3), which the player has not seen in the album.
  const cardImages = page.locator(
    'section[aria-labelledby="shift-question"] img',
  );
  const answers = page.getByRole("list").getByRole("button");
  for (let i = 1; i <= 4; i++) {
    if (i === 2) {
      await expect(cardImages).toHaveAttribute(
        "src",
        /assets\/sights\/copenhagen-tivoli\.svg$/,
      );
    } else {
      await expect(cardImages).toHaveCount(0);
    }
    await answers.first().click();
    await page.getByRole("button", { name: "Next question" }).click();
  }

  const card = page.getByRole("region", { name: /Dyrehaven/ });
  const drawing = card.getByRole("img", { name: DEER_ALT });
  await expect(drawing).toBeVisible();
  await expect(drawing).toHaveAttribute(
    "src",
    /assets\/quiz\/copenhagen-deer\.svg$/,
  );
  // Loaded, not a broken image.
  expect(
    await drawing.evaluate((img: HTMLImageElement) => img.naturalWidth),
  ).toBeGreaterThan(0);
  await noHorizontalScroll(page);

  await answers.first().click();
  const feedback = page.getByRole("status");
  await expect(feedback).toBeFocused();
  const button = page.getByRole("button", { name: "See the shift result" });
  const box = await feedback.boundingBox();
  const pinned = await button.boundingBox();
  expect(box).not.toBeNull();
  expect(pinned).not.toBeNull();
  if (box && pinned) expect(box.y + box.height).toBeLessThanOrEqual(pinned.y);
});
