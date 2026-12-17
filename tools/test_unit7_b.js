/* Unit 7 · Lessons 7–11 (adding and subtracting mixed numbers: modelling
   sums, adding, modelling differences, subtracting, solving problems).
   Lessons 1–6 are built separately; if their files are present they are
   seeded too, and only the RELATIVE order of 7–11 is pinned.

   These SHIP LIVE: the files carry no `status`, so this test seeds them
   exactly as shipped and checks she can see them without any approval. It
   pins the shelf, every fraction and mixed-number answer re-derived HERE
   with exact integer arithmetic (gcd), every "x ± y = z" printed in a step,
   card or explanation, every wrong option on a worked item being a
   different value, the comparison items having one right option, none of
   the five practice pages' own number pairs reused, the standalone rules, a
   mark sweep, a full round on each lesson, and each deck walked to the end.
   Counts are minimums. */
const { chromium } = require('playwright');
const PORT = process.argv[2] || 8462;
// Every pair of numbers printed together on the 7-7 … 7-11 practice pages.
const BOOK = [
  ['2 1/3','1 11/12'], ['28/12','23/12'], ['1 1/10','2 4/5'], ['1 1/2','2 3/4'], ['3 2/3','1 4/6'], ['3 2/3','1 2/3'],
  ['3 1/6','2 2/3'], ['2 1/6','1 2/3'], ['2 6/10','1 3/5'], ['4 5/6','1 7/12'], ['4 2/5','3 7/10'], ['3 1/2','1 3/4'],
  ['1 7/8','5 1/4'], ['2 6/12','1 1/2'], ['3 2/5','1 9/10'], ['2 7/12','1 3/4'], ['2 7/8','5 1/2'], ['1 1/4','4 3/8'],
  ['2 3/4','2 1/2'], ['1 1/3','2 5/6'], ['17 7/8','21 1/2'], ['2 2/3','1 1/2'], ['3 1/6','5 7/8'], ['1 7/8','1 1/4'],
  ['2 2/5','5 5/6'], ['4 1/9','1 1/3'], ['6 5/12','4 5/8'], ['3 1/6','5 2/3'], ['11 1/2','10 3/5'], ['9 3/16','7 5/8'],
  ['9 3/16','8 1/14'], ['5 6/7','7 5/8'], ['5 6/7','8 1/14'], ['6 1/2','4 1/10'], ['4 3/4','9 7/12'], ['3 1/8','5'],
  ['8 3/4','7 3/4'], ['2 3/4','7 3/5'], ['3 8/9','8 1/2'], ['1 7/12','2 3/8'], ['3 11/12','9 1/16'], ['3 7/8','2 5/6'],
  ['2 7/12','5 2/3'], ['1 3/4','1 1/3'], ['2 1/2','1 11/12'], ['5 1/2','2 3/4'], ['4 5/6','2 1/3'], ['4 1/8','3 3/4'],
  ['5 1/2','2 5/6'], ['5 4/10','3 4/5'], ['4 1/3','2 5/6'], ['3 1/2','1 1/2'], ['3 1/2','2 1/4'], ['1 1/2','2 1/4'],
  ['12 3/4','9 5/8'], ['8 1/6','7 2/3'], ['13 7/9','10 2/3'], ['3 1/12','2 3/4'], ['6 3/4','3 11/12'], ['4 3/5','1 1/10'],
  ['6 1/2','3 7/10'], ['6 2/3','4 2/9'], ['6 3/4','8 1/2'], ['8 1/2','3 5/8'], ['6 3/4','3 5/8'], ['3 1/2','5 3/8'],
  ['3 1/2','4 3/4'], ['5 3/8','4 3/4'], ['12 1/2','10 11/12'], ['4 1/4','1 2/3'], ['8 1/3','3 3/4'], ['6','2 3/8'],
  ['7 2/3','3 5/6'], ['5','2 3/4'], ['6 3/10','1 4/5'], ['9 1/3','4 3/4'], ['8 1/4','2 7/8'], ['3 1/2','1 1/3'],
  ['4 1/8','1 1/2'], ['6','2 4/5'], ['6 1/3','5 2/3'], ['9 1/2','6 3/4'], ['8 3/16','3 5/8'], ['7 1/2','7/10'],
  ['15 1/6','4 3/8'], ['13 1/12','8 1/4'], ['6 1/3','2 3/5'], ['10 5/12','4 7/8'], ['21 1/10','5 1/4'], ['1 21/50','1 9/50'],
  ['2 5/12','1 7/12'], ['3 5/8','2 3/8'], ['5 3/4','7 5/6'], ['13 7/12','9 2/3'], ['14 3/4','9 1/6'], ['14 3/4','4 1/3'],
  ['9 1/6','4 1/3'], ['5 1/9','2 2/3'], ['2 1/4','8 2/3'], ['6 7/25','3 9/50'], ['4 3/5','11 2/15'], ['8 2/3','3 3/4'],
  ['7 2/3','3 4/5'], ['3 4/5','1 4/15'], ['3 2/3','2 3/5'], ['8 2/5','3 2/3'], ['9 1/3','4 1/6'], ['12 1/4','9 3/5'],
  ['6 3/5','1 3/25'], ['3 4/9','2 2/3'], ['5 31/75','3 2/25'], ['2 5/8','2 1/2'], ['5 3/4','1 5/6'], ['4 3/5','8 1/5'],
  ['8 1/5','7 3/10'], ['13','10 1/3'], ['10 1/3','2 2/3'], ['2 1/2','3 1/4'], ['3 1/4','1 1/4'], ['2 3/14','15 4/7'],
  ['15 4/7','6 3/4'], ['20 3/10','213 1/2'], ['12 1/2','162 1/2'], ['7 3/5','334 2/5'], ['334 2/5','162 1/2'], ['5 3/8','4 1/6'],
  ['10 11/12','5 3/8'], ['5 3/8','1 1/4'], ['3 1/8','1 3/4'], ['3 1/3','2 2/5'], ['9 1/12','6 3/4'], ['3 1/3','3 1/9'],
];
(async () => {
  const b = await chromium.launch({executablePath: process.env.CHROMIUM_PATH || '/opt/pw-browsers/chromium'});
  const p = await b.newPage({viewport:{width:390,height:844}});
  const errs = []; p.on('pageerror', e => errs.push(String(e.message)));
  await p.goto(`http://localhost:${PORT}/index.html`, {waitUntil:'networkidle'});
  await p.evaluate(() => (typeof booted !== 'undefined' ? booted : null));
  const out = []; const ck = (n, ok, got) => out.push({n, ok: !!ok, got});
  const NEW = [7,8,9,10,11];

  const files = await p.evaluate(async (N) => {
    const r = [];
    for (const n of N) {
      const j = await (await fetch(`./content/math-u7-l${n}.json`, {cache:'no-store'})).json();
      const u = j.records['unit-m7u'+n];
      r.push({n, hasStatus: 'status' in u, libv: u.libv, quarter: u.quarter, past: u.updatedAt < Date.now() - 3600e3});
    }
    return r;
  }, NEW);
  ck('shipped files carry no status (live), libv 1, quarter 3, stamped hours in the past',
     files.every(f => !f.hasStatus && f.libv === 1 && f.quarter === 3 && f.past), files);

  const seed = await p.evaluate(async (N) => {
    const ids = [];
    for (const n of N) {
      const j = await (await fetch(`./content/math-u7-l${n}.json`, {cache:'no-store'})).json();
      const u = j.records['unit-m7u'+n]; DATA.records[u.id] = u; ids.push(u.id);
    }
    // Any other Unit 7 parts that exist (lessons 1–6, built separately), and Unit 6 as a neighbour.
    const others = [];
    for (let n = 1; n <= 6; n++) others.push(`math-u7-l${n}`);
    others.push('math-u6-l2', 'math-u6-l3', 'math-u6-l4');
    for (const f of others) {
      try {
        const res = await fetch(`./content/${f}.json`, {cache:'no-store'});
        if (!res.ok) continue;
        const j = await res.json();
        const u = Object.values(j.records).find(r => r.type === 'unit');
        if (!u) continue;
        DATA.records[u.id] = u; ids.push(u.id);
      } catch (e) {}
    }
    saveLocal();
    return ids;
  }, NEW);
  ck('five Unit 7 lessons (and any neighbours present) seeded', NEW.every(n => seed.includes('unit-m7u'+n)), seed);

  const live = await p.evaluate((N) => N.map(n => units().some(u => u.id === 'unit-m7u'+n) && !drafts().some(u => u.id === 'unit-m7u'+n)), NEW);
  ck('each lesson is live for her and absent from the review queue', live.every(Boolean), live);

  const shelves = await p.evaluate(() => {
    const r = shelvesFor('math');
    return {loose: r.loose.map(u=>u.title),
            books: r.shelves.map(s => ({name: s.name, parts: s.lessons.map(u=>u.title), ids: s.lessons.map(u=>u.id)}))};
  });
  const u7 = shelves.books.find(s => s.name === 'Unit 7');
  ck('Unit 7 is its own shelf, nothing loose', !!u7 && shelves.loose.length === 0, shelves);
  const pos = NEW.map(n => u7 ? u7.ids.indexOf('unit-m7u'+n) : -1);
  ck('lessons 7, 8, 9, 10, 11 sit on the Unit 7 shelf in that order',
     pos.every(i => i >= 0) && pos.every((i, k) => k === 0 || i > pos[k-1]), {pos, parts: u7 && u7.parts});
  ck('titles read "Unit 7 · Lesson N: …" with no 7-N label',
     u7 && NEW.every(n => u7.parts.some(t => t.startsWith(`Unit 7 · Lesson ${n}: `))) &&
     NEW.every(n => { const t = u7.parts[u7.ids.indexOf('unit-m7u'+n)]; return !/7-\d/.test(t); }), u7 && u7.parts);
  const u6 = shelves.books.find(s => s.name === 'Unit 6');
  ck('Unit 6 untouched beside it', !!u6 && u6.parts.length === 3, u6 && u6.parts);

  const meta = await p.evaluate((N) => N.map(n => {
    const u = DATA.records['unit-m7u'+n];
    return {n, cls:u.classId, round:u.round, libv:u.libv, series:u.series, prep:!!u.prep, order:u.order,
            quarter:u.quarter, cards:u.cards.length, qs:u.questions.length, src:u.srcName,
            lvs:[1,2,3].map(l=>u.questions.filter(q=>q.lv===l).length),
            slots:[0,1,2,3].map(i=>u.questions.filter(q=>q.ans===i).length),
            bad:u.questions.filter(q=>q.opts.length!==4 || new Set(q.opts).size!==4 || !(q.ans>=0&&q.ans<4)).map(q=>q.id),
            steps:u.questions.filter(q=>!(q.steps && q.steps.length>=3 && q.steps.length<=6) || !q.hint || !(q.ex&&q.ex.main&&q.ex.tip) || !q.ex.main.startsWith('**')).map(q=>q.id),
            bold:u.cards.every(c=>c.def.startsWith('**') && c.def.split('\n').length <= 4),
            from:[...u.cards, ...u.questions].every(x => x.from === 'source' || x.from === 'added'),
            note: u.parentNote && u.parentNote.text};
  }), NEW);
  ck('classId math, series Unit 7, libv 1, round 10, quarter 3, no prep, no order',
     meta.every(m=>m.cls==='math' && m.series==='Unit 7' && m.libv===1 && m.round===10 && m.quarter===3 && !m.prep && m.order===undefined), meta);
  ck('8+ cards and 15+ questions each, all three levels', meta.every(m=>m.cards>=8 && m.qs>=15 && m.lvs.every(c=>c>0)), meta.map(m=>[m.cards,m.qs,m.lvs]));
  ck('answers in all four slots, four unique options, bold-first cards with at most 3 bullets, steps/hint/tip, provenance',
     meta.every(m=>m.slots.every(c=>c>0) && !m.bad.length && !m.steps.length && m.bold && m.from), meta.map(m=>[m.slots,m.bad,m.steps,m.bold]));
  ck('srcName names the book lesson 7-7 … 7-11, and the note says the pages were read for what they ask',
     meta.every(m=>m.src.includes('Lesson 7-'+m.n) && /read for what they ask/.test(m.note)), meta.map(m=>[m.src, m.note]));

  const t = await p.evaluate(([N, BOOK]) => {
    const U = n => DATA.records['unit-m7u'+n];
    const qs = N.flatMap(n => U(n).questions.map(q => Object.assign({n}, q)));
    const ansOf = q => q.opts[q.ans];
    // Exact fractions as [num, den], reduced with gcd.
    const gcd = (a, c) => { a = Math.abs(a); c = Math.abs(c); while (c) [a, c] = [c, a % c]; return a; };
    const red = ([a, c]) => { const g = gcd(a, c) || 1; return [a / g, c / g]; };
    const M = '(?:\\d+ \\d+/\\d+|\\d+/\\d+|\\d+)';
    const parse = s => { s = String(s).trim(); let m;
      if ((m = s.match(/^(\d+) (\d+)\/(\d+)$/))) return red([+m[1] * +m[3] + +m[2], +m[3]]);
      if ((m = s.match(/^(\d+)\/(\d+)$/))) return red([+m[1], +m[2]]);
      if ((m = s.match(/^(\d+)$/))) return [+m[1], 1];
      return null; };
    const add = (x, y) => red([x[0] * y[1] + y[0] * x[1], x[1] * y[1]]);
    const sub = (x, y) => red([x[0] * y[1] - y[0] * x[1], x[1] * y[1]]);
    const op = (x, o, y) => o === '+' ? add(x, y) : sub(x, y);
    const same = (x, y) => x && y && x[0] === y[0] && x[1] === y[1];
    const key = (x, y) => [x, y].map(v => v.join('/')).sort().join('|');
    const BK = new Set(BOOK.map(([a, c]) => key(parse(a), parse(c))));
    // The fraction part proper and in lowest terms.
    const simplest = s => { const m = String(s).match(/(?:^|\s)(\d+)\/(\d+)$/); if (!m) return /^\d+$/.test(s);
      return +m[1] < +m[2] && gcd(+m[1], +m[2]) === 1; };
    const lead = s => { const m = String(s).match(new RegExp('^(' + M + ')(?: [a-z]+)?$')); return m ? parse(m[1]) : null; };

    // 1. Worked stems.
    const worked = [];
    for (const q of qs) {
      let m, val = null, pairs = [];
      if ((m = q.q.match(new RegExp('^What is (' + M + ') ([+−]) (' + M + ')\\?')))) {
        val = op(parse(m[1]), m[2], parse(m[3])); pairs.push([m[1], m[3]]);
      } else if ((m = q.q.match(new RegExp('^What is \\((' + M + ') ([+−]) (' + M + ')\\) ([+−]) (' + M + ')\\?$')))) {
        const r = op(parse(m[1]), m[2], parse(m[3])); val = op(r, m[4], parse(m[5])); pairs.push([m[1], m[3]]);
      } else if ((m = q.q.match(new RegExp('^What is (' + M + ') ([+−]) \\((' + M + ') ([+−]) (' + M + ')\\)\\?$')))) {
        const r = op(parse(m[3]), m[4], parse(m[5])); val = op(parse(m[1]), m[2], r); pairs.push([m[3], m[5]]);
      } else continue;
      const vals = q.opts.map(parse);
      const keys = vals.map(v => v && v.join('/'));
      worked.push({n:q.n, q:q.q, right: same(parse(ansOf(q)), val), simplest: simplest(ansOf(q)),
                   wrongDiffer: vals.every(v => v && v[0] >= 0) && new Set(keys).size === 4,
                   book: pairs.some(([a, c]) => BK.has(key(parse(a), parse(c))))});
    }
    // 2. Any question whose four options are all numbers (with or without a unit):
    //    four different values, and the bold lead of the explanation is the answer.
    const numeric = qs.filter(q => q.opts.every(o => lead(o))).map(q => {
      const keys = q.opts.map(o => lead(o).join('/'));
      return {n:q.n, id:q.id, distinct: new Set(keys).size === 4, bold: q.ex.main.startsWith('**' + ansOf(q) + '.**'),
              last: new RegExp('(?<![\\d/])(?<!\\d )' + ansOf(q).replace(/ [a-z]+$/, '').replace(/[/]/g, '\\/') + '(?![\\d/])').test(q.steps[q.steps.length - 1])};
    });
    // 3. Every "x ± y = z" printed in a step, a card, or an explanation.
    const eqRe = new RegExp('(?<![\\d/])(' + M + ')\\s*([+−])\\s*(' + M + ')\\s*=\\s*(' + M + ')(?![\\d/])', 'g');
    const texts = [];
    for (const n of N) {
      const u = U(n);
      u.cards.forEach(c => texts.push({n, w: c.id, s: c.def}));
      u.questions.forEach(q => { q.steps.forEach(s => texts.push({n, w: q.id, s})); texts.push({n, w: q.id + '.ex', s: q.ex.main}); });
    }
    const eqs = [];
    for (const x of texts) for (const m of x.s.matchAll(eqRe)) {
      const a = parse(m[1]), c = parse(m[3]), r = parse(m[4]);
      eqs.push({n:x.n, w:x.w, e:m[0], ok: same(op(a, m[2], c), r), book: BK.has(key(a, c))});
    }
    // 4. Comparison items with exactly one right option.
    const expr = s => { const m = s.match(new RegExp('^(' + M + ') ([+−]) (' + M + ')$')); return m ? {v: op(parse(m[1]), m[2], parse(m[3])), a: m[1], c: m[3], o: m[2]} : null; };
    const cmp = [];
    for (const q of qs) {
      let m;
      if ((m = q.q.match(/^Which sum is greater than (\d+)\?$/))) {
        const ok = q.opts.map(o => { const e = expr(o); return e.v[0] > +m[1] * e.v[1]; });
        cmp.push({id:q.n+'/'+q.id, ok: ok.filter(Boolean).length === 1 && ok[q.ans]});
      } else if (/^Which subtraction has the greatest difference\?$/.test(q.q)) {
        const v = q.opts.map(o => expr(o).v[0] / expr(o).v[1]);
        cmp.push({id:q.n+'/'+q.id, ok: v.filter(x => x === Math.max(...v)).length === 1 && v[q.ans] === Math.max(...v)});
      } else if (/^Which subtraction needs 1 whole renamed/.test(q.q)) {
        const need = q.opts.map(o => { const e = expr(o); const fa = parse(e.a), fc = parse(e.c);
          const fr = x => [x[0] % x[1], x[1]]; const d = sub(fr(fa), fr(fc)); return d[0] < 0; });
        cmp.push({id:q.n+'/'+q.id, ok: need.filter(Boolean).length === 1 && need[q.ans]});
      } else if ((m = q.q.match(new RegExp('^Which equation is true when (' + M + ') goes in the blank\\?$')))) {
        const x = parse(m[1]);
        const truth = q.opts.map(o => { const s = o.replace('___', m[1]); const mm = s.match(new RegExp('^(' + M + ') ([+−]) (' + M + ') = (' + M + ')$'));
          return mm && same(op(parse(mm[1]), mm[2], parse(mm[3])), parse(mm[4])); });
        cmp.push({id:q.n+'/'+q.id, ok: truth.filter(Boolean).length === 1 && truth[q.ans]});
      }
    }
    // 5. Option expressions never use a page's pair.
    const optBook = qs.flatMap(q => q.opts.map(o => expr(o)).filter(Boolean).filter(e => BK.has(key(parse(e.a), parse(e.c)))).map(e => q.n+'/'+q.id));
    const lean = qs.filter(q =>
      /^\s*(the|that|this|for the|using the|in the|with the|on the) same\b|\bthat same\b|\bfrom before\b|\bthe previous\b|\bworksheet\b|\bpractice (page|sheet)\b|\b(shown )?(above|below)\b/i.test(q.q) ||
      /\b(all|none|both) of the above\b|\b(first|second|third|fourth|last) (option|choice|answer)\b|\boptions? [a-d]\b/i.test(q.q + ' ' + q.opts.join(' ') + ' ' + q.steps.join(' ') + ' ' + q.ex.main)).map(q => q.n+'/'+q.id);
    const selfAns = qs.filter(q => /^What is/.test(q.q) && q.q.replace(/^What is /, '').split(/\?/)[0].split(/ [+−] |[()]/).map(s => s.trim()).includes(ansOf(q))).map(q => q.n+'/'+q.id);
    const blob = N.map(n => JSON.stringify(U(n))).join(' ');
    return {worked, numeric, eqs, cmp, optBook, lean, selfAns,
      exclaim: /!/.test(blob),
      british: /\b(colour|metre|centre|favour|grey|neighbour|organis|realis|practis)\w*/i.test(blob),
      marks: /\b(she got|she scored|\d+ out of \d+|she was marked|marked (right|wrong) on|her (score|grade|marks?))\b|\b\d+%/i.test(blob)};
  }, [NEW, BOOK]);
  ck('every "What is …?" answer re-derived here exactly, and in simplest form', t.worked.length >= 20 && t.worked.every(x => x.right && x.simplest),
     t.worked.filter(x => !x.right || !x.simplest).concat([{count: t.worked.length}]));
  ck('every wrong option on a worked item is a different, non-negative value', t.worked.every(x => x.wrongDiffer), t.worked.filter(x => !x.wrongDiffer));
  ck('every all-number question: four different values, explanation leads with the answer, last step states it',
     t.numeric.length >= 40 && t.numeric.every(x => x.distinct && x.bold && x.last), t.numeric.filter(x => !x.distinct || !x.bold || !x.last).concat([{count: t.numeric.length}]));
  ck('every "x ± y = z" in steps, cards and explanations re-derived here', t.eqs.length >= 150 && t.eqs.every(e => e.ok),
     t.eqs.filter(e => !e.ok).concat([{count: t.eqs.length}]));
  ck('comparison items (greater than, greatest difference, needs renaming, true equation) have exactly one right option',
     t.cmp.length >= 4 && t.cmp.every(c => c.ok), t.cmp);
  ck('no pair of numbers printed together on the practice pages is reused (stems, steps, options)',
     !t.worked.some(x => x.book) && !t.eqs.some(e => e.book) && !t.optBook.length,
     {worked: t.worked.filter(x => x.book), eqs: t.eqs.filter(e => e.book), opts: t.optBook});
  ck('no stem leans on a sibling or a worksheet, no positional options', t.lean.length === 0, t.lean);
  ck('no worked stem contains its own answer', t.selfAns.length === 0, t.selfAns);
  ck('no exclamation marks, American spelling, no mark or score anywhere', !t.exclaim && !t.british && !t.marks, {e: t.exclaim, b: t.british, m: t.marks});

  const rounds = await p.evaluate(async (N) => {
    const res = [];
    for (const n of N) {
      quizState = null;
      go('quiz', {unitId: 'unit-m7u'+n, classId: 'math'});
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
      const lg = all('log').filter(l => l.unitId === 'unit-m7u'+n).pop();
      res.push({n, dealt, logged: !!lg, total: lg && lg.total});
    }
    return res;
  }, NEW);
  ck('a full ten-question round plays and logs on all five lessons',
     rounds.every(r => r.dealt >= 10 && r.logged && r.total === r.dealt), rounds);

  const deck = await p.evaluate(async (N) => {
    const r = [];
    for (const n of N) {
      const id = 'unit-m7u'+n;
      go('cards', {unitId: id, classId: 'math'});
      await new Promise(res=>setTimeout(res,20));
      const total = cardState.order.length;
      const table = (() => { const u = DATA.records[id]; return u.cards.filter(c => c.graph && c.graph.table).length; })();
      let seen = 0, drew = false;
      while (cardState && cardState.unitId === id && seen < 40) {
        if (document.querySelector('#screen .gtable')) drew = true;
        const knew = [...document.querySelectorAll('button')].find(x => /Knew it/.test(x.textContent));
        if (!knew) break;
        seen++; knew.click(); await new Promise(res=>setTimeout(res,5));
      }
      r.push({n, total, seen, table, drew: drew || table === 0});
    }
    return r;
  }, NEW);
  ck('every deck walks to the end, every card seen once', deck.every(d => d.total >= 8 && d.seen === d.total), deck);

  out.forEach(r => console.log((r.ok ? ' ok ' : 'FAIL ') + r.n + (r.ok ? '' : ' -> ' + String(JSON.stringify(r.got)).slice(0,800))));
  console.log(out.every(r=>r.ok) ? 'ALL PASS' : 'FAILURES');
  console.log('page errors:', errs.length ? errs.slice(0,5) : 'none');
  await b.close();
  if (!out.every(r=>r.ok) || errs.length) process.exit(1);
})();
