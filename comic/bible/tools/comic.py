#!/usr/bin/env python3
"""Tracks chapter status and rebuilds STATUS.md and CONTINUITY.md.

  comic.py status
  comic.py claim   CH STAGE "who" [--force]
  comic.py done    CH STAGE
  comic.py approve CH STAGE          (only when the author has said so)
  comic.py flag    CH STAGE "reason" (needs revision)
  comic.py release CH STAGE
  comic.py build

Each chapter keeps its own state.json, so agents on different chapters
never overwrite each other.
"""
import datetime as dt
import json
import os
import re
import subprocess
import sys
from pathlib import Path

BIBLE = Path(__file__).resolve().parent.parent
CHAPTERS = BIBLE.parent / "chapters"
PANEL_CHECK = BIBLE.parent / "art" / "tools" / "comic_render.py"
STAGES = ["outline", "script", "panels", "art"]
FILES = {"outline": "outline.md", "script": "script.md", "panels": "panels.md"}
STALE_HOURS = 24


def now():
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0)


def chapter_id(text):
    m = re.fullmatch(r"(?:ch)?0*(\d+)(\.\d+)?", text.lower())
    if not m:
        sys.exit(f"Not a chapter number: {text}")
    return f"ch{int(m[1]):02d}{m[2] or ''}"


def sort_key(cid):
    return float(cid[2:])


def planned():
    """Titles from the outline: '**Ch2. The Commonwealth. Hobbes (ENEMY).**'"""
    found = {}
    for f in sorted((BIBLE / "outline").glob("vol-*.md")):
        for m in re.finditer(r"^\*\*Ch(\d+)\. (.+?)\*\*", f.read_text(encoding="utf-8"), re.M):
            found[chapter_id(m[1])] = m[2].rstrip(".")
    return found


def load(cid):
    f = CHAPTERS / cid / "state.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}


def write(path, text):
    tmp = path.with_name(f".{path.name}.{os.getpid()}")
    tmp.write_text(text, encoding="utf-8", newline="\n")
    tmp.replace(path)


def save(cid, state):
    (CHAPTERS / cid).mkdir(parents=True, exist_ok=True)
    write(CHAPTERS / cid / "state.json", json.dumps(state, indent=2) + "\n")


def lock_path(cid, stage):
    return CHAPTERS / cid / f".claim-{stage}"


def unlock(cid, stage):
    lock = lock_path(cid, stage)
    try:
        lock.unlink(missing_ok=True)
    except PermissionError:
        # Agents may not be allowed to delete files on the author's PC. Mark it free.
        lock.write_text("released", encoding="utf-8")


def take(lock):
    try:
        os.close(os.open(lock, os.O_CREAT | os.O_EXCL))
    except FileExistsError:
        if lock.read_text(encoding="utf-8") != "released":
            raise
        lock.write_text("", encoding="utf-8")


def claim(cid, stage, who, force):
    (CHAPTERS / cid).mkdir(parents=True, exist_ok=True)
    state = load(cid)
    for earlier in STAGES[: STAGES.index(stage)]:
        if state.get(earlier, {}).get("status") not in ("draft", "approved"):
            sys.exit(f"{cid} {earlier} isn't finished yet. Do that first.")
    entry = state.get(stage, {})
    if entry.get("status") in ("draft", "approved") and not force:
        sys.exit(f"{cid} {stage} is already {entry['status']}. Flag it first if it needs changes.")
    lock = lock_path(cid, stage)
    if lock.exists() and force:
        age = now().timestamp() - lock.stat().st_mtime
        if entry.get("status") == "claimed" and age < STALE_HOURS * 3600:
            sys.exit(f"{cid} {stage} was claimed by {entry.get('who')} less than {STALE_HOURS}h ago.")
        unlock(cid, stage)
    try:
        take(lock)
    except FileExistsError:
        sys.exit(f"{cid} {stage} is taken by {entry.get('who', 'someone')}. Choose another.")
    state[stage] = {"status": "claimed", "who": who, "at": now().isoformat()}
    if entry.get("note"):
        state[stage]["note"] = entry["note"]
    save(cid, state)


