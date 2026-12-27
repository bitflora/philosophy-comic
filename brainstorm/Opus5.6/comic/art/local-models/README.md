# Local image models (the author's PC, tried 2026-12-26)

**The author has chosen this route (D30).** Which model and method is still open (Q21). Rounds are in the order they were done, so later ones overrule earlier ones.

- `round1/alcibiades-options.jpg`, `round1/thratta-options.jpg`: best picture for each direction. `round1/model-comparison.jpg`: same prompts on all three. `round1/full/`: all 78 pictures and timings.
- Run: start ComfyUI (`%USERPROFILE%\tools\ComfyUI`, v0.50.0, own `.venv`, `main.py --listen 127.0.0.1 --port 8188 --disable-all-custom-nodes`), then `python run_trial.py round1.json OUTDIR`. `fetch_models.py` downloads the models; `models.py` holds the node graphs.

| Model | Median time (832x1216) | Read | Publishing |
|---|---|---|---|
| Krea 2 Turbo | 9.1 s | Best line and ink, ordinary bodies and ages. Tends to Roman armour, made the fallen idol a woman, ignores some props | Commercial use free under $1M revenue and 50 seats; asks for content review |
| FLUX.2 klein 4B | 1.6 s | Good worn faces, follows odd ideas. Extra hands and poles, orange "sunburn", puts blood where burns were asked | Apache 2.0 |
| Z-Image-Turbo | 6.4 s | Clean but superhero-like; Thratta too young and lean | Apache 2.0 |

Prompt lessons: "iron fire-socket" draws a plunger (say "open iron basket" or "torch bracket"). Burn scars on palms did not come through on any model. No model drew the guard being knocked off his feet.

## Round 2: Al, plain at rest and cocky in a fight (2026-12-26)

The author asked for him "fairly plain looking and humble", with the cockiness coming out in a fight. `round2/al-pairs.jpg` shows six pairs; `round2/full/` has all 54 pictures. Not picked yet; I recommended 4, the old soldier.

- **Best route so far:** Krea 2 draws the resting picture, then FLUX.2 klein 4B redraws him from it (`--models klein4b-edit`, about 3 s). By eye the redraw kept the old soldier recognisable in 3 of 3 tries. Others drift: beards appear on the clean-shaven pilgrim (2 of 3), the nobody turns handsome.
- Krea 2 from words alone keeps clothes and face type well, but ignored the grin in every fight picture: he always scowls.
- Redraw faults: dog masks become dog heads, pole tips change, extra hats and guards. Don't write "same beard" for a clean-shaven man, and don't ask for a hat to fly off.
- "Empty open iron basket" draws a wicker basket. The burnt palms still need work.
- `run_edit.py` on the author's PC does the same job as `run_trial.py --models klein4b-edit` here; copy `models.py` and `run_trial.py` over before the next round. A file changed within the last minute may be copied to his PC in its old version, so wait or check its size.

## Round 3: Al locked, two test panels (2026-12-26)

The author picked 6, the Nobody. `round3/al-locked.jpg` is the summary; `round3/a`, `round3/b` hold every picture; `round3a.json`, `round3b-*.json` the prompts. These are tests only: chapter 1 is being rewritten.

**His pictures, in `refs/`:** `al-plain` (body, pole with the iron cup), `al-face`, `al-smirk`, `al-grin`, `al-goggles`. `guard` is a Guardian. Pass them by name in a job for `draw_jobs.py` (replaces `run_edit.py`).

**How to draw a panel with a known character**
1. *Action or a crowd:* Krea 2 draws the whole panel from words (6 seeds), then FLUX.2 klein changes only the head, with the panel as image 1 and the face with the right expression as image 2 ("Keep image 1 exactly as it is... Change only the head"). Worked in 12 of 12 by eye: pose, guards and background stayed.
2. *Quiet panel, one figure:* klein straight from `al-plain` + `al-face`. Face, cloak and pole held in 6 of 6, but the pose stays close to the reference, and it ignored the guard reference (wrong guards in 6 of 6).

**Still open:** the pole loses its iron cup in route 1. Palm scars look like a fresh wound ("pink", "burn"). Klein adds modern European streets unless the city is described. Ask for the grin in the face picture, not in words.

## Round 4: Plato and Aristotle options (2026-12-26)

