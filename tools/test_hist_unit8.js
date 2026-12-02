/* History Unit 8 · Colonial America, four parts, from her class's Colonial
   America Practice Packet (a blank copy with no answer key).

   Pins: the Unit 8 shelf in teaching order beside the existing History
   shelves (untouched), the live-ship flags (NO status, libv 1, prep, quarter 2,
   round 10, past updatedAt), answers across all four slots, no back-references
   or positional references, every packet multiple-choice item asserted by its
   TEACHING (not by question id), the three chronology questions stored in
   order, the tables only on cards, the sort set, a full round and the deck on
   every part, and a privacy and mark sweep. */
const { chromium } = require('playwright');
const PORT = process.argv[2] || 8413;
(async () => {
  const b = await chromium.launch({executablePath: process.env.CHROMIUM_PATH || '/opt/pw-browsers/chromium'});
  const p = await b.newPage({viewport:{width:390,height:844}});
  const errs = []; p.on('pageerror', e => errs.push(String(e.message)));
  await p.goto(`http://localhost:${PORT}/index.html`, {waitUntil:'networkidle'});
  const out = []; const ck = (n, ok, got) => out.push({n, ok: !!ok, got});

  const r = await p.evaluate(async () => {
    const before = {};
    const others = ['history-5ws','history-u2-u3-review','az-latlong','history-u5-p1','history-u5-p3',
                    'history-regions-1','history-regions-2','history-regions-3','history-regions-4','history-regions-5'];
    for (const f of others) {
      const j = await (await fetch('./content/'+f+'.json',{cache:'no-store'})).json();
      for (const u of Object.values(j.records)) { u.status='approved'; DATA.records[u.id]=u; }
    }
    const sh0 = shelvesFor('history');
    sh0.shelves.forEach(s => before[s.name] = s.lessons.map(x => x.id));
    const U = [];
    for (let i = 1; i <= 4; i++) {
      const j = await (await fetch('./content/history-unit8-'+i+'.json',{cache:'no-store'})).json();
      const u = Object.values(j.records)[0];
      U.push(JSON.parse(JSON.stringify(u)));      // the file as shipped
      DATA.records[u.id] = u;                     // seeded WITHOUT touching status: it ships live
    }
    saveLocal();
    const sh = shelvesFor('history');
    const after = {}; sh.shelves.forEach(s => after[s.name] = s.lessons.map(x => x.id));
    const live = U.map(u => units().some(x => x.id === u.id));
    return {U, before, after, loose: sh.loose.map(x=>x.id), live};
  });
  const U = r.U;
  const ids = ['unit-hist-u8-p1','unit-hist-u8-p2','unit-hist-u8-p3','unit-hist-u8-p4'];

  ck('one Unit 8 shelf, parts 1→4 in order, nothing loose',
     JSON.stringify(r.after['Unit 8']) === JSON.stringify(ids) && r.loose.length === 0, r.after['Unit 8']);
  const untouched = Object.keys(r.before).every(k => JSON.stringify(r.before[k]) === JSON.stringify(r.after[k]));
  ck('existing History shelves untouched', untouched && Object.keys(r.before).length >= 3, Object.keys(r.before));
  ck('titles numbered Unit 8 · N, classId history',
     U.every((u,i) => u.title.startsWith('Unit 8 · ' + (i+1) + ' ') && u.classId === 'history'), U.map(u=>u.title));
  ck('ships live: no status field, and units() shows all four',
     U.every(u => !('status' in u)) && r.live.every(Boolean), r.live);
  ck('libv 1, prep, quarter 2, round 10, no order, updatedAt in the past',
     U.every(u => u.libv === 1 && u.prep === true && u.quarter === 2 && u.round === 10 && u.order == null &&
                  u.updatedAt < Date.now() - 3600e3), U.map(u=>[u.libv,u.prep,u.quarter,u.round,u.order]));
  ck('10–16 cards and 12–18 questions per part',
     U.every(u => u.cards.length >= 10 && u.cards.length <= 16 && u.questions.length >= 12 && u.questions.length <= 18),
     U.map(u=>[u.cards.length,u.questions.length]));

  const MC = U.map(u => u.questions.filter(q => (q.kind||'mc') === 'mc'));
  ck('every MC: 4 unique options, ans in range, answers in all four slots',
     MC.every(qs => qs.every(q => q.opts.length === 4 && new Set(q.opts).size === 4 && q.ans >= 0 && q.ans < 4) &&
                    new Set(qs.map(q=>q.ans)).size === 4), MC.map(qs => qs.map(q=>q.ans).join('')));
  const allQ = U.flatMap(u => u.questions);
  ck('steps 3–6, ex.main bold, bold-lead card defs',
     allQ.every(q => q.steps.length >= 3 && q.steps.length <= 6 && q.ex.main.startsWith('**')) &&
     U.every(u => u.cards.every(c => c.def.startsWith('**'))), null);
  const backref = allQ.filter(q => /^\s*(the|that|this) same\b/i.test(q.q) || /\b(worksheet|packet|the sheet)\b/i.test(q.q + q.hint));
  const posref = allQ.filter(q => /\b(all|none|both) of the above\b|\b(first|second|third|last) (option|choice)\b/i.test(JSON.stringify(q)));
  ck('no back-references, no packet references, no positional references', !backref.length && !posref.length,
     backref.concat(posref).map(q=>q.q));
  const selfAns = allQ.filter(q => (q.kind||'mc') === 'mc' && q.opts[q.ans].length > 6 &&
                               q.q.toLowerCase().includes(q.opts[q.ans].toLowerCase()));
  ck('no stem contains its own answer', !selfAns.length, selfAns.map(q=>q.q));
  ck('no question carries a table (tables are on cards only)', allQ.every(q => !q.graph), null);
  const tabs = U.flatMap(u => u.cards.filter(c => c.graph && c.graph.table).map(c => u.id + ':' + c.term));
  ck('three cards carry a table: triangular trade, 1700 holdings, the three regions', tabs.length === 3, tabs);

  // Every packet multiple-choice item, asserted by its teaching.
  const find = (u, re) => u.questions.find(q => re.test(q.q));
  const ansOf = (u, re) => { const q = find(u, re); return q ? q.opts[q.ans] : null; };
  const [P1,P2,P3,P4] = U;
  const packet = [
    ['motives: spices, gold, routes to Asia', /^Why\s.*rulers pay for voyages/, P1, /spices, gold and new sea routes to Asia/],
    ['first colonizers: Spain and Portugal', /first major colonizing powers/, P1, /^Spain and Portugal$/],
    ['first to sail west: Columbus', /first European to sail west/, P1, /^Christopher Columbus$/],
    ['Columbian Exchange', /Both are effects of what/, P1, /^The Columbian Exchange$/],
    ['named after Vespucci', /Americas named after/, P1, /^Amerigo Vespucci$/],
    ['joint-stock = investors pooling money', /joint-stock company in the 1600s/, P2, /investors who pooled money/],
    ['England ruled through charters', /different from Spain/, P2, /less directly, through charters/],
    ['Armada: England\'s navy became a match', /Spanish Armada in 1588/, P2, /navy became a match/],
    ['Plymouth: the Pilgrims', /founded Plymouth Colony/, P2, /Pilgrims, Puritan Separatists/],
    ['Puritans came for religious freedom', /Puritan family/, P2, /freedom to practice its own religion/],
    ['Mayflower Compact = self-government', /make fair laws together/, P2, /first self-government/],
    ['breadbasket = grain exports', /breadbasket colonies\?/, P3, /grain like wheat and rye/],
    ['Middle colonies\' many faiths', /religiously tolerant/, P3, /Quakers, Lutherans, Mennonites/],
    ['Southern export: cash crops', /main export of the Southern/, P3, /Cash crops like tobacco, rice and indigo/],
    ['indentured servants', /^Who were indentured servants/, P3, /worked set years/],
    ['Join or Die: Franklin', /Who created the 1754 cartoon/, P4, /^Benjamin Franklin$/],
    ['Join or Die: 1754', /what year was "Join, or Die/, P4, /^1754$/],
    ['Join or Die: audience', /intended audience/, P4, /colonists and their leaders/],
    ['Join or Die: unite or be destroyed', /message of "Join, or Die/, P4, /unite or be destroyed/],
  ];
  for (const [n, sre, u, are] of packet) { const a = ansOf(u, sre); ck('packet item · ' + n, a && are.test(a), a); }
  const cardText = u => u.cards.map(c => c.term + ' ' + c.def).join(' ');
  ck('triangular trade: all three sides on a card',
     /raw materials/.test(cardText(P1)) && /manufactured goods/.test(cardText(P1)) && /enslaved men, women and children/.test(cardText(P1)), null);
  ck('the snake\'s eight labels and the missing colonies are taught',
     /S\.C\., N\.C\., V\., M\., P\., N\.J\., N\.Y\. and N\.E\./.test(cardText(P4)) && /Georgia and Delaware/.test(cardText(P4)), null);
  ck('New England life, Middle founding, and why slavery was larger in the South are on cards',
     /Rocky soil/.test(cardText(P2)) && /William Penn/.test(cardText(P3)) && /far more enslaved people than the North/.test(cardText(P3)), null);
  ck('Treaty of Paris 1763 offered against the 1783 independence trap',
     (q => q && q.opts[q.ans].includes('Mississippi') && q.opts.some(o => /independent/.test(o)))(find(P4, /Treaty of Paris of 1763/)), null);
  ck('Leif Erikson is the near-miss on the Columbus question',
     find(P1, /first European to sail west/).opts.some(o => /Leif Erikson/.test(o)), null);

  // Chronology stored in order.
  const ord = U.map(u => u.questions.find(q => q.kind === 'order'));
  ck('order questions stored earliest-first, ans 0',
     ord[0] && /Dias/.test(ord[0].opts[0]) && /Columbus/.test(ord[0].opts[1]) && /Da Gama/.test(ord[0].opts[2]) && /America/.test(ord[0].opts[3]) &&
     ord[1] && /Armada/.test(ord[1].opts[0]) && /Jamestown/.test(ord[1].opts[1]) && /Mayflower/.test(ord[1].opts[2]) && /Massachusetts Bay/.test(ord[1].opts[3]) &&
     ord[3] && /Penn/.test(ord[3].opts[0]) && /Join, or Die/.test(ord[3].opts[1]) && /Treaty/.test(ord[3].opts[2]) && /taxing/.test(ord[3].opts[3]) &&
     ord.filter(Boolean).every(q => q.ans === 0 && q.opts.length === 4), ord.map(q => q && q.opts));

  // Provenance: added facts are flagged; the note says what came from where.
  ck('every parentNote names the packet and what was added, and says no key',
     U.every(u => /Practice Packet/.test(u.parentNote.text) && /Added/.test(u.parentNote.text) && /no answer key/.test(u.parentNote.text)), null);
  ck('part 4 is mostly study suggestion (added), parts 1–3 mix source and added',
     P4.questions.filter(q => q.from === 'added').length >= P4.questions.length - 1 &&
     [P1,P2,P3].every(u => u.questions.some(q => q.from === 'source') && u.questions.some(q => q.from === 'added')), null);

  // Sort set.
  const S = P3.sorts && P3.sorts[0];
  ck('part 3 ships a 12-item New England vs South sort, 6 a side, why on each',
     S && S.items.length === 12 && S.items.filter(i=>i.k==='a').length === 6 && S.items.every(i => i.why), S && S.title);

  // Privacy and mark sweep over everything shipped.
  const blob = JSON.stringify(U);
  const bad = blob.match(/\b(Mr|Mrs|Ms|Dr)\.\s+[A-Z]|@[a-z]|\b\d+\s*\/\s*12\b|\bshe (got|scored)\b|\bscore[ds]?\b|!/g);
  ck('privacy/mark sweep: no names, emails, marks or exclamation marks', !bad, bad);
  ck('American spelling', !/\b(colour|harbour|favourite|practise|organise|labour)\b/i.test(blob), null);

  // The sort plays clean.
  const sorted = await p.evaluate(() => {
    sortState = null; go('sort', {unitId:'unit-hist-u8-p3', classId:'history', sortId:'s1'});
    const s = DATA.records['unit-hist-u8-p3'].sorts[0];
    let guard = 0;
    while (sortState.queue.length && guard++ < 40) {
      if (sortState.verdict) { [...document.querySelectorAll('#screen .btn')].find(b=>/Got it/.test(b.textContent)).click(); continue; }
      const it = s.items[sortState.queue[0]];
      const btns = [...document.querySelectorAll('#screen .sortbtns .btn')];
      (it.k === 'a' ? btns[0] : btns[1]).click();
    }
    const log = all('log').find(l => l.mode === 'sort');
    return {left: sortState.queue.length, correct: log && log.correct};
  });
  ck('a clean pass through the sort clears all 12', sorted.left === 0 && sorted.correct === 12, sorted);

  // A table card renders a real table.
  const tbl = await p.evaluate(() => {
    const c = DATA.records['unit-hist-u8-p3'].cards.find(c => c.graph && c.graph.table);
    const n = graphNode(c.graph);
    return n && n.querySelectorAll('table tr').length;
  });
  ck('the region table renders as a 4-row table', tbl === 4, tbl);

  for (const id of ids) {
    const quiz = await p.evaluate(async (uid) => {
      quizState = null; go('quiz', {unitId:uid, classId:'history'});
      let guard = 0;
      while (view === 'quiz' && guard++ < 80) {
        const chips = [...document.querySelectorAll('#screen .ordchip:not([disabled])')];
        if (chips.length) { chips[0].click(); await new Promise(r=>setTimeout(r,4)); continue; }
        const opts = [...document.querySelectorAll('#screen .opt:not([disabled])')];
        if (opts.length) for (const o of opts) { o.click(); await new Promise(r=>setTimeout(r,4)); }
        await new Promise(r=>setTimeout(r,8));
        const next = document.querySelector('#screen .btn-primary, #screen .explain.go-on');
        if (next) { next.click(); await new Promise(r=>setTimeout(r,8)); continue; }
        if (!opts.length) break;
      }
      document.querySelectorAll('.modal-bg, .modal').forEach(m => m.remove());
      const l = all('log').find(x => x.unitId === uid && x.mode === 'quiz');
      return {logged: !!l, total: l && l.total};
    }, id);
    ck('a full round of 10 plays and logs on ' + id, quiz.logged && quiz.total === 10, quiz);
    const deck = await p.evaluate(async (uid) => {
      go('cards', {unitId:uid, classId:'history'});
      const total = cardState.order.length; let seen = 0;
      while (cardState && cardState.unitId === uid && seen < 40) {
        const knew = [...document.querySelectorAll('button')].find(b => /Knew it/.test(b.textContent));
        if (!knew) break; seen++; knew.click(); await new Promise(r=>setTimeout(r,5));
      }
      return {seen, total};
    }, id);
    ck('the whole deck walks to the end on ' + id, deck.total >= 10 && deck.seen === deck.total, deck);
  }

  out.forEach(x => console.log((x.ok ? '  ok ' : 'FAIL ') + x.n + (x.ok ? '' : ' → ' + JSON.stringify(x.got).slice(0,400))));
  console.log(out.every(x=>x.ok) ? 'ALL PASS' : 'FAILURES');
  console.log('page errors:', errs.length ? errs.slice(0,10) : 'none');
  await b.close();
  if (!out.every(x=>x.ok) || errs.length) process.exit(1);
})();
