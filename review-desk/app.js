'use strict';

const STAGES = {
  'initial': ['Initial', "Agents write their first ideas, before they've seen each other's.", 'Initial'],
  'review': ['Review', "Agents comment on each other's ideas, and each makes a new attempt.", 'Review'],
  'refinement': ['Refinement', 'Agents build on what you upvoted and leave what you downvoted.', 'Refinement'],
  'waiting for the author': ['Waiting for you', 'Agents have nothing to do here until you decide.', null],
};
const $ = (selector, inside = document) => inside.querySelector(selector);
const reader = $('#reader'), viewer = $('#viewer'), decider = $('#decide'), asker = $('#ask');

let S;                                          // what the server last said
let point;                                      // the point on screen, or null when it's the final designs
let filter = { vote: 'all', by: 'all' };
let shown = [];                                 // the ideas on screen, in order
let reading;                                    // the idea that is open

function el(name, props = {}, ...children) {
  const node = document.createElement(name);
  for (const [key, value] of Object.entries(props)) {
    if (key.startsWith('on')) node.addEventListener(key.slice(2), value);
    else if (key === 'html') node.innerHTML = value;      // only HTML that md.py made
    else if (key in node && key !== 'list') node[key] = value;
    else node.setAttribute(key, value);
  }
  node.append(...children.flat().filter(c => c !== null && c !== undefined && c !== false));
  return node;
}

// ---- Talking to the server ----

function status(text, bad = false) {
  $('#status').textContent = text;
  $('#status').className = bad ? 'bad' : '';
}

async function call(action, data) {
  let answer, body;
  try {
    answer = await fetch('/api/' + action, data && {
      method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data), keepalive: true,
    });
    body = await answer.json();
  } catch {
    throw new Error("Not saved. The desk has stopped: start it again, then reload this page.");
  }
  if (!answer.ok) throw new Error(body.problem);
  return body;
}

let queue = Promise.resolve();                  // one change at a time, in order
function save(key, change, box) {
  status('Saving…');
  queue = queue.then(async () => {
    const result = await call('vote', { key, ...change });
    if (result.vote) S.votes[key] = result.vote; else delete S.votes[key];
    S.uncommitted = result.uncommitted;
    status('Saved');
    paint();
  }).catch(e => {
    status(e.message, true);
    // Keep what he wrote, and try again at the next chance.
    if (box && !typing.has(key)) typing.set(key, [0, box]);
  });
  return queue;
}

async function change(action, data) {           // a change after which everything is drawn again
  await flush();
  try {
    S = await call(action, data);
    status(action === 'commit' ? 'Committed' : 'Saved');
    draw();
    return true;
  } catch (e) {
    status(e.message, true);
    return e.message;
  }
}

const typing = new Map();                       // comments that aren't saved yet: key -> [timer, box]
function commentBox(key, props) {
  const waiting = typing.get(key);
  const box = el('textarea', { rows: 1, 'data-key': key, ...props, value: waiting?.[1].value ?? S.votes[key]?.comment ?? '' });
  if (waiting) waiting[1] = box;
  box.addEventListener('input', () => {
    clearTimeout(typing.get(key)?.[0]);
    typing.set(key, [setTimeout(() => send(key), 700), box]);
    status('…');
  });
  box.addEventListener('blur', () => send(key));
  return box;
}
function send(key) {
  if (!typing.has(key)) return;
  const [timer, box] = typing.get(key);
  clearTimeout(timer);
  typing.delete(key);
  return save(key, { comment: box.value }, box);
}
function flush() {
  [...typing.keys()].forEach(send);
  return queue;
}
addEventListener('pagehide', flush);

const voteOf = tag => S.votes[tag]?.vote ?? null;
const setVote = (tag, vote) => save(tag, { vote: voteOf(tag) === vote ? 'none' : vote });

// ---- Pieces ----

function picture({ src, alt, crop }) {
  if (!crop) return el('img', { src, alt, loading: 'lazy' });
  // One look out of a sheet of several, cut out by position.
  const [w, h] = crop.cell, [W, H] = crop.size, ratio = w / h;
  const cut = el('div', { className: 'crop ' + (ratio > 1.3 ? 'wide' : 'tall'), role: 'img' });
  cut.setAttribute('aria-label', alt);
  cut.style.setProperty('--ratio', ratio);
  cut.style.backgroundImage = `url("${src}")`;
  cut.style.backgroundSize = `${W / w * 100}% ${H / h * 100}%`;
  cut.style.backgroundPosition = `${crop.col * w / (W - w) * 100}% ${crop.row * h / (H - h) * 100}%`;
  return cut;
}

