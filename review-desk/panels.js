'use strict';
// The Panels tab. It uses el, call, status, ask and $ from app.js. See PANELS-DESIGN.md.

let P = null;                                   // what the server last said about the panels
let where = { chapter: null, scene: 0 };
let polling = false;
const lastField = new Map();                    // panel -> the text box he last typed in, for "+ picture" and "+ cast"
const pending = new Map();                      // panel -> timer of a save that hasn't gone yet
let saving = Promise.resolve();

const LIKE = [['scene', 'Same scene'], ['picture', 'Picture before'], ['layout', 'Layout before']];
const TEXT_FIELDS = [
  ['Beat', 'What the reader must understand. Not sent to the model'],
  ['Shape', 'Its shape on the page'],
  ['Camera', 'Distance, height, side'],
  ['Place', 'Which empty place, and which view. {Jar clearing}'],
  ['Who', 'Each person, with their state. Not sent'],
  ['Body', 'Weight, hands, chest, head, for each person'],
  ['Face', 'Brows, eyes, mouth. Not a feeling'],
  ['Props', 'Each one, who holds it, in which hand'],
  ['Light', 'Direction and colour'],
  ['Keep clear', 'Where the balloons go. Not sent'],
  ['Repeats', 'What the panels either side do. Not sent'],
  ['References', 'More pictures, not named in the text: kit/boot-up'],
];

const chapterOf = id => P.chapters.find(c => c.id === id);
const panelsShowing = () => false;
const esc = CSS.escape;

// ---- Coming and going ----

async function showPanels() {
  const [, chapter, scene] = location.hash.slice(1).split('/');
  try {
    if (!P) P = await call('panels');
  } catch (e) {
    $('#main').replaceChildren(el('p', { className: 'warn' }, e.message));
    return;
  }
  if (!P.chapters.length) {
    $('#points').replaceChildren();
    $('#main').replaceChildren(el('div', { className: 'point' }, el('h2', {}, 'Panels'),
      el('p', { className: 'quiet' }, 'There are no chapters in comic/ yet. Ask an agent to bring one in.')));
    return;
  }
  const c = chapterOf(chapter) ?? P.chapters[0];
  where = { chapter: c.id, scene: Math.max(0, Math.min(c.scenes.length - 1, +scene || 0)) };
  drawPanels();
  watchQueue();
}

function leavePanels() {
  savePending();                                          // the queue keeps being watched until it's empty
}

const sceneHash = (chapter, scene) => `#panels/${chapter}/${scene}`;

// ---- The sidebar ----

function drawNav() {
  const counts = (c, s) => {
    const names = s.items.filter(i => i !== '---');
    return `${names.length} panels, ${names.filter(n => c.cards[n]?.card.Favourite).length} drawn`;
  };
  $('#points').replaceChildren(...P.chapters.map(c => el('div', { className: 'chapter' },
    el('button', { type: 'button', className: 'designs', onclick: () => { location.hash = sceneHash(c.id, 0); } }, el('span', {}, c.title || c.id)),
    c.id === where.chapter ? c.scenes.map((s, n) => el('button', {
      type: 'button', onclick: () => { location.hash = sceneHash(c.id, n); }, ...(n === where.scene && { 'aria-current': 'page' }),
    }, el('b', {}, n + 1), el('span', {}, s.name), el('small', {}, counts(c, s)))) : null)),
  el('div', { id: 'queue', className: 'queue', role: 'status' }));
  drawQueue();
  drawCommit();
}

function drawCommit() {
  const n = P.uncommitted.length;
  $('#commit').hidden = !n;
  $('#commit').textContent = 'Commit panels';
  $('#commit').title = 'Not committed yet: ' + P.uncommitted.map(([, f]) => f).join(', ');
}

async function commitPanels() {
  await savePending();
  try {
    P = await call('panels/commit', {});
    status('Committed');
    drawNav();
  } catch (e) { status(e.message, true); }
}

// ---- One scene ----

