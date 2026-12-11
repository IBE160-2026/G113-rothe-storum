# Review table: Copenhagen questions (Story 5.2, NFR-8, Decision T)

Content review for Story 5.2, Work batch 1 (FR-16, NFR-8, PRD Decision T). It covers the 15 questions in `content/questions/copenhagen.json`, in the shape set by the Story 5.1 spec (#143/#146).

## Process

1. **Drafting (2026-12-07).** Claude Code (Opus 5.5, the orchestrating session) drafted the 15 questions with a source URL each. Christian Storum then changed the set: a question about the Little Mermaid statue (q03), one whose answer is H.C. Andersen (q11), and one about Kim Larsen and "This Is My Life" (q14).
2. **AI fact-check, six rounds (rounds 1–4 on 2026-12-07, rounds 5–6 on 2026-12-09).** Two subagents, A and B, checked every question without seeing each other's verdicts. A checked against the listed source; B against other sources. Rounds 1 and 5 covered all 15 questions; rounds 2–4 and 6 re-checked only the questions changed after the round before. Claude applied the corrections in the column "Change after check".
3. **Final check by Christian Storum (2026-12-09, done).** Christian went through every row of the current set (question, all four options, explanation and source) and approved all 15 (☑ in the last column), on the condition that every answer was confirmed by a reliable source. That check is under "Final source check" below.
4. **Independent review** by Thomas Rothe on the pull request.

## Schema check

Checked against the 5.1 schema on `story-5-1-work-rules` (2ce0a5a): the file loads. With it in place, the two 5.1 tests that require an empty questions folder fail as expected ("ships with an empty questions folder …" and "offers no work anywhere while content has no question sequence"); all 742 other unit tests pass. Those two tests must change when this file is merged after 5.1.

## Review table

- Questions: `content/questions/copenhagen.json` (15 questions, drafted by Claude Code, Opus 5.5, on 2026-12-07 and revised on 2026-12-09 in rounds 5–6).
- Checker A: an independent subagent that checked each question against its listed source.
- Checker B: an independent subagent that checked each question against other sources (official Danish sites, Tivoli, LEGO, Visit Copenhagen, the Danish foreign ministry, Stromma).
- The checkers did not see each other's verdicts. Neither rejected a question, and all 15 marked answers were confirmed by both.
- The table shows rounds 5–6 (R5, R6), the current set. Rounds 1–4 are kept under "Rounds 1–4: the earlier table" below.
- "Own knowledge": in round 5, Checker B checked 9 questions from general knowledge, without fetching a source. In round 6 every checked question had a fetched source.
- The round 6 fixes for q05, q13 and q14 were applied as the checkers proposed them and were not checked again.
- Christian Storum checks every row (column "Christian") before merge. Thomas Rothe reviews the PR independently.

| # | Question | Correct answer | Source | Checker A | Checker B | Change after check | Christian |
|---|---|---|---|---|---|---|---|
| q01 | What is Danish smørrebrød? | An open sandwich on buttered rye bread | https://en.wikipedia.org/wiki/Smørrebrød | OK | OK (own knowledge) | New wrong options (Danish dishes); herring removed from the explanation (would hint at q13); answer moved to D | ☑ |
| q02 | In which year did Tivoli Gardens open? (sight: copenhagen-tivoli) | 1843 | https://en.wikipedia.org/wiki/Tivoli_Gardens | OK | OK (lex.dk) | New wrong years; answer moved to A | ☑ |
| q03 | Which famous statue sits on a rock by the harbour in Copenhagen? | The Little Mermaid | https://en.wikipedia.org/wiki/The_Little_Mermaid_(statue) | OK | OK (own knowledge) | Wrong option 'The Little Match Girl' → 'The Steadfast Tin Soldier'; answer moved to C | ☑ |
| q04 | What does the name København originally mean? | Merchants' harbour | https://en.wikipedia.org/wiki/Copenhagen | R5 OK; R6 OK | R5 OK (own knowledge); R6 OK (lex.dk: Køpmannæhafn, 1253) | New wrong options (other harbours); explanation names Old Danish Køpmannæhafn (A, optional); answer stays A | ☑ |
| q05 | Which wild animals roam free in Dyrehaven, the old royal hunting forest just north of Copenhagen? | Deer | https://en.wikipedia.org/wiki/J%C3%A6gersborg_Dyrehave | R5 OK; R6 FIX: source says about 2,100 and 'oldest existing' | R5 OK, count varies (about 2,000–2,400); R6 OK (lex.dk, Naturstyrelsen) | New question (Christian): the deer in Dyrehaven replaces the mute swan. Explanation 'More than 2,000 deer' and 'oldest amusement park still in operation' (A, B); answer at B | ☑ |
| q06 | Danes call Danish pastry wienerbrød, "Viennese bread". What is it called in Austria? | Kopenhagener Plunder | https://en.wikipedia.org/wiki/Danish_pastry | R5 FIX: the source says Austria and Bavaria, not Vienna; R6 OK | R5 OK (austria-forum.org); R6 OK (austria-forum.org, de.wikipedia) | New question (Christian: too easy): what Danish pastry is called in Austria. Prompt 'in Austria', explanation 'some of the baking techniques' (A); answer at C | ☑ |
| q07 | In which decade was the Nyhavn canal dug? (sight: copenhagen-nyhavn) | The 1670s | https://en.wikipedia.org/wiki/Nyhavn | OK | OK (own knowledge) | New wrong decades; answer moved to D | ☑ |
| q08 | Which toy company was founded in Denmark? | LEGO | https://en.wikipedia.org/wiki/The_Lego_Group | OK | OK (own knowledge) | Wrong option Hasbro → Brio; answer moved to B | ☑ |
| q09 | Where does the Danish royal family live in Copenhagen? | Amalienborg | https://en.wikipedia.org/wiki/Amalienborg | OK | OK (own knowledge) | New wrong options (Danish palaces); answer stays A | ☑ |
| q10 | How do visitors climb most of the way up the Round Tower? | A wide spiral ramp | https://en.wikipedia.org/wiki/Rundet%C3%A5rn | OK | OK (rundetaarn.dk: no lift, narrow stair at the top) | New prompt 'most of the way up'; new wrong options; Peter the Great 1716 added to the explanation; answer at C | ☑ |
| q11 | Which Danish writer wrote the fairy tales "The Ugly Duckling" and "The Princess and the Pea"? | Hans Christian Andersen | https://en.wikipedia.org/wiki/Hans_Christian_Andersen | R5 FIX: explanation named 'The Little Mermaid' (q03's answer); R6 OK | R5 OK (own knowledge); R6 OK (lex.dk, andersen.sdu.dk, visitcopenhagen.com) | New wrong options (Danish writers); explanation names 'The Nightingale' and 'The Emperor's New Clothes' (A); answer at B | ☑ |
| q12 | What is the Danish dessert rødgrød med fløde? | Red berry pudding with cream | https://en.wikipedia.org/wiki/R%C3%B8dgr%C3%B8d | R5 FIX: risalamande not in the source; R6 OK | R5 OK (own knowledge); R6 OK (lex.dk) | Changed at Christian's request: new wrong options (Danish desserts); unsourced line on pronunciation removed; risalamande sentence removed (A); answer at D | ☑ |
| q13 | In the Middle Ages, huge shoals of which fish came through the strait between today's Denmark and Sweden every late summer and autumn and made the Danish king rich? | Herring | https://en.wikipedia.org/wiki/Scania_Market | R5 OK; 'Øresund' in the prompt hints at q15; R6 OK | R5 FIX: 'one third' only on en.wikipedia, lex.dk 'very considerable'; R6 FIX: the strait was not between Denmark and Sweden in the Middle Ages | New question (Christian): the medieval herring replaces the Gefion Fountain oxen. Prompt 'the strait between today's Denmark and Sweden' (A, B); explanation 'a very large income' (B); answer at C | ☑ |
| q14 | In 1971, people moved into an empty area of Copenhagen and declared it the free town of Christiania. What had the area been? | A military barracks | https://en.wikipedia.org/wiki/Freetown_Christiania | R6 FIX: residents bought only part of the land | R6 FIX: part of the area bought, the rest rented; 'army' disputed (dk.wikipedia, cphpost.dk, kk.dk) | New question (Christian): Christiania replaces Kim Larsen. Explanation 'military barracks' and 'bought part of the area' (A, B); answer at A | ☑ |
| q15 | Which bridge links Copenhagen with Malmö in Sweden? | The Øresund Bridge | https://en.wikipedia.org/wiki/%C3%98resund_Bridge | OK | OK (own knowledge) | New wrong options (Danish bridges); answer at B | ☑ |


## Final source check (2026-12-09)

Before ticking, Christian asked that every answer be confirmed by a reliable source, and named one point to check: the English title of *Prindsessen paa Ærten*. A third subagent, which did not see the earlier verdicts, fetched one source that is **not Wikipedia** for each question. All 15 answers are confirmed, and no wrong option is arguably right.

| # | Source (not Wikipedia) | Confirms |
|---|---|---|
| q01 | https://lex.dk/smørrebrød | rye bread spread with butter, with toppings |
| q02 | https://www.tivoli.dk/en/om/tivolis-historie | opened 15 August 1843 ("one of the world's oldest": visitdenmark.com) |
| q03 | https://lex.dk/Den_Lille_Havfrue | set up at Langelinie in 1913 |
| q04 | https://lex.dk/København | 1253 Køpmannæhafn, "the merchants' harbour" |
| q05 | https://lex.dk/Jægersborg_Dyrehave | about 2,400 deer, mostly fallow deer; bakken.dk: "the world's oldest amusement park" |
| q06 | https://austria-forum.org/af/AustriaWiki/Plunderteig | "Dänischer/Kopenhagener Plunder" (lex.dk also gives "Dänischer Plunder") |
| q07 | https://lex.dk/Nyhavn | dug 1671–1673 |
| q08 | https://www.lego.com/en-us/aboutus/lego-group/the-lego-group-history | founded 1932; "leg godt" |
| q09 | https://www.kongehuset.dk/en/palaces-and-the-royal-yacht/amalienborg/ | the Royal Family's residence in Copenhagen |
| q10 | https://www.rundetaarn.dk/en/the-spiral-ramp/ | the ramp winds 7½ times; Peter the Great, October 1716 (details called "not quite certain") |
| q11 | https://lex.dk/H.C._Andersen | 1805–1875, to Copenhagen in 1819; the three tales; Nattergalen: andersen.sdu.dk; Nyhavn: visitcopenhagen.com |
| q12 | https://lex.dk/rødgrød | berry pudding served with cream |
| q13 | https://lex.dk/Skånemarkedet | herring through the Øresund after midsummer; "meget betydelige indkomster" for the crown |
| q14 | https://lex.dk/Christiania | formerly the Bådsmandsstræde barracks; 2012 purchase: cphpost.dk (2 July 2012) |
| q15 | https://sundogbaelt.dk/en/road-and-rail-links/oresund/oresund-bridge/ | inaugurated 1 July 2000; motorway and railway |

**q11, the title.** The H.C. Andersen Centre (andersen.sdu.dk, Jean Hersholt's translation) and lex.dk use *The Princess on the Pea*, the literal translation. *The Princess and the Pea* is the established English title (University of Colorado fairy-tale project; tale type ATU 704). The prompt is kept as it is.

**Caveats, no change needed:** the number of deer in Dyrehaven varies by source (about 2,000–2,400; "more than 2,000" holds); the Peter the Great story is called "not quite certain" by the Round Tower itself, but is told there; the timing "late summer and autumn" for the herring comes from lex.dk ("after midsummer") together with the fair dates (24 August – October).

## Round 2 (2026-12-07)

Christian asked for a question about the Little Mermaid statue and one whose answer is H.C. Andersen. q03 (statue) and q11 (Andersen) are new; q11 replaces the Amalienborg guards question, which overlapped q09. Both checkers re-checked q03, q05 and q11 independently and found no question that gives away a later answer.

**No picture of the statue.** Edvard Eriksen died in 1959, so the statue is under copyright until the end of 2029 (Danish Copyright Act §63). Danish freedom of panorama (§24(2)) does not cover a picture where the artwork is the main motif and the use is commercial. Wikimedia Commons warns that the heirs sue over derivative works, and both checkers confirmed this with sources. An AI line drawing of the statue is still a copy of the work. q03 therefore has no picture of the statue: its `topic` is `sight`, and the sight picture will show Nyhavn or Tivoli. This is not legal advice; it is the cautious reading of the sources.

## Round 3 (2026-12-07)

Christian replaced the national bird question (q05) with a question about Kim Larsen and "This Is My Life". The question asks who had the hit, not who wrote it, because the songwriter credits differ (Gasolin'/Dan Beck/Mick Moloney on the 1976 Gasolin' album, Larsen on his 1977 solo album). Both checkers re-checked q05 independently. (Superseded by round 4.)

## Round 4 (2026-12-07)

Claude recommended, and Christian approved, keeping both the swan and the Kim Larsen question: the swan returns as q05 because q13 (the Gefion Fountain) is about a sculpture, so without the swan no question is about a living local animal for the animal picture (Decision T). The Kim Larsen question moves to q14 and replaces the currency question, the driest in the set. Its wrong options are now Danish singers of the same era. Both checkers re-checked q05 and q14 independently: both OK.

## Other findings from the checks

- **Tivoli sight fact** (`content/sights.json`): "often called the world's second-oldest". English Wikipedia now says third-oldest, after Bakken and the Wurstelprater in Vienna (B). The fact hedges with "often called", so it is left as is, and no question uses the ranking.
- **Nyhavn sight fact**: "lived in three of its houses". Visit Copenhagen confirms Nos. 20, 67 and 18 (B). The Wikipedia article lists only two (A). The fact is kept.
- **Balance**: in round 1, q09 and q11 were both about Amalienborg (B). Resolved in round 2: q11 is now the Andersen question.
- **Fetches that failed** (B): britannica.com (403) and a few 404 pages. For those claims B used search snippets from the named sources, as noted in its report.

## Round 5 (2026-12-09)

Christian's row-by-row check began with an overview of all 15 questions (options and explanation included). Claude pointed out that 7 of the 15 right answers were B, that several wrong options were easy to rule out (q09, q15), that q12 had an unsourced line ("famously hard to pronounce"), and that the oxen (q13) were a sculpture. Christian asked for: the answers shuffled, better wrong options, q12 changed, and better questions than the swan and the oxen. Claude checked the new facts on Wikipedia before proposing them; Christian approved the proposal before anything was written.

- **Shuffled:** the right answers are now D A C A B C D B A C B D C A B (A 4, B 4, C 4, D 3). The year and decade options stay in order.
- **New wrong options** from the same country or category in every question except q14.
- **New questions:** q05 (the deer in Dyrehaven) and q13 (the medieval herring), both about living local animals for the animal picture (Decision T). q06 now asks what Danish pastry is called in Austria, since "wiener" gave away Vienna. q10 asks how visitors climb most of the way up.
- Both checkers checked all 15. Checker A found two giveaways (q11 named "The Little Mermaid"; "Øresund" in q13 hinted at q15) and two claims missing from the sources (q06, q12). Checker B found that "a third of the king's income" (q13) is only on English Wikipedia. Claude proposed the combined fixes; Christian approved them.

## Round 6 (2026-12-09)

Christian replaced the Kim Larsen question (q14) with one about Freetown Christiania. Both checkers re-checked the 7 questions changed since round 5 (q04, q05, q06, q11, q12, q13, q14). Both found that the Christiania residents bought only part of the land, not all of it. Checker B also found that the strait was not "between Denmark and Sweden" in the Middle Ages, and proposed bringing back "Øresund". Claude kept "today's Denmark and Sweden" instead, because "Øresund" would give away q15. Checker A's optional rewording of the q14 prompt ("people occupied a former military area") was not used, because it would give away the answer.

**A correction to round 5:** the questions are always asked in the fixed order q01→q15, so only an earlier question can give away a later one. The q11 → q03 point (q11 comes after q03) was therefore not a real giveaway; the change is kept because it is harmless. The q13 → q15 point was real.

## Rounds 1–4: the earlier table

The table as it stood after round 4, before the changes on 2026-12-09.

| # | Question | Correct answer | Source | Checker A | Checker B | Change after check |
|---|---|---|---|---|---|---|
| q01 | What is Danish smørrebrød? | An open sandwich on rye bread | https://en.wikipedia.org/wiki/Smørrebrød | OK | OK | None |
| q02 | In which year did Tivoli Gardens open? (sight: copenhagen-tivoli) | 1843 | https://en.wikipedia.org/wiki/Tivoli_Gardens | OK | OK | None |
| q03 | Which famous statue sits on a rock by the harbour in Copenhagen? | The Little Mermaid | https://en.wikipedia.org/wiki/The_Little_Mermaid_(statue) | Round 2: OK | Round 2: OK (Visit Copenhagen); 'since 1913' loose (Expo 2010) | New question (Christian's request); explanation 'placed … in 1913' (B) |
| q04 | What does the name København originally mean? | Merchants' harbour | https://en.wikipedia.org/wiki/Copenhagen | OK | OK | None |
| q05 | Which bird is the national bird of Denmark? | The mute swan | https://lex.dk/nationalfugl | Round 1: OK. Round 2: FIX, 'voted' not in the Wikipedia source. Round 4: OK (lex.dk: TV viewers' vote, 1984) | Round 1: FIX, 1984 was a popular vote. Round 4: OK (da.wikipedia: DR viewers' vote, 11 Aug 1984) | Explanation 'chosen … in a TV viewers' vote in 1984'; source changed to lex.dk; Ugly Duckling line removed (would point to q11). Briefly replaced by a Kim Larsen question in round 3, then restored in round 4 as the only question about a living local animal (Decision T) |
| q06 | Danish pastry is called wienerbrød in Denmark. Which city does the name point to? | Vienna | https://en.wikipedia.org/wiki/Danish_pastry | FIX: Austrian bakers, not Viennese; origin story uncertain | FIX: traditional story stated as fact; Austrian bakers | Explanation: 'The story goes that Austrian bakers … around 1850' (A, B) |
| q07 | In which decade was the Nyhavn canal dug? (sight: copenhagen-nyhavn) | The 1670s | https://en.wikipedia.org/wiki/Nyhavn | OK | OK | None |
| q08 | Which toy company was founded in Denmark? | LEGO | https://en.wikipedia.org/wiki/The_Lego_Group | OK | OK | None |
| q09 | Where does the Danish royal family live in Copenhagen? | Amalienborg | https://en.wikipedia.org/wiki/Amalienborg | OK | OK | Prompt reworded: 'Where does the royal family live' (A, optional) |
| q10 | What do visitors walk up inside the Round Tower instead of a staircase? | A spiral ramp | https://en.wikipedia.org/wiki/Rundet%C3%A5rn | FIX: a short stair at the top; 'instead of stairs' too absolute | FIX: stairs on the final stretch | Prompt and explanation: ramp 'almost all the way to the top' (A, B) |
| q11 | Which Danish writer wrote the fairy tales "The Ugly Duckling" and "The Princess and the Pea"? | Hans Christian Andersen | https://en.wikipedia.org/wiki/Hans_Christian_Andersen | Round 2: FIX, 'most of his adult life' and 'three houses' not in the source | Round 2: OK (H.C. Andersen Centre, andersen.sdu.dk: three Nyhavn addresses) | New question (Christian's request), replaces the Amalienborg guards question; explanation trimmed to what the source says |
| q12 | What is the Danish dessert rødgrød med fløde? | Red berry pudding with cream | https://en.wikipedia.org/wiki/R%C3%B8dgr%C3%B8d | OK | OK | None |
| q13 | In the Gefion Fountain, which animals pull the goddess's plough? | Oxen | https://en.wikipedia.org/wiki/Gefion_Fountain | FIX: 'four' oxen only in the legend | OK | Explanation: four sons only in the legend (A) |
| q14 | Which Danish singer had a big hit in Norway with the song "This Is My Life"? | Kim Larsen | https://snl.no/Kim_Larsen | Round 3: FIX, 'grew up in Copenhagen' not in the source; hit in Norway only. Round 4: OK; no 'This Is My Life' by the other three found | Round 3: OK. Round 4: OK (norwegiancharts.com: no. 6, 11 weeks from 24 Nov 1978; no such song in the other three's da.wikipedia discographies) | New question (Christian's request), replaces the currency question; 'in Norway' added; explanation trimmed to what SNL says; songwriter left out (credits differ); wrong options changed from newer acts to Danish singers of the same era (Anne Linnet, Sebastian, Lars H.U.G.) so the answer cannot be guessed from age |
| q15 | Which bridge links Copenhagen with Malmö in Sweden? | The Øresund Bridge | https://en.wikipedia.org/wiki/%C3%98resund_Bridge | OK | OK | None |