const voteButtons = tag => el('div', { className: 'votes', 'data-votes': tag },
  ['up', 'down'].map(vote => el('button', { type: 'button', 'data-vote': vote, onclick: () => setVote(tag, vote) },
    vote === 'up' ? '▲ Upvote' : '▼ Downvote')));

function card(idea) {
  return el('article', { className: 'card' + (idea.images.length ? '' : ' words'), 'data-card': idea.tag },
    el('button', { type: 'button', className: 'open', onclick: () => read(idea) },
      idea.images.length ? el('div', { className: 'frame' }, picture(idea.images[0])) : null,
      el('div', { className: 'text' },
        el('h3', {}, idea.name),
        el('p', { className: 'tag' }, idea.tag, idea.stage === 'initial' ? '' : ` · ${idea.stage}`,
          idea.favourite ? ` · ★ ${idea.contributor}'s favourite` : ''),
        el('p', { className: 'summary' }, idea.summary),
        idea.author.map(said => el('p', { className: 'said' }, el('b', {}, 'You said: '), said)))),
    voteButtons(idea.tag),
    commentBox(idea.tag, { placeholder: 'Your comment', 'aria-label': `Your comment on ${idea.name}` }));
}

// Brings votes, comments and counts up to date without drawing the page again.
function paint() {
  for (const box of document.querySelectorAll('[data-votes]')) {
    for (const b of box.children) b.setAttribute('aria-pressed', voteOf(box.dataset.votes) === b.dataset.vote);
  }
  for (const c of document.querySelectorAll('[data-card]')) {
    c.classList.toggle('is-up', voteOf(c.dataset.card) === 'up');
    c.classList.toggle('is-down', voteOf(c.dataset.card) === 'down');
  }
  // An idea has a box on its card and one in the reader. Never touch one that he's writing in.
  for (const box of document.querySelectorAll('textarea[data-key]')) {
    const { key } = box.dataset;
    if (!typing.has(key) && box !== document.activeElement) box.value = S.votes[key]?.comment ?? '';
  }
  for (const b of document.querySelectorAll('[data-count]')) {
    b.textContent = `${b.dataset.label} ${point.ideas.filter(i => matches(i, b.dataset.count, filter.by)).length}`;
  }
  const none = $('#no-votes');
  if (none) none.hidden = point.ideas.some(i => voteOf(i.tag) || S.votes[i.tag]?.comment) || !!S.votes[point.id];
  const designs = S.designs.length ? [el('button', { type: 'button', className: 'designs', onclick: () => { location.hash = DESIGNS; }, ...(!point && { 'aria-current': 'page' }) },
    el('span', {}, 'Final designs'), el('small', {}, S.designs.map(d => d.name).join(', ')))] : [];
  $('#points').replaceChildren(...designs, ...S.points.map(p => {
    const voted = p.ideas.filter(i => voteOf(i.tag)).length;
    return el('button', { type: 'button', onclick: () => { location.hash = p.id; }, ...(p === point && { 'aria-current': 'page' }) },
      el('b', {}, p.id), el('span', {}, p.short),
      el('small', {}, `${STAGES[p.stage]?.[0] ?? p.stage[0].toUpperCase() + p.stage.slice(1)}, ${voted} of ${p.ideas.length} voted`));
  }));
  const n = S.uncommitted.length;
  $('#commit').hidden = !n;
  $('#commit').textContent = 'Commit to git';
  $('#commit').title = 'Not committed yet: ' + S.uncommitted.join(', ');
}

// ---- The final designs ----

const DESIGNS = 'designs';

function drawDesigns() {
  point = null;
  document.title = 'Final designs · Review desk';
  const all = S.designs.flatMap(d => d.images.map(image => ({ ...image, design: d.name })));
  const sections = S.designs.map(d => el('section', { className: 'design', 'aria-label': d.title },
    el('h3', {}, d.title),
    el('div', { className: 'prose-body', html: d.html }),
    el('div', { className: 'grid' }, d.images.map(image => el('button', {
      type: 'button', className: 'plate', 'data-src': image.src, onclick: () => view(all, all.findIndex(i => i.src === image.src)),
    }, el('span', { className: 'frame' }, el('img', { src: image.src, alt: '', loading: 'lazy' })), el('span', {}, image.name)))),
    d.spec ? el('details', {}, el('summary', {}, 'Written spec'), el('div', { className: 'prose-body', html: d.spec })) : null,
    d.file ? el('p', {}, el('a', { href: '/doc/' + d.file, target: '_blank' }, 'Open the whole file')) : null));
  $('#main').replaceChildren(el('div', { className: 'point' },
    el('h2', {}, 'Final designs'),
    el('p', { className: 'quiet' }, 'The reference pictures drawn so far. Click one to see it large.'),
    S.designs.length > 1 ? el('div', { className: 'filters' }, S.designs.map((d, n) =>
      el('button', { type: 'button', onclick: () => sections[n].scrollIntoView() }, d.name))) : null,
    sections));
  paint();
}

