// Story 4.6 part 2 (spec-4-6-digital-playtest): the normal preview has no
// observation sheet. Its save endpoint answers 404, there is no sessions
// data, and no sheet page is built (the normal build keeps index.html only).
import { expect, test } from "@playwright/test";

test("part 2: no sheet page, data or save endpoint in the normal preview", async ({
  request,
}) => {
  const token = "0123456789abcdef0123456789abcdef";
  expect(
    (
      await request.put(`/__playtest/sheet?k=${token}&s=${"a".repeat(32)}`, {
        data: {},
      })
    ).status(),
  ).toBe(404);
  for (const path of [
    `/__playtest/sessions?k=${token}`,
    `/__playtest/sheet?k=${token}`,
    "/sheet.html",
  ]) {
    const response = await request.get(path);
    // Vite's preview answers unknown paths with the game's index.html.
    expect(response.headers()["content-type"] ?? "", path).not.toContain(
      "json",
    );
    const body = await response.text();
    expect(body, path).not.toContain("Playtest sheet");
    expect(body, path).not.toContain("sheet/main");
    expect(body, path).not.toContain("sessions");
  }
});
