# From script to panels

**By:** Opus5.6-b, 1 Jan 2027, at the author's request. How to turn a scene of the script into pictures whose people and places stay the same, without the figures looking pasted in. It's advice, not a decision.

**The idea in one line:** reference pictures carry who and where, words carry only what happens, and a shot card sits between the script and the prompt.

It's written for FLUX 3 Klein, the model the author chose (D42), with Krea 2 as its helper. Counts such as "3 of 3" come from our own trials, judged by eye: [the opening](ch01-opening/README.md), [the first fall](ch01-first-fall/README.md) and [Opus5.6's rounds](../../Opus5.6/comic/art/local-models/README.md). They're small. What happened the first time this guide was used is [at the end](#what-happened-when-we-used-it).

## The steps
1. Read the script's newest version, and `decisions/`. Look at the script again before each round of drawing: the author may be editing it.
2. Write the state table.
3. Write one shot card for each panel.
4. Read the cards in order, as a page, and fix repeated poses and angles.
5. Draw the kit: places, people, poses, props, holds.
6. Draw the panels from the kit.
7. Check each panel against its card, and then each page as a whole.
8. Letter.

## 1. The state table
List everything about a person or a place that changes during the chapter, and from which scene. Each state needs its own reference picture and its own description.

Chapter 1, for example:

| Who | State | From | Until |
|---|---|---|---|
| Seeker | White and gold coat, hook of the staff **empty** | the cave | the dinner |
| | Plain grey robe | the dinner | the mask goes on |
| | Silver thread in his left wrist | the needle | not said |
| | White and gold coat again | the mask goes on | the end |
| | Lantern on the staff | the last scene | the end |
| Pheme | Bobbed stump | always at rest | |
| | Tail begins to sprout, then grows back to a stump | the gate; the fight | the last scene |
| Phylax | Arm in a sling | after the beast | the city comes apart |
| The blue flame | In the background of every scene in the city | the horizon | the bowl splits |

The final pictures in `decisions/reference/` show one state only. The Seeker's have the lantern on, and Plato's have both horses in. Make the version you need before drawing any panel.

## 2. The shot card
The script says things that a picture can't show: "he's enjoying this", "this takes longer". The card turns them into something that can be seen. If you can't fill in a line, the panel isn't ready to draw.

```
Panel:       page.panel, and its shape on the page (wide strip, square, tall)
Beat:        what the reader must understand, in one line. Not sent to the model
Camera:      distance, height, side
Place:       which empty-place picture, and which view of it
Who:         each person, with their state
Body:        for each person: where the weight is, what each hand does, which way
             the chest points, which way the head points
Face:        brows, eyes, mouth. Not a feeling
Props:       each one, who holds it, in which hand
Light:       direction and colour
Keep clear:  where the balloons go
References:  the pictures, in order
Repeats:     what the panels on either side use, so that this one differs
```

A filled-in one:

```
Panel:       2.4, wide
Beat:        he's amused, and a little thrown
Camera:      from the waist up, eye level, side on
Place:       the jar clearing, sky only
Who:         Seeker (white coat, empty hook); Diogenes
Body:        Seeker on the left: weight on his back foot, shoulders tipped away from
             the lantern, chin drawn in, right hand round the staff at chest height.
             Diogenes on the right: leaning in, right arm straight, holding the lantern up
Face:        Seeker: one eyebrow up, lips closed. Diogenes: wide eyes, mouth closed
Props:       staff, Seeker's right hand. Lantern, unlit, between the two faces
Light:       noon, from straight above
Keep clear:  both top corners
References:  place, seeker-recoil, diogenes, lantern
Repeats:     2.1 walks and 3.3 spreads his arms, so here he leans back
```

## 3. Keep the figures from looking pasted in
FLUX 3 copies the pose and the face of its reference, and "stands" gets you the reference again. So variety has to be planned.

- **Read the cards side by side before drawing.** No two neighbouring panels use the same pose picture, or the same camera distance and side.
- **Draw a pose picture for each thing he does in the scene,** not one standing figure for all of it. Weight on one leg, leaning on the staff, half turned, crouching, looking back over his shoulder.
- **Write the body literally.** "Uneasy" does nothing. "Weight on his back foot, chin drawn in" does.
- **Vary how much of him we see.** A hand, a hem or a shadow is a panel too.
- **Let something move that isn't him:** cape, scarf, hair, grass, the dog.
- **Still stiff? Borrow a layout.** Do this at once for any panel that has to be spectacular. Krea 2 stages it from words. Turn that picture grey, blur it, and give it to FLUX 3 as the layout (`greylay` in the trials). Whatever is wrong in the grey comes back in the panel, so paint it out first. Krea can't draw a hold from words (0 of 9), so for those draw the two bodies alone.

## 4. The kit
Draw these first, each alone and clean.