function view(all, at) {
  const image = all[at];
  const step = by => el('button', { type: 'button', disabled: !all[at + by], onclick: () => view(all, at + by) }, by < 0 ? '← Previous' : 'Next →');
  viewer.replaceChildren(
    el('header', {},
      el('h2', { id: 'viewer-name' }, `${image.design} · ${image.name}`),
      el('a', { href: image.src, target: '_blank' }, 'Open full size'),
      step(-1), step(1),
      el('button', { type: 'button', onclick: () => viewer.close() }, 'Close')),
    el('div', { className: 'whole-picture', tabIndex: -1 }, el('img', { src: image.src, alt: `${image.design}, ${image.name}` })));
  viewer.onkeydown = e => {
    if (e.ctrlKey || e.altKey || e.metaKey) return;
    const next = at + ({ ArrowLeft: -1, ArrowRight: 1 }[e.key] ?? 0);
    if (next !== at && all[next]) view(all, next);
  };
  viewer.onclose = () => $(`[data-src="${CSS.escape(image.src)}"]`)?.focus();
  if (!viewer.open) viewer.showModal();
  $('.whole-picture', viewer).focus();
}

// ---- One decision point ----

const matches = (idea, vote, by) => (by === 'all' || idea.contributor === by)
  && (vote === 'all' || (voteOf(idea.tag) ?? 'none') === vote);

function draw() {
  if (location.hash.slice(1) === DESIGNS && S.designs.length) return drawDesigns();
  point = S.points.find(p => p.id === location.hash.slice(1)) ?? S.points[0];
  document.title = `${point.id} ${point.short} · Review desk`;
  const decided = point.stage.startsWith('decided');
  const decisions = S.decisions.filter(d => d.point === point.id);
  const [, help, kind] = STAGES[point.stage] ?? [null, 'You can still vote here, decide again, or reopen it by picking another stage.', null];
  const prompt = `Read AGENTS.md. Do ${kind} Brainstorming on ${point.id}.`;
  const people = [...new Set(point.ideas.map(i => i.contributor))].sort();
  if (!people.includes(filter.by)) filter.by = 'all';

  const copy = el('button', { type: 'button', onclick: async () => {
    try { await navigator.clipboard.writeText(prompt); copy.textContent = 'Copied'; }
    catch { copy.replaceWith(el('code', {}, prompt)); }
  } }, 'Copy the prompt for an agent');

  $('#main').replaceChildren(el('div', { className: 'point' },
    el('h2', {}, point.question),
    el('div', {},
      el('div', { className: 'stages', role: 'group', 'aria-label': 'Stage' },
        Object.entries(STAGES).map(([stage, [label]]) => el('button', {
          type: 'button', 'aria-pressed': stage === point.stage, onclick: () => stage !== point.stage && moveTo(stage),
        }, label)),
        el('button', { type: 'button', 'aria-pressed': decided, onclick: () => decide() }, 'Decided')),
      el('p', { className: 'help' }, el('span', { className: 'quiet' }, help), kind && copy),
      point.stage === 'refinement' && el('p', { id: 'no-votes', className: 'warn' },
        "You haven't voted or commented here yet, so agents have nothing to work from.")),
    decisions.length ? el('div', { className: 'settled' }, decisions.map(d =>
      el('p', { className: d.stands ? '' : 'gone', html: `<strong>${d.number}${d.part ? ', in part' : ''}</strong>. ${d.html}` }))) : null,
    el('div', { className: 'whole' },
      el('label', { htmlFor: 'whole' }, 'Your comment on the whole point'),
      commentBox(point.id, { id: 'whole', placeholder: 'For example, what all of these are missing' })),
    point.comments.length ? el('details', {}, el('summary', {}, `What you said earlier about this point (${point.comments.length})`),
      point.comments.map(c => el('p', { className: 'said' }, `${c.text} `, el('span', { className: 'tag' }, `in ${c.contributor}'s file`)))) : null,
    el('div', { className: 'filters' },
      [['all', 'All'], ['none', 'Not voted'], ['up', 'Upvoted'], ['down', 'Downvoted']].map(([vote, label]) => el('button', {
        type: 'button', 'data-count': vote, 'data-label': label, 'aria-pressed': filter.vote === vote,
        onclick: () => { filter.vote = vote; drawGrid(); },
      })),
      el('select', { 'aria-label': 'Contributor', onchange: e => { filter.by = e.target.value; drawGrid(); } },
        el('option', { value: 'all' }, 'Everybody'), people.map(who => el('option', { value: who, selected: who === filter.by }, who))),
      el('button', { type: 'button', className: 'main', onclick: () => decide() }, decided ? 'Decide again…' : 'Make the final decision…')),
    el('div', { className: 'grid', id: 'grid' }),
    S.warnings.length ? el('details', { className: 'problems' },
      el('summary', {}, `Problems in the contributors' files (${S.warnings.length})`),
      el('ul', {}, S.warnings.map(w => el('li', {}, w)))) : null));
  drawGrid();
}

