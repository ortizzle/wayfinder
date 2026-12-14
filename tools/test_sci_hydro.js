/* Unit 4 · Hydrosphere Study Test (unit-sci-hydro), built from the Hydrosphere
   study guide for the 12/15 test. Pins: the library entry, the live and prep
   flags, the Unit 4 science shelf, every topic on the guide by its teaching,
   the two added cards, no graded reuse of the guide's own scenarios, option
   shape and answer spread, the order question stored in order, the sort set
   with a clean pass, a full round, the deck, and a mark and name sweep. */
const { chromium } = require('playwright');
const PORT = process.argv[2] || 8427;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({viewport:{width:390,height:844}});
  const errs = []; p.on('pageerror', e => errs.push(String(e.message)));
  await p.goto(`http://localhost:${PORT}/index.html`, {waitUntil:'networkidle'});
  await p.evaluate(() => (typeof booted !== 'undefined' ? booted : null));
  const out = []; const ck = (n, ok, got) => out.push({n, ok: !!ok, got});
  const f = await p.evaluate(async () => {
    const j = await (await fetch('./content/science-hydrosphere.json', {cache:'no-store'})).json();
    const u = j.records['unit-sci-hydro']; DATA.records[u.id] = u; saveLocal();
    return {u, inLib: CONTENT_LIBRARY.includes('content/science-hydrosphere.json'),
            live: liveUnit(u) && !drafts().some(x => x.id === u.id), past: u.updatedAt < Date.now() - 3600e3,
            shelf: shelvesFor('science').shelves.map(s => ({name: s.name, parts: s.lessons.map(x => x.id)}))};
  });
  const u = f.u;
  ck('listed in CONTENT_LIBRARY, no status, live', f.inLib && !('status' in u) && f.live, f.inLib);
  ck('science, prep, quarter 2, libv 1, round 12, stamped in the past',
     u.classId === 'science' && u.prep === true && u.quarter === 2 && u.libv === 1 && u.round === 12 && f.past);
  ck('shelves as Unit 4 under Science', f.shelf.some(s => s.name === 'Unit 4' && s.parts.includes('unit-sci-hydro')), f.shelf);
  ck('at least 14 cards and 24 questions, all three levels',
     u.cards.length >= 14 && u.questions.length >= 24 && [1,2,3].every(l => u.questions.some(q => q.lv === l)));
  const cards = u.cards.map(c => c.term + ' ' + c.def + ' ' + (c.hint || '')).join(' \n ');
  const topics = [/all of Earth.s water/i, /dissolved salts/i, /29%/, /97\.5%/, /glaciers and ice caps/i,
    /lakes, rivers and some groundwater/i, /watershed/i, /every person/i, /indirect/i, /Sun and Earth.s gravity|Sun.s heat/i,
    /transpiration/i, /sublimation/i, /deposition/i, /condensation/i, /infiltration/i, /runoff/i, /precipitation/i,
    /more complex than a simple circle/i, /same amount of water/i];
  ck('every guide topic is taught on a card', topics.every(r => r.test(cards)), topics.filter(r => !r.test(cards)).map(String));
  const added = u.cards.filter(c => c.from === 'added').map(c => c.term);
  ck('aquifer and saturated ground are cards flagged added', added.includes('Aquifer') && added.includes('Saturated ground'), added);
  const graded = u.questions.map(q => [q.q, ...q.opts].join(' ')).join(' \n ');
  const guide = /glacier flows|melted water from a glacier|Everest|comet|shower|cloud moves to/i;
  ck('no graded stem or option reuses the guide\'s own scenarios', !guide.test(graded), (graded.match(guide) || [])[0]);
  const mc = u.questions.filter(q => q.kind === 'mc');
  ck('four unique options and answers in all four slots',
     u.questions.every(q => q.opts.length === 4 && new Set(q.opts).size === 4) && [0,1,2,3].every(i => mc.some(q => q.ans === i)));
  ck('no stem leans on a sibling, no positional reference',
     u.questions.every(q => !/^(the same|that same|this same)\b/i.test(q.q) && !/\b(all|none) of the above\b/i.test(q.q + q.opts.join(' '))));
  const ans = q => q.opts[q.ans];
  ck('least fresh water is soil and the atmosphere; most is ice',
     mc.some(q => /LEAST/.test(q.q) && ans(q) === 'Soil and the atmosphere') && mc.some(q => /MOST of Earth.s fresh/.test(q.q) && ans(q) === 'Glaciers and ice caps'));
  ck('vapor straight to ice is deposition, ice straight to vapor is sublimation',
     mc.some(q => /car window/.test(q.q) && ans(q) === 'Deposition') && mc.some(q => /without ever melting/.test(q.q) && ans(q) === 'Sublimation'));
  const ord = u.questions.find(q => q.kind === 'order');
  ck('the order question is stored evaporate, condense, fall, run off', ord && ord.ans === 0 &&
     /evaporat/.test(ord.opts[0]) && /condens/.test(ord.opts[1]) && /precipitation/.test(ord.opts[2]) && /runs off/.test(ord.opts[3]));

  const s = (u.sorts || [])[0];
  ck('one sort set, 12 items, both buckets, a why on each', s && s.items.length === 12 &&
     s.items.some(i => i.k === 'a') && s.items.some(i => i.k === 'b') && s.items.every(i => i.why));
  const sorted = await p.evaluate((sid) => {
    sortState = null; go('sort', {unitId:'unit-sci-hydro', classId:'science', sortId:sid});
    const s = DATA.records['unit-sci-hydro'].sorts.find(x => x.id === sid);
    const dealt = sortState.queue.length; let guard = 0;
    while (sortState.queue.length && guard++ < 40) {
      if (sortState.verdict) { [...document.querySelectorAll('#screen .btn')].find(b => /Got it/.test(b.textContent)).click(); continue; }
      const it = s.items[sortState.queue[0]];
      const btns = [...document.querySelectorAll('#screen .sortbtns .btn')];
      (it.k === 'a' ? btns[0] : btns[1]).click();
    }
    const log = all('log').find(l => l.mode === 'sort' && l.unitId === 'unit-sci-hydro');
    return {dealt, left: sortState.queue.length, correct: log && log.correct, xp: log && log.xp};
  }, s && s.id);
  ck('a clean sort pass logs 12 × 3 XP', sorted.dealt === 12 && sorted.left === 0 && sorted.correct === 12 && sorted.xp === 36, sorted);

  const quiz = await p.evaluate(async () => {
    quizState = null; go('quiz', {unitId:'unit-sci-hydro', classId:'science'});
    let guard = 0;
    while (view === 'quiz' && guard++ < 120) {
      const isOrder = /Tap the events in the order/.test(document.getElementById('screen').textContent) && !document.querySelector('#screen .explain');
      if (isOrder) {
        let g2 = 0;
        while (g2++ < 8) { const o = document.querySelector('#screen .opt:not(.picked):not([disabled])'); if (!o) break; o.click(); await new Promise(r => setTimeout(r, 4)); }
        const l2 = [...document.querySelectorAll('#screen .btn')].find(x => /Lock it in/.test(x.textContent));
        if (l2) l2.click(); await new Promise(r => setTimeout(r, 8)); continue;
      }
      const orderBtns = [];
      const opts = [...document.querySelectorAll('#screen .opt:not([disabled])')];
      if (opts.length) { opts[0].click(); await new Promise(r => setTimeout(r, 6)); }
      else if (orderBtns.length) for (const o of orderBtns) { o.click(); await new Promise(r => setTimeout(r, 3)); }
      await new Promise(r => setTimeout(r, 8));
      const next = document.querySelector('#screen .btn-primary, #screen .explain.go-on');
      if (next) { next.click(); await new Promise(r => setTimeout(r, 8)); continue; }
      if (!opts.length && !orderBtns.length) break;
    }
    document.querySelectorAll('.modal-bg, .modal').forEach(m => m.remove());
    const l = all('log').find(x => x.unitId === 'unit-sci-hydro' && x.mode === 'quiz');
    return {logged: !!l, total: l && l.total};
  });
  ck('a full quiz round of 12 completes and logs', quiz.logged && quiz.total === 12, quiz);
  const deck = await p.evaluate(async () => {
    go('cards', {unitId:'unit-sci-hydro', classId:'science'});
    const total = cardState.order.length; let seen = 0;
    while (cardState && cardState.unitId === 'unit-sci-hydro' && seen < 40) {
      const knew = [...document.querySelectorAll('button')].find(b => /Knew it/.test(b.textContent));
      if (!knew) break; seen++; knew.click(); await new Promise(r => setTimeout(r, 5));
    }
    return {seen, total};
  });
  ck('the whole deck walks to the end', deck.total >= 14 && deck.seen === deck.total, deck);
  const whole = JSON.stringify(u);
  ck('no mark, score, email or title-and-name in the shipped record',
     !/\b\d+\s*(\/|out of)\s*\d+\b|\bscored?\b|she got|@|\b(Mr|Mrs|Ms|Dr)\.\s/i.test(whole.replace(/\d{1,2}\/\d{1,2}/g, '')));
  out.forEach(r => console.log((r.ok ? ' ok ' : 'FAIL ') + r.n + (r.ok ? '' : ' -> ' + JSON.stringify(r.got).slice(0, 300))));
  console.log(out.every(r => r.ok) ? 'ALL PASS' : 'FAILURES');
  console.log('page errors:', errs.length ? errs.slice(0, 10) : 'none');
  await b.close();
  if (!out.every(r => r.ok) || errs.length) process.exit(1);
})();
