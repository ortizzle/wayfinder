/* The Phantom Tollbooth chapter reviews, chapters 1–10. One short draft unit
   per chapter, shelved as one book in chapter order. The rules pinned here
   are the ones a chapter review lives or dies by: drafts in the file, chapter
   order on the shelf (Ch. 10 after Ch. 9, not after Ch. 1), no review reaching
   past its own chapter, every question standalone, answers spread across the
   slots, order questions stored in order, and a full round plus the deck.
   Usage: node tools/test_ptb_a.js 8414 */
const { chromium } = require('playwright');
const PORT = process.argv[2] || 8414;
const CH = [1,2,3,4,5,6,7,8,9,10];
const pad = n => String(n).padStart(2,'0');

// Where each tell first appears in the book. Written here independently of
// the builder's own list, so a builder that forgets a word is still caught.
const TELL_FIRST = {
  'tock': 2, 'whether man': 2, 'doldrums': 2, 'lethargarian': 2, 'watchdog': 2,
  'definition': 3, 'word market': 3, 'synonym': 3, 'connotation': 3,
  'spelling bee': 4, 'humbug': 4, 'balderdash': 4,
  'shrift': 5, 'dungeon': 5, 'million years': 5,
  'faintly': 6, 'macabre': 6, 'rhyme': 6, 'castle in the air': 6, 'princess': 6,
  'azaz': 6, 'mathemagician': 6, 'digitopolis': 6, 'kingdom of wisdom': 6,
  'banquet': 7, 'unabridged': 7, 'square meal': 7, 'eat your words': 7,
  'volunteer': 8,
  'alec': 9, 'bings': 9, 'point of view': 9,
  'chroma': 10, 'orchestra': 10, 'symphony': 10, '5:23': 10,
  // Never in 1–10.
  'dischord': 11, 'dynne': 11, 'soundkeeper': 11, 'kakofonous': 11,
  'island of conclusions': 13, 'canby': 13, 'dodecahedron': 14,
  'everpresent': 15, 'wordsnatcher': 15, 'trivium': 15, 'demon': 15,
  'senses taker': 16, 'mountains of ignorance': 15, 'gelatinous': 15,
};
// Each order question, by its chapter, must be stored in this sequence.
const ORDER = {
  1: [/comes home/i, /package/i, /builds the tollbooth/i, /drives through/i],
  2: [/whether man/i, /gray/i, /tock arrives/i, /starts thinking/i],
  6: [/prince/i, /two cities/i, /brothers argue/i, /castle in the air/i],
  10: [/meets chroma/i, /goes to sleep/i, /starts the orchestra/i, /run wild/i],
};
const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

