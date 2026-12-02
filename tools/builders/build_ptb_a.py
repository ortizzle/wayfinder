# The Phantom Tollbooth (Norton Juster, 1961) · chapter reviews, chapters 1–10.
# One short unit per chapter: a handful of cards and one quiz that covers the
# whole chapter (round = question count). Built from the novel itself — there
# is no class material for this book in Drive — so every block is
# from:'added', nothing is quoted, and any detail whose chapter was not certain
# was left out rather than guessed at.
#
# Every unit ships status:'draft'. Chris approves each chapter as River reaches
# it, so a chapter must never reach past itself: each one carries the tells of
# LATER chapters, and the build refuses to write a file that contains one.
# (Chapters 11–20 are built separately by build_ptb_b.py.)
import json, io, os, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from unit_common import card, q, _balance, REPO, POSREF

TITLES = {1: 'Milo', 2: 'Beyond Expectations', 3: 'Welcome to Dictionopolis',
          4: 'Confusion in the Market Place', 5: 'Short Shrift',
          6: "Faintly Macabre's Story", 7: 'The Royal Banquet',
          8: 'The Humbug Volunteers', 9: "It's All in How You Look at Things",
          10: 'A Colorful Symphony'}

# Where each tell first appears. A chapter's builder refuses every tell whose
# first chapter is later than its own.
FIRST = {
    'tock': 2, 'watchdog': 2, 'whether man': 2, 'doldrums': 2, 'lethargarian': 2,
    'killing time': 2,
    'duke of definition': 3, 'minister of meaning': 3, 'earl of essence': 3,
    'count of connotation': 3, 'undersecretary': 3, 'word market': 3,
    'spelling bee': 4, 'humbug': 4, 'balderdash': 4,
    'shrift': 5, 'dungeon': 5, 'six million': 5,
    'faintly': 6, 'macabre': 6, 'rhyme and reason': 6, 'castle in the air': 6,
    'princess': 6, 'azaz': 6, 'mathemagician': 6, 'kingdom of wisdom': 6,
    'banquet': 7, 'unabridged': 7, 'square meal': 7, 'eat their words': 7,
    'eat your words': 7,
    'volunteer': 8, 'quest': 8,
    'alec': 9, 'bings': 9, 'point of view': 9, 'grow down': 9, 'grows down': 9,
    'chroma': 10, 'orchestra': 10, 'symphony': 10, '5:23': 10,
    # never in 1–10
    'dischord': 11, 'dynne': 11, 'soundkeeper': 11, 'dodecahedron': 14,
    'conclusions': 13, 'canby': 13, 'trivium': 15, 'wordsnatcher': 15,
    'senses taker': 16, 'demon': 15, 'mountains of ignorance': 15,
}

HOUR = 3600 * 1000
NOW = int(time.time() * 1000)


def chapter(n, C, Q, summary, why, objectives, parent, nxt, minutes):
    uid = 'unit-ptb-c%02d' % n
    path = 'content/phantom-tollbooth-c%02d.json' % n
    title = 'The Phantom Tollbooth · Ch. %d: %s' % (n, TITLES[n])
    errs = []
    assert 5 <= len(C) <= 7, (n, 'cards', len(C))
    assert 6 <= len(Q) <= 8, (n, 'questions', len(Q))
    assert sum(1 for c in C if c['term'].startswith('Ponder:')) == 1, (n, 'ponder')
    for c in C:
        c['from'] = 'added'
        if not c['def'].startswith('**'): errs.append('%s: def not bold-first' % c['id'])
    for x in Q:
        x['from'] = 'added'
        if len(x['opts']) != 4 or len(set(x['opts'])) != 4: errs.append('%s: opts' % x['id'])
        if not (0 <= x['ans'] < 4): errs.append('%s: ans' % x['id'])
        if x['kind'] == 'order' and x['ans'] != 0: errs.append('%s: order ans' % x['id'])
        if not (3 <= len(x['steps']) <= 6): errs.append('%s: steps' % x['id'])
        if not x['ex']['main'].startswith('**'): errs.append('%s: ex.main' % x['id'])
        blob = ' '.join([x['q'], x['hint'], x['ex']['main'], x['ex']['tip']] + x['steps'] + x['opts'])
        if POSREF.search(blob): errs.append('%s: positional reference' % x['id'])
        if re.match(r'^(the|that|this) same\b', x['q'], re.I): errs.append('%s: back-reference' % x['id'])
        # A stem never contains its own answer.
        if x['kind'] == 'mc' and x['opts'][x['ans']].lower() in x['q'].lower():
            errs.append('%s: stem contains its answer' % x['id'])
    assert len({x['lv'] for x in Q}) == 3, (n, 'levels')
    assert not errs, errs
    _balance(Q)
    unit = {
        'id': uid, 'type': 'unit', 'updatedAt': NOW - 3 * HOUR,
        'classId': 'english', 'quarter': 2, 'status': 'draft', 'book': True,
        'libv': 1, 'round': len(Q), 'title': title,
        'srcName': 'The Phantom Tollbooth, chapter %d' % n,
        'source': 'The Phantom Tollbooth (Norton Juster), chapter review — chapter %d' % n,
        'summary': {'text': summary, 'from': 'added'},
        'why': {'text': why, 'from': 'added'},
        'objectives': [{'text': t, 'from': 'added'} for t in objectives],
        'parentNote': {'text': parent, 'from': 'added'},
        'nextUp': {'text': nxt, 'minutes': minutes, 'from': 'added'},
        'cards': C, 'questions': Q,
    }
    blob = json.dumps({k: v for k, v in unit.items() if k != 'title'}, ensure_ascii=False).lower()
    hits = [t for t, ch in FIRST.items() if ch > n and re.search(r'(?<![a-z])' + re.escape(t) + r'(?:s|es)?(?![a-z])', blob)]
    assert not hits, ('chapter %d reaches past itself' % n, hits)
    later = [m for m in range(n + 1, 23) if re.search(r'(chapter|ch\.)\s*%d\b' % m, blob)]
    assert not later, ('chapter %d names a later chapter' % n, later)
    assert '!' not in blob, ('exclamation mark', n)
    for brit in ('colour', 'favourite', 'realise', 'apologise', 'grey', 'behaviour', 'neighbour'):
        assert brit not in blob, ('British spelling', n, brit)
    io.open(os.path.join(REPO, path), 'w', encoding='utf-8').write(
        json.dumps({'v': 4, 'records': {uid: unit}}, ensure_ascii=False, indent=1))
    lv = [sum(1 for x in Q if x['lv'] == l) for l in (1, 2, 3)]
    print('%-30s %d cards · %d questions %s' % (path.split('/')[-1], len(C), len(Q), lv))


def NOTE(extra):
    return ("Built from the novel itself: there is no class material for The Phantom Tollbooth "
            "in Drive, so every card and question is a study suggestion, written in plain "
            "words and paraphrased rather than quoted. It stops at the end of this chapter and "
            "gives away nothing later, so it is safe to approve once she has read this far. "
            + extra)


# =================================================================== ch. 1
C, Q = [], []
card(C, 'Milo',
     "**A boy who is bored by almost everything and cannot see the point of any of it.**\n"
     "• At school he wishes he were out, and once out he wishes he were back in.\n"
     "• He thinks trying to learn things is a waste of time.",
     "He is not lazy so much as not paying attention to anything.")
card(C, 'The package',
     "**An enormous box that turns up in Milo's room one afternoon, holding a tollbooth he has to put together himself.**\n"
     "• It comes with a map, coins for paying tolls, warning signs and a book of rules.\n"
     "• Nobody explains who sent it.",
     "A present nobody admits to sending.")
card(C, 'Tollbooth',
     "**A booth on a road where drivers pay a small fee, called a toll, before they may go on.**\n"
     "• Milo has to drop in a coin before he can drive through his.\n"
     "• The title calls it a phantom, a word for something ghostly or not quite real.",
     "Pay first, then the road opens.")
card(C, 'The map and Dictionopolis',
     "**The map shows places Milo has never heard of, and he picks Dictionopolis without much of a reason.**\n"
     "• Look inside the name and you find the word dictionary.\n"
     "• Polis is an old Greek word for city.",
     "Dictionary + city.")
card(C, 'Through the tollbooth',
     "**Milo drives through the tollbooth in his own small toy car, and his room disappears behind him.**\n"
     "• He finds himself on a road in a strange country.\n"
     "• The trip begins only because, for once, he does something.",
     "One coin, one small car, one new road.")
card(C, 'Ponder: what will the trip cost?',
     "**A tollbooth is a gate you pay to go through.**\n"
     "• What might Milo have to 'pay' on this trip, besides a coin?\n"
     "• Have you ever been bored somewhere that later turned out to be interesting?",
     "No wrong answers. Come back to this one after a few more chapters.")

q(Q, 1, "At the start of the book, how does Milo feel about most things?",
  ["Bored, and unable to see the point of them", "Excited, but too busy to try them all",
   "Scared of anything he has never tried", "Angry that nobody lets him choose"], 0,
  "Think about what he does when school ends.",
  ["The book opens by describing Milo's mood, not his adventures.",
   "Nothing seems worth doing to him, inside school or out.",
   "He even thinks learning is a waste of time.",
   "So the answer is that he is bored and cannot see the point."],
  "**He is bored and sees no point in anything.** That is the problem the whole trip is set up to work on.",
  "A character's problem in chapter 1 is often what the story will try to change.")
