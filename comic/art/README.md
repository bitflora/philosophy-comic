# Art: start here

**State: open (Q18).** This page describes the code-drawn route. The pages of chapter 1 were drawn with image models on the author's PC instead (`local-models/README.md`). He hasn't said which route is final. See [OPEN.md](../../decisions/OPEN.md).

The author chose free, code-drawn art (26 Dec 2026). No image service is used.

| To do this | Read |
|---|---|
| Know how the comic looks | `style-guide.md` |
| Describe panels | `panel-format.md` |
| Draw panels | `scenes.md` |
| See the look | `test-page/art/page-01.png`, `test-page-2/art/page-02.png` |
| See the characters | `characters/*/sheet.png` |
| Reopen the choice of generator | `generators.md` |

## From script to finished page
Run from this folder. Needs Node, Chrome and Playwright.
1. Write `chapters/chNN/panels.md`, then `python3 tools/comic_render.py check <panels.md>`
2. Make figures for new recurring characters.
3. Write `chapters/chNN/scenes/<panel id>.js` for each panel.
4. `python3 tools/comic_render.py draw <panels.md> --only 07.01.1 --preview`, look, fix. Then the same without `--preview`.
5. `python3 tools/comic_render.py page <panels.md> 7`. The first balloon places are a guess: look, edit `at` and `tail` in `art/page-07.json`, run it again.
6. Check each page against the list in `panel-format.md`.

Double-page spreads use the layouts that start with `spread`, numbered by their first page.
