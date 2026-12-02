/* The Phantom Tollbooth chapter reviews, chapters 11–20 (build_ptb_b.py).
   Pins the shape every chapter shares, a spoiler sweep per chapter with its
   OWN tells list (independent of the builder's, so a builder that forgets a
   word is still caught), the order questions stored in order, answers spread
   across slots, the shelf in numeric chapter order (stub Ch. 2 and Ch. 9 units
   prove 2 < 9 < 11 sorts numerically, not as text), and a full round plus the
   deck on several chapters.  Run: node tools/test_ptb_b.js 8415 */
const { chromium } = require('playwright');
const PORT = process.argv[2] || 8415;
const CH = [11,12,13,14,15,16,17,18,19,20];
const pad = n => String(n).padStart(2, '0');

/* Tells that first appear in chapter N. Chapter N must contain none from a
   later chapter. Written separately from the builder on purpose. */
const TELLS = {
  12: ['Soundkeeper', 'fortress', 'vault'],
  13: ['Canby', 'Conclusions', 'admits'],
  14: ['Dodecahedron', 'Mathemagician', 'mine '],
  15: ['subtraction', 'infinity', 'giant pencil'],
  16: ['Wordsnatcher', '.58', 'agree to disagree', 'agreed to disagree'],
  17: ['Trivium', 'Gelatinous', 'Insincerity', 'eight hundred years'],
  18: ['Senses Taker', 'fantasy', 'Castle in the Air', 'princesses Rhyme'],
  19: ['Threadbare', 'Exaggeration', 'army of Wisdom', 'was impossible'],
  20: ['vanished', 'note has been left', 'other children'],
};
/* The correct first event of each chapter's order question. */
const FIRST_EVENT = {
  11: /conduct the sunrise/, 12: /without a sound/, 13: /fire the cannon/,
  14: /splits three ways/, 15: /subtraction stew/, 16: /\.58/,
  17: /Trivium/, 18: /questions the travelers/, 19: /Tock lands/, 20: /drives home/,
};