function drawPanels() {
  const c = chapterOf(where.chapter), scene = c.scenes[where.scene];
  document.title = `${scene.name} · ${c.title} · Review desk`;
  drawNav();
  const flat = P.chapters.flatMap(ch => ch.scenes.map((s, n) => [ch.id, n]));
  const at = flat.findIndex(([ch, n]) => ch === c.id && n === where.scene);
  const go = by => el('button', { type: 'button', disabled: !flat[at + by], onclick: () => { location.hash = sceneHash(...flat[at + by]); } },
    by < 0 ? '◀ Scene before' : 'Scene after ▶');
  const items = scene.items, out = [];
  const firstPanel = items.find(i => i !== '---');
  if (firstPanel && items[0] !== '---') {
    const page = c.cards[firstPanel]?.page ?? 0;
    const before = c.scenes.slice(0, where.scene).flatMap(s => s.items).filter(i => i !== '---').at(-1);
    out.push(pageLine(c, page, null, before !== undefined && c.cards[before]?.page === page));
  }
  items.forEach((item, i) => {
    out.push(gap(c, i, items));
    if (item === '---') {
      const next = items.slice(i + 1).find(x => x !== '---');
      out.push(pageLine(c, next ? c.cards[next].page : null, i));
    } else out.push(row(c, item));
  });
  out.push(gap(c, items.length, items));
  $('#main').replaceChildren(el('div', { className: 'point scene' },
    el('p', { className: 'tag' }, `${c.title} · scene ${where.scene + 1} of ${c.scenes.length}`),
    el('div', { className: 'scene-head' }, el('h2', {}, scene.name), go(-1), go(1)),
    items.length ? null : el('p', { className: 'quiet' }, 'No panels in this scene yet.'),
    out));
}

function pageLine(c, page, at, continues = false) {
  return el('div', { className: 'page-line' },
    el('span', {}, page === null ? 'Page break' : `Page ${page}${continues ? ' (continued)' : ''}`),
    page !== null ? el('button', { type: 'button', onclick: () => pageView(c, page) }, 'See the page') : null,
    at !== null ? el('button', { type: 'button', onclick: () => panelsChange('break', { scene: where.scene, at, on: false }) }, 'Remove the break') : null);
}

function gap(c, at, items) {
  const breakable = at > 0 && at < items.length && items[at] !== '---' && items[at - 1] !== '---';
  return el('div', { className: 'gap' },
    el('button', { type: 'button', onclick: () => newPanel(at) }, '+ panel'),
    breakable ? el('button', { type: 'button', onclick: () => panelsChange('break', { scene: where.scene, at, on: true }) }, 'Page break here') : null);
}

async function panelsChange(action, data) {
  await savePending();
  try {
    P = await call('panels/' + action, { chapter: where.chapter, ...data });
    status('Saved');
    const y = scrollY;
    drawPanels();
    scrollTo(0, y);
    return true;
  } catch (e) { status(e.message, true); return false; }
}

function newPanel(at) {
  const name = el('input', { type: 'text', id: 'new-name', placeholder: 'jar-stands-up', pattern: '[a-z0-9]+(-[a-z0-9]+)*', required: true });
  const says = el('p', { className: 'warn' });
  const make = el('button', { type: 'submit', className: 'main' }, 'Put it in');
  asker.replaceChildren(el('form', { method: 'dialog', onsubmit: async e => {
    e.preventDefault();
    if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(name.value)) { says.textContent = 'Small letters, numbers and hyphens only.'; return; }
    make.disabled = true;
    const ok = await panelsChange('insert', { scene: where.scene, at, panel: name.value });
    if (ok) { asker.close(); $(`#panel-${esc(name.value)}`)?.scrollIntoView({ block: 'center' }); }
    else { says.textContent = $('#status').textContent; make.disabled = false; }
  } },
  el('h2', {}, 'A new panel'),
  el('p', {}, el('label', { htmlFor: 'new-name' }, 'Its name, a short phrase that never changes')), name, says,
  el('div', { className: 'buttons' }, el('button', { type: 'button', onclick: () => asker.close() }, 'Cancel'), make)));
  asker.showModal();
  name.focus();
}

