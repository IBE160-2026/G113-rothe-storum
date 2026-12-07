# Review table: Copenhagen questions (Story 5.2, NFR-8, Decision T)

Content review for Story 5.2, Work batch 1 (FR-16, NFR-8, PRD Decision T). It covers the 15 questions in `content/questions/copenhagen.json`, in the shape set by the Story 5.1 spec (#143/#146).

## Process

1. **Drafting (2026-12-07).** Claude Code (Opus 5.5, the orchestrating session) drafted the 15 questions with a source URL each. Christian Storum then changed the set: a question about the Little Mermaid statue (q03), one whose answer is H.C. Andersen (q11), and one about Kim Larsen and "This Is My Life" (q14).
2. **AI fact-check (2026-12-07), four rounds.** Two subagents, A and B, checked every question without seeing each other's verdicts. A checked against the listed source; B against other sources. Round 1 covered all 15 questions; rounds 2–4 re-checked only the questions changed after each round. Claude applied the corrections in the column "Change after check".
3. **Final check by Christian Storum (pending).** Christian checks every row below and ticks the last column before merge. Nothing in this file records that approval yet.
4. **Independent review** by Thomas Rothe on the pull request.

## Schema check

Checked against the 5.1 schema on `story-5-1-work-rules` (2ce0a5a): the file loads. With it in place, the two 5.1 tests that require an empty questions folder fail as expected ("ships with an empty questions folder …" and "offers no work anywhere while content has no question sequence"); all 742 other unit tests pass. Those two tests must change when this file is merged after 5.1.

## Review table

- Questions: `content/questions/copenhagen.json` (15 questions, drafted by Claude Code, Opus 5.5, 2026-12-07).
- Checker A: an independent subagent that checked each question against its listed source.
- Checker B: an independent subagent that checked each question against other sources (official Danish sites, Tivoli, LEGO, Visit Copenhagen, the Danish foreign ministry, Stromma).
- The checkers did not see each other's verdicts. Neither rejected a question, and all 15 marked answers were confirmed by both.
- Christian Storum checks every row (column "Christian") before merge. Thomas Rothe reviews the PR independently.

| # | Question | Correct answer | Source | Checker A | Checker B | Change after check | Christian |
|---|---|---|---|---|---|---|---|
| q01 | What is Danish smørrebrød? | An open sandwich on rye bread | https://en.wikipedia.org/wiki/Smørrebrød | OK | OK | None | ☐ |
| q02 | In which year did Tivoli Gardens open? (sight: copenhagen-tivoli) | 1843 | https://en.wikipedia.org/wiki/Tivoli_Gardens | OK | OK | None | ☐ |
| q03 | Which famous statue sits on a rock by the harbour in Copenhagen? | The Little Mermaid | https://en.wikipedia.org/wiki/The_Little_Mermaid_(statue) | Round 2: OK | Round 2: OK (Visit Copenhagen); 'since 1913' loose (Expo 2010) | New question (Christian's request); explanation 'placed … in 1913' (B) | ☐ |
| q04 | What does the name København originally mean? | Merchants' harbour | https://en.wikipedia.org/wiki/Copenhagen | OK | OK | None | ☐ |
| q05 | Which bird is the national bird of Denmark? | The mute swan | https://lex.dk/nationalfugl | Round 1: OK. Round 2: FIX, 'voted' not in the Wikipedia source. Round 4: OK (lex.dk: TV viewers' vote, 1984) | Round 1: FIX, 1984 was a popular vote. Round 4: OK (da.wikipedia: DR viewers' vote, 11 Aug 1984) | Explanation 'chosen … in a TV viewers' vote in 1984'; source changed to lex.dk; Ugly Duckling line removed (would point to q11). Briefly replaced by a Kim Larsen question in round 3, then restored in round 4 as the only question about a living local animal (Decision T) | ☐ |
| q06 | Danish pastry is called wienerbrød in Denmark. Which city does the name point to? | Vienna | https://en.wikipedia.org/wiki/Danish_pastry | FIX: Austrian bakers, not Viennese; origin story uncertain | FIX: traditional story stated as fact; Austrian bakers | Explanation: 'The story goes that Austrian bakers … around 1850' (A, B) | ☐ |
| q07 | In which decade was the Nyhavn canal dug? (sight: copenhagen-nyhavn) | The 1670s | https://en.wikipedia.org/wiki/Nyhavn | OK | OK | None | ☐ |
| q08 | Which toy company was founded in Denmark? | LEGO | https://en.wikipedia.org/wiki/The_Lego_Group | OK | OK | None | ☐ |
| q09 | Where does the Danish royal family live in Copenhagen? | Amalienborg | https://en.wikipedia.org/wiki/Amalienborg | OK | OK | Prompt reworded: 'Where does the royal family live' (A, optional) | ☐ |
| q10 | What do visitors walk up inside the Round Tower instead of a staircase? | A spiral ramp | https://en.wikipedia.org/wiki/Rundet%C3%A5rn | FIX: a short stair at the top; 'instead of stairs' too absolute | FIX: stairs on the final stretch | Prompt and explanation: ramp 'almost all the way to the top' (A, B) | ☐ |
| q11 | Which Danish writer wrote the fairy tales "The Ugly Duckling" and "The Princess and the Pea"? | Hans Christian Andersen | https://en.wikipedia.org/wiki/Hans_Christian_Andersen | Round 2: FIX, 'most of his adult life' and 'three houses' not in the source | Round 2: OK (H.C. Andersen Centre, andersen.sdu.dk: three Nyhavn addresses) | New question (Christian's request), replaces the Amalienborg guards question; explanation trimmed to what the source says | ☐ |
| q12 | What is the Danish dessert rødgrød med fløde? | Red berry pudding with cream | https://en.wikipedia.org/wiki/R%C3%B8dgr%C3%B8d | OK | OK | None | ☐ |
| q13 | In the Gefion Fountain, which animals pull the goddess's plough? | Oxen | https://en.wikipedia.org/wiki/Gefion_Fountain | FIX: 'four' oxen only in the legend | OK | Explanation: four sons only in the legend (A) | ☐ |
| q14 | Which Danish singer had a big hit in Norway with the song "This Is My Life"? | Kim Larsen | https://snl.no/Kim_Larsen | Round 3: FIX, 'grew up in Copenhagen' not in the source; hit in Norway only. Round 4: OK; no 'This Is My Life' by the other three found | Round 3: OK. Round 4: OK (norwegiancharts.com: no. 6, 11 weeks from 24 Nov 1978; no such song in the other three's da.wikipedia discographies) | New question (Christian's request), replaces the currency question; 'in Norway' added; explanation trimmed to what SNL says; songwriter left out (credits differ); wrong options changed from newer acts to Danish singers of the same era (Anne Linnet, Sebastian, Lars H.U.G.) so the answer cannot be guessed from age | ☐ |
| q15 | Which bridge links Copenhagen with Malmö in Sweden? | The Øresund Bridge | https://en.wikipedia.org/wiki/%C3%98resund_Bridge | OK | OK | None | ☐ |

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
