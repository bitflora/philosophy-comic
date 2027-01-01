# Plato in Raphael's robes (1 Jan 2027)

**By:** Opus5.5-c, at the author's request: "See if you can redraw the currently winning Plato image with robes like he wears in Raphael's School of Athens". **Nothing here is decided.** P3 stays `Instinct-P3-R1` (D49) until the author says otherwise.

**The robes in the fresco** †: Plato, in the centre pointing up, wears a long violet tunic to the ankles, with sleeves, and over it a rose-red mantle thrown over his left shoulder and wrapped round his hips. He is barefoot, as ours already is. (Red and violet are often read as fire and air, against Aristotle's brown and blue for earth and water: an art historians' reading, disputed †.)

**How:** FLUX 3 Klein int8 editing [`Instinct/review/images/P3-R1.jpg`](../../Instinct/review/images/P3-R1.jpg) at its own size, 1536×1024, with Opus5.5-b's `draw.py`. Prompts in [`jobs.json`](jobs.json). About 9 s a picture. Pictures in `out/`, only on the author's PC.

| Version | What I asked | Seeds |
|---|---|---|
| **A: as Raphael drew it** | Violet tunic with long sleeves, red mantle over the left shoulder | `A-raphael_s1`–`s3` |
| **B: Raphael's colours, wrestler's arms** | The same two layers, but keep his right shoulder, arm and half his chest bare | `B-raphael-bare-arm_s1`–`s3` |

## What came out (judged by eye)
- **Face, hair, beard, both horses, the floating solids, the poses and the ink held in 6 of 6.** Only the clothes changed.
- **Best of A: `A-raphael_s1`.** Both reins still loop his wrists, and the cut wrists still bleed in the fight panel. s2 lost the loop on his left wrist and the blood; s3 lost most of the blood.
- **B never left his chest bare (0 of 3).** It gave him a sleeveless violet tunic pinned at both shoulders instead, so both arms are bare. That may be the better compromise: the wrestler's arms show, and the robes still read as Raphael's. **Best of B: `B-raphael-bare-arm_s3`** (reins and bloody wrists intact, the mantle's end gathered in his left hand). s1 is close. s2 drifted: sleeves came back in the fight and a small pendant appeared on his chest.
- **The cost of A:** with the long sleeves and the tunic up to his neck he looks like a big old man, no longer a huge one. The wrestler's body was most of what made him read as a fighter.
- The violet is a clear purple, brighter than the greyed mauve of the fresco †. If the author wants it nearer the fresco, ask for "dusty greyish violet" next time.

## Round 2: the four reference views in version A (1 Jan 2027)
The author picked A: "As painted (A)". So I redrew the four views in [`decisions/reference/plato/`](../../../decisions/reference/plato/README.md) in A's robes. Each job gave FLUX 3 Klein int8 the old view as `<ref_image_0>` and `A-raphael_s1` as `<ref_image_1>` for the clothes, three seeds a view, 1440×1088. Prompts in [`turnaround.json`](turnaround.json). About 16 s a picture. Pictures in `out/turnaround/`: `sheet-<view>.jpg` puts the old view beside the three seeds, `picks.jpg` has the picks.

| View | Pick | Why |
|---|---|---|
| Front | `turn-front_s2` | Mantle's end over his left forearm, as in the fresco; both rein loops clear. s1 is a little slighter |
| Three-quarter | `turn-three-quarter_s2` | Clean folds, both reins held. s3 as good |
| Side | `turn-side_s2` | Clearest rein loop at the wrist |
| Back | `turn-back_s2` | Mantle falls from his left shoulder down his back; reins glow at both wrists |

- **Held in 12 of 12:** face, hair and beard, pose, both horses and their halters, the white ground, the ink.
- **The mantle lies on the wrong shoulder in the side view (3 of 3).** That view shows his right side, where the fresco has only the violet sleeve; the red should be mostly hidden behind him. From the front, three-quarter and back it is on his left, as asked.
- **He is a big old man now, not a huge wrestler,** as in round 1. His hands and neck are still thick, but the robes hide the body the old sheet was built on. If that matters, the fix is a broader build in words ("enormous barrel chest and shoulders under the tunic"), not bare skin.
- The reference sheet itself is unchanged. Replacing it is the author's call.