(async () => {
  const b = await chromium.launch({executablePath: process.env.CHROMIUM_PATH || '/opt/pw-browsers/chromium'});
  const p = await b.newPage({viewport:{width:390,height:844}});
  const errs = []; p.on('pageerror', e => errs.push(String(e.message)));
  await p.goto(`http://localhost:${PORT}/index.html`, {waitUntil:'networkidle'});
  await p.evaluate(() => (typeof booted !== 'undefined' ? booted : null));
  const out = []; const ck = (n, ok, got) => out.push({n, ok: !!ok, got});

  const files = CH.map(c => `content/phantom-tollbooth-c${pad(c)}.json`);
  const raw = await p.evaluate(async (files) => {
    const res = [];
    for (const f of files) {
      const j = await (await fetch('./' + f, {cache:'no-store'})).json();
      res.push(Object.values(j.records)[0]);
    }
    return res;
  }, files);

  // The files themselves: drafts, book units, the shared conventions.
  const now = Date.now();
  ck('all ten ship status:draft', raw.every(u => u.status === 'draft'), raw.map(u => u.status));
  ck('ids, titles and classId follow the shared convention',
     raw.every((u, i) => u.id === 'unit-ptb-c' + pad(CH[i]) && u.classId === 'english'
       && new RegExp('^The Phantom Tollbooth · Ch\\. ' + CH[i] + ': ').test(u.title)),
     raw.map(u => [u.id, u.title]));
  ck('book:true, libv 1, quarter 2, no order, round = question count',
     raw.every(u => u.book === true && u.libv === 1 && u.quarter === 2 && u.order === undefined
       && u.round === u.questions.length), raw.map(u => [u.book, u.libv, u.quarter, u.order, u.round]));
  ck('updatedAt stamped in the past, never ahead',
     raw.every(u => u.updatedAt < now - 3600e3 && u.updatedAt > now - 24*3600e3), raw.map(u => u.updatedAt));
  ck('short: 5–7 cards and 6–8 questions per chapter',
     raw.every(u => u.cards.length >= 5 && u.cards.length <= 7 && u.questions.length >= 6 && u.questions.length <= 8),
     raw.map(u => [u.cards.length, u.questions.length]));
  ck('every block is flagged added (built from the novel, no class material)',
     raw.every(u => [u.summary, u.why, u.parentNote, u.nextUp, ...u.objectives, ...u.cards, ...u.questions]
       .every(x => x.from === 'added')), null);
  ck('every parentNote says it is built from the novel with no class material',
     raw.every(u => /novel itself/.test(u.parentNote.text) && /no class material/.test(u.parentNote.text)), null);

  for (const [i, u] of raw.entries()) {
    const c = CH[i];
    const { title, ...rest } = u;
    const blob = JSON.stringify(rest).toLowerCase();
    const hits = Object.entries(TELL_FIRST).filter(([t, first]) => first > c
      && new RegExp('(?<![a-z])' + esc(t) + '(?:s|es)?(?![a-z])').test(blob)).map(([t]) => t);
    const laterCh = [];
    for (let m = c + 1; m <= 22; m++) if (new RegExp('(chapter|ch\\.)\\s*' + m + '\\b').test(blob)) laterCh.push(m);
    ck(`Ch. ${c}: nothing reaches past chapter ${c}`, !hits.length && !laterCh.length, {hits, laterCh});

    const qs = u.questions;
    const mc = qs.filter(q => q.kind !== 'order');
    ck(`Ch. ${c}: 4 unique options with a valid answer, all three levels, answers in 3+ slots`,
       qs.every(q => q.opts.length === 4 && new Set(q.opts).size === 4 && q.ans >= 0 && q.ans < 4)
       && [1,2,3].every(l => qs.some(q => q.lv === l))
       && new Set(mc.map(q => q.ans)).size >= 3,
       {slots: mc.map(q => q.ans), lv: qs.map(q => q.lv)});
    const seen = qs.map(q => [q.q, ...q.opts, ...q.steps, q.ex.main].join(' ')).join(' ');
    ck(`Ch. ${c}: no back-references, no positional references, no stem holding its answer`,
       !qs.some(q => /^(the|that|this) same\b/i.test(q.q))
       && !/\b(all|none) of the above\b|\b(first|second|third|last) (option|choice)\b/i.test(seen)
       && !mc.some(q => q.q.toLowerCase().includes(q.opts[q.ans].toLowerCase())), null);
    ck(`Ch. ${c}: bold-first defs, exactly one Ponder card, 3–6 steps, bold ex.main, no exclamation marks`,
       u.cards.every(k => k.def.startsWith('**'))
       && u.cards.filter(k => /^Ponder:/.test(k.term)).length === 1
       && qs.every(q => q.steps.length >= 3 && q.steps.length <= 6 && q.ex.main.startsWith('**'))
       && !JSON.stringify(u).includes('!'), null);
    for (const q of qs.filter(q => q.kind === 'order')) {
      const want = ORDER[c];
      ck(`Ch. ${c}: the order question is stored in the right order with ans 0`,
         want && q.ans === 0 && want.every((re, k) => re.test(q.opts[k])), q.opts);
    }
  }
  ck('order questions on chapters 1, 2, 6 and 10',
     [1,2,6,10].every(c => raw[c-1].questions.some(q => q.kind === 'order')), null);

  // Seed as approved so the student side can see them, then check the shelf.
  const shelf = await p.evaluate((units) => {
    for (const u of units) DATA.records[u.id] = Object.assign({}, u, {status:'approved', updatedAt: Date.now() - 1000});
    saveLocal();
    const sh = shelvesFor('english');
    const book = sh.shelves.find(s => s.name === 'The Phantom Tollbooth');
    return { order: book ? book.units.map(u => u.id) : null,
             loose: sh.loose.filter(u => /ptb/.test(u.id)).map(u => u.id) };
  }, raw);
  ck('one spine, chapters 1 to 10 in numeric order (10 after 9)',
     JSON.stringify(shelf.order) === JSON.stringify(CH.map(c => 'unit-ptb-c' + pad(c))), shelf.order);
  ck('no Phantom Tollbooth unit is loose', shelf.loose.length === 0, shelf.loose);

  const clock = await p.evaluate(() => {
    go('shelf', {classId:'english', series:'The Phantom Tollbooth', open:'unit-ptb-c05'});
    const oc = document.getElementById('shelfopen');
    return { opened: oc ? /Short Shrift/.test(oc.textContent) : false,
             clock: /Beat the clock/.test(document.getElementById('screen').textContent) };
  });
  ck('the opened card is Ch. 5, and there is no Beat the clock on a book unit',
     clock.opened && !clock.clock, clock);

  for (const c of [1, 2, 6, 9, 10]) {
    const id = 'unit-ptb-c' + pad(c);
    const r = await p.evaluate(async ({id}) => {
      quizState = null;
      go('quiz', {unitId:id, classId:'english'});
      let guard = 0;
      const ord = [];
      while (view === 'quiz' && guard++ < 40) {
        const opts = [...document.querySelectorAll('#screen .opt:not([disabled])')];
        if (opts.length) for (const o of opts) { o.click(); await new Promise(r=>setTimeout(r,4)); }
        await new Promise(r => setTimeout(r, 8));
        const next = document.querySelector('#screen .btn-primary, #screen .explain.go-on');
        if (next) { next.click(); await new Promise(r=>setTimeout(r,8)); continue; }
        if (!opts.length) break;
      }
      document.querySelectorAll('.modal-bg, .modal').forEach(m => m.remove());
      const log = all('log').find(l => l.unitId === id);
      go('cards', {unitId:id, classId:'english'});
      let seen = 0, g2 = 0;
      while (view === 'cards' && g2++ < 20) {
        const nx = document.querySelector('#screen .btn-primary');
        if (!nx) break; nx.click(); seen++;
        await new Promise(r => setTimeout(r, 6));
      }
      return { logged: !!log, total: log && log.total, n: DATA.records[id].questions.length,
               seen, cards: DATA.records[id].cards.length };
    }, {id});
    ck(`Ch. ${c}: one round covers the whole chapter and logs, and the deck walks to the end`,
       r.logged && r.total === r.n && r.seen >= r.cards - 1, r);
  }

  out.forEach(r => console.log((r.ok ? '  ok ' : 'FAIL ') + r.n + (r.ok ? '' : ' → ' + JSON.stringify(r.got).slice(0,300))));
  console.log(out.every(r=>r.ok) ? `ALL PASS (${out.length})` : 'FAILURES');
  console.log('page errors:', errs.length ? errs.slice(0,10) : 'none');
  await b.close();
  if (!out.every(r=>r.ok) || errs.length) process.exit(1);
})();
