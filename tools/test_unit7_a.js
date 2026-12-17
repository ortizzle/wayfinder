/* Unit 7 · Lessons 1, 2, 3, 5 and 6 (fractions: benchmark estimates, common
   denominators, adding unlike fractions, multi-step add-and-subtract
   problems, estimating with mixed numbers). There is no 7-4 page in her
   folder, so there is no Lesson 4. Lessons 7 onward are built separately and
   are not seeded here.

   These SHIP LIVE: the files carry no `status`. This test seeds them exactly
   as shipped and checks she can see them with no approval, pins the shelf
   (1, 2, 3, 5, 6 with nothing loose, Unit 6 untouched), re-derives every
   fraction answer HERE with exact integer arithmetic (gcd), checks every
   wrong option on a worked "What is …?" is a different value, checks the
   estimate and rounding items against their own rules, sweeps for the
   practice pages' own number pairs and numbers, the standalone rules and a
   mark sweep, then plays a full round and walks every deck. Counts are
   minimums.

   node tools/test_unit7_a.js [port]   (serve with: node tools/serve.js . <port>) */
const { chromium } = require('playwright');
const PORT = process.argv[2] || 8461;
(async () => {
  const b = await chromium.launch({executablePath: process.env.CHROMIUM_PATH || '/opt/pw-browsers/chromium'});
  const p = await b.newPage({viewport:{width:390,height:844}});
  const errs = []; p.on('pageerror', e => errs.push(String(e.message)));
  await p.goto(`http://localhost:${PORT}/index.html`, {waitUntil:'networkidle'});
  await p.evaluate(() => (typeof booted !== 'undefined' ? booted : null));
  const out = []; const ck = (n, ok, got) => out.push({n, ok: !!ok, got});
  const NEW = [1,2,3,5,6];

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
    // Neighbours, approved, so "untouched" is a claim about coexistence.
    for (const f of ['math-u6-l2','math-u6-l3','math-u6-l4']) {
      const j = await (await fetch(`./content/${f}.json`, {cache:'no-store'})).json();
      const u = Object.values(j.records).find(r => r.type === 'unit');
      u.status = 'approved'; u.updatedAt = Date.now() - 6e5;
      DATA.records[u.id] = u; ids.push(u.id);
    }
    saveLocal();
    return ids;
  }, NEW);
  ck('five Unit 7 lessons plus the Unit 6 shelf seeded', seed.length === 8, seed);

  const live = await p.evaluate((N) => N.map(n => units().some(u => u.id === 'unit-m7u'+n) && !drafts().some(u => u.id === 'unit-m7u'+n)), NEW);
  ck('each Unit 7 lesson is live for her and absent from the review queue', live.every(Boolean), live);

  const shelves = await p.evaluate(() => {
    const r = shelvesFor('math');
    return {loose: r.loose.map(u=>u.title), books: r.shelves.map(s => ({name: s.name, parts: s.lessons.map(u=>u.title)}))};
  });
  const u7 = shelves.books.find(s => s.name === 'Unit 7');
  const u6 = shelves.books.find(s => s.name === 'Unit 6');
  ck('Unit 7 is its own shelf beside Unit 6, nothing loose', !!u7 && !!u6 && shelves.loose.length === 0, shelves);
  ck('the shelf reads Lesson 1, 2, 3, 5, 6 (no Lesson 4), with no 7-N label in a title',
     u7 && u7.parts.length === 5 && NEW.every((n,i) => u7.parts[i].startsWith(`Unit 7 · Lesson ${n}: `)) &&
     u7.parts.every(t => !/7-\d/.test(t)), u7 && u7.parts);
  ck('Unit 6 is untouched: three parts', u6 && u6.parts.length === 3, u6 && u6.parts);

  const meta = await p.evaluate((N) => N.map(n => {
    const u = DATA.records['unit-m7u'+n];
    return {n, cls:u.classId, round:u.round, libv:u.libv, series:u.series, prep:!!u.prep, order:u.order,
            quarter:u.quarter, cards:u.cards.length, qs:u.questions.length, src:u.srcName,
            lvs:[1,2,3].map(l=>u.questions.filter(q=>q.lv===l).length),
            slots:[0,1,2,3].map(i=>u.questions.filter(q=>q.ans===i).length),
            bad:u.questions.filter(q=>q.opts.length!==4 || new Set(q.opts).size!==4 || !(q.ans>=0&&q.ans<4)).map(q=>q.id),
            steps:u.questions.filter(q=>!(q.steps && q.steps.length>=3 && q.steps.length<=6) || !q.hint || !(q.ex&&q.ex.main&&q.ex.tip) || !q.ex.main.startsWith('**')).map(q=>q.id),
            bold:u.cards.every(c=>c.def.startsWith('**') && (c.def.match(/\n• /g)||[]).length <= 3),
            from:[...u.cards, ...u.questions].every(x => x.from === 'source' || x.from === 'added'),
            note: u.parentNote && u.parentNote.text, tables:u.cards.filter(c=>c.graph && c.graph.table).length};
  }), NEW);
  ck('classId math, series Unit 7, libv 1, round 10, quarter 3, no prep, no order',
     meta.every(m=>m.cls==='math' && m.series==='Unit 7' && m.libv===1 && m.round===10 && m.quarter===3 && !m.prep && m.order===undefined), meta);
  ck('8+ cards and 15+ questions each, all three levels', meta.every(m=>m.cards>=8 && m.qs>=15 && m.lvs.every(c=>c>0)), meta.map(m=>[m.cards,m.qs,m.lvs]));
  ck('answers in all four slots, four unique options, bold-first cards (≤3 bullets) and explanations, steps/hint/tip, provenance',
     meta.every(m=>m.slots.every(c=>c>0) && !m.bad.length && !m.steps.length && m.bold && m.from), meta.map(m=>[m.slots,m.bad,m.steps]));
  ck('srcName names the book lesson 7-N', meta.every(m=>m.src.includes('Lesson 7-'+m.n)), meta.map(m=>m.src));
  ck('each parentNote names its pages, the missing 7-4 and reading for what the pages ask',
     meta.every(m=>m.note.includes('7-'+m.n) && /no 7-4 page/.test(m.note) && /read for what they ask/.test(m.note)), meta.map(m=>m.note));
  ck('each lesson carries a table card', meta.every(m=>m.tables >= 1), meta.map(m=>m.tables));

  const t = await p.evaluate((N) => {
    // ── exact fractions: [num, den] with den > 0, always reduced ────────────
    const gcd = (a, c) => { a = Math.abs(a); c = Math.abs(c); while (c) [a, c] = [c, a % c]; return a; };
    const R = (n, d) => { if (d < 0) { n = -n; d = -d; } const g = gcd(n, d) || 1; return [n/g, d/g]; };
    const add = (x, y) => R(x[0]*y[1] + y[0]*x[1], x[1]*y[1]);
    const sub = (x, y) => R(x[0]*y[1] - y[0]*x[1], x[1]*y[1]);
    const cmp = (x, y) => x[0]*y[1] - y[0]*x[1];
    const eq = (x, y) => x && y && cmp(x, y) === 0;
    const lcm = (a, c) => a * c / gcd(a, c);
    const parse = s => { s = String(s).trim(); let m;
      if ((m = s.match(/^(\d+) (\d+)\/(\d+)$/))) return R(+m[1]*+m[3] + +m[2], +m[3]);
      if ((m = s.match(/^(\d+)\/(\d+)$/))) return R(+m[1], +m[2]);
      if ((m = s.match(/^(\d+)$/))) return [+m[1], 1];
      return null; };
    const fmt = x => { x = R(x[0], x[1]); if (x[1] === 1) return String(x[0]);
      const w = Math.floor(x[0]/x[1]), r = x[0] - w*x[1]; return w ? `${w} ${r}/${x[1]}` : `${r}/${x[1]}`; };
    const H = [1, 2], ZERO = [0, 1], ONE = [1, 1];
    const bm = x => { const d = [ZERO, H, ONE].map(b => { const s = sub(x, b); return [Math.abs(s[0]) / s[1], b]; }).sort((a, c) => a[0] - c[0]);
      return d[0][0] === d[1][0] ? null : d[0][1]; };
    const whole = x => { const w = Math.floor(x[0]/x[1]); const f = sub(x, [w, 1]); const c = cmp(f, H); return c === 0 ? null : [w + (c > 0 ? 1 : 0), 1]; };
    const half = x => { const w = Math.floor(x[0]/x[1]); const f = sub(x, [w, 1]); const b = bm(f); return b && add([w, 1], b); };
    // expression evaluator: + − and parentheses over mixed numbers and fractions
    const evalx = s => {
      const tk = s.match(/\d+ \d+\/\d+|\d+\/\d+|\d+|[+−()]/g); let i = 0;
      const prim = () => { const x = tk[i++]; if (x === '(') { const v = expr(); i++; return v; } return parse(x); };
      const expr = () => { let v = prim(); while (i < tk.length && (tk[i] === '+' || tk[i] === '−')) { const op = tk[i++]; const w = prim(); v = op === '+' ? add(v, w) : sub(v, w); } return v; };
      return expr(); };

    const U = n => DATA.records['unit-m7u'+n];
    const qs = N.flatMap(n => U(n).questions.map(q => Object.assign({n}, q)));
    const ansOf = q => q && q.opts[q.ans];
    const find = (n, re) => U(n).questions.find(q => re.test(q.q));
    const strip = o => String(o).replace(/^About /, '').replace(/ (mile|miles|yard|yards|gallon|cup|cups|inches|liter|liters)$/, '');

    // 1. "What is <expression>?" — the answer re-derived; every wrong option a different value.
    const worked = qs.filter(q => /^What is [\d\/ +−()]+\?$/.test(q.q)).map(q => {
      const v = evalx(q.q.slice(8, -1));
      const vals = q.opts.map(parse);
      return {n:q.n, q:q.q, want: fmt(v), got: ansOf(q), right: ansOf(q) === fmt(v),
              differ: vals.every((x, i) => i === q.ans || (x && !eq(x, v))) && new Set(vals.map(x => x && fmt(x))).size === 4};
    });
    // 2. Benchmark estimates (Lesson 1).
    const bench = qs.filter(q => /using the benchmarks 0, 1\/2 and 1\.$/.test(q.q)).map(q => {
      const m = q.q.match(/^Estimate (\S+) ([+−]) (\S+) using/);
      const a = bm(parse(m[1])), c = bm(parse(m[3]));
      const v = m[2] === '+' ? add(a, c) : sub(a, c);
      return {q:q.q, ok: a && c && eq(parse(strip(ansOf(q))), v) && q.opts.filter(o => eq(parse(strip(o)), v)).length === 1};
    });
    // 3. Mixed-number estimates (Lesson 6).
    const mixedEst = qs.filter(q => /^Estimate .+ by rounding each to the nearest (whole number|half)\.$/.test(q.q)).map(q => {
      const m = q.q.match(/^Estimate (.+) by rounding each to the nearest (whole number|half)\.$/);
      const r = m[2] === 'half' ? half : whole;
      const tk = m[1].split(/ ([+−]) /);
      let v = r(parse(tk[0]));
      for (let i = 1; i < tk.length; i += 2) { const w = r(parse(tk[i+1])); v = tk[i] === '+' ? add(v, w) : sub(v, w); }
      return {q:q.q, want: fmt(v), got: ansOf(q), ok: eq(parse(strip(ansOf(q))), v) && q.opts.filter(o => eq(parse(strip(o)), v)).length === 1};
    });
    const rounding = qs.filter(q => /^What is .+ rounded to the nearest (whole number|half)\?$/.test(q.q)).map(q => {
      const m = q.q.match(/^What is (.+) rounded to the nearest (whole number|half)\?$/);
      const v = (m[2] === 'half' ? half : whole)(parse(m[1]));
      return {q:q.q, ok: v && ansOf(q) === fmt(v)};
    });
    const closest = qs.filter(q => /^Which fraction is closest to (0|1\/2|1)\?$/.test(q.q)).map(q => {
      const target = parse(q.q.match(/closest to (\S+)\?$/)[1]);
      const hits = q.opts.map((o, i) => eq(bm(parse(o)), target) ? i : -1).filter(i => i >= 0);
      return {q:q.q, ok: hits.length === 1 && hits[0] === q.ans};
    });

    // 4. Word problems and set-ups, re-derived here.
    const F = parse, S = (...xs) => xs.reduce(add), D = (x, y) => sub(x, y);
    const W = [
      [1, /Mara walks 5\/6 mile/, 'About ' + fmt(add(bm(F('5/6')), bm(F('1/10')))) + ' mile'],
      [1, /jug holds 9\/10 liter/, 'About ' + fmt(sub(bm(F('9/10')), bm(F('5/11')))) + ' liter'],
      [1, /8\/15 \+ 7\/12 more or less than 1/, cmp(add(F('8/15'), F('7/12')), ONE) > 0 ? 'More than 1' : 'Less than 1'],
      [1, /Ari needs 5\/9 yard/, 'needs about ' + fmt(sub(add(bm(F('5/9')), bm(F('11/12'))), ONE)) + ' yard more'],
      [1, /Ken says 12\/13 − 1\/11 is about 1\/2/, 'difference is about ' + fmt(sub(bm(F('12/13')), bm(F('1/11'))))],
      [1, /1\/8 \+ 1\/10, or 1\/2/, cmp(add(F('1/8'), F('1/10')), H) < 0 ? '1/2,' : '1/8 + 1/10,'],
      [2, /common denominator for 5\/6 and 1\/9/, String(lcm(6, 9))],
      [2, /least common denominator of 2\/9 and 1\/6/, String(lcm(9, 6))],
      [2, /Rename 3\/5 with a denominator of 20/, (3 * 20 / 5) + '/20'],
      [2, /2\/7 and 1\/3 renamed/, `${2 * 21 / 7}/21 and ${1 * 21 / 3}/21`],
      [2, /Sam writes 5\/6 = 10\/12 and 3\/4 = 6\/12/, '3/4 should be ' + (3 * 12 / 4) + '/12'],
      [2, /cut into 4 equal slices .* into 10/, String(lcm(4, 10))],
      [2, /months are in 5\/6 of a year/, String(12 * 5 / 6)],
      [2, /Is 24 the least common denominator of 3\/8 and 5\/12/, lcm(8, 12) === 24 ? 'Yes' : 'No'],
      [2, /Kai says 30/, 30 % 4 === 0 ? 'Yes' : 'No'],
      [2, /4\/9 = □\/27/, String(4 * 27 / 9)],
      [2, /1\/5 and 7\/15/, String(lcm(5, 15))],
      [2, /least common denominator of 1\/2, 5\/6 and 3\/8/, String(lcm(lcm(2, 6), 8))],
      [3, /Ana walks 3\/8 mile .* 1\/5 mile/, fmt(add(F('3/8'), F('1/5'))) + ' mile'],
      [3, /1\/6 of the books .* 3\/5/, fmt(add(F('1/6'), F('3/5')))],
      [3, /add 3\/10 \+ 1\/5\. Lee writes 5\/10 and Ruth writes 1\/2/, eq(F('5/10'), F('1/2')) && eq(add(F('3/10'), F('1/5')), F('1/2')) ? 'Both' : 'Only'],
      [3, /1\/4 \+ 1\/6 using 24/, eq(add(F('6/24'), F('4/24')), add(F('3/12'), F('2/12'))) ? 'No' : 'Yes'],
      [3, /1\/5 \+ □ = 7\/10/, fmt(sub(F('7/10'), F('1/5')))],
      [3, /Maya spends 1\/3 .* 5\/12/, fmt(add(F('1/3'), F('5/12')))],
      [5, /Ivy has 5\/6 gallon .* 1\/8 gallon .* 1\/2 gallon/, fmt(sub(F('5/6'), add(F('1/8'), F('1/2')))) + ' gallon'],
      [5, /7\/10 cup of flour and 1\/4 cup/, fmt(sub(F('7/10'), F('1/4'))) + ' cup'],
      [5, /1 − □ = 1\/6 \+ 3\/10/, fmt(sub(ONE, add(F('1/6'), F('3/10'))))],
      [5, /Omar practices piano for 3\/5 .* 1\/6 .* 1\/4/, (() => { const s = S(F('3/5'), F('1/6'), F('1/4')); return (cmp(s, ONE) > 0 ? 'More than 1 hour, by ' : 'Less than 1 hour, by ') + fmt(cmp(s, ONE) > 0 ? sub(s, ONE) : sub(ONE, s)) + ' hour'; })()],
      [5, /Lu writes 11\/12 − 3\/8/, 'difference is about ' + fmt(sub(bm(F('11/12')), bm(F('3/8'))))],
      [5, /least common denominator for 7\/9 and 1\/6/, String(lcm(9, 6))],
      [5, /ribbon is 1 yard long\. Jen cuts off 7\/10/, fmt(sub(ONE, F('7/10'))) + ' yard'],
      [6, /dog is 23 5\/8 .* cat is 9 1\/5/, 'About ' + fmt(sub(whole(F('23 5/8')), whole(F('9 1/5')))) + ' inches'],
      [6, /2 4\/5 miles .* 4 1\/3 miles/, 'About ' + fmt(add(whole(F('2 4/5')), whole(F('4 1/3')))) + ' miles'],
      [6, /3 1\/8 cups .* 6 5\/7 cups/, 'About ' + fmt(add(whole(F('3 1/8')), whole(F('6 5/7')))) + ' cups'],
      [6, /Zoe works out 8 1\/6 − 2 6\/7 = 6 13\/42/, (() => { const e = sub(whole(F('8 1/6')), whole(F('2 6/7')));
          return (cmp(sub(F('6 13/42'), e), ONE) > 0 ? 'No: ' : 'Yes: ') + '8 − 3 = ' + fmt(e); })()],
      [6, /Pam has 10 yards .* 3 7\/8 .* 5 4\/9/, (() => { const e = add(whole(F('3 7/8')), whole(F('5 4/9'))); return (cmp(e, [10,1]) < 0 ? 'Yes: about 4 + 5 = ' : 'No: ') + fmt(e); })()],
      [6, /Ben rounds both 4 3\/5 and 2 5\/8 up/, cmp(add(F('5'), F('3')), add(F('4 3/5'), F('2 5/8'))) > 0 ? 'more than the exact sum' : 'less'],
    ].map(([n, re, want]) => { const q = find(n, re); return {n, re:String(re), want, got: ansOf(q), ok: !!q && String(ansOf(q)).includes(want)}; });
    // Pick-the-pair and pick-the-equation items, checked by trying every option.
    const dani = (() => { const q = find(1, /Dani says/); const hits = q.opts.map((o, i) => { const x = parse(o); return x[1] > 2*x[0] && eq(bm(x), H) ? i : -1; }).filter(i => i >= 0); return hits.length === 1 && hits[0] === q.ans && q.opts.every(o => { const x = parse(o); return x[1] > 2*x[0]; }); })();
    const sumNear1 = (() => { const q = find(1, /Which sum is closest to 1\?/); const g = q.opts.map(o => { const v = evalx(o); const d = sub(v, ONE); return Math.abs(d[0]) / d[1]; }); return g.indexOf(Math.min(...g)) === q.ans && g.filter(x => x === Math.min(...g)).length === 1; })();
    const notEquiv = (() => { const q = find(2, /NOT equivalent to 2\/3/); const hits = q.opts.map((o, i) => eq(parse(o), F('2/3')) ? -1 : i).filter(i => i >= 0); return hits.length === 1 && hits[0] === q.ans; })();
    const commonList = (() => { const q = find(2, /only common denominators for 3\/10 and 1\/4/); const ok = q.opts.map(o => o.match(/\d+/g).every(x => +x % 10 === 0 && +x % 4 === 0)); return ok.filter(Boolean).length === 1 && ok[q.ans]; })();
    const diffQ = (() => { const q = find(5, /difference of 1\/4/); const hits = q.opts.map((o, i) => { const [a, c] = o.split(' and ').map(parse); return eq(sub(a, c), F('1/4')) ? i : -1; }).filter(i => i >= 0); return hits.length === 1 && hits[0] === q.ans; })();
    const checkQ = (() => { const q = find(5, /Which addition checks that 5\/8 − 1\/6 = 11\/24/); const true_ = q.opts.map((o, i) => { const [l, r] = o.split(' = '); return /\+/.test(l) && eq(evalx(l), parse(r)) && eq(parse(r), F('5/8')) ? i : -1; }).filter(i => i >= 0);
      return eq(sub(F('5/8'), F('1/6')), F('11/24')) && true_.length === 1 && true_[0] === q.ans; })();

    // 5. The practice pages' own numbers, listed independently of the builder.
    const PAIRS = [['1/6','5/12'],['2/6','7/12'],['11/12','1/6'],['5/8','7/8'],['7/8','5/12'],['9/10','5/6'],['11/18','2/9'],['24/25','1/9'],
      ['3/36','1/10'],['3/8','3/5'],['7/8','3/4'],['1/3','1/4'],['2/5','1/3'],['2/3','5/6'],['3/8','2/3'],['1/6','3/4'],['2/5','1/6'],['1/3','4/5'],
      ['5/8','3/4'],['3/10','8/9'],['5/12','3/5'],['7/9','2/3'],['3/8','9/20'],['2/3','3/4'],['11/12','4/5'],['1/8','1/3'],['5/12','1/4'],
      ['1/4','1/10'],['1/3','3/8'],['3/8','1/8'],['1/3','1/6'],['3/8','1/6'],['1/8','1/6'],['1/10','2/5'],['2/3','1/5'],['9/10','1/5'],['1/15','1/6'],
      ['7/16','1/4'],['2/3','7/12'],['4/9','1/4'],['2/5','1/4'],['7/8','2/3'],['11/12','2/3'],['7/18','5/9'],['7/8','1/12'],['11/18','4/9'],
      ['13/14','2/7'],['1/6','7/10'],['3/4','1/4'],['3/4','1/3'],['1/4','3/8'],['2/3','1/4'],['5/6','1/4'],
      ['2 1/4','1 5/8'],['2 5/9','1 1/3'],['12 1/3','2 1/4'],['10 5/6','2 3/8'],['4 5/8','3 1/4'],['2 2/9','9 3/4'],['13 1/12','1 9/10']];
    const LITERAL = ['1/2 + 1/3','1/2 + 1/4','1/2 + 2/5','1/7 + 1/2','1/2 − 3/16','7/8 − 1/2','9/10 − 4/8','1/2 + 1/6'];
    const SINGLES = ['27/50','37/40','26/50','24/25','2/15','1/16','11/18','13/15','1/30','4/50','2/100','7/16','3/16','7/18','13/14','47/70','9/14','1/14','25/36',
      '2 1/4','1 5/8','2 7/8','2 3/4','1 5/7','2 5/9','1 1/3','3 5/8','2 1/8','12 1/3','6 7/12','2 2/3','10 5/6','2 3/8','2 7/9','14 4/9','4 5/8','3 1/4','9 3/4','1 9/10'];
    const key = x => fmt(x);
    const PK = new Set(PAIRS.map(([a, c]) => [key(parse(a)), key(parse(c))].sort().join('|')));
    const SK = new Set(SINGLES.map(s => key(parse(s))));
    const vals = s => (s.match(/(?<![\d\/])(\d+ \d+\/\d+|\d+\/\d+)(?![\d\/])/g) || []).map(x => key(parse(x)));
    const pairHit = s => { const v = [...new Set(vals(s))]; for (let i = 0; i < v.length; i++) for (let j = i + 1; j < v.length; j++) if (PK.has([v[i], v[j]].sort().join('|'))) return v[i] + ' & ' + v[j]; return null; };
    const reused = [];
    for (const q of qs) {
      for (const s of [q.q, ...q.opts]) { const h = pairHit(s); if (h) reused.push(q.n + '/' + q.id + ': ' + h); }
      for (const v of vals([q.q, ...q.opts].join(' | '))) if (SK.has(v)) reused.push(q.n + '/' + q.id + ': ' + v);
      for (const l of LITERAL) if (!/^\d+\/\d+$/.test(l) && q.q.includes(l)) reused.push(q.n + '/' + q.id + ': ' + l);
    }

    const lean = qs.filter(q =>
      /\b(the|that) same\b|\bfrom before\b|\bthe previous\b|\bworksheet\b|\bpractice (page|sheet)\b/i.test(q.q) ||
      /\b(all|none|both) of the above\b|\b(first|second|third|fourth|last) (option|choice|answer)\b/i.test(q.q + ' ' + q.opts.join(' '))).map(q => q.n+'/'+q.id);
    const selfAns = qs.filter(q => /^What is/.test(q.q) && q.q.replace(/^What is /, '').replace(/\?$/, '').split(/ [+−] |[()]/).map(s => s.trim()).includes(ansOf(q))).map(q => q.n+'/'+q.id);
    const blob = N.map(n => JSON.stringify(U(n))).join(' ');
    return {worked, bench, mixedEst, rounding, closest, W, dani, sumNear1, notEquiv, commonList, diffQ, checkQ, reused, lean, selfAns,
      exclaim: qs.some(q => /!/.test(q.q + q.ex.main + q.ex.tip + q.opts.join(' '))) || N.some(n => U(n).cards.some(c => /!/.test(c.def))),
      british: /\b(colour|metre|centre|favour|grey|neighbour|organis|realis|litre)\w*/i.test(blob),
      marks: /\b(she got|she scored|\d+ out of \d+|she was marked|marked (right|wrong) on|her (score|grade)|scored)\b/i.test(blob) || /@/.test(blob)};
  }, NEW);
  ck('every "What is …?" re-derived here exactly (gcd arithmetic, parentheses honored)',
     t.worked.length >= 12 && t.worked.every(x=>x.right), t.worked.filter(x=>!x.right).concat([{count:t.worked.length}]));
  ck('every wrong option there is a different value from the answer and from each other', t.worked.every(x=>x.differ), t.worked.filter(x=>!x.differ));
  ck('benchmark estimates: the answer is the benchmark sum/difference, and only one option is', t.bench.length >= 2 && t.bench.every(x=>x.ok), t.bench);
  ck('mixed-number estimates and roundings follow their own rule, one right option each',
     t.mixedEst.length >= 3 && t.mixedEst.every(x=>x.ok) && t.rounding.length >= 3 && t.rounding.every(x=>x.ok), [t.mixedEst, t.rounding]);
  ck('"which fraction is closest to …" has exactly one option on that benchmark', t.closest.length === 3 && t.closest.every(x=>x.ok), t.closest);
  ck('word problems and set-ups re-derived', t.W.every(w=>w.ok), t.W.filter(w=>!w.ok));
  ck('pick-one items (Dani, sum near 1, not equivalent, common list, difference, check) have exactly one true option',
     t.dani && t.sumNear1 && t.notEquiv && t.commonList && t.diffQ && t.checkQ, [t.dani, t.sumNear1, t.notEquiv, t.commonList, t.diffQ, t.checkQ]);
  ck('none of the practice pages\' own pairs or distinctive numbers is reused', t.reused.length === 0, t.reused);
  ck('no stem leans on a sibling or a worksheet, no positional options', t.lean.length === 0, t.lean);
  ck('no worked stem contains its own answer', t.selfAns.length === 0, t.selfAns);
  ck('no exclamation marks, American spelling, no mark, score or email anywhere', !t.exclaim && !t.british && !t.marks, t);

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
     rounds.every(r => r.dealt === 10 && r.logged && r.total === r.dealt), rounds);

  const decks = await p.evaluate(async (N) => {
    const r = [];
    for (const n of N) {
      const id = 'unit-m7u'+n;
      cardState = {}; go('cards', {unitId:id, classId:'math'});
      await new Promise(res=>setTimeout(res,20));
      const total = cardState.order.length; let seen = 0, table = false;
      while (cardState && cardState.unitId === id && seen < 40) {
        if (document.querySelector('#screen .gtable')) table = true;
        const knew = [...document.querySelectorAll('button')].find(b => /Knew it/.test(b.textContent));
        if (!knew) break; seen++; knew.click(); await new Promise(res => setTimeout(res, 5));
      }
      r.push({n, total, seen, table});
    }
    return r;
  }, NEW);
  ck('every flashcard deck walks to the end, and its table card draws', decks.every(d => d.total >= 8 && d.seen === d.total && d.table), decks);

  out.forEach(r => console.log((r.ok ? ' ok ' : 'FAIL ') + r.n + (r.ok ? '' : ' -> ' + String(JSON.stringify(r.got)).slice(0,700))));
  console.log(out.every(r=>r.ok) ? 'ALL PASS' : 'FAILURES');
  console.log('page errors:', errs.length ? errs.slice(0,5) : 'none');
  await b.close();
  if (!out.every(r=>r.ok) || errs.length) process.exit(1);
})();
