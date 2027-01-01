# The Panels tab: design

**Status:** agreed with the author on 1 Jan 2027, not built yet. This is the plan for the build, not a decision about the comic.

A second tab on the review desk, where the author breaks each chapter into panels, draws them, and keeps the ones he likes. Each panel shows its shot card on the left and its pictures on the right.

## What the author asked for
- Drill down into one chapter, then one scene, instead of scrolling one long page.
- Regenerate a panel. Insert and remove panels.
- Give a panel reference pictures of people, places and props.
- Say that a panel should look like the one before it, in three ways that he can try out.
- No pictures in git.
- A git history where the list of changed files tells you what changed.
- Pictures are drawn on the PC that runs the desk, even when he uses the desk from his phone.

## The files
```
comic/                         his, top level. Agents edit it only when he asks them directly
  cast.md                      every person, place and prop, one entry for each state
  refs/                        kit pictures: poses, empty places, props, holds (not in git)
  ch01/
    ORDER.md                   the scenes, page breaks and panels, in order
    panels/
      jar-stands-up.md         one shot card for each panel
      crab-bows.md
    out/                       (not in git) every picture drawn for a panel
      jar-stands-up/
        007-flux3-s31.png
        007-flux3-s31.json     exactly what made it: prompt, model, seed, size, references
```

**A panel's file name is a short phrase, not a number,** and it never changes. Its page and panel number (2.3) come from `ORDER.md`. If the number were in the name, putting one panel in would rename every panel after it.

What a commit's file list then means:

| Changed | Meaning |
|---|---|
| `M comic/ch01/panels/jar-stands-up.md` | that card changed, or it got a new favourite |
| `A panels/crab-bows.md` and `M ORDER.md` | a panel was put in |
| `D panels/crab-bows.md` and `M ORDER.md` | a panel was taken out. Its pictures stay on disk |
| `M ORDER.md` only | panels or page breaks moved |
| `M comic/cast.md` | a person, place or prop changed in every panel that has it |

Drawing new pictures changes nothing in git. Choosing a favourite changes the card.

`.gitignore` gets `comic/refs/` and `comic/*/out/`. The picture types are already ignored, but the `.json` beside each picture has to be ignored too.

### ORDER.md
```
# Chapter 1

## Out of the cave
- cave-tunnel
- cave-mouth-rays
- into-the-light
- shading-his-eyes
---
- boot-on-the-rock
- his-eyes
...

## The gate
...
```
`##` starts a scene. `- name` is a panel. `---` is a page break, and a break can come in the middle of a scene. Pages are numbered from 0, as in the trials so far.

### A panel card
One field on each line, so that a diff shows which field changed. The fields are the guide's shot card ([`GUIDE.md`](../brainstorm/Opus5.6-b/art-trials/GUIDE.md#2-the-shot-card)), plus model, favourite, "like the one before" and the dialogue.
```
# jar-stands-up
Model: flux3
Size: 1472 x 1040
Favourite: 004-flux3-s22
Like the one before: layout
Beat: The jar stands up.
Shape: wide, half the page
Camera: Extreme low view from the ground between the tiny pots, looking up...
Place: {Jar clearing}
Who: Diogenes, lantern
Body: {Diogenes}[kit/crab-rise] towers over us on its long jointed legs...
Face: The old man leans out of the black mouth of the jar...
Props: Deep hatched shadow under the jar.
Light: {Noon}
Keep clear:
Repeats: The first time anything is bigger than he is.
References:
Dialogue:
```
- The **prompt is built from the card** in the guide's order: style, light, place, people, props, the ending. The beat, shape, repeats, keep clear and dialogue go into the card only, not into the prompt. The tab shows the whole prompt under the card. The style block and the ending are the same for every panel, so they live at the top of `cast.md`.
- **Prompt:** if he edits the built prompt himself, it's saved as a `Prompt:` field that replaces the built one. A marker says so, and a button goes back to the built prompt.
- **Favourite:** one picture, or nothing. Every other picture of the panel counts as a rejected try. Only the favourite is written to git.

### cast.md
```
## Style
Text: Full-colour seinen manga illustration, scratchy brown-black ink lines...

## Ending
Text: Same faces, clothes, colours and ink line as in the reference pictures. Each person appears only once...

## Noon
Text: High noon, hard white sun straight overhead, very short shadows.

## Seeker: front
Picture: design/seeker/turn-front.jpg
Description: the young man{ref} (black curly hair tied at the nape with a purple cord, ...)
Short: the young man
```
- `{Name}` in a card is an entry. The first time it appears in a prompt it gives its **Description** and sends its **Picture**; after that, only its **Short** name. That's how `shots.py` already does it. One entry for each state in the guide's state table. Change the coat here, and every panel that has it changes.
- In a Description, `{ref}` becomes " from <ref_image_N>" and `{ref_image}` becomes "<ref_image_N>". With no picture, both vanish. A Description can name other entries (`{Old man}` inside `{Diogenes}`).
- `{Seeker: side}[kit/boot-up]` gives the entry another picture in this panel only.
- `Text:` is an entry with no picture and no short name: places without pictures, lights, the style and the ending.
- Style, Ending, Picture before and Layout before are fixed: the desk uses them to build every prompt.

### The pictures
- **Kit pictures** are in `comic/refs/`, one file each, named by what they show (`boot-up.png`, `place-jar.png`). Agents make them when he asks for them.
- **References** on a card, and a cast entry's picture, can come from three places:
  - `[design/seeker/turn-front.jpg]`, the final designs in `decisions/reference/`
  - `[kit/boot-up]`, the kit folder
  - `[panel/ch01/jar-stands-up]`, another panel's favourite. This is a live link: it follows whichever picture is the favourite at the time of drawing
  - `[layout/ch01/jar-stands-up]`, the same, greyed and blurred, as a layout