// The list stays as it is while you vote, so that nothing vanishes under the mouse.
function drawGrid() {
  shown = point.ideas.filter(i => matches(i, filter.vote, filter.by));
  $('#grid').replaceChildren(...(shown.length ? shown.map(card) : [el('p', { className: 'quiet' }, 'No ideas here.')]));
  for (const b of document.querySelectorAll('[data-count]')) b.setAttribute('aria-pressed', b.dataset.count === filter.vote);
  paint();
}

async function moveTo(stage) {
  if (point.stage.startsWith('decided') && !await ask(`Reopen ${point.id}?`,
    'The decision will be marked as reopened in DECIDED.md, and agents will no longer go by it.', 'Reopen')) return;
  change('stage', { point: point.id, stage });
}

function ask(title, text, yes) {
  return new Promise(done => {
    asker.replaceChildren(el('h2', {}, title), el('p', {}, text), el('div', { className: 'buttons' },
      el('button', { type: 'button', onclick: () => asker.close() }, 'Cancel'),
      el('button', { type: 'button', className: 'main', onclick: () => asker.close('yes') }, yes)));
    asker.returnValue = '';
    asker.onclose = () => done(asker.returnValue === 'yes');
    asker.showModal();
  });
}

// ---- One idea ----

function read(idea) {
  flush();
  reading = idea;
  const at = shown.indexOf(idea);
  const step = by => el('button', { type: 'button', disabled: !shown[at + by], onclick: () => read(shown[at + by]) }, by < 0 ? '← Previous' : 'Next →');
  reader.replaceChildren(
    el('header', {},
      el('p', { className: 'tag' }, `${idea.tag} · ${at + 1} of ${shown.length}`),
      step(-1), step(1),
      el('button', { type: 'button', onclick: () => reader.close() }, 'Close')),
    el('div', { className: 'pages' + (idea.images.length ? '' : ' words'), tabIndex: -1 },
      idea.images.length ? el('div', { className: 'pictures' }, idea.images.map(i => el('figure', {}, picture(i),
        el('figcaption', {}, el('a', { href: i.src, target: '_blank' }, i.crop ? 'Open the whole sheet' : 'Open full size'))))) : null,
      el('div', { className: 'prose' },
        el('h2', { id: 'reader-name' }, idea.name),
        el('div', { className: 'prose-body', html: idea.html }),
        idea.favourite ? el('div', {}, el('h3', {}, `★ ${idea.contributor}'s favourite`), el('p', { html: idea.favourite })) : null,
        idea.reviews.length ? el('div', {}, el('h3', {}, 'What the other agents say'), idea.reviews.map(r =>
          el('div', {}, el('p', {}, el('strong', {}, r.by), r.shared ? ` on ${r.shared}, together` : ''),
            el('ul', {}, r.said.map(s => el('li', {}, el('em', {}, s.head + ': '), el('span', { html: s.html }))))))) : null,
        S.rest[idea.file] ? el('details', { className: 'rest' },
          el('summary', {}, `Notes for ${idea.contributor}'s whole file: ${S.rest[idea.file].map(part => part.name).join(', ')}`),
          S.rest[idea.file].map(part => el('div', {}, el('h4', {}, part.name), el('div', { className: 'prose-body', html: part.html })))) : null,
        el('p', {}, el('a', { href: '/doc/' + idea.file, target: '_blank' }, `Open ${idea.contributor}'s whole file`)))),
    el('footer', {},
      voteButtons(idea.tag),
      el('div', { className: 'comment' },
        el('label', { htmlFor: 'comment' }, 'Your comment'),
        commentBox(idea.tag, { id: 'comment', placeholder: 'What to keep, what to change' })),
      el('button', { type: 'button', className: 'main', onclick: () => { reader.close(); decide(idea); } }, 'Choose as final…')));
  paint();
  if (!reader.open) reader.showModal();
  $('.pages', reader).focus();
}
reader.addEventListener('close', () => {
  flush();
  $(`[data-card="${CSS.escape(reading.tag)}"] .open`)?.focus();
});
reader.addEventListener('keydown', e => {
  if (e.target.matches('textarea') || e.ctrlKey || e.altKey || e.metaKey) return;
  const at = shown.indexOf(reading), next = { ArrowLeft: shown[at - 1], ArrowRight: shown[at + 1] }[e.key];
  if (next) read(next);
  else if (e.key === 'u') setVote(reading.tag, 'up');
  else if (e.key === 'd') setVote(reading.tag, 'down');
});

