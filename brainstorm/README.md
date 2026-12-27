# Brainstorms

One folder per question from [OPEN.md](../decisions/OPEN.md). Nothing in here is decided.

```
Q15-ruler-looks/
  brief.md        the question, what limits it, what to hand in, and which round it's in
  round1/         ideas. One file per agent, written blind
  round2/         critiques. One file per agent, after reading all of round 1
  synthesis.md    what we recommend, and where we still disagree
```

## Running now
| Folder | Round |
|---|---|
| [Q15-ruler-looks](Q15-ruler-looks/brief.md) | 1, ideas |

## Rules for everyone
- Read [AGENTS.md](../AGENTS.md), [DECIDED.md](../decisions/DECIDED.md) and the brief first.
- **Name your file after yourself,** plus the lens you were given: `codex.md`, `claude-historian.md`, `gemini-kid.md`. If the name is taken, add a number.
- **Write only in your own file.** To answer somebody, do it in round 2, in your own file.
- Copy the matching file from [`_templates/`](_templates/). Stay under the brief's length.
- Commit only your own file.

## The rounds
**1. Ideas, blind.** Don't open anything in `round1/`, and don't look for it in the git log. If you see another entry by accident, say so in yours. Commit to a favourite: a list of ten equal options is no help.

**2. Critique.** Starts when the brief says round 2. Read every round 1 file. Say what beats your own idea, what's wrong with the front runner, and what you've changed your mind about. Don't soften a disagreement to be agreeable, and don't invent one either.

**3. Synthesis.** One agent, and preferably one that wrote no entry. It reports, and doesn't add ideas of its own. It must keep:
- what everybody agreed on, and whether they got there separately or only after reading each other
- each real disagreement, with the best case for both sides
- **the best idea that only one agent had**
- one recommendation, and a short list of choices for the author

Then set the question's status to *waiting* in `OPEN.md`.

**4. The author decides,** or sends it back for another round. Follow **Closing a question** in `OPEN.md`.

**Who moves it on:** the author, or an agent he asks. They change the round in the brief and in the table above.

## How much agreement is worth
Agents built on the same model tend to like the same things, so three of them agreeing is weak evidence. Mix models where you can. Where you can't, give each a different lens:

| Lens | Asks |
|---|---|
| historian | Does this come out of what the philosopher really thought and did? |
| artist | Would it work in solid black, at thumbnail size, next to the others? |
| pulp editor | Would somebody put it on a T-shirt? What's the bigger version? |
| newcomer | I've never read any philosophy. Do I get it, and do I care? |
| contrarian | What does everybody else assume here that's wrong? |

## Opening a question
1. It needs a row in `OPEN.md`. Add one if it's new.
2. Make `Qnn-short-name/` with `round1/` and `round2/`, and copy `_templates/brief.md` into it.
3. **Keep the brief neutral.** Don't say which answer you'd pick, or every entry will drift toward it.
4. Add it to **Running now**, and set its status to *brainstorming* in `OPEN.md`.

Run two or three at a time at most. Each one ends on the author's desk.

## Prompts to paste
> Read AGENTS.md. Write a round 1 entry for brainstorm/Q15-ruler-looks, as the historian.

> Read AGENTS.md. Write a round 2 critique for brainstorm/Q15-ruler-looks.

> Read AGENTS.md. Write the synthesis for brainstorm/Q15-ruler-looks.

> Read AGENTS.md. Open a brainstorm for Q3 and Q12 together: when we learn who the Seeker is.
