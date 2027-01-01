# More faces for the Seeker

**By:** Opus5.6-b, 1 Jan 2027. The author asked for them after panel 3.3 of [the redrawn opening](../ch01-opening-2/README.md) failed six times for want of the right face. His design is final (D45) and isn't changed here. **He added these pictures to the final reference the same day (D55).** The copies to draw from are in [`decisions/reference/seeker/`](../../../../decisions/reference/seeker/README.md#more-faces).

## Eight expressions that chapter 1 asks for
|   |   |   |   |
|---|---|---|---|
| ![Stung](../../refinement/images/P1-face-stung.jpg)<br>**Stung.** Diogenes's "No", and the lots | ![Surprised](../../refinement/images/P1-face-surprised.jpg)<br>**Surprised.** He has no face ready | ![Listening](../../refinement/images/P1-face-listening.jpg)<br>**Listening.** Axiothea's school | ![Uneasy](../../refinement/images/P1-face-uneasy.jpg)<br>**Uneasy.** The lead tags. He sees, and says nothing |
| ![Glad](../../refinement/images/P1-face-glad.jpg)<br>**Glad.** The kennels, with no audience | ![Expectant](../../refinement/images/P1-face-expectant.jpg)<br>**Expectant.** He thinks that the tile is his | ![Shouting](../../refinement/images/P1-face-shouting.jpg)<br>**Shouting.** "Ask him what's in the clerk's sleeve!" | ![Straining](../../refinement/images/P1-face-straining.jpg)<br>**Straining.** Plato's holds |

## Six views at rest
|   |   |   |
|---|---|---|
| ![Front](../../refinement/images/P1-head-front.jpg)<br>**Front.** Upright at last | ![Turned to the right](../../refinement/images/P1-head-right34.jpg)<br>**Turned to the right.**  | ![A little from below](../../refinement/images/P1-head-below.jpg)<br>**A little from below.**  |
| ![Profile, left](../../refinement/images/P1-head-profile-left.jpg)<br>**Profile, left.**  | ![Profile, right](../../refinement/images/P1-head-profile-right.jpg)<br>**Profile, right.** No fur on this shoulder | ![Under his brows](../../refinement/images/P1-head-above.jpg)<br>**Under his brows.**  |

## Using them
- Full size (1024 px) is in the reference folder as JPGs, such as `expression-stung.jpg`. The PNGs they come from are in `refs/`, only on the author's PC. In a shot card: `"../seeker-faces/refs/face-stung.png"`.
- **Ask for "exactly the face, the expression and the angle of the head" in the picture.** Panel 3.3 then came out stung in 6 of 6.
- **He wears the coat in all of them.** From the dinner hall to the fight he's in the plain grey robe. Crop to the face, and describe the robe.

## What worked
- **Straighten the reference first.** His final expressions lean to one side, and the model copies the lean. Rotating the picture by 22 degrees, before the model saw it, gave an upright head in all 18 views.
- **Start from a face that's already near.** A calm head kept its sleepy eyelids, and only the mouth changed. Shouting and straining came right when they were drawn from his angry picture.
- **Go back to the original each time.** "Listening" drawn from a copy of a copy turned orange and doe-eyed. From his own picture it came right.
- **Say what the eyes, eyebrows and mouth do,** and not only the name of the feeling.

## Not right yet
- No view steeply from above or below. Both were asked for, and the camera hardly moved. A grey layout from Krea should do it.
- Stung, listening, uneasy, shouting and straining all face left. To get them facing right, mirror the picture and cover the fur, which belongs on his left shoulder only. `prep.py` does that for the calm head.

## Running it
ComfyUI must be running. `prep.py`, then from `../ch01-opening-2`: `python draw.py ../seeker-faces/heads.py ../seeker-faces/out/heads`, then `publish.py`. Then the same with `faces.py` into `out/faces`, `faces2.py` and `faces3.py` into `out/faces2`, `faces4.py` (nothing from it was kept) and `faces5.py` into `out/faces5`. 56 pictures, 14 minutes of drawing, FLUX 3 Klein.