(async () => {
  const b = await chromium.launch({executablePath: process.env.CHROMIUM_PATH || '/opt/pw-browsers/chromium'});
  const p = await b.newPage({viewport:{width:390,height:844}});
  const errs = []; p.on('pageerror', e => errs.push(String(e.message)));
  await p.goto(`http://localhost:${PORT}/index.html`, {waitUntil:'networkidle'});
  const out = []; const ck = (n, ok, got) => out.push({n, ok: !!ok, got});

  const raw = await p.evaluate(async (CH) => {
    const r = {};
    for (const n of CH) {
      const f = 'phantom-tollbooth-c' + String(n).padStart(2, '0');
      const j = await (await fetch(`./content/${f}.json`, {cache:'no-store'})).json();
      r[n] = Object.values(j.records)[0];
    }
    return r;
  }, CH);

  /* ---------------- shape, flags and provenance */
  const shapeBad = [];
  for (const n of CH) {
    const u = raw[n];
    const ok = u.id === 'unit-ptb-c' + pad(n)
      && new RegExp('^The Phantom Tollbooth · Ch\\. ' + n + ': \\S').test(u.title)
      && u.classId === 'english' && u.status === 'draft' && u.book === true
      && u.libv === 1 && u.quarter === 2 && u.order === undefined
      && u.round === u.questions.length
      && u.cards.length >= 5 && u.cards.length <= 7
      && u.questions.length >= 6 && u.questions.length <= 8
      && u.updatedAt < Date.now() - 2 * 3600e3 && u.updatedAt > Date.now() - 48 * 3600e3;
    if (!ok) shapeBad.push(n);
  }
  ck('all ten: id, title, english, draft, book, libv 1, quarter 2, no order, round = questions, 5–7 cards, 6–8 questions, stamped in the past', !shapeBad.length, shapeBad);
  ck('capstone on chapter 20 only', CH.filter(n => raw[n].capstone).join() === '20', CH.filter(n => raw[n].capstone));
  ck('exactly one Ponder card per chapter',
     CH.every(n => raw[n].cards.filter(c => /^Ponder:/.test(c.term)).length === 1), null);
  ck('every block is from:added', CH.every(n => {
    const u = raw[n];
    return u.cards.every(c => c.from === 'added') && u.questions.every(q => q.from === 'added')
      && ['summary','why','parentNote','nextUp'].every(k => u[k].from === 'added')
      && u.objectives.every(o => o.from === 'added');
  }), null);
  ck('every parentNote says it is built from the novel with no class material',
     CH.every(n => /built from the novel/.test(raw[n].parentNote.text) && /no class material/.test(raw[n].parentNote.text)), null);
  ck('chapter 20\'s note says approve only once she has finished the book',
     /finished the book/.test(raw[20].parentNote.text), raw[20].parentNote.text.slice(0, 120));
  ck('nothing is quoted: no passage on any question', CH.every(n => raw[n].questions.every(q => !q.passage)), null);
  ck('all three levels in every chapter', CH.every(n => [1,2,3].every(l => raw[n].questions.some(q => q.lv === l))), null);
  ck('bold-lead card defs and bold ex.main', CH.every(n => raw[n].cards.every(c => c.def.startsWith('**'))
     && raw[n].questions.every(q => q.ex.main.startsWith('**'))), null);
  ck('3–6 steps on every question', CH.every(n => raw[n].questions.every(q => q.steps.length >= 3 && q.steps.length <= 6)), null);
  ck('no exclamation marks anywhere she reads', CH.every(n => !/!/.test(JSON.stringify([raw[n].cards, raw[n].questions, raw[n].summary]))), null);
  ck('American spelling', CH.every(n => !/colour|favourite|humour|realise|practise|\bgrey\b/i.test(JSON.stringify(raw[n]))), null);

  /* ---------------- question hygiene */
  const mcBad = [], refBad = [], selfBad = [];
  CH.forEach(n => raw[n].questions.forEach(q => {
    if (q.opts.length !== 4 || new Set(q.opts).size !== 4 || q.ans < 0 || q.ans > 3) mcBad.push(n + q.id);
    if (/^\s*(the|that|this) same\b/i.test(q.q) || /\b(all|none) of the above\b|\b(first|second|third|last) (option|choice)\b/i.test(JSON.stringify(q))) refBad.push(n + q.id);
    if (q.kind === 'mc' && q.q.toLowerCase().includes(q.opts[q.ans].toLowerCase())) selfBad.push(n + q.id);
  }));
  ck('four unique options, answer in range', !mcBad.length, mcBad);
  ck('no back-references and no positional references', !refBad.length, refBad);
  ck('no stem contains its own answer', !selfBad.length, selfBad);
  const spread = CH.map(n => new Set(raw[n].questions.filter(q => q.kind === 'mc').map(q => q.ans)).size);
  ck('answers spread over at least three slots in every chapter', spread.every(s => s >= 3), spread);

  /* ---------------- order questions */
  const ordBad = CH.filter(n => {
    const os = raw[n].questions.filter(q => q.kind === 'order');
    return os.length !== 1 || os[0].ans !== 0 || !FIRST_EVENT[n].test(os[0].opts[0]);
  });
  ck('one order question per chapter, stored in the correct order', !ordBad.length, ordBad);

  /* ---------------- spoilers, from this test's own list */
  const spoil = [];
  CH.forEach(n => {
    const blob = JSON.stringify(raw[n]).toLowerCase();
    Object.entries(TELLS).forEach(([ch, ws]) => {
      if (+ch > n) ws.forEach(w => { if (blob.includes(w.toLowerCase())) spoil.push(`Ch.${n} has "${w}" (Ch.${ch})`); });
    });
  });
  ck('no chapter reaches past itself', !spoil.length, spoil);
  ck('the tells list is live: each chapter does carry its own tells',
     Object.entries(TELLS).every(([ch, ws]) => ws.some(w => JSON.stringify(raw[ch]).toLowerCase().includes(w.toLowerCase()))), null);

  /* ---------------- shelf order, with stub Ch. 2 and Ch. 9 */
  const shelf = await p.evaluate(async (CH) => {
    for (const n of CH) {
      const f = 'phantom-tollbooth-c' + String(n).padStart(2, '0');
      const u = Object.values((await (await fetch(`./content/${f}.json`, {cache:'no-store'})).json()).records)[0];
      u.status = 'approved'; u.updatedAt = Date.now() - 1000;
      DATA.records[u.id] = u;
    }
    const stub = (n, t) => ({id:'unit-ptb-stub' + n, type:'unit', updatedAt: Date.now() - 1000,
      classId:'english', status:'approved', book:true, title:`The Phantom Tollbooth · Ch. ${n}: ${t}`,
      cards:[{id:'c0', term:'x', def:'**x**'}], questions:[]});
    DATA.records['unit-ptb-stub2'] = stub(2, 'Beyond Expectations');
    DATA.records['unit-ptb-stub9'] = stub(9, "It's All in How You Look at Things");
    saveLocal();
    const sh = shelvesFor('english').shelves.find(s => s.name === 'The Phantom Tollbooth');
    go('shelf', {classId:'english', series:'The Phantom Tollbooth', open:'unit-ptb-c14'});
    const oc = document.getElementById('shelfopen');
    return {titles: sh ? sh.units.map(u => u.title) : null,
            stops: document.querySelectorAll('#screen .stop').length,
            opened: oc ? oc.textContent.slice(0, 120) : null,
            clock: oc ? /Beat the clock/.test(oc.textContent) : null};
  }, CH);
  const nums = (shelf.titles || []).map(t => +(t.match(/Ch\. (\d+)/) || [])[1]);
  ck('one shelf, numeric chapter order 2 < 9 < 11 … 20',
     nums.join() === [2, 9, ...CH].join(), shelf.titles);
  ck('twelve stops render on the topic map', shelf.stops === 12, shelf.stops);
  ck('the opened card is Ch. 14, with no Beat the clock (book unit)',
     /Ch\. 14/.test(shelf.opened || '') && shelf.clock === false, shelf);

  /* ---------------- full rounds and decks */
  const play = await p.evaluate(async (ids) => {
    const res = {};
    for (const id of ids) {
      quizState = null;
      go('quiz', {unitId:id, classId:'english'});
      let guard = 0, asked = 0;
      while (view === 'quiz' && guard++ < 40) {
        const opts = [...document.querySelectorAll('#screen .opt:not([disabled])')];
        if (opts.length) { asked++; for (const o of opts) { o.click(); await new Promise(r=>setTimeout(r,4)); } }
        await new Promise(r=>setTimeout(r,8));
        const next = document.querySelector('#screen .btn-primary, #screen .explain.go-on');
        if (next) { next.click(); await new Promise(r=>setTimeout(r,8)); continue; }
        if (!opts.length) break;
      }
      const lg = all('log').filter(l => l.unitId === id);
      go('cards', {unitId:id, classId:'english'});
      let seen = 0; guard = 0;
      while (view === 'cards' && guard++ < 30) {
        const nx = document.querySelector('#screen .btn-primary');
        if (!nx) break; nx.click(); seen++;
        await new Promise(r => setTimeout(r, 6));
      }
      res[id] = {logged: lg.length > 0, total: lg.length ? lg[lg.length-1].total : 0,
                 qs: DATA.records[id].questions.length, cards: DATA.records[id].cards.length, seen};
    }
    return res;
  }, ['unit-ptb-c11', 'unit-ptb-c16', 'unit-ptb-c18', 'unit-ptb-c20']);
  Object.entries(play).forEach(([id, r]) => {
    ck(`${id}: a full round serves every question and logs`, r.logged && r.total === r.qs, r);
    ck(`${id}: the deck steps through every card`, r.seen >= r.cards, r);
  });

  out.forEach(r => console.log((r.ok ? ' ok ' : 'FAIL ') + r.n + (r.ok ? '' : ' -> ' + JSON.stringify(r.got).slice(0, 300))));
  console.log(out.every(r => r.ok) ? 'ALL PASS' : 'FAILURES');
  console.log('page errors:', errs.length ? errs.slice(0, 10) : 'none');
  await b.close();
  if (!out.every(r => r.ok) || errs.length) process.exit(1);
})();
