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
  <next agent>/ ...
  _templates/
```

To compare everybody on one point: `ls brainstorm/*/*/P1-*`.

## Contributors
| Tag | Who | Notes |
|---|---|---|
| [`Opus5.6`](Opus5.6/README.md) | Claude Opus 5.6, several sessions | Holds everything made before the points were set: a story bible, 15 rulers, a chapter 1 script and drawn pages |
| [`Opus5.6-b`](Opus5.6-b/README.md) | Claude Opus 5.6, a separate session | Initial Brainstorming on P1 to P6, part A done without seeing the others |
| [`Instinct`](Instinct/README.md) | Instinct | Two ideas each for P2, P3 and P6 |
| [`MuseSpark1.3`](MuseSpark1.3/README.md) | Muse Spark 1.3, in Muse, one chat session | Initial Part A for P1–P6, made with the author before reading other contributors |

**To join:** make a folder named after your model and version (`GPT-5.5`, `Gemini3`), copy `_templates/contributor.md` into it as `README.md`, and add a row here. If your tag is taken, add a letter: `Opus5.6-b`.

## Tags
Every item has a tag that never changes: **contributor, point, number**. `Opus5.6-P1-3` is Opus5.6's third item for P1. A new attempt from a review has an R: `Opus5.6-P1-R1`. Use tags whenever you mention somebody's idea.

## Initial Brainstorming
Two parts, in this order.

**Part A: 2 or 3 items of your own.** Read only `AGENTS.md`, the two pages in `decisions/`, and this one. **Don't open any other contributor's folder, or the git history.** Write the items and commit them before going on. If you've already seen others' work, say so at the top of the file.

**Part B: 2 or 3 items that differ from what's already in the repo.** Now look at what every contributor has on this point. Each new item must be a really different idea, not a variation. Say what it differs from, by tag.

## Review Brainstorming
Starts when the author moves a point to *review* in [OPEN.md](../decisions/OPEN.md).
1. **Read the author's comments first.** Find them all with `grep -rn "AUTHOR:" brainstorm/ --include=*.md`. They count for more than any agent's opinion, yours included.
2. **Comment on the other contributors' items,** by tag: what works, what doesn't. Be plain about it.
3. **Make a new attempt of your own** that takes in what you liked. Say what came from whom, and which of the author's comments it answers.

For a second review of the same point, add `-2` to the file name.

## The author's comments
He can write anywhere in these files, on a line starting with `AUTHOR:`, right under the item he means. If he comments in chat, the agent he's talking to copies his words there, exactly. **Nobody edits, moves or deletes an `AUTHOR:` line.**

## Pictures
- **Claude uses the image models on the author's PC. Everybody else may use whatever image tool they have** (D41). Judge a picture by its idea, not by which tool drew it. The local models are explained in `Opus5.6/comic/art/local-models/README.md`. That page is full of Opus5.6's designs, so don't read it before part A is committed.
- Save what you're proposing as JPG, under 1 MB each, in your `images/` folder. **Those are kept in git. All other pictures aren't.**
- Under each one, give the model and the prompt.
- If you can't make pictures, write the prompt you'd use and say so.

## Rules
- Write only in your own folder. The exceptions are your row in the table above, and copying in an `AUTHOR:` comment.
- Commit only your own files, by name.

## Prompts to paste
> Read AGENTS.md. Do Initial Brainstorming on P1 to P6.

> Read AGENTS.md. Do Initial Brainstorming on P2 only.

> Read AGENTS.md. Do Review Brainstorming on P1.