// ---- One panel ----

function row(c, name) {
  const p = c.cards[name];
  if (!p) return el('p', { className: 'warn' }, `${name} is in ORDER.md, but its card is missing.`);
  return el('section', { className: 'prow', id: `panel-${name}`, 'aria-label': `Panel ${p.number}` },
    el('header', {},
      el('h3', {}, el('b', {}, p.number), ' ', name),
      el('button', { type: 'button', title: 'Move up', 'aria-label': `Move ${name} up`, onclick: () => panelsChange('move', { panel: name, by: -1 }) }, '▲'),
      el('button', { type: 'button', title: 'Move down', 'aria-label': `Move ${name} down`, onclick: () => panelsChange('move', { panel: name, by: 1 }) }, '▼'),
      el('button', { type: 'button', title: 'Take it out', 'aria-label': `Take ${name} out`, onclick: async () => {
        if (await ask(`Take out ${p.number} ${name}?`, 'Its card is deleted and it leaves ORDER.md. Its pictures stay on disk. Git keeps the card until you commit.', 'Take it out'))
          panelsChange('remove', { panel: name });
      } }, '✕')),
    cardForm(c, name, p),
    pics(c, name, p));
}

function cardForm(c, name, p) {
  const card = p.card;
  const like = (card['Like the one before'] || '').split(/[\s,]+/);
  const field = (key, hint) => el('div', { className: 'field' },
    el('label', { htmlFor: `f-${name}-${key}` }, key),
    el('textarea', { id: `f-${name}-${key}`, rows: 1, 'data-field': key, placeholder: hint, value: card[key] ?? '' }));
  const form = el('form', { className: 'pcard', 'data-panel': name, onsubmit: e => e.preventDefault() },
    el('div', { className: 'knobs' },
      el('label', {}, 'Model ', el('select', { 'data-field': 'Model' },
        P.models.map(m => el('option', { value: m, selected: (card.Model || 'flux3') === m }, m)))),
      el('label', {}, 'Size ', el('input', { type: 'text', 'data-field': 'Size', value: card.Size ?? '', size: 11, placeholder: '1472 x 832' })),
      el('fieldset', {}, el('legend', {}, 'Like the one before'),
        LIKE.map(([v, label]) => el('label', { title: p.before ? `From ${p.before}` : 'This is the first panel' },
          el('input', { type: 'checkbox', value: v, 'data-like': v, checked: like.includes(v), disabled: !p.before }), label)))),
    TEXT_FIELDS.map(([k, hint]) => field(k, hint)),
    el('div', { className: 'field' }, el('label', { htmlFor: `f-${name}-Dialogue` }, 'Dialogue'),
      el('textarea', { id: `f-${name}-Dialogue`, rows: 1, 'data-field': 'Dialogue', placeholder: 'One line each. Seeker: Why the lantern?', value: (card.Dialogue || []).join('\n') })),
    el('div', { className: 'inserts' },
      el('button', { type: 'button', onclick: () => pickPicture(name) }, '+ picture'),
      el('button', { type: 'button', onclick: () => pickCast(name) }, '+ cast')),
    promptBox(c, name, p));
  form.addEventListener('input', () => queueSave(name));
  form.addEventListener('change', e => { if (e.target.matches('select, input[type=checkbox]')) queueSave(name); });
  form.addEventListener('focusin', e => { if (e.target.matches('textarea')) lastField.set(name, e.target); });
  return form;
}

