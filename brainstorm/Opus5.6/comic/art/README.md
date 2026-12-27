# Art: start here

The comic is drawn with **image models on the author's own PC** (D30). Which model and method is open (Q21), and so is the style. See [DECIDED.md](../../../../decisions/DECIDED.md) and [assumptions.md](../../assumptions.md).

| To do this | Read |
|---|---|
| Run the models, and learn what works | `local-models/README.md`. Newest rounds are near the end, and later rounds overrule earlier ones |
| Make the pages of a chapter | `../chapters/ch01/pages/`, the worked example: its `README.md`, `plan.py`, `pick.py` and `page.py` |
| Know how the comic should look | `style-guide.md` |
| Write and check a panel | `panel-format.md` |
| Compare the paid services | `generators.md` |

Reference pictures of people and places are in `local-models/refs/`. Pictures aren't in git, so this work has to run in this folder on the author's PC.

## Know before you draw
- **Don't use `refs/captain-*`.** They show the Captain as a woman, and he's a man now (his note on this script, D28). He needs new reference pictures.
- **Ask the author before starting a big run.** The method isn't settled, and chapter 1's drawn pages 9 to 32 belong to an older script.
- **The `art` stage in `comic.py` still follows the old route.** It wants a finished `panels` stage first, and pictures in the chapter's `art/` folder. Chapter 1 has neither, so its art shows as open in `STATUS.md`.

## The old route: code-drawn art
Not in use. Kept because it works, and because its figures are exact: `scenes.md`, `tools/`, `characters/*/figure.json`, `layouts.json`, `test-page/`, `test-page-2/`.
