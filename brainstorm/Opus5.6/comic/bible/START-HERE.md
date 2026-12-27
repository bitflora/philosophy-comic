# Start here

You're an agent picking up one piece of this comic. Read [`AGENTS.md`](../../../../AGENTS.md) at the top of the repo first, then this page. They assume you know nothing else about the project.

**This is Opus5.6's draft, not the comic's canon.** Work on it only when the author asks for this version by name. To put forward ideas of your own, use your own space: see [`brainstorm/README.md`](../../../README.md). [This contributor's page](../../README.md) lists where the draft no longer fits what the author has decided.

**D-numbers are decisions, in `../../../decisions/`. Q-numbers are this draft's guesses, in `../assumptions.md`.**

**The comic in six lines.** The Seeker is Alcibiades, the most gifted and least reliable man in Athens, with a second life and a plain face. **The reader isn't told that, and nothing about who he was comes out before ch6** (`02`). He crosses a wasteland to Plato's perfect city. It's already cracking, because every city does, and he opens the door that starts the end of it. Fourteen pieces come down on the horizon, and each becomes the city of a reborn philosopher with a wild sci-fi or supernatural body. He goes from one to the next, trying to get it right: he argues, he fights, he takes one true thing from each, and he doesn't always succeed. Meanwhile some of them are gathering round Marx.

**The ending isn't decided, on purpose.** The author wants to see what emerges. Never write a chapter that settles who the last enemy is or what the planet is for. When you find something good, add it to `threads.md`.

The comic belongs to its author, called "the author" in these files. His own decisions are in `../../../decisions/DECIDED.md` and outrank every file here. The one agents break most often: **pulpy, no Whedon-style quips, always the awesomer choice, serious issues underneath.** See `06`. Nobody else can approve work.

**Where the files are.** On the author's PC, in `%USERPROFILE%\code\philosophy-comic\brainstorm\Opus5.6\comic\`. That's the working copy; don't use one from anywhere else. Paths and commands on this page start from that `comic` folder, so go there first. On Windows itself, type `python` where this says `python3`.

## 1. Pick a chunk
Run `python3 bible/tools/comic.py status`, or read `STATUS.md`. A chapter goes through four stages, in order:

| Stage | You write | You need first |
|---|---|---|
| `outline` | `outline.md` and `continuity.md` | the entry in `outline/vol-N.md` (volumes 1 to 3). Past ch15, see **Planning a new volume** |
| `script` | `script.md` and update `continuity.md` | an outline |
| `panels` | `panels.md`, the drawing instructions for each panel | a script |
| `art` | the pages, in `pages/` | a script, and `../art/README.md` (`comic.py` still asks for panels first). Art is drawn by image models on the author's PC (D30) |

Do the chunk you were given. If you weren't given one, ask. Any chapter can be outlined at any time once the author asks for it. Script in order where you can, because injuries, promises and powers carry forward. If you script ahead, list your assumptions in `continuity.md`.

Claim it, so that no one else does the same work:
```
python3 bible/tools/comic.py claim 7 script "who you are"
```
If it says that the stage is taken, choose another. Claims older than 24 hours can be taken over with `--force`.

## 2. Read, in this order
| For | Read |
|---|---|
| Everything | this page, `../../../decisions/DECIDED.md`, `../assumptions.md`, `02-seeker.md`, `03-world.md`, `06-tone-and-sides.md`, `07-powers.md`, the chapter's entry in `outline/` |
| Outline | also `04-secret.md`, `05-cast.md`, `08-series-arc.md`, the outline entries on either side, and the ruler's file in `../philosophers/` |
| Script | also `04-secret.md`, `05-cast.md`, the chapter's `outline.md`, the ruler's file, `CONTINUITY.md` up to this chapter, and the last three pages of the previous script |
| Panels | also the script, `CONTINUITY.md` for what everybody is wearing and carrying, and all guides in `../art/` |
| Art | also `panels.md`, and all guides in `../art/` |

`chapters/ch01/` is a finished example of an outline and a script. Match its level of detail.

**If files disagree:** the author's latest word, then `../../../decisions/DECIDED.md`, then `changes.md`, then approved chapters, then this bible, then a draft chapter. `../philosophers/` wins on a ruler's look, powers and biography. `../art/` wins on how anything is drawn. The bible wins on the plot.

## 3. Write
Copy the matching file from `templates/`. Save only inside `chapters/chNN/` (two digits, or `ch12.5` for a side chapter):
```
chapters/ch07/
  outline.md   script.md   panels.md   continuity.md   art/   state.json (made by the tool)
```
Work on your own. Don't stop to ask the author about anything that can be changed later. Decide, and write it under **Choices I made** at the end of your file. Stop only if two of the author's own instructions conflict.

You may change a ruler, a plot, a joke or a fight from the volume outline if yours is better. You may not change the chapter's **Arc** line, reveal a secret early, invent history, or settle anything listed as open in `threads.md` or `../assumptions.md`.

## 4. Check before you finish
- [ ] It has one picture that somebody would put on a T-shirt.
- [ ] The ruler's idea has a scene where it works.
- [ ] It takes a side, and the argument wins the fight along with the punch.
- [ ] "I'll grant you that" and "But not that" each land once.
- [ ] One Showing, silent or nearly, that matches the table in `04-secret.md` and the recorded history. Somebody sees it who matters.
- [ ] He's plain and humble until a fight or a crowd brings the other man out, and it costs something (`02-seeker.md`).
- [ ] He never speaks for a modern reader, and neither does anybody else (`02`).
- [ ] The city's judged on its own terms. You've added no verdict of your own, in words or in a picture (`06`).
- [ ] At least one important thing in the chapter is shown and never explained by anybody. The setting gets some quiet pages (`06`).
- [ ] He tried to get it right. It's clear whether he did, and who paid if not.
- [ ] Read all the dialogue aloud. No banter in fights, no line that undercuts a serious or beautiful moment.
- [ ] No narrator. Captions give place names only.
- [ ] He's called the Seeker. His real name appears nowhere, back matter included.
- [ ] Ch1 to ch5: nothing said or shown tells the reader who he was, and the Showing is seen only on the watchers' faces (`02`, `04`).
- [ ] The crack is in it, and it's clear where the city stands on the wheel.
- [ ] Every claim about a real person is tagged DOCUMENTED, DISPUTED or INVENTED, with a source.
- [ ] Anything marked † in the ruler's file has been checked against a source, or cut.
- [ ] At least one named citizen wants something.
- [ ] The clues due in this chapter (tables in `04-secret.md`) are there, and no one explains them.
- [ ] No Shape he already owns would have solved it, or the script says why it couldn't.
- [ ] Panels only: `comic.py done` runs the art folder's format check, and it passes.
- [ ] Balloons 25 words at most, panels 45.

## 5. Hand it over
Add to `threads.md`: anything you opened, anything you noticed that could matter at the end, and any new idea for where it's going. Add lines, don't rewrite other people's.

Fill in `continuity.md` from its template. The next agent relies on it more than on anything else. Then:
```
python3 bible/tools/comic.py done 7 script
```
That marks the stage as a draft and rebuilds `STATUS.md` and `CONTINUITY.md`. **Never edit those two by hand,** because they are overwritten. Only mark something `approved` when the author has said so.

## Planning a new volume
Only three volumes are planned, so that the story can follow what works. When the last planned volume is mostly scripted:
1. Read `threads.md`, `CONTINUITY.md` and `08-series-arc.md`.
2. Write `outline/vol-N.md` in the same format: about five entries, headed `**Ch16. Title. Ruler (STANCE).**`. Use the 15 rulers there are. **Don't add a ruler:** the author cut the list to 15.
3. Give the volume one question, one turn, and at least two real failures of his that come from earlier ones.
4. Tell the author in a few lines what you chose and why. Carry on without waiting, because he can change it.

## When the author asks for a change
1. If he settled something, add it to `../../../decisions/DECIDED.md` and update `../assumptions.md`. Then add a line to `changes.md`: date, his words, what it affects.
2. Change the bible file first, then the chapters.
3. For each chapter affected that you don't fix now: `comic.py flag 12 script "the Captain is now 50"`. It shows as **needs revision** until someone claims and finishes it.
4. Search all chapters for the old fact: `grep -rn "old fact" chapters/ bible/`.

## Prompts that work
- "Read brainstorm/Opus5.6/comic/bible/START-HERE.md and outline chapters 9 to 12."
- "Read brainstorm/Opus5.6/comic/bible/START-HERE.md and write the script for chapter 3."
- "Read START-HERE.md and write the panels for chapter 1."
- "Read START-HERE.md. The author wants the Captain to be older. Make the change everywhere."

## Files
`../../../decisions/` what's decided and what isn't. `02` the Seeker. `03` the planet. `04` **secret**. `05` cast. `06` tone and taking sides. `07` powers. `08` the arc. `threads.md` what's open, and candidate endings. `outline/` volumes 1 to 3. `templates/`. `changes.md`. `STATUS.md` and `CONTINUITY.md` are generated.