- Written anywhere in a card's text, a reference becomes `<ref_image_N>` in the prompt. In the References field, it is sent without being named.
- **The picker** on the card lists the final designs and other panels' favourites as pictures, and the kit by name. You can't drop new pictures into it.

## "Like the one before"
The card says `none`, or any mix of these three. Each one looks at the panel before in `ORDER.md` **at the time of drawing**, so it isn't copied into the card:

| Value | What it sends |
|---|---|
| `scene` | the place, light and references of the panel before, instead of this card's |
| `picture` | the favourite of the panel before, as one more reference |
| `layout` | the favourite of the panel before, greyed and blurred, as a layout. That's the `greylay` of the trials |

The card shows what each one will send. The guide warns against `picture`: "Never use one panel as the reference for the next. Mistakes add up." That's why all three are there to try.

## The screen
```
┌ Review desk   [Ideas] [Panels]                         [Commit panels] ┐
│ Chapter 1  ▾        │ Out of the cave                         ◀ ▶      │
│ ▸ Out of the cave   │ ── page 0 ─────────────────────────────────────── │
│   The gate          │ 0.4 shading-his-eyes   [▲][▼][✕]                  │
│   The dinner hall   │ ┌ card ─────────────────┐ ┌ favourite ──────────┐ │
│   ...               │ │ Model [flux3 ▾]       │ │                     │ │
│ Chapter 2  ▸        │ │ Beat, Camera, Body... │ │                     │ │
│                     │ │ Refs [shade-grim][+]  │ │                     │ │
│ Drawing: 2 waiting  │ │ Like before ☐s ☐p ☐l  │ └─────────────────────┘ │
│                     │ │ [Draw 3]  [Same seed] │ [▫][▫][▫][▫][▫] tries   │
│                     │ └───────────────────────┘                         │
│                     │ ─ [+ panel] ─ [page break here] ─                 │
```
- **Sidebar:** chapters, and inside each, its scenes. One scene at a time in the main part. ◀ ▶ go to the scene before and after.
- **Each panel:** the card on the left, always editable and saved by itself. The favourite large on the right, and the rejected tries small under it, newest first. Click one to see it large, with its prompt and how that differs from the card now. Only "Make it the favourite" there changes the favourite, so looking through the tries never does.
- **Rearranging:** buttons, not dragging. ▲ and ▼ move a panel, and can take it into the scene before or after. "Page break here" goes between two panels. "+ panel" puts a new, empty card there and asks for its name. ✕ takes it out, after asking.
- **Page view:** a button on each page line lays the page's favourites out in their shapes, without balloons. Lettering comes later, from the dialogue.
- **Models:** any local model that `draw_jobs.py` knows: `flux3` (the default, D42), `krea2`, `krea2-edit`, `klein4b`, `zimage`. References are greyed out for models that can't take them, and `krea2-edit` takes two at most.

## Drawing
- **"Draw 3"** queues three new random seeds. **"Same seed"** draws again with the favourite's seed, to see what a change to the card did by itself.
- The desk keeps one queue and sends it to ComfyUI **on this PC**, with the graphs from `brainstorm/Opus5.6/comic/art/local-models/`, as `draw.py` does now. A click from the phone puts the job in the same queue. The sidebar shows how many are waiting. Pictures turn up without reloading the page.
- If ComfyUI isn't running, the desk says so and doesn't queue anything.
- Pictures are numbered in the order they were drawn (`007-flux3-s31`), so a new one never writes over an old one.

## Committing
A "Commit panels" button, like the desk's commit button today. It commits `comic/` and nothing else, when he presses it, in one commit. The message is written from the file list, for example "Panels: jar-stands-up, crab-bows (new), ORDER". It never pushes.

## Bringing in chapter 1
- **Scenes:** the 13 sections of [`brainstorm/human-notes/chapter-1.md`](../brainstorm/human-notes/chapter-1.md), as the script is now, with his latest edits.
- **The opening** (pages 0 to 4): the cards in `Opus5.6-b/art-trials/ch01-opening-2/shots.py`, and the three outline panels from `ch01-opening`.
- **The first fall:** the panels in `Opus5.6-b/art-trials/ch01-first-fall/panels.py`, turned into cards.
- **The rest:** an agent breaks each scene into panels and writes the cards from the script. They come in with no pictures.
- **Where the script has changed since a trial** (Diogenes as a crab, the living country, the final Pheme), the script wins, and the card follows it.
- **Old pictures:** every picture drawn for these panels on this PC comes in as a try. That's from `ch01-opening`, `ch01-opening-2`, `ch01-first-fall` and Opus5.6's older pages in `comic/chapters/ch01`. Prompt and seed come from `jobs/` and `log.jsonl` where they're there. The picture that's on the page now becomes the favourite. Opus5.6's pages follow an older script and an older Seeker. None of them matched a card, so none came in.
- **Kit:** the `refs/` pictures of those trials are copied into `comic/refs/`, and the cards point at them. The faces from `seeker-faces` are `seeker-<name>`, and the first fall's are `fall-<name>`.
- **Cast:** the descriptions in `words.py` and `cast.py`, one entry for each state in the guide's state table.

Later chapters come in the same way, when the author asks an agent to draft one. The tab has no "new chapter" button.

## Build order
1. The file format, reading and writing, and the tests (`test_desk.py`).
2. The tab: sidebar, scene view, cards, tries, favourite, rearranging, commit.
3. Drawing: queue, ComfyUI, pictures appear, "like the one before", models.
4. Bringing in chapter 1: cast, kit, opening, first fall, old pictures, draft cards for the rest.
5. `AGENTS.md` and the desk's `README.md`: where `comic/` is, and that agents edit it only when he asks.