def done(cid, stage):
    folder = CHAPTERS / cid
    if stage in FILES and not (folder / FILES[stage]).exists():
        sys.exit(f"Missing {folder / FILES[stage]}")
    if stage == "panels":
        check = subprocess.run([sys.executable, str(PANEL_CHECK), "check", str(folder / "panels.md")])
        if check.returncode:
            sys.exit("Fix the panels listed above first.")
    if stage == "art" and not any((folder / "art").glob("*")):
        sys.exit(f"No images in {folder / 'art'}")
    if not (folder / "continuity.md").exists():
        sys.exit(f"Missing {folder / 'continuity.md'}")
    mark(cid, stage, "draft")


def mark(cid, stage, status, note=None):
    state = load(cid)
    if status in ("approved", "needs revision") and stage not in state:
        sys.exit(f"{cid} {stage} hasn't been started.")
    entry = {**state.get(stage, {}), "status": status, "at": now().isoformat()}
    entry.pop("note", None)
    if note:
        entry["note"] = note
    state[stage] = entry
    save(cid, state)
    unlock(cid, stage)


def release(cid, stage):
    state = load(cid)
    if state.get(stage, {}).get("status") == "claimed":
        note = state[stage].get("note")
        if note:
            state[stage] = {"status": "needs revision", "note": note, "at": now().isoformat()}
        else:
            del state[stage]
        save(cid, state)
    unlock(cid, stage)


def build():
    titles = planned()
    existing = {p.name for p in CHAPTERS.glob("ch*") if p.is_dir()}
    ids = sorted(set(titles) | existing, key=sort_key)
    rows, notes, story = [], [], []
    for cid in ids:
        state = load(cid)
        cells = [state.get(s, {}).get("status", "open") for s in STAGES]
        rows.append(f"| {cid} | {titles.get(cid, '(side chapter)')} | " + " | ".join(cells) + " |")
        for s in STAGES:
            e = state.get(s, {})
            if e.get("note"):
                notes.append(f"- **{cid} {s}:** {e['note']}")
            elif e.get("status") == "claimed":
                notes.append(f"- {cid} {s}: claimed by {e['who']}, {e['at']}")
        c = CHAPTERS / cid / "continuity.md"
        if c.exists():
            story.append(c.read_text(encoding="utf-8").strip())
    head = "<!-- Generated by tools/comic.py. Do not edit. -->\n"
    write(BIBLE / "STATUS.md", head + "# Chapter status\n\nOnly volumes that have been planned are listed.\n\n"
          "open, claimed, draft (finished, the author hasn't approved it), approved, needs revision.\n\n"
          "| Ch | Title | " + " | ".join(STAGES) + " |\n|" + "---|" * (2 + len(STAGES)) + "\n"
          + "\n".join(rows) + "\n" + ("\n## Notes\n" + "\n".join(notes) + "\n" if notes else ""))
    write(BIBLE / "CONTINUITY.md", head + "# Running continuity log\n\n"
          "Each chapter's `continuity.md`, in story order. Edit those files, then run `comic.py build`.\n\n"
          + ("\n\n---\n\n".join(story) or "Nothing yet.") + "\n")


def main(argv):
    force = "--force" in argv
    args = [a for a in argv if a != "--force"]
    cmd = args[0] if args else "help"
    if cmd in ("status", "build") and len(args) == 1:
        build()
        if cmd == "status":
            print((BIBLE / "STATUS.md").read_text(encoding="utf-8"))
        return
    needs = {"claim": 4, "flag": 4, "done": 3, "approve": 3, "release": 3}
    if needs.get(cmd) != len(args):
        sys.exit(__doc__)
    cid, stage = chapter_id(args[1]), args[2]
    if stage not in STAGES:
        sys.exit(f"Stage must be one of {', '.join(STAGES)}")
    if cmd == "claim":
        claim(cid, stage, args[3], force)
    elif cmd == "done":
        done(cid, stage)
    elif cmd == "approve":
        mark(cid, stage, "approved")
    elif cmd == "flag":
        mark(cid, stage, "needs revision", args[3])
    else:
        release(cid, stage)
    build()
    print(f"{cid} {stage}: {load(cid).get(stage, {}).get('status', 'open')}")


if __name__ == "__main__":
    main(sys.argv[1:])
