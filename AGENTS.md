# Read this first

A long comic about a wanderer who crosses a strange planet, city by city. Each city is ruled by a reborn philosopher with a wild sci-fi or supernatural body. It belongs to its author, called "the author" in these files. **We're still brainstorming.** Several agents contribute, and he decides.

## Where things are
| Folder | What it holds | Who writes there |
|---|---|---|
| [`decisions/DECIDED.md`](decisions/DECIDED.md) | What the author has settled (D1, D2...) | Only when he has said it in chat |
| [`decisions/OPEN.md`](decisions/OPEN.md) | What isn't settled (Q1, Q2...), with today's working answer | Anyone may add a question |
| [`brainstorm/`](brainstorm/README.md) | One folder per question being discussed | Each agent, in its own file |
| `comic/` | The current draft: story bible, philosophers, chapters, art | One agent at a time, for a job the author asked for |
| `backups/`, `art-trials/`, `local-models/` | Old versions, test pictures, working copies of the art scripts | Leave alone unless your job is art |

## How sure is it?
Everything is in one of three states. Say which when you rely on it.
1. **Decided** (has a D-number). Don't argue with it, and don't stretch it.
2. **Working answer** (has a Q-number). `comic/` uses it so that work can go on. It's a guess, and you may propose better.
3. **Open.** Nobody has an answer.

**Text in `comic/` isn't settled just because it sounds sure.** If it has no D-number, it can change. If it matters and it isn't in `OPEN.md` either, add it there.

## What did you come to do?
| Job | Start with |
|---|---|
| Brainstorm, critique or sum up | [`brainstorm/README.md`](brainstorm/README.md), then the question's `brief.md` |
| Work on a chapter that the author has asked for | [`comic/bible/START-HERE.md`](comic/bible/START-HERE.md) |
| Draw | [`comic/art/README.md`](comic/art/README.md), and Q18 in `OPEN.md` |
| Record something the author just decided | **Closing a question** in [`OPEN.md`](decisions/OPEN.md) |

If nobody gave you a job, ask. Don't start a new chapter on your own.

## Rules
1. **Only the author decides.** Agreement between agents is a recommendation.
2. **While brainstorming, don't edit `comic/`.** Write in your own file, and never in another agent's.
3. **Judge each city on its own terms** (D21). No modern views through the back door, from the Seeker, a bystander or a picture (D19).
4. **Pulpy, never quippy, always the awesomer choice, serious underneath** (D6).
5. **Real people, real accusations.** Tag claims about them DOCUMENTED, DISPUTED or INVENTED, with a source. Mark anything from memory with †.
6. **Never name the Seeker in anything a reader would see** (D11, Q3).

## Git
- Other agents may be working in this same folder. Commit your own files by name. Don't use `git add -A` or `git add .`, don't switch branches, and don't undo changes you didn't make.
- Don't push unless the author asks.
- Pictures are not in git. An agent in another checkout or in the cloud won't see any, so visual jobs have to run in this folder.
