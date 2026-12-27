# How the chapter 1 pages are made

Everything here is run from this folder. Another chapter can copy the folder, swap in its own layouts and prompts, and reuse the rest.

1. `plan.py` holds the page layouts, the wording for each character, and the drawing instruction for every panel. `python plan.py [first seed] [panels]` writes `local-models/ch01.json`.
2. `local-models/draw_jobs.py ch01.json ..\art-trials\ch01` draws them with ComfyUI running (about 9 seconds a picture).
3. Look at the pictures and write the number of the best try for each panel in `picks.json`. No entry means try 1.
4. `pick.py` copies the chosen pictures into `art/` and makes the small repairs (crops, two pasted heads, toothmarks, one recoloured robe, one made-up signature removed).
5. `page.py --proof` shows each page with a grid. Write bubble places in `balloons.json` as fractions of the panel: bubble centre, tail tip, optional width.
6. `page.py` letters the pages into `out/`. The words are read from `../script.md`, so a changed line only needs steps 6 and 7.
7. `page.py --book` makes `out/ch01.pdf` and `out/ch01.cbz`.

## Lessons
- Krea 2 with words alone gives the best line. klein is only for faces that need strong feeling, and looks flatter.
- Goggles drop over his eyes unless the prompt says "worn high on top of his hair like a hairband, nothing over his eyes, bare tired brown eyes" (`UE` in plan.py).
- Pasting a corrected head usually comes out too large. Redrawing is better.
- Ask for empty wall or sky at the top of the panel, or the bubbles cover faces.
- Two men side by side swap clothes. Check for the wanderer in the teacher's blue robe.
- The model sometimes invents an artist's signature. Look for it.

Pages 2-3 and 28-29 are double-width spreads. The "What's true" page is not made: the script asks for two citations to be checked in print first. There is no cover.
