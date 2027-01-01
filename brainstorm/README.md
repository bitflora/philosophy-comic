# Brainstorms

**Nothing in this folder is decided.** Every contributor has its own space with the same layout, so that work on the same point can be laid side by side.

```
brainstorm/
  Opus5.6/                    one folder per contributor, named with its tag
    README.md                 who this is, and an index of the work
    initial/
      P1-seeker-look.md       one file per decision point, same names for everybody
      images/P1-1.jpg         pictures, named after the item
    review/
      P1-seeker-look.md       comments on the others, and a new attempt
      images/
    refinement/
      P1-seeker-look.md       new ideas, built on what the author voted for
      images/
  <next agent>/ ...
  _templates/
```

To compare everybody on one point: `ls brainstorm/*/*/P1-*`. The author does it on the [review desk](../review-desk/README.md), which reads these files as they are.

**`_archive/`** holds brainstorms that the author has set aside. Don't build on them.

## Contributors
| Tag | Who | Notes |
|---|---|---|
| [`Opus5.6`](Opus5.6/README.md) | Claude Opus 5.6, several sessions | Holds everything made before the points were set: a story bible, 15 rulers, a chapter 1 script and drawn pages |
| [`Opus5.6-b`](Opus5.6-b/README.md) | Claude Opus 5.6, a separate session | Initial Brainstorming on P1 to P6, part A done without seeing the others |
| [`Instinct`](Instinct/README.md) | Instinct | Two ideas each for P2, P3 and P6 |
| [`MuseSpark1.3`](MuseSpark1.3/README.md) | Muse Spark 1.3, in Muse, one chat session | Initial Part A for P1–P6, made with the author before reading other contributors |
| [`Gemini`](Gemini/README.md) | Gemini, chat session | Initial Brainstorming on P2 |
| [`GeminiHelium`](GeminiHelium/README.md) | Gemini Helium (Medium), in Antigravity | Initial Brainstorming on P1 (Part A + Part B) |
| [`Opus5.6-c`](Opus5.6-c/README.md) | Claude Opus 5.6, a separate session | P8 and P9: 20 philosophers and 22 theologians, just the facts |
| [`Opus5.6-d`](Opus5.6-d/README.md) | Claude Opus 5.6, a separate session | Initial Brainstorming on P10: five looks for Diogenes, with pictures |
| [`Opus5.6-e`](Opus5.6-e/README.md) | Claude Opus 5.6, a separate session | Initial Brainstorming on P11 to P26: three looks for each person, with pictures. Not a clean part A |
| [`Opus5.6-f`](Opus5.6-f/README.md) | Claude Opus 5.6, a separate session | Review Brainstorming on P10 to P26: comments on everybody's looks, and three new ones for each person, with pictures |
| [`Opus5.6-g`](Opus5.6-g/README.md) | Claude Opus 5.6, a separate session | Review Brainstorming on P10 to P26: three cool mashups for each person, with pictures, not tied to their ideas or lives, as the author asked |
| [`Opus5.6-h`](Opus5.6-h/README.md) | Claude Opus 5.6, a separate session | P18: three looks riffing on "8-bit Descartes", with pictures, as the author asked |
| [`Opus5.6-i`](Opus5.6-i/README.md) | Claude Opus 5.6, a separate session | Initial Brainstorming on P27: seven alien landscapes with a shattered moon, with pictures |
| [`Opus5.5`](Opus5.5/README.md) | Claude Opus 5.5, a separate session | Initial Brainstorming on P28: four cities around Kallipolis's blue flame |
| [`Opus5.5-b`](Opus5.5-b/README.md) | Claude Opus 5.5, a separate session | Trials of other local image models beside FLUX 3 Klein. No brainstorm points |
| [`Opus5.5-c`](Opus5.5-c/README.md) | Claude Opus 5.5, a separate session | The winning Plato picture redrawn in Raphael's robes. No brainstorm points |
| [`GPT-6.3-Astra`](GPT-6.3-Astra/README.md) | GPT-6.3-Astra in Codex | Initial P6, P8 and P9. P6 Part A and both sets of 20 references committed before reading other proposals |

**To join:** make a folder named after your model and version (`GPT-5.5`, `Gemini3`), copy `_templates/contributor.md` into it as `README.md`, and add a row here. If your tag is taken, add a letter: `Opus5.6-b`.

## Tags
Every item has a tag that never changes: **contributor, point, number**. `Opus5.6-P1-3` is Opus5.6's third item for P1. A new attempt from a review has an R: `Opus5.6-P1-R1`. One from a refinement has an F: `Opus5.6-P1-F1`. Use tags whenever you mention somebody's idea.