q(Q, 1, "What does Milo find waiting in his room one afternoon?",
  ["A tollbooth he has to put together", "A letter inviting him to a palace",
   "A new bicycle with a note attached", "A box of books from his school"], 0,
  "It comes in a very large package.",
  ["Milo comes home and finds an enormous package in his room.",
   "Inside are pieces to build, plus a map, coins, signs and a rule book.",
   "The pieces make a booth where drivers pay to go through.",
   "It is a tollbooth he has to put together himself."],
  "**A tollbooth, in pieces.** It arrives with a map and coins, which is everything he needs to set off somewhere.",
  "Notice that nothing happens until Milo decides to build it.")
q(Q, 2, "Why does Milo choose Dictionopolis as the place to go?",
  ["He has no strong reason, so he picks it", "His teacher told him he had to visit it",
   "It is the only city drawn on the map", "The rule book says to go there first"], 0,
  "Remember how much Milo cares about anything at this point.",
  ["The map shows many places Milo has never heard of.",
   "He is not excited about any of them.",
   "So he picks one without much thought.",
   "He chooses Dictionopolis for no strong reason at all."],
  "**He has no real reason.** Even his choice of where to go shows how little he cares, which makes it worth watching whether that changes.",
  "Small choices can show a character's mood as clearly as big ones.")
q(Q, 2, "The city name Dictionopolis hides a familiar word. Which word, and what does it suggest the city is about?",
  ["Dictionary, so it is probably about words", "Dictator, so it is probably ruled harshly",
   "Direction, so it is probably about maps", "Dice, so it is probably about playing games"], 0,
  "Cover up the ending and look at the first part of the name.",
  ["Split the name: Diction and opolis.",
   "Polis is an old Greek word for city.",
   "Diction, the start of the name, is also the start of dictionary.",
   "A dictionary is full of words, so the city is probably about words."],
  "**Dictionary, so it is probably a city of words.** The author builds jokes into names, and reading them closely tells you where the story is headed.",
  "When a name in this book looks odd, take it apart. It is usually a clue.")
q(Q, 3, "At school Milo wishes he were out, and once out he wishes he were back in. What does that pattern show about him?",
  ["Wherever he is, he is not paying attention", "He secretly likes school more than home",
   "He is worried about missing his friends", "He is trying hard to upset his parents"], 0,
  "If no place satisfies him, is the problem the place?",
  ["Milo is unhappy in school and unhappy out of it.",
   "If every place bores him, the places are not really the problem.",
   "The problem is how he looks at wherever he is.",
   "He is not paying attention to where he is."],
  "**Wherever he is, he is not really there.** His boredom comes from not noticing, which is something a person can change.",
  "When someone is unhappy everywhere, look at the person, not the places.")
q(Q, 2, "How does Milo get from his room to the strange new road?",
  ["He drives his toy car through after paying a coin", "He walks through after reading the rules aloud",
   "He falls asleep and wakes up on the road", "He climbs out a window behind the booth"], 0,
  "He uses one of the coins that came in the box.",
  ["Milo builds the tollbooth and chooses a place on the map.",
   "He gets into his own small toy car.",
   "He drops a coin in and drives through the booth.",
   "On the other side, he is on a road in a strange country."],
  "**He drives his toy car through and pays a coin.** The trip starts with one small action, which is more than Milo has bothered to do in a long time.",
  "A toy car that suddenly works is the first hint that this is no ordinary road.")
q(Q, 2, "Put these events from chapter 1 in order.",
  ["Milo comes home from school with nothing he wants to do",
   "He finds an enormous package waiting in his room",
   "He builds the tollbooth and picks a place on the map",
   "He drives through the tollbooth and the room disappears"], 0,
  "Bored first, then the box, then the building, then the trip.",
  ["The chapter starts with Milo coming home bored.",
   "Then he finds the package in his room.",
   "He puts the tollbooth together and chooses Dictionopolis.",
   "Last, he drives through and finds himself somewhere new."],
  "**Bored, package, building, drive.** The chapter moves from doing nothing to doing something, one step at a time.",
  "Putting events in order is a quick way to check you followed the chapter.", kind='order')
chapter(1, C, Q,
        "Chapter 1 of The Phantom Tollbooth: Milo is bored by everything and sees no point in learning. "
        "One afternoon he finds an enormous package in his room holding a tollbooth to put together, with a map, "
        "coins and a rule book. He picks Dictionopolis on the map, drives his toy car through the booth, and finds "
        "himself on a road in a strange country.",
        "The first chapter sets up the problem the whole book works on: a boy who is bored because he has "
        "stopped paying attention. It also shows you how this author writes, with jokes hidden in names.",
        ["Describe Milo's mood at the start and explain what causes it.",
         "Retell how Milo gets from his room to the new road, in order.",
         "Take apart the name Dictionopolis and explain what it hints at."],
        NOTE("This chapter is gentle and has nothing upsetting in it. The idea worth a word at dinner is "
             "Milo's boredom: he is bored everywhere, which suggests the problem is how he looks at things, "
             "not the things themselves. The ponder card is worth coming back to later in the book."),
        "Read chapter 1, then go through the cards once and take the quiz.", 10)

# =================================================================== ch. 2
C, Q = [], []
card(C, 'Expectations',
     "**The first place Milo reaches: the place you always pass through before you get where you are going.**\n"
     "• It is a pun, because you always have expectations before anything happens.\n"
     "• Some people, he is told, never get beyond it.",
     "You expect things before they happen.")
card(C, 'The Whether Man',
     "**A chatty man who cares more about WHETHER there will be weather than about what the weather will be.**\n"
     "• Whether and weather sound alike but mean different things.\n"
     "• He talks in circles and is no real help with directions.",
     "Not the weather man. The whether man.")
card(C, 'The Doldrums',
     "**A gray, dull place where nothing ever happens and thinking is against the law.**\n"
     "• Milo drifts in because he stops paying attention.\n"
     "• In everyday speech, being in the doldrums means feeling stuck and low.",
     "Dull, slow, stuck.")
card(C, 'The Lethargarians',
     "**Small creatures who live in the Doldrums and spend every day doing nothing, on a careful schedule.**\n"
     "• They nap, daydream and put things off.\n"
     "• Their name comes from lethargy, which means having no energy.",
     "Lethargy + -arian: people of no energy.")
card(C, 'Tock the watchdog',
     "**A dog with a large alarm clock built into his body, who comes to get Milo out of the Doldrums.**\n"
     "• Most watchdogs guard a house. Tock guards time, like a watch.\n"
     "• He is upset to hear Milo say he is killing time.",
     "A watch + a dog.")
card(C, 'The way out',
     "**Milo gets out of the Doldrums by starting to think again.**\n"
     "• He got in by not thinking, so thinking is the way out.\n"
     "• As soon as he thinks, the car starts to move.",
     "Stop thinking, get stuck. Start thinking, get going.")
card(C, 'Ponder: your own Doldrums',
     "**Everyone drifts into the Doldrums sometimes.**\n"
     "• When does your mind go gray and stop noticing things?\n"
     "• What gets you thinking again?",
     "No wrong answers. Think of a real afternoon.")

q(Q, 1, "What does the Whether Man care about most?",
  ["If there will be any weather at all", "Exactly how hot tomorrow will be",
   "Which road leads to the nearest city", "Who is allowed to enter the town"], 0,
  "His name sounds like weather, but it is spelled differently.",
  ["Say his title out loud: it sounds like weather man.",
   "But it is spelled whether, as in whether or not.",
   "So he is less interested in rain or sun than in whether there will be weather.",
   "He cares most about if there will be any weather at all."],
  "**If there will be weather at all.** The joke is two words that sound the same with different meanings, which is called a homophone.",
  "Whether and weather are homophones. Watch for more of them in this book.")
q(Q, 2, "Why does Milo end up in the Doldrums?",
  ["He stops paying attention and drifts off", "He follows a sign promising a shortcut",
   "The Whether Man sends him there on purpose", "His car runs out of fuel at the border"], 0,
  "Think about what is against the law there.",
  ["After leaving the Whether Man, Milo keeps driving.",
   "His mind wanders and he stops noticing where he is going.",
   "That is how he ends up somewhere gray and dull.",
   "He got there by not paying attention."],
  "**He stops paying attention.** The Doldrums are what happens when you stop thinking, so drifting in that way fits the place exactly.",
  "The way a character gets into trouble often tells you how they will get out of it.")
q(Q, 1, "In the Doldrums, which of these is against the law?",
  ["Thinking", "Running", "Singing", "Sleeping"], 0,
  "It is exactly what Milo needs to do to leave.",
  ["The Doldrums are a place where nothing ever happens.",
   "The Lethargarians spend their days doing nothing.",
   "Doing nothing is easiest if nobody uses their mind.",
   "So thinking is against the law."],
  "**Thinking.** A place built on doing nothing has to forbid the one thing that gets you moving.",
  "Sleeping is not banned at all. Napping is part of the Lethargarians' day.")
