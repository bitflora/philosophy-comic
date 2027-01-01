"""The review desk: one page where the author votes on every idea and makes the final decisions.

  python review-desk/desk.py                              open the desk in a browser
  python review-desk/desk.py --network                    the same, and let other devices on the network use it
  python review-desk/desk.py check [contributor]          are my ideas readable by the desk?
  python review-desk/desk.py vote TAG up|down|none ["his words"]
  python review-desk/desk.py stage P2 refinement
  python review-desk/desk.py decide P2 --pick TAG --words "his words" [--part]

Agents use vote, stage and decide only to write down what the author has just told them.
Needs Python 3.9 or later, and nothing else.
"""
import argparse
import html
import json
import mimetypes
import re
import socket
import sys
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit

import md
from designs import designs
from drawing import Drawer, running
from ideas import Ideas
from panels import Comic
from records import FILES, Problem, Records

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PAGE = {'/': 'index.html', '/app.js': 'app.js', '/panels.js': 'panels.js', '/style.css': 'style.css'}
LOCK = threading.Lock()


def state(records, ideas):
    points = records.points()
    for p in points:
        p['ideas'] = ideas.for_point(p['id'])
        p['comments'] = [c for c in ideas.comments if c['point'] == p['id']]
    return dict(points=points, designs=designs(records.root), rest=ideas.rest, votes=records.votes(), decisions=records.decisions(),
                next=f'D{records.next_number()}', uncommitted=records.uncommitted(),
                warnings=[f'{who}: {text}' for who, text in ideas.warnings])


def panels_state(comic, drawer):
    return dict(comic.state(), queue=drawer.status(), comfy=running())


def act_panels(comic, drawer, action, data):
    """One change on the Panels tab. Returns the whole tab again, except after saving a card, which returns only that card."""
    chapter = data.get('chapter')
    if action == 'save':
        comic.save_card(chapter, data['panel'], data['fields'])
        card = comic.card(chapter, data['panel'])
        built = comic.build(chapter, data['panel'], card)
        return dict(card=card, built=built, template=comic.template(chapter, data['panel'], card),
                    refs=[dict(id=r, src=comic.src(p) if (p := comic.picture(r)) else None) for r in built['refs']],
                    uncommitted=comic.uncommitted())
    if action == 'draw':
        drawer.add(chapter, data['panel'], bool(data.get('same_seed')))
        return dict(queue=drawer.status())
    if action == 'favourite':
        comic.set_favourite(chapter, data['panel'], data.get('version'))
    elif action == 'insert':
        comic.insert(chapter, data['panel'], int(data['scene']), int(data['at']))
    elif action == 'remove':
        comic.remove(chapter, data['panel'])
    elif action == 'move':
        comic.move(chapter, data['panel'], -1 if data['by'] < 0 else 1)
    elif action == 'break':
        comic.page_break(chapter, int(data['scene']), int(data['at']), bool(data['on']))
    elif action == 'commit':
        comic.commit()
    else:
        raise Problem(f'Unknown action: {action}')
    return panels_state(comic, drawer)


def act(records, action, data):
    """One change from the page. Returns what the page needs to know afterwards."""
    ideas = Ideas(records.root)
    if action == 'vote':
        key = data['key']
        if key not in ideas.items:
            records.point(key)
        records.vote(key, data.get('vote'), data.get('comment'))
        records.write_summary(ideas)
        return dict(vote=records.votes().get(key), uncommitted=records.uncommitted())
    if action == 'preview':
        return records.decide(data['point'], data['picks'], data['words'], data['closes'], ideas, dry=True)
    if action == 'decide':
        records.decide(data['point'], data['picks'], data['words'], data['closes'], ideas)
    elif action == 'stage':
        records.set_stage(data['point'], data['stage'])
    elif action == 'commit':
        records.commit()
    else:
        raise Problem(f'Unknown action: {action}')
    records.write_summary(ideas)
    return state(records, ideas)


