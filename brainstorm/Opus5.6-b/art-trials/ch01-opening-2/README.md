# The opening of chapter 1, redrawn by the guide

**By:** Opus5.6-b, 1 Jan 2027, at the author's request: "First write the guide, then use it to redraw the opening panels". It follows [the guide](../GUIDE.md), from the script in [`human-notes/chapter-1.md`](../../../human-notes/chapter-1.md) as it stood that day, with edits that weren't committed yet. FLUX 3 Klein (D42), with Krea 2 for the staging of one panel. **Nothing here is decided.**

| Page | What happens |
|---|---|
| ![Page 0](../../refinement/images/P6-F1-crab-p0.jpg) | **0.** Out of the cave. The three outline panels are the old ones. The last is new |
| ![Page 1](../../refinement/images/P6-F1-crab-p1.jpg) | **1.** The grassland, his eyes, the city |
| ![Page 2](../../refinement/images/P6-F1-crab-p2.jpg) | **2.** The small jars, and the big one stands up |
| ![Page 3](../../refinement/images/P6-F1-crab-p3.jpg) | **3.** The lantern at noon |
| ![Page 4](../../refinement/images/P6-F1-crab-p4.jpg) | **4.** "There are no men there." |

These are small, under 500 px (D43). Full size: `out/page-0.jpg` to `page-4.jpg`, only on the author's PC. The shot cards are in [SHOTS.md](SHOTS.md).

## What's new since [the first version](../ch01-opening/README.md)
- **The country is alive:** copper grass, and the city with its thread of blue light.
- **Pheme is the final Pheme** (D51).
- **Diogenes is a hermit crab,** as the script now says. P10 isn't decided. I used Opus5.6-f-P10-R1, which the author upvoted that day, and which answers his comment on the first crab.
- **The new lines** are in.
- **One page more,** so that the crab gets half a page to stand up in.

## Mine, not the author's
- His lantern is unlit, and has the shape of the one on the Seeker's staff, since he hands it on at the end. In the P10 picture it's square, and burning.
- One crab leg feels its way out of the jar while Pheme sniffs at the pots.
- The city reflected in the Seeker's eyes, his hand on Pheme's head, and every stance.
- The crossing isn't drawn: the herd, the wrecked ships, the stone hand, the stair.

## Still wrong
- **0.4, 4.1:** his head tilts the same way in both. 3.3 had the same fault, and was redrawn with [one of his new faces](../seeker-faces/README.md).
- **2.3:** the old man's robe and one arm show below the rim of the jar, as if through the clay. The handle is half hidden, and the lantern is rounder than in the other panels.
- **The crab's size changes:** as big as a house in 2.3, and a hut in 3.1.
- **3.4:** Pheme looks big beside the old man.
- **3.1, 4.3:** the lantern stands on the claw, where it should hang from it.

## Running it
ComfyUI must be running. With its own Python, from this folder:
1. `prep.py` collects the references. Run it again after each kit round, to copy the chosen pictures into `refs/`.
2. `draw.py kit.py out/kit`, then the same with `kit2.py` and `kit3.py`. `arc.py` paints the sky's arc into the jar's place picture. `draw.py stage.py out/stage`, then `roughs.py` for the grey layout.
3. `shots.py PANELS SEEDS > jobs/x.json`, then `draw.py jobs/x.json out/x`. `shots.py cards > SHOTS.md` writes the cards.
4. `page.py picks.json` lays out and letters the pages.

`words.py` holds every description. The cards are in their last state. The prompts and seeds that were really used are in `jobs/`, and `picks.json` says which picture is in which panel. Pictures aren't in git.
