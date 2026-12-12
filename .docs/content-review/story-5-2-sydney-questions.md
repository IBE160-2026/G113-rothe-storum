# Review table: Sydney questions (Story 5.2, batch 2, NFR-8, Decision T)

Content review for Story 5.2, Work batch 2 (FR-16, NFR-8, PRD Decisions S and T). It covers the 15 questions in `content/questions/sydney.json`, in the shape set by the Story 5.1 spec (#143/#146). Batch 2 (Rome, Istanbul, New York, Sydney) is the buffer proposal on #140. It follows the same process as batch 1 (`spec-5-2-trivia-content-batch-1.md` on `story-5-2-copenhagen-paris`) and as the other batch 2 cities, but batch 2 has no spec of its own yet.

## Process

1. **Drafting (2026-12-10).** Claude Code (Opus 5.5, the orchestrating session) drafted the 15 questions with a source URL each. Before the check, Christian Storum replaced q12, a question about the Gadigal people as traditional custodians of the city centre's land, with Circular Quay (see "Stereotype and sensitivity check").
2. **AI fact-check, four rounds.** Two subagents, A and B, checked the questions without seeing each other's verdicts. A checked against the listed source, B against other sources. Round 1 covered all 15 questions. Rounds 2–4 re-checked only the questions changed after the round before. Christian approved every change before the next round.
3. **Source check without Wikipedia (2026-12-10).** A third subagent, which did not see the checkers' verdicts, ran in parallel with round 1. It fetched one source that is not Wikipedia for each question (see "Source check" below).
4. **Final check by Christian Storum (2026-12-10, done).** Christian approved all 15 rows of the final set (☑ in the last column), on the condition that round 4 on q15 came back OK from both checkers, which it did.
5. **Independent review** by Thomas Rothe on the pull request.

## Schema check

Checked on 2026-12-10 against the 5.1 schema on `origin/story-5-1-work-rules` (`aeb7133`), in a temporary copy outside the repository, together with the other three batch 2 files. `loadContent()` loads all four files without a validation error. Of the 5.1 content tests, the one that requires an empty questions folder fails as expected; the other 142 pass. The whole unit-test suite was not run. The two sight answers appear in their sight facts in `content/sights.json`: "Jørn Utzon" (`sydney-opera-house`) and "the Coathanger" (`sydney-harbour-bridge`; the option starts with a capital "The").

## Review table

| # | Question | Correct answer | Source | Checker A | Checker B | Change after check | Christian |
|---|---|---|---|---|---|---|---|
| q01 | Which Danish architect designed the Sydney Opera House? (sight: sydney-opera-house) | Jørn Utzon | https://en.wikipedia.org/wiki/Sydney_Opera_House | OK | OK (sydneyoperahouse.com, UNESCO) | None | ☑ |
| q02 | Which birds in Sydney have learned to open wheelie bins to find food? | Sulphur-crested cockatoos | https://australian.museum/blog/amri-news/contact-tracing-of-cockatoos-reveals-spread-of-foraging-culture/ | R1 FIX; R2 FIX; R3 OK | R1–R3 OK (Australian Museum, The Conversation, Max Planck Society) | R1: source changed from Wikipedia, which does not mention wheelie bins or lids (A); explanation "flip open the lids … other birds copy the trick". R2: "large white birds" → "birds" (A: unsourced, and pelicans are large and white) | ☑ |
| q03 | What is the Sydney Harbour Bridge's nickname? (sight: sydney-harbour-bridge) | The Coathanger | https://en.wikipedia.org/wiki/Sydney_Harbour_Bridge | OK | OK (State Library of NSW, sydney.com) | None | ☑ |
| q04 | In which year did the First Fleet arrive at Sydney Cove? | 1788 | https://en.wikipedia.org/wiki/First_Fleet | OK | OK (State Library of NSW, History Hit) | None (see "Stereotype and sensitivity check") | ☑ |
| q05 | Sydney is one of Australia's two largest cities, but which city is the capital of Australia? | Canberra | https://en.wikipedia.org/wiki/Canberra | R1 FIX; R2–R3 OK | R1 OK; R2 FIX; R3 OK (National Capital Authority, ACT Parliament) | R1: "Sydney is Australia's largest city" → "one of Australia's two largest cities" (A: by one 2023 measure Melbourne is larger); "a compromise between Sydney and Melbourne" removed (source check: Australian Geographic calls it a myth); explanation "a city planned and built to be the capital". R2: "the capital" → "the capital of Australia" (B: Sydney is the capital of New South Wales) | ☑ |
| q06 | Which Sydney beach is home to the Icebergs pool? | Bondi Beach | https://en.wikipedia.org/wiki/Bondi_Icebergs_Club | R1 FIX; R2 OK | R1–R2 OK (nsw.gov.au) | R1: "ocean pool" → "pool" (A: the source says tidal pool) | ☑ |
| q07 | Which meringue dessert, named after a Russian ballerina, is popular in Australia? | Pavlova | https://en.wikipedia.org/wiki/Pavlova | R1 FIX; R2 OK | R1–R2 OK (National Geographic) | R1: source URL changed to the redirect's target (A) | ☑ |
| q08 | Which dark, salty spread made from yeast extract is an Australian classic? | Vegemite | https://en.wikipedia.org/wiki/Vegemite | OK | OK (vegemite.com.au, Monash University) | None | ☑ |
| q09 | Which sport is played in the State of Origin series between New South Wales and Queensland? | Rugby league | https://en.wikipedia.org/wiki/State_of_Origin_series | R1 FIX; R2 OK | R1–R2 OK (nrl.com, Topend Sports) | R1: "a huge event in Sydney every year" → "between New South Wales and Queensland" (A) | ☑ |
| q10 | In which year did Sydney host the Summer Olympic Games? | 2000 | https://en.wikipedia.org/wiki/2000_Summer_Olympics | OK | OK (olympics.com, Olympedia) | None | ☑ |
| q11 | Which mountains west of Sydney are known for a coloured haze thought to come from their eucalyptus trees? | The Blue Mountains | https://en.wikipedia.org/wiki/Blue_Mountains_(New_South_Wales) | R1 FIX; R2 FIX; R3 OK | R1 FIX; R2 FIX; R3 OK (Blue Mountains City Library, CSIRO) | R1: explanation "oil given off" → "thought to come from compounds released into the air" (A, B: CSIRO links it to compounds such as isoprene). R2: prompt hedged, "get their colour from" → "known for a coloured haze thought to come from" (A, B); both checkers' wording said "blue haze", which would give the answer away, so "coloured" was used | ☑ |
| q12 | Which harbourside hub on Sydney Cove, close to the Opera House, is the centre of Sydney's ferry network? | Circular Quay | https://en.wikipedia.org/wiki/Circular_Quay | R1–R2 OK | R1–R2 OK (sydney.com, Transport for NSW) | Draft: replaces the Gadigal question (Christian's choice). R1: "between the Opera House and the Harbour Bridge" → "on Sydney Cove, close to the Opera House" (source check: other sources say between the Opera House and The Rocks, a wrong option); topic culture → sight (B) | ☑ |
| q13 | Which amusement park, with a giant face at its entrance, sits on Sydney Harbour? | Luna Park | https://en.wikipedia.org/wiki/Luna_Park_Sydney | R1 FIX; R2 OK | R1–R2 OK (SBS) | R1: "giant smiling face" → "giant face" (A: the face has changed over the years) | ☑ |
| q14 | Which whales pass Sydney's coast on their yearly migration? | Humpback whales | https://www.sydney.com/things-to-do/nature-and-parks/whale-watching | R1 FIX; R2–R3 OK | R1 OK; R2 FIX; R3 OK (NSW National Parks) | R1: source found (none in the draft); "headlands" → "coast" (A). R2: "Bowhead whales" → "Grey whales" (B: three Arctic whales made it easy to guess); southern right, minke, blue whales and orcas avoided, because they are also seen off Sydney | ☑ |
| q15 | Sydney Harbour is one part of which larger natural harbour? | Port Jackson | https://en.wikipedia.org/wiki/Port_Jackson | R1 FIX; R2 OK; R3 FIX; R4 OK | R1 FIX; R2 OK; R3 OK; R4 OK (NSW Maritime map "Port Jackson") | R1: "What is the official name of Sydney Harbour?" → "part of which larger natural harbour" (A, B, source check: Port Jackson is the whole harbour). R2: "Officially, … one arm of" and explanation "often just called Sydney Harbour" (B). R3: "Officially" and "arm" removed (A: not in the source) | ☑ |

