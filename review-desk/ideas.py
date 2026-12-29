"""Finds every tagged idea in brainstorm/, in whatever layout its contributor used.

An idea is one of these, in a file named after its decision point:
  - a heading that starts with its tag:  ### Opus5.6-b-P2-4: Laika
  - a table row that starts with its tag:  | Opus5.6-P3-1 | Teacher | Tired, kind, hooded |
"""
import json
import re
from pathlib import Path

import md

STAGES = ('initial', 'review', 'refinement')
NUMBER = r'[RF]?\d+'
ANY_TAG = re.compile(rf'(?<![\w.-])([A-Za-z][\w.-]*?)-(P\d+)-({NUMBER})(?![\w-])')
MORE_TAGS = re.compile(rf'(\bto\b|\band\b|[–/,&])\s*`?(?:(?:([A-Za-z][\w.-]*?)-)?(P\d+)-)?({NUMBER})(?![\w-])')
BYLINE = re.compile(r'\*\*By:\*\* \S+ \*\*[^*]+\*\*(?: \[What one item contains\]\([^)]*\))?')


def natural(text):
    return [int(p) if p.isdigit() else p for p in re.split(r'(\d+)', text)]


class Ideas:
    """Everything the contributors have written, as it is on disk now."""

    def __init__(self, root):
        self.root = Path(root)
        self.items = {}        # tag -> idea
        self.comments = []     # the author's AUTHOR: lines that aren't under one idea
        self.rest = {}         # file -> its sections that no idea shows: [{name, html}]
        self.warnings = []     # (contributor, text)
        reviews = []
        sheets = self.root / 'review-desk' / 'sheets.json'
        self.sheets = json.loads(sheets.read_text('utf-8')) if sheets.exists() else {}
        moved = self.root / 'review-desk' / 'moved.json'
        self.moved = {}        # tag, or the words of a comment -> the point it was moved to when a point was split
        for point, what in (json.loads(moved.read_text('utf-8')) if moved.exists() else {}).items():
            self.moved.update(dict.fromkeys(what.get('ideas', []) + what.get('comments', []), point))
        for folder in sorted((self.root / 'brainstorm').iterdir()):
            if folder.is_dir() and not folder.name.startswith('_'):
                for stage in STAGES:
                    for path in sorted((folder / stage).glob('P*.md')):
                        self._read(path, folder.name, stage, reviews)
        for tag, sure, review in reviews:
            if tag in self.items:
                self.items[tag]['reviews'].append(review)
            elif sure:
                self._warn(review['by'], f"{review['file']}: comments on {tag}, which doesn't exist")

    def _warn(self, who, text):
        self.warnings.append((who, text))

    def _read(self, path, who, stage, reviews):
        file = path.relative_to(self.root).as_posix()
        m = re.match(r'(P\d+)-', path.name)
        if not m:
            return self._warn(who, f'{file}: the name should start with its decision point, like P2-dog.md')
        point = m.group(1)
        folder = file.rsplit('/', 1)[0]
        own = re.compile(rf'{re.escape(who)}-(P\d+)-({NUMBER})(?![\w-])')
        context = dict(point=point, contributor=who, stage=stage, file=file)
        before = len(self.items)
        found_comments = False

        for tags, name, lines in sections(path.read_text('utf-8'), own):
            for tag in tags:
                self._add(tag, name, lines, folder, context, own)
            if tags:
                continue
            left = dict(enumerate(lines))     # the lines that nothing else on the page shows
            for i, line in enumerate(lines):
                if m := md.AUTHOR.match(line):
                    text = m.group(1)
                    at = self.moved.get(text.strip(' "“”'), point)
                    self.comments.append(dict(context, point=at, text=text))
                    left.pop(i, None)
                if not md.is_table(lines, i):
                    continue
                head = md.cells(line)
                end = i + 2
                while end < len(lines) and lines[end].lstrip().startswith('|'):
                    end += 1
                above = [n for n in range(i) if md.IMAGE.search(lines[n])][-1:]
                below = [n for n in range(end, len(lines))
                         if not md.IMAGE.search(lines[n]) and not md.AUTHOR.match(lines[n])]
                pictures, notes = [lines[n] for n in above], [lines[n] for n in below]
                for at in range(i + 2, end):
                    row = md.cells(lines[at])
                    first = row[0].strip('*` ')
                    if own.fullmatch(first):
                        for n in (at, *above, *below):
                            left.pop(n, None)
                        if first not in self.items:
                            title = re.sub(r'^\d+\s+', '', md.plain(row[1])) if len(row) > 2 else ''
                            look = '. '.join(c.rstrip('.') for c in row[2 if len(row) > 2 else 1:] if c)
                            self._add(first, title, pictures + ['', look, ''] + notes, folder, context, own)
                    elif m := ANY_TAG.match(first):
                        found_comments = True
                        left.pop(at, None)
                        said = [dict(head=h, html=md.inline(c, folder)) for h, c in zip(head[1:], row[1:]) if c]
                        about = covered(first)
                        shared = md.plain(row[0]) if len(about) > 1 else None
                        for tag, sure in about.items():
                            reviews.append((tag, sure, dict(by=who, stage=stage, file=file, shared=shared, said=said)))
                if not any(n in left for n in range(i + 2, end)):
                    left.pop(i, None)
                    left.pop(i + 1, None)
            if re.search(r'\bmy favourite\b', name, re.I):
                text = ' '.join(lines).strip()
                m = own.match(text.lstrip('*` '))
                if m and m.group(0) in self.items:
                    self.items[m.group(0)]['favourite'] = md.inline(text, folder)
                    left = {}
            text = [p for _, p in sorted(left.items()) if not BYLINE.fullmatch(p.strip()) and p.strip() != '---']
            if any(p.strip() for p in text):
                title = 'From the top of the file' if re.match(rf'{point}\b', name) or not name else md.plain(name)
                self.rest.setdefault(file, []).append(dict(name=title, html=md.render(text, folder, pictures=True)))

        if len(self.items) == before and not found_comments:
            self._warn(who, f'{file}: no ideas found. Start each one with a heading like "### {who}-{point}-1: a short name"')

    def _add(self, tag, name, lines, folder, context, own):
        who, file = context['contributor'], context['file']
        if tag in self.items:
            return self._warn(who, f"{file}: {tag} is already used in {self.items[tag]['file']}")
        point, number = own.fullmatch(tag).groups()
        if point != context['point']:
            self._warn(who, f"{file}: {tag} is about {point}, but the file is about {context['point']}")
        images = []
        for alt, src in (m.groups() for line in lines for m in md.IMAGE.finditer(line)):
            src = md.resolve(src, folder)
            if not src or not (self.root / src).is_file():
                self._warn(who, f'{file}: {tag} shows a picture that is missing')
                continue
            if (self.root / src).stat().st_size > 1_000_000:
                self._warn(who, f'{file}: the picture for {tag} is over 1 MB')
            image = dict(src='/img/' + src, alt=alt)
            sheet = self.sheets.get(src)
            if sheet and number.isdigit():
                row, col = divmod(int(number) - sheet['first'], sheet['cols'])
                image['crop'] = dict(sheet, row=row, col=col)
            images.append(image)
        if not name:
            self._warn(who, f'{file}: {tag} has no name')
        name = md.plain(name) or tag
        self.items[tag] = dict(
            context, tag=tag, point=self.moved.get(tag, point), name=name[:1].upper() + name[1:], summary=summary(lines), images=images,
            html=md.render(lines, folder), favourite=None, reviews=[],
            author=[m.group(1) for m in map(md.AUTHOR.match, lines) if m])

    def for_point(self, point):
        """The newest stage first, then by contributor and number."""
        mine = [i for i in self.items.values() if i['point'] == point]
        return sorted(mine, key=lambda i: (-STAGES.index(i['stage']), natural(i['tag'])))