function promptBox(c, name, p) {
  const own = !!p.card.Prompt;
  const refs = p.refs.map((r, i) => el('figure', { className: r.src ? '' : 'missing' },
    r.src ? el('img', { src: r.src, alt: '', loading: 'lazy' }) : el('span', {}, '?'),
    el('figcaption', {}, `${i}: ${r.id}`)));
  return el('details', { className: 'prompt', 'data-prompt': name, open: own },
    el('summary', {}, own ? 'The prompt: your own' : 'The prompt', p.built.problems.length ? el('b', { className: 'warn' }, ` · ${p.built.problems.length} problem${p.built.problems.length > 1 ? 's' : ''}`) : null),
    p.built.problems.length ? el('ul', { className: 'warn' }, p.built.problems.map(x => el('li', {}, x))) : null,
    own ? el('div', { className: 'field' },
      el('label', { htmlFor: `f-${name}-Prompt` }, 'Your prompt. It replaces the card. {Cast} and [pictures] still work'),
      el('textarea', { id: `f-${name}-Prompt`, 'data-field': 'Prompt', value: p.card.Prompt })) : null,
    el('p', { className: 'sent' }, p.built.prompt),
    refs.length ? el('div', { className: 'refs' }, refs) : null,
    el('p', {}, own
      ? el('button', { type: 'button', onclick: () => setOwnPrompt(name, '') }, 'Back to the prompt built from the card')
      : el('button', { type: 'button', onclick: () => setOwnPrompt(name, p.template) }, 'Write the prompt yourself')));
}

function setOwnPrompt(name, text) {
  const form = $(`form[data-panel="${esc(name)}"]`);
  let box = $('[data-field=Prompt]', form);
  if (!box) { box = el('textarea', { 'data-field': 'Prompt', hidden: true }); form.append(box); }
  box.value = text;
  queueSave(name, 0, true);
}

function fieldsOf(form) {
  const fields = {};
  for (const f of form.querySelectorAll('[data-field]')) {
    fields[f.dataset.field] = f.dataset.field === 'Dialogue' ? f.value.split('\n') : f.value;
  }
  if (!$('[data-field=Prompt]', form)) fields.Prompt = '';
  const like = [...form.querySelectorAll('[data-like]')].filter(b => b.checked).map(b => b.value);
  fields['Like the one before'] = like.length ? like.join(' ') : 'none';
  return fields;
}

function queueSave(name, wait = 800, redraw = false) {
  clearTimeout(pending.get(name)?.timer);
  status('…');
  pending.set(name, { redraw, timer: setTimeout(() => saveCard(name), wait) });
}

function savePending() {
  for (const name of [...pending.keys()]) saveCard(name);
  return saving;
}

function saveCard(name) {
  const job = pending.get(name);
  if (!job) return saving;
  clearTimeout(job.timer);
  pending.delete(name);
  const form = $(`form[data-panel="${esc(name)}"]`);
  if (!form) return saving;
  const fields = fieldsOf(form), chapter = where.chapter;
  saving = saving.then(async () => {
    status('Saving…');
    const r = await call('panels/save', { chapter, panel: name, fields });
    const p = chapterOf(chapter).cards[name];
    Object.assign(p, { card: r.card, built: r.built, template: r.template, refs: r.refs });
    P.uncommitted = r.uncommitted;
    status('Saved');
    drawCommit();
    if (job.redraw) {
      $(`#panel-${esc(name)}`)?.replaceWith(row(chapterOf(chapter), name));
    } else {
      const box = $(`[data-prompt="${esc(name)}"]`);
      if (box && !box.contains(document.activeElement)) {
        const fresh = promptBox(chapterOf(chapter), name, p);
        fresh.open = box.open;
        box.replaceWith(fresh);
      } else if (box) {
        $('.sent', box).textContent = p.built.prompt;
      }
    }
  }).catch(e => status(e.message, true));
  return saving;
}
addEventListener('pagehide', () => { if (pending.size) savePending(); });

// Puts text where he was typing in this card, or at the end of References.
function insertText(name, text) {
  const form = $(`form[data-panel="${esc(name)}"]`);
  let box = lastField.get(name);
  if (!box || !form.contains(box)) box = $('[data-field=References]', form), text = ' ' + text.replace(/^\[|\]$/g, '');
  const at = box.selectionStart ?? box.value.length;
  box.value = box.value.slice(0, at) + text + box.value.slice(box.selectionEnd ?? at);
  box.focus();
  box.selectionStart = box.selectionEnd = at + text.length;
  queueSave(name, 0);
}

// ---- Pictures of one panel ----

