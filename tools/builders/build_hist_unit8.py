# -*- coding: utf-8 -*-
"""Unit 8 · Colonial America, four parts, from her class's Colonial America
Practice Packet (History folder, Unit 8, uploaded 12/2).

The packet is seven pages, BLANK (nothing of hers on it) and has NO answer key.
It was read through Drive's text layer and the pages were rendered to check the
two pictures: an old map on the cover (decoration, nothing asked about it) and
Franklin's "Join, or Die" cartoon on the last page, which the page asks four
questions about. Six content pages, one per lesson:

  1. The Age of Exploration           -> part 1 (with the triangular-trade Do Now
                                         from page 5 and the "who controlled what
                                         by 1700" Early Finisher from page 2)
  2. England's North American Colonies -> part 2
  3. The New England Colonies          -> part 2
  4. The Middle Colonies               -> part 3
  5. The Southern Colonies             -> part 3
  6. The French and Indian War         -> part 4

Every multiple-choice answer on the packet was worked out independently (there
is no key to check against). Four packet items are softer than they look and are
named in the parentNotes rather than smoothed over: the joint-stock company item
(two options describe parts of the same thing), the Spanish Armada item ("the
most powerful navy" is a simplification), the England-vs-Spain item (its "fur
trade, not cash crops" half fits the northern colonies, not Virginia), and the
Middle-colonies voting claim. No graded question here depends on any of them.

These units ship LIVE (Chris, 12/2): no status field. libv 1, updatedAt three
hours back. Facts the packet does not state are flagged from:'added'."""
import json, io, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from unit_common import card, q, build, REPO

def Q_(Q, lv, stem, ans, wrongs, hint, steps, main, tip, frm='source'):
    assert len(wrongs) == 3 and ans not in wrongs and len(set(wrongs)) == 3, stem
    q(Q, lv, stem, [ans] + list(wrongs), 0, hint, steps, main, tip, frm=frm)

def ORDER(Q, lv, stem, seq, hint, steps, main, tip, frm='added'):
    assert len(seq) == 4
    q(Q, lv, stem, seq, 0, hint, steps, main, tip, frm=frm, kind='order')

def finish(path, uid, sorts=None, graphs=None):
    p = os.path.join(REPO, path)
    d = json.load(io.open(p, encoding='utf-8'))
    u = d['records'][uid]
    u.pop('status', None)          # ships live, Chris 12/2
    u['quarter'] = 2
    u['prep'] = True
    u['libv'] = 1
    if sorts: u['sorts'] = sorts
    for cid, g in (graphs or {}).items():
        c = next(c for c in u['cards'] if c['id'] == cid)
        c['graph'] = g
    io.open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))

NOTE_TAIL = ('\n\nThe packet is a blank practice copy with no answer key, so every multiple-choice '
             'answer was worked out independently. Its written parts (the Do Nows, Early Finishers '
             'and 2–3 sentence answers) cannot be graded by the app, so the cards carry what a good '
             'answer would include and she can check her own writing against them. No test date is '
             'printed in the packet.')

# ═══════════════════════════════════════════════════════════════════════════
# Part 1 · The Age of Exploration
# ═══════════════════════════════════════════════════════════════════════════
C, Q = [], []
card(C, 'The Age of Exploration',
     '**About 1450 to 1700, when European countries sent ships across the oceans to trade, claim land and build colonies.**\n'
     '• Spain and Portugal went first\n• England, France and the Netherlands followed',
     hint='Ships, not armies on foot: the oceans were the road.')
card(C, 'Why Europeans explored',
     '**For spices and gold, and for new trade routes to Asia.**\n'
     '• Spices like pepper and cinnamon were worth a fortune in Europe\n'
     '• The overland routes to Asia were long, slow and costly, so explorers looked for a way by sea\n'
     '• Finding new continents was a RESULT of exploring, not the reason for it',
     hint='Gold, spices, and a shortcut to Asia.')
card(C, 'How the Renaissance led to exploration',
     '**The Renaissance brought new learning and better tools, and they made long ocean voyages possible.**\n'
     '• Better maps, the magnetic compass and the astrolabe helped sailors find their way\n'
     '• The printing press spread maps and travelers’ stories\n'
     '• Curious, wealthy rulers and merchants were ready to pay for voyages',
     hint='New ideas plus new tools equals ships that could go farther.', frm='added')
card(C, 'The first colonizing powers',
     '**Spain and Portugal.**\n'
     '• Spain: Mexico, Central America, most of South America, and Florida\n'
     '• Portugal: Brazil\n• England and France came to North America later',
     hint='The two countries on the Iberian Peninsula, closest to the Atlantic routes.')
card(C, 'Christopher Columbus',
     '**Sailed west from Spain in 1492, reached the Caribbean, and began lasting contact between Europe and the Americas.**\n'
     '• He was looking for a sea route to Asia, not a new continent\n'
     '• Norse sailors led by Leif Erikson reached North America about 500 years earlier, but did not stay, which is why historians say “in traditional history”',
     hint='In fourteen hundred ninety-two, Columbus sailed the ocean blue.')
card(C, 'Explorers who sailed around Africa',
     '**Henry the Navigator, Bartolomeu Dias and Vasco da Gama went SOUTH and EAST around Africa, not west.**\n'
     '• Henry the Navigator: a Portuguese prince who paid for voyages down Africa’s coast\n'
     '• Bartolomeu Dias (also spelled Bartholomew): rounded the southern tip of Africa, 1488\n'
     '• Vasco da Gama: sailed all the way around Africa to India, 1498',
     hint='Portugal went around Africa; Spain went west.', frm='added')
card(C, 'Amerigo Vespucci',
     '**The Americas are named after him.**\n'
     '• An Italian explorer who argued these lands were a “New World,” not part of Asia\n'
     '• A mapmaker wrote “America” on a map in 1507, from his first name',
     hint='Amerigo → America.')
card(C, 'The Columbian Exchange',
     '**The movement of plants, animals, people and diseases between the Americas and Europe, Africa and Asia after 1492.**\n'
     '• To the Americas: horses, cattle, pigs, wheat\n'
     '• To Europe: potatoes, corn, tomatoes, cacao\n'
     '• Diseases like smallpox crossed too, and killed huge numbers of Native Americans',
     hint='Named for Columbus, because his voyages started it.')
card(C, 'Triangular trade',
     '**A three-sided trade route across the Atlantic between Europe, Africa and the Americas.**\n'
     '• Americas → Europe: raw materials like sugarcane and tobacco, and precious metals like silver\n'
     '• Europe → Africa: manufactured goods\n'
     '• Africa → Americas: enslaved men, women and children, forced to work on plantations',
     hint='Three corners: Europe, Africa, the Americas.')
card(C, 'Raw materials and manufactured goods',
     '**Raw materials come straight from the land; manufactured goods are made out of them.**\n'
     '• Cotton is a raw material; cloth woven from it is a manufactured good\n'
     '• Europe bought raw materials from its colonies and sold back the finished goods',
     hint='Raw = as it grew or was dug up. Manufactured = made by people.', frm='added')
card(C, 'The Middle Passage',
     '**The forced voyage of enslaved Africans across the Atlantic to the Americas.**\n'
     '• People were chained and crowded below deck for weeks\n'
     '• Many did not survive the crossing',
     hint='The middle side of the triangle.', frm='added')
card(C, 'Who controlled what by 1700',
     '**Spain held Mexico, Central and South America (but not Brazil) and Florida; France held Canada and the Mississippi valley; England held the Atlantic coast.**\n'
     '• Portugal held Brazil\n• The Dutch had held New York until England took it in 1664',
     hint='Spain south, France north and inland, England along the coast.', frm='added')

Q_(Q, 1, 'Why did European rulers pay for voyages across the oceans between 1450 and 1700?',
   'To find spices, gold and new sea routes to Asia',
   ['To prove to doubters that the earth was round', 'To escape a famine that had emptied Europe', 'To find land for building bigger castles'],
   'Think about what Europeans wanted to BUY.',
   ['Spices and gold were worth a fortune in Europe.', 'Getting spices from Asia over land was slow and costly.',
    'A sea route to Asia would make trading cheaper and faster.', 'So the reason was spices, gold and new routes to Asia.'],
   '**Spices, gold and a sea route to Asia.** Educated Europeans already knew the earth was round; the question was whether a ship could reach Asia by sea and make money doing it.',
   'Wealth and trade drove exploration. New continents were a surprise along the way.')
