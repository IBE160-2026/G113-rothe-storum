# Review table: New York questions (Story 5.2, batch 2, NFR-8, Decision T)

Content review for Story 5.2, Work batch 2 (FR-16, NFR-8, PRD Decisions S and T). It covers the 15 questions in `content/questions/new-york.json`, in the shape set by the Story 5.1 spec (#143/#146). Batch 2 (Rome, Istanbul, New York, Sydney) is the buffer proposal on #140. It follows the same process as batch 1 (`spec-5-2-trivia-content-batch-1.md` on `story-5-2-copenhagen-paris`) and as Rome and Istanbul, but batch 2 has no spec of its own yet.

## Process

1. **Drafting (2026-12-10).** Claude Code (Opus 5.5, the orchestrating session) drafted the 15 questions with a source URL each. Christian Storum asked for a question about Central Park; q15 (the High Line) was replaced by Strawberry Fields before the check, on his choice.
2. **AI fact-check, three rounds.** Two subagents, A and B, checked the questions without seeing each other's verdicts. A checked against the listed source, B against other sources. Round 1 covered all 15 questions. Rounds 2–3 re-checked only the questions changed after the round before. Christian approved every change before the next round.
3. **Source check without Wikipedia (2026-12-10).** A third subagent, which did not see the checkers' verdicts, ran in parallel with round 1. It fetched one source that is not Wikipedia for each question (see "Source check" below).
4. **Final check by Christian Storum (2026-12-10, done).** Christian went through the final set (question, all four options and the correct answer) and approved all 15 (☑ in the last column).
5. **Independent review** by Thomas Rothe on the pull request.

## Schema check

Checked on 2026-12-10 against the 5.1 schema on `origin/story-5-1-work-rules` (`aeb7133`), in a temporary copy outside the repository, together with `rome.json` and `istanbul.json`. `loadContent()` loads all three files without a validation error. Of the 5.1 content tests, the one that requires an empty questions folder fails as expected; the other 142 pass. The whole unit-test suite was not run. The two sight answers appear word for word in their sight facts in `content/sights.json`: "France" (`new-york-statue-of-liberty`) and "1931" (`new-york-empire-state-building`).

## Review table

| # | Question | Correct answer | Source | Checker A | Checker B | Change after check | Christian |
|---|---|---|---|---|---|---|---|
| q01 | Which ring-shaped bread roll, boiled before it is baked, is a New York classic? | Bagel | https://en.wikipedia.org/wiki/Bagel | OK | OK (National Geographic, My Jewish Learning, NPR) | None | ☑ |
| q02 | Which country gave the Statue of Liberty to the United States? (sight: new-york-statue-of-liberty) | France | https://en.wikipedia.org/wiki/Statue_of_Liberty | OK | OK (nps.gov) | None | ☑ |
| q03 | How many boroughs make up New York City? | Five | https://en.wikipedia.org/wiki/Boroughs_of_New_York_City | OK | OK (nyc.gov) | None | ☑ |
| q04 | What was New York called when it was a Dutch settlement? | New Amsterdam | https://en.wikipedia.org/wiki/New_Amsterdam | OK | OK (History.com, History Today) | None | ☑ |
| q05 | Which birds, the fastest animals on Earth, nest on New York City's bridges and skyscrapers? | Peregrine falcons | https://www.amny.com/news/peregrine-falcon-nyc-1.36858953/ | R1 FIX; R2 OK | R1–R2 OK (Audubon, NY DEC) | R1: source changed from Wikipedia, which never mentions New York (A); "In a hunting dive they are" → "They are often called" (A: radar has not confirmed the top speeds) | ☑ |
| q06 | In which year did the Empire State Building open? (sight: new-york-empire-state-building) | 1931 | https://en.wikipedia.org/wiki/Empire_State_Building | OK | OK (esbnyc.com) | None | ☑ |
| q07 | Which New York street gives its name to the city's famous theatres? | Broadway | https://en.wikipedia.org/wiki/Broadway_theatre | R1 FIX; R2 OK | R1–R2 OK (broadway.com, timessquarenyc.org) | R1: "named after the avenue" → "takes its name from Broadway, the street" (A: the prompt says street, and two wrong options are avenues) | ☑ |
| q08 | Through which island did millions of immigrants enter the United States between 1892 and 1954? | Ellis Island | https://en.wikipedia.org/wiki/Ellis_Island | OK | OK (nps.gov) | None | ☑ |
| q09 | Which famous arena, home of the New York Knicks, stands above Penn Station? | Madison Square Garden | https://en.wikipedia.org/wiki/Madison_Square_Garden | OK | OK (nyctourism.com) | None | ☑ |
| q10 | Which rich dessert, made with cream cheese, has a famous "New York style"? | Cheesecake | https://en.wikipedia.org/wiki/Cheesecake | R1 FIX; R2 OK | R1–R2 OK (Forward, CBS News) | R1: "a dense cheesecake made with cream cheese" → "has a cream cheese base" (A) | ☑ |
| q11 | Which river separates Manhattan from New Jersey? | The Hudson River | https://en.wikipedia.org/wiki/Hudson_River | OK | OK (NOAA, UC Berkeley GeoData) | None | ☑ |
| q12 | What is New York City's famous nickname? | The Big Apple | https://en.wikipedia.org/wiki/Big_Apple | R1 FIX; R2 OK | R1–R2 OK (History.com, NYPL) | R1: "best-known" → "famous" in the prompt; the sentence naming the other three cities removed; explanation "A tourism campaign made it popular again in the 1970s" (A, source check) | ☑ |
| q13 | Which sea mammals have returned to the waters around New York City, where they spend the winter? | Harbor seals | https://magazine.catapult.co/column/stories/why-these-seals-left-new-yorkand-why-they-came-back | R1 FIX; R2 FIX; R3 OK | R1–R3 OK (Mongabay, NPS Gateway, Time Out) | R1: source found (none in the draft); "where they can be seen on winter boat trips" → "where they spend the winter"; explanation "after about a century away … October to April". R2: "New York Harbor" → "the waters around New York City", because "Harbor" gave away "Harbor seals" (A); "October to April" → "through the colder months" (B: sources give different months) | ☑ |
| q14 | Which New York square is famous for its New Year's Eve ball drop? | Times Square | https://en.wikipedia.org/wiki/Times_Square_Ball | OK | OK (timessquarenyc.org) | None | ☑ |
| q15 | Which memorial in Central Park honours John Lennon? | Strawberry Fields | https://en.wikipedia.org/wiki/Strawberry_Fields_(memorial) | R1 FIX; R2 OK | R1–R2 OK (centralparknyc.org) | Draft: replaces the High Line (Christian's choice). R1: "memorial garden" → "memorial"; "across from the Dakota" → "near the Dakota, the building where he lived" (A) | ☑ |

Answers in order: B C B A D B C A D B C A D A C (A 4, B 4, C 4, D 3). R = round.

## Round 1 (2026-12-10)

Both checkers checked all 15 questions, and the source check ran in parallel.

- **A:** 9 OK, 6 FIX (q05 and q13: no source naming New York; q07, q10, q12, q15: explanations beyond the listed source).
- **B:** 15 OK. B found New York sources for q05 (Audubon) and q13 (Mongabay, Time Out).
- **Source check:** all 15 answers confirmed; explanation claims not fully supported in q01, q05, q06, q07, q08, q09, q11 and q12.

All 15 marked answers were confirmed by both checkers. Neither found a giveaway between questions or a stereotype.

## Round 2 (2026-12-10)

Both checkers re-checked the 6 changed questions (q05, q07, q10, q12, q13, q15). Five were OK from both. A gave a FIX on q13: the prompt said "New York Harbor" and the answer is "Harbor seals", a wording giveaway Claude had missed. B suggested a vaguer season, because sources give October–April, November–March and December–March.

## Round 3 (2026-12-10)

Both checkers re-checked q13: both OK.

## Source check without Wikipedia (2026-12-10)

Run in parallel with round 1. All 15 answers confirmed from fetched pages. For questions whose wording changed after round 1, the table also lists the page the checkers fetched later.

| # | Source (not Wikipedia) | Confirms |
|---|---|---|
| q01 | https://www.wgbh.org/news/2015-05-26/chew-on-this-the-science-of-great-nyc-bagels-its-not-the-water | dough rings "poached or boiled"; bagels brought to New York by Eastern European immigrants (NPR story) |
| q02 | https://www.nps.gov/stli/index.htm | "a gift of friendship from the people of France"; dedicated 28 October 1886 |
| q03 | https://portal.311.nyc.gov/article/?kanumber=KA-02877 | "The City of New York is made up of five boroughs" |
| q04 | https://www.history.com/articles/the-dutch-surrender-new-netherland-350-years-ago | the Dutch founded New Amsterdam on Manhattan; the English took it in 1664 |
| q05 | https://www.amny.com/news/peregrine-falcon-nyc-1.36858953/ | "the fastest animal on the planet has a home right in New York City"; nests on skyscrapers and bridges (now the listed source) |
| q06 | https://www.esbnyc.com/about/history | opened 1 May 1931; the world's tallest building for about forty years |
| q07 | https://www.encyclopedia.com/history/culture-magazines/broadway | the name Broadway has come to mean the midtown area of the city's main theatres (secondary reference site) |
| q08 | https://home.nps.gov/elis/learn/historyculture/places_immigration.htm | almost 12 million immigrants processed between 1892 and 1954 |
| q09 | https://www.nyctourism.com/sports/new-york-knicks/ | Madison Square Garden, in Midtown above Penn Station; New York Knicks basketball |
| q10 | https://www.mentalfloss.com/food/why-its-called-new-york-style-cheesecake | New York-style cheesecake has a cream cheese base (secondary site) |
| q11 | https://www.nodc.noaa.gov/archive/arc0034/0071981/1.1/data/0-data/disc_contents/web_link/text/low_hud.htm | the lower Hudson runs from the Battery, the tip of Manhattan, to the New York–New Jersey line (NOAA) |
| q12 | https://www.history.com/articles/why-is-new-york-city-nicknamed-the-big-apple | New York's nickname the Big Apple; revived by a tourism campaign in the early 1970s |
| q13 | https://www.nps.gov/gate/harbor-seals.htm | seals can be seen throughout Gateway between November and March (fetched by B in round 3) |
| q14 | https://www.timessquarenyc.org/nye/nye-history-times-square-ball | at 11:59 p.m. the illuminated Ball begins its descent; every year since 1907 |
| q15 | https://www.centralparknyc.org/locations/strawberry-fields | a memorial to John Lennon, named after "Strawberry Fields Forever", across from the Dakota |

**Thinner evidence, no change needed:**

- **q08:** the NPS overview pages call Ellis Island the largest immigration station "from 1892 to 1924" and give "over 12 million" for that period; the places_immigration page gives "almost 12 million" for 1892–1954. The question's years are the years the station was open.
- **q11:** "along Manhattan's west side" is implied by the NOAA page and Wikipedia, not stated in those words.
- **q01:** "a classic New York food" is a paraphrase of "the uniquely superb texture of the New York bagel" and of Wikipedia's "thriving business" in New York City.
- **q07:** only about three theatres stand on Broadway itself (B); the district is named after the street.

## Stereotype check

Both checkers looked for stereotyped content about New Yorkers, Americans or any community in every round and found none. The set leaves out crime, guns and "rude New Yorkers". The bagel explanation does not name the Jewish community, which is neutral. "Sin City" (q12) is an established nickname for Las Vegas, used as a wrong option.

## Other findings from the checks

- **Empire State Building sight fact** (`content/sights.json`): "just over 13 months". Wikipedia says "thirteen and a half months" and the official site "one year and 45 days" (A, source check). The sight fact is core content reviewed in Story 2.2 and is left as is. **Corrected 2026-12-12 (#172):** the fact now says "about 13 and a half months" (Wikipedia: "opened thirteen and a half months afterward on May 1, 1931"; esbnyc.com: "one year and 45 days"); "1931" is still in the fact.
- **q05 red-tailed hawks:** they also nest on Manhattan buildings (Pale Male on Fifth Avenue), so "the fastest animals on Earth" must stay in the prompt (A, B).
- **q13 manatees:** they have very rarely strayed to New York in summer, never as a returning winter population (B), so the option cannot be argued.
- **q04:** the Dutch briefly retook the city in 1673–74 as New Orange (B); the explanation does not claim otherwise.
- **q15:** the Imagine mosaic lies inside Strawberry Fields, so there is no second Lennon memorial to confuse it with (B).
- **Picture limits** (for the 3 new pictures and the 2 reused sight polaroids, D3 as revised and approved for batch 2 on #140; Claude's notes, not checked by A or B): no people (no picture of John Lennon), the Imagine mosaic not as the main motif (a modern work), and no team logos or arena branding. The Statue of Liberty and the Empire State Building are commonly photographed and freely licensed photos exist: draw them after such photos.
