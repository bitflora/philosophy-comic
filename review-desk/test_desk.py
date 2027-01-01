"""python -m unittest discover review-desk"""
import json
import subprocess
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path

import desk
from ideas import Ideas, covered
from records import Problem, Records

OPEN = '''# Decision points
| # | Question | File name | Pictures? | Status |
|---|---|---|---|---|
| **P1** | "Who?" | `P1-look.md` | yes | initial |
| **P2** | "What dog?" | `P2-dog.md` | yes | review |
'''
DECIDED = '''# Decided
| # | Decision |
|---|---|
| **D7. The dog** | "A dog." |

## The decision points
| # | Point | Decision | Date |
|---|---|---|---|

## Later
| D41 | Tools |
- The next number (D42 is next).
'''
ANN = '''# P2
AUTHOR: "More dogs."

## Part A
### Ann-P2-1: rex
**Name:** Rex.

**In one sentence:** a *big* dog <script>alert(1)</script>.

![Ann-P2-1](images/P2-1.jpg)
Model: some model.

AUTHOR: "Good dog."

### Nearly included
A cat.

### Ann-P2-2, 3 and 4: Three pups
Small.

## My favourite
**Ann-P2-1, Rex.** He's big.
'''
BOB = '''# P2
| Tag | On the sheet | The look |
|---|---|---|
| Bob-P2-1 | 1 Spot | Has spots |
| Bob-P2-2 | 2 Dash | Is fast |

Both are good.
'''
BOB_REVIEW = '''# P2
**By:** Bob. **Review Brainstorming.**

## What the author has said
AUTHOR: "Smaller."

I take: small.

## Comments on the others
| Item | What works | What doesn't |
|---|---|---|
| Ann-P2-1 | Big | Loud |
| Ann-P2-2/3 | Small | |
| Ann | No cats | |

## My new attempt: Bob-P2-R1, the new dog
A new dog.

## Second attempt, at the author's request: Bob-P2-R2 — Wrestler dog
A masked dog.

## What I've dropped
Spot, who *bites*.
'''
ANN_REFINED = '''# P2
## Ann-P2-F1: Rex with spots
**Built from:** Ann-P2-1 and Bob-P2-1.
'''


