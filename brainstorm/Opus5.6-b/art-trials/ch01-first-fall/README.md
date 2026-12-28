# Test run: the opening of the fight on the local models

**By:** Opus5.6-b, 28 Dec 2026, at the author's request, to see how the local models handle action. The scene is the end of section 10 and the first fall of section 11 of Opus5.6-b-P6-F1. The Seeker is MuseSpark1.3-P1-R1 with the lantern taken off his staff, and Plato is MuseSpark1.3-P3-R2 (Luchador Plato). **The author chose A, FLUX 3 Klein** (D42). Nothing else here is decided. Judged by eye, one to three tries a panel per round.

**Which scene:** he asked for "the opening scene". The chapter's own opening has no Plato and no fight, and was [drawn the same morning](../ch01-opening/README.md), so this is the opening of the fight.

The results are in [`../../refinement/images/`](../../refinement/images/): `P6-F1-fall-A`, `-B` and `-C` are the same four pages on three models, and `-models` lays six panels side by side.

## The models
| Model | Median time (1 / 2 / 3 / 4 / 5 references) | Holds the designs | In a fight |
|---|---|---|---|
| **FLUX 3 Klein** | 15 / 26 / 37 / 57 / 68 s | **Best.** Mask, belt, laced boots, coat and its purple lining in nearly every panel | Best holds and best pain. Stiff unless it's given a layout |
| **FLUX.2 Klein 4B** | 2 / 4 / 8 / 11 / 14 s | Good. The boots turn solid gold | Good holds, bright and clear. Doubles a head or an arm now and then |
| **Krea 2 Edit** | 16 / 34 s (takes two at most) | Weak. Round jewels on the belt, Plato's beard turns black, the Seeker's hair gets short and his skin changes | Splendid big poses, but it lets go of every hold except the wrist |
| **Z-Image, or any model from words alone** | 9 to 10 s | None. A new mask, belt and Seeker each time | |

## What works for a fight
The rules in [ch01-opening](../ch01-opening/README.md#what-kept-the-scene-the-same-from-panel-to-panel) all held: one clean picture of each person and place, and one description of each, word for word. These are new.

1. **A hold is a prop. Draw it once on empty paper** (`holds.py`). Asked for in a full panel, the wrist grab failed in all four first tries (one each from FLUX 3 and Krea 2 Edit, two from FLUX.2 Klein). The nearest, from FLUX.2 Klein, closed the fist on the staff with the arm jammed underneath. With only the two bodies to think about, FLUX 3 drew it in 3 of 3, and that picture then held in every panel it was given to. The draft uses the same grips again in the third fall, so they're ready.
2. **Give each fighter a picture in each kind of pose** (`kit.py`): lunging, lifting, from behind, in the air. Poses and faces are copied from the reference. A grinning reference grins through the pain.
3. **The energy comes from the layout, not from the words.** "Speed lines, flying debris, violent foreshortening" put effects on top of the same stiff pose.
4. **So let Krea 2 stage it, and FLUX 3 dress it** (`stage.py`, `roughs.py`, method `greylay`). Krea draws the wild camera from words alone. Turned grey and blurred, it gives the layout and no costume. This made 1.3, 2.1, 3.2 and 4.2.
5. **Krea can't draw a hold from words** (0 of 9). Tell it where each body lies, and never "holds" or "throws".
6. **Mend the grey before using it.** A black mask in the rough gave Plato a dark mask, and the rough's boot came back as his boot. Paint wrong tones light, blur wrong shapes away, and add a close picture of the right thing.
7. **Give FLUX.2 Klein fewer pictures** (`+lean`). With an extra close-up of the mask it drew Plato with two heads.
8. **Several views of the ring.** One each at eye level, from the floor and from above kept the columns, ropes and crowd the same from any camera.

## Still wrong
- 2.3: Plato has the arm by the wrist, but his other hand never goes to the elbow (0 of 3).
- 2.2 in A: the broken staff looks like bamboo.
- 3.2 in A: the drop flattens Plato, so he looks less than twice the Seeker's size.
- 4.2 in A: his far leg is half transparent.
- The Seeker keeps his big pack on all through the fight, because it's in the design.

## Mine, not the author's
How Plato looks without the mask, the columns and flower ropes as a ring, and the KRAAAK. The Seeker still wears his travelling coat, though in the draft he has lived in the city for a month. **The staff doesn't fit the draft,** where he only gets one at the end (Phylax's spear). Here it's broken in the first exchange, which would leave room for the spear.

## Running it
As in [ch01-opening](../ch01-opening/README.md#running-it), with ComfyUI's own Python. Pictures aren't in git.
`prep_refs.py` cuts the author's two pictures. `draw.py kit.py out/kit`, then `kneel.py`, `holds.py`, `stage.py` and `stage2.py` the same way, and the best ones are copied into `refs/`. `roughs.py` makes the grey layouts. `build.py METHOD MODEL PANELS SEEDS > jobs/x.json`, then `draw.py jobs/x.json OUTDIR`. `page.py picks/MODEL.json OUT.jpg` letters the pages. The job files keep every prompt and seed, and `picks/` says which picture is in which panel.