class Handler(BaseHTTPRequestHandler):
    records = Records(ROOT)
    comic = Comic(ROOT)
    drawer = Drawer(comic)

    def log_message(self, *args):
        pass

    def reply(self, body, kind='application/json', status=200):
        body = body if isinstance(body, bytes) else body.encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', kind if kind.startswith('image/') else kind + '; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-cache')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Content-Security-Policy', "default-src 'self'; frame-ancestors 'self'")
        self.end_headers()
        self.wfile.write(body)

    def problem(self, text, status):
        self.reply(json.dumps(dict(problem=text)), status=status)

    def local(self):
        """Only the desk's own page may use it, not another site that is open in the browser.

        The desk is known by the address that the request came in on, and by this computer's name.
        """
        port = self.server.server_address[1]
        name = socket.gethostname().lower()
        hosts = [f'{h}:{port}' for h in ('localhost', '127.0.0.1', self.connection.getsockname()[0], name, name + '.local')]
        origin = self.headers.get('Origin')
        return self.headers.get('Host') in hosts and (not origin or origin in [f'http://{h}' for h in hosts])

    def file(self, name, types):
        """A file inside brainstorm/, comic/, decisions/ or votes/, or None."""
        path = (self.records.root / name).resolve()
        inside = any(path.is_relative_to((self.records.root / d).resolve()) for d in ('brainstorm', 'comic', 'decisions', 'votes'))
        return path if inside and path.suffix.lower() in types and path.is_file() else None

    def do_GET(self):
        if not self.local():
            return self.problem('Not allowed.', 403)
        url = unquote(urlsplit(self.path).path)
        try:
            if url in PAGE:
                path = HERE / PAGE[url]
                kind = 'text/javascript' if path.suffix == '.js' else mimetypes.guess_type(path.name)[0]
                return self.reply(path.read_bytes(), kind)
            if url == '/api/state':
                with LOCK:
                    ideas = Ideas(self.records.root)
                    self.records.write_summary(ideas)
                    return self.reply(json.dumps(state(self.records, ideas)))
            if url == '/api/panels':
                with LOCK:
                    return self.reply(json.dumps(panels_state(self.comic, self.drawer)))
            if url == '/api/panels/queue':
                return self.reply(json.dumps(self.drawer.status()))
            if url.startswith('/api/version/'):
                chapter, panel, version = url.removeprefix('/api/version/').split('/')
                if not re.fullmatch(r'[\w.-]+', version):
                    raise Problem('No such picture.')
                return self.reply(json.dumps(self.comic.version_info(chapter, panel, version)))
            if url.startswith('/img/') and (path := self.file(url[5:], md.IMAGE_TYPES)):
                return self.reply(path.read_bytes(), mimetypes.guess_type(path.name)[0] or 'image/jpeg')
            if url.startswith('/doc/') and (path := self.file(url[5:], md.DOC_TYPES)):
                name = path.relative_to(self.records.root.resolve()).as_posix()
                text = path.read_text('utf-8')
                body = md.render(text.splitlines(), name.rsplit('/', 1)[0], pictures=True) \
                    if path.suffix == '.md' else f'<pre>{html.escape(text)}</pre>'
                return self.reply(
                    f'<!doctype html><html lang="en"><meta charset="utf-8"><title>{html.escape(name)}</title>'
                    f'<meta name="viewport" content="width=device-width"><link rel="stylesheet" href="/style.css">'
                    f'<main class="doc prose"><p class="path">{html.escape(name)}</p>{body}</main></html>', 'text/html')
        except Problem as p:
            return self.problem(str(p), 400)
        self.problem('Not found.', 404)

    def do_POST(self):
        # A page on another site can't send JSON here without the browser asking first, and it gets no answer.
        if not self.local() or self.headers.get('Content-Type') != 'application/json':
            return self.problem('Not allowed.', 403)
        try:
            data = json.loads(self.rfile.read(int(self.headers.get('Content-Length', 0))))
            with LOCK:
                action = self.path.removeprefix('/api/')
                result = act_panels(self.comic, self.drawer, action.removeprefix('panels/'), data) \
                    if action.startswith('panels/') else act(self.records, action, data)
            self.reply(json.dumps(result))
        except Problem as p:
            self.problem(str(p), 400)
        except (KeyError, TypeError, ValueError) as e:
            self.problem(f"The desk couldn't read that: {e!r}", 400)
        except OSError as e:
            self.problem(f"The desk couldn't save that: {e}", 500)


