/* Unit 6 · Lessons 2–4 (dividing decimals: estimating quotients, modelling
   a decimal ÷ a whole number, dividing by two-digit numbers). There is no
   6-1 page in her folder, so there is no Lesson 1.

   These SHIP LIVE (Chris, 12/2): the files carry no `status`, so this test
   seeds them exactly as shipped and checks she can see them without any
   approval. It also pins the shelf (Units 4 and 5 untouched), every quotient
   re-derived HERE with exact integer arithmetic, every wrong option on a
   worked quotient being a different number, the estimate and comparison
   items having one right option, the word problems, none of the three
   practice pages' own divisions reused, the standalone rules, the card
   tables, a full round on each lesson, and each deck. Counts are minimums. */
const { chromium } = require('playwright');
const PORT = process.argv[2] || 8412;
(async () => {
  const b = await chromium.launch({executablePath: process.env.CHROMIUM_PATH || '/opt/pw-browsers/chromium'});
  const p = await b.newPage({viewport:{width:390,height:844}});
  const errs = []; p.on('pageerror', e => errs.push(String(e.message)));
  await p.goto(`http://localhost:${PORT}/index.html`, {waitUntil:'networkidle'});
  await p.evaluate(() => (typeof booted !== 'undefined' ? booted : null));
  const out = []; const ck = (n, ok, got) => out.push({n, ok: !!ok, got});
  const NEW = [2,3,4];

  const files = await p.evaluate(async (N) => {
    const r = [];
    for (const n of N) {
      const j = await (await fetch(`./content/math-u6-l${n}.json`, {cache:'no-store'})).json();
      const u = j.records['unit-m6u'+n];
      r.push({n, hasStatus: 'status' in u, libv: u.libv, past: u.updatedAt < Date.now() - 3600e3 && u.updatedAt > Date.now() - 86400e3});
    }
    return r;
  }, NEW);
  ck('shipped files carry no status (live), libv 1, stamped hours in the past',
     files.every(f => !f.hasStatus && f.libv === 1 && f.past), files);

  const seed = await p.evaluate(async (N) => {
    const ids = [];
    // Unit 6 exactly as shipped: no approval step.
    for (const n of N) {
      const j = await (await fetch(`./content/math-u6-l${n}.json`, {cache:'no-store'})).json();
      const u = j.records['unit-m6u'+n]; DATA.records[u.id] = u; ids.push(u.id);
    }
    // Neighbours, approved, so "untouched" is a claim about coexistence.
    for (const f of ['math-u4-l1','math-u4-l2','math-u4-l3','math-u4-l4','math-longdiv-1','math-u5-l1','math-u5-l2','math-u5-l3','math-u5-l4','math-u5-l5','math-u5-l7']) {
      const j = await (await fetch(`./content/${f}.json`, {cache:'no-store'})).json();
      const u = Object.values(j.records).find(r => r.type === 'unit');
      u.status = 'approved'; u.updatedAt = Date.now() - 6e5;
      DATA.records[u.id] = u; ids.push(u.id);
    }
    saveLocal();
    return ids;
  }, NEW);
  ck('three Unit 6 lessons plus the Unit 4 and Unit 5 shelves seeded', seed.length === 14, seed);

  const live = await p.evaluate((N) => N.map(n => units().some(u => u.id === 'unit-m6u'+n) && !drafts().some(u => u.id === 'unit-m6u'+n)), NEW);
  ck('each Unit 6 lesson is live for her and absent from the review queue', live.every(Boolean), live);

  const shelves = await p.evaluate(() => {
    const r = shelvesFor('math');
    return {loose: r.loose.map(u=>u.title),
            books: r.shelves.map(s => ({name: s.name, parts: s.lessons.map(u=>u.title)}))};
  });
  const u6 = shelves.books.find(s => s.name === 'Unit 6');
  const u5 = shelves.books.find(s => s.name === 'Unit 5');
  const u4 = shelves.books.find(s => s.name === 'Unit 4');
  ck('Unit 6 is its own shelf beside Units 4 and 5, nothing loose', !!u6 && !!u5 && !!u4 && shelves.loose.length === 0, shelves);
  ck('the shelf reads Lesson 2, 3, 4 (no Lesson 1), with no 6-N label in a title',
     u6 && u6.parts.length === 3 && [2,3,4].every((n,i) => u6.parts[i].startsWith(`Unit 6 · Lesson ${n}: `)) &&
     u6.parts.every(t => !/6-\d/.test(t)), u6 && u6.parts);
  ck('Units 4 and 5 are untouched: four and seven parts', u4 && u4.parts.length === 4 && u5 && u5.parts.length === 7, [u4 && u4.parts.length, u5 && u5.parts.length]);

  const meta = await p.evaluate((N) => N.map(n => {
    const u = DATA.records['unit-m6u'+n];
    return {n, cls:u.classId, round:u.round, libv:u.libv, series:u.series, prep:!!u.prep, order:u.order,
            quarter:u.quarter, cards:u.cards.length, qs:u.questions.length, src:u.srcName,
            lvs:[1,2,3].map(l=>u.questions.filter(q=>q.lv===l).length),
            slots:[0,1,2,3].map(i=>u.questions.filter(q=>q.ans===i).length),
            bad:u.questions.filter(q=>q.opts.length!==4 || new Set(q.opts).size!==4 || !(q.ans>=0&&q.ans<4)).map(q=>q.id),
            steps:u.questions.filter(q=>!(q.steps && q.steps.length>=3 && q.steps.length<=6) || !q.hint || !(q.ex&&q.ex.main&&q.ex.tip) || !q.ex.main.startsWith('**')).map(q=>q.id),
            bold:u.cards.every(c=>c.def.startsWith('**')),
            from:[...u.cards, ...u.questions].every(x => x.from === 'source' || x.from === 'added'),
            tables:u.cards.filter(c=>c.graph && c.graph.table).length};
  }), NEW);
  ck('classId math, series Unit 6, libv 1, round 10, quarter 2, no prep, no order',
     meta.every(m=>m.cls==='math' && m.series==='Unit 6' && m.libv===1 && m.round===10 && m.quarter===2 && !m.prep && m.order===undefined), meta);
  ck('8+ cards and 14+ questions each, all three levels', meta.every(m=>m.cards>=8 && m.qs>=14 && m.lvs.every(c=>c>0)), meta.map(m=>[m.cards,m.qs,m.lvs]));
  ck('answers in all four slots, four unique options, bold-first cards and explanations, steps/hint/tip, provenance',
     meta.every(m=>m.slots.every(c=>c>0) && !m.bad.length && !m.steps.length && m.bold && m.from), meta.map(m=>[m.slots,m.bad,m.steps]));
  ck('srcName names the book lesson 6-2 … 6-4', meta.every(m=>m.src.includes('Lesson 6-'+m.n)), meta.map(m=>m.src));
  ck('each lesson carries one table card', meta.every(m=>m.tables === 1), meta.map(m=>m.tables));

  const t = await p.evaluate((N) => {
    const U = n => DATA.records['unit-m6u'+n];
    const qs = N.flatMap(n => U(n).questions.map(q => Object.assign({n}, q)));
    const ansOf = q => q && q.opts[q.ans];
    const find = (n, re) => U(n).questions.find(q => re.test(q.q));
    // Exact decimals as {i: BigInt, p: places}.
    const dec = s => { s = String(s).replace(/[$,]/g, '').trim();
      if (!/^\d+(\.\d+)?$/.test(s)) return null;
      const [a, f = ''] = s.split('.'); return {i: BigInt(a + f), p: f.length}; };
    const norm = x => { let {i, p} = x; while (p > 0 && i % 10n === 0n) { i /= 10n; p--; } return i + '/' + p; };
    const mul = (a, c) => ({i: a.i * c.i, p: a.p + c.p});
    const eq = (a, c) => a && c && norm(a) === norm(c);
    const num = s => Number(String(s).replace(/[$,]/g, ''));

    // "What is a ÷ b?": the answer times the divisor is the dividend, exactly.
    const worked = qs.filter(q => /^What is [\d.,]+ ÷ [\d.,]+\?$/.test(q.q)).map(q => {
      const [, a, c] = q.q.match(/^What is ([\d.,]+) ÷ ([\d.,]+)\?$/);
      const A = dec(a), C = dec(c);
      return {n:q.n, q:q.q, right: eq(mul(dec(ansOf(q)), C), A),
              wrongDiffer: q.opts.every((o,i) => i === q.ans || !eq(mul(dec(o), C), A))};
    });
    // "Which is the best estimate of a ÷ b?": the answer is the option closest to the exact quotient.
    const est = qs.filter(q => /^Which is the best estimate of [\d.,]+ ÷ [\d.,]+\?$/.test(q.q)).map(q => {
      const [, a, c] = q.q.match(/of ([\d.,]+) ÷ ([\d.,]+)\?$/);
      const ex = num(a) / num(c);
      const gaps = q.opts.map(o => Math.abs(num(o) - ex));
      return {n:q.n, q:q.q, ok: gaps.indexOf(Math.min(...gaps)) === q.ans && gaps.filter(g => g === Math.min(...gaps)).length === 1};
    });
    const gt1 = (() => { const q = find(2, /^Which quotient is greater than 1\?$/);
      const hits = q.opts.map((o,i) => { const [a, c] = o.split(' ÷ ').map(num); return a / c > 1 ? i : -1; }).filter(i => i >= 0);
      return hits.length === 1 && hits[0] === q.ans; })();
    const eqEst = (() => { const q = find(2, /best way to estimate 34\.9 ÷ 6\.8/);
      const rows = q.opts.map(o => { const m = o.match(/^(\d+) ÷ (\d+) = (\d+)$/); return {a:+m[1], c:+m[2], v:+m[3]}; });
      const ex = 34.9 / 6.8;
      const okArith = rows.every(r => r.a / r.c === r.v);
      const gaps = rows.map(r => Math.abs(r.v - ex));
      return okArith && gaps.indexOf(Math.min(...gaps)) === q.ans; })();

    const W = [
      [2, /8 art kits costs \$47\.70/, '$' + (48 / 8)],
      [2, /3\.6 ÷ 9 is about 4/, String(36 / 9 / 10)],
      [2, /Six friends share \$37\.80/, 'Yes'],
      [2, /4\.2 kg .* 24\.9 kg/, 'About ' + (24 / 4) + ' times'],
      [2, /\$358\.20 ÷ 12/, 'Ben'],
      [2, /\$287\.40/, 'About $' + (288 / 24)],
      [2, /0\.7 ÷ 5 greater than or less than 1/, 'Less'],
      [2, /2\.45 ÷ 0\.7 greater than or less than 1/, 'Greater'],
      [3, /Dev models 1\.68 ÷ 4/, String((168 / 4) / 100)],
      [3, /\$38\.40 for 6 hours .* \$29\.40 for 4 hours/, 'Raking, by $' + ((2940 / 4 - 3840 / 6) / 100).toFixed(2)],
      [3, /Four friends share \$9\.32/, '$' + (932 / 4 / 100).toFixed(2)],
      [3, /divides 8\.4 by 4 and gets 0\.21/, 'near ' + (8 / 4)],
      [3, /6 × n = 4\.32/, String(432 / 6 / 100)],
      [3, /4\.92 ÷ 6/, 'tenths'],
      [4, /74\.4 ÷ 31/, String(744 / 31 / 10)],
      [4, /check that 91\.2 ÷ 24 = 3\.8/, '3.8 × 24'],
      [4, /62\.4 ÷ 12 .* 5 and 0\.2/, String(624 / 12 / 10)],
      [4, /7\.8 ÷ 26/, 'tenths'],
      [4, /area of 31\.2 .* width of 12/, (2 * (12 + 312 / 12 / 10)).toFixed(1) + ' meters'],
      [4, /15 boxes of crackers costs \$41\.25/, '$' + (4125 / 15 / 100).toFixed(2)],
      [4, /18 equal monthly payments that total \$345\.60/, '$' + (34560 / 18 / 100).toFixed(2)],
      [4, /50\.4 ÷ 14 = 36/, String(504 / 14 / 10)],
      [4, /64\.6 divided by 19/, String(646 / 19 / 10)],
      [4, /12-pack .* \$5\.40 .* 24-pack .* \$10\.32/, 'The 24-pack, by $' + ((540 / 12 - 1032 / 24) / 100).toFixed(2)],
    ].map(([n, re, want]) => { const q = find(n, re); return {n, re:String(re), want, got: ansOf(q), ok: !!q && String(ansOf(q)).includes(want)}; });

    // The practice pages' own divisions and distinctive numbers, listed independently of the builder.
    const BOOK = ['473.89','480 ÷ 12','470 ÷ 10','53.1 ÷ 8.4','53 ÷ 8','54 ÷ 9','0.2 ÷ 4','1.35 ÷ 0.6','42 ÷ 6.8','102 ÷ 9.6',
      '48.9 ÷ 4','72.59','15.4 ÷ 1.9','44.07','64.5','7 ÷ 0.85','9.6 ÷ 0.91','17.7 ÷ 3.2','91.02','45.64','821.22','79.4',
      '22.5 ÷ 3','15.66','156.3','4.2 ÷ 5','$7.50','$1.05','14.5 miles','28.5 miles','34.42','117.50','0.98 g','57.37',
      '2.58','8.24','2.16 ÷ 4','2.38 ÷ 7','4.71 ÷ 3','1.76 ÷ 8','5.36 ÷ 2','1.35 ÷ 3','5.72 ÷ 4','2.65 ÷ 5','7.913','791.3',
      '5.16 ÷ 6','264 children','49.50','38.60',
      '84.8','306.25','28.5 ÷ 15','78.2','304.75','91.8 ÷ 27','3.9 ÷ 15','39.6 ÷ 12','247.5','98.75','479.76','20.4 square',
      '27.3','73.5','$569','$647','1,135'];
    const said = qs.map(q => q.q + ' | ' + q.opts.join(' | ')).join(' || ');
    const reused = BOOK.filter(s => new RegExp('(^|[^\\d.,])' + s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?![\\d,])').test(said));
    const lean = qs.filter(q =>
      /^\s*(the|that|this|for the|using the|in the|with the) same\b/i.test(q.q) || /\bfrom before\b|\bthe previous\b|\bworksheet\b|\bpractice (page|sheet)\b/i.test(q.q) ||
      /\b(all|none|both) of the above\b|\b(first|second|third|fourth|last) (option|choice|answer)\b/i.test(q.q + ' ' + q.opts.join(' '))).map(q => q.n+'/'+q.id);
    // A stem never contains its own answer: for worked items, the answer string is not in the stem.
    const selfAns = qs.filter(q => /^What is/.test(q.q) && q.q.replace(/^What is /, '').split(/[ ÷?]+/).includes(ansOf(q))).map(q => q.n+'/'+q.id);
    const blob = N.map(n => JSON.stringify(U(n))).join(' ');
    return {worked, est, gt1, eqEst, W, reused, lean, selfAns,
      exclaim: qs.some(q => /!/.test(q.q + q.ex.main + q.ex.tip)) || N.some(n => U(n).cards.some(c => /!/.test(c.def))),
      british: /\b(colour|metre|centre|favour|grey|neighbour|organis|realis)\w*/i.test(blob),
      marks: /\b(she got|she scored|\d+ out of \d+|she was marked|marked (right|wrong) on|her (score|grade))\b/i.test(blob)};
  }, NEW);
  ck('every "What is a ÷ b?" re-derived here exactly (answer × divisor = dividend)', t.worked.length >= 12 && t.worked.every(x=>x.right), t.worked.filter(x=>!x.right).concat([{count:t.worked.length}]));
  ck('every wrong option there is a different number from the real quotient', t.worked.every(x=>x.wrongDiffer), t.worked.filter(x=>!x.wrongDiffer));
  ck('"best estimate" items: the answer is the one option closest to the exact quotient', t.est.length >= 4 && t.est.every(x=>x.ok), t.est);
  ck('"which quotient is greater than 1" has exactly one true option', t.gt1, t.gt1);
  ck('"best way to estimate 34.9 ÷ 6.8": facts true, answer lands closest', t.eqEst, t.eqEst);
  ck('word problems and set-ups re-derived', t.W.every(w=>w.ok), t.W.filter(w=>!w.ok));
  ck('none of the three practice pages\' own divisions or numbers is reused', t.reused.length === 0, t.reused);
  ck('no stem leans on a sibling or a worksheet, no positional options', t.lean.length === 0, t.lean);
  ck('no worked stem contains its own answer', t.selfAns.length === 0, t.selfAns);
  ck('no exclamation marks, American spelling, no mark or score anywhere', !t.exclaim && !t.british && !t.marks, t);

  const rounds = await p.evaluate(async (N) => {
    const res = [];
    for (const n of N) {
      quizState = null;
      go('quiz', {unitId: 'unit-m6u'+n, classId: 'math'});
      const dealt = (quizState && quizState.order || []).length;
      let guard = 0;
      while (view === 'quiz' && guard++ < 80) {
        const opts = [...document.querySelectorAll('#screen .opt:not([disabled])')];
        if (opts.length) { opts[0].click(); await new Promise(r=>setTimeout(r,4)); }
        const next = document.querySelector('#screen .btn-primary, #screen .explain.go-on');
        if (next) { next.click(); await new Promise(r=>setTimeout(r,4)); continue; }
        if (!opts.length) break;
      }
      document.querySelectorAll('.modal-back, .modal-bg, .modal').forEach(m => m.remove());
      const lg = all('log').filter(l => l.unitId === 'unit-m6u'+n).pop();
      res.push({n, dealt, logged: !!lg, total: lg && lg.total});
    }
    return res;
  }, NEW);
  ck('a full ten-question round plays and logs on all three lessons',
     rounds.every(r => r.dealt >= 10 && r.logged && r.total === r.dealt), rounds);

  const deck = await p.evaluate(async (N) => {
    const r = [];
    for (const n of N) {
      const u = DATA.records['unit-m6u'+n];
      const ti = u.cards.findIndex(c => c.graph && c.graph.table);
      cardState = {}; go('cards', {unitId:'unit-m6u'+n, classId:'math'});
      await new Promise(res=>setTimeout(res,30));
      const face = !!document.querySelector('#screen .face');
      // Walk to the table card's position in the shuffled deck and check it renders.
      const pos = cardState.order ? cardState.order.indexOf(ti) : -1;
      if (pos >= 0) { cardState.i = pos; render(); await new Promise(res=>setTimeout(res,30)); }
      const tbl = document.querySelector('#screen .gtable');
      r.push({n, face, table: !!tbl && tbl.querySelectorAll('tr').length >= 2});
    }
    return r;
  }, NEW);
  ck('every flashcard deck renders, and each lesson\'s table card draws its table', deck.every(d => d.face && d.table), deck);

  out.forEach(r => console.log((r.ok ? ' ok ' : 'FAIL ') + r.n + (r.ok ? '' : ' -> ' + String(JSON.stringify(r.got)).slice(0,600))));
  console.log(out.every(r=>r.ok) ? 'ALL PASS' : 'FAILURES');
  console.log('page errors:', errs.length ? errs.slice(0,5) : 'none');
  await b.close();
  if (!out.every(r=>r.ok) || errs.length) process.exit(1);
})();
