# Style guide

**State: working answer (Q21).** The author hasn't approved this style. It was written for code-drawn art, and the comic is now drawn with image models (D30). The idea, line, light, page and lettering rules are still the aim. Where it names a file in `tools/`, or a character's set of numbers, that's the old route: use the reference pictures in `local-models/refs/` instead. The Seeker now wears desert wraps (D12), not a mustard cowl.

## The idea
A clear, sunlit, enormous world drawn with total confidence, so the strange things in it look like facts. European science-fiction album art: strong contour, flat colour, deep space, small people. Never name a living artist in a prompt.

## Line
- Black-violet ink `#140D24`, never pure black. Heavy on silhouettes, fine inside, slightly uneven.
- Shadows carry fine parallel hatching at one angle. Cross-hatch only in the deepest places.
- Far things get thinner, paler line.

## Light and colour
- **One low amber sun that never moves.** Outdoors, pick where Fireward is in frame, then send every shadow the opposite way. Check each panel against the one before.
- Two or three flat steps per surface. No gradients. Shadows go violet, not grey.
- World palette: apricot `#F59A62`, ochre `#F6BE70`, rust `#A83A34`, teal `#52B3B8`, cream `#FDF0CF`, violet shadow `#5B3F73`.
- **Each city owns two colours and one accent**, listed in its ruler's file. Turn the world palette down inside a city. The Seeker's mustard cowl stays the same everywhere, so the eye finds him.
- A salvaged Shape is flat `#0A0810`, no hatching, no highlight, with only the ruler's accent colour.
- Eight nested, segmented rings cross the sky. Draw fewer when the frame is tight, never a different kind. A stopped ring loses its colour.

## Page
- 2064 x 3132 px (US comic size at 300 dpi), 84 px margin, 24 px gutter, off-white paper `#FDFAF1`.
- 4 to 6 panels is normal, 9 at most. One big picture every page or two. Named layouts are in `layouts.json`.
- **Only the Left-Out may cross a border** (the bible lists them). Nobody else, ever, and don't point it out in text. In a page file, use `bleedTop` and `breakMask`.
- **Price panel:** a burning memory of his old life, one to four panels, silent, edges burnt inward, colours fading to brown from the edge.
- Arguments must stay visual: something in the picture changes with each exchange.

## Lettering
- Added afterwards by `letter.js`. Never put words in a scene.
- Comic Neue Bold in capitals for speech, italic for captions, Bangers for sounds. All free to use in print.
- No quips. Lines are plain, and serious when the subject is.
- At most 25 words a balloon and 3 balloons a panel. Read top left to bottom right. Never cover a face, hand, Shape or clue.
- A ruler may have a balloon colour (`fill`). Plain people always get plain balloons.

## Keeping characters the same
1. Every recurring character is one set of numbers, reused everywhere: the Seeker is `tools/wanderer.glsl` (the file keeps his old name), everyone else is `characters/<name>/figure.json`. Never copy the numbers into a scene and change them there.
2. Give each one a silhouette you'd know at thumbnail size, one colour nobody else wears, and one odd object. Taken so far: mustard (wanderer), leaf green (Thratta).
3. A costume change or injury is a second figure file, such as `figure-burnt.json`.
4. Faces carry the acting. Push expressions further than feels natural, and get close: a face under a tenth of the page height can't act.
