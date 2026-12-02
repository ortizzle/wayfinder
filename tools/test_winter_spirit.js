/* Winter Spirit Days (Cub Hub of 11/27), as the app carries them: five
   one-day dress events, 12/14 to 12/18, each named for its theme and carrying
   the newsletter's own instruction as its note. Pins:
   - five dress days, Monday to Friday, one per date, in the right order
   - the old five-day "theme not out yet" placeholder gone
   - every note present, with no exclamation marks
   - Monday's row pinning on Today with the Dress label and its own theme
   - Coming up naming the week from the Friday before */
const { chromium } = require('playwright');
const port = process.argv[2] || 8302;
let fails = 0;
const ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) fails++; };
const WANT = [
  ['2026-12-14', 'Mistle-toe Monday', /socks/i],
  ['2026-12-15', 'Tree Topper Tuesday', /hat or headband/i],
  ['2026-12-16', 'Stay Warm Wednesday', /sweater/i],
  ['2026-12-17', 'Tinsel Thursday', /sparkle/i],
  ['2026-12-18', 'Flannel Friday', /flannel/i],
];
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage();
  const errs = []; pg.on('pageerror', e => errs.push(e.message));
  await pg.goto(`http://localhost:${port}/index.html`, {waitUntil:'networkidle'});
  const r = await pg.evaluate(() => {
    const days = CAL.events.filter(e => /^Spirit Week · /.test(e.name) && e.start >= '2026-12-01')
      .map(e => ({start:e.start, end:e.end||null, name:e.name, kind:e.kind, note:e.note||''}));
    const placeholder = CAL.events.some(e => e.name === 'Spirit Week' && e.start === '2026-12-14');
    const wd = d => new Date(d + 'T12:00:00Z').getUTCDay();
    AZ.today = () => '2026-12-11'; AZ.nowMinutes = () => 6 * 60;
    go('today');
    const fri = document.getElementById('screen').textContent;
    AZ.today = () => '2026-12-14';
    go('today');
    const mon = document.getElementById('screen').textContent;
    return {days, placeholder, wds: days.map(d => wd(d.start)), fri, mon};
  });
  ok(r.days.length === 5, 'five Winter Spirit dress days ' + r.days.length);
  WANT.forEach(([d, nm, re], i) => {
    const e = r.days[i] || {};
    ok(e.start === d && !e.end && e.kind === 'dress' && e.name === 'Spirit Week · ' + nm && re.test(e.note), `${d} is ${nm}, one day, with its note`);
  });
  ok(JSON.stringify(r.wds) === '[1,2,3,4,5]', 'the five fall Monday to Friday');
  ok(!r.placeholder, 'the "theme not out yet" placeholder is gone');
  ok(r.days.every(e => e.note && !/!/.test(e.note)), 'every note present, no exclamation marks');
  ok(/Mistle-toe Monday/.test(r.mon) && /Dress/.test(r.mon) && /socks/i.test(r.mon), 'Monday 12/14 pins its theme on Today as a dress day');
  ok(/Mistle-toe Monday/.test(r.fri), 'Coming up names Monday\'s theme from Friday 12/11');
  ok(errs.length === 0, 'no page errors ' + JSON.stringify(errs));
  await b.close();
  console.log(fails ? `${fails} FAILED` : 'ALL PASS');
  process.exit(fails ? 1 : 0);
})();
