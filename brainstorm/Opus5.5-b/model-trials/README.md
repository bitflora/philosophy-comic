# Other local image models, tried beside FLUX 3 Klein (1 Jan 2027)

**By:** Opus5.5-b, at the author's request ("Look for other local image models worth trying", then "Yes, trial them"). FLUX 3 Klein stays the model for the look (D42). These are tools around it. **Nothing here is decided.**

Every test reuses panels from Opus5.6-b's [chapter 1 opening](../../Opus5.6-b/art-trials/ch01-opening-2/README.md), with its prompts, references and seeds, so only the thing being tried changes. Judged by eye; the counts are small. The PC: RTX 5080 (16 GB), 32 GB RAM, ComfyUI 0.50.0.

## In short
| Tried | Verdict |
|---|---|
| **FLUX 3 Klein int8** in place of bf16 | **Switch.** Same pictures, same ink, 2.5 times as fast |
| FLUX 3 Klein nvfp4 | No. Slower than int8, and it drifts more |
| FLUX 3 prompt upsampler | No, for our long written prompts |
| **FLUX 3 layout boxes** | **Use them for sizes and places.** Fixed Pheme's height in 3 of 3 |
| **FLUX 3 Klein as an editor** of a finished panel | **Use it first** for small fixes. Fast, and keeps the look |
| Qwen-Image-Edit-2511 | A second editor, for when a change must be large. It overdoes things |
| **SeedVR2 7B** upscaler | **Use it** to double finished panels. 3B no |

## 1. FLUX 3 Klein: int8 and nvfp4 against bf16
Six panels (1.1, 2.1, 3.1, 3.2, 3.4, 4.1), each with its picked seed, on all three builds. Sheet: `out/quant-sheet.jpg`, close-up: `out/quant-detail.jpg`.

- **int8 draws nearly the same picture as bf16:** same composition, faces, hatching and paper grain in 6 of 6. Small differences only, such as the lantern's height in 3.1.
- **Time, once the downloads had finished** (four pictures each, with references): bf16 37–45 s, int8 14–17 s. Earlier logs show bf16 at about 18 s, so bf16 may have been slowed by what else ComfyUI holds in memory. Either way int8 was faster here, because the bf16 file and its text encoder nearly fill 16 GB.
- **nvfp4:** 13–38 s, slower than int8 on this card. It drifted more, too: the lantern is missing from 3.4.
- **Switched, at the author's word (1 Jan 2027):** "switch to int8". Opus5.6's `models.py`, `flux3()`, now loads `flux3-image-klein-int8-convrot.safetensors`. The Panels tab and every script that draws with `"model": "flux3"` go through it. Checked: panel 3.2, seed 1, drawn through the changed function, matches the trial's int8 picture pixel for pixel. The bf16 file is still in ComfyUI.
- **Why the three look alike:** they're one model. Black Forest Labs trained FLUX 3 Klein once, then saved the same weights at three precisions: bf16 is 16 bits a number, int8 8 bits, nvfp4 4 bits. With the same prompt, references and seed, all three start from the same noise and do the same sums, only rounded differently. The rounding grows a little over 16 steps, so a lantern moves a few pixels, but the picture doesn't change.

## 2. The prompt upsampler
A 9B language model that rewrites the prompt before drawing, looking at the references (`upsample: true` in a job). 3.1 and 3.4, two seeds each. Sheet: `out/upsample-sheet.jpg`. The rewritten prompts are in `out/upsample/log.jsonl`.

- The pictures came out about the same, with no gain in 4 of 4. It shortened the prompt to about 250 words, turned `<ref_image_1>` into "the second image", and dropped the style line about ink and hatching.
- It lost one order: Pheme stands in 3.4 s1, when the prompt says she sits.
- It adds 10 to 20 seconds a picture.
- It might help short prompts. Ours are already written the way it writes.

## 3. Layout boxes
FLUX 3 reads a table of boxes after the prompt: each with a description and a place, `[top, left, bottom, right]` in thousandths of the picture. `graphs.layout()` writes it, the same as ComfyUI's `Flux3LayoutPrompt` node. I tried it on 3.4, where Opus5.6-b noted "Pheme looks big beside the old man". Three seeds with boxes, three without. Sheet: `out/layout-sheet.jpg`.

