# README run by a person outside the team (Story 4.5, AC1), 2026-12-12

The observation form from [spec 4.5](../implementation-artifacts/spec-4-5-readme-runnability-and-repository-check.md), filled in by Christian (observer) during the run over Teams with screen sharing, Saturday 12 December 2026. The run was done a day earlier than planned (Sunday 13 December), because the tester was available. Notes in Norwegian are Christian's own, kept verbatim. Christian's notes given in the Claude Code session during the run were added to the form by Claude Code and checked by Christian; the times without play were calculated from his stopwatch times.

**Rules for the run**

- The tester gets only the repository link, https://github.com/IBE160-2026/G113-rothe-storum, and follows only `README.md`. No spoken explanation.
- Git and a Node.js version from README → Prerequisites are installed beforehand; the clock starts at `git clone`.
- One team member observes (in person or by screen share), times each step and notes every pause or question. If help is needed, give it, and write down exactly what was said: it is a README gap.
- The tester is named only with consent; otherwise by role (for example "student in another IBE160 group").

**Attempt 1 (stopped at step 1)**

Observer's notes, verbatim:

- "skrev aldri inn git clone"
- "åpnet repoet, og innstallerte npm og den andre"
- "det stod ingnenting om git clone i readme"
- `git rev-parse --short HEAD` gave "not a git repository"; `pwd` showed the tester's home folder.

