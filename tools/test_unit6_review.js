/* Unit 6 · Test Review: Extra Study (unit-m6-review), from the Topic 6 extra
   study sheet in River's Unit 6 folder. Ships LIVE. Pins: the flags and the
   Unit 6 shelf (the review after Lessons 2–4), every "Divide:" / "Multiply:"
   answer re-derived HERE with exact scaled-integer arithmetic, four unique
   options with answers in all four slots, none of the sheet's own numbers in a
   graded stem or option, the closer-compatible-number estimate, a full round
   of 10, the deck, and a mark sweep. */
const { chromium } = require('playwright');
const PORT = process.argv[2] || 8427;
const scale = s => { const [i, f = ''] = String(s).replace(/,/g, '').split('.'); return {n: BigInt(i + f), d: f.length}; };
const exact = (a, b, op) => {               // a op b as a decimal string, exactly (terminating only)
  const A = scale(a), B = scale(b);
  if (op === '×') { const n = A.n * B.n, d = A.d + B.d; return fmt(n, d); }
  let num = A.n * 10n ** BigInt(B.d), den = B.n * 10n ** BigInt(A.d), d = 0;
  while (num % den !== 0n && d < 12) { num *= 10n; d++; }
  if (num % den !== 0n) return null;
  return fmt(num / den, d);
};
const fmt = (n, d) => { let s = n.toString().padStart(d + 1, '0'); if (d) s = s.slice(0, -d) + '.' + s.slice(-d); s = s.includes('.') ? s.replace(/0+$/, '').replace(/\.$/, '') : s; return s; };
const norm = s => fmt(scale(s).n, scale(s).d);
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({viewport:{width:390,height:844}});
  const errs = []; p.on('pageerror', e => errs.push(String(e.message)));
  await p.goto(`http://localhost:${PORT}/index.html`, {waitUntil:'networkidle'});
  await p.evaluate(() => (typeof booted !== 'undefined' ? booted : null));
  const out = []; const ck = (n, ok, got) => out.push({n, ok: !!ok, got});

  const f = await p.evaluate(async () => {
    const j = await (await fetch('./content/math-u6-review.json', {cache:'no-store'})).json();
    const u = j.records['unit-m6-review']; DATA.records[u.id] = u;
    for (const n of [2,3,4]) {
      const k = await (await fetch(`./content/math-u6-l${n}.json`, {cache:'no-store'})).json();
      const v = k.records['unit-m6u'+n]; DATA.records[v.id] = v;
    }
    saveLocal();
    const sh = shelvesFor('math').shelves.find(s => s.name === 'Unit 6');
    return {u, inLib: CONTENT_LIBRARY.includes('content/math-u6-review.json'),
            live: units().some(x => x.id === u.id) && !drafts().some(x => x.id === u.id),
            past: u.updatedAt < Date.now() - 3600e3, parts: sh && sh.lessons.map(x => x.id)};
  });
  const u = f.u;
  ck('listed in CONTENT_LIBRARY, no status, live and not in the review queue', f.inLib && !('status' in u) && f.live, f.inLib);
  ck('math, Unit 6 series, prep, quarter 2, libv 1, round 10, stamped in the past',
     u.classId === 'math' && u.series === 'Unit 6' && u.prep && u.quarter === 2 && u.libv === 1 && u.round === 10 && f.past);
  ck('the Unit 6 shelf reads Lessons 2, 3, 4, then the review',
     JSON.stringify(f.parts) === JSON.stringify(['unit-m6u2','unit-m6u3','unit-m6u4','unit-m6-review']), f.parts);
  ck('at least 10 cards and 20 questions, all three levels',
     u.cards.length >= 10 && u.questions.length >= 20 && [1,2,3].every(l => u.questions.some(q => q.lv === l)));

  const bad = [];
  let worked = 0;
  for (const q of u.questions) {
    const m = q.q.match(/^(?:Divide|Multiply|Mentally (?:divide|multiply)): ([\d.,]+) ([÷×]) ([\d.,]+)$/);
    if (!m) continue;
    worked++;
    const want = exact(m[1], m[3], m[2]);
    if (norm(q.opts[q.ans]) !== want) bad.push([q.q, q.opts[q.ans], want]);
    q.opts.forEach((o, i) => { if (i !== q.ans && norm(o) === want) bad.push([q.q, 'distractor equals answer', o]); });
  }
  ck('every worked "Divide:/Multiply:" answer re-derived exactly, no distractor equal to it', worked >= 10 && !bad.length, {worked, bad});
  ck('four unique options and answers in all four slots',
     u.questions.every(q => q.opts.length === 4 && new Set(q.opts).size === 4) && [0,1,2,3].every(i => u.questions.some(q => q.ans === i)));
  const graded = u.questions.map(q => [q.q, ...q.opts].join(' ')).join(' \n ');
  const sheet = /(?<![\d.])(6\.3|18\.72|56\.4|860|58\.7|9\.2|126|36\.8|1\.44|7\.56|3\.15|52\.8|0\.48|0\.93|63\.7|4\.2|4\.38|86\.247|6,384|146)(?!\d)/;
  ck('none of the sheet\'s own numbers in a graded stem or option', !sheet.test(graded), (graded.match(sheet) || [])[0]);
  const est = u.questions.find(q => /61\.6 ounces/.test(q.q));
  ck('the estimate question picks the closer compatible number (63 ÷ 9 = 7)', est && /^63 ÷ 9 = 7/.test(est.opts[est.ans]) && 61.6 / 9 > 6.5);
  ck('dividing by a decimal is covered (both points moved)',
     u.questions.filter(q => /÷ 0\.\d/.test(q.q)).length >= 3 && u.cards.some(c => /BOTH numbers/.test(c.def)));
  ck('no stem leans on a sibling, no positional reference',
     u.questions.every(q => !/^(the same|that same)\b/i.test(q.q) && !/\b(all|none) of the above\b/i.test(q.q + q.opts.join(' '))));

  const quiz = await p.evaluate(async () => {
    quizState = null; go('quiz', {unitId:'unit-m6-review', classId:'math'});
    let guard = 0;
    while (view === 'quiz' && guard++ < 80) {
      const opts = [...document.querySelectorAll('#screen .opt:not([disabled])')];
      if (opts.length) { opts[0].click(); await new Promise(r => setTimeout(r, 6)); }
      await new Promise(r => setTimeout(r, 8));
      const next = document.querySelector('#screen .btn-primary, #screen .explain.go-on');
      if (next) { next.click(); await new Promise(r => setTimeout(r, 8)); continue; }
      if (!opts.length) break;
    }
    const l = all('log').find(x => x.unitId === 'unit-m6-review' && x.mode === 'quiz');
    return {logged: !!l, total: l && l.total};
  });
  ck('a full quiz round of 10 completes and logs', quiz.logged && quiz.total === 10, quiz);
  const deck = await p.evaluate(async () => {
    go('cards', {unitId:'unit-m6-review', classId:'math'});
    const total = cardState.order.length; let seen = 0;
    while (cardState && cardState.unitId === 'unit-m6-review' && seen < 40) {
      const knew = [...document.querySelectorAll('button')].find(b => /Knew it/.test(b.textContent));
      if (!knew) break; seen++; knew.click(); await new Promise(r => setTimeout(r, 5));
    }
    return {seen, total};
  });
  ck('the whole deck walks to the end', deck.total >= 10 && deck.seen === deck.total, deck);
  ck('no mark, score or email in the shipped record', !/\bscored?\b|she got|out of \d|@/i.test(JSON.stringify(u)));

  out.forEach(r => console.log((r.ok ? ' ok ' : 'FAIL ') + r.n + (r.ok ? '' : ' -> ' + JSON.stringify(r.got).slice(0, 300))));
  console.log(out.every(r => r.ok) ? 'ALL PASS' : 'FAILURES');
  console.log('page errors:', errs.length ? errs.slice(0, 10) : 'none');
  await b.close();
  if (!out.every(r => r.ok) || errs.length) process.exit(1);
})();
