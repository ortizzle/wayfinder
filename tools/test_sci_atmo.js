/* River's Atmosphere test material (Unit 3), the v122 / v190 pattern.

   Two units: the teacher's Atmosphere study guide transcribed VERBATIM as a
   guide unit (paper entry, fixed option order, letter-for-letter with the
   printout, questions 1-29; question 30 is free response and lives on a card),
   and a parallel study test on the same skills with fresh examples, two sort
   sets, a layers order question and two data tables.

   Both ship LIVE (no status) on Chris's 12/2 instruction, so this test seeds
   them exactly as shipped rather than forcing them approved.

   Usage: node tools/serve.js . 8411 &  then  node tools/test_sci_atmo.js 8411 */
const { chromium } = require('playwright');
const PORT = process.argv[2] || 8411;
const PAPER_KEY = 'BABABDBCABABACBDACCAABCAAAADD';   // the teacher's circled answers, Q1..Q29

(async () => {
  const b = await chromium.launch({executablePath: process.env.CHROMIUM_PATH || '/opt/pw-browsers/chromium'});
  const p = await b.newPage({viewport:{width:390,height:844}});
  const errs = []; p.on('pageerror', e => errs.push(String(e.message)));
  await p.goto(`http://localhost:${PORT}/index.html`, {waitUntil:'networkidle'});
  await p.waitForFunction(() => typeof DATA !== 'undefined' && DATA && DATA.records);
  const out = []; const ck = (n, ok, got) => out.push({n, ok: !!ok, got});

  const seed = await p.evaluate(async () => {
    const load = async (f, asShipped) => {
      const j = await (await fetch('./content/' + f, {cache:'no-store'})).json();
      const u = Object.values(j.records).find(r => r.type === 'unit');
      if(!asShipped){ u.status = 'approved'; u.updatedAt = Date.now() - 1000; }
      DATA.records[u.id] = u; return u;
    };
    // Neighbours on the science subject, so "its own shelf" is about coexistence.
    for (const f of ['science-phases-matter.json','science-chem-practice.json','science-chem-test.json',
                     'science-quiz-1.json']) await load(f, false);
    const g = await load('science-atmo-guide.json', true);
    const t = await load('science-atmo-test.json', true);
    saveLocal();
    const blob = u => JSON.stringify(u);
    const sees = u => u.questions.map(q => q.q + ' ' + q.opts.join(' ')).join(' ');
    const BACK = /^\s*(the same|that same|this same|for (that|the) same|using the same|in the same|with the same|same as)\b/i;
    const POS = /\b(the (first|second|third|fourth|last) (option|answer|choice))|\b(all|none|both) of the above\b|\boption [A-D]\b/i;
    return {
      guide: {id:g.id, cls:g.classId, title:g.title, status:g.status, guide:!!g.guide, prep:!!g.prep,
              order:g.order, libv:g.libv, live: liveUnit(g),
              key: g.questions.map(q => 'ABCD'[q.ans]).join(''),
              optCounts: g.questions.map(q => q.opts.length),
              variants: g.questions.filter(q => q.variant && q.variant.opts.length === 4 &&
                                           new Set(q.variant.opts).size === 4).length,
              n: g.questions.length,
              maps: g.questions.filter(q => /^\(The weather map shows/.test(q.q)).length,
              pics: g.questions.filter(q => /^Use the (pictures|four pictures)/.test(q.q)).length,
              q30card: g.cards.some(c => /Impacts of climate change/.test(c.term) && /Sea levels rising/.test(c.def)),
              notes: ['troposphere','high to low','wind speed','barometer','rain gauge','nimbus',
                      'high pressure, nice weather','direction it is moving','stationary does not move',
                      'not greenhouse gases']
                     .filter(s => !blob(g).toLowerCase().includes(s.toLowerCase()))},
      test: {id:t.id, cls:t.classId, title:t.title, status:t.status, prep:!!t.prep, guide:!!t.guide,
             order:t.order, round:t.round, libv:t.libv, n:t.questions.length, live: liveUnit(t),
             ansSpread: [0,1,2,3].map(i => t.questions.filter(q => (q.kind||'mc') === 'mc' && q.ans === i).length),
             four: t.questions.every(q => q.opts.length === 4 && new Set(q.opts).size === 4 && q.ans >= 0 && q.ans < 4),
             steps: t.questions.every(q => q.steps.length >= 3 && q.steps.length <= 6),
             reused: ['Minot','Bismarck','Waco','Rapid City','Alaska'].filter(s => sees(t).includes(s)),
             backref: t.questions.filter(q => BACK.test(q.q)).length + g.questions.filter(q => BACK.test(q.q)).length,
             positional: t.questions.filter(q => POS.test(q.q + ' ' + q.opts.join(' '))).length,
             selfAnswer: t.questions.filter(q => (q.kind||'mc') === 'mc' && q.opts[q.ans].length > 6 &&
                                            q.q.toLowerCase().includes(q.opts[q.ans].toLowerCase())).length,
             ordq: (t.questions.find(q => q.kind === 'order') || {}).opts,
             tables: t.questions.filter(q => q.graph && q.graph.table).length,
             sorts: (t.sorts || []).map(s => s.id + ':' + s.items.length)},
      privacy: [g, t].map(u => blob(u)).join(' ')
    };
  });

  ck('both units: science classId, Unit 3 titles', seed.guide.cls === 'science' && seed.test.cls === 'science' &&
     /^Unit 3 · /.test(seed.guide.title) && /^Unit 3 · /.test(seed.test.title), [seed.guide.title, seed.test.title]);
  ck('both ship live: no status, libv 1, and the app counts them as live',
     seed.guide.status === undefined && seed.test.status === undefined && seed.guide.libv === 1 &&
     seed.test.libv === 1 && seed.guide.live && seed.test.live, [seed.guide.status, seed.test.status]);
  ck('the guide unit carries the teacher\'s key, letter for letter',
     seed.guide.key === PAPER_KEY, {got: seed.guide.key, want: PAPER_KEY});
  ck('29 questions, every one with a four-option rescue variant',
     seed.guide.n === 29 && seed.guide.variants === 29, seed.guide);
  ck('the seven true/false and weather/climate items keep two options, the rest have four',
     seed.guide.optCounts.filter(n => n === 2).length === 7 &&
     seed.guide.optCounts.filter(n => n === 4).length === 22, seed.guide.optCounts);
  ck('the nine map questions say what the map shows; the six picture questions describe each picture',
     seed.guide.maps === 9 && seed.guide.pics === 6, [seed.guide.maps, seed.guide.pics]);
  ck('question 30 (free response) is a card with the key\'s answers', seed.guide.q30card, seed.guide.q30card);
  ck('the teacher\'s margin notes are carried', seed.guide.notes.length === 0, seed.guide.notes);
  ck('guide + prep, order 1', seed.guide.guide && seed.guide.prep && seed.guide.order === 1, seed.guide);

  const fixed = await p.evaluate((uid) => {
    const u = DATA.records[uid];
    quizState = null;
    go('quiz', {unitId: uid, classId: 'science', guideMode: 'work'});
    const shown = [...document.querySelectorAll('#screen .opt')].map(x => x.textContent.trim());
    const q0 = u.questions.find(q => q.opts.length === shown.length &&
      q.opts.every(o => shown.some(s => s.includes(o.slice(0, 20)))));
    return {shown, authored: q0 ? q0.opts : null};
  }, seed.guide.id);
  ck('options render in the authored order, never shuffled',
     fixed.authored && fixed.shown.every((s, i) => s.includes(fixed.authored[i].slice(0, 20))), fixed);

  const grid = await p.evaluate((uid) => {
    quizState = null;
    go('guideentry', {unitId: uid, classId: 'science'});
    const rows = [...document.querySelectorAll('#screen .grow')];
    return {rows: rows.length, letters: rows.map(r => [...r.querySelectorAll('.gopt button')]
      .map(b => b.textContent).join(''))};
  }, seed.guide.id);
  ck('the entry grid renders 29 rows, A/B on the two-choice rows',
     grid.rows === 29 && grid.letters.filter(l => l === 'AB').length === 7 &&
     grid.letters.filter(l => l === 'ABCD').length === 22, grid.letters);

  const graded = await p.evaluate((uid) => {
    const u = DATA.records[uid];
    const wrong = new Set([2, 13, 16, 22, 27]);
    const answers = {};
    u.questions.forEach((q, i) => { answers[q.id] = wrong.has(i) ? (q.ans + 1) % q.opts.length : q.ans; });
    const g = guidePass(u.id); put({...g, answers});
    gradeGuide(u);
    const logs = all('log').filter(l => l.unitId === uid);
    const r = buildRescueUnit(uid);
    return { score: logs.length ? logs[0].correct + '/' + logs[0].total : null, paper: logs.length ? !!logs[0].paper : false,
             misses: all('miss').filter(m => m.unitId === uid).length, view,
             rescue: r ? {n: r.questions.length, allRescue: r.questions.every(q => q._rescue),
                          four: r.questions.every(q => q.opts.length === 4)} : null };
  }, seed.guide.id);
  ck('a 24-of-29 paper pass grades, logs as paper work and walks through',
     graded.score === '24/29' && graded.paper && graded.view === 'guidewalk', graded);
  ck('the five misses land on the ladder and the rescue round asks five variants',
     graded.misses === 5 && graded.rescue && graded.rescue.n === 5 && graded.rescue.allRescue && graded.rescue.four, graded);

  ck('the study test: prep, not a guide, 21 questions in one sitting, order 2',
     seed.test.prep && !seed.test.guide && seed.test.n === 21 && seed.test.round === 21 && seed.test.order === 2, seed.test);
  ck('four unique options and 3-6 steps on every study-test question', seed.test.four && seed.test.steps, seed.test);
  ck('its answers are spread across all four positions', seed.test.ansSpread.every(n => n > 0), seed.test.ansSpread);
  ck('none of the paper\'s places is reused in a study-test question', seed.test.reused.length === 0, seed.test.reused);
  ck('no stem leans on a neighbour, no positional reference, no stem holding its own answer',
     seed.test.backref === 0 && seed.test.positional === 0 && seed.test.selfAnswer === 0, seed.test);
  ck('the layers order question is stored ground-up',
     JSON.stringify(seed.test.ordq) === JSON.stringify(['Troposphere','Stratosphere','Mesosphere','Thermosphere']), seed.test.ordq);
  ck('two data tables and two sort sets', seed.test.tables === 2 && seed.test.sorts.join() === 's1:12,s2:10', seed.test);

  const play = await p.evaluate(async (uid) => {
    quizState = null; go('quiz', {unitId: uid, classId: 'science'});
    let guard = 0, sawTable = false;
    while (view === 'quiz' && guard++ < 120) {
      if (document.querySelector('#screen table.gtable')) sawTable = true;
      const orderBtns = [...document.querySelectorAll('#screen .ordopt:not([disabled]), #screen .ord button:not([disabled])')];
      const opts = [...document.querySelectorAll('#screen .opt:not([disabled])')];
      if (opts.length) for (const o of opts) { o.click(); await new Promise(r=>setTimeout(r,3)); }
      else if (orderBtns.length) for (const o of orderBtns) { o.click(); await new Promise(r=>setTimeout(r,3)); }
      await new Promise(r=>setTimeout(r,6));
      const next = document.querySelector('#screen .btn-primary, #screen .explain.go-on');
      if (next) { next.click(); await new Promise(r=>setTimeout(r,6)); continue; }
      if (!opts.length && !orderBtns.length) break;
    }
    document.querySelectorAll('.modal-bg, .modal').forEach(m => m.remove());
    const log = all('log').find(l => l.unitId === uid);
    return {logged: !!log, total: log && log.total, sawTable, view};
  }, seed.test.id);
  ck('a full 21-question round plays and logs', play.logged && play.total === 21, play);

  const sort = await p.evaluate(async (uid) => {
    for (const sid of ['s1','s2']) {
      sortState = null; go('sort', {unitId: uid, classId: 'science', sortId: sid});
      const u = DATA.records[uid], set = u.sorts.find(s => s.id === sid);
      let guard = 0;
      while (sortState && sortState.queue.length && guard++ < 40) {
        const it = set.items[sortState.queue[0]];
        const btns = [...document.querySelectorAll('#screen button.btn-secondary')];
        const want = it.k === 'a' ? btns.find(x => x.textContent.startsWith('◀')) : btns.find(x => x.textContent.endsWith('▶'));
        want.click(); await new Promise(r=>setTimeout(r,5));
      }
    }
    return all('log').filter(l => l.mode === 'sort' && l.unitId === uid).map(l => l.sortId + ':' + l.correct + '/' + l.total);
  }, seed.test.id);
  ck('both sort sets play clean and log', sort.sort().join() === 's1:12/12,s2:10/10', sort);

  const deck = await p.evaluate(async (uid) => {
    cardState = {start:0}; go('cards', {unitId: uid, classId: 'science'});
    const n = DATA.records[uid].cards.length;
    return {n, ok: view === 'cards' && !!document.querySelector('#screen .face')};
  }, seed.guide.id);
  ck('the 24-card guide deck opens', deck.ok && deck.n === 24, deck);

  const shelf = await p.evaluate(() => {
    const sh = shelvesFor('science');
    const u3 = sh.shelves.find(s => s.name === 'Unit 3');
    go('shelf', {classId:'science', series:'Unit 3'});
    const stops = [...document.querySelectorAll('#screen .stop')];
    return {names: sh.shelves.map(s => s.name).sort(), u3: u3 ? u3.lessons.map(u => u.id) : null,
            titles: stops.map(s => (s.querySelector('.t')||{}).textContent || ''),
            gold: stops.filter(s => s.className.includes('prep')).length,
            loose: sh.loose.map(u => u.id)};
  });
  ck('Unit 3 is its own shelf: the study guide, then the study test',
     shelf.u3 && shelf.u3.join() === 'unit-sci-atmo-guide,unit-sci-atmo-test' && shelf.names.includes('Unit 3') &&
     shelf.titles.length === 2 && /Study Guide/.test(shelf.titles[0]) && /Study Test/.test(shelf.titles[1]) &&
     !shelf.loose.some(id => /atmo/.test(id)), shelf);
  ck('both wear the gold prep ring', shelf.gold === 2, shelf.gold);

  // Privacy: no score, mark or name in either shipped record.
  const leaks = [/\b\d+\s*\/\s*\d+\b(?!\s*(inch|°))/, /\bshe (got|scored)\b/i, /\bscored\b/i, /\b(Mr|Mrs|Ms|Dr)\.\s/,
                 /@/, /\bRiver\b/, /\bgrade[ds]?\b/i].filter(r => r.test(seed.privacy.replace(/12\/3|12\/2/g, '')));
  ck('privacy sweep: no marks, scores, titles or names', leaks.length === 0, leaks.map(String));

  out.forEach(r => console.log((r.ok ? ' ok ' : 'FAIL ') + r.n + (r.ok ? '' : ' -> ' + JSON.stringify(r.got).slice(0,400))));
  console.log(out.every(r=>r.ok) ? 'ALL PASS' : 'FAILURES');
  console.log('page errors:', errs.length ? errs.slice(0,10) : 'none');
  await b.close();
  if (!out.every(r=>r.ok) || errs.length) process.exit(1);
})();
