/* The History teacher's note of 12/11, as the app carries it. Points the
   clock at Monday 12/14 so it cannot rot, and pins: the Colonial America quiz
   suggestion on Wednesday 12/16, the Study Menu due the same day as a History
   note that reaches Coming up and names the signature and the strategy, the
   Unit 8 shelf that covers the quiz, and no name in anything shipped. */
const { chromium } = require('playwright');
const port = process.argv[2] || 8427;
let fails = 0;
const ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) fails++; };
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage();
  const errs = []; pg.on('pageerror', e => errs.push(e.message));
  await pg.goto(`http://localhost:${port}/index.html`, {waitUntil:'networkidle'});
  const r = await pg.evaluate(async () => {
    const q = SUGGESTED_ASSESS.find(s => s.id === 'sg-hist-2026-12-16');
    const ev = CAL.events.find(e => e.name === 'Colonial America Study Menu due');
    AZ.today = () => '2026-12-14'; AZ.nowMinutes = () => 6 * 60;
    go('today');
    const txt = document.getElementById('screen').textContent;
    const lib = CONTENT_LIBRARY.filter(f => /history-unit8-/.test(f));
    const titles = [];
    for (const f of lib) { const j = await (await fetch(f, {cache:'no-store'})).json();
      Object.values(j.records).forEach(u => titles.push(u.title)); }
    return {q, ev, coming: /Colonial America Study Menu due/.test(txt),
            onDay: eventsOn('2026-12-16').some(e => e.name === 'Colonial America Study Menu due'),
            wd: new Date('2026-12-16T12:00:00Z').getUTCDay(), titles,
            ids: SUGGESTED_ASSESS.map(s => s.id)};
  });
  ok(r.q && r.q.date === '2026-12-16' && r.q.kind === 'quiz' && r.q.classId === 'history', 'Colonial America quiz suggested for 12/16, History');
  ok(r.wd === 3, '12/16 is a Wednesday');
  ok(r.ev && r.ev.start === '2026-12-16' && !r.ev.end && r.ev.kind === 'note' && r.ev.classId === 'history', 'Study Menu due is a one-day History note on 12/16');
  ok(r.ev && /sign/i.test(r.ev.note) && /strategy/i.test(r.ev.note) && /Monday/.test(r.ev.note), 'the note names the signature, the strategy and Monday\'s review sheet');
  ok(r.onDay, 'it lands on 12/16');
  ok(r.coming, 'it reaches Coming up from Monday 12/14');
  ok(r.titles.filter(t => /^Unit 8 · /.test(t)).length === 4, 'the four-part Unit 8 shelf is in the library');
  ok(new Set(r.ids).size === r.ids.length, 'suggestion ids unique');
  ok(!/@|\b(Mr|Mrs|Ms|Dr)\.|\d+\s*%/i.test(JSON.stringify([r.q, r.ev])), 'no name, email or percentage');
  ok(errs.length === 0, 'no page errors ' + JSON.stringify(errs));
  await b.close();
  console.log(fails ? `${fails} FAILED` : 'ALL PASS');
  process.exit(fails ? 1 : 0);
})();
