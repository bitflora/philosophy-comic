# Test run: the opening of chapter 1 on the local models

**By:** Opus5.6-b, 28 Dec 2026, at the author's request. The scene is section 1, "The waste", of Opus5.6-b-P6-F1. The Seeker is MuseSpark1.3-P1-R2 without the lantern, and Pheme is MuseSpark1.3-P2-3 (Skia). **The author chose A, FLUX 3 Klein** (D42). Nothing else here is decided. Judged by eye, one to five tries a panel.

The results are in [`../../refinement/images/`](../../refinement/images/): `P6-F1-waste-A`, `-B` and `-C` are the same three pages on three models, and `-models` lays five panels side by side.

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

## Still wrong
- FLUX 3: the leopard hide covers both shoulders in the last panel, and one only in the others. The raised hand is missing in the close-up. The old man's eyes are very pale in his close-up.
- The small jars are bigger than a loaf.
- The dog's sitting reference grew a tail in 2 of 2, so only the standing one is used.

## Mine, not the author's
How Diogenes looks, the thin ring in the sky (it's in Opus5.6's bible), and the cave and the jars. The lantern is the one in MuseSpark1.3-P1-R2, since Diogenes hands it on at the end.

## Running it
ComfyUI must be running (see Opus5.6's `local-models/README.md`). Pictures aren't in git.
`prep_refs.py` cuts the author's two pictures. `draw.py kit.py out/kit` draws the rest of the kit (`side.py` the profile), and the best ones are copied into `refs/`. `build.py METHOD MODEL PANELS SEEDS > jobs/x.json`, then `draw.py jobs/x.json OUTDIR`. `page.py out OUT.jpg picks-MODEL.json` letters the pages, and `compare.py` makes the comparison. The job files keep every prompt and seed that was used.