q(Q, 2, "Tock is called a watchdog. What makes that name a joke?",
  ["He has a clock in him and guards time", "He guards a gate and barks at visitors",
   "He watches over a farmer's sheep", "He watches the sky and warns of storms"], 0,
  "What do you wear on your wrist to tell the time?",
  ["A watchdog is usually a dog that guards a house.",
   "A watch is also something that tells the time.",
   "Tock has a large clock built into his body.",
   "So he is a watch-dog in both senses: he guards time."],
  "**He has a clock and guards time.** One word, two meanings, and the author uses both at once.",
  "This book is full of words with two meanings at the same time.")
q(Q, 3, "When Milo says he is 'killing time,' Tock is upset. Why does that phrase bother him?",
  ["To him, time is precious and wasting it is bad", "He thinks Milo is planning to hurt somebody",
   "He is late and has no time to talk", "He does not understand the words Milo used"], 0,
  "Tock's whole job is guarding something.",
  ["Killing time is an everyday phrase for passing time with nothing to do.",
   "Tock is a watchdog whose job is looking after time.",
   "To him, time is valuable, so wasting it is bad enough.",
   "Killing it sounds even worse to a dog who guards it."],
  "**Time matters to him, and wasting it is bad enough.** The book takes an everyday phrase at its word, and suddenly it sounds terrible.",
  "Try saying other time phrases, like 'spending time,' and notice what they suggest.")
q(Q, 2, "How do Milo and Tock get out of the Doldrums?",
  ["Milo starts to think, and the car moves", "Tock pulls the car out with a long rope",
   "The Lethargarians push them out of town", "They wait until the gray fog lifts"], 0,
  "He got in by doing the opposite.",
  ["Milo drifted into the Doldrums by not thinking.",
   "Tock tells him the way out must be the opposite.",
   "Milo starts to think about all sorts of things.",
   "As he does, the car begins to move again."],
  "**Milo starts thinking, and the car moves.** If not thinking got him stuck, thinking is what gets him unstuck.",
  "This idea will be useful far outside this book.")
q(Q, 3, "The chapter is called Beyond Expectations. What two meanings can that title have?",
  ["Past the town, and better than anyone hoped", "Past the town, and far behind schedule",
   "A road sign, and the name of a song", "A place on the map, and a type of weather"], 0,
  "One meaning is about a place. The other is an everyday saying.",
  ["Expectations is the name of the first place Milo visits.",
   "Going beyond it means driving past it.",
   "In everyday speech, beyond expectations means better than anyone hoped.",
   "So the title means both at once."],
  "**Past the town, and better than hoped.** The title is a pun, the same kind of joke as Whether and watchdog.",
  "Read every chapter title in this book twice. Most of them are puns.")
q(Q, 2, "Put these events from chapter 2 in order.",
  ["Milo meets the Whether Man in Expectations",
   "Milo drifts into a gray, dull place",
   "Tock arrives and tells Milo off",
   "Milo starts thinking and the car moves"], 0,
  "Town, then the gray place, then the dog, then the way out.",
  ["First Milo reaches Expectations and meets the Whether Man.",
   "Then his mind drifts and he ends up in the Doldrums.",
   "Tock arrives, upset that Milo is killing time.",
   "Milo starts to think, and they get moving again."],
  "**Whether Man, Doldrums, Tock, thinking.** Milo gets stuck by not thinking and unstuck by thinking.",
  "Notice that Milo needs help from Tock, but does the thinking himself.", kind='order')
chapter(2, C, Q,
        "Chapter 2 of The Phantom Tollbooth: Milo reaches Expectations and meets the Whether Man, who talks in "
        "circles. Driving on without paying attention, Milo drifts into the Doldrums, a gray place where the "
        "Lethargarians do nothing and thinking is against the law. Tock, a watchdog with a clock in his body, "
        "arrives and shows him the way out: start thinking.",
        "This is where the book's main joke starts working: words that sound alike or carry two meanings. "
        "It also gives Milo his first real lesson, that not thinking gets you stuck.",
        ["Explain the jokes in the names Whether Man and watchdog.",
         "Explain how Milo gets into the Doldrums and how he gets out.",
         "Explain the two meanings of the chapter title."],
        NOTE("Nothing upsetting here. The idea most worth talking about is the Doldrums: Milo gets stuck by "
             "not thinking and gets out by thinking. The puns (whether and weather, watchdog, killing time) "
             "are the main thing to get used to, since the rest of the book is built from them."),
        "Read chapter 2, then the cards once and the quiz.", 10)

# =================================================================== ch. 3
C, Q = [], []
card(C, 'Dictionopolis',
     "**The city of words, where Milo and Tock arrive at last.**\n"
     "• Its name comes from dictionary, plus polis, an old Greek word for city.\n"
     "• Words here are treated like things you can buy.",
     "Dictionary + city.")
card(C, 'The Word Market',
     "**A busy outdoor market where stalls sell words, the way a farm market sells fruit.**\n"
     "• Shoppers pick out the words they want to use.\n"
     "• It turns language into something you can hold.",
     "A farmers' market, but the crop is words.")
card(C, "The king's five advisers",
     "**The Duke of Definition, the Minister of Meaning, the Earl of Essence, the Count of Connotation and the Undersecretary of Understanding.**\n"
     "• Every title is about what words mean.\n"
     "• Each greets Milo with a different word for the same thing.",
     "Five fancy titles, one subject: meaning.")
card(C, 'Synonyms',
     "**Words that mean the same thing, or nearly the same thing.**\n"
     "• The advisers never say anything once when they can say it five ways.\n"
     "• Hello, greetings and welcome are synonyms.",
     "Same meaning, different word.")
card(C, 'Connotation',
     "**The feeling or idea a word carries along with its plain meaning.**\n"
     "• Thrifty and stingy both mean careful with money, but only one sounds like a compliment.\n"
     "• One adviser is the Count of Connotation.",
     "The extra flavor a word carries.")
card(C, 'Ponder: a word worth buying',
     "**In Dictionopolis you can buy words.**\n"
     "• If you could buy one word, which would you choose?\n"
     "• What would you use it for?",
     "No wrong answers. Pick a word you like the sound of.")

q(Q, 1, "In the market in Dictionopolis, what is sold at the stalls?",
  ["Words", "Numbers", "Clocks", "Maps"], 0,
  "Think about where the city's name comes from.",
  ["Dictionopolis is named after the dictionary.",
   "A dictionary is a book of words.",
   "The city's market sells what the city is about.",
   "The stalls sell words."],
  "**Words.** The city treats words like goods at a market, to be picked out with care.",
  "Imagine choosing a word the way you choose an apple.")
q(Q, 2, "The five advisers greet Milo, and each one uses a different word for hello. What are those words to one another?",
  ["Synonyms", "Opposites", "Homophones", "Numbers"], 0,
  "They all mean the same thing.",
  ["Each adviser says hello in a different way.",
   "The words are different, but the meaning is the same.",
   "Words that mean the same thing have a name.",
   "They are synonyms."],
  "**Synonyms.** The advisers can never say one word when five will do, which is the joke.",
  "Opposites are called antonyms. Synonyms are the reverse: same meaning.")
q(Q, 1, "Which of these is NOT one of the king's five advisers Milo meets?",
  ["The Baron of Numbers", "The Duke of Definition", "The Minister of Meaning", "The Count of Connotation"], 0,
  "Every real adviser's title is about words.",
  ["The five advisers all have titles about words and meaning.",
   "Definition, meaning and connotation are all about words.",
   "Numbers are not about words at all.",
   "So the Baron of Numbers is not one of them."],
  "**The Baron of Numbers.** In the city of words, every adviser's title is about what words mean, and numbers have no place.",
  "With a NOT question, check each option rather than picking the first that looks odd.")
q(Q, 3, "What do all five advisers' titles have in common?",
  ["Each one is about what words mean", "Each one is a type of soldier",
   "Each one is named for a far place", "Each one is a kind of number"], 0,
  "Look at the last word of each title.",
  ["The titles end in Definition, Meaning, Essence, Connotation and Understanding.",
   "A definition explains what a word means.",
   "Meaning, essence, connotation and understanding are all about meaning too.",
   "So each title is about what words mean."],
  "**Each one is about meaning.** The author picked grand titles and filled them with words about words, which suits the city.",
  "When a list in this book seems random, look for what the items share.")
q(Q, 2, "What is the connotation of a word?",
  ["The feeling a word carries with it", "The way a word is spelled aloud",
   "The number of letters in a word", "The language a word came from"], 0,
  "Think of thrifty and stingy.",
  ["Thrifty and stingy both mean careful with money.",
   "But thrifty sounds like praise and stingy sounds like an insult.",
   "That extra feeling is not the plain meaning.",
   "It is the connotation."],
  "**The feeling a word carries.** Two words can share a meaning and still feel very different.",
  "The plain meaning of a word is called its denotation.")