Answers in order: B A C C B D B A A C A D B D C (A 4, B 4, C 4, D 3). R = round.

## Round 1 (2026-12-10)

Both checkers checked all 15 questions, and the source check ran in parallel.

- **A:** 6 OK, 9 FIX (q02 and q14: no source naming Sydney; q05, q06, q07, q09, q11, q13, q15: wording beyond the listed source or a redirect).
- **B:** 13 OK, 2 FIX (q11: the eucalyptus "oil" is the popular explanation, not CSIRO's; q15: Port Jackson is the whole harbour, not just another name).
- **Source check:** all 15 answers confirmed; weak claims in q03, q05, q08, q11, q12 and q15 (see below).

All 15 marked answers were confirmed by both checkers. Neither found a giveaway between questions or a stereotype.

## Round 2 (2026-12-10)

Both checkers re-checked the 10 changed questions (q02, q05, q06, q07, q09, q11, q12, q13, q14, q15). A: 8 OK, FIX on q02 ("large white birds") and q11 (the prompt stated the cause as fact). B: FIX on q05 (Sydney is the capital of New South Wales) and q11, and suggestions for q14 (all-Arctic wrong options) and q15.

## Round 3 (2026-12-10)

Both checkers re-checked q02, q05, q11, q14 and q15. B: all OK. A: 4 OK, a small FIX on q15 ("officially" and "arm" not in the source).

## Round 4 (2026-12-10)

Both checkers re-checked q15. Both OK. B confirmed it on the NSW Maritime boating map "Port Jackson", which covers "all waters of Sydney, Middle and North Harbours".

## Source check without Wikipedia (2026-12-10)

Run in parallel with round 1. All 15 answers confirmed from fetched pages. For questions whose wording changed after round 1, the table also lists the page the checkers fetched later.

| # | Source (not Wikipedia) | Confirms |
|---|---|---|
| q01 | https://www.sydneyoperahouse.com/our-story | "Designed by the Danish architect Jørn Utzon"; opened in 1973 |
| q02 | https://australian.museum/blog/amri-news/contact-tracing-of-cockatoos-reveals-spread-of-foraging-culture/ | cockatoos solve the "lid-flip puzzle" on bins, starting just south of Sydney; others imitate (now the listed source) |
| q03 | https://www.sydney.com/destinations/sydney/sydney-city/sydney-harbour/sydney-harbour-bridge | opened in 1932; "affectionately named the Coathanger by locals"; the arch spans 503 metres |
| q04 | https://www.historyhit.com/1788-australia-day-founding-sydney/ | 26 January 1788, a settlement founded in Sydney Cove; New South Wales proclaimed a British colony (secondary site) |
| q05 | https://lovecanberra.com.au/why-is-canberra-the-capital-of-australia/ | Canberra is the capital (secondary site; see the "compromise" note below) |
| q06 | https://www.nsw.gov.au/visiting-and-exploring-nsw/locations-and-attractions/bondi-icebergs | "Perched at the southern end of Bondi Beach" |
| q07 | https://www.nationalgeographic.com/travel/article/the-story-behind-pavlova-recipe-where-to-eat | "almost certainly named for the great prima ballerina Anna Pavlova"; a meringue dessert |
| q08 | https://lens.monash.edu/a-rose-in-every-cheek-100-years-of-vegemite-the-wartime-spread-that-became-an-aussie-icon/ | a homegrown yeast spread made with brewer's yeast; an Australian cultural icon (Monash University) |
| q09 | https://www.topendsports.com/sport/league/competition-state-of-origin.htm | a best-of-three rugby league series between New South Wales and Queensland (secondary site) |
| q10 | https://www.olympedia.org/editions/25 | 2000 Summer Olympics, host city Sydney (secondary site) |
| q11 | https://www.scenicworld.com.au/why-are-the-blue-mountains-blue | the haze linked to the eucalyptus forests (secondary, commercial site; see the note below) |
| q12 | https://www.sydney.com/destinations/sydney/sydney-city/circular-quay | "Circular Quay in Sydney Cove is bordered by the Sydney Opera House"; the city's main ferry terminal (fetched by B in round 2) |
| q13 | https://www.sbs.com.au/news/article/luna-park-celebrates-75th-birthday/o40siytvm | opened in October 1935 at Milsons Point; "iconic grinning face" |
| q14 | https://www.nationalparks.nsw.gov.au/get-inspired/stories/whale-migration-the-facts | humpbacks the main species off NSW; north around May–June, south from about August to November (fetched by A and B) |
| q15 | https://www.environment.nsw.gov.au/topics/water/estuaries/estuaries-of-nsw/sydney-harbour | the NSW government uses "Sydney Harbour" for the whole estuary (fetched by B in round 3); Port Jackson's definition by the Geographical Names Board seen only in quotes |

**Thinner evidence, no change needed:**

- **q05:** "a compromise between Sydney and Melbourne" is on Wikipedia but called "a perpetuated myth" by Australian Geographic (historian David Headon), so it was left out of the question.
- **q11:** the eucalyptus explanation is hedged on Wikipedia and in the 1955 source quoted by the Blue Mountains City Library ("merely a guess"); the explanation says "is thought to".
- **q15:** the Geographical Names Board definition was read only in quotes, not on the board's own page.
- **q08 and q14:** easy, because the wrong options are not Australian foods and not whales found off Sydney. Southern right whales must not be used as a wrong option: they also pass Sydney.

## Stereotype and sensitivity check

Both checkers looked for stereotyped content about Australians, Aboriginal and Torres Strait Islander peoples, or any community in every round and found none. The set leaves out "shrimp on the barbie", dangerous animals and convicts as a joke.

Claude's draft had a q12 about the Gadigal people of the Eora Nation as the traditional custodians of the land of Sydney's city centre, with other Aboriginal peoples from other cities as wrong options. Claude flagged it as the most sensitive question of batch 2 and offered to replace it. Christian chose to replace it before the check, so no checker saw it. Both checkers later suggested, as an option, that q04's explanation could say the land was already Gadigal Country; Christian chose to leave q04 unchanged.

## Other findings from the checks

- **Harbour Bridge sight fact** (`content/sights.json`): the span is 503 m in most sources, 504 m in the body of the Wikipedia article and one Structurae figure. The sight fact is core content reviewed in Story 2.2 and is left as is.
- **Opera House sight fact:** the UNESCO year 2007 is on Wikipedia and UNESCO's list (search result), not on the Opera House's own page. Left as is.
- **q05 Melbourne:** Melbourne was the temporary seat of government from 1901 to 1927; the question asks which city "is" the capital, so Melbourne cannot be argued.
- **q14 grey whales:** the only Southern Hemisphere record is one animal off Namibia in 2013 (B), so the option cannot be argued.
- **Picture limits** (for the 3 new pictures and the 2 reused sight polaroids, D3 as revised and approved for batch 2 on #140; Claude's notes, not checked by A or B): the Sydney Opera House is a work by Jørn Utzon (died 2008), protected by copyright, and its image is managed by the Sydney Opera House Trust. Like the Eiffel Tower at night and the Louvre pyramid in batch 1, it should not be the main motif of a new drawing, and its existing polaroid should not be reused in the quiz without checking the rules (#173). No people, no Aboriginal art or symbols, and no Luna Park face (a protected design) as the main motif.