class Base(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for name, text in {
            'decisions/OPEN.md': OPEN, 'decisions/DECIDED.md': DECIDED, 'secret.md': 'secret',
            'brainstorm/Ann/initial/P2-dog.md': ANN, 'brainstorm/Ann/initial/images/P2-1.jpg': 'x',
            'brainstorm/Ann/refinement/P2-dog.md': ANN_REFINED,
            'brainstorm/Bob/initial/P2-dog.md': BOB, 'brainstorm/Bob/review/P2-dog.md': BOB_REVIEW,
        }.items():
            self.put(name, text)
        self.git('init', '-q')
        self.git('config', 'user.email', 'test@example.com')
        self.git('config', 'user.name', 'Test')
        self.git('add', '.')
        self.git('commit', '-qm', 'start')
        self.records = Records(self.root)

    def put(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, 'utf-8')

    def get(self, name):
        return (self.root / name).read_text('utf-8')

    def git(self, *args):
        return subprocess.run(['git', *args], cwd=self.root, check=True, capture_output=True, text=True).stdout

    def decide(self, point, picks=(), words='', closes=True, **more):
        return self.records.decide(point, list(picks), words, closes, Ideas(self.root), **more)


class TestIdeas(Base):
    def setUp(self):
        super().setUp()
        self.ideas = Ideas(self.root)

    def test_finds_every_layout_newest_stage_first(self):
        self.assertEqual([i['tag'] for i in self.ideas.for_point('P2')], [
            'Ann-P2-F1', 'Bob-P2-R1', 'Bob-P2-R2', 'Ann-P2-1', 'Ann-P2-2', 'Ann-P2-3', 'Ann-P2-4', 'Bob-P2-1', 'Bob-P2-2'])

    def test_one_idea(self):
        rex = self.ideas.items['Ann-P2-1']
        self.assertEqual(rex['name'], 'Rex')
        self.assertEqual(rex['summary'], 'A big dog <script>alert(1)</script>.')     # set as text by the page
        self.assertNotIn('<script>', rex['html'])
        self.assertIn('A cat.', rex['html'])
        self.assertEqual(rex['images'], [dict(src='/img/brainstorm/Ann/initial/images/P2-1.jpg', alt='Ann-P2-1')])
        self.assertEqual(rex['author'], ['"Good dog."'])
        self.assertIn("He's big", rex['favourite'])
        self.assertEqual([(r['by'], [s['html'] for s in r['said']]) for r in rex['reviews']], [('Bob', ['Big', 'Loud'])])

    def test_table_rows(self):
        spot = self.ideas.items['Bob-P2-1']
        self.assertEqual((spot['name'], spot['summary']), ('Spot', 'Has spots'))
        self.assertIn('Both are good.', spot['html'])

    def test_name_after_a_comma(self):
        self.assertEqual(self.ideas.items['Bob-P2-R1']['name'], 'The new dog')

    def test_words_before_the_tag(self):
        self.assertEqual(self.ideas.items['Bob-P2-R2']['name'], 'Wrestler dog')
        self.assertNotIn('masked', self.ideas.items['Bob-P2-R1']['html'])

    def test_comment_on_the_whole_point(self):
        self.assertEqual([c['text'] for c in self.ideas.comments], ['"More dogs."', '"Smaller."'])

    def test_a_point_that_was_split(self):
        self.put('decisions/OPEN.md', OPEN + '| **P3** | "What cat?" | `P3-cat.md` | yes | review |\n')
        self.put('review-desk/moved.json', json.dumps({'P3': {'ideas': ['Ann-P2-1'], 'comments': ['More dogs.']}}))
        ideas = Ideas(self.root)
        self.assertEqual([i['tag'] for i in ideas.for_point('P3')], ['Ann-P2-1'])
        self.assertNotIn('Ann-P2-1', [i['tag'] for i in ideas.for_point('P2')])
        self.assertEqual([(c['point'], c['text']) for c in ideas.comments], [('P3', '"More dogs."'), ('P2', '"Smaller."')])
        self.assertEqual(ideas.warnings, self.ideas.warnings)

    def test_what_no_idea_shows(self):
        rest = self.ideas.rest['brainstorm/Bob/review/P2-dog.md']
        self.assertEqual([part['name'] for part in rest],
                         ['What the author has said', 'Comments on the others', "What I've dropped"])
        self.assertEqual(rest[0]['html'], '<p>I take: small.</p>')        # his own words are shown on the point
        self.assertIn('No cats', rest[1]['html'])
        self.assertNotIn('Loud', rest[1]['html'])                         # that one is under Ann-P2-1
        self.assertIn('<em>bites</em>', rest[2]['html'])
        self.assertNotIn('brainstorm/Ann/initial/P2-dog.md', self.ideas.rest)
        self.assertNotIn('brainstorm/Bob/initial/P2-dog.md', self.ideas.rest)

    def test_comment_on_several_ideas(self):
        for tag, shared in (('Ann-P2-1', None), ('Ann-P2-2', 'Ann-P2-2/3'), ('Ann-P2-3', 'Ann-P2-2/3')):
            self.assertEqual([r['shared'] for r in self.ideas.items[tag]['reviews']], [shared])
        self.assertEqual(self.ideas.items['Ann-P2-4']['reviews'], [])
        for text, numbers in {
            'A-P1-2': '2', 'A-P1-2 to 5': '2 3 4 5', 'A-P1-2 to P1-4': '2 3 4', 'A-P1-2` to `P1-4`': '2 3 4',
            'A-P1-2, 3 and 5': '2 3 5', 'A-P1-6 / P1-12 Nobody': '6 12', 'A-P1-1 Dandy / P1-3 Eagle': '1 3',
            'A-P1-R1 and R2': 'R1 R2', 'A-P1-1, the wrong number': '1', 'A-P1-1 Rex and 3 pups': '1',
        }.items():
            self.assertEqual(sorted(covered(text)), sorted(f'A-P1-{n}' for n in numbers.split()), text)

    def test_warnings(self):
        self.assertEqual([w for w in self.ideas.warnings if 'has no name' not in w[1]], [])
        self.put('brainstorm/Bob/refinement/P1-look.md', '# P1\n## A look\nNo tag here.\n')
        self.put('brainstorm/Bob/refinement/P2-dog.md', '## Bob-P2-1: Again\n![x](images/none.jpg)\n')
        text = '\n'.join(w for _, w in Ideas(self.root).warnings)
        self.assertIn('no ideas found', text)
        self.assertIn('Bob-P2-1 is already used', text)


class TestRecords(Base):
    def test_votes(self):
        self.records.vote('Ann-P2-1', 'up', 'Yes.\n\nBut smaller.')
        self.records.vote('Ann-P2-1', comment='Yes.')
        self.assertEqual(self.records.votes()['Ann-P2-1']['vote'], 'up')
        self.records.vote('Bob-P2-1', 'down')
        self.records.vote('P2', comment='All too tame.')
        self.records.write_summary(Ideas(self.root))
        text = self.get('votes/VOTES.md')
        p2 = text[text.index('## P2'):]
        order = [p2.index(t) for t in ('All too tame.', 'More dogs.', '### Upvoted', 'Ann-P2-1]', '> Yes.', 'Good dog.',
                                       '### Downvoted', 'Bob-P2-1]', '**Nothing said yet** on 7 of 9')]
        self.assertEqual(order, sorted(order))
        self.records.vote('Bob-P2-1', 'none')
        self.assertNotIn('Bob-P2-1', self.records.votes())
        with self.assertRaises(Problem):
            self.records.vote('Bob-P2-1', 'maybe')

    def test_decide_again_and_reopen(self):
        self.assertEqual(self.decide('P2', ['Ann-P2-1'], 'x', dry=True)['number'], 'D42')
        self.assertEqual(self.get('decisions/DECIDED.md'), DECIDED)
        self.decide('P2', words='She is | brown.\nAnd "loud".', closes=False)
        self.assertEqual(self.records.point('P2')['stage'], 'review')
        self.decide('P2', ['Ann-P2-1', 'Bob-P2-1'], 'With spots.')
        self.assertEqual(self.records.point('P2')['stage'], 'decided (D43)')
        self.decide('P2', ['Bob-P2-2'])
        said = self.records.decisions()
        self.assertEqual([(d['number'], d['part'], d['stands']) for d in said],
                         [('D42', True, True), ('D43', False, False), ('D44', False, True)])
        self.assertIn('She is | brown. And "loud".', said[0]['html'])
        text = self.get('decisions/DECIDED.md')
        self.assertIn('| **Replaced by D44.** Chosen: `Ann-P2-1` (Rex) + `Bob-P2-1` (Spot). "With spots." |', text)
        self.assertIn('(D45 is next)', text)
        self.records.set_stage('P2', 'refinement')
        self.assertEqual([d['stands'] for d in self.records.decisions()], [True, False, False])
        self.assertEqual(self.records.point('P2')['stage'], 'refinement')
        self.assertEqual(self.records.point('P1')['stage'], 'initial')
        self.assertTrue(self.get('decisions/DECIDED.md').startswith(DECIDED.split('|---|---|---|---|')[0]))

    def test_refuses_nonsense(self):
        for args in (('P9', [], 'x'), ('P2', ['No-P2-1'], 'x'), ('P2', [], ' ')):
            with self.assertRaises(Problem):
                self.decide(*args)
        with self.assertRaises(Problem):
            self.records.set_stage('P2', 'decided (D99)')
        self.assertEqual(self.get('decisions/DECIDED.md'), DECIDED)

    def test_commits_only_its_own_files(self):
        self.put('brainstorm/Bob/initial/P2-dog.md', BOB + 'half done')
        self.put('brainstorm/Ann/new.md', 'staged by Ann')
        self.git('add', 'brainstorm/Ann/new.md')
        self.records.vote('Ann-P2-1', 'up')
        self.records.commit()
        self.assertEqual(self.git('show', '--name-only', '--format=').split(), ['votes/votes.json'])
        self.assertIn('A  brainstorm/Ann/new.md', self.git('status', '--porcelain'))
        self.assertEqual(self.records.uncommitted(), [])


class TestServer(Base):
    def setUp(self):
        super().setUp()
        handler = type('Handler', (desk.Handler,), dict(records=self.records))
        self.server = desk.Server(('127.0.0.1', 0), handler)
        self.address = f'http://127.0.0.1:{self.server.server_address[1]}'
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)

    def ask(self, path, data=None, **headers):
        headers = {'Content-Type': 'application/json', **{k.replace('_', '-'): v for k, v in headers.items()}}
        request = urllib.request.Request(self.address + path, data and json.dumps(data).encode(), headers)
        try:
            with urllib.request.urlopen(request) as answer:
                return answer.status, answer.read()
        except urllib.error.HTTPError as e:
            with e:
                return e.code, e.read()

    def test_votes_and_state(self):
        self.assertEqual(self.ask('/api/vote', dict(key='Ann-P2-1', vote='up'))[0], 200)
        state = json.loads(self.ask('/api/state')[1])
        self.assertEqual(state['votes']['Ann-P2-1']['vote'], 'up')
        self.assertEqual(self.ask('/api/vote', dict(key='Nobody-P2-1', vote='up'))[0], 400)

    def test_final_designs(self):
        self.assertEqual(json.loads(self.ask('/api/state')[1])['designs'], [])
        folder = 'decisions/reference/rex/'
        self.put(folder + 'README.md', '# Rex: final design\n\n**Final.** See [the sheet](../../../brainstorm/Ann/initial/images/P2-1.jpg).\n\n'
                 '| View | File |\n|---|---|\n| Side, his right | [side.jpg](side.jpg) |\n| Back | [back.jpg](back.jpg) |\n'
                 '| Lost | [lost.jpg](lost.jpg) |\n\n## Written spec\n| Part | Look |\n|---|---|\n| Ears | Long |\n')
        for name in ('back', 'side', 'pose-running'):
            self.put(f'{folder}{name}.jpg', 'x')
        self.put('decisions/reference/empty/README.md', '# Nothing yet')
        [rex] = json.loads(self.ask('/api/state')[1])['designs']
        self.assertEqual((rex['name'], rex['title']), ('Rex', 'Rex: final design'))
        self.assertEqual([i['name'] for i in rex['images']], ['Side, his right', 'Back', 'Pose running'])
        self.assertIn('href="/img/brainstorm/Ann/initial/images/P2-1.jpg"', rex['html'])
        self.assertNotIn('<table', rex['html'])
        self.assertIn('Ears', rex['spec'])
        self.assertEqual(self.ask(rex['images'][0]['src'])[0], 200)

    def test_other_sites_cannot_use_it(self):
        vote = dict(key='Ann-P2-1', vote='up')
        self.assertEqual(self.ask('/api/vote', vote, Origin='https://example.com')[0], 403)
        self.assertEqual(self.ask('/api/vote', vote, Content_Type='text/plain')[0], 403)
        self.assertEqual(self.ask('/api/state', Host='example.com')[0], 403)
        port = self.server.server_address[1]
        self.assertEqual(self.ask('/api/state', Host=f'192.168.7.7:{port}')[0], 403)      # not the address it came in on
        self.assertEqual(self.records.votes(), {})

    def test_from_another_device(self):
        there = desk.network_address()
        if not there:
            self.skipTest('no network')
        server = desk.Server((there, 0), self.server.RequestHandlerClass)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        self.address = f'http://{there}:{server.server_address[1]}'
        vote = dict(key='Ann-P2-1', vote='up')
        self.assertEqual(self.ask('/api/vote', vote, Origin='https://example.com')[0], 403)
        self.assertEqual(self.ask('/api/vote', vote, Origin=self.address)[0], 200)

    def test_serves_only_what_it_should(self):
        self.assertEqual(self.ask('/img/brainstorm/Ann/initial/images/P2-1.jpg')[0], 200)
        self.assertEqual(self.ask('/doc/brainstorm/Ann/initial/P2-dog.md')[0], 200)
        for path in ('/doc/secret.md', '/doc/brainstorm/../secret.md', '/doc/brainstorm/%2e%2e/secret.md', '/img/.git/config'):
            self.assertEqual(self.ask(path)[0], 404, path)


