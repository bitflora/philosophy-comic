"""What the author has said: his votes, the stage of each decision point, and his decisions.

votes/votes.json        the votes and comments. The source
votes/VOTES.md          the same for reading, rebuilt from it
decisions/OPEN.md       the points and their stages
decisions/DECIDED.md    the decisions
"""
import datetime
import json
import os
import re
import subprocess
from pathlib import Path

import md

OPEN = 'decisions/OPEN.md'
DECIDED = 'decisions/DECIDED.md'
VOTES = 'votes/votes.json'
SUMMARY = 'votes/VOTES.md'
FILES = (OPEN, DECIDED, VOTES, SUMMARY)
STAGES = ('initial', 'review', 'refinement', 'waiting for the author')
TABLE_HEADING = '## The decision points'
WITHDRAWN = re.compile(r'\*\*(?:Replaced by D\d+|Reopened)')


class Problem(Exception):
    """Something to tell the author in plain words."""


def write(path, text):
    """All or nothing, so that an agent never reads half a file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_text('utf-8') == text:
        return
    temp = path.with_name(path.name + '.tmp')
    temp.write_text(text, 'utf-8', newline='\n')
    os.replace(temp, path)


def cell(text):
    return re.sub(r'\s+', ' ', text).strip().replace('|', '\\|')


class Records:
    def __init__(self, root):
        self.root = Path(root)

    def _text(self, file):
        return (self.root / file).read_text('utf-8')

    # The decision points

    def points(self):
        out = []
        for line in self._text(OPEN).splitlines():
            if m := re.match(r'\|\s*\*\*(P\d+)\*\*\s*\|', line):
                row = md.cells(line)
                file = row[2].strip('`')
                short = re.sub(r'^P\d+-|\.md$', '', file).replace('-', ' ')
                out.append(dict(id=m.group(1), question=row[1].strip('"“”'), file=file,
                                short=short[:1].upper() + short[1:], stage=row[-1]))
        return out

    def point(self, point):
        for p in self.points():
            if p['id'] == point:
                return p
        raise Problem(f'There is no decision point {point} in {OPEN}.')

    def _write_stage(self, point, stage):
        lines = self._text(OPEN).split('\n')
        for i, line in enumerate(lines):
            if re.match(rf'\|\s*\*\*{point}\*\*\s*\|', line):
                lines[i] = re.sub(r'(?<!\\)\|[^|]*\|\s*$', lambda _: f'| {stage} |', line)
        write(self.root / OPEN, '\n'.join(lines))

    def set_stage(self, point, stage):
        if stage not in STAGES:
            raise Problem(f"'{stage}' isn't a stage. The stages are: {', '.join(STAGES)}.")
        if self.point(point)['stage'].startswith('decided'):
            text = self._withdraw(self._text(DECIDED), point, f'Reopened {datetime.date.today()}.')
            write(self.root / DECIDED, text)
        self._write_stage(point, stage)

    # Votes

    def votes(self):
        path = self.root / VOTES
        return json.loads(path.read_text('utf-8')) if path.exists() else {}

    def vote(self, key, vote=None, comment=None):
        """Sets the vote ('up', 'down' or 'none') or the comment on an idea, or a comment on a whole point.

        Whatever is left as None stays as it was.
        """
        if vote not in (None, 'up', 'down', 'none'):
            raise Problem(f"'{vote}' isn't a vote. Use up, down or none.")
        votes = self.votes()
        entry = votes.pop(key, {})
        entry = dict(vote=entry.get('vote') if vote is None else (None if vote == 'none' else vote),
                     comment=entry.get('comment', '') if comment is None else comment.strip(),
                     date=str(datetime.date.today()))
        if entry['vote'] or entry['comment']:
            votes[key] = entry
        ordered = dict(sorted(votes.items()))
        write(self.root / VOTES, json.dumps(ordered, ensure_ascii=False, indent=2) + '\n')
        return votes.get(key)

    def write_summary(self, ideas):
        """votes/VOTES.md: what an agent reads before Review or Refinement."""
        votes = self.votes()
        out = ["# The author's votes", '',
               '**Rebuilt by the [review desk](../review-desk/README.md). Changes made here by hand are lost.**',
               'Comments are his exact words. **No vote only means that he hasn\'t said.** It isn\'t a no.', '',
               "If you're doing part A of Initial Brainstorming, stop here: this page gives away the others' ideas."]

        def entry(idea):
            vote = votes.get(idea['tag'], {})
            link = f"[{idea['tag']}](../{idea['file']})"
            lines = [f"- **{link}**: {idea['name']}"]
            for said in ([vote['comment']] if vote.get('comment') else []) + idea['author']:
                lines += ['  > ' + line for line in said.splitlines() if line.strip()] + ['']
            return lines

        for p in self.points():
            mine = ideas.for_point(p['id'])
            out += ['', f"## {p['id']}: {p['question']}", f"**Stage:** {p['stage']}"]
            general = [votes[p['id']]['comment']] if p['id'] in votes else []
            general += [f"{c['text']} *(in {c['contributor']}'s file)*" for c in ideas.comments if c['point'] == p['id']]
            if general:
                out += ['', '### On the whole point']
                for said in general:
                    out += ['> ' + line for line in said.splitlines() if line.strip()] + ['']
            groups = {'Upvoted': [], 'Downvoted': [], 'Comments, but no vote': [], None: []}
            for idea in mine:
                vote = votes.get(idea['tag'], {})
                name = {'up': 'Upvoted', 'down': 'Downvoted'}.get(vote.get('vote'))
                if not name and (vote.get('comment') or idea['author']):
                    name = 'Comments, but no vote'
                groups[name].append(idea)
            for name, group in groups.items():
                if name and group:
                    out += ['', f'### {name}'] + [line for idea in group for line in entry(idea)]
            if groups[None]:
                out += ['', f"**Nothing said yet** on {len(groups[None])} of {len(mine)}: "
                        + ', '.join(i['tag'] for i in groups[None])]
        known = set(ideas.items) | {p['id'] for p in self.points()}
        lost = [key for key in votes if key not in known]
        if lost:
            out += ['', '## Votes on ideas that are gone', 'Their tags are no longer in any file: ' + ', '.join(lost)]
        text = re.sub(r'\n{3,}', '\n\n', '\n'.join(out)) + '\n'
        write(self.root / SUMMARY, text)

    # Decisions

    def next_number(self):
        return max(int(n) for n in re.findall(r'\bD(\d+)\b(?! is next)', self._text(DECIDED))) + 1

    def decisions(self):
        """The decisions made on points, oldest first."""
        out = []
        for line in self._text(DECIDED).splitlines():
            if m := re.match(r'\|\s*\*\*(D\d+)\*\*\s*\|\s*(P\d+)(, in part)?\s*\|', line):
                text = md.cells(line)[2]
                out.append(dict(number=m.group(1), point=m.group(2), part=bool(m.group(3)),
                                html=md.inline(text, 'decisions'), stands=not WITHDRAWN.search(text)))
        return out

    def _withdraw(self, text, point, note):
        """Marks the standing decision that closed a point. Decisions on part of a point stay."""
        lines = text.split('\n')
        for i, line in enumerate(lines):
            if re.match(rf'\|\s*\*\*D\d+\*\*\s*\|\s*{point}\s*\|', line) and not WITHDRAWN.search(line):
                row = re.split(r'(?<!\\)\|', line)
                row[3] = f' **{note}** {row[3].strip()} '
                lines[i] = '|'.join(row)
        return '\n'.join(lines)

    def decide(self, point, picks, words, closes, ideas, dry=False):
        """Writes a decision down with the next number. With `dry`, only says what it would write."""
        self.point(point)
        for tag in picks:
            if tag not in ideas.items:
                raise Problem(f'There is no idea {tag}.')
        chosen = ' + '.join(f"`{t}` ({cell(ideas.items[t]['name'])})" for t in picks)
        said = f'"{cell(words)}"' if words.strip() else ''
        if not chosen and not said:
            raise Problem('Choose an idea, or write what you decide.')
        number = f'D{self.next_number()}'
        body = '. '.join(filter(None, (f'Chosen: {chosen}' if chosen else '', said)))
        row = f"| **{number}** | {point}{'' if closes else ', in part'} | {body} | {datetime.date.today()} |"
        if dry:
            return dict(number=number, html=md.inline(body, 'decisions'))

        text = self._text(DECIDED)
        if closes:
            text = self._withdraw(text, point, f'Replaced by {number}.')
        lines = text.split('\n')
        try:
            at = lines.index(TABLE_HEADING)
            at = next(i for i in range(at, len(lines)) if lines[i].startswith('|'))
        except (ValueError, StopIteration):
            raise Problem(f'{DECIDED} has no table under "{TABLE_HEADING}", so there is nowhere to write this.')
        while at < len(lines) and lines[at].startswith('|'):
            at += 1
        lines.insert(at, row)
        text = re.sub(r'D\d+ is next', f'D{int(number[1:]) + 1} is next', '\n'.join(lines))
        write(self.root / DECIDED, text)
        if closes:
            self._write_stage(point, f'decided ({number})')
        return dict(number=number)

    # Git

    def _git(self, *args):
        done = subprocess.run(['git', *args], cwd=self.root, capture_output=True, text=True, encoding='utf-8')
        if done.returncode:
            raise Problem('Git said: ' + (done.stderr or done.stdout).strip())
        return done.stdout

    def uncommitted(self):
        changed = self._git('status', '--porcelain', '--untracked-files=all', '--', *FILES).splitlines()
        return [line[3:] for line in changed]

    def commit(self):
        """Commits these files and nothing else, whatever other agents have changed or staged."""
        files = self.uncommitted()
        if not files:
            raise Problem('Everything is already committed.')
        self._git('add', '--', *files)
        self._git('commit', '-m', "Record the author's votes and decisions from the review desk", '--', *files)
