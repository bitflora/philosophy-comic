# Panel format

**Partly the old route.** `comic_render.py` and `layouts.json` belong to code-drawn art. For image models, the panel instructions of chapter 1 are in `../chapters/ch01/pages/plan.py`. The advice on writing and checking a panel still holds.

One `### ` block per panel in `chapters/chNN/panels.md`. Id is chapter.page.panel. Whoever draws it may see **only this block**, so it must stand alone: no "same as before", no plot.

```
### 07.01.1
- **Layout:** wide-pair-big, slot 1
- **Shot:** wide / medium / close, height, angle
- **Who:** each person: pose, face, hands, size, place in frame. Name first, "the Seeker"
- **Refs:** wanderer, thratta        (folders in art/characters, or none; `wanderer` is the Seeker)
- **Wearing and carrying:** only what differs from the block, plus Shapes on the pole
- **Place:** foreground, middle, far. Concrete nouns
- **Light:** where the sun is in frame, which way shadows fall
- **Colour:** 3 to 5 main colours and the accent
- **Must show:** clues and props, at most 4
- **Must not show:** likely mistakes
- **Border:** normal / none / broken by <what> (the Left-Out only)
- **Room for text:** which part to keep simple
- **Text:**
  SEEKER: Line, exactly as in the script.
  CAPTION: ...
  SFX: ...
```

`Layout` and `Text` are read by the tools. Every field is required; write `none` if it is empty.

## Writing one that works
- One instant, one action. If it needs "then", it's two panels.
- Describe what the camera sees, not what it means. Not "he feels guilty" but "eyes down, thumb rubbing his palm".
- Say left and right as seen in the picture.
- Put the most important thing first in `Who` or `Place`.

A full worked page: `test-page/panels.md` and `test-page-2/panels.md`.

## Checking a drawing
Reject on any **no**:
1. Is it the instant described, from that angle?
2. Is each character the same person as on the sheet: hair, clothes, props, scars?
3. Hands: right number of fingers, really holding the thing?
4. Do all shadows run away from the sun, the same way as in the last panel?
5. Is every "must show" clear at page size, and every "must not" absent?
6. No stray letters or signature?
7. Is the text area quiet enough?
8. Does only one of the Left-Out cross the border?
