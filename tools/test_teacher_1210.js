/* The English & Writing teacher's note of 12/10, as the app carries it.
   Points the clock at Monday 12/14 so it cannot rot, and pins: the Unit 6
   vocabulary quiz suggestion on Wednesday 12/16, the 12/11 essay and grammar
   quiz still listed, the fixer deadline on Thursday 12/17 as a Writing note
   that reaches Coming up, the post-break test only once the 12/18 newsletter dated it, and no
   name or late-penalty detail in anything shipped. */
const { chromium } = require('playwright');
const port = process.argv[2] || 8427;
let fails = 0;
const ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) fails++; };
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage();
  const errs = []; pg.on('pageerror', e => errs.push(e.message));
  await pg.goto(`http://localhost:${port}/index.html`, {waitUntil:'networkidle'});
  const r = await pg.evaluate(() => {
    const sg = id => SUGGESTED_ASSESS.find(s => s.id === id);
    const fx = CAL.events.find(e => e.name === 'Grammar quiz fixers due');
    AZ.today = () => '2026-12-14'; AZ.nowMinutes = () => 6 * 60;
    go('today');
    const txt = document.getElementById('screen').textContent;
    return {vq: sg('sg-eng-2026-12-16'), essay: sg('sg-wri-2026-12-11-essay'),
            gram: sg('sg-wri-2026-12-11-gram'), fx,
            onDay: eventsOn('2026-12-17').some(e => e === fx || e.name === 'Grammar quiz fixers due'),
            coming: /Grammar quiz fixers due/.test(txt),
            postBreak: SUGGESTED_ASSESS.filter(s => /vocabulary test/i.test(s.title)).every(s => s.date === '2027-01-06'),
            wd16: new Date('2026-12-16T12:00:00Z').getUTCDay(),
            wd17: new Date('2026-12-17T12:00:00Z').getUTCDay(),
            ids: SUGGESTED_ASSESS.map(s => s.id), cls: CLASS_BY_ID && !!CLASS_BY_ID.english};
  });
  ok(r.vq && r.vq.date === '2026-12-16' && r.vq.kind === 'quiz' && r.vq.classId === 'english', 'Unit 6 vocabulary quiz suggested for 12/16, English');
  ok(r.vq && /Unit 6/.test(r.vq.title), 'its title names Unit 6');
  ok(r.wd16 === 3 && r.wd17 === 4, '12/16 is a Wednesday and 12/17 a Thursday, as the note says');
  ok(r.essay && r.gram && r.essay.date === '2026-12-11' && r.gram.date === '2026-12-11', 'the 12/11 essay and grammar quiz still listed');
  ok(r.fx && r.fx.start === '2026-12-17' && !r.fx.end && r.fx.classId === 'writing' && r.fx.kind === 'note', 'fixer deadline is a one-day Writing note on 12/17');
  ok(r.onDay, 'the deadline lands on 12/17');
  ok(r.coming, 'it reaches Coming up from Monday 12/14');
  ok(r.postBreak, 'the post-break vocabulary test appears only once dated (1/6, from the 12/18 newsletter)');
  ok(new Set(r.ids).size === r.ids.length, 'suggestion ids unique');
  const shipped = JSON.stringify([r.vq, r.fx]);
  ok(!/@|\b(Mr|Mrs|Ms|Dr)\.|\d+\s*%|late/i.test(shipped), 'no name, email, percentage or late-penalty detail');
  ok(errs.length === 0, 'no page errors ' + JSON.stringify(errs));
  await b.close();
  console.log(fails ? `${fails} FAILED` : 'ALL PASS');
  process.exit(fails ? 1 : 0);
})();
