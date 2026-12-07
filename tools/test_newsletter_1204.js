/* The 4th Grade Newsletter and Cub Hub of 12/4, as the app carries them.
   Pins the facts by id and by the clock (pointed at Monday 12/7):
   - four assessments, each dated, each saying what it covers
   - the Hydrosphere study guide and the lost-and-found day are notes
   - 12/18 prints the real 11:40 dismissal, never the usual time
   - Spotlight Spectacular is a 1:15 PM show, not a "night"
   - report cards 1/8, and the Hydrosphere test still on 12/15 */
const { chromium } = require('playwright');
const port = process.argv[2] || 8302;
let fails = 0;
const ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) fails++; };
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage();
  const errs = []; pg.on('pageerror', e => errs.push(e.message));
  await pg.goto(`http://localhost:${port}/index.html`, {waitUntil:'networkidle'});
  const r = await pg.evaluate(() => {
    const by = id => SUGGESTED_ASSESS.find(s => s.id === id);
    const ev = n => CAL.events.find(e => e.name === n);
    const pick = s => s && {t: s.title, d: s.date, c: s.classId, k: s.kind};
    AZ.today = () => '2026-12-07';
    AZ.nowMinutes = () => 6 * 60;
    go('today');
    const txt = document.getElementById('screen').textContent;
    const er = earlyReleaseOn('2026-12-18');
    return {
      fig: pick(by('sg-eng-2026-12-08')), u6: pick(by('sg-math-2026-12-11')),
      gram: pick(by('sg-wri-2026-12-11-gram')), essay: pick(by('sg-wri-2026-12-11-essay')),
      hyd: pick(by('sg-sci-2026-12-15')),
      sg: ev('Hydrosphere study guide handed out'), lf: ev('Lost and found donated'),
      er: er && {d: er.dismiss, n: er.note}, rc: ev('Quarter 2 report cards'),
      ss: ev('Spotlight Spectacular'),
      dupIds: SUGGESTED_ASSESS.length !== new Set(SUGGESTED_ASSESS.map(s => s.id)).size,
      dupEvents: CAL.events.filter(e => /^Early release — last day before Winter Break$/.test(e.name)).length,
      coming: /Hydrosphere study guide/.test(txt),
      hours: JSON.stringify(STUDENT_HOURS)
    };
  });
  ok(r.fig && r.fig.d === '2026-12-08' && r.fig.c === 'english' && r.fig.k === 'quiz' && /figurative/i.test(r.fig.t), 'Figurative language quiz, English, 12/8');
  ok(r.u6 && r.u6.d === '2026-12-11' && r.u6.c === 'math' && r.u6.k === 'test' && /Unit 6/.test(r.u6.t) && /dividing decimals/.test(r.u6.t), 'Unit 6 dividing-decimals test, 12/11');
  ok(r.gram && r.gram.d === '2026-12-11' && r.gram.c === 'writing' && /predicate adjectives/i.test(r.gram.t) && /degrees of adjectives/i.test(r.gram.t), 'Grammar quiz names all three topics, 12/11');
  ok(r.essay && r.essay.d === '2026-12-11' && r.essay.c === 'writing' && r.essay.k === 'test' && /How To/.test(r.essay.t), 'How To essay final draft is a Writing test grade, 12/11');
  ok(r.hyd && r.hyd.d === '2026-12-15', 'Hydrosphere test still 12/15');
  ok(!r.dupIds, 'no duplicate suggestion ids');
  ok(r.sg && r.sg.start === '2026-12-11' && r.sg.classId === 'science' && r.sg.kind === 'note', 'Hydrosphere study guide comes home 12/11');
  ok(r.coming, 'the study guide reaches Coming up from Monday 12/7');
  ok(r.lf && r.lf.start === '2026-12-17', 'lost and found donated 12/17');
  ok(r.er && r.er.d === '11:40 AM' && /Late Bird/.test(r.er.n) && /party/.test(r.er.n), '12/18 prints the 11:40 dismissal, no Late Bird, and the party');
  ok(r.dupEvents === 1, 'one 12/18 early-release row');
  ok(r.rc && r.rc.start === '2027-01-08', 'report cards 1/8');
  ok(r.ss && /1:15 PM/.test(r.ss.note) && !/night/i.test(r.ss.note), 'Spotlight Spectacular is a 1:15 PM show, not a night');
  ok(/Thursdays?/.test(r.hours) || r.hours.length > 2, 'student hours still present');
  ok(errs.length === 0, 'no page errors ' + JSON.stringify(errs));
  await b.close();
  console.log(fails ? `${fails} FAILED` : 'ALL PASS');
  process.exit(fails ? 1 : 0);
})();
