"""The comic's panels: the files in comic/, and the prompts built from them. See PANELS-DESIGN.md.

comic/cast.md                  fixed blocks (style, ending...) and every person, place and prop, one entry for each state
comic/refs/                    kit pictures (not in git)
comic/<chapter>/ORDER.md       the scenes, page breaks and panels, in order
comic/<chapter>/panels/*.md    one shot card for each panel
comic/<chapter>/out/<panel>/   every picture drawn for it, with a .json that says how (not in git)

In a card, {Name} is a cast entry: its description the first time, its short name after that.
[kit/boot-up], [design/seeker/turn-front.jpg] and [panel/ch01/jar-stands-up] are pictures: each becomes <ref_image_N>.
A picture right after a cast entry, as in {Seeker: side}[kit/boot-up], is that entry's picture in this panel.
"""
import json
import re
import subprocess
from pathlib import Path

from records import Problem, write

COMIC = 'comic'
BREAK = '---'
NAME = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
MODELS = {'flux3': 10, 'klein4b': 10, 'krea2-edit': 2, 'krea2': 0, 'zimage': 0}   # model: how many references it takes
LIKE = ('scene', 'picture', 'layout')
# The card's fields, in the order they're written. Text: sent to the model, in this order.
FIELDS = ('Model', 'Size', 'Favourite', 'Like the one before', 'Beat', 'Shape', 'Camera', 'Place', 'Who', 'Body', 'Face',
          'Props', 'Light', 'Keep clear', 'Repeats', 'References', 'Prompt')
TEXT = ('Light', 'Place', 'Camera', 'Body', 'Face', 'Props')
FIXED = ('Style', 'Ending', 'Picture before', 'Layout before')
PICTURES = ('.png', '.jpg', '.jpeg', '.webp')
TOKEN = re.compile(r'\{([^{}\[\]]+)\}(\[([a-z]+/[^\[\]\s]+)\])?|\[([a-z]+/[^\[\]\s]+)\]')
KIT_NAME = re.compile(r'^[\w-]+(?:\.[\w-]+)*$')


def lines_of(text):
    return text.replace('\r\n', '\n').split('\n')


def one_line(text):
    return re.sub(r'\s+', ' ', str(text or '')).strip()


# ---- ORDER.md ----

def read_order(text):
    title, scenes = '', []
    for line in lines_of(text):
        s = line.strip()
        if s.startswith('## '):
            scenes.append(dict(name=s[3:].strip(), items=[]))
        elif s.startswith('# '):
            title = s[2:].strip()
        elif s == BREAK and scenes:
            scenes[-1]['items'].append(BREAK)
        elif s.startswith('- ') and scenes:
            scenes[-1]['items'].append(s[2:].strip())
    return dict(title=title, scenes=scenes)


def write_order(order):
    out = [f"# {order['title']}"]
    for scene in order['scenes']:
        out += ['', f"## {scene['name']}"] + [BREAK if i == BREAK else f'- {i}' for i in scene['items']]
    return '\n'.join(out) + '\n'


def numbers(order):
    """panel -> (page, number on the page, scene index). Pages start at 0."""
    page, n, out = 0, 0, {}
    for s, scene in enumerate(order['scenes']):
        for item in scene['items']:
            if item == BREAK:
                if n:
                    page, n = page + 1, 0
            else:
                n += 1
                out[item] = (page, n, s)
    return out


# ---- A card ----

def read_card(text):
    card, dialogue, name = {}, [], ''
    in_dialogue = False
    for line in lines_of(text):
        if line.startswith('# ') and not name:
            name = line[2:].strip()
        elif line.strip() == 'Dialogue:':
            in_dialogue = True
        elif in_dialogue and line.startswith('- '):
            dialogue.append(line[2:].strip())
        elif ':' in line and line.split(':', 1)[0] in FIELDS:
            key, value = line.split(':', 1)
            card[key] = value.strip()
            in_dialogue = False
    card['Dialogue'] = dialogue
    card['name'] = name
    return card


def write_card(name, card):
    out = [f'# {name}']
    for key in FIELDS:
        value = one_line(card.get(key, ''))
        if key == 'Prompt' and not value:
            continue
        out.append(f'{key}: {value}'.rstrip())
    out.append('Dialogue:')
    out += [f'- {one_line(d)}' for d in card.get('Dialogue', []) if one_line(d)]
    return '\n'.join(out) + '\n'


def like_of(card):
    return [w for w in re.split(r'[,\s]+', card.get('Like the one before', '')) if w in LIKE]


