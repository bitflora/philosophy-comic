"""Lay pictures out in a labelled grid. Needs Pillow (ComfyUI's own Python has it).
Usage: python sheet.py spec.json OUT.jpg [cell width]
spec: {"cols": ["label", ...], "rows": [["row label", "path or null", ...], ...]}  paths from the repository root."""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))


def sheet(spec, out, cell=440):
    cols, rows = spec["cols"], spec["rows"]
    pics = [[Image.open(os.path.join(ROOT, p)).convert("RGB") if p else None for p in r[1:]] for r in rows]
    heights = [max(int(cell * im.height / im.width) for im in r if im) for r in pics]
    lab, top, gap = 110, 34, 6
    W = lab + len(cols) * (cell + gap)
    H = top + sum(h + gap for h in heights)
    S = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(S)
    try:
        f = ImageFont.truetype("arial.ttf", 20)
    except OSError:
        f = ImageFont.load_default()
    for i, c in enumerate(cols):
        d.text((lab + i * (cell + gap) + 4, 6), c, fill="black", font=f)
    y = top
    for r, row, h in zip(rows, pics, heights):
        d.text((6, y + 4), r[0], fill="black", font=f)
        for i, im in enumerate(row):
            if im:
                S.paste(im.resize((cell, int(cell * im.height / im.width)), Image.LANCZOS), (lab + i * (cell + gap), y))
        y += h + gap
    S.save(out, quality=88)
    print(out, S.size)


if __name__ == "__main__":
    sheet(json.load(open(sys.argv[1], encoding="utf-8")), sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 440)