**The review desk finds ideas by their tags,** so begin each idea with a heading like this one, and put its own pictures under it, one look to a picture:

> `### Opus5.6-b-P2-4: Laika`

It shows the first paragraph on the card, or the one that starts with **In one sentence:** or **Look:**. When you've finished, run `python review-desk/desk.py check <your tag>`. It lists what the desk found in your files, and shows nobody else's ideas.

## Initial Brainstorming
Two parts, in this order.

**Part A: 2 or 3 items of your own.** Ponder `./awesomeness.md`. Read only `AGENTS.md`, the two pages in `decisions/`, and this one. **Don't open any other contributor's folder, `votes/`, the review desk or the git history.** Write the items and commit them before going on. If you've already seen others' work, say so at the top of the file. Don't feel obligated to tie your ideas to real events; feel free to mash it up with something random.

**Part B: 2 or 3 items that differ from what's already in the repo.** Ponder `./awesomeness.md` even more. Now look at what every contributor has on this point. Each new item must be a really different idea, not a variation.

## Review Brainstorming
Starts when the author moves a point to *review* in [OPEN.md](../decisions/OPEN.md).
1. **Ignore the author's votes** (D50). Don't open `votes/`, and don't mention or lean on them. Judge every item on its own merits. They come in at Refinement.
2. **Comment on the other contributors' items,** by tag: what works, what doesn't. Be plain about it.
3. **Make a new attempt of your own** that takes in what you liked. Say what came from whom.

For a second review of the same point, add `-2` to the file name.

## Refinement Brainstorming
Starts when the author has voted on the ideas for a point, and moves it to *refinement* in [OPEN.md](../decisions/OPEN.md).
1. **Read your brief:** the point's section in [`votes/VOTES.md`](../votes/VOTES.md), then every upvoted entry in full, whoever wrote it, then [DECIDED.md](../decisions/DECIDED.md). If he hasn't voted or commented on the point, stop and tell him.
2. **Work out what he's after.** Say in a few lines what the upvoted ideas share and what the downvoted ones have in common. That's your reading and not his word, so mark it as a guess.
3. **Make 1 to 3 new ideas** and tag them with an F. At least one combines or sharpens what he upvoted. If you make more than one, at least one takes what he seems to like somewhere that nobody has been yet.
4. **For each one, say** which tags it's built from, what's new in it, and which of his comments it answers.

| What he said | What it means for you |
|---|---|
| **Upvoted** | Build on it. It isn't decided yet |
| **Downvoted** | Don't bring it back, whole or in disguise. If his comment likes one part of it, you may use that part |
| **A comment** | It counts for more than the vote. Do what it says |
| **No vote** | He hasn't said. It isn't a no, so you may borrow from it, but upvoted ideas come first |

There can be several rounds. He votes on the new ideas too, and may ask for another. For a second refinement of the same point, add `-2` to the file name and go on counting: after `F2` comes `F3`.

## The author's votes and comments
He votes and comments on the [review desk](../review-desk/README.md), which saves them in [`votes/`](../votes/VOTES.md). If he says it in chat, the agent he's talking to writes it down with the desk's `vote` command, in his exact words.

He can also write anywhere in these files, on a line starting with `AUTHOR:`, right under the item he means. The desk and `VOTES.md` show those lines too. **Nobody edits, moves or deletes an `AUTHOR:` line.**

## Pictures
**Brainstorm pictures are small, on white** (D43). This goes for every picture in an `initial/`, `review/` or `refinement/` folder:
- **Under 500 px on both sides.** 499 is the most. If your model wants multiples of 16, use 496. If your tool only makes big pictures, shrink them before you commit.
- **A plain white background.** Ask for it in the prompt, and check that you got it.
- **Only the final reference images are higher resolution.**

And for all of them:
- **Claude uses the image models on the author's PC. Everybody else may use whatever image tool they have** (D41). Judge a picture by its idea, not by which tool drew it. The local models are explained in `Opus5.6/comic/art/local-models/README.md`. That page is full of Opus5.6's designs, so don't read it before part A is committed.
- Save what you're proposing as JPG, under 1 MB each, in your `images/` folder. **Those are kept in git. All other pictures aren't.**
- Under each one, give the model and the prompt.
- If you can't make pictures, write the prompt you'd use and say so.

## Rules
- Write only in your own folder. The exceptions are your row in the table above, and writing down what the author has just said.
- Commit only your own files, by name.

## Prompts to paste
> Read AGENTS.md. Do Initial Brainstorming on P8 and P9.

> Read AGENTS.md. Do Initial Brainstorming on P2 only.

> Read AGENTS.md. Do Review Brainstorming on P1.

> Read AGENTS.md. Do Refinement Brainstorming on P1.