Q_(Q, 2, 'A merchant in 1490 pays a fortune for a small bag of pepper that came overland from Asia. Why would a sea route to Asia interest him?',
   'It could bring spices to Europe more cheaply',
   ['It would make pepper rarer and even costlier', 'It would let him grow pepper in Europe', 'It would end the demand for spices in Europe'],
   'Why is the pepper so expensive in the first place?',
   ['Spices traveled thousands of miles over land.', 'Every trader along the way added to the price.',
    'A ship could carry far more, with fewer middlemen.', 'So a sea route meant cheaper spices.'],
   '**A sea route could bring spices more cheaply.** Fewer traders in between and bigger cargoes meant a lower cost, and a big profit for whoever controlled the route.',
   'When a question asks WHY someone explored, follow the money.')
Q_(Q, 1, 'Which two countries were the first major colonizing powers in the Americas?',
   'Spain and Portugal', ['France and England', 'England and the Netherlands', 'France and Portugal'],
   'They sit side by side on the Iberian Peninsula.',
   ['Columbus sailed for Spain in 1492.', 'Portugal claimed Brazil soon after.',
    'England and France built colonies later, mostly in North America.', 'So the first two were Spain and Portugal.'],
   '**Spain and Portugal.** They started exploring first, so they claimed land first. England and France came to North America about a century later.',
   'First explorers, first colonies.')
Q_(Q, 1, 'In traditional history, who was the first European to sail west across the Atlantic and begin lasting contact with the Americas?',
   'Christopher Columbus', ['Leif Erikson the Norse', 'Vasco da Gama', 'Bartolomeu Dias'],
   'Lasting contact is the key phrase.',
   ['Leif Erikson reached North America about the year 1000, but the Norse did not stay.',
    'Dias and da Gama sailed around Africa, not west.',
    'Columbus sailed west in 1492, and contact never stopped after that.', 'So the answer is Columbus.'],
   '**Christopher Columbus.** Leif Erikson got there first, which is why historians say "traditional history," but his visit did not lead to lasting contact. Columbus’s did.',
   'Leif Erikson is the trap: first to arrive, but not lasting.')
Q_(Q, 2, 'A Portuguese captain sails all the way around the southern tip of Africa in 1498 and reaches India. Who is he?',
   'Vasco da Gama', ['Bartolomeu Dias', 'Christopher Columbus', 'Amerigo Vespucci'],
   'Two Portuguese captains rounded Africa. Only one reached India.',
   ['Columbus and Vespucci sailed west, to the Americas.', 'Dias rounded the tip of Africa in 1488 but turned back.',
    'Da Gama went on and reached India in 1498.', 'So the answer is Vasco da Gama.'],
   '**Vasco da Gama.** Dias proved a ship could get around Africa; da Gama used that route to reach India ten years later.',
   'Dias: the tip of Africa. Da Gama: all the way to India.', frm='added')
Q_(Q, 1, 'Who were the Americas named after?',
   'Amerigo Vespucci', ['Christopher Columbus', 'Henry Hudson', 'Bartolomeu Dias'],
   'Say the explorer’s first name out loud.',
   ['Columbus thought he had reached Asia.', 'Another Italian explorer argued these lands were a New World.',
    'A mapmaker named the land after him in 1507.', 'His first name was Amerigo.'],
   '**Amerigo Vespucci.** Columbus is the famous name, but he believed he had reached Asia. Vespucci saw that it was a New World, and a mapmaker put his first name on the map.',
   'Amerigo → America.')
Q_(Q, 2, 'Tomatoes from the Americas became part of Italian cooking, and cattle from Spain spread across Mexico. Both are effects of what?',
   'The Columbian Exchange', ['The Renaissance in Italy', 'The Silk Road to China', 'The Asian spice trade'],
   'Something crossed the Atlantic in BOTH directions.',
   ['Tomatoes went from the Americas to Europe.', 'Cattle went from Europe to the Americas.',
    'That two-way swap of plants and animals began after 1492.', 'It is called the Columbian Exchange.'],
   '**The Columbian Exchange.** It was a swap of plants, animals and diseases in both directions across the Atlantic. The Silk Road and the spice trade connected Europe with Asia, not the Americas.',
   'Two directions across the Atlantic means the Columbian Exchange.')
Q_(Q, 2, 'Which of these traveled FROM the Americas TO Europe in the Columbian Exchange?',
   'Corn and cacao', ['Horses and cattle', 'Wheat and pigs', 'Sheep and oats'],
   'Which of these grew in the Americas before 1492?',
   ['Horses, cattle, pigs, sheep, wheat and oats all came from Europe.', 'Corn and cacao were grown by Native Americans.',
    'They crossed to Europe after 1492.', 'So the answer is corn and cacao.'],
   '**Corn and cacao.** Both were grown in the Americas long before Europeans arrived. Every other pair went the other way, from Europe to the Americas.',
   'Chocolate, corn, potatoes and tomatoes: all from the Americas.')
Q_(Q, 3, 'Why did diseases like smallpox harm Native Americans far more than they harmed Europeans?',
   'Native Americans had never met them, so had no defense',
   ['European medicine only worked on European bodies', 'The diseases first began in the Americas and spread', 'Native Americans lived in colder, wetter places'],
   'Bodies build defenses against germs they have met before.',
   ['Smallpox had spread in Europe for centuries.', 'Many Europeans who survived it had built up defenses.',
    'Native Americans had never been exposed to it.', 'So it spread fast and killed huge numbers of people.'],
   '**They had never been exposed, so they had no defenses.** Europeans had lived with smallpox for centuries. In the Americas it was brand new, and it spread through whole communities.',
   'New germ + no defenses = disaster.', frm='added')
Q_(Q, 2, 'On one side of the triangular trade, ships carried tobacco, sugar and silver across the Atlantic. Where were they headed?',
   'Europe', ['Africa', 'The Americas', 'Asia'],
   'Who wanted raw materials to turn into finished goods?',
   ['Tobacco, sugar and silver came from the Americas.', 'Europe turned raw materials into manufactured goods.',
    'So these ships sailed from the Americas to Europe.'],
   '**Europe.** Raw materials and precious metals flowed from the colonies to Europe, where they were sold or made into finished goods.',
   'Raw materials went to Europe; finished goods left it.')
Q_(Q, 2, 'What did European ships carry to Africa on the triangular trade?',
   'Manufactured goods like cloth and tools',
   ['Raw materials like sugarcane and tobacco', 'Precious metals like silver and gold', 'Grain grown in the Middle colonies'],
   'Europe made things. What would it have to trade?',
   ['Europe turned raw materials into manufactured goods.', 'Those goods were shipped to Africa.',
    'There they were traded for enslaved people.', 'So the ships to Africa carried manufactured goods.'],
   '**Manufactured goods.** Cloth, tools and guns made in Europe were traded in Africa for enslaved people, who were then shipped to the Americas.',
   'Each side of the triangle carried something different. Learn all three.')
Q_(Q, 3, 'Cotton grown on a plantation is shipped to a mill and woven into cloth. Which part of that is the manufactured good?',
   'The cloth', ['The cotton', 'The plantation', 'The ship'],
   'Which one did people MAKE out of something else?',
   ['Cotton comes straight from a plant: a raw material.', 'The mill turns it into something new.',
    'Something made from raw materials is a manufactured good.', 'So the cloth is the manufactured good.'],
   '**The cloth.** The cotton is the raw material; the cloth is what people manufactured from it.',
   'Ask: did it grow, or was it made?', frm='added')
Q_(Q, 3, 'How did the Renaissance help lead to the Age of Exploration?',
   'Its new learning and tools made long voyages possible',
   ['It ended trade with Asia, so Europe ran out of spices', 'It forced Spain to give its colonies to England', 'It brought horses and potatoes to Europe'],
   'Think about maps, the compass and the printing press.',
   ['The Renaissance was a time of new learning in Europe.', 'It brought better maps and tools like the compass and astrolabe.',
    'Those let sailors cross open ocean.', 'So it made long voyages possible.'],
   '**New learning and better tools made long voyages possible.** Better maps, navigation tools and curious, wealthy sponsors all came out of the Renaissance.',
   'Renaissance = new ideas and tools; exploration = using them at sea.', frm='added')
Q_(Q, 2, 'By 1700, which European power claimed most of what is now Canada and the Mississippi River valley?',
   'France', ['England', 'Spain', 'Portugal'],
   'Think of the fur traders along rivers and lakes.',
   ['England held the Atlantic coast.', 'Spain held lands to the south.', 'Portugal held Brazil.',
    'France claimed Canada and the Mississippi valley.'],
   '**France.** New France stretched from Canada down the Mississippi. England held the coast, Spain the south.',
   'France north and inland, England on the coast, Spain to the south.', frm='added')