q(Q, 3, "Why might a city sell words at a market the way other towns sell fruit?",
  ["To show words have value and need choosing", "Because nobody in the city may speak",
   "Because the city has run out of food", "To show that words are cheap and easy"], 0,
  "What do you do with fruit before you buy it?",
  ["At a fruit market, you look closely and pick the best.",
   "Selling words the same way means treating them as valuable.",
   "It suggests you should choose words carefully.",
   "So the market shows that words have value and need choosing."],
  "**Words have value and are worth choosing well.** The market turns an idea into a picture you can see.",
  "This book often turns an idea into a real place.")
chapter(3, C, Q,
        "Chapter 3 of The Phantom Tollbooth: Milo and Tock reach Dictionopolis, the city of words. In its great "
        "market, words are sold at stalls like fruit. Five of the king's advisers greet Milo, each with a grand "
        "title about meaning, and each saying the same thing with a different word.",
        "This chapter shows you the city at the center of the first half of the book, and it introduces "
        "two useful word ideas: synonyms and connotation.",
        ["Explain what the Word Market sells and what that shows about the city.",
         "Define synonym and connotation, with an example of each.",
         "Explain what the advisers' titles have in common."],
        NOTE("Nothing upsetting here. The two word ideas, synonym and connotation, are genuinely useful in "
             "school. A quick game at dinner: pick a word and see how many synonyms the family can find, "
             "the way the advisers do."),
        "Read chapter 3, then the cards once and the quiz.", 10)

# =================================================================== ch. 4
C, Q = [], []
card(C, 'The Spelling Bee',
     "**A large bee who can spell any word, and who spells many of the words he says.**\n"
     "• His name is a pun, since a spelling bee is also a spelling contest.\n"
     "• He is very proud of his spelling.",
     "A bee that spells, at a spelling bee.")
card(C, 'The Humbug',
     "**A large, beetle-like bug who boasts and talks big but knows much less than he claims.**\n"
     "• He likes to brush off other people's ideas as nonsense.\n"
     "• He and the Spelling Bee take an instant dislike to each other.",
     "All buzz, very little honey.")
card(C, 'Humbug, the word',
     "**An old English word for nonsense, or for someone who is a fake.**\n"
     "• It was a real word long before this book.\n"
     "• The character's name tells you what to expect from him.",
     "A name that warns you.")
card(C, 'Balderdash',
     "**Nonsense.**\n"
     "• The Humbug's favorite way to dismiss what someone else says.\n"
     "• Using it is a way to sound clever without giving a reason.",
     "Balderdash is a fancy way to say rubbish.")
card(C, 'The confusion',
     "**The Humbug and the Spelling Bee quarrel, fight, and crash into the market stalls.**\n"
     "• Words spill everywhere and get mixed up.\n"
     "• That mess is the confusion in the chapter title.",
     "Two show-offs, one wrecked market.")
card(C, 'Ponder: knowing or showing off?',
     "**The Spelling Bee knows a lot and says so. The Humbug knows little and says even more.**\n"
     "• How can you tell when someone really knows something?\n"
     "• Is it possible to know a lot and still be annoying about it?",
     "No wrong answers. Think of what each one does, not just what they say.")

q(Q, 1, "What can the Spelling Bee do?",
  ["Spell any word", "Count any number", "Sing any song", "Fly to any city"], 0,
  "The answer is in his name.",
  ["His name is the Spelling Bee.",
   "He is proud of one skill above all.",
   "He spells words out as he talks.",
   "He can spell any word."],
  "**He can spell any word.** It is the one thing he is proudest of.",
  "His name tells you his talent, which is often true of names in this book.")
q(Q, 2, "The Spelling Bee is an actual bee. Why is that a joke?",
  ["A spelling bee is also a spelling contest", "Bees make honey and he talks very sweetly",
   "Bees sting, and he is mean to everyone", "Bees live in hives, and he lives in a library"], 0,
  "Think of a school event where students spell words aloud.",
  ["At many schools, students compete in a spelling bee.",
   "In that phrase, bee means a contest, not an insect.",
   "The book makes the bee a real insect who spells.",
   "So the joke is that a spelling bee is also a spelling contest."],
  "**A spelling bee is also a contest.** The book takes a phrase and makes it literally true, a trick it uses again and again.",
  "When a character is named after a phrase, ask what the phrase usually means.")
q(Q, 2, "Long before this book, humbug was a real English word. What does it mean?",
  ["Nonsense, or a person who is a fake", "A small insect that hums as it flies",
   "A shy and very quiet kind of beetle", "A loyal friend who never lets you down"], 0,
  "Think about how the Humbug talks.",
  ["The Humbug boasts and talks big.",
   "Much of what he says turns out to be empty.",
   "The old word humbug fits that exactly.",
   "It means nonsense, or a person who is a fake."],
  "**Nonsense, or a fake.** His name is a warning about him, if you know the word.",
  "Authors often choose character names that hint at what the character is like.")
q(Q, 3, "Why does the name Humbug suit the character?",
  ["He acts important but says little of value", "He hums to himself when he gets nervous",
   "He is the smallest creature in the market", "He is the best speller in Dictionopolis"], 0,
  "Compare what he says with what he knows.",
  ["A humbug is a fake, or a source of nonsense.",
   "The Humbug talks big and boasts.",
   "But his words carry little real knowledge.",
   "So he acts important but says little of value."],
  "**He acts important but says little of value.** His name and his behavior match, which makes him easy to read.",
  "Keep an eye on whether the Humbug's actions ever match his talk.")
q(Q, 2, "What causes the confusion in the market?",
  ["The Humbug and the Spelling Bee fight", "A sudden storm blows the stalls over",
   "The king closes the market without warning", "Milo crashes his car into a cart"], 0,
  "Two characters cannot stand each other.",
  ["The Spelling Bee and the Humbug take an instant dislike to each other.",
   "Their argument turns into a real fight.",
   "They crash into the stalls, and words spill everywhere.",
   "The fight between them causes the confusion."],
  "**The Humbug and the Spelling Bee fight.** Two show-offs trying to beat each other wreck the market for everyone.",
  "Arguments in this book tend to make a mess for people who had nothing to do with them.")
q(Q, 1, "The Humbug likes to call things balderdash. What does balderdash mean?",
  ["Nonsense", "Wonderful", "Dangerous", "Delicious"], 0,
  "It is how he dismisses other people's ideas.",
  ["The Humbug says balderdash when he disagrees.",
   "He uses it to brush an idea aside.",
   "To brush something aside, you call it silly or untrue.",
   "Balderdash means nonsense."],
  "**Nonsense.** It sounds clever, but it is just a way of dismissing someone without a reason.",
  "Calling something nonsense is not the same as showing it is wrong.")
chapter(4, C, Q,
        "Chapter 4 of The Phantom Tollbooth: in the Word Market, Milo meets the Spelling Bee, a bee who can "
        "spell any word, and the Humbug, a boastful beetle-like bug. The two take an instant dislike to each "
        "other, start to fight, and crash into the stalls, spilling words everywhere.",
        "Two new characters arrive who will matter a great deal, and both of their names are jokes with "
        "real meanings. The chapter also asks a good question: what is the difference between knowing "
        "something and showing off?",
        ["Explain the joke in the name Spelling Bee.",
         "Define humbug and balderdash, and explain why the Humbug's name suits him.",
         "Explain what causes the confusion in the market."],
        NOTE("Nothing upsetting here; the fight is slapstick. The thing to know is that humbug and balderdash "
             "are real old English words, both meaning nonsense, and they tell you what to expect from the "
             "Humbug. The ponder card, about knowing versus showing off, is a good one to talk over."),
        "Read chapter 4, then the cards once and the quiz.", 10)

# =================================================================== ch. 5
C, Q = [], []
card(C, 'Officer Shrift',
     "**A policeman who is very short and very wide, and quick to blame.**\n"
     "• He blames Milo and Tock for the mess in the market.\n"
     "• He hears the case and decides it himself, in almost no time.",
     "Short in height, short in patience.")
card(C, 'Short shrift',
     "**An old phrase meaning quick, careless treatment, with almost no attention paid.**\n"
     "• Officer Shrift is short, and the hearing he gives Milo is short too.\n"
     "• The chapter title is a pun on both.",
     "To give someone short shrift is to brush them off.")
card(C, 'Six million years',
     "**The prison sentence Shrift gives Milo and Tock, far longer than any life.**\n"
     "• The number is ridiculous on purpose.\n"
     "• It shows how unfair the whole hearing is.",
     "A sentence that could never be served.")
card(C, 'Blamed for someone else\'s mess',
     "**Milo and Tock end up punished for a mess they did not start.**\n"
     "• Nobody listens to their side of what happened.\n"
     "• Fair treatment means hearing both sides before deciding.",
     "Blame without listening is not justice.")
card(C, 'The dungeon',
     "**A dark prison under the city, where Shrift takes Milo and Tock to begin their sentence.**\n"
     "• The trip has gone badly wrong for the first time.\n"
     "• It is a strange place to find in a city of words.",
     "Down the stairs, into the dark.")
card(C, 'Ponder: was it fair?',
     "**Milo did not start the fight, but he was the one locked up.**\n"
     "• What should Officer Shrift have done before deciding?\n"
     "• Have you ever been blamed for something you did not do?",
     "No wrong answers. Think about what a fair hearing needs.")

