/* Grammar · Predicate Nouns and Adjectives (unit-wri-pnpa), from the study
   guide in River's Writing "Grammar" folder. Ships LIVE (no status). Pins:
   the shipped flags, the English shelf (moved from Writing on 12/11, staying
   live on a device that already had the Writing copy), every guide section by its teaching,
   the two added traps (a/an/the, action vs linking), no graded stem or option
   reusing the guide's own sentences, answers in all four slots, the sort set
   (12 items, no own-bucket giveaway, a clean pass logging 36 XP), a full quiz
   round, the deck, and a mark/name sweep. Counts are minimums. */
const { chromium } = require('playwright');
const PORT = process.argv[2] || 8427;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({viewport:{width:390,height:844}});
  const errs = []; p.on('pageerror', e => errs.push(String(e.message)));
  await p.goto(`http://localhost:${PORT}/index.html`, {waitUntil:'networkidle'});
  await p.evaluate(() => (typeof booted !== 'undefined' ? booted : null));
  const out = []; const ck = (n, ok, got) => out.push({n, ok: !!ok, got});

  const f = await p.evaluate(async () => {
    const j = await (await fetch('./content/writing-predicate-nouns-adjs.json', {cache:'no-store'})).json();
    const u = j.records['unit-wri-pnpa']; DATA.records[u.id] = u; saveLocal();
    return {u, inLib: CONTENT_LIBRARY.includes('content/writing-predicate-nouns-adjs.json'),
            live: units().some(x => x.id === u.id) && !drafts().some(x => x.id === u.id),
            past: u.updatedAt < Date.now() - 3600e3, cls: !!CLASS_BY_ID[u.classId],
            wri: shelvesFor('writing').shelves.some(x => x.name === 'Grammar'),
            shelf: shelvesFor('english').shelves.map(s => ({name: s.name, parts: s.lessons.map(x => x.id)}))};
  });
  const u = f.u;
  ck('listed in CONTENT_LIBRARY, no status, live and not in the review queue', f.inLib && !('status' in u) && f.live, f);
  ck('English classId (moved from Writing), prep, quarter 2, libv 2+, round 10, stamped in the past',
     u.classId === 'english' && !f.wri && f.cls && u.prep === true && u.quarter === 2 && u.libv >= 2 && u.round === 10 && f.past,
     {c: u.classId, prep: u.prep, q: u.quarter, libv: u.libv, round: u.round});
  ck('shelves as its own Grammar book under English, none left under Writing',
     f.shelf.some(s => s.name === 'Grammar' && s.parts.includes('unit-wri-pnpa')), f.shelf);
  ck('at least 10 cards and 18 questions, all three levels',
     u.cards.length >= 10 && u.questions.length >= 18 && [1,2,3].every(l => u.questions.some(q => q.lv === l)),
     [u.cards.length, u.questions.length]);

  const cards = u.cards.map(c => c.term + ' ' + c.def + ' ' + (c.hint || '')).join(' \n ');
  ck('teaches predicate noun as RENAMING the subject', /renames the subject/i.test(cards));
  ck('teaches predicate adjective as DESCRIBING the subject', /describes the subject/i.test(cards));
  ck('lists the guide\'s ten linking verbs', ['am','is','are','was','were','become','seem','feel','look','smell'].every(v => new RegExp('\\b' + v + '\\b').test(cards)));
  ck('gives the two telling questions: what IS it / what is it LIKE', /What IS the subject/.test(cards) && /What is the subject LIKE/.test(cards));
  const added = u.cards.filter(c => c.from === 'added').map(c => c.term);
  ck('the a/an/the clue and the action-vs-linking trap are cards flagged added',
     added.some(t => /a, an or the/i.test(t)) && added.some(t => /Action verb or linking/i.test(t)), added);

  const graded = u.questions.map(q => [q.q, ...q.opts].join(' ')).join(' \n ');
  const guide = /\b(teacher|pet|captain|rabbit|beautiful|soup|cloudy|firefighter|brave|doctor|sleepy|dancer|pizza|student|baby|runner|noisy|cake|pilot|classroom|dolphin|movie|blanket|ice cream|neighbor|musician|fresh|clear|winners?)\b/i;
  ck('no graded stem or option reuses the guide\'s own example words', !guide.test(graded), (graded.match(guide) || [])[0]);
  ck('four unique options and answers in all four slots',
     u.questions.every(q => q.opts.length === 4 && new Set(q.opts).size === 4 && q.ans >= 0 && q.ans < 4) &&
     [0,1,2,3].every(i => u.questions.some(q => q.ans === i)));
  ck('no stem leans on a sibling, no positional reference',
     u.questions.every(q => !/^(the same|that same|this same)\b/i.test(q.q) && !/\b(all|none) of the above\b/i.test(q.q + q.opts.join(' '))));
  const ans = q => q.opts[q.ans];
  ck('the action-vs-linking question answers with the sentence where nobody is smelling',
     u.questions.some(q => /linking verb\?$/.test(q.q) && /smells/.test(q.q) && /bread smells warm/.test(ans(q))));
  ck('an adjective in front of the noun is never the predicate (old bridge, old car)',
     u.questions.some(q => /old bridge/.test(q.q) && ans(q) === 'shaky') && u.questions.some(q => /old car/.test(q.q) && ans(q) === 'car'));

  const s = (u.sorts || [])[0];
  ck('one sort set, 12 items, both buckets used, a why on every item',
     s && s.items.length === 12 && s.items.some(i => i.k === 'a') && s.items.some(i => i.k === 'b') && s.items.every(i => i.why));
  ck('no sort item names its own bucket', s && s.items.every(i => !/predicate|noun|adjective/i.test(i.t)));
  const sorted = await p.evaluate((sid) => {
    sortState = null; go('sort', {unitId:'unit-wri-pnpa', classId:'english', sortId:sid});
    const s = DATA.records['unit-wri-pnpa'].sorts.find(x => x.id === sid);
    const dealt = sortState.queue.length; let guard = 0;
    while (sortState.queue.length && guard++ < 40) {
      if (sortState.verdict) { [...document.querySelectorAll('#screen .btn')].find(b => /Got it/.test(b.textContent)).click(); continue; }
      const it = s.items[sortState.queue[0]];
      const btns = [...document.querySelectorAll('#screen .sortbtns .btn')];
      (it.k === 'a' ? btns[0] : btns[1]).click();
    }
    const log = all('log').find(l => l.mode === 'sort' && l.unitId === 'unit-wri-pnpa');
    return {dealt, left: sortState.queue.length, correct: log && log.correct, xp: log && log.xp};
  }, s && s.id);
  ck('a clean pass through the sort set clears it and logs 12 × 3 XP',
     sorted.dealt === 12 && sorted.left === 0 && sorted.correct === 12 && sorted.xp === 36, sorted);

  const quiz = await p.evaluate(async () => {
    quizState = null; go('quiz', {unitId:'unit-wri-pnpa', classId:'english'});
    let guard = 0;
    while (view === 'quiz' && guard++ < 80) {
      const opts = [...document.querySelectorAll('#screen .opt:not([disabled])')];
      if (opts.length) { opts[0].click(); await new Promise(r => setTimeout(r, 6)); }
      await new Promise(r => setTimeout(r, 8));
      const next = document.querySelector('#screen .btn-primary, #screen .explain.go-on');
      if (next) { next.click(); await new Promise(r => setTimeout(r, 8)); continue; }
      if (!opts.length) break;
    }
    const l = all('log').find(x => x.unitId === 'unit-wri-pnpa' && x.mode === 'quiz');
    return {logged: !!l, total: l && l.total};
  });
  ck('a full quiz round of 10 completes and logs', quiz.logged && quiz.total === 10, quiz);

  const deck = await p.evaluate(async () => {
    go('cards', {unitId:'unit-wri-pnpa', classId:'english'});
    const total = cardState.order.length; let seen = 0;
    while (cardState && cardState.unitId === 'unit-wri-pnpa' && seen < 40) {
      const knew = [...document.querySelectorAll('button')].find(b => /Knew it/.test(b.textContent));
      if (!knew) break; seen++; knew.click(); await new Promise(r => setTimeout(r, 5));
    }
    return {seen, total};
  });
  ck('the whole deck walks to the end', deck.total >= 10 && deck.seen === deck.total, deck);

  const mv = await p.evaluate(async () => {
    const old = JSON.parse(JSON.stringify(DATA.records['unit-wri-pnpa']));
    old.classId = 'writing'; old.libv = 1; old.updatedAt = Date.now() - 86400e3;
    DATA.records[old.id] = old; saveLocal();
    await fetchLibrary(document.createElement('button'));
    const r = DATA.records['unit-wri-pnpa'];
    return {cls: r.classId, live: liveUnit(r), queued: drafts().some(x => x.id === r.id),
            eng: shelvesFor('english').shelves.some(x => x.name === 'Grammar'),
            wri: shelvesFor('writing').shelves.some(x => x.name === 'Grammar')};
  });
  ck('a device holding the old Writing copy moves it to English on the next library check, still live',
     mv.cls === 'english' && mv.live && !mv.queued && mv.eng && !mv.wri, mv);

  const whole = JSON.stringify(u);
  ck('no mark, score, email or title-and-name in the shipped record',
     !/\b\d+\s*(\/|out of)\s*\d+\b|\bscored?\b|she got|@|\b(Mr|Mrs|Ms|Dr)\.\s/i.test(whole.replace(/\d{1,2}\/\d{1,2}/g, '')));

  out.forEach(r => console.log((r.ok ? ' ok ' : 'FAIL ') + r.n + (r.ok ? '' : ' -> ' + JSON.stringify(r.got).slice(0, 300))));
  console.log(out.every(r => r.ok) ? 'ALL PASS' : 'FAILURES');
  console.log('page errors:', errs.length ? errs.slice(0, 10) : 'none');
  await b.close();
  if (!out.every(r => r.ok) || errs.length) process.exit(1);
})();