ORDER(Q, 2, 'Put these voyages and events in order, from earliest to latest.',
      ['Dias rounds the southern tip of Africa', 'Columbus reaches the Caribbean',
       'Da Gama reaches India by sea', 'A mapmaker names the new lands America'],
      'Columbus sailed in 1492. Which came before him?',
      ['Dias rounded Africa in 1488.', 'Columbus reached the Caribbean in 1492.',
       'Da Gama reached India in 1498.', 'The name America first appeared on a map in 1507.'],
      '**Dias (1488), Columbus (1492), da Gama (1498), the name America (1507).** Portugal’s route around Africa and Spain’s route west were being tried at the same time.',
      '1492 is the anchor date. Place everything else around it.')

U1 = 'unit-hist-u8-p1'; P1 = 'content/history-unit8-1.json'
build('wayfinder', C, Q, U1, 'Unit 8 · 1 The Age of Exploration', 'history',
      'Why Europeans explored, who went first, Columbus and the explorers who sailed around Africa, the Columbian Exchange, and how the triangular trade worked, from the first page of the Colonial America Practice Packet.',
      'Every colony in the rest of this unit exists because of the voyages in this part.',
      [('Explain why Europeans explored between 1450 and 1700', 'source'),
       ('Name the first colonizing powers and the explorer of 1492', 'source'),
       ('Give examples of the Columbian Exchange', 'source'),
       ('Describe what moved on each side of the triangular trade', 'source'),
       ('Explain how the Renaissance led to exploration', 'added')],
      'Built from the first page of her class’s Colonial America Practice Packet (The Age of Exploration), '
      'plus the triangular-trade fill-in from the Southern Colonies page and the "who controlled which areas by '
      '1700" Early Finisher. From the packet: the motives, Spain and Portugal, Columbus, Vespucci, the Columbian '
      'Exchange and the three sides of the triangular trade. Added, flagged as study suggestions: the dates of '
      'Dias and da Gama, the Renaissance tools, raw vs. manufactured goods, the Middle Passage, smallpox, and '
      'who held what in 1700.\n\nTwo small things on the page: it spells Bartolomeu Dias as "Bartholomew" (both '
      'are used) and Great Britain as "Great Britian". The Columbus question says "in traditional history" because '
      'Norse sailors reached North America first; the card says so.' + NOTE_TAIL,
      ('Flashcards first, then a round. The triangular trade is the part worth saying out loud.', 15),
      P1, 'Colonial America Practice Packet (History, Unit 8), page 1',
      'Her class’s Colonial America Practice Packet', offset_hours=3, round_=10)
finish(P1, U1, graphs={'c8': {'table': {
    'title': 'The triangular trade',
    'head': ['From', 'To', 'What was carried'],
    'rows': [['The Americas', 'Europe', 'Raw materials (sugarcane, tobacco) and silver'],
             ['Europe', 'Africa', 'Manufactured goods'],
             ['Africa', 'The Americas', 'Enslaved people, forced to work on plantations']],
    'rowHead': True}},
  'c11': {'table': {
    'title': 'Who held what by 1700',
    'head': ['Power', 'Where'],
    'rows': [['Spain', 'Mexico, Central and most of South America, Florida'],
             ['Portugal', 'Brazil'],
             ['France', 'Canada and the Mississippi valley'],
             ['England', 'The Atlantic coast of North America']],
    'rowHead': True}}})

# ═══════════════════════════════════════════════════════════════════════════
# Part 2 · England's Colonies and New England
# ═══════════════════════════════════════════════════════════════════════════
C, Q = [], []
card(C, 'Joint-stock company',
     '**A business owned by many investors who pooled their money to pay for a voyage or a colony, and shared any profit.**\n'
     '• If the colony failed, each investor lost only what he had put in\n'
     '• The Virginia Company, a joint-stock company, founded Jamestown',
     hint='Joint = together. Stock = a share of the business.')
card(C, 'Royal charter',
     '**Written permission from the king or queen to start a colony, with its borders and rules.**\n'
     '• England handed out charters to companies and groups instead of running every colony itself',
     hint='A permission slip from the crown.')
card(C, 'The Spanish Armada',
     '**A huge Spanish war fleet that England defeated in 1588.**\n'
     '• Spain had been the strongest power at sea\n'
     '• The win made England’s navy a match for any in Europe and opened the way to English colonies in North America',
     hint='Armada is Spanish for a fleet of warships.')
card(C, 'How England’s colonies differed from Spain’s',
     '**England ruled its colonies less directly, through charters, and its northern colonies leaned on furs, fishing and farming more than gold and silver.**\n'
     '• Spain ran its colonies tightly from Spain and wanted gold, silver and converts to Catholicism\n'
     '• England’s Southern colonies did grow cash crops like tobacco',
     hint='Spain: gold and tight control. England: charters and a looser grip.')
card(C, 'Jamestown',
     '**The first permanent English settlement in North America, founded in Virginia in 1607.**\n'
     '• Started by the Virginia Company\n• Nearly failed in its first years; tobacco later made it profitable',
     hint='James was the English king at the time.', frm='added')
card(C, 'The Pilgrims',
     '**Puritan Separatists who sailed on the Mayflower and founded Plymouth Colony in 1620.**\n'
     '• Separatists wanted to leave the Church of England completely',
     hint='Pilgrim = someone who travels for their faith.')
card(C, 'The Puritans',
     '**English Protestants who wanted to purify the Church of England, and were persecuted for it.**\n'
     '• They came to New England for religious freedom: the freedom to worship their own way\n'
     '• They founded the Massachusetts Bay Colony in 1630',
     hint='Puritans wanted to make the church pure.')
card(C, 'The Mayflower Compact',
     '**The Pilgrims’ 1620 agreement to make fair laws together and obey them: the first example of self-government in the New World.**\n'
     '• Signed on board the Mayflower before they landed',
     hint='A compact is an agreement.')
card(C, 'Self-government',
     '**People making their own rules and choosing their own leaders.**\n'
     '• The Mayflower Compact and New England town meetings are early examples',
     hint='Self = ourselves. Government = rules and leaders.', frm='added')
card(C, 'The New England colonies',
     '**Massachusetts, New Hampshire, Connecticut and Rhode Island.**\n'
     '• The northernmost of the English colonies',
     hint='Four colonies in the cold northeast corner.', frm='added')
card(C, 'New England land and weather',
     '**Rocky soil, long cold winters and a short growing season.**\n'
     '• Farms were small and grew just enough for the family: subsistence farming',
     hint='Rocks in the field and frost by October.', frm='added')
card(C, 'New England jobs',
     '**Fishing, whaling, shipbuilding, lumber and trade.**\n'
     '• Thick forests gave wood for ships\n• The coast gave fish and good harbors',
     hint='When the soil is poor, turn to the sea and the forest.', frm='added')
card(C, 'Life in a New England town',
     '**Life centered on the town and its Puritan church.**\n'
     '• Town meetings let men vote on local matters\n'
     '• Puritans wanted everyone able to read the Bible, so schools mattered',
     hint='Church in the middle, houses around it, school down the lane.', frm='added')

Q_(Q, 1, 'What was a joint-stock company in the 1600s?',
   'A business of investors who pooled money for a colony',
   ['A business run by a church to spread its religion', 'A bank first started on Wall Street in New York', 'A government office in London that ruled every colony'],
   'Joint means together.',
   ['Voyages and colonies cost far more than one person could pay.', 'Many investors each bought a share.',
    'Together they paid for the colony and shared any profit.', 'That is a joint-stock company.'],
   '**A business owned by investors who pooled their money.** Sharing the cost meant sharing the risk, which is how a colony like Jamestown got paid for.',
   'Joint = together, stock = shares.')
Q_(Q, 1, 'A group in England wants to start a colony in North America. What does it need from the king first?',
   'A royal charter', ['A trade route', 'A town meeting', 'A peace treaty'],
   'Think of a permission slip from the crown.',
   ['The king claimed the land.', 'Nobody could start a colony there without his permission.',
    'That written permission was called a royal charter.'],
   '**A royal charter.** It gave permission to start the colony and set its borders and rules.',
   'Charter = permission in writing.')
Q_(Q, 2, 'England defeated the Spanish Armada in 1588. What did that change?',
   'England’s navy became a match for any power in Europe',
   ['Spain handed its South American colonies to England', 'England gave up on overseas trade altogether', 'England became too weak to start any colonies'],
   'Who now had a strong enough navy to cross the Atlantic safely?',
   ['Spain had been the strongest power at sea.', 'England beat its great fleet.',
    'England’s navy now rivaled any in Europe.', 'That opened the way to English colonies.'],
   '**England’s navy became a match for any in Europe.** Spain kept its colonies, but it could no longer keep England off the Atlantic, and English colonies followed within twenty years.',
   'Armada defeated → England strong at sea → English colonies.')