def size_of(card):
    m = re.match(r'\s*(\d+)\s*[x×]\s*(\d+)', card.get('Size', ''))
    w, h = (int(m.group(1)), int(m.group(2))) if m else (1472, 832)
    return [max(256, min(2048, round(w / 16) * 16)), max(256, min(2048, round(h / 16) * 16))]


# ---- cast.md ----

def read_cast(text):
    """## Name, then Key: value lines. Returns name -> dict(Description, Short, Picture)."""
    cast, entry = {}, None
    for line in lines_of(text):
        if line.startswith('## '):
            entry = cast.setdefault(line[3:].strip(), {})
        elif entry is not None and ':' in line:
            key, value = line.split(':', 1)
            if key in ('Description', 'Short', 'Picture', 'Text'):
                entry['Description' if key == 'Text' else key] = value.strip()
    return cast


class Comic:
    def __init__(self, root):
        self.root = Path(root).resolve()
        self.base = self.root / COMIC

    # Reading

    def chapters(self):
        if not self.base.is_dir():
            return []
        return sorted(d.name for d in self.base.iterdir() if (d / 'ORDER.md').is_file())

    def _chapter(self, chapter):
        if chapter not in self.chapters():
            raise Problem(f'There is no chapter {chapter}.')
        return self.base / chapter

    def order(self, chapter):
        return read_order((self._chapter(chapter) / 'ORDER.md').read_text('utf-8'))

    def save_order(self, chapter, order):
        write(self._chapter(chapter) / 'ORDER.md', write_order(order))

    def card_path(self, chapter, name):
        if not NAME.match(name or ''):
            raise Problem(f'"{name}" is not a panel name. Use small letters, numbers and hyphens, such as jar-stands-up.')
        return self._chapter(chapter) / 'panels' / f'{name}.md'

    def card(self, chapter, name):
        path = self.card_path(chapter, name)
        if not path.is_file():
            return dict(name=name, missing=True, Dialogue=[])
        return read_card(path.read_text('utf-8'))

    def cast(self):
        path = self.base / 'cast.md'
        return read_cast(path.read_text('utf-8')) if path.is_file() else {}

    def kit(self):
        folder = self.base / 'refs'
        if not folder.is_dir():
            return []
        return sorted(f.stem for f in folder.iterdir() if f.suffix.lower() in PICTURES and not f.stem.startswith('_'))

    # Pictures

    def out(self, chapter, name):
        self.card_path(chapter, name)          # checks the name
        return self._chapter(chapter) / 'out' / name

    def versions(self, chapter, name):
        """The pictures drawn for a panel, newest first."""
        folder = self.out(chapter, name)
        if not folder.is_dir():
            return []
        found = []
        for f in folder.iterdir():
            if f.suffix == '.png' and not f.stem.endswith('.small'):
                small = f.with_name(f.stem + '.small.png')
                found.append(dict(id=f.stem, src=self.src(f), small=self.src(small) if small.exists() else self.src(f)))
        return sorted(found, key=lambda v: v['id'], reverse=True)

    def version_info(self, chapter, name, version):
        path = self.out(chapter, name) / f'{version}.json'
        return json.loads(path.read_text('utf-8')) if path.is_file() else {}

    def next_number(self, chapter, name):
        folder = self.out(chapter, name)
        taken = [int(m.group(1)) for f in folder.iterdir() if (m := re.match(r'(\d+)-', f.name))] if folder.is_dir() else []
        return max(taken, default=0) + 1

    def src(self, path):
        return '/img/' + path.relative_to(self.root).as_posix()

    def favourite_path(self, chapter, name):
        card = self.card(chapter, name)
        fav = card.get('Favourite', '')
        path = self.out(chapter, name) / f'{fav}.png' if fav else None
        return path if path and path.is_file() else None

    def picture(self, ref):
        """The file that a reference points at, or None."""
        kind, _, rest = ref.partition('/')
        if kind == 'kit' and KIT_NAME.match(rest):
            for ext in PICTURES:
                if (p := self.base / 'refs' / (rest + ext)).is_file():
                    return p
        elif kind == 'design':
            base = (self.root / 'decisions' / 'reference').resolve()
            p = (base / rest).resolve()
            if p.is_relative_to(base) and p.suffix.lower() in PICTURES and p.is_file():
                return p
        elif kind in ('panel', 'layout') and '/' in rest:
            chapter, name = rest.split('/', 1)
            if chapter in self.chapters() and NAME.match(name):
                return self.favourite_path(chapter, name)
        return None

    # The prompt

    def previous(self, chapter, name, order=None):
        order = order or self.order(chapter)
        flat = [i for s in order['scenes'] for i in s['items'] if i != BREAK]
        at = flat.index(name) if name in flat else -1
        return flat[at - 1] if at > 0 else None

    def template(self, chapter, name, card=None, order=None):
        """The prompt before cast entries and pictures are filled in."""
        card = card or self.card(chapter, name)
        if card.get('Prompt'):
            return card['Prompt']
        like, fields = like_of(card), dict(card)
        before = self.previous(chapter, name, order)
        if 'scene' in like and before:
            prev = self.card(chapter, before)
            for key in ('Place', 'Light'):
                fields[key] = prev.get(key, '')
        parts = ['{Style}'] + [fields.get(k, '') for k in TEXT]
        if before and 'picture' in like:
            parts.append('{Picture before}' + f'[panel/{chapter}/{before}]')
        if before and 'layout' in like:
            parts.append('{Layout before}' + f'[layout/{chapter}/{before}]')
        parts.append('{Ending}')
        return ' '.join(p.strip() for p in parts if p and p.strip())

    def build(self, chapter, name, card=None, order=None):
        """What would be sent to the model: dict(prompt, refs=[ref ids, in the order of <ref_image_N>], problems)."""
        card = card or self.card(chapter, name)
        order = order or self.order(chapter)
        text = self.template(chapter, name, card, order)
        cast, refs, seen, problems, depth = self.cast(), [], set(), [], []
        extra = [r for r in re.split(r'[,\s]+', card.get('References', '')) if r]

        def number(ref):
            if ref not in refs:
                refs.append(ref)
                if not self.picture(ref):
                    problems.append(f'No picture for [{ref}].')
            return f'<ref_image_{refs.index(ref)}>'

        def fill(m):
            token, bound, ref = m.group(1), m.group(3), m.group(4)
            if ref:
                return number(ref)
            entry = cast.get(token.strip())
            if entry is None:
                problems.append(f'Nothing in cast.md is called {{{token}}}.')
                return m.group(0)
            first = token not in seen
            seen.add(token)
            words = entry.get('Description', '') if first else entry.get('Short') or entry.get('Description', '')
            picture = bound or entry.get('Picture', '')
            if '{ref' in words:
                if picture:
                    r = number(picture)
                    words = words.replace('{ref_image}', r).replace('{ref}', f' from {r}')
                else:
                    words = words.replace('{ref_image}', '').replace('{ref}', '')
            depth.append(token)
            words = TOKEN.sub(fill, words) if len(depth) < 5 else words     # a description may name other entries
            depth.pop()
            return words

        prompt = TOKEN.sub(fill, text)
        for ref in extra:
            number(ref)
        prompt = re.sub(r'\s+', ' ', prompt).strip()
        prompt = re.sub(r'(^|[.!?] )([a-z])', lambda m: m.group(1) + m.group(2).upper(), prompt)
        model = card.get('Model') or 'flux3'
        limit = MODELS.get(model)
        if limit is None:
            problems.append(f'The desk doesn\'t know the model "{model}".')
        elif len(refs) > limit:
            problems.append(f'{model} takes {limit} reference pictures at most, and this has {len(refs)}.'
                            + (' The ones after that are left out.' if limit else ' They are left out.'))
        return dict(prompt=prompt, refs=refs, problems=problems, model=model, size=size_of(card),
                    layout=[r.startswith('layout/') for r in refs])

    # Changing things

    def save_card(self, chapter, name, fields):
        card = self.card(chapter, name)
        if card.get('missing'):
            raise Problem(f'There is no panel {name}.')
        for key in FIELDS:
            if key in fields and key != 'Favourite':
                card[key] = one_line(fields[key])
        if 'Dialogue' in fields:
            card['Dialogue'] = [one_line(d) for d in fields['Dialogue'] if one_line(d)]
        write(self.card_path(chapter, name), write_card(name, card))
        return card

    def set_favourite(self, chapter, name, version):
        card = self.card(chapter, name)
        if version and not (self.out(chapter, name) / f'{version}.png').is_file():
            raise Problem(f'There is no picture {version} for {name}.')
        card['Favourite'] = version or ''
        write(self.card_path(chapter, name), write_card(name, card))

    def _find(self, order, name):
        for s, scene in enumerate(order['scenes']):
            if name in scene['items']:
                return s, scene['items'].index(name)
        raise Problem(f'{name} isn\'t in ORDER.md.')

    def insert(self, chapter, name, scene, at):
        """A new empty card, at position `at` in scene number `scene`."""
        order = self.order(chapter)
        if self.card_path(chapter, name).exists() or any(name in s['items'] for s in order['scenes']):
            raise Problem(f'There is already a panel called {name} in this chapter.')
        items = order['scenes'][scene]['items']
        items.insert(max(0, min(at, len(items))), name)
        write(self.card_path(chapter, name), write_card(name, dict(Model='flux3', Size='1472 x 832', **{'Like the one before': 'none'})))
        self.save_order(chapter, order)

    def remove(self, chapter, name):
        order = self.order(chapter)
        s, i = self._find(order, name)
        del order['scenes'][s]['items'][i]
        self.save_order(chapter, order)
        path = self.card_path(chapter, name)
        if path.exists():
            path.unlink()

    def move(self, chapter, name, by):
        """One step up (-1) or down (1). A page break counts as a step, and the end of a scene takes it into the next."""
        order = self.order(chapter)
        s, i = self._find(order, name)
        items = order['scenes'][s]['items']
        j = i + by
        if 0 <= j < len(items):
            items[i], items[j] = items[j], items[i]
        elif 0 <= s + by < len(order['scenes']):
            del items[i]
            other = order['scenes'][s + by]['items']
            other.insert(len(other) if by < 0 else 0, name)
        else:
            return
        self.save_order(chapter, order)

    def page_break(self, chapter, scene, at, on):
        """Put a page break at position `at` in the scene, or take the one there away."""
        order = self.order(chapter)
        items = order['scenes'][scene]['items']
        if on and not (at < len(items) and items[at] == BREAK) and not (at > 0 and items[at - 1] == BREAK):
            items.insert(at, BREAK)
        elif not on and at < len(items) and items[at] == BREAK:
            del items[at]
        else:
            return
        self.save_order(chapter, order)

    # Everything the tab needs

    def state(self):
        chapters = []
        for chapter in self.chapters():
            order = self.order(chapter)
            nums = numbers(order)
            cards = {}
            for name in nums:
                card = self.card(chapter, name)
                built = self.build(chapter, name, card, order)
                cards[name] = dict(card=card, number=f'{nums[name][0]}.{nums[name][1]}', page=nums[name][0],
                                   template=self.template(chapter, name, card, order), built=built,
                                   refs=[dict(id=r, src=self.src(p) if (p := self.picture(r)) else None) for r in built['refs']],
                                   versions=self.versions(chapter, name), before=self.previous(chapter, name, order))
            chapters.append(dict(id=chapter, title=order['title'], scenes=order['scenes'], cards=cards))
        kit = [dict(id=k, src=self.src(self.picture('kit/' + k))) for k in self.kit()]
        return dict(chapters=chapters, cast=sorted(n for n in self.cast() if n not in FIXED), kit=kit,
                    models=list(MODELS), uncommitted=self.uncommitted())

    # Git

    def _git(self, *args):
        done = subprocess.run(['git', *args], cwd=self.root, capture_output=True, text=True, encoding='utf-8')
        if done.returncode:
            raise Problem('Git said: ' + (done.stderr or done.stdout).strip())
        return done.stdout

    def uncommitted(self):
        if not self.base.is_dir():
            return []
        lines = self._git('status', '--porcelain', '--untracked-files=all', '--', COMIC).splitlines()
        return [(line[:2].strip(), line[3:].strip().strip('"')) for line in lines]

    def commit_message(self, changes):
        parts = []
        for code, path in changes:
            p = path.split('/')
            if p[-1] == 'ORDER.md':
                parts.append(f'ORDER ({p[-2]})')
            elif p[-1] == 'cast.md':
                parts.append('cast')
            elif len(p) >= 4 and p[-2] == 'panels':
                name = p[-1].removesuffix('.md')
                parts.append(name + {'??': ' (new)', 'A': ' (new)', 'D': ' (removed)'}.get(code, ''))
            else:
                parts.append('/'.join(p[1:]))
        return 'Panels: ' + ', '.join(parts)

    def commit(self):
        """Commits comic/ and nothing else, whatever other agents have changed or staged."""
        changes = self.uncommitted()
        if not changes:
            raise Problem('The panels are already committed.')
        self._git('add', '-A', '--', COMIC)
        self._git('commit', '-m', self.commit_message(changes), '--', COMIC)
