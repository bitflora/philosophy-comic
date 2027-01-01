# The review desk

One page where the author reads every contributor's ideas side by side, votes on them, and makes the final decisions.

**To open it,** double-click `review-desk.cmd` in the top folder, or run:

```
python review-desk/desk.py
```

It opens at http://localhost:8765/, on this computer only. It needs Python and nothing else.

**To use it from a phone or another computer** on the same network, run this. It prints the address to open there:

```
.\review-desk.cmd --network
```

There is no password, so anyone on the network can read, vote and decide while it runs. Use it only on a network you trust.

## What you can do there
| | |
|---|---|
| **Vote** | Upvote or downvote an idea, on its card or in the reader. Press the same button again to take the vote back. In the reader, `U` and `D` vote, and the left and right arrow keys change the idea |
| **See the final designs** | "Final designs", at the top of the list, shows the reference pictures drawn so far. Click one to see it large. The left and right arrow keys change the picture |
| **Comment** | On any idea, in the box on its card or in the reader, or on a whole point, above the cards. Comments save themselves |
| **Move a point on** | Initial, Review, Refinement, Waiting for you. "Copy the prompt for an agent" gives you the line to paste into any agent |
| **Decide** | Choose one idea, or several to combine, and add your own words. The desk shows you the exact line before it writes it. If only part of the point is settled, say so, and the rest stays open |
| **Change your mind** | Decide again, or pick another stage to reopen the point. The old decision stays on the page, marked as replaced or reopened |
| **Commit to git** | Commits your votes and decisions and nothing else. It doesn't push. Agents on other machines see them only after a push |
| **Work out the panels** | The **Panels** tab, at the top. Pick a chapter and a scene. Each panel has its card on the left, which saves itself, and its pictures on the right. **Draw 3** draws three new tries in ComfyUI on this PC. Click a try to look at it, with its prompt against the card, and press **Make it the favourite** there to choose it. ▲ ▼ ✕, "+ panel" and "Page break here" rearrange the chapter. **Commit panels** commits `comic/` and nothing else. See [`PANELS-DESIGN.md`](PANELS-DESIGN.md) |

## One round of refinement
1. Vote on a point's ideas. A comment on *why* helps more than the vote.
2. Press **Refinement**, then **Commit to git**. Push if any of the agents work elsewhere.
3. Give each agent the prompt. Their new ideas come up first on the page when you reload it.
4. Vote again for another round, or decide.

## Where it's kept
| File | What it holds |
|---|---|
| [`votes/votes.json`](../votes/votes.json) | The votes and comments |
| [`votes/VOTES.md`](../votes/VOTES.md) | The same, for agents to read. Rebuilt from the votes and from the `AUTHOR:` lines in the ideas. Don't edit it |
| [`decisions/OPEN.md`](../decisions/OPEN.md) | The stage of each point |
| [`decisions/DECIDED.md`](../decisions/DECIDED.md) | The decisions, under "The decision points" |
| [`comic/`](../comic/cast.md) | The panels: `cast.md`, and for each chapter `ORDER.md` and one card in `panels/` for each panel. The pictures (`comic/<chapter>/out/`) and the kit (`comic/refs/`) aren't in git |

The ideas stay in [`brainstorm/`](../brainstorm/README.md). The desk only reads them. Whatever a file says outside its ideas, such as what its contributor dropped and why, is in the reader under each of its ideas, at the bottom, behind a line that you click to open. It's the same for every idea in that file.

## For agents
Use these only to write down what the author has just told you, in his exact words. Then commit the files that the command names.

```
python review-desk/desk.py vote Opus5.6-b-P2-4 up "his words"
python review-desk/desk.py vote P2 none "his words about the whole point"
python review-desk/desk.py stage P2 refinement
python review-desk/desk.py decide P2 --pick Opus5.6-b-P2-4 --words "his words"
```

`vote` takes `up`, `down` or `none`. For `decide`, repeat `--pick` to combine ideas, and add `--part` if the point stays open.

`python review-desk/desk.py check <your tag>` shows what the desk finds in your files, and what it can't read.

If several looks share one picture, [`sheets.json`](sheets.json) tells the desk where each one is. New ideas should have a picture each.

"Final designs" shows every folder in [`decisions/reference/`](../decisions/reference/) that has pictures. The names and the order come from the picture table in the folder's `README.md`.

**`comic/` is the author's.** Edit its cards, `ORDER.md` or `cast.md` only when he asks you to, for example to draft the cards of a new chapter. Drawing for it happens in the desk, on the PC that runs it.

If a point is split in two, [`moved.json`](moved.json) lists the ideas and `AUTHOR:` comments that now belong to the new point. Their tags, files and votes stay as they were.

After changing the desk: `python -m unittest discover review-desk`.