Q_(Q, 3, 'How were England’s early North American colonies different from Spain’s colonies to the south?',
   'England ruled them less directly, through charters',
   ['England founded them mainly to spread Catholicism', 'England kept tighter control from London than Spain', 'England’s colonies used no forced labor at all'],
   'Who ran the colony day to day?',
   ['Spain ran its colonies tightly and wanted converts to Catholicism.', 'England was Protestant, not Catholic.',
    'England gave charters to companies and groups and let them run things.', 'So England ruled less directly.'],
   '**England ruled less directly, through charters.** Spain kept tight control and spread Catholicism. England’s colonies also used forced labor, so that option is false too.',
   'Charters = a looser grip.')
Q_(Q, 1, 'Which was the first permanent English settlement in North America?',
   'Jamestown', ['Plymouth', 'Roanoke', 'St. Mary’s'],
   'Permanent is the key word.',
   ['Roanoke was tried in the 1580s and vanished.', 'Jamestown was founded in 1607 and lasted.',
    'Plymouth came later, in 1620, and St. Mary’s in Maryland in 1634.'],
   '**Jamestown, 1607.** Roanoke came first but disappeared, so it was not permanent. Plymouth and St. Mary’s came later.',
   'Roanoke: first try, lost. Jamestown: first to last.', frm='added')
Q_(Q, 1, 'Who founded Plymouth Colony in 1620?',
   'The Pilgrims, Puritan Separatists', ['The Massachusetts Bay Company', 'Catholic missionaries from France', 'Quakers led by William Penn'],
   'They sailed on the Mayflower.',
   ['The Mayflower landed at Plymouth in 1620.', 'Its passengers were Separatists who had left the Church of England.',
    'They are called the Pilgrims.'],
   '**The Pilgrims.** The Massachusetts Bay Company came ten years later, to Boston. Penn’s Quakers founded Pennsylvania.',
   'Mayflower, Plymouth, Pilgrims: 1620.')
Q_(Q, 2, 'A Puritan family in England is fined and jailed for worshipping its own way. Why might it sail to New England?',
   'For the freedom to practice its own religion',
   ['To find gold to pay for a new church', 'To escape a famine that emptied England’s farms', 'To join the Catholic Church in America'],
   'What were they being punished for?',
   ['The family is persecuted for its religion.', 'In New England, Puritans could worship as they believed.',
    'So they came for religious freedom.'],
   '**Religious freedom.** Puritans were persecuted in England, and New England let them worship their own way. They were Protestants, not Catholics.',
   'Puritans came for their faith, not for gold.')
Q_(Q, 2, 'Before landing, the passengers of a ship agree in writing to make fair laws together and obey them. Why do historians call that 1620 agreement important?',
   'It was the New World’s first self-government',
   ['It founded the Massachusetts Bay Colony', 'It let anyone practice any religion they chose', 'It declared the colony independent from England'],
   'Who was making the rules?',
   ['This was the Mayflower Compact.', 'The settlers agreed to make and follow their own laws.',
    'Making your own rules is self-government.', 'It was the first example in the New World.'],
   '**It was the first example of self-government in the New World.** It did not found Massachusetts Bay or declare independence; that came more than 150 years later.',
   'Mayflower Compact = self-government.')
Q_(Q, 3, 'Which of these is an example of self-government?',
   'Townspeople voting on their own local rules',
   ['A king sending a governor to run a colony', 'A company in London writing a colony’s laws', 'A ship’s captain deciding every rule alone'],
   'Who makes the rules in each option?',
   ['In three options, someone else makes the rules.', 'Only one has the people making rules for themselves.',
    'That is self-government.'],
   '**Townspeople voting on their own rules.** New England town meetings worked this way. A king, a distant company or one captain deciding is not self-government.',
   'Self-government: the people who follow the rules make them.', frm='added')
Q_(Q, 2, 'A colonial farmer keeps hitting rocks as he plows, and the frost comes early every fall. What kind of farm does he most likely have?',
   'A small farm growing just enough for his family',
   ['A huge plantation growing tobacco to sell', 'A big wheat farm feeding the other colonies', 'A rice plantation in a warm, wet lowland'],
   'Rocky soil and a short season: which region is that?',
   ['Rocks and early frost describe New England.', 'Poor soil and short summers meant small harvests.',
    'Farmers grew just enough for the family.', 'That is subsistence farming.'],
   '**A small subsistence farm.** That is New England. Plantations needed the South’s warm weather, and big grain farms the Middle colonies’ rich soil.',
   'Rocky soil and cold winters point to New England.', frm='added')
Q_(Q, 2, 'A colonial town sits on a deep harbor with thick forests behind it and poor, rocky soil. Which jobs fit it best?',
   'Fishing and building ships', ['Growing tobacco and indigo', 'Growing wheat and rye', 'Mining silver and gold'],
   'Use what the land and sea give.',
   ['The soil is poor, so big farms are out.', 'The harbor gives fish and a place to launch ships.',
    'The forests give wood for building them.', 'So fishing and shipbuilding fit best.'],
   '**Fishing and shipbuilding.** That is New England. Tobacco and indigo were Southern; wheat and rye were Middle-colony crops.',
   'Poor soil, good harbor: turn to the sea.', frm='added')
Q_(Q, 3, 'Why did Puritan towns in New England care so much about schools?',
   'They wanted everyone able to read the Bible',
   ['The king required every town to build a college', 'Schools trained boys to run plantations', 'Children earned wages by working in schools'],
   'What did Puritans believe every person should be able to do?',
   ['Puritan faith centered on reading the Bible.', 'So children had to learn to read.',
    'Towns set up schools to teach them.'],
   '**So everyone could read the Bible.** Their faith is the reason New England had some of the first public schools in the colonies.',
   'Puritan faith explains Puritan schools.', frm='added')
Q_(Q, 1, 'Which of these was a New England colony?',
   'Massachusetts', ['Virginia', 'Pennsylvania', 'Georgia'],
   'New England is the cold northeast corner.',
   ['Virginia and Georgia were Southern colonies.', 'Pennsylvania was a Middle colony.',
    'Massachusetts was in New England.'],
   '**Massachusetts.** The New England colonies were Massachusetts, New Hampshire, Connecticut and Rhode Island.',
   'Learn the colonies in their three regions.', frm='added')
ORDER(Q, 2, 'Put these events in order, from earliest to latest.',
      ['England defeats the Spanish Armada', 'Jamestown is founded in Virginia',
       'The Pilgrims sign the Mayflower Compact', 'Puritans found the Massachusetts Bay Colony'],
      'The Armada came first, before any lasting English colony.',
      ['England defeated the Armada in 1588.', 'Jamestown was founded in 1607.',
       'The Pilgrims signed the Mayflower Compact in 1620.', 'The Puritans founded Massachusetts Bay in 1630.'],
      '**1588, 1607, 1620, 1630.** First England had to be strong at sea; then came Virginia, then the Pilgrims, then the much larger Puritan migration.',
      'Navy first, then Virginia, then New England.')

U2 = 'unit-hist-u8-p2'; P2 = 'content/history-unit8-2.json'
build('wayfinder', C, Q, U2, 'Unit 8 · 2 England’s Colonies and New England', 'history',
      'How England started its colonies (joint-stock companies, royal charters and the Spanish Armada), and the New England colonies: the Pilgrims, the Puritans, the Mayflower Compact and daily life.',
      'Self-government started here, and it is the idea the rest of American history keeps coming back to.',
      [('Explain what a joint-stock company and a royal charter were', 'source'),
       ('Describe the effect of England’s defeat of the Spanish Armada', 'source'),
       ('Explain who the Pilgrims and Puritans were and why they came', 'source'),
       ('Explain why the Mayflower Compact mattered', 'source'),
       ('Describe life in the New England colonies', 'added')],
      'Built from two pages of her class’s Colonial America Practice Packet: England’s North American '
      'Colonies and The New England Colonies. From the packet: joint-stock companies, royal charters, the Spanish '
      'Armada, the Pilgrims, the Puritans and the Mayflower Compact. Added, flagged as study suggestions: Jamestown, '
      'the dates, the list of New England colonies, and what daily life was like there (the packet asks for that in '
      'writing but does not say).\n\nTHREE PACKET ITEMS ARE SOFTER THAN THEY LOOK, and none of them is graded here. '
      '(1) "What was a joint-stock company?" offers both "a business that would receive grants from the monarchy" '
      'and "wealthy investors who funded voyages"; the textbook meaning is investors pooling money, so the second is '
      'the likely key, but the first describes something such companies did. (2) The Armada item’s likely answer, '
      '"England had the most powerful navy," is a simplification: the win made England’s navy a rival to Spain’s, '
      'and its lead came later. (3) "How were these colonies different from Spain’s?" most likely wants "Both A and C", '
      'but A ("fur trade rather than cash crops") fits New England and New France better than Virginia, which grew '
      'tobacco. Worth checking her class notes on all three.' + NOTE_TAIL,
      ('Do the timeline question twice: Armada, Jamestown, Mayflower, Massachusetts Bay.', 15),
      P2, 'Colonial America Practice Packet (History, Unit 8), pages 2–3',
      'Her class’s Colonial America Practice Packet', offset_hours=3, round_=10)
