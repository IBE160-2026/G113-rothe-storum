# Quiz pictures: process and subagent brief (Story 5.2, D3, #157)

Each city gets 3 new quiz pictures (local food, a local animal, one more local motif that is not one of its sights). They are drawn with the same pipeline and ink style as the sight polaroids (`lib.py`), one script per picture: `quiz-<destId>-<id>.py` writes `public/assets/quiz/<destId>-<id>.svg`.

Copenhagen (2026-12-10) set the method below. Claude's own first drafts were rejected by Christian ("far from good enough"). The pictures that passed were made by one design subagent per picture with the brief in this file, checked by the main session, and approved by Christian after four rounds. Reuse the brief for the next cities so they take fewer rounds.

## Steps

1. **Motifs:** pick 3 motifs tied to quiz questions (D1 `picture`). Under decision B (Christian, 2026-12-10) the picture is shown with the question before the player answers, and it may give a hint about the answer.
2. **Reference photos:** search Wikimedia Commons with the API (with backoff: it answers HTTP 429 quickly). Keep only CC0, PD, CC BY or CC BY-SA. Look at every candidate before proposing it. Show Christian a local review page (thumbnail, file page link, author, licence, what will be left out) and wait for approval.
   - Prefer **one clear subject**: one pastry, one animal side-on, one free-standing building. Busy photos (a whole display case, a herd, a landmark between neighbours) produced weak drawings.
   - When approving photos, ask whether landmarks in the background should be included rather than leaving them out by default (London: Christian wanted The Shard in). If a subject goes outside the frame, the subagent must report its assumption (London: the top of The Shard).
   - Download the approved photos at 1280 px into the scratchpad.
3. **Design subagents:** one `general-purpose` subagent per picture, all in parallel, running in the background, with the brief below. Each owns only its script and SVG, and none commits. A subagent that stops on a network error (ENOTFOUND) is resumed with SendMessage from its saved state. No work is lost.
4. **Main-session review:** look at each render before Christian sees it, and send it back with concrete points if it is not ready. Typical points from Copenhagen are listed under "Lessons" below.
5. **Contact sheet** for Christian: previous round, new round, reference photo; the city's 3 pictures next to its polaroids; dark mode; 320 px. Christian's feedback goes to the same subagent (SendMessage), which keeps its context. Open the sheet on the reviewer's screen with `open`, don't just give the path. An "ok" given before the pictures have been seen is not approval (London).
6. After approval: one local commit per city with the scripts and SVGs. The credits go into D1's `pictures` entries and the README later. The drawing's licence follows the rule in `tools/sight-drawings/README.md`: CC BY-SA 4.0 after a CC BY or CC BY-SA photo, CC0 1.0 after a PD or CC0 photo.

## Brief template

Replace the `<…>` fields. The first comment line of the script must be the credit line in exactly this format: `# Reference photo: File:<title> by <author> (<licence>), <Commons URL>`.

```text
You are a design subagent making ONE quiz illustration for the Worldbound game (a student project, IBE160).
Focus hard on design quality. It must match the quality and style of the game's existing sight polaroids.

## Your file (you own only these)
- Script: <worktree>/tools/sight-drawings/quiz-<destId>-<id>.py
- Output: public/assets/quiz/<destId>-<id>.svg (via save(d,"<destId>-<id>",QUIZ), where
  QUIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","public","assets","quiz"))
Do not touch any other file. No commits and no git write commands. Other agents work in the same worktree.

## Motif
<what it shows>. Quiz question <destId>-qNN: "<question>" (answer: <answer>).
Reference photo: <scratchpad path> (<size>; File:<title> by <author>, <licence>). <what the photo shows>.
Trace the photo: read the outline, proportions and details from it, do not invent shapes.
Leave out: lettering, signs, logos, people, <motif-specific limits from the review table>.
First comment line of the script: <exact credit line>.

## Style: match the polaroids
Render and study (zoomed) public/assets/sights/<destId>-*.svg and two or three other polaroids
<name a close model, e.g. istanbul-galata-tower.svg for a round tower>. Read lib.py (D(), layers with
occluders, hatch, hatch_poly, leafy, tree, cobbles, W1–W4 = 4.5/2.6/1.6/1, save) and README.md.
Ink recipe (approved by Christian for the street drawings, #112):
- clean lines, clear line-weight hierarchy (W1 silhouettes, W2 structure, W3 detail, W4 texture);
- one light source from the upper left, shade as 45° hatching, denser in deeper shade;
- texture only where it describes a surface, never noise everywhere;
- nothing floats, nothing drawn on top of what should be in front of it (layers and occluders);
- a skilled pen-and-ink illustration with volume and depth, not flat diagram shapes.

## Technical rules (NFR-7)
Canvas 800×600. viewBox="0 0 800 600", the theme <style> block first, strokes in currentColor inside
fill="none" groups, no <text>, scripts, images or external references, fills only inside <mask>.
Python 3 standard library only. Under about 60 KB. Christian can allow more for dark motifs (the London ravens: 80 KB). Run `npx vitest run tests/content` at the end.

## Working method
1. A coordinate grid over the reference photo, mapped to 800×600.
2. Render with headless Chrome:
   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu
   --hide-scrollbars --screenshot=OUT.png --window-size=800,600 "file:///path/to.svg"
   Plus an overlay on the photo (~50% opacity) and zoomed crops (2–3×).
3. At least 4 rounds of self-critique: list concretely what is wrong, then fix it. Check at 320 px wide
   and in dark mode (render a copy with color #f4efe1 on a dark background).
4. Work files in <scratchpad>/agent-<id>/.

## Report back (short)
Design decisions, final render path and overlay path, weaknesses you still see, and confirmation
that the content rules hold.
```