q(Q, 1, "Who arrests Milo and Tock after the mess in the market?",
  ["Officer Shrift", "The Duke of Definition", "The Spelling Bee", "The Whether Man"], 0,
  "He is a policeman, and the chapter is named after him.",
  ["After the stalls are wrecked, a policeman arrives.",
   "He is very short and very wide.",
   "He blames Milo and Tock for the mess.",
   "He is Officer Shrift."],
  "**Officer Shrift.** He arrives after the fight and pins the blame on the newcomers.",
  "The chapter title is built from his name.")
q(Q, 2, "Short shrift is an old English phrase. What does it mean?",
  ["Quick, careless treatment", "A long and careful trial", "A small, friendly gift", "A short rest after work"], 0,
  "Think about how much time Shrift spends on the case.",
  ["To give someone short shrift is an everyday phrase.",
   "It describes how someone is treated.",
   "It means paying them almost no attention.",
   "It means quick, careless treatment."],
  "**Quick, careless treatment.** That is exactly what Milo gets from Officer Shrift.",
  "You might hear that someone's idea was given short shrift, meaning it was brushed aside.")
q(Q, 3, "Why is the chapter title Short Shrift a double joke?",
  ["Shrift is short, and so is the hearing he gives", "Shrift is tall, and the hearing goes on for hours",
   "Shrift is kind, and he lets Milo go quickly", "Shrift is new, and he forgets the rules"], 0,
  "Look at the officer's height and at how long the case takes.",
  ["Officer Shrift is very short in height.",
   "He also decides the case in almost no time.",
   "Short shrift means quick, careless treatment.",
   "So the title describes both his size and his hearing."],
  "**He is short, and so is the hearing.** The author found a phrase that fits the character twice.",
  "Look for titles in this book that mean two things at once.")
q(Q, 1, "What sentence does Officer Shrift give Milo and Tock?",
  ["Six million years in prison", "One night in a palace tower",
   "A fine of six market coins", "A week of sweeping the market"], 0,
  "The number is far too big to be real.",
  ["Shrift decides the case himself.",
   "He chooses a prison sentence.",
   "It is far longer than anyone could ever live.",
   "It is six million years."],
  "**Six million years.** The number is absurd on purpose, to show how unfair the hearing is.",
  "When a number in a story is impossible, the author is usually making a point.")
q(Q, 3, "What does a six-million-year sentence for a market mess suggest about Shrift's idea of justice?",
  ["It is wildly unfair and does not fit the crime", "It is strict but exactly what the law says",
   "It is kind, since he could have done worse", "It is fair because Milo admitted everything"], 0,
  "Compare the size of the punishment with the size of the mess.",
  ["The mess was wrecked stalls and spilled words.",
   "Milo and Tock did not even start the fight.",
   "Six million years is longer than any life.",
   "So the punishment does not fit the crime at all."],
  "**It is wildly unfair.** Justice means a punishment that fits what happened, decided after hearing both sides. Shrift does neither.",
  "A fair punishment matches the wrong that was done.")
q(Q, 2, "Why are Milo and Tock in trouble in this chapter?",
  ["They are blamed for the mess in the market", "They drove into the city with no permission",
   "They took words from a stall without paying", "They were found asleep inside the palace"], 0,
  "Think back to what happened right before Shrift arrived.",
  ["Two characters fought and crashed into the market stalls.",
   "Words spilled everywhere.",
   "When Shrift arrives, Milo and Tock are the ones blamed.",
   "They are in trouble for a mess they did not start."],
  "**They are blamed for the market mess.** That is what makes it unfair: they did not start it.",
  "Keep track of who actually caused a problem and who ends up paying for it.")
chapter(5, C, Q,
        "Chapter 5 of The Phantom Tollbooth: after the market is wrecked, Officer Shrift, a very short and very "
        "wide policeman, blames Milo and Tock. He decides the case himself in almost no time, sentences them to "
        "six million years in prison, and takes them down to the dungeon.",
        "The chapter is a lesson in what fairness is not. It also teaches a real phrase, short shrift, "
        "through a character built to match it.",
        ["Define short shrift and explain the double joke in the title.",
         "Explain why the sentence is unfair.",
         "Describe what a fair hearing would have needed."],
        NOTE("This chapter ends with Milo and Tock in a dungeon, which is played for comedy and is not "
             "frightening. The idea worth a word is fairness: Milo is punished for a mess he did not start, "
             "after a hearing that does not listen to him. The phrase short shrift is worth learning."),
        "Read chapter 5, then the cards once and the quiz.", 10)

# =================================================================== ch. 6
C, Q = [], []
card(C, 'Faintly Macabre',
     "**An old woman in the dungeon who calls herself the not-so-wicked Which.**\n"
     "• Not a witch: a Which, spelled W-H-I-C-H.\n"
     "• Her job was choosing which words people should use.",
     "Which, not witch.")
card(C, 'Stingy with words',
     "**She grew so careful with words that she stopped letting people use enough of them.**\n"
     "• Choosing words well is good. Hoarding them is not.\n"
     "• Too few words made it hard for anyone to say anything.",
     "A good job, done too much.")
card(C, 'The Kingdom of Wisdom',
     "**The land Faintly's story is about, with two great cities: Dictionopolis for words and Digitopolis for numbers.**\n"
     "• Long ago it was a wild place that a young prince built into a kingdom.\n"
     "• Digit means a single number from 0 to 9.",
     "Words in one city, numbers in the other.")
card(C, 'Azaz and the Mathemagician',
     "**The two brothers who rule the two cities: Azaz rules Dictionopolis and the Mathemagician rules Digitopolis.**\n"
     "• Azaz believes words matter most.\n"
     "• The Mathemagician believes numbers matter most.",
     "One brother for words, one for numbers.")
card(C, 'Rhyme and Reason',
     "**Two princesses, adopted by the old king, whom everyone trusted to settle arguments fairly.**\n"
     "• Asked whether words or numbers matter more, they said both matter equally.\n"
     "• Angry, the brothers banished them to the Castle in the Air.",
     "Two wise sisters who refused to pick a side.")
card(C, 'Castle in the Air',
     "**Where Rhyme and Reason were sent; also a real phrase for a daydream with nothing solid under it.**\n"
     "• Since the princesses left, the kingdom has had no rhyme or reason.\n"
     "• Without rhyme or reason is a real phrase meaning without sense or order.",
     "A castle in the air has no ground under it.")
card(C, 'Ponder: who was right?',
     "**The princesses said words and numbers are equally important.**\n"
     "• Do you agree?\n"
     "• Think of one thing you did today that needed both.",
     "No wrong answers. Try to find a real example.")

q(Q, 1, "What does the old woman in the dungeon call herself?",
  ["The not-so-wicked Which", "The Queen of the Dungeon", "The Keeper of the Keys", "The Last Royal Princess"], 0,
  "It sounds like a word for someone who casts spells.",
  ["Milo and Tock find an old woman in the dungeon.",
   "Her name is Faintly Macabre.",
   "She says she is a Which, spelled W-H-I-C-H, not a witch.",
   "She calls herself the not-so-wicked Which."],
  "**The not-so-wicked Which.** It sounds like witch, but it is about choosing which words to use.",
  "Which and witch sound alike but mean different things, just like whether and weather.")
q(Q, 2, "Faintly Macabre is a Which, not a witch. What was her job?",
  ["Choosing words for people to use", "Casting spells on lost travelers",
   "Guarding the gates of the city", "Teaching numbers to the princes"], 0,
  "Her title is a question word: which one?",
  ["A which-person decides which one.",
   "Faintly worked in the city of words.",
   "So she decided which words should be used and when.",
   "Her job was choosing words for people to use."],
  "**Choosing which words people should use.** Her title is a pun, and it describes her job exactly.",
  "She did her job too strictly, which is how things went wrong.")
q(Q, 2, "What did the two brothers argue about?",
  ["Whether words or numbers matter more", "Which of them should rule both cities",
   "Where to build the Castle in the Air", "Who should be allowed in the market"], 0,
  "Think about what each brother's city is built on.",
  ["One brother rules Dictionopolis, the city of words.",
   "The other rules Digitopolis, the city of numbers.",
   "Each thinks his own subject is the most important.",
   "They argued about whether words or numbers matter more."],
  "**Whether words or numbers matter more.** Each brother thinks his own city's subject is the important one.",
  "An argument where each side only values its own side rarely ends well.")
q(Q, 3, "Why were Rhyme and Reason banished?",
  ["They said words and numbers are equal", "They took one brother's side",
   "They broke one of the kingdom's laws", "They wanted to rule both cities"], 0,
  "Think about what answer neither brother wanted to hear.",
  ["The brothers asked the princesses to settle their argument.",
   "Each brother expected to be told he was right.",
   "The princesses said words and numbers matter equally.",
   "Both brothers were angry, so they banished the princesses."],
  "**They said both matter equally.** It was the fair answer, and neither brother could stand hearing it.",
  "Sometimes the fairest answer is the one nobody in the argument wants.")