finish(P2, U2)

# ═══════════════════════════════════════════════════════════════════════════
# Part 3 · The Middle and Southern Colonies
# ═══════════════════════════════════════════════════════════════════════════
C, Q = [], []
card(C, 'The Middle colonies',
     '**New York, New Jersey, Pennsylvania and Delaware.**\n'
     '• In the middle, between New England and the South',
     hint='Middle of the map, middle of the weather.', frm='added')
card(C, 'The breadbasket colonies',
     '**The Middle colonies, named for the grain they exported: wheat, rye, flax and corn.**\n'
     '• Fertile soil and milder weather than New England\n'
     '• Their grain fed the other colonies and was shipped overseas',
     hint='A breadbasket is where the bread comes from.')
card(C, 'Many faiths in the Middle colonies',
     '**The Middle colonies were religiously diverse: Quakers, Lutherans, German and Dutch Reformed, Mennonites and the Amish.**\n'
     '• New England was mostly Puritan\n• Living side by side made the Middle colonies more tolerant',
     hint='Many churches, one region.')
card(C, 'Why the Middle colonies were founded',
     '**For trade and for religious freedom.**\n'
     '• New York began as the Dutch colony of New Netherland; England took it in 1664\n'
     '• William Penn founded Pennsylvania in 1681 as a safe home for Quakers',
     hint='Dutch traders first, then Penn’s Quakers.', frm='added')
card(C, 'The Quakers',
     '**A Protestant group who believed everyone is equal before God and refused to fight in wars.**\n'
     '• Persecuted in England\n• Pennsylvania was founded for them',
     hint='Penn → Pennsylvania → Quakers.', frm='added')
card(C, 'The Southern colonies',
     '**Maryland, Virginia, North Carolina, South Carolina and Georgia.**\n'
     '• Warm weather, a long growing season and rich soil',
     hint='Five colonies, from Maryland down to Georgia.', frm='added')
card(C, 'Cash crops',
     '**Crops grown to sell, not to eat at home: in the South, tobacco, rice and indigo.**\n'
     '• Indigo is a plant that makes a deep blue dye\n'
     '• Rice grew in wet lowlands along the coast',
     hint='Grown for cash, not for supper.')
card(C, 'Plantations',
     '**Huge farms that grew one cash crop and needed many workers.**\n'
     '• The South’s long, warm growing season made them possible\n'
     '• Owners relied on indentured servants and, more and more, on enslaved people',
     hint='Plant one crop, a lot of it.', frm='added')
card(C, 'Indentured servants',
     '**People who worked for a set number of years in exchange for the trip over, food, shelter and clothes.**\n'
     '• When the years were up, they were free\n• Many came to work in the Southern colonies',
     hint='Indenture = a work contract with an end date.')
card(C, 'Slavery in the Southern colonies',
     '**Enslaved Africans were forced to work their whole lives without pay, and so were their children.**\n'
     '• Plantations needed huge numbers of workers, so the South had far more enslaved people than the North\n'
     '• That divide between North and South later helped lead to the Civil War',
     hint='No end date, no pay, no choice.', frm='added')
card(C, 'Subsistence farming and cash crops',
     '**Subsistence farming grows food for your own family; cash crops are grown to sell.**\n'
     '• New England farms were mostly subsistence\n• Southern plantations grew cash crops',
     hint='Subsist = get by. Cash = sell.', frm='added')
card(C, 'The three regions side by side',
     '**New England fished and built ships, the Middle colonies grew grain, and the South grew cash crops on plantations.**\n'
     '• Weather and soil decided most of it',
     hint='Sea, grain, plantations: north to south.', frm='added')

Q_(Q, 1, 'Why were the Middle colonies known as the breadbasket colonies?',
   'They grew and exported grain like wheat and rye',
   ['Their land formed a basket shape on the map', 'They bought most of their bread from other colonies', 'They had more bakeries than any other region'],
   'What is bread made from?',
   ['Bread is made from grain.', 'The Middle colonies had fertile soil and milder weather.',
    'They grew wheat, rye, flax and corn and shipped it out.', 'So they were the breadbasket.'],
   '**They grew and exported grain.** Wheat, rye and corn grew well in their rich soil, and they shipped it to the other colonies and overseas.',
   'Breadbasket = grain.')
Q_(Q, 2, 'A ship leaves Philadelphia, a Middle-colony port, loaded with goods to sell overseas. What is it most likely carrying?',
   'Wheat and flour', ['Tobacco and indigo', 'Fish and whale oil', 'Silver and gold'],
   'Which region is Philadelphia in, and what did it grow?',
   ['Philadelphia is in Pennsylvania, a Middle colony.', 'The Middle colonies were the breadbasket.',
    'Tobacco and indigo were Southern; fish and whale oil came from New England.', 'So the cargo is wheat and flour.'],
   '**Wheat and flour.** Each region shipped what it was good at: grain from the Middle colonies, cash crops from the South, fish from New England.',
   'Match the port to its region, then the region to its goods.')
Q_(Q, 2, 'Which fact best shows that the Middle colonies were more religiously tolerant than New England?',
   'Quakers, Lutherans, Mennonites and the Amish all settled there',
   ['Nearly every settler there belonged to the Puritan church', 'Their charter required every colonist to be Catholic', 'They allowed only one church in each town'],
   'Tolerance means many groups living side by side.',
   ['New England was mostly Puritan.', 'The Middle colonies held many different faiths.',
    'Many faiths living together shows tolerance.', 'So the answer is the list of groups that settled there.'],
   '**Many faiths settled there side by side.** New England was mostly Puritan; the Middle colonies mixed Quakers, Lutherans, Mennonites, the Amish and more.',
   'More faiths living together = more tolerance.')
Q_(Q, 2, 'William Penn started Pennsylvania in 1681. Which group was it meant to shelter?',
   'The Quakers', ['The Puritans', 'The Pilgrims', 'The Catholics'],
   'Penn himself belonged to this group.',
   ['Penn was a Quaker.', 'Quakers were persecuted in England.',
    'He founded Pennsylvania as a safe home for them.'],
   '**The Quakers.** Penn was one himself. Puritans and Pilgrims settled New England; Maryland was the colony founded as a haven for Catholics.',
   'Penn → Pennsylvania → Quakers.', frm='added')
Q_(Q, 1, 'What was the main export of the Southern colonies?',
   'Cash crops like tobacco, rice and indigo',
   ['Lumber and fish from forests and the sea', 'Grains like wheat, rye and corn', 'Furs and beaver pelts from trapping'],
   'Think of the warm weather and long growing season.',
   ['Lumber and fish came from New England.', 'Grain came from the Middle colonies.',
    'Furs were the French fur traders’ business.', 'The South grew cash crops.'],
   '**Cash crops like tobacco, rice and indigo.** The South’s warm weather and long growing season suited big plantations growing crops to sell.',
   'South = cash crops.')
Q_(Q, 2, 'A South Carolina planter’s crop is soaked in water and turned into a deep blue dye for cloth. What is he growing?',
   'Indigo', ['Tobacco', 'Rice', 'Flax'],
   'Which crop was grown for color?',
   ['Tobacco was smoked, and rice was eaten.', 'Flax was a Middle-colony crop spun into linen.',
    'Indigo was grown for its blue dye.'],
   '**Indigo.** It was one of South Carolina’s big cash crops, sold to Britain to dye cloth.',
   'Indigo is a color too: deep blue.')
Q_(Q, 1, 'Who were indentured servants?',
   'People who worked set years in return for the trip over',
   ['Enslaved Africans forced to work their whole lives', 'Colonists sent back to England as a punishment', 'Children who worked on their family’s own farm'],
   'Their work had an end date.',
   ['They could not afford the trip to America.', 'Someone paid it for them.',
    'In return they worked for a set number of years.', 'Then they were free.'],
   '**People who worked a set number of years in exchange for the trip and their keep.** The end date is what separates them from enslaved people, who were never freed.',
   'Indentured: years, then freedom.')