## Lessons from Copenhagen

Points the main session or Christian had to send back. Put the relevant ones in the brief from the start:

- **Hatching:** uniform 45° hatching over a whole animal turns it into a striped block. Leave the lit back white, and shade only the underside, the neck and the haunch. For animals, use the species' markings (spots, back stripe, rump patch) rather than tone.
- **Animals:** trace the outline from the overlay and do not draw wider than the photo. Christian found the first traced buck too heavy. Give the animal room in the frame (about 80–85 % of a tight fit), and use dense, taller grass in irregular clumps that partly hide the hooves. Leave out anatomical details that look odd in a family game (a sheath tuft). Fewer, well-drawn animals beat a herd.
- **Buildings:** a landmark that stands alone in the photo should stand alone in the drawing. Neighbours squeezed in on both sides were rejected. Aim for the real height-to-width ratio.
- **Food:** a single item on a plate works. A whole display case did not. Watch for shapes that read as a face (round custard plus round nuts). Plates and dishes need clean, symmetric geometry in correct perspective, with some table showing around them. When Christian preferred a traced version over an idealised one, the subagent restored it from its saved code. Ask subagents to keep a copy of each round's script in their work folder.
- **Trees:** cloud-like scalloped crowns read as cartoons. Use the polaroid tree language (lib `leafy()`/`tree()`, a shade side, a trunk with bark and roots).
- **Empty areas:** a picture lighter than the polaroids looks like a colouring-book page next to them. Add moderate form hatching and a quiet background (a tree line, meadow texture, a few clouds and birds as in the polaroids).

## Lessons from Tokyo and London

- **Dark animals:**
  - The Copenhagen rule "leave the lit back white" applies to light animals. A dark animal needs strokes over the whole body, not a white back (Tokyo, the tanuki).
  - Ravens drawn with long, straight hatching became "striped sacks". What worked was curved strokes that follow the feathers, crosshatching in the shade, and white highlight edges only on the crown and shoulders, with the head darkest (London).
  - That costs file size, so ask for an exception early.
- **Texture that looks like text:** scribbled feather strokes read as handwriting (London). Check that no texture can be mistaken for lettering.
- **Background in a square photo:** if a background motif disappears in the 4:3 crop, ask for variants (crop the motif, or make the subject smaller) and let Christian choose (London, the tower behind the ravens).
- **Photo taken from above:** it needs a high horizon (Tokyo).
- **Bushes in the background:** `leafy()` bushes there easily become wavy cloud shapes. A lawn that fades out worked better (Tokyo).

## Lessons from batch 2 (Rome, Istanbul, New York, Sydney)

- **Candidates:** draw 4 candidates per city instead of 3, so Christian can drop the weakest. Ring-shaped pastry is hard: the bagel still read as a doughnut after 13 rounds (its hole read as an eye) and was replaced by cheesecake. Food and animals work best zoomed out, with less detail (the café series).
- **Things that read as something else:** cream that reads as bread (maritozzo), a drum that reads as balloons (Pantheon), trees that read as baobabs or clouds (Central Park), cat faces that read as emoji, a tablecloth that reads as TV static (pavlova), and paths that read as map lines (Bondi). Check each render for this before Christian sees it.
- **Wide landscapes** (Bondi; Three Sisters and Bondi Icebergs were dropped after 9–17 rounds): give each plane its own texture (sand, water, grass, town), so sand and grass do not look the same. Draw the town as varied buildings, not a wall of boxes. Avoid cartoon clouds and a large empty sky. A small zoom (1.12) fixed a picture that had first too much foreground, then too much sky.
- **Whales:** the tail flukes are horizontal, not a vertical fish tail. The body is full, not eel-thin, and the flipper stays separate from the body. Crosshatching over a large body reads as a net. Leave out stripes for deep water. Parts outside the photo (the flukes) are drawn from the species' shape and noted in the script.
- **Two photos, one choice:** when no single photo is clearly best, draw one version from each and let Christian choose (Bondi G and I).
- **Deliberate changes from the photo** (a perch made horizontal, flats behind the Rome cats removed, a lifeguard tower added) are noted in the script, next to the credit.
- **SVG bug:** an empty `M` in path data hid the wave crests. If part of a drawing is missing, check the path data.
- **Credits:** line 1 must say `(Public domain)` or `(CC0)` exactly, or the licence test fails. A drawing made from two photos credits both: "after photos by A and B".
- **No picture is fine:** a question without `picture` shows no picture (no empty box), so a weak drawing can be dropped without changing the question (the Sydney cockatoo).