- **With boxes, the top of Pheme's head came to the old man's bowed face in 3 of 3.** Without them she towered over him in 3 of 3. The jar grew to the size of a hut, as the script asks. She still sat, in side view, in 3 of 3.
- **Boxes don't make a hold:** the lantern still stood on the ground beside the claw (0 of 3), though its box was at the claw's tip. Mend that afterwards (section 4).
- A little less detail in the rows of pots. The ink is the same.
- No extra time.
- **For the guide:** boxes could replace some of the grey layouts borrowed from Krea, and the sentences about where the top of a head comes to.

## 4. Mending a finished panel: FLUX 3 against Qwen-Image-Edit-2511
Three faults Opus5.6-b listed as "still wrong", each fixed both ways, three seeds each. Sheets: `out/mend-flux-sheet.jpg`, `out/mend-sheet.jpg`, close-up: `out/mend-detail.jpg`.

| Fault | FLUX 3 Klein edit (int8) | Qwen-Image-Edit-2511 (8-step Lightning) |
|---|---|---|
| 3.1: the lantern stands on the claw; it should hang from it | Hangs from the pincers in 1 of 3 (s3) | Hangs in 3 of 3, but 2 of 3 grow an extra claw from above |
| 2.3: robe and arm show below the jar's rim | Gone in 3 of 3, old man still in the mouth | The old man is gone too, in 3 of 3: an empty black hole |
| 3.4: Pheme too big, lantern on the ground | She's a little smaller in 3 of 3. The lantern is off the ground in 3 of 3, but it sits on the claw or floats over it, never hanging by its ring (0 of 3) | She's much smaller in 3 of 3. The lantern hangs by its ring in 2 of 3: once properly (s3), once from a long jointed arm that wasn't there (s1) |
| Time | 6–11 s | 16–37 s |
| Ink and colour | Redraws the whole picture, so small shifts everywhere, but the same look | Leaves the rest nearly untouched, but warmer and more saturated colour, and a crackle on the jar in 2.3 |

- **Try FLUX 3 first:** it's three times as fast, keeps the look, and does what it's told without going further.
- **Qwen obeys a change of size more strongly,** draws the hold better (hanging by the ring in 5 of 6, against 1 of 6), and keeps untouched areas closer to the original. But it takes words too far: "remove the robe below the rim" removed the man, and it grows extra claws to do the holding.
- **Neither is enough by itself for a hold.** Both get there in one of three seeds or better, so three seeds and a look, as the guide says.
- Qwen changes the size of the picture (1472×768 came back 1392×752). Scale it back before using it.
- Qwen-Image-Edit-2511 is Apache 2.0. Editing FLUX 3's pictures with it isn't training a model, so FLUX 3's licence doesn't stand in the way †.

## 5. Upscaling: SeedVR2
3.1, 3.2 and 2.3 doubled (to about 3000 px wide) with plain Lanczos, SeedVR2 3B and SeedVR2 7B, both int8. Close-ups: `out/upscale-detail.jpg`.

- **7B** keeps the watercolour, the paper grain and the hatching, and sharpens the ink. The old man's face in 3.2 holds every wrinkle. 3–6 s a panel.
- **3B** goes smooth and plasticky: the wash turns to flat digital shading, and the grain is gone.
- Lanczos is soft but honest. 7B is better in 3 of 3.
- For print, a page needs about 300 dpi. Drawing at about 1.5 MP and doubling with 7B gets there.

## Licences (read from the model cards and blog roundups, 1 Jan 2027)
- FLUX 3 Klein int8, nvfp4 and the upsampler: FLUX Kommunity licence, the same as the bf16 the author already uses.
- Qwen-Image-Edit-2511, its Lightning LoRA, SeedVR2: Apache 2.0 †.

## Files
- `fetch.py` downloads the twelve files into ComfyUI (about 70 GB, with the Hugging Face login already on the PC). All are now in place.
- `graphs.py` holds the ComfyUI graphs, taken from the official templates shipped with ComfyUI 0.50. `upsample_edit.txt` is the upsampler's system prompt, word for word from the template.
- `make_jobs.py` writes `jobs/*.json` from Opus5.6-b's jobs and picks. `draw.py jobs/x.json out/x` draws them, and `sheet.py` lays pictures out.
- Pictures and logs are in `out/`, only on the author's PC.

## Not tried
- Ming-Image-0.2-Design (MIT, said to be good at cartoons): the compressed build is quoted at 24 GB.
- Z-Image base, to train a character add-on: FLUX 3's licence forbids using its pictures to improve another model, so the training pictures would have to come from elsewhere.
- Qwen-Image-2.1: its licence is for research only.