Q_(Q, 2, 'A young man in London cannot afford the voyage. A Virginia planter pays it, and the young man must work for him for seven years and then go free. What is he?',
   'An indentured servant', ['An enslaved worker', 'A joint-stock investor', 'A Puritan Separatist'],
   'He agreed to it, and it ends.',
   ['He agreed to the deal.', 'His work ends after seven years.',
    'Enslaved people never agreed and were never freed.', 'So he is an indentured servant.'],
   '**An indentured servant.** He traded years of work for the passage, and he goes free when the time is up.',
   'Agreement + end date = indenture.')
Q_(Q, 3, 'What was the biggest difference between an indentured servant and an enslaved person?',
   'An indentured servant went free after set years',
   ['An indentured servant earned a full weekly wage', 'Enslaved people chose to come to the colonies', 'Only enslaved people worked on plantations'],
   'Think about how long each one had to work.',
   ['Indentured servants worked for a set number of years.', 'Enslaved people were forced to work for life, and so were their children.',
    'Both worked on plantations, and neither earned a wage.', 'So the difference is that one went free.'],
   '**The indentured servant went free.** Both worked on plantations without wages, but enslaved people were taken by force and held for life.',
   'End date versus no end date.', frm='added')
Q_(Q, 3, 'Why were there far more enslaved people in the Southern colonies than in New England?',
   'Plantations needed many workers to grow cash crops',
   ['The South had more cities full of factories', 'New England’s laws freed every enslaved person', 'Southern farms were small family farms'],
   'What kind of farm needs the most workers?',
   ['Plantations grew huge amounts of one crop.', 'That took a great many workers.',
    'Plantation owners forced enslaved people to do that work.', 'New England’s small farms needed far fewer.'],
   '**Plantations needed huge numbers of workers.** Slavery was legal in New England too, but its small farms did not need many workers. Later, this North–South divide helped lead to the Civil War.',
   'Big plantations, big demand for forced labor.', frm='added')
Q_(Q, 3, 'Why did the Southern colonies build plantations while New England mostly did not?',
   'The South had warm weather, rich soil and long seasons',
   ['New England settlers were not allowed to own any land', 'The South had better harbors for its fishing fleets', 'New England had too few people to buy all the crops'],
   'Think about the weather and the soil.',
   ['Plantation crops need a long, warm growing season.', 'The South had one, with rich soil.',
    'New England had rocky soil and long winters.', 'So the South could farm on a huge scale.'],
   '**Warm weather, rich soil and a long growing season.** New England’s rocky soil and short summers made big farms impossible, so it turned to the sea instead.',
   'Weather and soil decide the economy.', frm='added')
Q_(Q, 2, 'A colonist writes home: "Our town has Quakers, Lutherans and Mennonites, and our wheat fields stretch to the river." Which region does she live in?',
   'The Middle colonies', ['The New England colonies', 'The Southern colonies', 'New France'],
   'Two clues: many faiths, and wheat.',
   ['Many faiths side by side points to the Middle colonies.', 'Wheat fields point to the breadbasket.',
    'New England was mostly Puritan; the South grew cash crops.', 'So she lives in the Middle colonies.'],
   '**The Middle colonies.** Religious variety plus wheat is the Middle colonies’ fingerprint.',
   'Use every clue, not just one.')
Q_(Q, 3, 'Which statement correctly compares New England and the Middle colonies?',
   'Both farmed, but the Middle grew far more grain to sell',
   ['Both were mostly Puritan towns built around one church', 'New England had the richer soil and the longer summers', 'The Middle colonies relied on big tobacco plantations'],
   'Check each statement against both regions.',
   ['Only New England was mostly Puritan.', 'The Middle colonies, not New England, had the richer soil.',
    'Tobacco plantations were Southern.', 'Both regions farmed, but the Middle colonies grew grain to export.'],
   '**Both farmed, but the Middle colonies grew far more grain to sell.** New England farms fed their families; the Middle colonies fed everyone else too.',
   'Compare: one thing alike, one thing different.', frm='added')
Q_(Q, 2, 'A family grows corn, beans and squash only to feed itself through the winter. What kind of farming is that?',
   'Subsistence farming', ['Cash-crop farming', 'Plantation farming', 'Export farming'],
   'Do they sell any of it?',
   ['They keep all of it.', 'Growing food just for your own family is subsistence farming.',
    'Cash crops, plantations and exports all mean selling.'],
   '**Subsistence farming.** It means growing just enough to live on, which is how most New England farms worked.',
   'Subsist = get by.', frm='added')
Q_(Q, 1, 'Which of these was a Middle colony?',
   'Pennsylvania', ['Massachusetts', 'Virginia', 'Georgia'],
   'The Middle colonies sat between New England and the South.',
   ['Massachusetts was in New England.', 'Virginia and Georgia were Southern.',
    'Pennsylvania was a Middle colony.'],
   '**Pennsylvania.** The Middle colonies were New York, New Jersey, Pennsylvania and Delaware.',
   'Learn the colonies in their three regions.', frm='added')

SORT3 = {'id': 's1', 'title': 'New England, or the South?', 'a': 'New England', 'b': 'The South',
 'items': [
  {'t': 'Rocky soil and long, cold winters', 'k': 'a', 'why': 'A short growing season and stony fields: the north.'},
  {'t': 'Fishing fleets and whaling ships', 'k': 'a', 'why': 'Poor soil sent New Englanders to the sea.'},
  {'t': 'Shipyards using wood from thick forests', 'k': 'a', 'why': 'Forests plus harbors made shipbuilding a New England job.'},
  {'t': 'A town built around a Puritan church', 'k': 'a', 'why': 'Puritans settled New England, and the church was the center of town.'},
  {'t': 'A small farm growing just enough to eat', 'k': 'a', 'why': 'Subsistence farming fit rocky soil and short summers.'},
  {'t': 'Men voting at a town meeting', 'k': 'a', 'why': 'Town meetings were New England’s way of governing itself.'},
  {'t': 'Tobacco fields stretching to the river', 'k': 'b', 'why': 'Tobacco was a cash crop of Virginia and Maryland.'},
  {'t': 'Rice growing in wet coastal lowlands', 'k': 'b', 'why': 'Rice was a cash crop of the Carolinas and Georgia.'},
  {'t': 'Indigo grown to make blue dye', 'k': 'b', 'why': 'Indigo was a South Carolina cash crop.'},
  {'t': 'A huge plantation with many workers', 'k': 'b', 'why': 'Plantations needed the long, warm growing season of the south.'},
  {'t': 'A long, hot growing season', 'k': 'b', 'why': 'Warm weather is what made plantations possible.'},
  {'t': 'Many enslaved people forced to work the fields', 'k': 'b', 'why': 'Plantations relied on forced labor, so the enslaved population was far larger there.'},
 ]}

U3 = 'unit-hist-u8-p3'; P3 = 'content/history-unit8-3.json'
build('wayfinder', C, Q, U3, 'Unit 8 · 3 The Middle and Southern Colonies', 'history',
      'The breadbasket Middle colonies and their many faiths, the Southern colonies’ cash crops and plantations, indentured servants and slavery, and how the three regions’ economies compared.',
      'Weather and soil decided how each region lived, and that difference shaped the country for the next two hundred years.',
      [('Explain why the Middle colonies were called the breadbasket', 'source'),
       ('Show how the Middle colonies were more religiously diverse than New England', 'source'),
       ('Name the Southern colonies’ cash crops', 'source'),
       ('Explain who indentured servants were', 'source'),
       ('Compare the economies of New England and the Southern colonies', 'source'),
       ('Explain why the South had far more enslaved people', 'added')],
      'Built from two pages of her class’s Colonial America Practice Packet: The Middle Colonies and The '
      'Southern Colonies. From the packet: the breadbasket exports (wheat, rye, flax and corn), the religious '
      'diversity, the Southern cash crops (tobacco, rice and indigo) and indentured servants. Added, flagged as '
      'study suggestions: the lists of colonies in each region, William Penn and the Quakers, New Netherland, '
      'plantations, subsistence farming, the region comparison table, and the Early Finisher’s answer about '
      'slavery and the Civil War. The slavery material is stated plainly and briefly.\n\nONE PACKET ITEM IS WORTH A '
      'GROWN-UP’S EYE. The religious-tolerance question likely wants "Both A and C", and A says only Puritan men '
      'could vote in New England while all white landowning men could vote in the Middle colonies. That is a '
      'simplification: for a while Massachusetts limited voting to church members, but the Middle colonies also had '
      'property rules and some barred Catholics and Jews from office. No question here depends on it; the graded '
      'fact is the variety of faiths, which is solid. The sort set drills New England against the South.' + NOTE_TAIL,
      ('Start with the sort, twelve tiles, then a round.', 15),
      P3, 'Colonial America Practice Packet (History, Unit 8), pages 4–5',
      'Her class’s Colonial America Practice Packet', offset_hours=3, round_=10)