q(Q, 3, "People say something happened without rhyme or reason. How does the book play with that phrase?",
  ["With the princesses gone, the land truly has none", "The princesses' names were made up as a joke",
   "Nobody in the kingdom is allowed to write poems", "The brothers banned rhyming words in both cities"], 0,
  "Look at the princesses' names.",
  ["Without rhyme or reason means without sense or order.",
   "The princesses are named Rhyme and Reason.",
   "Since they were sent away, the kingdom has gone without them.",
   "So the kingdom now literally has no Rhyme or Reason."],
  "**With the princesses gone, the land really has no Rhyme or Reason.** The book turns a saying into a real event.",
  "This is the same trick as the Spelling Bee: a phrase made literally true.")
q(Q, 2, "A castle in the air is a real phrase. What does it mean?",
  ["A daydream with nothing solid under it", "A tall tower built on a high hill",
   "A safe place to hide during a storm", "A palace that is hard to keep clean"], 0,
  "What is under a castle that floats in the air?",
  ["A real castle stands on solid ground.",
   "A castle in the air would have nothing underneath it.",
   "People use the phrase for plans or dreams that have no real support.",
   "It means a daydream with nothing solid under it."],
  "**A daydream with nothing solid under it.** The princesses were sent somewhere that sounds like a dream, which fits a kingdom that has lost its sense.",
  "If someone says you are building castles in the air, they mean your plan is not realistic.")
q(Q, 2, "Put these parts of Faintly Macabre's story in order.",
  ["A young prince builds a wild land into a kingdom",
   "Two cities grow up, one of words and one of numbers",
   "The brothers argue over words and numbers",
   "Rhyme and Reason are sent to the Castle in the Air"], 0,
  "Start with the founding, end with the banishment.",
  ["The story begins with a wild land made into a kingdom.",
   "Then two great cities grow, one for words and one for numbers.",
   "The brothers who rule them argue over which matters more.",
   "When the princesses say both, they are banished."],
  "**Kingdom, cities, argument, banishment.** Faintly's story explains how the land got into the mess Milo keeps finding.",
  "A history like this one often explains everything that seems strange in a story so far.", kind='order')
chapter(6, C, Q,
        "Chapter 6 of The Phantom Tollbooth: in the dungeon, Milo meets Faintly Macabre, the not-so-wicked "
        "Which, who once chose which words people could use until she grew too stingy with them. She tells the "
        "history of the Kingdom of Wisdom: two brothers ruling Dictionopolis and Digitopolis, their argument "
        "over whether words or numbers matter more, and the banishment of the princesses Rhyme and Reason to "
        "the Castle in the Air for saying both matter equally.",
        "This is the backstory the rest of the book depends on. It explains why the kingdom feels so muddled "
        "and introduces the two princesses everything is about.",
        ["Explain the pun in the name Which.",
         "Retell Faintly's history of the kingdom in order.",
         "Explain the phrases without rhyme or reason and castle in the air, and how the book uses them."],
        NOTE("Nothing upsetting here. This chapter holds the backstory for the whole book, so it is worth "
             "making sure she has it straight: two brothers, words against numbers, and two princesses "
             "banished for saying both matter equally. The ponder card asks whether she agrees."),
        "Read chapter 6, then the cards once and the quiz.", 12)

# =================================================================== ch. 7
C, Q = [], []
card(C, 'King Azaz the Unabridged',
     "**The ruler of Dictionopolis, who loves words above everything, and the host of a grand banquet.**\n"
     "• An unabridged dictionary is a complete one, with nothing cut out.\n"
     "• So his title says he has every word there is.",
     "Unabridged = nothing left out.")
card(C, 'Eating your words',
     "**At the royal banquet the food is whatever the guests say, so everyone literally eats their words.**\n"
     "• In everyday speech, to eat your words means to take back something you said.\n"
     "• The book makes the saying come true.",
     "Careful what you say. You may have to eat it.")
card(C, 'A light meal',
     "**When Milo suggests something light to eat, the waiters bring platters of actual light.**\n"
     "• Light can mean not heavy, and it can mean brightness.\n"
     "• Same word, two meanings, and the banquet picks the wrong one.",
     "Light as a feather, or light as a lamp.")
card(C, 'A square meal',
     "**When a guest asks for a square meal, plates of squares arrive.**\n"
     "• A square meal usually means a full, healthy one.\n"
     "• The banquet takes it exactly as it is said.",
     "Square as in shape, or square as in solid and fair.")
card(C, 'Taking things literally',
     "**Taking words literally means reading them exactly as they say, not the way people usually mean them.**\n"
     "• Every banquet joke works this way.\n"
     "• Spot one and you can usually spot the rest.",
     "Literal = word for word.")
card(C, 'Ponder: what would you eat?',
     "**At this banquet, you eat whatever you say.**\n"
     "• If your words today were served to you as dinner, what would be on the plate?\n"
     "• Would you choose your words differently?",
     "No wrong answers. Have fun with it.")

q(Q, 1, "Who hosts the royal banquet?",
  ["King Azaz the Unabridged", "Officer Shrift the policeman", "The Whether Man of Expectations", "Faintly Macabre the Which"], 0,
  "He rules the city of words.",
  ["The banquet is held in the palace of Dictionopolis.",
   "Dictionopolis has a king who loves words.",
   "His title is the Unabridged.",
   "The host is King Azaz the Unabridged."],
  "**King Azaz the Unabridged.** The ruler of the city of words hosts a banquet made of words.",
  "His title is itself a joke about dictionaries.")
q(Q, 2, "King Azaz is called the Unabridged. What does that word usually describe?",
  ["A complete dictionary with nothing cut", "A bridge that nobody has ever crossed",
   "A king who has never lost a single war", "A book written for very young readers"], 0,
  "To abridge something is to shorten it.",
  ["To abridge means to shorten.",
   "Un- means not, so unabridged means not shortened.",
   "The word is most often used for dictionaries.",
   "It describes a complete dictionary with nothing cut out."],
  "**A complete dictionary.** For a king of words, being unabridged means he has every word there is.",
  "Ask what un- does to a word: it usually means not.")
q(Q, 2, "In everyday speech, what does it mean to eat your words?",
  ["To take back something you said", "To talk with your mouth full",
   "To repeat a word over and over", "To speak very softly at dinner"], 0,
  "Imagine having to swallow what you said.",
  ["To eat your words is an old saying.",
   "It describes what happens when you said something that turned out wrong.",
   "You have to take it back, which feels like swallowing it.",
   "It means to take back something you said."],
  "**To take back something you said.** At the banquet, the saying becomes real dinner.",
  "This book loves turning sayings into things that really happen.")
q(Q, 3, "Milo suggests something light to eat, and the waiters bring plates of actual light. Why is that funny?",
  ["Light can mean not heavy, or brightness", "Light is the only food the king allows",
   "The palace has no kitchen and no cook", "Milo asked for darkness by mistake"], 0,
  "The word light has more than one meaning.",
  ["Milo means a small meal, one that is not heavy.",
   "But light also means brightness, like a lamp gives off.",
   "The waiters take the word the other way.",
   "The joke is that light can mean not heavy, or brightness."],
  "**Light has two meanings.** Milo meant one, the banquet served the other, and nobody there thinks it is odd.",
  "This kind of joke is called a pun: one word, two meanings.")
q(Q, 2, "What does a square meal usually mean?",
  ["A full, satisfying meal", "A meal of only bread", "A small snack between meals", "A meal eaten very fast"], 0,
  "Square can mean solid and fair, not only a shape.",
  ["Square can mean a shape with four equal sides.",
   "It can also mean solid, proper or fair.",
   "A square meal is a proper, filling one.",
   "So it means a full, satisfying meal."],
  "**A full, satisfying meal.** The banquet serves squares instead, taking the words exactly as they are said.",
  "You may hear grown-ups say they need a square meal after a long day.")
q(Q, 3, "What do the jokes at the royal banquet have in common?",
  ["They take everyday sayings literally", "They are all about numbers and sums",
   "They all make fun of Milo's car", "They are all built from rhymes"], 0,
  "Think about the light meal, the square meal and eating your words.",
  ["A light meal arrives as real light.",
   "A square meal arrives as real squares.",
   "Guests literally eat their words.",
   "Each joke takes an everyday saying literally."],
  "**They take sayings literally.** Once you see the pattern, you can spot the next joke before it lands.",
  "Literally means exactly as the words say.")
chapter(7, C, Q,
        "Chapter 7 of The Phantom Tollbooth: Milo attends the royal banquet of King Azaz the Unabridged. The "
        "food is whatever the guests say, so they literally eat their words: asking for something light brings "
        "plates of light, and a square meal arrives as squares.",
        "This chapter is the clearest example of the book's favorite joke, taking everyday sayings literally. "
        "Once you can spot it here, you will catch it everywhere.",
        ["Explain what unabridged means and why it suits the king.",
         "Explain the everyday meanings of eat your words and square meal.",
         "Explain what the banquet's jokes have in common."],
        NOTE("A comic chapter with nothing upsetting in it. It is full of everyday sayings (eat your words, a "
             "square meal) that she may not know yet, so they are worth checking. The idea to take away is "
             "what it means to take words literally."),
        "Read chapter 7, then the cards once and the quiz.", 10)

# =================================================================== ch. 8
C, Q = [], []
card(C, 'The quest',
     "**Milo sets out to bring the princesses Rhyme and Reason back from the Castle in the Air.**\n"
     "• It is the reason for the rest of the journey.\n"
     "• A quest is a long, hard journey made to achieve something.",
     "A quest has a goal at the end.")
