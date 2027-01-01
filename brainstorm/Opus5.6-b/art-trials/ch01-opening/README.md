# Test run: the opening of chapter 1 on the local models

**By:** Opus5.6-b, 28 Dec 2026, at the author's request. The scene is section 1, "The waste", of Opus5.6-b-P6-F1. The Seeker is MuseSpark1.3-P1-R2 without the lantern, and Pheme is MuseSpark1.3-P2-3 (Skia). **The author chose A, FLUX 3 Klein** (D42). Nothing else here is decided. Judged by eye, one to five tries a panel.

The results are in [`../../refinement/images/`](../../refinement/images/): `P6-F1-waste-A`, `-B` and `-C` are the same three pages on three models, and `-models` lays five panels side by side.

## The fixed pages, 29 Dec 2026
The author asked for the faults in A to be fixed. By then the Seeker's design was final (D45), so he was redrawn in every panel from [`decisions/reference/seeker/`](../../../../decisions/reference/seeker/README.md), without the lantern. Small versions, under 500 px (D43), are `P6-F1-waste-final-p1` to `-p3` in the same folder. Full size: `out/pages-final.jpg`, only on the author's PC.

- **Fixed:** the hand is back over his eyes in 1.2. The cape is on his left shoulder only, everywhere, and the book is there. The small jars are ankle-high.
- **How:** new pictures of him walking, standing, with arms spread and shading his eyes (`prep_final.py`, `kit_final.py`). FLUX 3 wouldn't shrink the jars in a finished picture (0 of 3). Krea 2 drew the field in rows from words, and FLUX 3 added the lids and colours (`jars2.py`). Panels: `final.py`, picks in `picks-final.json`.
- **A cut from an old panel works as a prop.** FLUX 3 put the old man on top of his jar until it was given a cut-out of him climbing in (`climb.py`). Then 2 of 2 were right.
- **Say what the hand holds.** The staff vanished in 2.4 until the text said that his right hand grips it.
- **Still wrong:** the old man's eyes are very pale (asking for grey irises changed nothing, 0 of 2), and Pheme stands in the last panel where she should sit.
- **Pheme in these pictures is out of date.** She's Skia, as he asked for this test. Her design is now final (D51): [`decisions/reference/pheme/`](../../../../decisions/reference/pheme/README.md). On 1 Jan 2027 the scripts were changed to match, with a picture of her for each kind of pose (`prep_pheme.py`, and `dog` in `panels.py`). The pages haven't been redrawn, and the old job files keep the prompts that made them.

## The very first page, 29 Dec 2026
The author asked for a page before page 1: "a series of panels of following the Seeker, close up from behind, exiting the cave. We should only see his silhouette as he walks out into the blinding light, until he finally emerges, hand shielding his eyes." It has four panels and no words. Small version: `P6-F1-waste-final-p0` in the same folder. Full size: `out/page-exit.jpg`, only on the author's PC.

- **How:** `prep_exit.py` fills his outline from the final back view with black, and that is the only reference in the silhouette panels, so no costume colour can leak in. `exit.py` holds the prompts, `page_exit.py picks-exit.json` lays out the page and crushes the outline to solid black.
- **The face in the reference beats the words.** The last panel smirked in 7 of 7 with `shade.png`, whatever the text said, so it now gets the grim face from panel 1.2 (3 of 3 without a smirk).
- **Say where the staff is and which hand holds it.** Otherwise it stood by itself (4 of 4). With the arm described, 3 of 3 held it. It changes to his left hand here, because the right one shades his eyes.
- **Pheme appears only in the last panel.** In the close-ups from behind she is below the frame.

## The models
| Model | Median time (1 / 2 / 3 / 4 / 5 references) | Holds the designs | Weak at |
|---|---|---|---|
| **FLUX 3 Klein** | 15 / 26 / 38 / 53 / 72 s | **Best.** Coat, lantern, dog's stump and both her eyes in nearly every panel | Copies the pose of its reference |
| **FLUX.2 Klein 4B** | 2 / 4 / 6 / 10 s | Good on the coat. The dog sometimes grows a tail, the lantern is often lit | Plainer faces, extra bodies in one crowded panel |
| **Krea 2 Edit** | 19 / 34 s (takes two at most) | Weak. Kerosene lantern in every panel, a tail on the dog, the coat turns half black | Best staging and acting of the three |
| **Z-Image, or any model from words alone** | 10 to 15 s | None. Short tunic, dog with a tail, a new face each time | |

## What kept the scene the same from panel to panel
1. **One clean picture of every person, prop and empty place first.** Then each panel gets the pictures of what's in it, and nothing else. No panel was used as a reference for the next.
2. **One description per person, word for word the same in every panel** (`build.py`). Only the action changes.
3. **Whatever is in the frame needs its reference, even if only the feet show.** "A man's boots" brought in a stranger in trousers.
4. **Don't mention what's out of frame.** Naming the staff in a close-up put a stick in the sky. Close-ups have their own short description.
5. **For a new angle, leave the front view out.** Asked for a profile with the front view as reference, FLUX 3 drew the front view again, twice. From the back view and the face, it drew a true profile in 2 of 2.
6. **When FLUX 3 won't take the pose, let Krea stage it and give FLUX 3 a blurred grey copy** (`greylay`). From a finished-looking Krea picture it copies the wrong costume too. From the grey one it takes only the layout. Dark and light still leak through, so paint wrong tones over first (`roughs.py`), and add the place's picture for its colours.
7. **One picture can hold a whole page** (`onepage.py`). Four panels came out with the same cast twice in two tries. The panels are small, and he falls back into his reference pose, so it's for roughs.
8. Draw a panel in the shape it has on the page. A square close-up cropped to a strip loses the chin.

## Still wrong in the first version
- FLUX 3: the leopard hide covers both shoulders in the last panel, and one only in the others. The raised hand is missing in the close-up. The old man's eyes are very pale in his close-up.
- The small jars are bigger than a loaf.
- The dog's sitting reference grew a tail in 2 of 2, so only the standing one is used.

## Mine, not the author's
How Diogenes looks, the thin ring in the sky (it's in Opus5.6's bible), and the cave and the jars. The lantern is the one in MuseSpark1.3-P1-R2, since Diogenes hands it on at the end.

## Running it
ComfyUI must be running (see Opus5.6's `local-models/README.md`). Pictures aren't in git.
`prep_refs.py` cuts the author's picture of the Seeker, and `prep_pheme.py` copies Pheme's final pictures. `draw.py kit.py out/kit` draws the rest of the kit (`side.py` the profile), and the best ones are copied into `refs/`. `build.py METHOD MODEL PANELS SEEDS > jobs/x.json`, then `draw.py jobs/x.json OUTDIR`. `page.py out OUT.jpg picks-MODEL.json` letters the pages, and `compare.py` makes the comparison. The job files keep every prompt and seed that was used.

For the first page: `prep_exit.py`, then `exit.py PANELS SEEDS > jobs/x.json`, `draw.py jobs/x.json out/exit`, and `page_exit.py picks-exit.json`. `jobs/exit.json`, `exit-r2.json` and `exit-r3.json` are its three rounds.