class Server(ThreadingHTTPServer):
    daemon_threads = True
    # On Windows, reusing the address would let two desks share a port.
    allow_reuse_address = sys.platform != 'win32'


def network_address():
    """This computer's address on its network. Nothing is sent: it only asks which way out it would take."""
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        try:
            s.connect(('192.0.2.1', 9))
            return s.getsockname()[0]
        except OSError:
            return None


def serve(port, browser, network=False):
    address = f'http://localhost:{port}/'
    try:
        server = Server(('0.0.0.0' if network else '127.0.0.1', port), Handler)
    except OSError:
        print(f'Port {port} is in use, probably by a desk that is already open: {address}')
        if browser:
            webbrowser.open(address)
        return
    print(f'The review desk is at {address}')
    if network:
        there = network_address()
        print(f'On other devices: http://{there}:{port}/' if there else "This computer isn't on a network.")
        print('It has no password: anyone on this network can read it, vote and decide.')
    print('Close this window, or press Ctrl+C, to stop it.', flush=True)
    if browser:
        webbrowser.open(address)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


def check(who):
    """Shows one contributor what the desk finds in its files, without giving away anybody else's ideas."""
    ideas = Ideas(ROOT)
    names = {d.name for d in (ROOT / 'brainstorm').iterdir() if d.is_dir() and not d.name.startswith('_')}
    if who and who not in names:
        raise Problem(f'There is no folder brainstorm/{who}.')
    for name in [who] if who else sorted(names):
        mine = [i for i in ideas.items.values() if i['contributor'] == name]
        print(f'{name}: {len(mine)} ideas')
        for i in mine if who else []:
            print(f"  {i['tag']}: {i['name']} ({len(i['images'])} pictures)")
    warnings = [(n, text) for n, text in ideas.warnings if who in (None, n)]
    for _, text in warnings:
        print('  ! ' + text)
    return 1 if warnings else 0


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--port', type=int, default=8765)
    parser.add_argument('--no-browser', action='store_true', help="don't open a browser")
    parser.add_argument('--network', action='store_true', help='let other devices on the network use the desk')
    commands = parser.add_subparsers(dest='command')
    c = commands.add_parser('check')
    c.add_argument('contributor', nargs='?')
    c = commands.add_parser('vote')
    c.add_argument('key', metavar='TAG', help='an idea, or a point such as P2 for a comment on all of it')
    c.add_argument('vote', choices=('up', 'down', 'none'))
    c.add_argument('comment', nargs='?', help="the author's exact words")
    c = commands.add_parser('stage')
    c.add_argument('point')
    c.add_argument('stage')
    c = commands.add_parser('decide')
    c.add_argument('point')
    c.add_argument('--pick', action='append', default=[], metavar='TAG')
    c.add_argument('--words', default='')
    c.add_argument('--part', action='store_true', help='this settles only part of the point, which stays open')
    args = parser.parse_args()
    records = Records(ROOT)
    try:
        if args.command is None:
            return serve(args.port, not args.no_browser, args.network)
        if args.command == 'check':
            return check(args.contributor)
        if args.command == 'vote':
            act(records, 'vote', dict(key=args.key, vote=args.vote, comment=args.comment))
        elif args.command == 'stage':
            act(records, 'stage', dict(point=args.point, stage=args.stage))
        elif args.command == 'decide':
            act(records, 'decide', dict(point=args.point, picks=args.pick, words=args.words, closes=not args.part))
        print('Written down. Commit these: ' + ' '.join(f for f in FILES if f in records.uncommitted()))
    except Problem as p:
        print(p, file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