if __name__ == '__main__':
    unittest.main()


CAST = '''# The cast

## Style
Text: Ink and watercolour.

## Ending
Text: No text, no border.

## Picture before
Text: Keep the look of {ref_image}, the panel before.

## Layout before
Text: The staging is that of the grey sketch in {ref_image}.

## Jar clearing
Picture: kit/jar
Description: The place is exactly the one in {ref_image}: a clearing.
Short: the clearing

## Seeker: side
Description: the young man{ref} (white coat, his {staff})
Short: the young man

## staff
Description: plain knotty staff
Short: staff
'''
ORDER_MD = '''# Chapter 1

## Out of the cave
- cave-mouth
- boot-up
---
- his-eyes

## The gate
- gate
'''


class TestPanels(Base):
    def setUp(self):
        super().setUp()
        from panels import Comic
        self.put('comic/cast.md', CAST)
        self.put('comic/ch01/ORDER.md', ORDER_MD)
        self.put('comic/refs/jar.png', 'x')
        self.put('comic/refs/boot-up.png', 'x')
        self.put('.gitignore', 'comic/refs/\ncomic/*/out/\n')
        self.comic = Comic(self.root)
        for name in ('cave-mouth', 'boot-up', 'his-eyes', 'gate'):
            self.put(f'comic/ch01/panels/{name}.md', f'# {name}\nModel: flux3\nSize: 1472 x 832\nLight: Noon.\n'
                     'Body: {Seeker: side}[kit/boot-up] climbs. Then {Seeker: side} waits.\nDialogue:\n- Seeker: Hello.\n')
        self.git('add', '.')
        self.git('commit', '-qm', 'comic')

    def test_order_and_numbers(self):
        from panels import numbers, read_order, write_order
        order = read_order(ORDER_MD)
        self.assertEqual(write_order(order), ORDER_MD)
        self.assertEqual({k: v[:2] for k, v in numbers(order).items()},
                         {'cave-mouth': (0, 1), 'boot-up': (0, 2), 'his-eyes': (1, 1), 'gate': (1, 2)})

    def test_card_round_trip(self):
        from panels import read_card, write_card
        card = self.comic.card('ch01', 'gate')
        self.assertEqual(card['Dialogue'], ['Seeker: Hello.'])
        self.assertEqual(read_card(write_card('gate', card))['Light'], 'Noon.')
        self.assertNotIn('Prompt:', write_card('gate', card))

    def test_build(self):
        built = self.comic.build('ch01', 'boot-up')
        self.assertEqual(built['refs'], ['kit/boot-up'])
        self.assertEqual(built['prompt'], 'Ink and watercolour. Noon. The young man from <ref_image_0> (white coat, his plain knotty staff) climbs. '
                                          'Then the young man waits. No text, no border.')
        self.assertEqual(built['problems'], [])

    def test_like_the_one_before(self):
        self.comic.save_card('ch01', 'cave-mouth', {'Place': '{Jar clearing}', 'Light': 'Dusk.'})
        self.comic.save_card('ch01', 'boot-up', {'Like the one before': 'scene layout', 'Light': 'Noon.'})
        built = self.comic.build('ch01', 'boot-up')
        self.assertTrue(built['prompt'].startswith('Ink and watercolour. Dusk. The place is exactly the one in <ref_image_0>: a clearing.'))
        self.assertEqual(built['refs'], ['kit/jar', 'kit/boot-up', 'layout/ch01/cave-mouth'])
        self.assertEqual(built['layout'], [False, False, True])
        self.assertIn('No picture for [layout/ch01/cave-mouth].', built['problems'])
        self.comic.save_card('ch01', 'boot-up', {'Prompt': 'Just {staff} [kit/jar].'})
        self.assertEqual(self.comic.build('ch01', 'boot-up')['prompt'], 'Just plain knotty staff <ref_image_0>.')

    def test_rearranging(self):
        self.comic.move('ch01', 'boot-up', 1)          # past the page break
        self.comic.move('ch01', 'gate', -1)            # into the scene before
        self.comic.insert('ch01', 'new-one', 1, 0)
        self.comic.remove('ch01', 'cave-mouth')
        self.comic.page_break('ch01', 0, 0, False)
        self.comic.page_break('ch01', 0, 1, True)
        order = self.comic.order('ch01')
        self.assertEqual([s['items'] for s in order['scenes']], [['boot-up', '---', 'his-eyes', 'gate'], ['new-one']])
        self.assertFalse((self.root / 'comic/ch01/panels/cave-mouth.md').exists())
        with self.assertRaises(Problem):
            self.comic.insert('ch01', 'gate', 0, 0)
        with self.assertRaises(Problem):
            self.comic.insert('ch01', '../evil', 0, 0)

    def test_favourite_and_commit(self):
        out = self.root / 'comic/ch01/out/gate'
        out.mkdir(parents=True)
        (out / '001-flux3-s5.png').write_text('x')
        (out / '001-flux3-s5.small.png').write_text('x')
        self.assertEqual([v['id'] for v in self.comic.versions('ch01', 'gate')], ['001-flux3-s5'])
        self.comic.set_favourite('ch01', 'gate', '001-flux3-s5')
        self.comic.insert('ch01', 'new-one', 1, 1)
        self.comic.remove('ch01', 'his-eyes')
        self.put('votes/votes.json', '{}')
        self.comic.commit()
        message = self.git('log', '-1', '--format=%s')
        self.assertTrue(message.startswith('Panels: '))
        for part in ('gate', 'new-one (new)', 'his-eyes (removed)', 'ORDER (ch01)'):
            self.assertIn(part, message)
        self.assertTrue(all(f.startswith('comic/') for f in self.git('show', '--name-only', '--format=').split()))
        self.assertIn('votes', self.git('status', '--porcelain'))
        self.assertEqual(self.comic.picture('panel/ch01/gate'), out / '001-flux3-s5.png')
        self.assertIsNone(self.comic.picture('design/../../secret.md'))