function pics(c, name, p) {
  const fav = p.versions.find(v => v.id === p.card.Favourite);
  const mine = [P.queue.now, ...P.queue.waiting].filter(j => j && j.chapter === c.id && j.panel === name).length;
  const errors = P.queue.errors.filter(e => e.panel === name);
  return el('div', { className: 'ppics', 'data-pics': name },
    fav ? el('button', { type: 'button', className: 'fav', onclick: () => viewVersion(c, name, fav.id) },
      el('img', { src: fav.src, alt: `${p.number}, the favourite` }))
      : el('div', { className: 'fav empty' }, p.versions.length ? 'No favourite yet. Open a try below, then press "Make it the favourite".' : 'Not drawn yet.'),
    el('div', { className: 'draw' },
      el('button', { type: 'button', className: 'main', onclick: () => drawPanel(name, false) }, 'Draw 3'),
      el('button', { type: 'button', disabled: !fav, title: "Draw again with the favourite's seed, to see what a change to the card did by itself", onclick: () => drawPanel(name, true) }, 'Same seed'),
      mine ? el('span', { className: 'busy' }, `${mine} drawing…`) : null,
      el('span', { className: 'quiet' }, `${p.versions.length} tries`)),
    errors.length ? el('p', { className: 'warn small-print' }, `ComfyUI failed at ${errors.at(-1).at}: ${errors.at(-1).error}`) : null,
    p.versions.length ? el('div', { className: 'strip' }, p.versions.map(v => el('button', {
      type: 'button', className: v.id === p.card.Favourite ? 'is-fav' : '', title: v.id === p.card.Favourite ? `${v.id}, the favourite` : `${v.id}. Click to look at it`,
      'aria-current': v.id === p.card.Favourite ? 'true' : 'false', onclick: () => viewVersion(c, name, v.id),
    }, el('img', { src: v.small, alt: v.id, loading: 'lazy' })))) : null);
}

async function setFavourite(name, version) {
  await savePending();
  try {
    P = await call('panels/favourite', { chapter: where.chapter, panel: name, version });
    status('Saved');
    refreshPics();
    drawNav();
  } catch (e) { status(e.message, true); }
}

async function drawPanel(name, sameSeed) {
  await savePending();
  try {
    const r = await call('panels/draw', { chapter: where.chapter, panel: name, same_seed: sameSeed });
    P.queue = r.queue;
    status(sameSeed ? 'Drawing it again with the same seed' : 'Drawing three');
    refreshPics(name);
    watchQueue();
  } catch (e) { status(e.message, true); }
}

function refreshPics(only) {
  const c = chapterOf(where.chapter);
  for (const box of document.querySelectorAll('[data-pics]')) {
    const name = box.dataset.pics;
    if ((!only || only === name) && c.cards[name]) box.replaceWith(pics(c, name, c.cards[name]));
  }
}

// ---- The drawing queue ----

function drawQueue() {
  const box = $('#queue');
  if (!box || !P) return;
  const q = P.queue, n = (q.now ? 1 : 0) + q.waiting.length;
  box.replaceChildren(...[
    !P.comfy && el('p', { className: 'warn' }, "ComfyUI isn't running."),
    n && el('p', {}, el('b', {}, 'Drawing: '), q.now ? `${q.now.panel}` : '', q.waiting.length ? `, ${q.waiting.length} waiting` : '')].filter(Boolean));
}

function watchQueue() {
  const busy = () => P.queue.now || P.queue.waiting.length;
  drawQueue();
  if (polling || !busy()) return;
  polling = true;
  (async function poll() {                               // one call at a time, so an old answer never lands last
    try {
      const q = await call('panels/queue');
      if (q.done !== P.queue.done || !(q.now || q.waiting.length)) {
        const fresh = await call('panels');
        for (const ch of fresh.chapters) {            // new tries, without touching the cards he may be typing in
          const old = chapterOf(ch.id);
          for (const [name, p] of Object.entries(ch.cards)) if (old?.cards[name]) old.cards[name].versions = p.versions;
        }
        P.comfy = fresh.comfy;
      }
      P.queue = q;
      if (onPanels()) refreshPics();
      drawQueue();
    } catch { /* the desk may be restarting */ }
    if (busy()) setTimeout(poll, 2000); else polling = false;
  })();
}