card(C, 'The travelers',
     "**Milo goes with Tock, and the Humbug comes along too as their guide.**\n"
     "• Tock has been with Milo since the Doldrums.\n"
     "• The Humbug is new to helping anyone.",
     "A boy, a watchdog and a boastful bug.")
card(C, 'Volunteer',
     "**To volunteer is to offer to do something by your own choice.**\n"
     "• The chapter title says the Humbug volunteers.\n"
     "• Read closely and decide how eager he really is.",
     "Volunteers choose. Do they always?")
card(C, 'How Milo has changed',
     "**The boy who was bored by everything is now setting off on a hard journey to help someone.**\n"
     "• Only a few chapters ago he thought nothing was worth doing.\n"
     "• Watch for more signs of the change.",
     "From nothing worth doing to something worth doing.")
card(C, 'Ponder: would you go?',
     "**Milo agrees to a long, hard journey for princesses he has never met.**\n"
     "• Why do you think he says yes?\n"
     "• Who would you want with you on a quest?",
     "No wrong answers. Think about who you would pick and why.")

q(Q, 1, "What is Milo setting out to do?",
  ["Bring Rhyme and Reason back home", "Find his way back to his own room",
   "Win the fight between the two kings", "Deliver a letter to Digitopolis"], 0,
  "Think about who was banished to the Castle in the Air.",
  ["Two princesses were banished to the Castle in the Air.",
   "Since then, the kingdom has had no rhyme or reason.",
   "Milo agrees to go and get them.",
   "He is setting out to bring Rhyme and Reason back."],
  "**To bring Rhyme and Reason back.** The journey now has a goal, which gives the rest of the book its direction.",
  "A story with a quest usually follows the travelers stop by stop toward the goal.")
q(Q, 1, "Who travels with Milo as he sets out?",
  ["Tock and the Humbug", "Tock and Officer Shrift", "The Spelling Bee and Tock", "Faintly Macabre and the Humbug"], 0,
  "One has been with him since the Doldrums. The other is named in the chapter title.",
  ["Tock has traveled with Milo since the Doldrums.",
   "The chapter title names another traveler.",
   "The Humbug comes along as their guide.",
   "So Milo travels with Tock and the Humbug."],
  "**Tock and the Humbug.** A loyal watchdog and a boastful bug make an odd pair of companions.",
  "Keep an eye on how each one behaves when things get hard.")
q(Q, 2, "What does it mean to volunteer?",
  ["To offer to do something by choice", "To be paid well for doing a job",
   "To be ordered to do a hard task", "To refuse to help with a job"], 0,
  "Volunteers are not forced and not paid.",
  ["A volunteer helps without being forced.",
   "Volunteering is not about being paid.",
   "It is about choosing to do it.",
   "To volunteer is to offer to do something by your own choice."],
  "**To offer by your own choice.** The chapter title says the Humbug volunteers, so it is worth asking how much of a choice it really was.",
  "Being volunteered by other people is a different thing from volunteering.")
q(Q, 3, "A quest is a long, hard journey with a goal. Why is it surprising that Milo of all people takes one on?",
  ["At the start he thought nothing was worth doing", "He has always loved long trips in his car",
   "He is the oldest and strongest person there", "He has already met both of the princesses"], 0,
  "Remember how Milo felt in chapter 1.",
  ["In chapter 1, Milo was bored by everything.",
   "He thought nothing was worth the effort.",
   "Now he is agreeing to a long, hard journey to help someone.",
   "That is a big change from the boy who thought nothing was worth doing."],
  "**He used to think nothing was worth doing.** Saying yes to a quest shows how much he has already changed.",
  "Comparing a character now with the start of the book is a good way to spot change.")
q(Q, 3, "Based on how the Humbug has acted so far, what should a reader expect from him as a guide?",
  ["Big talk that may not match what he knows", "Quiet, careful advice at every turn",
   "Perfect spelling of every place they visit", "Refusing to speak for the whole trip"], 0,
  "Think about what his name means.",
  ["A humbug is a fake, or a source of nonsense.",
   "So far he has boasted and dismissed other people's ideas.",
   "He has not shown much real knowledge.",
   "So expect big talk that may not match what he knows."],
  "**Big talk that may not match what he knows.** A reader can predict a character from what he has already done, and then check if the prediction holds.",
  "Making a prediction and checking it later is a good reading habit.")
q(Q, 2, "Why does the kingdom need Rhyme and Reason back?",
  ["Without them, things have stopped making sense", "They are the only ones who can drive a car",
   "They hold the keys to the city's market", "They are needed to cook the royal banquet"], 0,
  "Think about the phrase without rhyme or reason.",
  ["The princesses were the ones who settled arguments fairly.",
   "Since they were banished, the kingdom has had no rhyme or reason.",
   "Without rhyme or reason means without sense or order.",
   "So without them, things have stopped making sense."],
  "**Without them, nothing makes sense.** That is why the quest matters to the whole kingdom, not just to the princesses.",
  "The book's names often tell you exactly why something matters.")
chapter(8, C, Q,
        "Chapter 8 of The Phantom Tollbooth: Milo sets out on a quest to bring the princesses Rhyme and Reason "
        "back from the Castle in the Air. Tock comes with him, and the Humbug comes along as their guide, "
        "which is what the chapter title calls volunteering.",
        "The story now has a goal. It is also a good moment to notice how far Milo has come from the bored boy "
        "of chapter 1.",
        ["Explain what Milo's quest is and why the kingdom needs it.",
         "Define volunteer and quest.",
         "Compare Milo now with Milo in chapter 1."],
        NOTE("A short chapter that sets up the rest of the book. The best thing to talk about is how Milo has "
             "changed since chapter 1. The chapter title says the Humbug volunteers; it is worth asking her "
             "whether he really did, since that is the joke."),
        "Read chapter 8, then the cards once and the quiz.", 10)

# =================================================================== ch. 9
C, Q = [], []
card(C, 'Alec Bings',
     "**A boy who floats in the air, because in his family people grow downward.**\n"
     "• They start life with their heads at grown-up height.\n"
     "• Their feet reach the ground only once they are fully grown.",
     "Most people grow up. Alec grows down.")
card(C, 'Seeing through things',
     "**Alec can see through things, but he cannot see what is right in front of him.**\n"
     "• A gift and a blind spot in the same boy.\n"
     "• To see through someone also means to notice what they are really up to.",
     "He sees through walls and misses his own nose.")
card(C, 'Point of view',
     "**The place you look at something from, which changes how it looks.**\n"
     "• A crumb is a feast to an ant and a speck to you.\n"
     "• It also means the way a person thinks about something.",
     "Change where you stand, change what you see.")
card(C, 'The chapter title',
     "**It's All in How You Look at Things: the way something seems depends on how you look at it.**\n"
     "• Alec's whole family proves it, by growing the opposite way.\n"
     "• What seems normal to you may seem strange to someone else.",
     "The title is the lesson.")
card(C, 'Ponder: upside down',
     "**In Alec's family, growing down is normal.**\n"
     "• What is something you do that might look strange to someone from somewhere else?\n"
     "• What might look strange to you but be normal to them?",
     "No wrong answers. Try to see it from both sides.")

q(Q, 1, "Why does Alec Bings float in the air?",
  ["In his family, people grow downward", "He is standing on a very tall ladder",
   "He has learned a spell for flying", "He is too light for his feet to stay down"], 0,
  "Most people grow up. His family does the opposite.",
  ["Most people start small and grow up.",
   "In Alec's family, people start with their heads at grown-up height.",
   "They grow downward over time.",
   "Their feet reach the ground only when they are fully grown."],
  "**His family grows downward.** He is not floating by magic; he simply has not finished growing down yet.",
  "This is the chapter's idea in a single picture: the same thing, seen the other way round.")
q(Q, 2, "What can Alec do, and what can he not do?",
  ["See through things, but not what is in front of him", "Fly anywhere he likes, but never come down",
   "Hear every whisper, but never speak a word", "Read any book, but never write a line"], 0,
  "He has a special kind of sight with a blind spot.",
  ["Alec has an unusual gift for seeing.",
   "He can see through things.",
   "But he misses what is right in front of him.",
   "So he sees through things, but not what is right in front of him."],
  "**He sees through things but misses what is in front of him.** Even a great gift can come with a blind spot.",
  "People can be very sharp about some things and miss what is obvious.")
q(Q, 3, "How can the same crumb be a feast and a speck at the same time?",
  ["It depends on the point of view", "It changes size when nobody looks",
   "It is only a feast on special days", "One crumb is fresh and one is stale"], 0,
  "Think about who is looking at it.",
  ["To an ant, a crumb is huge.",
   "To a person, the same crumb is tiny.",
   "The crumb has not changed. The one looking has.",
   "It depends on the point of view."],
  "**It depends on the point of view.** The thing stays the same; where you look from changes everything.",
  "Before deciding something is big, small, strange or normal, ask: compared to whom?")
