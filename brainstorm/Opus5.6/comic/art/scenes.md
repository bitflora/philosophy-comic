# Drawing a panel in code

**Old route, not in use.** The author chose image models on his PC (D30). Start from [README.md](README.md).

A scene is one small file, `chapters/chNN/scenes/<panel id>.js`. It places people, a camera and a sun, and describes the place as solid shapes. The renderer adds ink, hatching and colour. A panel takes 10 to 60 seconds.

**Fastest start:** copy the nearest example from `tools/scenes/`, fix the `require` paths, and change it.

| Example | Shows |
|---|---|
| `p1` | dark interior, silhouette against light |
| `p2`, `t2` | close-up of a hand, of a face |
| `p3` | graphic background, prop crossing the border |
| `p4` | huge landscape, sky rings, city, river |
| `t1` | a person leaning on something |
| `t3` | two people talking |
| `t4` | a fight: mid-air pose, giant enemy, speed lines |

## The file
- `w`, `h`: same shape as the layout slot. `cam`, `tgt`, `fov`: camera, target, angle. A person is 1.8 tall with feet at y=0. Looking toward +z, **+x is on the left of the picture**.
- `sun`: direction toward the light. Outdoors keep one value for a whole sequence. `tools/scenes/world.js` has the shared `SUN` and sky.
- `glsl`: three functions. `map(p)` returns distance and id for everything (`U` joins shapes, ids 20 and up are yours). `sceneMat` gives colour, and `ink` for drawn lines. `sky` gives the background; each new id gets an ink outline.
- `pose`: the Seeker. To leave him out, use `pole:null, pos:[50,0,0]` and don't call `charMap`.
- `people`: up to 4 others: `{...F, pos, yaw, ...}` with `F` from their `figure.json`. Call `personMap(p)` in `map`.
- `mask`: `'wanderer'`, or a person's number as text. Saves a cut-out for crossing a border.
- `look`: ink weight, shadow and light colours, fog, hatching.

## Posing
- Joints are positions in the figure's own space: its front is +z and its left is +x. An arm reaches about 0.5.
- `pitch`, `lean` and nodding in `head:[turn, nod, tilt]`: **positive goes back or up, negative goes forward or down**.
- `gripL` closes the left hand on the pole and places the pole to fit.
- `curl`: 0 flat, 0.35 relaxed, 1.3 fist, 2 thumb out.

## Faces (people)
| | mouth | smile | brow | browRaise | lids |
|---|---|---|---|---|---|
| Laugh | 1 | 1 | 0 | 0.8 | 1 |
| Grin | 0.35 | 1 | 0 | 0.5 | 0.3 |
| Shock | 0.3 | -0.4 | 1.2 | 1.1 | 0 |
| Fond | 0 | 0.4 | 0.5 | 0.2 | 0.45 |
| Cross | 0 | -0.6 | -1.2 | 0 | 0.4 |
| Sly | 0 | 0.45 | -0.4 | 0 | 0.62 |

The Seeker has the same brow controls in `pose.face`. They only show with `gogglesUp:true`.

## Working order
1. Draw with `--preview` (under 20 seconds), **look at the picture**, fix, repeat. Expect 2 to 4 rounds.
2. Speckled or scratchy surfaces mean `map` is wrong somewhere: lower `step` to 0.6, or build the shape from joined solids.
3. Draw at full size, and look again. Fine detail can break only there.

## A new character
Copy `characters/thratta/figure.json`, set height, girth, hair (`scarf`, `bald`, `short`, `long`), beard, hem, apron and colours, then render a sheet like `tools/scenes/thratta.js`. Anything beyond a person, such as a ruler made of water, is built in a scene file of its own that other scenes load.