// ---- Looking at one try ----

async function viewVersion(c, name, version) {
  const p = c.cards[name], all = p.versions, at = all.findIndex(v => v.id === version), v = all[at];
  const info = await call(`version/${c.id}/${name}/${version}`).catch(() => ({}));
  const step = by => el('button', { type: 'button', disabled: !all[at + by], onclick: () => viewVersion(c, name, all[at + by].id) }, by < 0 ? '← Newer' : 'Older →');
  viewer.replaceChildren(
    el('header', {},
      el('h2', { id: 'viewer-name' }, `${p.number} ${name} · ${version}`),
      version === p.card.Favourite ? el('b', {}, '★ Favourite') : el('button', { type: 'button', className: 'main', onclick: async () => { await setFavourite(name, version); viewVersion(c, name, version); } }, 'Make it the favourite'),
      el('a', { href: v.src, target: '_blank' }, 'Open full size'), step(-1), step(1),
      el('button', { type: 'button', onclick: () => viewer.close() }, 'Close')),
    el('div', { className: 'version' },
      el('div', { className: 'whole-picture' }, el('img', { src: v.src, alt: version })),
      el('div', { className: 'prose' },
        info.prompt ? [
          el('p', { className: 'quiet' }, [info.model, info.seed != null && `seed ${info.seed}`, info.size && info.size.join(' x '),
            info.seconds && `${info.seconds} s`, info.drawn && info.drawn.replace('T', ' ')].filter(Boolean).join(', ')
            + (info.source ? `. Brought in from ${info.source}` : '')),
          el('h3', {}, info.prompt === p.built.prompt ? 'Its prompt, the same as the card now' : 'Its prompt, against the card now'),
          el('p', { className: 'diff' }, diffWords(info.prompt, p.built.prompt)),
          info.refs?.length ? el('p', {}, 'References: ', info.refs.map((r, i) => `${i}: ${r.ref ?? r.file}${r.layout ? ' (layout)' : ''}`).join(', ')) : null,
        ] : el('p', { className: 'quiet' }, 'There is no record of how this one was drawn.'))));
  viewer.onkeydown = e => {
    const next = all[at + ({ ArrowLeft: -1, ArrowRight: 1 }[e.key] ?? 0)];
    if (next && next !== v) viewVersion(c, name, next.id);
  };
  viewer.onclose = null;
  if (!viewer.open) viewer.showModal();
}

// Words that were in the old prompt and not the new are struck through; new words are marked.
function diffWords(a, b) {
  const x = a.split(/(\s+)/).filter(Boolean), y = b.split(/(\s+)/).filter(Boolean);
  if (x.length * y.length > 4e6) return [a];
  const n = x.length, m = y.length, L = Array.from({ length: n + 1 }, () => new Uint16Array(m + 1));
  for (let i = n - 1; i >= 0; i--) for (let j = m - 1; j >= 0; j--) L[i][j] = x[i] === y[j] ? L[i + 1][j + 1] + 1 : Math.max(L[i + 1][j], L[i][j + 1]);
  const out = [];
  let i = 0, j = 0;
  const push = (kind, text) => { const last = out.at(-1); if (last && last[0] === kind) last[1] += text; else out.push([kind, text]); };
  while (i < n && j < m) {
    if (x[i] === y[j]) { push('', x[i]); i++; j++; }
    else if (L[i + 1][j] >= L[i][j + 1]) push('del', x[i++]);
    else push('ins', y[j++]);
  }
  while (i < n) push('del', x[i++]);
  while (j < m) push('ins', y[j++]);
  return out.map(([kind, text]) => kind ? el(kind, {}, text) : text);
}

// ---- A page ----

