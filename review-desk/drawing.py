"""Draws panels with the ComfyUI that runs on this PC, one picture at a time, in the order they were asked for.

The graphs for each model are Opus5.6's, in brainstorm/Opus5.6/comic/art/local-models/models.py. This only reads them.
Each picture is saved as comic/<chapter>/out/<panel>/NNN-<model>-s<seed>.png, with a small copy (.small.png) and a .json
that says exactly what made it.
"""
import datetime
import hashlib
import json
import random
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

from records import Problem

API = 'http://127.0.0.1:8188'
SMALL = 480          # the longest side of the small copy
SEEDS = 3


def models_module(root):
    folder = root / 'brainstorm' / 'Opus5.6' / 'comic' / 'art' / 'local-models'
    if str(folder) not in sys.path:
        sys.path.insert(0, str(folder))
    import models
    return models


def call(path, body=None, timeout=60):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(API + path, data=data, headers={'Content-Type': 'application/json'})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def running():
    try:
        call('/system_stats', timeout=3)
        return True
    except (OSError, urllib.error.URLError):
        return False


def upload(path):
    """Put a picture in ComfyUI's input folder, under a name of its own, so that two pictures called turn-front.jpg don't meet."""
    data = path.read_bytes()
    name = 'desk-' + hashlib.sha1(data).hexdigest()[:16] + path.suffix.lower()
    mark = '----review-desk'
    body = (f'--{mark}\r\nContent-Disposition: form-data; name="overwrite"\r\n\r\ntrue\r\n'
            f'--{mark}\r\nContent-Disposition: form-data; name="image"; filename="{name}"\r\n'
            f'Content-Type: application/octet-stream\r\n\r\n').encode() + data + f'\r\n--{mark}--\r\n'.encode()
    req = urllib.request.Request(API + '/upload/image', data=body, headers={'Content-Type': f'multipart/form-data; boundary={mark}'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())['name']


def graph(models, job, files):
    """The ComfyUI graph for one picture. files: the uploaded references, in order."""
    model, prompt, seed, (w, h), name = job['model'], job['prompt'], job['seed'], job['size'], job['name']
    if model == 'flux3':
        g = models.flux3(prompt, seed, w, h, name, files[:10])
    elif model == 'krea2-edit':
        g = models.krea2_edit(prompt, seed, w, h, name, files[:2]) if files else models.krea2(prompt, seed, w, h, name)
    elif model == 'klein4b':
        g = models.klein4b(prompt, seed, w, h, name)
        pos, neg = ['pos', 0], ['neg', 0]
        for i, f in enumerate(files[:10]):                      # as draw_jobs.py does it
            g[f'img{i}'] = {'class_type': 'LoadImage', 'inputs': {'image': f}}
            g[f'enc{i}'] = {'class_type': 'VAEEncode', 'inputs': {'pixels': [f'img{i}', 0], 'vae': ['vae', 0]}}
            g[f'p{i}'] = {'class_type': 'ReferenceLatent', 'inputs': {'conditioning': pos, 'latent': [f'enc{i}', 0]}}
            g[f'n{i}'] = {'class_type': 'ReferenceLatent', 'inputs': {'conditioning': neg, 'latent': [f'enc{i}', 0]}}
            pos, neg = [f'p{i}', 0], [f'n{i}', 0]
        if files:
            g['guide']['inputs'].update(positive=pos, negative=neg)
    elif model in models.MODELS:
        g = models.MODELS[model](prompt, seed, w, h, name)
    else:
        raise Problem(f'Unknown model {model}.')
    # A layout: the picture before, made small, grey and blurred, as the trials' greylay did it.
    for i, layout in enumerate(job['layout']):
        if layout and f'img{i}' in g:
            for node in g.values():
                for key, value in node['inputs'].items():
                    if value == [f'img{i}', 0]:
                        node['inputs'][key] = [f'lay{i}', 0]
            g[f'lay_s{i}'] = {'class_type': 'ImageScaleBy', 'inputs': {'image': [f'img{i}', 0], 'upscale_method': 'area', 'scale_by': 0.25}}
            g[f'lay_m{i}'] = {'class_type': 'ImageToMask', 'inputs': {'image': [f'lay_s{i}', 0], 'channel': 'green'}}
            g[f'lay_g{i}'] = {'class_type': 'MaskToImage', 'inputs': {'mask': [f'lay_m{i}', 0]}}
            g[f'lay{i}'] = {'class_type': 'ImageBlur', 'inputs': {'image': [f'lay_g{i}', 0], 'blur_radius': 6, 'sigma': 4.0}}
    g['small_s'] = {'class_type': 'ImageScaleToMaxDimension', 'inputs': {'image': ['dec', 0], 'upscale_method': 'area', 'largest_size': SMALL}}
    g['small'] = {'class_type': 'SaveImage', 'inputs': {'images': ['small_s', 0], 'filename_prefix': name + '_small'}}
    return g


def fetch(image):
    return call('/view?' + urllib.parse.urlencode({k: image[k] for k in ('filename', 'subfolder', 'type')}))


def render(g, limit=1800):
    """Sends a graph, waits, and returns {output node: picture bytes} and the seconds ComfyUI spent."""
    pid = json.loads(call('/prompt', {'prompt': g}))['prompt_id']
    start = time.time()
    while time.time() - start < limit:
        h = json.loads(call(f'/history/{pid}')).get(pid)
        if h:
            if h['status']['status_str'] != 'success':
                raise RuntimeError(json.dumps(h['status'])[-900:])
            out = {k: fetch(v['images'][0]) for k, v in h['outputs'].items() if v.get('images')}
            return out, round(time.time() - start, 1)
        time.sleep(0.5)
    raise RuntimeError('ComfyUI took too long.')


def small_copy(path):
    """A small copy of an existing picture, made by ComfyUI. Used when old pictures are brought in."""
    g = {'img': {'class_type': 'LoadImage', 'inputs': {'image': upload(path)}},
         's': {'class_type': 'ImageScaleToMaxDimension', 'inputs': {'image': ['img', 0], 'upscale_method': 'area', 'largest_size': SMALL}},
         'small': {'class_type': 'SaveImage', 'inputs': {'images': ['s', 0], 'filename_prefix': 'review-desk/small'}}}
    out, _ = render(g)
    path.with_name(path.stem + '.small.png').write_bytes(out['small'])


class Drawer:
    """One queue for the whole desk, worked through by one thread."""

    def __init__(self, comic):
        self.comic = comic
        self.jobs, self.done, self.now, self.errors = [], 0, None, []
        self.lock = threading.Lock()
        self.wake = threading.Event()
        self.thread = None

    def add(self, chapter, name, same_seed=False):
        built = self.comic.build(chapter, name)
        if not running():
            raise Problem("ComfyUI isn't running on this PC. Start it, then press Draw again.")
        missing = [r for r in built['refs'] if not self.comic.picture(r)]
        if missing:
            raise Problem('These pictures are missing: ' + ', '.join(missing))
        if same_seed:
            fav = self.comic.card(chapter, name).get('Favourite', '')
            info = self.comic.version_info(chapter, name, fav) if fav else {}
            seed = info.get('seed')
            if seed is None:
                raise Problem('The favourite has no seed on record, so it can\'t be drawn again with the same one.')
            seeds = [seed]
        else:
            seeds = [random.randint(1, 2**31 - 1) for _ in range(SEEDS)]
        limit = {'flux3': 10, 'klein4b': 10, 'krea2-edit': 2}.get(built['model'], 0)
        refs = built['refs'][:limit]
        with self.lock:
            for seed in seeds:
                self.jobs.append(dict(chapter=chapter, panel=name, model=built['model'], seed=seed, size=built['size'],
                                      prompt=built['prompt'], refs=refs, layout=built['layout'][:limit]))
        self.start()
        return len(seeds)

    def start(self):
        if not self.thread or not self.thread.is_alive():
            self.thread = threading.Thread(target=self.work, daemon=True)
            self.thread.start()

    def status(self):
        with self.lock:
            return dict(now=self.now and {k: self.now[k] for k in ('chapter', 'panel', 'model', 'seed')},
                        waiting=[{k: j[k] for k in ('chapter', 'panel', 'model', 'seed')} for j in self.jobs],
                        done=self.done, errors=self.errors[-5:])

    def work(self):
        models = models_module(self.comic.root)
        while True:
            with self.lock:
                if not self.jobs:
                    self.now = None
                    return
                self.now = job = self.jobs.pop(0)
            try:
                self.draw(models, job)
            except (OSError, RuntimeError, ValueError, KeyError, Problem, urllib.error.URLError) as e:
                detail = e.read().decode(errors='replace')[:600] if isinstance(e, urllib.error.HTTPError) else str(e)[:600]
                with self.lock:
                    self.errors.append(dict(panel=job['panel'], seed=job['seed'], error=detail, at=time.strftime('%H:%M')))
            with self.lock:
                self.done += 1

    def draw(self, models, job):
        comic, chapter, name = self.comic, job['chapter'], job['panel']
        paths = [comic.picture(r) for r in job['refs']]
        if None in paths:
            raise Problem('A reference picture went missing.')
        files = [upload(p) for p in paths]
        job = dict(job, name=f'review-desk/{chapter}_{name}_s{job["seed"]}')
        out, seconds = render(graph(models, job, files))
        folder = comic.out(chapter, name)
        folder.mkdir(parents=True, exist_ok=True)
        stem = f'{comic.next_number(chapter, name):03d}-{job["model"]}-s{job["seed"]}'
        (folder / f'{stem}.png').write_bytes(out['save'])
        if 'small' in out:
            (folder / f'{stem}.small.png').write_bytes(out['small'])
        info = dict(prompt=job['prompt'], model=job['model'], seed=job['seed'], size=job['size'],
                    refs=[dict(ref=r, file=p.relative_to(comic.root).as_posix(), layout=lay)
                          for r, p, lay in zip(job['refs'], paths, job['layout'])],
                    seconds=seconds, drawn=datetime.datetime.now().isoformat(timespec='seconds'))
        (folder / f'{stem}.json').write_text(json.dumps(info, indent=1, ensure_ascii=False), 'utf-8')