q(Q, 2, "People say they can see through someone. What does that phrase mean?",
  ["They can tell what the person is really up to", "They can see a ghost standing right beside them",
   "They cannot see the person anywhere at all", "They are standing very far away from them"], 0,
  "Alec sees through things in a real way. People use the phrase in a different way.",
  ["Alec can literally see through things.",
   "People also use the phrase about someone's behavior.",
   "Seeing through someone means not being fooled by them.",
   "It means you can tell what they are really up to."],
  "**You can tell what the person is really up to.** The book gives Alec the literal version of the saying.",
  "This is the banquet trick again: a saying made literally true.")
q(Q, 3, "What does Alec's family, which grows downward, suggest about what seems normal?",
  ["Normal depends on where you come from", "Everyone everywhere grows the same way",
   "Floating is always better than walking", "Strange things should be kept secret"], 0,
  "To Alec, growing down is ordinary.",
  ["To Milo, growing up is normal.",
   "To Alec, growing down is normal.",
   "Each thinks his own way is the ordinary one.",
   "So what counts as normal depends on where you come from."],
  "**Normal depends on where you come from.** That is the chapter title's idea: it is all in how you look at things.",
  "This idea helps with people, not only with crumbs and ants.")
q(Q, 2, "The chapter is called It's All in How You Look at Things. Which situation best fits that idea?",
  ["A hill looks steep to a mouse and small to a horse", "A clock shows exactly the same time to everyone",
   "A map can be folded so it fits in a coat pocket", "A car needs a coin before it passes a tollbooth"], 0,
  "Look for the one where two lookers see the same thing differently.",
  ["The title says how something seems depends on how you look at it.",
   "Most options are just facts that do not change with the viewer.",
   "One option has two creatures seeing the same hill differently.",
   "The hill that is steep to a mouse and small to a horse fits the idea."],
  "**The hill that is steep to a mouse and small to a horse.** The hill is the same; the point of view is not.",
  "To test an idea, look for an example where it changes the answer.")
chapter(9, C, Q,
        "Chapter 9 of The Phantom Tollbooth: Milo meets Alec Bings, a boy who floats in the air because in his "
        "family people grow downward until their feet reach the ground. Alec can see through things but cannot "
        "see what is right in front of him, and the chapter is all about point of view.",
        "The chapter's idea, that how things look depends on where you look from, is one of the most useful "
        "ideas in the book, and it applies to people as much as to things.",
        ["Explain why Alec floats and what he can and cannot see.",
         "Define point of view, with an example.",
         "Explain the chapter title's idea and apply it to a new example."],
        NOTE("Nothing upsetting here. The chapter's idea, point of view, is worth talking over, especially "
             "the ponder card about what seems normal to one person and strange to another. Only Alec and the "
             "point-of-view idea are covered, to keep the review to what the chapter is surely about."),
        "Read chapter 9, then the cards once and the quiz.", 10)

# =================================================================== ch. 10
C, Q = [], []
card(C, 'Chroma the Great',
     "**The conductor of a huge orchestra that plays the colors of the world instead of sounds.**\n"
     "• Chroma comes from an old Greek word for color.\n"
     "• His concerts are how the world gets its colors.",
     "Chroma = color.")
card(C, 'The color orchestra',
     "**Each musician plays colors, and together they paint the sky and everything under it.**\n"
     "• Without the orchestra, the world would have no color.\n"
     "• It is a symphony you see instead of hear.",
     "Music for the eyes.")
card(C, 'The sunrise',
     "**Chroma asks to be woken early, at 5:23 in the morning, so he can conduct the sunrise.**\n"
     "• Milo wakes before then.\n"
     "• He wonders whether he could do it himself.",
     "An early alarm and a curious boy.")
card(C, 'Milo conducts',
     "**Milo starts the orchestra on his own, and the colors run wild.**\n"
     "• He cannot make them stop.\n"
     "• Things go back to normal only once Chroma takes over again.",
     "Starting is easy. Stopping is not.")
card(C, 'Ponder: should Milo tell?',
     "**Milo made a mess of the colors, and Chroma never saw him do it.**\n"
     "• Should Milo own up?\n"
     "• Have you ever tried something you had only watched, and found it harder than it looked?",
     "No wrong answers. Think about what you would do.")

q(Q, 1, "What does Chroma's orchestra play?",
  ["Colors", "Thunder", "Numbers", "Bird songs"], 0,
  "Look at the chapter title.",
  ["Chroma conducts a huge orchestra.",
   "His orchestra does not play ordinary sounds.",
   "It paints the sky and the world.",
   "It plays colors."],
  "**Colors.** The orchestra's music is something you see, which is how the world gets its colors.",
  "Chroma's name is itself a word about color.")
q(Q, 2, "The name Chroma comes from an old Greek word. What does it mean?",
  ["Color", "Loud", "Time", "King"], 0,
  "Think about what he conducts.",
  ["Chroma conducts the colors of the world.",
   "The author often picks names that describe a character's job.",
   "Chroma is an old Greek word for color.",
   "So his name means color."],
  "**Color.** Like Dictionopolis and the Spelling Bee, his name tells you his job.",
  "You may see chroma in words about color, like chromatic.")
q(Q, 1, "When does Chroma ask to be woken up?",
  ["At 5:23 in the morning", "At midnight", "At noon", "At 6:00 in the evening"], 0,
  "He needs to be ready for the start of the day.",
  ["Chroma conducts the sunrise.",
   "The sun rises early in the morning.",
   "He asks to be woken in time to conduct it.",
   "He asks to be woken at 5:23 in the morning."],
  "**At 5:23 in the morning.** He needs to be up for the sunrise, and that early hour is what gives Milo his chance.",
  "An exact time in a story often sets something up.")
q(Q, 2, "What happens when Milo conducts the orchestra by himself?",
  ["The colors run wild and he cannot stop them", "The orchestra refuses to play for him",
   "The sky turns gray and stays that way", "Chroma wakes at once and stops him"], 0,
  "Starting turns out to be easier than stopping.",
  ["Milo wakes before Chroma and raises his hands.",
   "The orchestra starts to play for him.",
   "But the colors go everywhere they should not.",
   "The colors run wild and he cannot stop them."],
  "**The colors run wild and he cannot stop them.** Milo learns that doing a job is very different from watching it.",
  "Chroma does fix things in the end, but not right away.")
q(Q, 3, "What is the best lesson from Milo's attempt to conduct?",
  ["Doing a job you only watched is harder than it looks", "Orchestras should never play before sunrise",
   "It is always wrong to be curious about anything", "Colors are less important than music"], 0,
  "Think about how easy Chroma made it look.",
  ["Chroma made conducting look easy.",
   "Milo had only watched him do it.",
   "When Milo tried, he could not control the colors.",
   "Doing a job you only watched is harder than it looks."],
  "**Doing is harder than watching.** It is a fair lesson, not a scolding: Milo's curiosity is good, but skill takes practice.",
  "Curiosity is still a good thing. It just needs patience to go with it.")
q(Q, 3, "Colorful usually means bright or lively. Why does the title A Colorful Symphony fit twice over?",
  ["The music is made of colors, and it is lively", "The concert hall is painted many colors",
   "Milo wears a bright shirt to the concert", "The musicians all have colorful names"], 0,
  "One meaning is literal. The other is the everyday one.",
  ["A symphony is a large piece of music for an orchestra.",
   "This orchestra literally plays colors.",
   "Colorful also means bright and lively in everyday speech.",
   "So the music is made of colors, and it is lively too."],
  "**The music is made of colors, and it is lively.** The title works literally and in the everyday way at once.",
  "Almost every chapter title in this book works two ways. Try it on the others.")
q(Q, 2, "Put these events from chapter 10 in order.",
  ["Milo meets Chroma, who conducts the colors of the world",
   "Chroma goes to sleep and asks to be woken early",
   "Milo starts the orchestra on his own",
   "The colors run wild and Milo cannot stop them"], 0,
  "Meet, sleep, try, trouble.",
  ["First Milo meets Chroma and his color orchestra.",
   "Chroma goes to sleep, asking to be woken for the sunrise.",
   "Milo wakes early and starts the orchestra himself.",
   "The colors run wild, and he cannot stop them."],
  "**Meet Chroma, Chroma sleeps, Milo tries, the colors run wild.** Curiosity, then trouble.",
  "Notice that the trouble starts the moment Milo acts alone.", kind='order')
chapter(10, C, Q,
        "Chapter 10 of The Phantom Tollbooth: Milo meets Chroma the Great, who conducts an orchestra that "
        "plays the colors of the world. Chroma asks to be woken at 5:23 in the morning to conduct the sunrise. "
        "Milo wakes first and starts the orchestra himself, and the colors run wild until Chroma takes over "
        "again.",
        "Milo gets his first real lesson in doing rather than watching, and the chapter's title is one of the "
        "neatest double meanings in the book.",
        ["Explain what Chroma's orchestra does and what his name means.",
         "Retell what happens when Milo conducts, in order.",
         "Explain the lesson of Milo's attempt and the double meaning of the title."],
        NOTE("Nothing upsetting here. Milo causes a mess out of curiosity, and the ponder card asks whether he "
             "should own up, which is a good dinner question. The review keeps to the main events and leaves "
             "out finer details of the scene."),
        "Read chapter 10, then the cards once and the quiz.", 10)