function pageView(c, page) {
  const names = c.scenes.flatMap(s => s.items).filter(i => i !== '---' && c.cards[i]?.page === page);
  // Rows, as on a page: panels side by side until the row is about as wide as a page is for one tier.
  const rows = [];
  for (const name of names) {
    const [w, h] = c.cards[name].built.size, a = w / h, row = rows.at(-1);
    if (row && row.sum + a <= 2.1) { row.items.push([name, a]); row.sum += a; } else rows.push({ items: [[name, a]], sum: a });
  }
  const sheet = el('div', { className: 'sheet' }, rows.map(r => {
    const line = el('div', { className: 'tier' }, r.items.map(([name, a]) => {
      const p = c.cards[name], fav = p.versions.find(v => v.id === p.card.Favourite);
      const box = el('figure', {}, fav ? el('img', { src: fav.src, alt: `${p.number} ${name}` }) : el('span', {}, `${p.number} ${name}: not drawn`));
      box.style.flex = `${a} 1 0`;
      return box;
    }));
    line.style.aspectRatio = r.sum;
    return line;
  }));
  const tall = rows.reduce((t, r) => t + 1 / r.sum, 0);
  sheet.style.setProperty('--tall', tall);
  viewer.replaceChildren(
    el('header', {}, el('h2', { id: 'viewer-name' }, `${c.title}, page ${page}`),
      el('span', { className: 'quiet' }, 'The favourites, in their shapes, without balloons. Rows are a guess'),
      el('button', { type: 'button', onclick: () => viewer.close() }, 'Close')),
    el('div', { className: 'page-view' }, sheet));
  viewer.onkeydown = null;
  viewer.onclose = null;
  if (!viewer.open) viewer.showModal();
}

// ---- Choosing pictures and cast ----

function pickPicture(name) {
  const choose = id => { asker.close(); insertText(name, `[${id}]`); };
  const tile = (id, src, label) => el('button', { type: 'button', className: 'tile', title: id, onclick: () => choose(id) },
    el('img', { src, alt: '', loading: 'lazy' }), el('span', {}, label));
  const favourites = P.chapters.flatMap(c => c.scenes.flatMap(s => s.items).filter(i => i !== '---' && i !== name).map(i => {
    const p = c.cards[i], fav = p?.versions.find(v => v.id === p.card.Favourite);
    return fav ? tile(`panel/${c.id}/${i}`, fav.small, `${p.number} ${i}`) : null;
  }));
  const designs = S.designs.flatMap(d => d.images.map(image => tile(image.src.replace('/img/decisions/reference/', 'design/'), image.src, `${d.name}: ${image.name}`)));
  asker.replaceChildren(
    el('h2', {}, 'Add a picture'),
    el('p', { className: 'quiet' }, 'It goes where you were typing, as [its name], and becomes <ref_image_N> in the prompt. Right after a {cast entry}, it is that entry\'s picture in this panel.'),
    el('details', { open: true }, el('summary', {}, `Kit (${P.kit.length})`), el('div', { className: 'tiles' }, P.kit.map(k => tile('kit/' + k.id, k.src, k.id)))),
    el('details', {}, el('summary', {}, `Final designs (${designs.length})`), el('div', { className: 'tiles' }, designs)),
    el('details', {}, el('summary', {}, `Other panels' favourites (${favourites.filter(Boolean).length})`), el('div', { className: 'tiles' }, favourites)),
    el('div', { className: 'buttons' }, el('button', { type: 'button', onclick: () => asker.close() }, 'Cancel')));
  asker.classList.add('wide');
  asker.onclose = () => asker.classList.remove('wide');
  asker.showModal();
}

function pickCast(name) {
  asker.replaceChildren(
    el('h2', {}, 'Add from the cast'),
    el('p', { className: 'quiet' }, 'Its whole description the first time in the prompt, its short name after that. The entries are in comic/cast.md.'),
    el('div', { className: 'cast-list' }, P.cast.map(n => el('button', { type: 'button', onclick: () => { asker.close(); insertText(name, `{${n}}`); } }, n))),
    el('div', { className: 'buttons' }, el('button', { type: 'button', onclick: () => asker.close() }, 'Cancel')));
  asker.onclose = null;
  asker.showModal();
}