`round4/plato-options.jpg`, `round4/aristotle-options.jpg` (six each), `round4/silhouettes-and-tests.jpg` (outlines beside Al, Plato's shadow, the three walking). Prompts in `round4.json`. Not picked yet; I recommended Plato 4 and Aristotle 6.

- Krea 2 draws the small man with the giant black shadow, and all three men in one panel with the right heights, from words alone (3 of 3 and 4 of 4). Al's face there is generic: finish with the head swap from round 3.
- Plato's scorched cuffs did not come through on any design. "Cup" on the pole can turn into a mug with a handle: say "iron socket like an open pipe".

## Round 5: rough panels from the competing chapter 1 versions (2026-12-26)

One sheet per version in `round5/` (`a-` to `d-`), all 60 pictures in `round5/full/`, prompts in `round5-bases.json` and `round5-finals.json`. Roughs only: Plato, Aristotle, Thratta and Axiothea are stand-ins.

- **The head swap can hit the wrong person.** With a second large frontal figure in the panel, klein put Al's face on Thratta and on the masked Guardian (9 of 9 pictures). It worked where he was the biggest or only bare face (9 of 9), though it can also alter the others (Aristotle lost his beard in 1 of 3, thinned in 1). Crop to Al, swap, paste back; not tried yet.
- Not drawn from words: a child hanging from an edge (0 of 3, she stands), a mask with a crack, a shadow taller than its owner's neighbour when the wall is small, statues visibly changing (mostly plain stone).
- "Row of coloured lights" draws a string of party bulbs. Say "distant cities, each glowing its own colour".

## Round 6: Plato 1 and Aristotle 6, picked by the author (2026-12-26)

`round6/plato-and-aristotle.jpg` (looks, expressions, the three together), `round6/shadow-or-light.jpg` (what stands behind Plato: waiting for the author), `round6/full/` (48 pictures), prompts in `round6.json`.

- **References in `refs/`:** `plato-` body, face, warm, grave, afraid; `aristotle-` body, face, curious, scorn, angry. Faces held in 18 of 18 by eye.
- **The author: Plato does not run the cave.** He got out and goes back down for the others. No scorched sleeves, no puppeteer.
- Three references at once in klein mixes the people up (4 of 4: extra boy, swapped beards). Krea from words keeps the three apart (4 of 4); put faces in afterwards, one cropped head at a time.
- "Very small, short" draws Plato squat, with a child's proportions. Next time: "slight, a head shorter than the others, ordinary adult proportions", and "long mantle to the ankles".
- With the hood up, his shadow looks like the Grim Reaper.
- Turnaround: fine for Plato. Aristotle loses his mechanical arms or wears them as gauntlets (3 of 3), so use `aristotle-body`.

## Round 7: panels for the new chapter 1 (2026-12-26)

`round7/chapter-1-panels.jpg` is the sheet, `round7/panel-*.png` the nine panels, `round7/full/` all 84 pictures, `round7*.json` the prompts. They follow `chapters/ch01/script.md`. No shadow, light or cave business around Plato (he is just a tired old man).

**Best way to put Al's face in a crowded panel (worked in 20 of 20 by eye):** cut a square of about 2.5 heads around him, enlarge it to 1024, let klein change only the face (image 1 the crop, image 2 `al-face` or `al-grin`), shrink it, paste it back with a soft edge. Nobody else is touched. `crop_heads.py` and `paste_heads.py` in `local-models\` on the PC do this; edit the boxes at the top. Pick a result whose head stayed the same size as in the crop.

- Plato's height is right with: "slight, thin, dignified elderly man of ordinary adult proportions, a head shorter than the others", mantle and tunic to the ankles.
- "Speck", "tiny", "extremely wide and distant view" are all needed to get a small figure in a big landscape.
- Ten cities in one picture works from a plain list. Still loose: legs on Aristotle's library, the neon terrace, only 10 of 14 cities asked for. Hume, Hegel, Locke and Machiavelli are not drawn yet.
- Not right yet: the frightened big guard (both look the same and calm), the crack missing from the building-site panel (not used), modern collar on Al on the column, and the pole's iron top, which turns into a pipe elbow.

## Round 8: new looks for the wanderer (2026-12-26)

The Nobody look needs improvement: the long closed cloak makes him a grey block. `round8/al-new-looks.jpg` has six directions, each at rest and in a fight, with outlines; `round8/full/` all 36, prompts in `round8.json`. **The author picked 4, desert wraps.** (I had recommended 5, the hidden shield (Plutarch, *Alcibiades* 16: a golden shield with Eros holding a thunderbolt.)

- Krea still never draws the grin from words: he looks stern in nearly every fight picture. Fix it with a face reference after he's picked.
- "Porter" plus "rag-wrapped feet" draws modern jeans and shoes. "Patches" comes out bright. "Bone slit goggles" come out as motoring goggles.

## Round 9: the desert wraps, and chapter 1 again (2026-12-26)

`round9/chapter-1-panels.jpg` is the sheet, `round9/panel-*.png` the twelve panels, `round9/full/` every picture, `round9.json`, `round9b.json`, `round9c.json` the prompts. They follow the second pass of `chapters/ch01/script.md`: the guards beat him until he bites one, nobody says his name, the later cities are vague and unlabelled.

- **Use these references now** (in `refs/`): `wanderer-wrapped`, `wanderer-bare` (full body), `wanderer-humble`, `-worried`, `-grin`, `-smirk`. The old `al-*` ones are out of date. The first `al2-*` faces came out too square-jawed and handsome; the plain long face is the one to keep.
- Put his face in with the cropped-head swap from round 7. Krea draws goggles over his eyes and up in his hair at once: ask klein to show both eyes.
- Krea will not draw a bite (0 of 14 show teeth in the arm). The usable version hides the mouth behind the forearm with one bright eye above it.
- Naming the later thinkers' cities in the prompt draws all of them. For the vague version: "strange dark silhouettes, half hidden in dust, no details visible".
- Not right yet: no spears in the gate panel; the guards' masks differ between panels and need one reference; purple on the scarf is inside only, but `wanderer-bare` shows it all purple.

## Round 10: whole-figure references (2026-12-26)

`round10/comparison.jpg` puts five chapter 1 panels side by side: as they are now, klein 4B with references, and Krea 2 with a reference add-on. Prompts in `round10.json`, every picture in `art-trials/round10`. Two tries per setting, judged by eye. The author has not picked a route yet.

- **Costume drift, not faces, is the main fault in the chapter 1 pages**: Aristotle's arms change from hands to pistons to claws, and the wanderer's wrapped legs become trousers. Words cannot hold a costume; a picture of the whole figure can.
- **Krea 2 + Identity Edit v1.2** (`"model": "krea2-edit"` in a job, one or two `refs`): the known characters' costume and props held in 10 of 10, in an ink line close to the present pages (cleaner, less grain). Watch for an invented belt pouch in the fight. About 15 s a picture. Use `"place": "beside (right of target)", "boost": 1.0`. "aligned" copied the reference's pose outright (tried on one panel). Boost 4 looked much the same as 1 and took about 20 s.
- **klein 4B with the same references:** 3 to 7 s, freer poses and the only one that drew the grin. Flatter line. With three separate references it merged the wanderer and Aristotle in 1 of 2.
- For three people, give krea2-edit one picture with all of them side by side: `refs/lineup.png`. Nobody was mixed up in 2 of 2.
- Still wrong with Krea: poses lean towards the reference (Aristotle's crossed arms, the pole when told "empty hands", the trio standing and not walking), and no grin.
- **It also edits references well:** "Recolor the purple scarf..." changed only the scarf. `refs/wanderer-sand.png` is the result; use it for `wanderer-bare`. Its headband is still purple.
- **Licence:** use v1.2, which is under Krea's own licence. V2 of the add-on may not be used for anything sold.
- **Setup:** needs `custom_nodes/comfyui-krea2edit` (commit 13ef60f, code read before installing) and `models/loras/krea2_identity_edit_v1_2.safetensors`. Start ComfyUI with `--disable-all-custom-nodes --whitelist-custom-nodes comfyui-krea2edit`.
- Not tested yet: a LoRA trained per character.

## Round 11: new reference pictures, and FLUX 3 Klein (2026-12-26)

`round11/references.jpg` shows the new references, `round11/comparison.jpg` the same five panels as they are now, on Krea 2 and on FLUX 3 Klein. Jobs: `round11.json` (panels), `round11-refs.json` (references). Every picture is in `art-trials/round11`. Two tries per panel and model, judged by eye. The author has not picked a route yet.

- **New references in `refs/`:** `wanderer-front/-back/-walk/-fight`, `plato-front/-back/-walk`, `aristotle-front/-back/-talk`, and `lineup-walk` (all three walking, for Krea). Empty hands, no pole, brown goggle strap, scarf purple on the inside only. Pick the one whose pose is nearest to the panel.
- **They fixed the pose faults of round 10 on both models:** the trio walks, Aristotle folds his own hands, no pole, the back view is right.
- **FLUX 3 Klein** (`"model": "flux3"`, up to 10 `refs`, called `<ref_image_0>`, `<ref_image_1>`... in the prompt): costumes held in 10 of 10, three separate references were not mixed up in 2 of 2, and it draws the laughing grin. Colours and grain are the closest to the present pages. 14 to 37 s a picture. Write a full scene caption, not a short order.
- **Krea 2 on the same panels:** 13 to 32 s. Better swords, and the fighter's cropped hair is right. But it put a belt and pouch on the wanderer in both fights, turned the octopus purple, and gave the fighter the wanderer's leg wraps.
- **Still wrong on FLUX 3:** the swords (one shared sword, then both in the wanderer's hands), and the fighter's hair and clothes change from panel to panel.
- **Still wrong on both:** Aristotle writes with his own hand and not a claw (his `-talk` reference does so too), and he walks level with or ahead of the other two, not behind.
- **Anyone without a reference picture drifts.** The fighter's references are in round 12.
- Making references: the add-on often draws the old figure and the new one side by side. Saying "one man, alone, once only" fixed it. Words did not remove the purple headband or the poncho's purple lining; both were recoloured by hue in Python. The grin could not be edited into `wanderer-fight`; give `wanderer-grin` as a second reference instead.
- **Licence of FLUX 3 Klein** (read 2026-12-26): pictures may be used commercially while yearly revenue is under US$5 million, if each one is reviewed for unlawful or infringing content before it is shared and AI use is disclosed where the law requires it. They may not be used to improve a similar model, so do not train a character LoRA for another model on them.
- **Setup:** `models/diffusion_models/flux3-image-klein-bf16.safetensors` from `black-forest-labs/flux-3-image-klein-comfy` (11.1 GB, accept the licence on Hugging Face first). It uses the text encoder of Krea 2 and the VAE of FLUX.2.

## Round 12: the Captain's references, and the sword fight (2026-12-26)

`round12/captain.jpg` shows her set, `round12/panels.jpg` two panels before and after. Jobs: `round12-refs.json`, `round12.json`; every picture is in `art-trials/round12`. The author has not approved her look yet.

- **Her look:** forty, tanned, broad and muscular, fair hair cropped very short, crow's feet, one long pale scar down her right cheek (on the left as we see her). Off-white wrap tunic with short sleeves to just above the knee, wide brown belt, a brown leather guard on each wrist, bare knees, brown boots to mid-calf.
- **In `refs/`:** `captain-face`, `-front`, `-back`, `-kneel`, `-fight`. All poses are from FLUX 3 Klein with two references, the body and a large face; Krea's versions were younger and kept the scar less well.
- **The fight now works on FLUX 3:** two swords, each with its owner, both laughing, in 4 of 4 (seed 1 gives her a third hand). References: `captain-fight`, `wanderer-fight`, `wanderer-grin`. What changed from round 11 is her own reference, already holding a sword, and a prompt that says who holds which sword and how the blades cross.
- **Kneeling panel:** same woman, costume and scar in 2 of 2.
- **Design a face large, then use it as a second reference.** Asking for a scar and more age on a small full figure did nothing on Krea and FLUX 3, and klein painted a pink stripe.
- The scar on `captain-face` and `captain-front` was inked by a small Python script. `captain-front` still looks a little younger than the face, so pass `captain-face` with it.
- The panel numbers are from the 32-page script. In the 48-page script the fight is page 20 and the kneeling panel 21.1.

## Scene test: one kit for a whole scene, old page 17 (2026-12-26)

`scene17/comparison.jpg` puts the nursery page as drawn from words beside the same page drawn from shared references. `scene17/page-17-new.jpg` is the new page. Jobs: `scene17-*.json`; every picture is in `art-trials/scene17`. FLUX 3 Klein for the panels, two or three tries each, judged by eye. The author has not approved it. The words are from the 32-page script: in the 48-page script the nursery is pages 22-23, with other panels.

- **A picture of the empty place holds the place.** Windows, light, floor and cradles stayed the same in all 16 panel pictures. Up to three people and a place at once (four references) were not mixed up in 5 of 5.
- **The order that worked:** 1. Krea 2 draws the empty room, the key prop and each new person from words. 2. FLUX 3 redraws the room clean with the prop as a second reference, and once more from another side. 3. The widest panel. 4. The rest, each with the room, the prop if it's close, and whoever is in it.
- **The finished wide panel is not needed as a reference.** Panel 2 held as well from the kit alone (2 of 2) as from the wide panel (2 of 2). The wide panel does keep people standing in the same spots.
- **The room picture also fixes the camera.** Panels 1, 2 and 3 all look down the hall from nearly the same place. Draw a third and fourth view (low, high, close to a window) before a longer scene.
- Say "no cracks" in every panel that shouldn't have one: Krea put cracks in the first empty room. The single crack in panel 5 came out right in 1 of 2.
- For a close picture of Aristotle, count his brass arms and say where they are ("two on the left and two on the right"). Without that he lost two of them or was drawn full length.
- Still wrong: the mother's silver disc is missing, no babies show in panels 1 to 4, the hall feels shorter than "endless rows", and the nurse is a little more cartoonish than the others.
- **New in `refs/`:** `nursery-hall`, `nursery-wall`, `nursery-cradle`, `nurse-front`. The mother isn't there: the 48-page script wants her hair down over her ears.
- `draw_batch.py` does the same as `draw_jobs.py` but queues everything at once, so ComfyUI doesn't reload models when another job list is running.

## Chapter 1 finished pages
The whole chapter is drawn and lettered: `comic/chapters/ch01/pages/` (start with its README.md, which has the route and the lessons).