finish(P3, U3, sorts=[SORT3], graphs={'c11': {'table': {
    'title': 'The three colonial regions',
    'head': ['', 'New England', 'Middle', 'Southern'],
    'rows': [['Weather and soil', 'Cold, rocky', 'Milder, fertile', 'Warm, rich'],
             ['Main work', 'Fishing, ships, lumber', 'Grain, trade', 'Cash-crop plantations'],
             ['Religion', 'Mostly Puritan', 'Many faiths', 'Mostly Church of England']],
    'rowHead': True}}})

# ═══════════════════════════════════════════════════════════════════════════
# Part 4 · The French and Indian War
# ═══════════════════════════════════════════════════════════════════════════
C, Q = [], []
card(C, 'How European powers claimed land',
     '**By exploring it, settling it, signing treaties over it, and fighting wars for it.**\n'
     '• Two countries often claimed the same land\n• The Native nations already living there were rarely asked',
     hint='Explore, settle, sign, fight.', frm='added')
card(C, 'New France',
     '**France’s colony in North America: Canada, the Great Lakes and the Mississippi River valley.**\n'
     '• Few French colonists, mostly fur traders\n• They traded with Native nations and often became their allies',
     hint='Huge land, few settlers, lots of beaver pelts.', frm='added')
card(C, 'The French and Indian War',
     '**A war from 1754 to 1763 between Britain and France for control of North America.**\n'
     '• Named for Britain’s enemies: the French and their Native allies\n'
     '• Part of a bigger worldwide war called the Seven Years’ War',
     hint='Named for who the British were fighting.', frm='added')
card(C, 'The Ohio River Valley',
     '**The land west of the Appalachian Mountains that both Britain and France claimed, where the war began.**\n'
     '• British colonists wanted to settle it\n• The French built forts to keep them out',
     hint='Two claims, one valley.', frm='added')
card(C, 'Native nations in the war',
     '**Many Native nations sided with the French, who mostly came to trade rather than clear land for farms.**\n'
     '• The Iroquois leaned toward the British\n• Native nations chose sides to protect their own land and trade',
     hint='Traders were less of a threat than farmers.', frm='added')
card(C, 'George Washington in the war',
     '**A young Virginia officer whose 1754 fight in the Ohio Valley helped start the war.**\n'
     '• Twenty-one years later he led the colonial army in the Revolution',
     hint='The future first president got his start here.', frm='added')
card(C, 'Join, or Die.',
     '**A 1754 political cartoon by Benjamin Franklin, printed in his newspaper, the Pennsylvania Gazette.**\n'
     '• A snake cut into eight pieces, each labeled for a colony or region\n'
     '• The words "JOIN, or DIE." are printed underneath',
     hint='Franklin, 1754, a snake in pieces.', frm='added')
card(C, 'The labels on the snake',
     '**Each piece is a colony or group of colonies: S.C., N.C., V., M., P., N.J., N.Y. and N.E.**\n'
     '• V. = Virginia, M. = Maryland, P. = Pennsylvania, N.E. = all of New England\n'
     '• Georgia and Delaware are left out',
     hint='Read the snake from tail (South Carolina) to head (New England).')
card(C, 'The message of Join, or Die',
     '**The colonies had to unite, or they would be destroyed one by one.**\n'
     '• An old belief said a cut snake could live again if its pieces were joined before sunset\n'
     '• Franklin wanted the colonies to join together against the French and their allies',
     hint='Apart, each piece dies. Together, the snake lives.', frm='added')
card(C, 'Who Join, or Die was for',
     '**The colonists in Britain’s American colonies, and their leaders.**\n'
     '• Franklin printed it while colonial leaders were meeting at Albany, New York, to talk about working together',
     hint='He was talking to his fellow colonists.', frm='added')
card(C, 'The Albany Plan',
     '**Franklin’s 1754 plan to unite the colonies under one council for defense; the colonies turned it down.**\n'
     '• It was the first serious plan to join the colonies',
     hint='Albany is where the meeting was held.', frm='added')
card(C, 'Political cartoon',
     '**A drawing that uses pictures, symbols and few words to make a point about a public issue.**\n'
     '• Ask four things: who made it, when, for whom, and what it wants you to think',
     hint='A cartoon with an argument.', frm='added')
card(C, 'The Treaty of Paris, 1763',
     '**It ended the war: France lost Canada and its land east of the Mississippi River to Britain.**\n'
     '• Britain also gained Florida from Spain\n'
     '• A different Treaty of Paris, in 1783, ended the American Revolution',
     hint='1763: the end of New France on the mainland.', frm='added')
card(C, 'After the war',
     '**Britain was deep in debt from the war, so it began taxing the colonists, and they were angry.**\n'
     '• Britain also banned settling west of the Appalachians, in the Proclamation of 1763\n'
     '• These quarrels led toward the American Revolution',
     hint='Winning the war cost money, and Britain sent the bill to the colonies.', frm='added')

Q_(Q, 1, 'Who created the 1754 cartoon of a snake cut into pieces above the words "JOIN, or DIE."?',
   'Benjamin Franklin', ['George Washington', 'Paul Revere', 'Thomas Jefferson'],
   'He was a printer with a Philadelphia newspaper.',
   ['The cartoon ran in the Pennsylvania Gazette.', 'That newspaper’s printer was Benjamin Franklin.',
    'He drew it while pushing a plan to unite the colonies.'],
   '**Benjamin Franklin.** Paul Revere made famous drawings too, but later, about the Boston Massacre. Washington was fighting in the Ohio Valley that year.',
   'Franklin: printer, inventor, cartoonist.', frm='added')
Q_(Q, 1, 'In what year was "Join, or Die." first printed?',
   '1754', ['1620', '1763', '1776'],
   'It came out when the French and Indian War began.',
   ['The French and Indian War began in 1754.', 'Franklin printed the cartoon that same year.',
    '1763 is when the war ended, and 1776 is the Declaration of Independence.'],
   '**1754.** It was printed as the war with France began. It was reused in 1776, which is why that year is the trap.',
   'Start of the war, start of the snake.', frm='added')
Q_(Q, 2, 'What was the message of "Join, or Die."?',
   'The colonies had to unite or be destroyed',
   ['The colonies should break away from Britain', 'Snakes were a danger to settlers moving west', 'Each colony should defend itself alone'],
   'What happens to a snake cut into pieces?',
   ['Each piece of the snake is a colony.', 'Apart, the pieces are dead.',
    'Joined, the snake could live.', 'So the colonies had to unite or be destroyed.'],
   '**The colonies had to unite or be destroyed.** In 1754 that meant uniting against France, not breaking from Britain. Colonists reused the cartoon for independence twenty years later.',
   'The snake is the colonies; the cuts are their divisions.', frm='added')
Q_(Q, 2, 'Who was the intended audience of "Join, or Die."?',
   'The colonists and their leaders', ['The French army in Canada', 'The king and lords in London', 'Native nations in the Ohio Valley'],
   'Who did Franklin want to unite?',
   ['The snake’s pieces are the colonies.', 'Franklin wanted the colonies to join together.',
    'So he was speaking to his fellow colonists and their leaders.'],
   '**The colonists and their leaders.** It ran in a colonial newspaper while colonial leaders met at Albany to talk about uniting.',
   'Ask who the cartoon is trying to persuade.', frm='added')
Q_(Q, 3, 'In "Join, or Die.", the snake’s pieces are labeled N.E., N.Y., N.J., P., M., V., N.C. and S.C. What do the labels stand for?',
   'Colonies, or groups of colonies', ['Battles of the French and Indian War', 'Native nations allied with France', 'Rivers in the Ohio River Valley'],
   'N.Y. and N.J. are a big clue.',
   ['N.Y. is New York and N.J. is New Jersey.', 'P. is Pennsylvania and V. is Virginia.',
    'N.E. stands for all of New England together.', 'So the labels are colonies, or groups of them.'],
   '**Colonies, or groups of colonies.** Each piece of the snake is one part of British America, from South Carolina at the tail to New England at the head.',
   'Read the labels like map abbreviations.')
Q_(Q, 3, 'Why did Franklin draw a snake cut into pieces, rather than one whole snake?',
   'To show the colonies were divided, and weak apart',
   ['To show the French army had already been beaten', 'To warn settlers about the snakes out in the west', 'To show the colonies had already joined together'],
   'What does the cut say about the colonies?',
   ['A whole snake would mean the colonies were united.', 'The cuts show they were not.',
    'A cut snake cannot survive.', 'So divided colonies were in danger.'],
   '**To show the colonies were divided and weak apart.** The cuts are the problem; joining them is Franklin’s answer.',
   'In a political cartoon, every detail is a choice. Ask why.', frm='added')