| Field                                                     | Value |
| --------------------------------------------------------- | ----- |
| Time attempt 1 was stopped                                | about 20.30 (time of the observer's message "skrev aldri inn git clone" in the Claude Code session) |
| Help given before attempt 2 (write exactly what was said) | The three commands `cd ~`, `git clone https://github.com/IBE160-2026/G113-rothe-storum.git` and `cd G113-rothe-storum` were pasted in the Teams chat one at a time. The spoken words were not written down. |

**The run (attempt 2, restarted with the clone command given as help)**

| Field                                          | Value                           |
| ---------------------------------------------- | ------------------------------- |
| Date and time                                  | 12.12.2026, about 20.36 (stopwatch 45:38, ended 21.22) |
| Tester (role, name only with consent)          | "Jespenskov Wedowski" (pseudonym; a person outside the group) |
| Observer                                       | Christian                       |
| Commit tested (`git rev-parse --short HEAD`) | 5cdd7f2                         |
| OS and version                                 | Windows 11 pro 26h2             |
| `node -v` / `npm -v`                       | v.26.15.0/11.21.3               |
| Browser used to play                           | Edge                            |
| Network (home, campus, mobile)                 | Home                            |

| # | Step (README section)                                                          | Start    | End      | Minutes | Result               | Pauses, questions, help                                                                                                                                                                                                                                                                                                                                                                                     |
| - | ------------------------------------------------------------------------------ | -------- | -------- | ------- | -------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1 | `git clone …` and `cd` into the folder                                    | 00.00    | 01.08    | 1.1 |                      | Stod ikke nevnt i readme                                                                                                                                                                                                                                                                                                                                                                                    |
| 2 | `npm install` (Install)                                                      | 01.09    | 01.43    | 0.6 |                      | Gjorde dette av seg selv.                                                                                                                                                                                                                                                                                                                                                                                   |
| 3 | `npx playwright install chromium` (Install; on macOS 13 see the Chrome note) | 01.44    | 6.56     | 5.2 |                      | han skjønner ikke hva han skal gjøre etter npx playwright og steg                                                                                                                                                                                                                                                                                                                                         |
| 4 | `npm test` (Scripts)                                                         | 07.23    | 07.55    | 0.5 | tests passed: not noted (100.74s on the screen) | yes                                                                                                                                                                                                                                                                                                                                                                                                         |
| 5 | `npm run dev`, open http://localhost:5173, start a journey and travel once   | 08.23    | 37.17    | 28.9 (about 1.5 to the first city) |                      | Clearly enjoying himself playing the game.<br />Went to Japan before he ran out of money, then started to do a shift. <br />Tok et skift i Sidney. før han begynte å vurdere andre muligheter. <br />Tok et nytt skift. <br />tok et tredje skift. <br />Called home only option. <br />Goal not reached. fikk 5 stempler. <br />Burde fått goal reached. Enjoyed himself for a good 30 minutes. <br />Read the start screens carefully; reached Copenhagen after about 1 min 30 s. 29 min of play in all. <br />Stopped `npm run dev` with q (found it in the terminal; not in README). <br />Ending: 6 stamps in Sydney, called home, lost a stamp, came to Bergen with 5 stamps and days left: "goal not reached". By the rules this is right: calling home ends the journey without the goal (`src/rules/end.ts`), and the Call home sheet says "Calling home ends your journey without the goal." The tester expected "goal reached". |
| 6 | `npm run test:e2e` (Scripts)                                                 | 39.30    | 45.38    | 6.1 | tests passed:66      | Måtte si at det var noe på script. Måtte si han bare skulle gjøre npm run test (said between step 3 and step 4, written here afterwards) |
|   | **Total** (AC1: under 10 minutes)                                        | about 20.36 (21.22 minus 45:38) | 21.22 | 45.6 (stopwatch 45:38) | Without the play beyond the first city (28.9 − 1.5 = 27.4 min): about 18 min |                                                                                                                                                                                                                                                                                                                                                                                                             |

**Findings**

| # | What happened                                                                                                                                                                                | README gap or code defect                                               | Fixed in (commit or PR)              |
| - | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------- | ------------------------------------ |
| 1 | Git and Node.js were installed before the clock started, with help. On Windows, PowerShell blocked `npm` until `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` was run. Not timed. | Neither (prerequisite; README → Prerequisites names the Node versions) | Windows note in README → Prerequisites, PR #187 |
| 2 | Attempt 1 stopped at step 1: README says nothing about `git clone`, and the tester never cloned the repository. The run was restarted (attempt 2).                                         | README gap                                                              | Quick start (clone step) and Git in Prerequisites, PR #187 |
| 3 | After `npx playwright install chromium` (end of Install) the tester did not know what to do next: README gives no order after Install; Scripts is only a table. | README gap | Quick start in README, PR #187 |
| 4 | The tester also ran `npm run build` (not needed). README does not say which commands a new user runs, or how to stop the game. | README gap | Quick start in README, PR #187 |
| 5 | I albumet står det map oppe til venstre, men man kommer bare til en ny side som man må trykke på en stor knapp for å komme tilbake til mapen.                                           | code defect                                                             | Not fixed |

**Verdict:** AC1 ☐ met ☐ met after fixes ☒ not met. Short reason: Not met. tester started enjoying the game.

**The tester's own words (optional):** what was unclear, what would have helped.

"Skulle tatt noen skift i de andre byene og." 

1. Han hadde ikke klart å finne ut av noe uten veiledning. men han visste ikke helt at han skulle teste masse ting. han trodde han bare skulle innstallere og spille gjennom spillet.
2. Han fant så mye rart. han fant mer enn han forventet. Han sier han ikke har noe kunnskap om dette og visste ikke hva han skulle finne der. Han sier han har sett git huber før når han bruker home assistant, da følger han enkle guider til hvordan han skal innstallere det.
3. Han ville hatt tydeligere instruksjoner i getting started. Han mener det er mye info. Install burde stått først. han mener det bare burde stå hvordan man innstallerer spillet, og så begynner man å spille.

### Optional, after the README run: double Back on an Android phone (#151)

Not part of AC1 and not timed. #151 asks whether a quick second Back can leave the game on a real phone; Thomas's check covered Chrome on a Mac only, not Android (#170). If the tester has an Android phone:

1. Open the online edition in Chrome on the phone: https://ibe160-2026.github.io/G113-rothe-storum/
2. Start a journey and stay on the Map. Press Back twice quickly. Expected: the player stays on the Map; the game is not left.
3. If there is time, do the same on the Can't-continue sheet and on the Journey summary.

| Field                        | Value                            |
| ---------------------------- | -------------------------------- |
| Phone model, Android version | Samsung galaxy s 25 ultra, AV 17 |
| Chrome version               | 158.0.81.27.107                  |
| Map: double Back | ☒ leaves the game. Observer's notes, verbatim: "det gikk ut av nettsiden, og tilbake til den siden han var før han lastet inn spillet"; "Spillet gikk ut etter to raske trykk" |
| Can't-continue: double Back | ☒ not tried |
| Journey summary: double Back | ☒ not tried |
| Notes | In Rome with €20 the game offered Call home, not Can't-continue; stopped there. |

The result is copied to #151. The Map left the game, so #151 stays open.