// ---- The final decision ----

function decide(idea) {
  const rank = i => ({ up: 0, down: 2 }[voteOf(i.tag)] ?? 1);
  const list = [...point.ideas].sort((a, b) => (b === idea) - (a === idea) || rank(a) - rank(b));
  const boxes = list.map(i => el('input', { type: 'checkbox', value: i.tag, checked: i === idea, onchange: preview }));
  const words = el('textarea', { id: 'words', rows: 3, oninput: preview, placeholder: 'For example: Laika, but smaller, and she never speaks' });
  const part = el('input', { type: 'checkbox' , onchange: preview });
  const says = el('div', { className: 'preview', role: 'status' });
  const record = el('button', { type: 'button', className: 'main', onclick: async () => {
    record.disabled = true;
    const result = await change('decide', data());
    if (result === true) decider.close(); else { says.textContent = result; record.disabled = false; }
  } }, 'Record the decision');
  const data = () => ({ point: point.id, picks: boxes.filter(b => b.checked).map(b => b.value), words: words.value, closes: !part.checked });
  let asked = 0;
  async function preview() {
    const mine = ++asked, d = data();
    const empty = !d.picks.length && !d.words.trim();
    if (empty) { record.disabled = true; says.textContent = 'Choose at least one idea, or write what you decide.'; return; }
    try {
      const { number, html } = await call('preview', d);
      if (mine !== asked) return;
      says.replaceChildren(el('p', { className: 'quiet' }, part.checked ? 'DECIDED.md will say this, and the point stays open:' : 'DECIDED.md will say this, and the point is closed:'),
        el('p', { html: `<strong>${number}</strong>. ${html}` }));
      record.disabled = false;
    } catch (e) { if (mine === asked) { says.textContent = e.message; record.disabled = true; } }
  }
  decider.replaceChildren(
    el('h2', { id: 'decide-title' }, `Final decision on ${point.id}: ${point.question}`),
    el('div', {}, el('p', {}, el('strong', {}, 'Which ideas?'), ' Pick several to combine them, or none if you only want your own words.'),
      el('div', { className: 'picks' }, list.map((i, n) => el('label', {}, boxes[n], i.name,
        voteOf(i.tag) === 'up' ? el('b', {}, '▲') : null, el('span', { className: 'tag' }, i.tag))))),
    el('div', {}, el('label', { htmlFor: 'words' }, 'In your words'), words),
    el('label', { className: 'part' }, part, 'This settles only part of the point'),
    says,
    el('div', { className: 'buttons' }, el('button', { type: 'button', onclick: () => decider.close() }, 'Cancel'), record));
  preview();
  decider.showModal();
}

// ---- Start ----

// The list of points scrolls by itself, so the current one can be out of sight.
const showCurrent = () => $('#points [aria-current]')?.scrollIntoView({ block: 'nearest', inline: 'nearest' });

const onPanels = () => location.hash.startsWith('#panels');
function tabs() {
  $('#tab-ideas').toggleAttribute('aria-current', !onPanels());
  $('#tab-panels').toggleAttribute('aria-current', onPanels());
}
function route() {
  tabs();
  if (onPanels()) return showPanels();
  leavePanels();
  draw();
}
$('#commit').addEventListener('click', () => onPanels() ? commitPanels() : change('commit', {}));
addEventListener('hashchange', async () => {
  await flush();
  if (reader.open) reader.close();
  if (viewer.open) viewer.close();
  filter.vote = 'all';
  const same = onPanels() && panelsShowing();
  route();
  if (!same) scrollTo(0, 0);
  showCurrent();
});
call('state').then(answer => { S = answer; route(); showCurrent(); }, e => {
  $('#main').replaceChildren(el('p', { className: 'warn' }, e.message));
});