Q_(Q, 1, 'The French and Indian War was fought mainly between which two powers?',
   'Britain and France', ['Britain and Spain', 'France and Spain', 'Spain and Portugal'],
   'The war is named for one side’s enemies.',
   ['British colonists fought the French and their Native allies.', 'Spain and Portugal were not the main fighters in North America here.', 'So the two powers were Britain and France.'],
   '**Britain and France.** They were fighting over North America, especially the Ohio River Valley.',
   'Two empires, one continent.', frm='added')
Q_(Q, 2, 'Why is it called the French and Indian War?',
   'It is named for Britain’s enemies: France and its Native allies',
   ['It is named for a war between the French and Native nations', 'Native nations fought against both France and Britain', 'Only French soldiers and Native warriors took part in it'],
   'It is named from the British colonists’ point of view.',
   ['British colonists named the war.', 'They were fighting the French.',
    'Many Native nations fought beside the French.', 'So it was named for both of those enemies.'],
   '**It is named for Britain’s enemies: the French and their Native allies.** The French and the Native nations were mostly on the same side, against Britain.',
   'Named for the enemy, not the place.', frm='added')
Q_(Q, 2, 'Which land, claimed by both Britain and France, helped start the war in 1754?',
   'The Ohio River Valley', ['The coast of New England', 'The Florida peninsula', 'The Rio Grande valley'],
   'It lay just west of the Appalachian Mountains.',
   ['British colonists wanted to settle west of the Appalachians.', 'The French built forts there to keep them out.',
    'That land was the Ohio River Valley.'],
   '**The Ohio River Valley.** Both empires claimed it, and the first fighting broke out there in 1754.',
   'Two claims on one valley started the war.', frm='added')
Q_(Q, 2, 'Why did many Native nations side with the French rather than the British?',
   'The French mostly came to trade, not to clear farmland',
   ['The French promised to give them all of Canada for keeps', 'The British had no soldiers anywhere in North America', 'The French had already beaten the Spanish Armada'],
   'Which newcomers were taking more land?',
   ['British colonists kept clearing land for farms.', 'French colonists were mostly fur traders.',
    'Traders were less of a threat to Native land.', 'So many Native nations allied with France.'],
   '**The French mostly came to trade, not to farm.** British settlers kept pushing onto Native land, which made them the bigger threat.',
   'Ask which side threatened their land more.', frm='added')
Q_(Q, 1, 'What did the Treaty of Paris of 1763 do?',
   'Ended the war; France lost its land east of the Mississippi',
   ['Ended the war and gave France all of Britain’s colonies', 'Started the war by splitting the Ohio Valley in two halves', 'Made the thirteen colonies an independent country at last'],
   'Which side won the war?',
   ['Britain won the French and Indian War.', 'The treaty that ended it was signed in Paris in 1763.',
    'France gave up Canada and its land east of the Mississippi.', 'The colonies’ independence came with a different Treaty of Paris, in 1783.'],
   '**It ended the war and gave Britain France’s land east of the Mississippi.** Watch the date: the Treaty of Paris of 1783 is the one that ended the Revolution.',
   'Two Treaties of Paris: 1763 ends this war, 1783 ends the Revolution.', frm='added')
Q_(Q, 3, 'After winning the war, Britain was deep in debt. What did it do next that angered the colonists?',
   'It began taxing the colonists to help pay for it',
   ['It handed all of its colonies back to France', 'It stopped protecting the colonies at all', 'It let colonists settle anywhere they liked out west'],
   'Someone had to pay for the war.',
   ['The war cost Britain a fortune.', 'Britain decided the colonists should help pay.',
    'It passed new taxes on them.', 'It also banned settling west of the Appalachians, so it did not open the west.'],
   '**It began taxing the colonists.** Britain also banned settling west of the mountains. Both angered the colonists and led toward the Revolution.',
   'War debt → taxes → anger → revolution.', frm='added')
Q_(Q, 2, 'Two European empires both claim the same river valley. How did European powers usually settle a claim like that?',
   'With treaties, and often by fighting wars',
   ['By letting the Native nations living there vote', 'By giving it to whichever had more churches', 'By letting the first farmer there draw the border'],
   'Think about how the French and Indian War started and ended.',
   ['Britain and France both claimed the Ohio Valley.', 'They fought a war over it.',
    'A treaty decided who kept the land afterward.'],
   '**With treaties, and often wars.** The French and Indian War is the example: a fight over a shared claim, ended by a treaty. The Native nations who lived there were rarely asked.',
   'Claims were settled by force and by paper.', frm='added')
Q_(Q, 2, 'Which future American leader fought as a young Virginia officer in the French and Indian War?',
   'George Washington', ['Benjamin Franklin', 'Thomas Jefferson', 'John Adams'],
   'He later led the colonial army in the Revolution.',
   ['Franklin was a printer in Philadelphia.', 'Jefferson and Adams were still young students.',
    'Washington led Virginia soldiers into the Ohio Valley in 1754.'],
   '**George Washington.** His fight in the Ohio Valley in 1754 helped start the war. Twenty years later he commanded the colonial army.',
   'Washington learned soldiering in this war.', frm='added')
Q_(Q, 1, 'What is a political cartoon meant to do?',
   'Make a point about a public issue with pictures', ['Tell a funny story that has no real message', 'Report the news with no opinion of its own', 'Teach newspaper readers how to draw animals'],
   'Political means it is about public life and government.',
   ['A political cartoon is about a public issue.', 'It uses pictures and symbols, and few words.',
    'It wants you to agree with its point.'],
   '**To make a point about a public issue.** It is an argument drawn as a picture. Ask who made it, when, for whom, and what it wants you to think.',
   'Every political cartoon has an argument.', frm='added')
ORDER(Q, 2, 'Put these events in order, from earliest to latest.',
      ['William Penn founds Pennsylvania', 'Franklin prints "Join, or Die."',
       'The Treaty of Paris ends the war', 'Britain begins taxing the colonists'],
      'The cartoon came out as the war began.',
      ['Penn founded Pennsylvania in 1681.', 'Franklin printed the cartoon in 1754, as the war began.',
       'The Treaty of Paris ended the war in 1763.', 'Britain began taxing the colonists right after, to pay its war debt.'],
      '**1681, 1754, 1763, then the new taxes.** The taxes came after the war because the war was what Britain needed the money for.',
      'Cause, then effect: the war came before the taxes that paid for it.')

U4 = 'unit-hist-u8-p4'; P4 = 'content/history-unit8-4.json'
build('wayfinder', C, Q, U4, 'Unit 8 · 4 The French and Indian War', 'history',
      'How European powers claimed land, the French and Indian War, and Franklin’s "Join, or Die." cartoon: who made it, when, for whom and what it means.',
      'This war is where the road to the American Revolution begins.',
      [('Explain who made "Join, or Die.", when, for whom and what it means', 'source'),
       ('Explain who fought the French and Indian War and why', 'added'),
       ('Describe what the Treaty of Paris of 1763 did', 'added'),
       ('Explain how the war led to new taxes on the colonists', 'added')],
      'Built from the last page of her class’s Colonial America Practice Packet, The French and Indian War. '
      'That page is almost all questions: a Do Now about how European powers decided who controlled what land, '
      'and four questions about the "JOIN, or DIE." cartoon printed on it. The packet does not answer them, so '
      'nearly everything here is added, flagged as a study suggestion. Added: Franklin, 1754, the Pennsylvania Gazette, the '
      'audience, the message, the Albany Plan, and the war itself (who fought, the Ohio Valley, the Treaty of Paris '
      'of 1763 and the taxes that followed). The one thing taken straight from the page is the cartoon’s own '
      'labels, read off the picture.\n\nThe cartoon cannot be shown in the app, so the cards describe it in words. '
      'Its four packet questions are written answers; the cards give what a good answer covers.' + NOTE_TAIL,
      ('Say the four cartoon answers out loud: who, when, for whom, what it means. Then a round.', 15),
      P4, 'Colonial America Practice Packet (History, Unit 8), page 6',
      'Her class’s Colonial America Practice Packet', offset_hours=3, round_=10)
finish(P4, U4)
# Part 4's summary and why are not from the packet's text.
p = os.path.join(REPO, P4)
d = json.load(io.open(p, encoding='utf-8'))
d['records'][U4]['summary']['from'] = 'added'
io.open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