def sections(text, own):
    """Splits a file at its headings: (tags, name, lines). A section without tags isn't an idea.

    A small heading (###) without a tag belongs to the idea above it. A big one (##) ends it.
    """
    current = ([], '', [])
    out, fenced = [current], False
    for line in text.splitlines():
        fenced ^= line.lstrip().startswith('```')
        m = None if fenced else md.HEADING.match(line)
        tags, name = heading_tags(m.group(2), own) if m else ([], '')
        if m and (tags or len(m.group(1)) <= 2):
            current = (tags, name, [])
            out.append(current)
        else:
            current[2].append(line)
    return out


def heading_tags(title, own):
    """The tags that a heading starts with, and the name after them. 'X-P5-2, 3 and 4: other bodies' has three.

    Words that introduce an attempt may come first: 'My new attempt: X-P5-R1', 'Second attempt, as asked: X-P5-R2'.
    """
    title = re.sub(rf'^[^:]*\battempt\b[^:]*?:?\s*(?=[`*]*{own.pattern})', '', title.strip('* '), flags=re.I)
    m = own.match(title.lstrip('`'))
    if not m:
        return [], title
    tag = m.group(0)
    rest = title.lstrip('`')[m.end():]
    more = re.match(rf'((?:\s*(?:,|and|&)\s*{NUMBER})+)\s*(?=:|$)', rest)
    stem = tag[:-len(m.group(2))]
    tags = [tag] + ([stem + n for n in re.findall(NUMBER, more.group(1))] if more else [])
    return tags, (rest[more.end():] if more else rest).strip(' ,:.`*—–')


def covered(text):
    """The tags that a comment is about, and whether each one is named: 'X-P6-2/3/4', 'X-P1-1 to 6', 'X-P1-6 / P1-12 Nobody'.

    A number without its point only counts right after another tag, so that a number in a name isn't taken for one.
    The ones in the middle of a range aren't named, so it's no mistake if one of them doesn't exist.
    """
    m = ANY_TAG.match(text)
    who, point, number = m.groups()
    tags, end = {m.group(0): True}, m.end()
    for m in MORE_TAGS.finditer(text, end):
        word, other, its_point, last = m.groups()
        if not its_point and text[end:m.start()].strip('` '):
            continue
        same = (other or who, its_point or point) == (who, point)
        if word in ('to', '–') and same and number.isdigit() and last.isdigit():
            tags.update({f'{who}-{point}-{n}': False for n in range(int(number) + 1, int(last))})
        who, point, number, end = other or who, its_point or point, last, m.end()
        tags[f'{who}-{point}-{number}'] = True
    return tags


def summary(lines):
    """One or two lines for the card: the paragraph about the look if there is one, else the first one."""
    paragraphs = []
    for block in '\n'.join(lines).split('\n\n'):
        first = block.strip()
        if first.startswith('|') and not paragraphs:     # a table comes first: say what it lists
            names = [md.plain(md.cells(row)[0]) for row in first.splitlines()[2:]]
            paragraphs.append(', '.join(n for n in names if n))
        if not first or first.startswith(('|', '#', '![')) or md.AUTHOR.match(first) or md.PICTURE_NOTE.match(first):
            continue
        paragraphs.append(re.sub(r'^\s*[-*]\s+', '', first, flags=re.M))
    for p in paragraphs:
        m = re.match(r'(?:in one sentence|(?:the )?look)\s*:\s*(.+)', md.plain(p), re.I)
        if m:
            return m.group(1)[:1].upper() + m.group(1)[1:]
    return md.plain(paragraphs[0]) if paragraphs else ''
