/* The 4th Grade Newsletter and Cub Hub of 12/18, as the app carries them.
   Points the clock at the first day back (Monday 1/4) and at the 100th day so
   nothing rots, and pins: the Unit 6 vocabulary test (1/6) and the Unit 7 math
   quiz (1/8) as suggestions on the right weekdays, the Colonial America fixers
   due 1/4 as a History note, spring club registration 1/19-1/25, the 100th Day
   as a dress day with its hat, the SHINE lunch on 1/27, the Multicultural
   Festival keeping 1/22 while naming the 1/29 flyer, the club preview on the
   Spotlight note, and no name, email or percentage in anything added. */
const { chromium } = require('playwright');
const port = process.argv[2] || 8427;
let fails = 0;
const ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) fails++; };
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage();
  const errs = []; pg.on('pageerror', e => errs.push(e.message));
  await pg.goto(`http://localhost:${port}/index.html`, {waitUntil:'networkidle'});
  await pg.evaluate(() => (typeof booted !== 'undefined' ? booted : null));
  const r = await pg.evaluate(() => {
    const sg = id => SUGGESTED_ASSESS.find(s => s.id === id);
    const ev = n => CAL.events.find(e => e.name === n);
    const wd = d => new Date(d + 'T12:00:00Z').getUTCDay();
    AZ.today = () => '2027-01-04'; AZ.nowMinutes = () => 6 * 60;
    go('today');
    const jan4 = document.getElementById('screen').textContent;
    AZ.today = () => '2027-01-20';
    go('today');
    const jan20 = document.getElementById('screen').textContent;
    const added = [ev('Colonial America quiz fixers due'), ev('Spring club registration'),
      ev('100th Day of School'), ev('Multi-Cultural Festival'), sg('sg-eng-2027-01-06'), sg('sg-math-2027-01-08')];
    return {
      vocab: sg('sg-eng-2027-01-06'), math: sg('sg-math-2027-01-08'),
      fix: ev('Colonial America quiz fixers due'), reg: ev('Spring club registration'),
      hat: ev('100th Day of School'), fest: ev('Multi-Cultural Festival'),
      shine: CAL.events.filter(e => e.name === 'SHINE lunch' && e.start === '2027-01-27').length,
      spot: ev('Spotlight Spectacular'),
      wd6: wd('2027-01-06'), wd8: wd('2027-01-08'), wd20: wd('2027-01-20'), wd25: wd('2027-01-25'),
      fixToday: /Colonial America quiz fixers due/.test(jan4),
      hatToday: /100th Day of School/.test(jan20) && /biggest hat/.test(jan20),
      onDay20: eventsOn('2027-01-20').some(e => e.kind === 'dress'),
      regOn22: eventsOn('2027-01-22').some(e => e.name === 'Spring club registration'),
      ids: SUGGESTED_ASSESS.map(s => s.id), added: JSON.stringify(added)
    };
  });
  ok(r.vocab && r.vocab.date === '2027-01-06' && r.vocab.classId === 'english' && r.vocab.kind === 'test', 'Unit 6 vocabulary test suggested for 1/6, English');
  ok(r.math && r.math.date === '2027-01-08' && r.math.classId === 'math' && r.math.kind === 'quiz' && /7-1 to 7-5/.test(r.math.title), 'Unit 7 math quiz suggested for 1/8, lessons 7-1 to 7-5');
  ok(r.wd6 === 3 && r.wd8 === 5, '1/6 is a Wednesday and 1/8 a Friday');
  ok(r.fix && r.fix.start === '2027-01-04' && !r.fix.end && r.fix.classId === 'history' && r.fix.kind === 'note', 'Colonial America fixers due 1/4, a History note');
  ok(r.fixToday, 'the fixers note shows on Today on 1/4');
  ok(r.reg && r.reg.start === '2027-01-19' && r.reg.end === '2027-01-25' && !r.reg.screen && r.wd25 === 1, 'spring club registration 1/19-1/25 (ends Monday), no door to the fall catalog');
  ok(r.regOn22, 'registration is still listed mid-week');
  ok(r.hat && r.hat.kind === 'dress' && r.hat.start === '2027-01-20' && /hat/.test(r.hat.note) && r.wd20 === 3, '100th Day is a Wednesday dress day with its hat');
  ok(r.onDay20 && r.hatToday, 'the dress day pins on Today on 1/20');
  ok(r.shine === 1, 'one SHINE lunch on 1/27');
  ok(r.fest && r.fest.start === '2027-01-22' && /1\/29/.test(r.fest.note), 'Multicultural Festival keeps 1/22 and names the 1/29 flyer');
  ok(r.spot && /club catalog/i.test(r.spot.note), 'Spotlight note mentions the spring club preview');
  ok(new Set(r.ids).size === r.ids.length, 'suggestion ids unique');
  ok(!/@|\b(Mr|Mrs|Ms|Dr)\.|\d+\s*%|!/.test(r.added), 'no name, email, percentage or exclamation mark in what was added');
  ok(errs.length === 0, 'no page errors ' + JSON.stringify(errs));
  await b.close();
  console.log(fails ? `${fails} FAILED` : 'ALL PASS');
  process.exit(fails ? 1 : 0);
})();