- **People:** front, side, back, the poses on the cards, and a large face for each expression. A grinning reference grins through pain, and a smirking one smirked in 7 of 7, whatever the text said.
- **Places:** empty, with no people. One picture also fixes the camera, so draw three or four views.
- **Props:** alone on blank paper. A cut-out from an older panel works too.
- **Holds:** the two bodies on blank paper, once, and then reuse it. Asked for inside a full panel, the wrist grab failed in 4 of 4. Alone it worked in 3 of 3.
- **Changing one thing in a place:** say that the old thing is taken away and the new one put there, and give a cut-out of the new one (3 of 3).
- **Check each kit picture against the state table, down to the props.** A fault in a reference comes back in every panel that uses it.
- **Sizes:** say them against the body ("ankle-high", "waist-high"). FLUX 3 wouldn't shrink things in a finished picture (0 of 3), so get sizes right in the first drawing.

## 5. The prompt
Always the same blocks in the same order:

1. **Style,** the same words in every panel.
2. **Light,** the same words for the whole scene.
3. **Place:** "exactly the one in `<ref_image_0>`", and its description.
4. **People:** description and reference, then the body and the face from the card.
5. **Props,** each with its holder and hand.
6. **The end:** same faces, clothes and ink line as the references; each person once; no text, balloons or border.

- **One description per person, pasted in by the script.** Don't retype it. When a design changes, change it in that one place, and check the reference picture as well: old wording and an old picture hide from each other.
- **Describe only what's in the frame.** Naming an off-screen staff put a stick in the sky.
- **Give a reference for whatever is in the frame,** even if only the boots show. "A man's boots" brought in a stranger.
- **Close-ups get a short description of their own.**
- **Say left and right of the picture** as well as of the person.
- **Four references or fewer** if you can. Four weren't mixed up in 5 of 5. Each one adds 10 to 20 seconds.
- **For a new angle, leave the front view out.** Otherwise you get the front view again.
- **Two people of different sizes:** say where the top of the smaller one's head comes to, and in which part of the picture.
- **No living artist's name.**

## 6. Drawing and choosing
- Draw each panel in the shape it has on the page.
- **Never use one panel as the reference for the next.** Mistakes add up.
- Three seeds, then look. If all three fail in the same way, change the card or the kit, not the seed.
- Keep the prompt, seed and references of every picture that's used.
- Give every job a new name. `draw.py` skips a picture that already exists, and doesn't say so.

## 7. The check
For each panel:
- [ ] The right state: clothes, staff, wounds, tail
- [ ] Left and right: cape on his left shoulder, satchel at his right hip
- [ ] Hands: five fingers, and each holds what the card says
- [ ] One of each person, and no strangers
- [ ] Heights against each other
- [ ] Nothing invented: signatures, moons, pouches

For each page:
- [ ] Shadows and colour of light agree
- [ ] The sky is the same sky
- [ ] Nobody looks pasted in: cover the faces, and see if any two poses match
- [ ] The faces say what the beats say
- [ ] Balloons cover no face or hand

**The sky isn't decided.** The script has a thin arc, one fight page has two moons, and P27 asks about a shattered moon. Until the author chooses, follow the script, and draw the arc into the place pictures so that it can't wander.

## What happened when we used it
On 1 Jan 2027 it was used to redraw the opening of chapter 1: 14 panels on five pages, in [ch01-opening-2](ch01-opening-2/README.md). That took 91 pictures and 48 minutes of drawing. Judged by eye, two tries a round.

**What worked**
- **A pose picture for each beat.** The Seeker has a different stance in every panel that shows his body. Of the six poses asked for, the boot on the rock, the staff across the shoulders and the arms thrown wide came out in 3 of 3. The hardest was the staff over one shoulder, in 1 of 3.
- **The empty places.** Grass, pots, city and light held in every panel that was given one.
- **The state table** caught that Diogenes's lantern is lit in his design picture, though the last scene says that it never had any oil.
- **Eight of the 14 panels were right in the first round.** Four more came right in the second, and the reveal in the third. 3.3 needed [a new face](../seeker-faces/README.md) first.

**What went wrong, and what fixed it**
| Fault | Fix |
|---|---|
| The reveal of the crab was its kit pose dropped onto a field (2 of 2) | A grey layout from Krea. All four pictures made with one tower over us |
| The layout's faults came back: pots as big as barrels, a jar without its handle (2 of 2) | Mending the grey. The big pots were gone in 2 of 2, and the handle came back in part in 1 of 2 |
| Wrong lantern in the bowing crab, because its reference had it | A new kit picture, made from one that was already right, and not from the design picture |
| The arc in the sky was lost when the jar was changed (3 of 3) | Painted into the place picture by a small script. Every panel drawn from it has it |
| Pheme as tall as his chest, when told "her head as high as his belt" (2 of 2) | "The top of her head is no higher than his belt buckle, in the lower half of the picture" (2 of 2) |

**His face took a second go.** Three of his four final expression pictures tilt the head the same way, with heavy lids, and every panel of him from the front copied that. "Stung" came out as a sulk, a glare or a smirk in six tries. So he got [six new views and eight new expressions](../seeker-faces/README.md). With the right one as the reference, the same panel came out stung in 6 of 6. **If a face fails twice, draw the face by itself first.**
