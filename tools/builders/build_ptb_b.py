# The Phantom Tollbooth (Norton Juster, 1961) · chapter reviews, chapters 11–20.
# One short unit per chapter: a handful of cards and one quiz that covers the
# whole chapter (round = question count). Built from the novel itself — there
# is no class material for this book in Drive — so every block is
# from:'added' and nothing is quoted.
#
# Chapter placement was cross-checked against several published chapter
# summaries before writing, because memory alone put several events in the
# wrong chapter (the .58 boy and the Wordsnatcher are both chapter 16; the
# Trivium, the Demon of Insincerity and the Gelatinous Giant are chapter 17;
# the Senses Taker is chapter 18). Anything the sources disagreed on was left
# out: the exact time Milo gets home, how the travelers leave the Island of
# Conclusions, which sound Milo smuggles out, and the exact wording of the
# envelope in chapter 20.
#
# Every unit ships status:'draft' (Chris releases each chapter as River reads
# it), so a chapter must never reach past itself: each one is checked against
# the tells of LATER chapters, and the build refuses to write a file that
# contains one. (Chapters 1–10 are built separately by build_ptb_a.py.)
import json, io, os, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from unit_common import card, q, _balance, REPO, POSREF

TITLES = {11: 'Dischord and Dynne', 12: 'The Silent Valley', 13: 'Unfortunate Conclusions',
          14: 'The Dodecahedron Leads the Way', 15: 'This Way to Infinity',
          16: 'A Very Dirty Bird', 17: 'Unwelcoming Committee', 18: 'Castle in the Air',
          19: 'The Return of Rhyme and Reason', 20: 'Good-by and Hello'}

# Where each tell first appears. Chapter N refuses every tell whose chapter is later.
FIRST = {
    'soundkeeper': 12, 'vault': 12, 'cannon': 12, 'blackboard': 12, 'in his mouth': 12,
    'canby': 13, 'island of conclusions': 13, 'rubble': 13,
    'dodecahedron': 14, 'twelve faces': 14, 'precious stones': 14, 'equations': 14,
    'subtraction stew': 15, 'infinity': 15, 'enormous 3': 15, 'workshop': 15,
    'wordsnatcher': 16, '2.58': 16, '.58': 16, 'agreed to disagree': 16, 'context': 16,
    'trivium': 17, 'tweezers': 17, 'eyedropper': 17, 'insincerity': 17, 'gelatinous': 17,
    'senses taker': 18, 'census': 18, 'sense of humor': 18, 'time flies': 18,
    'threadbare': 19, 'gross exaggeration': 19, 'army': 19, 'impossible': 19, 'three days': 19,
    'envelope': 20, 'other children': 20, 'the next day': 20,
}

HOUR = 3600 * 1000
NOW = int(time.time() * 1000)


def M(Q, lv, text, opts, hint, steps, main, tip):
    """Multiple choice, written with the correct answer FIRST; _balance moves it."""
    q(Q, lv, text, opts, 0, hint, steps, main, tip, frm='added')


def O(Q, lv, text, events, hint, steps, main, tip):
    """Put-in-order: events in the CORRECT sequence, ans 0."""
    q(Q, lv, text, events, 0, hint, steps, main, tip, frm='added', kind='order')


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
        if x['kind'] == 'order' and x['ans'] != 0: errs.append('%s: order ans' % x['id'])
        if not (3 <= len(x['steps']) <= 6): errs.append('%s: steps' % x['id'])
        if not x['ex']['main'].startswith('**'): errs.append('%s: ex.main' % x['id'])
        blob = ' '.join([x['q'], x['hint'], x['ex']['main'], x['ex']['tip']] + x['steps'] + x['opts'])
        if POSREF.search(blob): errs.append('%s: positional reference' % x['id'])
        if re.match(r'^\s*(the|that|this|for the|in the|using the|with the|from the) same\b', x['q'], re.I):
            errs.append('%s: back-reference' % x['id'])
        if x['kind'] == 'mc' and x['opts'][x['ans']].lower().rstrip('.') in x['q'].lower():
            errs.append('%s: stem contains its answer' % x['id'])
        if '!' in blob: errs.append('%s: exclamation mark' % x['id'])
    assert len({x['lv'] for x in Q}) == 3, (n, 'levels')
    assert sum(1 for x in Q if x['kind'] == 'order') == 1, (n, 'one order question')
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
    if n == 20: unit['capstone'] = True
    blob = json.dumps(unit, ensure_ascii=False).lower()
    later = [t for t, ch in FIRST.items() if ch > n and t in blob]
    assert not later, ('chapter %d reaches past itself' % n, later)
    assert '!' not in json.dumps({k: unit[k] for k in ('cards', 'questions', 'summary', 'why', 'nextUp')}), (n, '!')
    for bad in ('colour', 'favourite', 'humour', 'realise', 'practise', 'grey'):
        assert bad not in blob, (n, 'British spelling', bad)
    io.open(os.path.join(REPO, path), 'w', encoding='utf-8').write(
        json.dumps({'v': 4, 'records': {uid: unit}}, ensure_ascii=False, indent=1))
    print('%-28s %d cards · %d questions' % (path.split('/')[-1], len(C), len(Q)))


def NOTE(n, extra):
    tail = ('Approve it only once she has finished the book: it covers the ending.' if n == 20 else
            'It covers nothing past chapter %d, so approve it once she has read that far.' % n)
    return ('A short chapter review for chapter %d of The Phantom Tollbooth, built from the novel '
            'itself: there is no class material for this book in Drive. %s Nothing is quoted from the '
            'book; every event is paraphrased, and details whose chapter could not be confirmed were left '
            'out. %s' % (n, tail, extra))


# =================================================================== ch 11
C, Q = [], []
card(C, 'Milo conducts the sunrise',
     "**Milo wakes early and tries to conduct the sunrise himself, and it goes wrong.**\n"
     "• It looked easy when Chroma did it.\n"
     "• Conducting turns out to be much harder than it looks.",
     "Watching a job is not the same as doing it.")
card(C, 'Kakofonous A. Dischord',
     "**A doctor of dissonance who sells noise as medicine.**\n"
     "• His ears are enormous, bigger than his head.\n"
     "• His wagon is stocked with noise pills, racket lotion, clamor salve and hubbub tonic.",
     "A doctor whose cures are all ugly sounds.")
card(C, 'The awful Dynne',
     "**Dischord's assistant, a smoky creature who gathers the world's unpleasant noises.**\n"
     "• Dischord found him as an orphan, living alone in an abandoned soda bottle.\n"
     "• Every day he collects the noises the doctor mixes into his medicines.",
     "He fetches the noise; the doctor bottles it.")
card(C, 'Names that are jokes',
     "**Every name in this chapter is a word for ugly sound.**\n"
     "• Kakofonous sounds like cacophony: a harsh jumble of noise.\n"
     "• Dischord sounds like discord, and Dynne like din: a loud, steady racket.\n"
     "• Dissonance means notes that clash instead of fitting together.",
     "Say each name out loud and listen for the real word hiding in it.")
card(C, 'Noise as treasure',
     "**Dischord believes noise is the most valuable thing in the world, and treats a love of pleasant sounds like an illness.**\n"
     "• His cures are doses of ugly noise.\n"
     "• Milo and his friends refuse to take any, so the Dynne gulps it down instead.",
     "He has everything upside down: noise is good, music is the sickness.")
card(C, 'A warning about the road',
     "**Dischord and the Dynne shudder when they hear the travelers must pass through the Valley of Sound on the way to Digitopolis.**\n"
     "• The two noisemakers are afraid of the place.\n"
     "• Ask yourself why a valley named for sound would frighten them.",
     "When a character shudders at a place, the story is pointing at it.")
card(C, 'Ponder: noise or sound?',
     "**What makes a sound pleasant, and what makes it noise?**\n"
     "• Is a fire alarm noise, even though it keeps you safe?\n"
     "• Could the same sound be music to one person and a racket to another?",
     "Think of a sound you love that someone else in your house cannot stand.")

M(Q, 1, "What does Dr. Dischord sell from his wagon?",
  ["Medicines made out of noise", "Paints for coloring the sunrise",
   "Letters and words by the pound", "Maps of every road in the land"],
  "Think about what kind of doctor he is.",
  ["Dischord calls himself a doctor.",
   "His wagon holds noise pills, racket lotion, clamor salve and hubbub tonic.",
   "Every one of them is made of noise.",
   "So he sells medicines made out of noise."],
  "**Medicines made out of noise.** Every bottle on his wagon is a kind of racket, which is the joke: a doctor whose cures are all ugly sounds.",
  "The names of his medicines (racket, clamor, hubbub) are all words for noise.")
M(Q, 1, "Where does Dischord say he found the Dynne?",
  ["Alone in an abandoned soda bottle", "Hiding inside a drum in an orchestra",
   "Asleep under a bridge on the road", "Locked inside a broken alarm clock"],
  "He found him as an orphan, all alone.",
  ["Dischord explains that he raised the Dynne himself.",
   "He found him as an orphan, unwanted.",
   "He was living alone in an abandoned soda bottle."],
  "**Alone in an abandoned soda bottle.** Like a genie in a bottle, except this one is made of smoke and noise.",
  "A smoky creature living in a bottle is a joke on the genie stories.")
M(Q, 2, "The doctor's first name, Kakofonous, is built to sound like a real word. What does that word mean?",
  ["A harsh, jarring mix of sounds", "A gentle tune played very softly",
   "A long stretch of total silence", "A song sung by a very large choir"],
  "Say the name out loud: ka-KOF-o-nus.",
  ["Kakofonous sounds like cacophony.",
   "A cacophony is a harsh, clashing jumble of noise.",
   "That fits a doctor who sells noise as medicine.",
   "So the word means a harsh, jarring mix of sounds."],
  "**A harsh, jarring mix of sounds.** The author hides a real word inside almost every name in this book, and here the name tells you exactly what the doctor stands for.",
  "Dischord (discord) and Dynne (din) work the same way.")
M(Q, 2, "Milo, Tock and the Humbug refuse the medicine Dischord mixes for them. What happens to it?",
  ["The Dynne drinks it instead", "Dischord pours it out on the road",
   "The Humbug sells it at a market", "It is saved for the next patient"],
  "Dischord does not like to waste anything.",
  ["Dischord mixes up a foul-sounding medicine.",
   "All three travelers refuse to take it.",
   "Rather than waste it, he calls his assistant.",
   "The Dynne gulps it down."],
  "**The Dynne drinks it.** To the Dynne, a dose of ugly noise is a treat, which shows how upside down this pair's idea of good and bad is.",
  "What is a cure to one character can be poison to another.")
M(Q, 3, "Dischord treats a liking for pleasant sounds as something to be cured. What does that show about him?",
  ["He has turned things upside down, calling noise good and music bad",
   "He is a careful doctor who wants his patients to be healthy",
   "He secretly loves music and is trying to hide it from everyone",
   "He thinks children are too young to choose their own sounds"],
  "Ask what he thinks is healthy and what he thinks is sick.",
  ["A doctor cures what he thinks is an illness.",
   "Dischord thinks enjoying pleasant sounds is the illness.",
   "His cures are doses of noise.",
   "So he has good and bad the wrong way round."],
  "**He has turned things upside down.** He calls noise the most valuable thing in the world, so music looks like a disease to him. The chapter asks you to notice how odd that is.",
  "Many characters in this book have one idea backwards, and the joke is in how sure they are.")
M(Q, 3, "When Dischord and the Dynne hear the travelers must cross the Valley of Sound, they shudder. What is the most sensible thing to guess at this point?",
  ["Something in that valley is bad news for noisemakers like them",
   "The valley is full of the loud noises they love most",
   "They have never heard of the valley before today",
   "They are planning to travel there with Milo"],
  "Would you shudder at a place you loved?",
  ["People shudder at things they dread.",
   "Dischord and the Dynne love noise.",
   "So the valley must hold something noisemakers dislike.",
   "A good guess: something there is bad news for them."],
  "**Something in that valley is bad news for noisemakers.** A good reader notices a warning like this and keeps it in mind without deciding too much yet.",
  "Make a guess, then check it when you read the next chapter.")
O(Q, 2, "Put these events from the chapter in the order they happen.",
  ["Milo tries to conduct the sunrise on his own",
   "The travelers come upon Dr. Dischord's wagon",
   "The Dynne gulps down the medicine the travelers refused",
   "Dischord and the Dynne shudder at the Valley of Sound"],
  "The chapter opens at dawn.",
  ["The chapter begins with Milo trying to conduct the sunrise.",
   "Later the travelers reach Dischord's wagon.",
   "They refuse his medicine, and the Dynne drinks it.",
   "Last, the pair shudder when they hear about the Valley of Sound."],
  "**Sunrise, wagon, medicine, warning.** The warning comes last because it points ahead to the next part of the journey.",
  "A warning near the end of a chapter often sets up the next one.")
chapter(11, C, Q,
  "Chapter 11 of The Phantom Tollbooth: Milo wakes early and tries to conduct the sunrise himself, which goes wrong. "
  "Then the travelers meet Kakofonous A. Dischord, a doctor who sells noise as medicine, and his smoky assistant, the "
  "awful Dynne, who collects the world's unpleasant noises. When the doctor hears the travelers must pass through the "
  "Valley of Sound, he and the Dynne shudder.",
  "This chapter is a good place to practice reading names: almost every name hides a real word for noise. It also "
  "introduces a big idea the next chapters build on, the difference between sound and noise.",
  ["Describe Dr. Dischord and the Dynne and what they do.",
   "Explain the real words hiding in Kakofonous, Dischord and Dynne.",
   "Explain why Dischord's idea of medicine is upside down.",
   "Retell the chapter's main events in order."],
  NOTE(11, "The chapter opens with Milo trying to conduct the sunrise; this unit says only that it goes wrong, "
       "since the chapter 10 review covers Chroma and the orchestra."),
  "Read the cards once, saying each name out loud, then take the quiz.", 8)

# =================================================================== ch 12
C, Q = [], []
card(C, 'The Valley of Sound',
     "**A valley where there is no sound at all, not even from Milo's car.**\n"
     "• The people cannot speak aloud.\n"
     "• They carry signs and write on a blackboard to explain their problem.",
     "A valley named for sound, with none in it.")
card(C, 'The Soundkeeper',
     "**The ruler of the valley, who has locked every sound away in her fortress.**\n"
     "• The people explain that noise had gotten out of hand, and then she took all the sounds away.\n"
     "• Now nobody in the valley can make a sound.",
     "She keeps the sounds; nobody else gets any.")
card(C, 'The vault of sounds',
     "**The Soundkeeper keeps every sound that has ever been made, stored away in a vault.**\n"
     "• She shows it to Milo.\n"
     "• Milo cannot change her mind about giving the sounds back.",
     "A library, but for sounds instead of books.")
card(C, 'The plan',
     "**The people ask Milo to sneak a single sound out of the fortress.**\n"
     "• They have a large cannon.\n"
     "• One sound, fired at the fortress, could break it open and free the rest.\n"
     "• Milo leaves with a sound hidden in his mouth.",
     "One small sound is enough to start freeing all the others.")
card(C, 'Missing what is gone',
     "**The chapter shows what something is worth by taking it away.**\n"
     "• The people miss sound so badly that they protest with signs.\n"
     "• You often notice how much you value something only once it is gone.",
     "Think of the quiet after the power goes out.")
card(C, 'Ponder: was the Soundkeeper wrong?',
     "**She was trying to protect sound from noise. Was taking everything away a good fix?**\n"
     "• Is removing everything ever the right way to solve a problem with some of it?\n"
     "• What could she have done instead?",
     "Think about a rule that punishes everyone for what a few people did.")

M(Q, 1, "Since nobody in the Valley of Sound can speak aloud, how do the people tell Milo their problem?",
  ["With signs and a blackboard", "By beating it out on drums",
   "With hand puppets on a stage", "Through a letter from a king"],
  "They cannot make any sound at all.",
  ["Nobody in the valley can make a sound.",
   "So talking and drumming are both out.",
   "The people carry signs and write on a blackboard."],
  "**With signs and a blackboard.** Writing is the one way left to them, which shows how completely the sound is gone.",
  "Drums would make a sound, and nothing in the valley can.")
M(Q, 1, "What does the Soundkeeper keep in her vault?",
  ["Every sound that has ever been made", "Every word that has ever been written",
   "Every color of every sunrise there was", "Every clock that has ever stopped"],
  "Think about her name.",
  ["Her name tells you her job: she keeps sounds.",
   "She shows Milo her vault.",
   "It holds every sound that has ever been made."],
  "**Every sound that has ever been made.** It is a huge collection, and she will not let any of it out.",
  "Her name does most of the work in this question.")
M(Q, 2, "What do the people of the valley ask Milo to do?",
  ["Sneak one sound out of the fortress", "Talk the Soundkeeper into leaving",
   "Fetch Dr. Dischord to help them", "Find them a new valley to live in"],
  "They only need a little to get started.",
  ["The people have a plan to get their sounds back.",
   "They cannot get into the fortress themselves.",
   "They ask Milo to bring out a single sound."],
  "**Sneak one sound out of the fortress.** A visitor can go where they cannot, and one sound is all their plan needs.",
  "Small help in the right place can matter a lot.")
M(Q, 2, "How does Milo carry a sound out of the fortress?",
  ["Hidden in his mouth", "Wrapped in his handkerchief",
   "Tucked inside Tock's alarm", "Folded inside his map"],
  "He needs a hiding place nobody would check.",
  ["The Soundkeeper will not give the sounds back.",
   "So Milo has to take one quietly.",
   "He leaves with a sound hidden in his mouth."],
  "**Hidden in his mouth.** It is a funny hiding place, and a fitting one, since a mouth is where sounds usually come from.",
  "Notice how the author makes even the hiding place a small joke.")
M(Q, 2, "The people of the valley have a large cannon. What do they hope a single sound, fired from it, can do?",
  ["Burst the fortress open and free the rest", "Wake the Soundkeeper from a long sleep",
   "Scare Dr. Dischord far away from the valley", "Signal a king to send them some help"],
  "Think about what is locked inside the fortress.",
  ["All the sounds are locked in the fortress.",
   "The cannon could fire one sound at its walls.",
   "If the walls break, the rest of the sounds come out."],
  "**Burst the fortress open and free the rest.** One sound is the key to all the others.",
  "This is a plan the chapter sets up; the next chapter shows whether it works.")
M(Q, 3, "In the Valley of Sound, people protest because they have lost all sound. What idea does this chapter show?",
  ["You often value something most once it is taken away", "Quiet places are always happier places to live",
   "Rules should never be argued with, even unfair ones", "Noise is more useful than music in the end"],
  "Think about how the people feel without sound.",
  ["The people had sound every day and did not think about it.",
   "Once it was gone, they missed it enough to protest.",
   "Losing it showed them what it was worth."],
  "**You often value something most once it is taken away.** The silent valley makes that idea easy to see.",
  "Try it: what would you miss first if all sound disappeared?")
M(Q, 3, "Milo cannot change the Soundkeeper's mind by asking. What does he do instead?",
  ["He quietly takes a sound with him when he leaves", "He gives up and drives on to Digitopolis",
   "He asks the Humbug to argue with her for him", "He writes her a long letter of complaint"],
  "Asking did not work, so he finds another way.",
  ["Milo sees the vault and asks for the sounds back.",
   "She will not change her mind.",
   "He leaves with a sound hidden in his mouth, for the people's plan."],
  "**He quietly takes a sound with him.** When asking fails, he helps the people's plan instead of giving up.",
  "Think about whether you agree with what Milo did.")
O(Q, 2, "Put these events from the chapter in the order they happen.",
  ["The car rolls into the valley without a sound",
   "Protesters with signs come to meet the travelers",
   "The Soundkeeper shows Milo her vault",
   "Milo leaves with a sound hidden in his mouth"],
  "First the travelers notice something strange.",
  ["They first notice the car makes no sound.",
   "Then people with signs come to explain.",
   "Milo visits the Soundkeeper and sees the vault.",
   "He leaves carrying a hidden sound."],
  "**Silence, signs, vault, hidden sound.** Each step moves Milo deeper into the valley's problem.",
  "Strange detail first, explanation second: a common way stories open a new place.")
chapter(12, C, Q,
  "Chapter 12 of The Phantom Tollbooth: the travelers enter the Valley of Sound and find it completely silent. The "
  "people, who can only use signs and a blackboard, explain that the Soundkeeper has locked every sound away in her "
  "fortress. She shows Milo her vault of every sound ever made but will not give them back, so Milo leaves with one "
  "sound hidden in his mouth, for the people's plan to fire it from their cannon.",
  "This chapter makes an idea easy to see: you often learn what something is worth when it is taken away.",
  ["Describe the Valley of Sound and the Soundkeeper.",
   "Explain the people's plan and Milo's part in it.",
   "Explain the idea the silent valley shows.",
   "Retell the chapter's main events in order."],
  NOTE(12, "The sound Milo smuggles out is not named in this unit, because the sources checked did not agree on it."),
  "Read the cards once, then take the quiz.", 8)

# =================================================================== ch 13
C, Q = [], []
card(C, 'The cannon fires',
     "**The people fire the one sound Milo smuggled out at the Soundkeeper's fortress, and it bursts open.**\n"
     "• Every stored sound pours out at once.\n"
     "• When the noise dies down, people take back their own sounds.",
     "One sound opens the way for all the rest.")
card(C, 'The Soundkeeper admits a mistake',
     "**Sitting in the rubble, she admits that trying to improve sound with silence was a mistake.**\n"
     "• Taking everything away did not fix the noise problem.",
     "Even a ruler can say she was wrong.")
card(C, 'The Island of Conclusions',
     "**An island you reach by jumping to conclusions.**\n"
     "• To jump to a conclusion is to decide something too fast, without good reasons.\n"
     "• The travelers land there by doing exactly that.",
     "The saying, made into a real place.")
card(C, 'Canby',
     "**A man on the island whose name is a joke on the words \"can be.\"**\n"
     "• He describes himself by listing all the things he can be.",
     "Say his name slowly: can-be.")
card(C, 'Easy in, hard out',
     "**Canby explains that it is much easier to jump to Conclusions than to get away again.**\n"
     "• A hasty idea is quick to take up and slow to let go of.\n"
     "• Milo decides he will stop jumping to conclusions.",
     "Getting stuck on a quick guess is the real trap.")
card(C, 'Ponder: when did you jump?',
     "**When did you last jump to a conclusion?**\n"
     "• What did you decide too fast?\n"
     "• What would have slowed you down?",
     "Think of a time you were sure about something and turned out to be wrong.")

M(Q, 1, "What happens when the people fire the cannon at the Soundkeeper's fortress?",
  ["It bursts open and every sound pours out", "It bounces off and the valley stays silent",
   "The Soundkeeper catches the sound in a jar", "The cannon breaks and the people give up"],
  "Remember the plan from the valley.",
  ["The cannon fires the one sound Milo brought out.",
   "It hits the fortress walls.",
   "The fortress bursts open.",
   "All the stored sounds pour out at once."],
  "**It bursts open and every sound pours out.** The plan works, and the valley gets its sound back all at once.",
  "Notice that one small sound was enough.")
M(Q, 2, "After the fortress falls, what does the Soundkeeper admit?",
  ["Trying to improve sound with silence was a mistake", "Dr. Dischord tricked her into hiding the sounds",
   "She never liked any sound at all, even music", "Milo should never have come into the valley"],
  "She is sitting in the rubble, thinking about what she did.",
  ["The Soundkeeper had locked all sound away.",
   "She meant to protect sound from noise.",
   "Now she admits silence was not the right fix."],
  "**That trying to improve sound with silence was a mistake.** Taking everything away did not solve the noise problem, and she is honest enough to say so.",
  "Admitting a mistake is a sign of good sense, not weakness.")
M(Q, 1, "How do the travelers reach the island where they meet Canby?",
  ["By jumping to conclusions", "By sailing a boat from the valley",
   "By following a map Canby drew", "By falling asleep in the car"],
  "The island's name tells you how you get there.",
  ["The island is called Conclusions.",
   "You reach it by jumping.",
   "The travelers each jump to a conclusion and land there."],
  "**By jumping to conclusions.** The author turns a common saying into a real trip, which is how much of this book's humor works.",
  "Watch for other sayings that turn into places or things.")
M(Q, 2, "Canby's name is a joke. What is it a play on?",
  ["The words \"can be,\" since he lists what he can be", "The word \"candy,\" since he loves sweets",
   "A city called Canby on the coast", "The word \"canopy,\" since he lives under trees"],
  "Say his name slowly.",
  ["Canby sounds like \"can be.\"",
   "He describes himself by listing everything he can be.",
   "So his name is a play on \"can be.\""],
  "**On the words \"can be.\"** Like Dischord and the Dynne, his name tells you what he is about.",
  "Saying a name out loud often reveals the joke.")
M(Q, 2, "What does it mean to jump to a conclusion in real life?",
  ["To decide something too quickly, without good reasons", "To think a problem through before answering",
   "To finish a book by reading the last page first", "To leap safely across a gap without falling"],
  "It is about deciding, not jumping.",
  ["A conclusion is something you decide.",
   "Jumping means doing it too fast.",
   "So it means deciding too quickly, without good reasons."],
  "**Deciding too quickly, without good reasons.** The chapter makes it a place you can get stuck.",
  "The opposite is checking the facts before you decide.")
M(Q, 3, "Canby says it is easier to jump to Conclusions than to get away again. What real-life idea does that match?",
  ["A hasty idea is quick to take up but hard to let go of", "Islands are easy to reach and easy to leave",
   "Changing your mind is always simple to do", "Good ideas only come from taking long walks"],
  "Think about how hard it is to change your mind once it is made up.",
  ["Jumping to a conclusion is quick.",
   "Once you believe it, you tend to hold on.",
   "Letting go of it takes much more effort.",
   "So a hasty idea is quick to take up but hard to drop."],
  "**A hasty idea is quick to take up but hard to let go of.** That is why it is worth slowing down before you decide.",
  "This is the lesson Milo takes away from the island.")
M(Q, 3, "A girl sees a friend frowning and decides the friend is angry at her. Which choice would keep her off the Island of Conclusions?",
  ["Ask the friend what is wrong before deciding", "Stay away from the friend for the whole week",
   "Tell everyone the friend is in a bad mood", "Decide the friend never really liked her"],
  "Which choice checks the facts first?",
  ["A frown could mean many things.",
   "Deciding it is about her is a jump.",
   "Asking first gets the real reason.",
   "So asking keeps her off the island."],
  "**Ask the friend what is wrong before deciding.** Every other choice acts on a guess as if it were a fact.",
  "When you feel sure fast, that is the moment to check.")
O(Q, 2, "Put these events from the chapter in the order they happen.",
  ["The people fire the cannon at the fortress",
   "All the stored sounds pour out at once",
   "The Soundkeeper admits her plan was a mistake",
   "The travelers land on the Island of Conclusions"],
  "The valley's story finishes before the journey goes on.",
  ["The cannon fires first.",
   "The fortress bursts and the sounds pour out.",
   "Then the Soundkeeper admits her mistake.",
   "Afterward the travelers move on and land on the island."],
  "**Cannon, sounds, admission, island.** The chapter finishes one adventure and starts the next.",
  "A chapter can hold the end of one problem and the start of another.")
chapter(13, C, Q,
  "Chapter 13 of The Phantom Tollbooth: the people fire the sound Milo smuggled out at the Soundkeeper's fortress, it "
  "bursts open, and every sound pours out. The Soundkeeper admits that trying to improve sound with silence was a "
  "mistake. Then the travelers jump to conclusions and land on the Island of Conclusions, where Canby explains that it "
  "is far easier to jump there than to get away again.",
  "The Island of Conclusions turns a common saying into a place, which makes it easy to remember: deciding too fast is "
  "quick, and getting back out of it is hard.",
  ["Explain how the Valley of Sound gets its sounds back.",
   "Say what the Soundkeeper admits.",
   "Explain what jumping to conclusions means and why it is a trap.",
   "Retell the chapter's main events in order."],
  NOTE(13, "How the travelers get off the island is left out, because the sources checked did not agree on it."),
  "Read the cards once, then take the quiz.", 8)

# =================================================================== ch 14
C, Q = [], []
card(C, 'Three roads',
     "**The road splits three ways, and a sign gives the distance to Digitopolis in many different units.**\n"
     "• The travelers cannot tell which road to take.",
     "Lots of numbers, and still no answer.")
card(C, 'The Dodecahedron',
     "**A figure with twelve faces, each showing a different expression.**\n"
     "• One face for smiling, one for laughing, one for crying, and so on.\n"
     "• A dodecahedron is a real solid shape with twelve flat faces.",
     "Dodeca means twelve.")
card(C, 'Directions as a word problem',
     "**Asked which road to take, the Dodecahedron answers with a long, tangled word problem about cars, speeds and roads.**\n"
     "• Milo and the Humbug cannot make sense of it.",
     "In Digitopolis, even directions come as math.")
card(C, 'The numbers mine',
     "**The Dodecahedron leads the travelers into a mine where numbers are dug out of the ground.**\n"
     "• He takes them there because Milo does not seem to think much of numbers.",
     "Numbers treated like gold.")
card(C, 'The Mathemagician',
     "**The ruler of Digitopolis, in a flowing robe covered with equations.**\n"
     "• When the Humbug asks about gems, he is shown a huge pile of precious stones.\n"
     "• In this mine, numbers are the treasure and the stones are just what gets dug up along the way.",
     "A mathematician who is also a magician.")
card(C, 'Ponder: what is precious?',
     "**What counts as precious depends on who is counting.**\n"
     "• Why might a mathematician value a number over a diamond?\n"
     "• What do you treasure that someone else might throw away?",
     "Think of something in your room that matters only to you.")

M(Q, 1, "How many faces does the Dodecahedron have?",
  ["Twelve", "Two", "Six", "Twenty"],
  "Dodeca is the Greek word for this number.",
  ["A dodecahedron is a real shape.",
   "Dodeca means twelve.",
   "So the Dodecahedron has twelve faces."],
  "**Twelve.** The character is named after the real twelve-faced solid, and each face shows a different feeling.",
  "Shape names often hide a number: a pentagon has five sides, an octagon eight.")
M(Q, 1, "Why does the Dodecahedron have so many faces?",
  ["Each one shows a different expression", "Each one belongs to a different king",
   "Each one can see down a different road", "Each one speaks a different language"],
  "Think about what a face can do.",
  ["Faces show feelings.",
   "He has one face for smiling, one for laughing, one for crying.",
   "So each face shows a different expression."],
  "**Each one shows a different expression.** He turns a face to match the feeling, instead of changing one face the way people do.",
  "It is a playful way to picture all the feelings a person can have.")
M(Q, 2, "When the travelers ask which road to take, how does the Dodecahedron answer?",
  ["With a long, tangled word problem", "By drawing a simple map in the dirt",
   "By pointing straight down the middle road", "By refusing to answer them at all"],
  "Remember what kind of place Digitopolis is.",
  ["Digitopolis is the land of numbers.",
   "The Dodecahedron thinks in math.",
   "So he answers with a word problem about cars, speeds and roads."],
  "**With a long, tangled word problem.** In Digitopolis, even a simple question comes back as math.",
  "Notice how each land in the book has its own way of talking.")
M(Q, 2, "In the mine, what is being dug out of the ground?",
  ["Numbers", "Words", "Colors", "Sounds"],
  "Think about where the mine is.",
  ["The mine is in Digitopolis.",
   "Digitopolis is the land of numbers.",
   "So the miners dig numbers out of the ground."],
  "**Numbers.** In Dictionopolis words were sold in a market; here numbers come out of a mine.",
  "Compare how the two kingdoms treat the thing they love most.")
M(Q, 2, "When the Humbug asks about gems, what is he shown?",
  ["A huge pile of precious stones treated as leftovers", "One tiny diamond kept safe under glass",
   "An empty room where gems used to be", "A locked chest he is not allowed to open"],
  "In this mine, numbers are the real treasure.",
  ["The Humbug expects gems to be valuable.",
   "The Mathemagician shows him a huge pile of precious stones.",
   "Here they are just what gets dug up along the way to the numbers."],
  "**A huge pile of precious stones treated as leftovers.** What the Humbug thinks is treasure is just rubble to the miners.",
  "The joke works because it flips what we usually think is valuable.")
M(Q, 3, "In Digitopolis, numbers are mined like treasure and gems are leftovers. What idea does that suggest?",
  ["What counts as valuable depends on what a place cares about", "Gems are worthless everywhere in the world, not just here",
   "Numbers are very hard to find anywhere outside a mine", "Miners should be allowed to keep the gems for themselves"],
  "Think about why the two places value different things.",
  ["Most people would call gems valuable.",
   "In Digitopolis, numbers matter most.",
   "So value depends on what people care about."],
  "**What counts as valuable depends on what a place cares about.** The book keeps asking whether words or numbers matter more, and this scene shows how much depends on who you ask.",
  "Words in one kingdom, numbers in the other: watch for that tug-of-war.")
M(Q, 3, "What is the most likely reason the Dodecahedron takes Milo into the mine instead of just telling him numbers matter?",
  ["Seeing where numbers come from can change his mind more than being told", "The mine is the only road that leads anywhere in Digitopolis",
   "He wants Milo to stay behind and work there as a miner", "He is lost himself and needs Milo to help him find the way"],
  "Is it easier to believe something you are told, or something you see?",
  ["Milo does not seem to think much of numbers.",
   "Telling him otherwise might not change his mind.",
   "Showing him how numbers are treasured might.",
   "So the mine is a way to show, not just tell."],
  "**Seeing can change his mind more than being told.** Showing someone something often works better than arguing.",
  "Writers use this too: show the reader, do not just tell.")
O(Q, 2, "Put these events from the chapter in the order they happen.",
  ["The road splits three ways",
   "The Dodecahedron appears to help",
   "The Dodecahedron leads them into the mine",
   "The travelers meet the Mathemagician"],
  "First they need directions.",
  ["The travelers reach a fork with three roads.",
   "The Dodecahedron appears and answers with a word problem.",
   "He leads them into the numbers mine.",
   "There they meet the Mathemagician."],
  "**Fork, Dodecahedron, mine, Mathemagician.** The chapter walks them step by step into Digitopolis.",
  "A guide character often leads the hero to someone more important.")
chapter(14, C, Q,
  "Chapter 14 of The Phantom Tollbooth: the road splits three ways, and the travelers meet the Dodecahedron, a figure "
  "with twelve faces that each show a different expression. He answers their question about directions with a tangled "
  "word problem, then leads them into a mine where numbers are dug out of the ground. There they meet the "
  "Mathemagician, ruler of Digitopolis, and the Humbug is shown a pile of precious stones treated as leftovers.",
  "Digitopolis is the numbers half of the book's big argument about whether words or numbers matter more. This "
  "chapter shows how differently a place can value things.",
  ["Describe the Dodecahedron and explain its name.",
   "Explain what is mined in Digitopolis and what is thrown aside.",
   "Explain the idea that what is valuable depends on who is counting.",
   "Retell the chapter's main events in order."],
  NOTE(14, "The Dodecahedron's word problem is described rather than reproduced."),
  "Read the cards once, then take the quiz.", 8)

# =================================================================== ch 15
C, Q = [], []
card(C, 'Subtraction stew',
     "**A stew that makes you hungrier the more you eat.**\n"
     "• The Humbug eats bowl after bowl and ends up starving.\n"
     "• In Digitopolis people eat when they are full and stop when they are hungry.",
     "Each bowl subtracts, instead of adding.")
card(C, 'The magic staff',
     "**The Mathemagician's staff looks like a giant pencil.**\n"
     "• He moves everyone to his workshop by erasing what is around them.",
     "A pencil can write a world, and erase one.")
card(C, 'The biggest number',
     "**Asked for the biggest number, the Mathemagician shows Milo an enormous 3.**\n"
     "• Asked for the longest, he shows a very long, stretched-out 8.\n"
     "• Milo meant the number worth the most, which is a different question.",
     "Big on the page is not the same as big in value.")
card(C, 'Infinity',
     "**Numbers never end: whatever number you name, there is always a bigger one.**\n"
     "• The Mathemagician talks about infinity when Milo asks for the greatest number.",
     "Add one more, and one more, forever.")
card(C, 'The staircase',
     "**The Mathemagician points Milo to a staircase he says leads to infinity.**\n"
     "• Milo is too curious to resist and starts to climb.\n"
     "• He tells Tock and the Humbug he will be back in a few minutes.",
     "Curiosity pulls Milo up the first step.")
card(C, 'Say what you mean',
     "**The Mathemagician answers the words Milo uses, not what Milo means.**\n"
     "• Biggest can mean size on the page or the amount a number stands for.\n"
     "• In Digitopolis, you have to say exactly what you mean.",
     "Clear questions get clear answers.")
card(C, 'Ponder: could you reach infinity?',
     "**If you climbed one step every second, would you ever get there?**\n"
     "• What do you guess Milo will find on the stairs?\n"
     "• Is a place you can never reach still worth heading toward?",
     "Make a guess now and check it in the next chapter.")

M(Q, 1, "What is strange about subtraction stew?",
  ["The more you eat, the hungrier you get", "It tastes different with every spoonful",
   "It disappears before you can taste it", "It can only be eaten with a pencil"],
  "Think about what subtraction does.",
  ["Subtraction takes away.",
   "Each bowl takes away fullness instead of adding it.",
   "So the more you eat, the hungrier you get."],
  "**The more you eat, the hungrier you get.** The Humbug finds out the hard way, bowl after bowl.",
  "The name of the dish tells you the joke.")
M(Q, 2, "In Digitopolis, when do people eat?",
  ["When they are full, and they stop once they are hungry", "Only on days whose dates are even numbers",
   "Exactly three times a day, right on the minute", "Whenever the Mathemagician rings his dinner bell"],
  "Everything about the stew is backwards.",
  ["Subtraction stew makes you hungrier.",
   "So people there eat when they are already full.",
   "They keep eating until they are hungry."],
  "**When they are full, stopping once they are hungry.** It is the opposite of what the travelers are used to, which fits a stew that subtracts.",
  "Many jokes in this book work by flipping an everyday rule.")
M(Q, 1, "What does the Mathemagician's magic staff look like?",
  ["A giant pencil", "A golden ruler", "A glowing wand", "A tall clock hand"],
  "Think about a tool for doing math on paper.",
  ["The Mathemagician works with numbers.",
   "His staff is a math tool, made huge.",
   "It looks like a giant pencil."],
  "**A giant pencil.** He even uses it to erase the room around them and move them to his workshop.",
  "A pencil fits a ruler whose magic is math.")
M(Q, 2, "Milo asks for the biggest number, and the Mathemagician shows him an enormous 3. Why is that a joke?",
  ["It is huge in size, but Milo meant the number worth the most", "Three is the Mathemagician's lucky number",
   "Three is the only number allowed in Digitopolis", "The 3 is too heavy for anyone to lift"],
  "There are two ways a number can be big.",
  ["A number can be big on the page.",
   "Or it can stand for a big amount.",
   "The 3 is big on the page but small in value.",
   "Milo meant the number worth the most."],
  "**It is huge in size, but Milo meant the number worth the most.** The Mathemagician answers the words, not the meaning.",
  "When an answer seems silly, check whether the question was clear.")
M(Q, 2, "What does infinity mean?",
  ["Numbers go on forever; there is always a bigger one", "The largest number anyone has ever written",
   "A number too long to fit on a page", "The last step at the top of a staircase"],
  "Can you ever name the very last number?",
  ["Pick any number.",
   "You can always add one more.",
   "So there is no last number.",
   "Infinity means numbers go on forever."],
  "**Numbers go on forever; there is always a bigger one.** That is why there can be no biggest number at all.",
  "Try naming the biggest number you can think of, then add one.")
M(Q, 3, "Why does the Mathemagician keep giving Milo answers he did not want?",
  ["He answers exactly the words Milo used, not what Milo meant", "He does not want Milo to learn anything at all",
   "He cannot hear Milo very well inside his workshop", "He is too busy with his own work to listen"],
  "Look closely at how Milo words his questions.",
  ["Milo asks for the biggest number and gets a huge 3.",
   "He asks for the longest and gets a stretched 8.",
   "Each answer fits his words exactly.",
   "None fits what he meant."],
  "**He answers exactly the words Milo used.** It teaches Milo, and the reader, to say exactly what you mean.",
  "This is a good habit for math class too: read the question carefully.")
M(Q, 2, "Why does Milo start up the staircase?",
  ["He is too curious to resist seeing infinity", "The Mathemagician orders him to climb it",
   "He is trying to get away from the stew", "Tock tells him the way home is up there"],
  "Think about what kind of boy Milo is becoming.",
  ["The Mathemagician says the stairs lead to infinity.",
   "Milo wants to see it for himself.",
   "He starts climbing, saying he will be back soon."],
  "**He is too curious to resist.** At the start of the book Milo was bored by everything; here he cannot wait to find out.",
  "Notice how much Milo has changed since chapter 1.")
O(Q, 2, "Put these events from the chapter in the order they happen.",
  ["The travelers are served subtraction stew",
   "The staff erases the room to reach the workshop",
   "Milo is shown an enormous 3",
   "Milo starts climbing the stairs to infinity"],
  "The meal comes first.",
  ["They eat subtraction stew first.",
   "The Mathemagician erases the room to move them to the workshop.",
   "Milo asks for the biggest number and is shown a huge 3.",
   "Last, he starts climbing toward infinity."],
  "**Stew, workshop, the 3, the stairs.** Each step builds toward the big idea of the chapter, infinity.",
  "A chapter title often names where the chapter is heading.")
chapter(15, C, Q,
  "Chapter 15 of The Phantom Tollbooth: the travelers eat subtraction stew, which makes them hungrier the more they "
  "eat. The Mathemagician erases the room with his pencil-shaped staff to bring them to his workshop. When Milo asks "
  "for the biggest number he is shown an enormous 3, and when he explains he meant the greatest, the Mathemagician "
  "talks about infinity and points him to a staircase. Milo starts to climb.",
  "This chapter is full of jokes that turn on exact wording, and it introduces infinity, one of the biggest ideas in "
  "math, in a way a reader can picture.",
  ["Explain why subtraction stew makes you hungrier.",
   "Explain why the enormous 3 is a joke about wording.",
   "Explain what infinity means.",
   "Retell the chapter's main events in order."],
  NOTE(15, "What Milo finds on the stairs belongs to chapter 16 and is not mentioned here."),
  "Read the cards once, then take the quiz.", 8)

# =================================================================== ch 16
C, Q = [], []
card(C, 'The endless stairs',
     "**Milo climbs and climbs toward infinity, and the stairs never end.**\n"
     "• Infinity is not a place you can reach by climbing.\n"
     "• He decides to turn back.",
     "You cannot get to the end of something endless.")
card(C, 'The .58 boy',
     "**A boy on the stairs who is only .58 of a person.**\n"
     "• His family is the average family: a mother, a father and 2.58 children.\n"
     "• He is the .58.",
     "A joke on how averages can come out as parts of people.")
card(C, 'Averages',
     "**An average is what you get when you share a total out evenly.**\n"
     "• No real family has 2.58 children.\n"
     "• Milo says averages are not real; the boy insists they are still useful.",
     "Not real, but still useful: both can be true.")
card(C, 'Agreeing to disagree',
     "**The Mathemagician will let the princesses be rescued only if Milo can prove he and King Azaz have ever agreed.**\n"
     "• Milo points out that if they always disagree, they have agreed to disagree.\n"
     "• So they have agreed on something after all.",
     "Even a quarrel can be something two people share.")
card(C, 'The pencil',
     "**The Mathemagician gives Milo a small version of his magic staff: a pencil.**\n"
     "• The Humbug scoffs that it is just a pencil.\n"
     "• The Mathemagician answers that once you learn to use it, it can do a great deal.",
     "An ordinary tool, in the right hands.")
card(C, 'The Everpresent Wordsnatcher',
     "**A large, very dirty bird from a place called Context, whose job is taking the words right out of your mouth.**\n"
     "• He says he is not a demon.\n"
     "• When Milo calls out for him to wait, he answers with his weight.",
     "Wait or weight: the bird hears the word that sounds the same.")
card(C, 'Ponder: was it a fair win?',
     "**Is agreeing to disagree really an agreement?**\n"
     "• Did Milo win fairly, or with a trick?\n"
     "• Have you ever agreed to disagree with someone?",
     "Try arguing both sides.")

M(Q, 1, "Why is the boy Milo meets on the stairs only part of a boy?",
  ["His family has the average 2.58 children, and he is the .58", "A wizard once cut him in half as a punishment",
   "He is still slowly growing into the rest of himself", "He left the rest of himself at home that morning"],
  "Think about averages.",
  ["The boy's family is the average family.",
   "The average family has 2.58 children.",
   "Two whole children, plus .58 of one.",
   "He is the .58."],
  "**His family has the average 2.58 children, and he is the .58.** The joke shows how an average can describe a family that does not exist.",
  "Averages are useful, but no real family has part of a child.")
M(Q, 2, "Why does Milo give up climbing toward infinity?",
  ["He realizes the stairs will never end", "He is afraid of heights",
   "The Mathemagician calls him back down", "The boy blocks his way up"],
  "Think about what infinity means.",
  ["Infinity means going on forever.",
   "So the stairs to infinity never end.",
   "Milo realizes he can never reach the top.",
   "He turns back."],
  "**He realizes the stairs will never end.** That is exactly what infinity means.",
  "Some goals are directions to head in, not places to arrive.")
M(Q, 3, "Milo says averages are not real, since no family has 2.58 children. What does the boy insist?",
  ["Averages can still be useful even if nobody matches them", "Every family really does have part of a child",
   "Averages are only for grown-ups to use", "Numbers are less important than words"],
  "Can something be useful without being exactly real?",
  ["Milo is right that no family has 2.58 children.",
   "But an average still tells you something about many families.",
   "The boy insists averages are useful anyway."],
  "**Averages can still be useful even if nobody matches them.** Both of them have a point, which is what makes the scene interesting.",
  "Class averages and average rainfall are useful the same way.")
M(Q, 2, "What does the Mathemagician say Milo must prove before he will agree to the rescue?",
  ["That he and King Azaz have ever agreed", "That Milo can solve the hardest problem",
   "That the princesses want to come home", "That Milo can climb all the way to infinity"],
  "The Mathemagician and Azaz are known for arguing.",
  ["The Mathemagician and King Azaz always disagree.",
   "So he refuses to agree with Azaz about the rescue.",
   "He sets a condition: prove they have ever agreed."],
  "**That he and King Azaz have ever agreed.** He thinks it can never be proved, which is what makes Milo's answer clever.",
  "Watch for conditions that look unbeatable; a clever answer often hides in the wording.")
M(Q, 3, "How does Milo win the Mathemagician's agreement?",
  ["He points out that always disagreeing means they agreed to disagree", "He tricks him into signing his name on a blank page",
   "He promises to bring him back a giant 3 from the workshop", "He gets King Azaz to come and apologize to him first"],
  "Look closely at the Mathemagician's own condition.",
  ["The condition was to prove the two kings ever agreed.",
   "They always disagree.",
   "That means they agree to disagree.",
   "So they have agreed on something, and the condition is met."],
  "**He points out they have agreed to disagree.** Milo uses the Mathemagician's own words to win, the way the Mathemagician used Milo's words against him before.",
  "Careful wording can work for you as well as against you.")
M(Q, 2, "When the Humbug scoffs that the Mathemagician's gift is just a pencil, what is the answer he gets?",
  ["Once you learn to use it, it can do a great deal", "It is the only pencil left in all of Digitopolis",
   "It will write all by itself when it is needed", "It must be given back when the journey ends"],
  "Think about what a pencil can do in skilled hands.",
  ["The gift is a small version of the magic staff.",
   "The Humbug thinks a pencil is nothing special.",
   "The Mathemagician says it can do a great deal once you learn to use it."],
  "**Once you learn to use it, it can do a great deal.** An ordinary tool becomes powerful with skill, which is true of most tools.",
  "Keep an eye on the pencil; gifts in stories often matter later.")
M(Q, 2, "The Everpresent Wordsnatcher's job is taking the words right out of your mouth. What does that saying usually mean?",
  ["Saying what someone was just about to say", "Stealing food off someone's plate",
   "Making someone forget how to speak", "Correcting someone's spelling"],
  "People use this saying when they agree with you.",
  ["The saying is used in everyday talk.",
   "It means someone said what you were about to say.",
   "The bird makes the saying literal by snatching words."],
  "**Saying what someone was just about to say.** The bird turns the saying into a real job, the same trick as jumping to conclusions.",
  "Look for sayings that the book turns into characters or places.")
O(Q, 2, "Put these events from the chapter in the order they happen.",
  ["Milo meets a boy who is only .58 of a person",
   "Milo turns back down the stairs",
   "Milo wins the Mathemagician's agreement to the rescue",
   "A dirty bird snatches words in the dark"],
  "The chapter starts on the stairs.",
  ["On the stairs, Milo meets the .58 boy.",
   "He realizes the stairs never end and turns back.",
   "He wins the Mathemagician's agreement.",
   "On the road toward the Mountains of Ignorance, they meet the Wordsnatcher."],
  "**Stairs, turning back, agreement, the bird.** The chapter finishes Digitopolis and starts the last, darkest part of the journey.",
  "When the setting gets darker, the story is usually heading into danger.")
chapter(16, C, Q,
  "Chapter 16 of The Phantom Tollbooth: on the endless stairs to infinity Milo meets a boy who is only .58 of a "
  "person, from the average family of 2.58 children, and turns back. He wins the Mathemagician's agreement to rescue "
  "the princesses by pointing out that he and King Azaz have agreed to disagree, and is given a small pencil like the "
  "Mathemagician's staff. Heading toward the Mountains of Ignorance, the travelers meet the Everpresent Wordsnatcher, a "
  "dirty bird from Context who takes the words out of your mouth.",
  "This chapter is about thinking carefully: averages that are useful but not real, and an argument won by reading a "
  "condition exactly as it was said.",
  ["Explain the .58 boy and what it shows about averages.",
   "Explain how Milo wins the Mathemagician's agreement.",
   "Explain the joke behind the Wordsnatcher's job.",
   "Retell the chapter's main events in order."],
  NOTE(16, "The pencil Milo receives is described only by what the Mathemagician says about it."),
  "Read the cards once, then take the quiz.", 8)

# =================================================================== ch 17
C, Q = [], []
card(C, 'The Terrible Trivium',
     "**A well-dressed gentleman with no face, who keeps people busy with small, pointless jobs.**\n"
     "• He is a demon of wasted effort and worthless tasks.\n"
     "• If he can, he will keep the travelers busy forever.",
     "Trivial means small and unimportant.")
card(C, 'The three jobs',
     "**Moving a pile of sand with tweezers, emptying a well with an eyedropper, and digging through a cliff with a needle.**\n"
     "• Each job can be done one tiny bit at a time.\n"
     "• None of them would ever really be finished.",
     "Busy is not the same as useful.")
card(C, 'The pencil does the math',
     "**Milo uses the pencil from the Mathemagician to work out how long the jobs would take: more than eight hundred years.**\n"
     "• That is when the travelers see what the man really is.",
     "A little math can show a trap for what it is.")
card(C, 'The Demon of Insincerity',
     "**A voice that shouts for the travelers to run, and leads them straight into a pit.**\n"
     "• He never means what he says.\n"
     "• Insincere means not honest about what you really think.",
     "A helpful-sounding voice can still be lying.")
card(C, 'The Gelatinous Giant',
     "**A huge demon with no real shape of his own, who copies whatever is near him so he can blend in.**\n"
     "• The travelers end up in his hand.\n"
     "• He is afraid of new ideas.",
     "Gelatin takes the shape of whatever it is poured into.")
card(C, 'Escaping the Giant',
     "**Milo threatens to open his box and let out all the ideas in it, and the Giant lets them go.**\n"
     "• The box was a gift from King Azaz.\n"
     "• A demon who hides from change can be beaten with ideas.",
     "Ideas are the one thing a copycat fears.")
card(C, 'Ponder: what are your Trivium jobs?',
     "**What small, busy task do you sometimes do to avoid something important?**\n"
     "• How can you tell busy from useful?",
     "Think about the last time you tidied your desk instead of starting homework.")

M(Q, 1, "Which tool does the Terrible Trivium give for moving a pile of sand?",
  ["Tweezers", "A shovel", "A bucket", "A wheelbarrow"],
  "He wants the job to take forever.",
  ["The Trivium wastes people's time.",
   "So he hands out the most useless tool for each job.",
   "For a pile of sand, that is tweezers."],
  "**Tweezers.** Moving sand one grain at a time is busy work that never ends, which is exactly what he wants.",
  "The other three are the tools you would actually use.")
M(Q, 2, "How do the travelers find out how long the Trivium's jobs would take?",
  ["Milo works it out with the Mathemagician's pencil", "The Trivium tells them, proud of his jobs",
   "Tock counts the seconds on the clock inside him", "The Humbug makes a wild guess that happens to be right"],
  "Remember the gift Milo was given in Digitopolis.",
  ["Milo has the small pencil from the Mathemagician.",
   "He uses it to figure out how long the jobs would take.",
   "The answer is more than eight hundred years."],
  "**Milo works it out with the Mathemagician's pencil.** The gift the Humbug laughed at turns out to be what saves them.",
  "A tool you learn to use can get you out of trouble.")
M(Q, 2, "What kind of demon is the Terrible Trivium?",
  ["One who wastes your time on pointless jobs", "One who tells lies about which way to go",
   "One who snatches the words from your mouth", "One who copies the shape of what is near"],
  "Think about the jobs he gives them.",
  ["He gives jobs like moving sand with tweezers.",
   "Each job is small, busy and pointless.",
   "He is a demon of wasted time."],
  "**One who wastes your time on pointless jobs.** He does not fight; he just keeps you busy so you never get anywhere.",
  "The quietest dangers can be the hardest to notice.")
M(Q, 2, "A voice shouts for the travelers to run, and they fall into a pit. Who was the voice?",
  ["The Demon of Insincerity", "The Terrible Trivium",
   "The Everpresent Wordsnatcher", "The Gelatinous Giant"],
  "This demon never means what he says.",
  ["The voice sounds like it is helping.",
   "Following it leads them into a pit.",
   "The voice belongs to the Demon of Insincerity."],
  "**The Demon of Insincerity.** He sounds helpful, but he never means what he says.",
  "A friendly voice is not proof of a friendly plan.")
M(Q, 2, "One demon in this chapter is called the Demon of Insincerity. What does insincere mean?",
  ["Not honest about what you really think", "Too shy to speak up in a group",
   "Very loud and bossy with others", "Unable to make up your mind"],
  "Sincere means honest and meant.",
  ["Sincere means you mean what you say.",
   "The prefix in- means not.",
   "So insincere means not honest about what you really think."],
  "**Not honest about what you really think.** The demon's name tells you not to trust his advice.",
  "Watch the prefix in-: it often means not, as in incorrect or incomplete.")
M(Q, 2, "Why does the Gelatinous Giant copy the shape of whatever is near him?",
  ["So he can blend in and never stand out", "So he can sneak up on travelers",
   "Because he is practicing to be an artist", "Because the Mathemagician ordered it"],
  "Think about what he is afraid of.",
  ["The Giant has no shape of his own.",
   "He copies what is around him.",
   "That way he blends in and never has to be different."],
  "**So he can blend in and never stand out.** He would rather be like everything else than risk anything new.",
  "Gelatin takes the shape of its mold, and so does he.")
M(Q, 3, "Why would ideas frighten a creature like the Gelatinous Giant?",
  ["New ideas mean change, and he only wants to blend in", "Ideas are heavy and might crush him",
   "He thinks ideas are a kind of fire that burns", "He has never heard anyone speak before"],
  "What does a new idea ask you to do?",
  ["The Giant copies what is around him to stay the same.",
   "A new idea asks you to think or act differently.",
   "That is exactly what he is afraid of."],
  "**New ideas mean change, and he only wants to blend in.** Milo's threat works because it aims at the Giant's real fear.",
  "Characters in this book are often beaten by the thing their name says they lack.")
O(Q, 2, "Put these events from the chapter in the order they happen.",
  ["The Trivium sets them pointless jobs",
   "Milo works out how long the jobs would take",
   "A voice leads them into a pit",
   "The travelers end up in the Gelatinous Giant's hand"],
  "First comes the gentleman with no face.",
  ["The Trivium gives them pointless jobs.",
   "Milo uses the pencil to work out the time.",
   "They flee, and a voice leads them into a pit.",
   "After climbing out, they end up in the Giant's hand."],
  "**Jobs, math, pit, Giant.** Each demon tries a different way to stop them.",
  "The demons are named for bad habits, so each danger is a habit to avoid.")
chapter(17, C, Q,
  "Chapter 17 of The Phantom Tollbooth: in the Mountains of Ignorance a well-dressed gentleman with no face, the "
  "Terrible Trivium, sets the travelers pointless jobs until Milo uses the Mathemagician's pencil to show they would "
  "take more than eight hundred years. Running away, they follow a voice into a pit; it belongs to the Demon of "
  "Insincerity, who never means what he says. Then they are caught by the Gelatinous Giant, who copies whatever is near "
  "him and is afraid of ideas, and Milo frightens him by threatening to let out the ideas in his box.",
  "Each demon is named for a bad habit of mind, which makes this chapter a list of traps worth knowing: busywork, "
  "insincerity, and being afraid to think anything new.",
  ["Describe the Terrible Trivium and his jobs.",
   "Explain what insincere means and how the Demon of Insincerity tricks them.",
   "Explain why ideas frighten the Gelatinous Giant.",
   "Retell the chapter's main events in order."],
  NOTE(17, "The Trivium's pointless jobs make a natural conversation about busywork."),
  "Read the cards once, then take the quiz.", 8)

# =================================================================== ch 18
C, Q = [], []
card(C, 'The Senses Taker',
     "**A small round man at the foot of the stairs who asks question after question and writes every answer in his book.**\n"
     "• The questions get more and more pointless.\n"
     "• His name is a pun on census taker: someone who counts people and records facts about them.",
     "He takes your answers, and then he tries to take more.")
card(C, 'The illusions',
     "**After the questions, he shows each traveler the fantasy he would like best.**\n"
     "• Lost in them, they forget the castle and the demons behind them.",
     "The nicest dream can still be a trap.")
card(C, 'Laughter breaks the spell',
     "**The package of sounds Milo has been carrying breaks open, and laughter fills the air.**\n"
     "• The Senses Taker can take many senses, but not a sense of humor.\n"
     "• The spell breaks, and the travelers race up the stairs.",
     "A laugh brings you back to what is real.")
card(C, 'Rhyme and Reason',
     "**At the top of the stairs, the travelers find the two princesses in the Castle in the Air.**\n"
     "• It is where they were banished.\n"
     "• When Milo talks about his mistakes, Reason tells him mistakes are fine as long as he learns from them.",
     "The princesses he set out to rescue, at last.")
card(C, 'Castle in the air',
     "**A real saying: a castle in the air is a dream or plan with nothing holding it up.**\n"
     "• In the book it is a real castle, high above the mountains.\n"
     "• When the stairway is lost, it drifts loose.",
     "Another saying the book makes real.")
card(C, 'Time flies',
     "**With the castle drifting, Tock flies everyone down.**\n"
     "• It is a pun: time flies, and Tock is a watchdog with a clock in him.",
     "The oldest joke about clocks, put to work.")
card(C, 'Ponder: which fantasy would trap you?',
     "**What would the Senses Taker show you?**\n"
     "• Why might laughter be the thing that breaks the spell?",
     "Think about what you daydream about most.")

M(Q, 1, "What does the Senses Taker do when the travelers reach the stairs?",
  ["Asks endless questions and writes down the answers", "Challenges them all to a race up to the top",
   "Sells them tickets to go and visit the castle", "Sings a song that slowly puts them to sleep"],
  "Think about his name.",
  ["His name sounds like census taker.",
   "A census taker asks questions and records facts.",
   "He asks question after question and writes every answer down."],
  "**Asks endless questions and writes down the answers.** The questions get more pointless as they go, wasting the travelers' time.",
  "It is a joke about long forms that never end.")
M(Q, 2, "The Senses Taker's name is a pun. On what?",
  ["Census taker, a person who counts people and records facts", "Sense of direction, the skill of finding your way",
   "Sentence maker, someone whose job is writing books", "Fence maker, someone who builds walls around fields"],
  "Say his name out loud.",
  ["Senses Taker sounds like census taker.",
   "A census taker counts people and writes down facts about them.",
   "That is exactly what he does with his questions."],
  "**Census taker.** And he also tries to take their senses, so the name works both ways.",
  "Many names in this book work twice.")
M(Q, 2, "What finally breaks the Senses Taker's spell?",
  ["Laughter pouring out of Milo's package of sounds", "Tock's alarm ringing at full volume",
   "The princesses calling down from above", "The Humbug stepping on his foot"],
  "Think of the one sense he cannot take.",
  ["Each traveler is lost in a favorite fantasy.",
   "The package of sounds Milo carries breaks open.",
   "Laughter fills the air, and the spell breaks."],
  "**Laughter from Milo's package of sounds.** The Senses Taker can take many senses, but not a sense of humor.",
  "Being able to laugh helps you see what is real.")
M(Q, 3, "The Senses Taker can steal many senses but not a sense of humor. What idea does that suggest?",
  ["Being able to laugh helps you see through tricks", "Jokes are more important than facts",
   "Taking things seriously is the safest way", "Only children have a sense of humor"],
  "Think about what laughter does to the spell.",
  ["The spell works by trapping them in fantasies.",
   "Laughter breaks it.",
   "So a sense of humor helps you see what is really happening."],
  "**Being able to laugh helps you see through tricks.** A sense of humor keeps you from taking a trap too seriously.",
  "The book's heroes win with wit more than with strength.")
M(Q, 1, "Who do the travelers find inside the Castle in the Air?",
  ["The princesses Rhyme and Reason", "King Azaz and the Mathemagician",
   "The Soundkeeper and the Dynne", "Chroma and his orchestra"],
  "Think about why they set out on this journey.",
  ["The quest was to rescue two princesses.",
   "They were banished to the Castle in the Air.",
   "So the travelers find Rhyme and Reason there."],
  "**The princesses Rhyme and Reason.** After the whole journey, Milo finally reaches the people he set out to rescue.",
  "The goal of a quest is usually reached near the end of a book.")
M(Q, 2, "Outside the book, what does it mean to say a plan is a castle in the air?",
  ["It is a dream with nothing holding it up", "It is a plan that is sure to work",
   "It is a building made out of clouds", "It is a secret place to hide away"],
  "Picture a castle with no ground under it.",
  ["A castle needs solid ground.",
   "One in the air has nothing holding it up.",
   "So a castle in the air is a dream with no real support."],
  "**A dream with nothing holding it up.** In the book it is a real castle, and it drifts loose once the stairway is lost.",
  "The book keeps turning sayings into real things.")
M(Q, 2, "How do they all get down once the castle is drifting loose?",
  ["Tock flies them down, because time flies", "They slide down a rope made of words",
   "The castle lands gently all by itself", "The Gelatinous Giant catches them"],
  "Tock has a clock in him.",
  ["The stairway is lost and the castle drifts.",
   "Tock is a watchdog with a clock.",
   "Time flies, so Tock flies, carrying everyone down."],
  "**Tock flies them down, because time flies.** The saying turns into a real escape.",
  "One more saying made real: watch for them.")
O(Q, 2, "Put these events from the chapter in the order they happen.",
  ["The Senses Taker questions the travelers",
   "Each traveler is lost in a favorite fantasy",
   "Laughter breaks the spell",
   "The travelers meet the princesses in the castle"],
  "The questions come before the trick.",
  ["The Senses Taker asks his endless questions.",
   "He shows each one a fantasy.",
   "Laughter breaks the spell.",
   "They race up and meet the princesses."],
  "**Questions, fantasies, laughter, princesses.** The Senses Taker is the last thing between Milo and the castle.",
  "The final obstacle is often the trickiest.")
chapter(18, C, Q,
  "Chapter 18 of The Phantom Tollbooth: at the foot of the stairs the Senses Taker asks the travelers endless, pointless "
  "questions, then traps each of them in his favorite fantasy. The package of sounds Milo carries breaks open and "
  "laughter breaks the spell, because a sense of humor is the one sense that cannot be taken. They reach the Castle in "
  "the Air and meet the princesses Rhyme and Reason. When the castle drifts loose, Tock flies everyone down, because "
  "time flies.",
  "This chapter is where the quest reaches its goal, and it is packed with sayings made real: a census taker who takes "
  "senses, a castle in the air, and time that really flies.",
  ["Explain the pun in the Senses Taker's name.",
   "Explain why laughter breaks his spell.",
   "Explain the saying castle in the air.",
   "Retell the chapter's main events in order."],
  NOTE(18, "Reason's advice about mistakes is paraphrased on one card; it is worth reading that passage together, "
       "and worth checking against her copy if the wording matters."),
  "Read the cards once, then take the quiz.", 8)

# =================================================================== ch 19
C, Q = [], []
card(C, 'The chase',
     "**Tock lands, and the demons of the mountains race after the travelers.**\n"
     "• They have names like the Gorgons of Hate and Malice, the Gross Exaggeration and the Threadbare Excuse.",
     "Every bad habit of mind, all chasing at once.")
card(C, 'Demons with telling names',
     "**Each demon is named for a bad habit of thinking or acting.**\n"
     "• A gross exaggeration makes things sound much bigger than they are.\n"
     "• A threadbare excuse is worn out from too much use.",
     "Read each name as a habit to avoid.")
card(C, 'The army of Wisdom',
     "**Just as the demons are about to catch the travelers, a huge army from the Kingdom of Wisdom appears.**\n"
     "• King Azaz and the Mathemagician lead it together.\n"
     "• The demons give up and retreat.",
     "The two kings who never agreed, on the same side.")
card(C, 'The secret',
     "**King Azaz finally tells Milo the secret he had held back: the mission was impossible.**\n"
     "• Nobody told him before he set out.\n"
     "• If he had known, would he have tried?",
     "Some things are possible only until you know they are not.")
card(C, 'Rhyme and Reason return',
     "**Rhyme and Reason are declared rulers again, and a royal holiday with three days of celebration is announced.**",
     "With sense back in charge, the kingdom can be whole again.")
card(C, 'Ponder: better not to know?',
     "**Milo succeeded partly because he did not know the mission was impossible.**\n"
     "• Should Azaz have told him?\n"
     "• Is there something you managed because nobody told you it was too hard?",
     "Think of a time you surprised yourself.")

M(Q, 1, "Who leads the army that arrives to save the travelers?",
  ["King Azaz and the Mathemagician", "The Soundkeeper and Dr. Dischord",
   "The Dodecahedron and Canby", "The Senses Taker and the Trivium"],
  "Think of the two rulers who argued all book long.",
  ["A huge army comes from the Kingdom of Wisdom.",
   "Its leaders are the two rival rulers.",
   "King Azaz and the Mathemagician lead it together."],
  "**King Azaz and the Mathemagician.** The two kings who could never agree are finally on the same side.",
  "Notice what it takes to bring rivals together.")
M(Q, 1, "What do the demons do when the army appears?",
  ["They give up and retreat", "They fight on for a long time",
   "They capture King Azaz", "They join the army's parade"],
  "The army is huge.",
  ["The demons are about to catch the travelers.",
   "The army of Wisdom arrives.",
   "Seeing it, the demons give up and retreat."],
  "**They give up and retreat.** Ignorance cannot stand up to wisdom once it shows up in force.",
  "The book's land names tell you who wins this fight.")
M(Q, 2, "What secret does King Azaz finally tell Milo?",
  ["The mission had been impossible all along", "The princesses had been free the whole time",
   "Tock had really been a king in disguise", "The tollbooth had been a trick of his"],
  "Azaz held this back before Milo set out.",
  ["Azaz had hinted at a secret earlier in the book.",
   "Now the mission is done.",
   "He tells Milo it was impossible."],
  "**The mission had been impossible all along.** Milo did it anyway, partly because nobody told him.",
  "Ask yourself whether you would want to be told.")
M(Q, 3, "Why might the kings have kept that secret until the end?",
  ["Milo might not have tried if he had known", "They forgot to mention it to him",
   "They wanted the demons to win in the end", "They thought he would tell the princesses"],
  "How would you feel starting a quest you were told was impossible?",
  ["Being told something is impossible can stop you before you start.",
   "Milo did not know, so he kept going.",
   "So the kings kept quiet to let him try."],
  "**Milo might not have tried if he had known.** Not knowing let him try, and trying let him succeed.",
  "Believing you can is often the first step of doing it.")
M(Q, 2, "A demon called the Threadbare Excuse chases the travelers. What is a threadbare excuse?",
  ["A reason used so often that it is worn out", "An apology written on fancy cloth",
   "A good reason told with a big smile", "A brand-new and very clever reason"],
  "Threadbare describes cloth that has been used a lot.",
  ["Threadbare cloth is worn thin from use.",
   "An excuse is a reason for not doing something.",
   "A threadbare excuse has been used so often it is worn out."],
  "**A reason used so often that it is worn out.** Like the other demons, it is a bad habit given a body.",
  "Try naming one of your own threadbare excuses.")
M(Q, 2, "How is the return of Rhyme and Reason celebrated?",
  ["A royal holiday with three days of celebration", "A quiet dinner at the castle",
   "A parade through the Valley of Sound", "A single fireworks show at midnight"],
  "It is a very big occasion.",
  ["Rhyme and Reason are declared rulers again.",
   "A royal holiday is announced.",
   "It lasts three days."],
  "**A royal holiday with three days of celebration.** The whole kingdom celebrates because sense is back where it belongs.",
  "Big endings in stories often come with a celebration.")
M(Q, 3, "The princesses are named Rhyme and Reason, and without them the land fell into arguing. What does their return suggest?",
  ["Good sense and good judgment are back where they belong", "Poetry has turned out to matter more than math",
   "The two kings will never argue with each other again", "The demons have been welcomed into the kingdom"],
  "Think about the saying without rhyme or reason.",
  ["Without rhyme or reason means without any sense.",
   "The land fell into nonsense while the princesses were gone.",
   "Their return means sense is back in charge."],
  "**Good sense and good judgment are back where they belong.** Their names make the book's point: a kingdom needs both.",
  "The kings may still argue; the difference is that sense is back to settle it.")
O(Q, 2, "Put these events from the chapter in the order they happen.",
  ["Tock lands with everyone after the castle",
   "Demons chase the travelers",
   "The army of Wisdom appears",
   "King Azaz reveals the mission was impossible"],
  "The chapter starts with a landing.",
  ["Tock lands with everyone.",
   "The demons chase them.",
   "The army of Wisdom arrives and the demons retreat.",
   "Then Azaz tells Milo the secret."],
  "**Landing, chase, army, secret.** The danger comes first; the meaning comes once it is over.",
  "A story often saves its biggest idea for after the action.")
chapter(19, C, Q,
  "Chapter 19 of The Phantom Tollbooth: Tock lands with Milo, the Humbug and the princesses, and demons with names like "
  "the Gross Exaggeration and the Threadbare Excuse chase them. Just in time, a huge army from the Kingdom of Wisdom "
  "arrives, led by King Azaz and the Mathemagician, and the demons retreat. Azaz tells Milo the secret he had held "
  "back: the mission was impossible. Rhyme and Reason are restored and a three-day royal holiday is declared.",
  "This chapter carries one of the book's biggest ideas: some things are possible just because you do not know they "
  "are supposed to be impossible.",
  ["Explain how the demons' names describe bad habits.",
   "Describe who rescues the travelers and why it matters that both kings lead.",
   "Explain King Azaz's secret and why he kept it.",
   "Retell the chapter's main events in order."],
  NOTE(19, "Azaz's secret is worth talking through: would she rather have been told?"),
  "Read the cards once, then take the quiz.", 8)

# =================================================================== ch 20
C, Q = [], []
card(C, 'Heading home',
     "**Milo leaves his friends in the Lands Beyond and drives home through the tollbooth.**\n"
     "• Back in his room, he finds much less time has passed than the journey seemed to take.",
     "A long adventure, a short absence.")
card(C, 'The tollbooth is gone',
     "**The next day the tollbooth has vanished, and a note has been left for Milo.**\n"
     "• The note says other children need the tollbooth now.",
     "It was never meant to be his forever.")
card(C, 'The message',
     "**The note says Milo now knows the way, and can reach new places by himself if he really wants to.**",
     "He has learned to find adventure without help.")
card(C, 'Seeing with new eyes',
     "**Milo looks out his window and notices the blue sky and the green trees.**\n"
     "• The boy who was bored by everything at the start now sees how much there is to do.",
     "Nothing outside changed. Milo did.")
card(C, 'The whole journey',
     "**Every land Milo visited taught him to notice something: words, numbers, sounds, and how to think clearly.**\n"
     "• He set out bored and comes home curious.",
     "The journey was really about how to look at the world.")
card(C, 'Ponder: was the tollbooth ever magic?',
     "**What did Milo learn that he can keep without it?**\n"
     "• Where would you go first, if you knew the way?",
     "Think about what makes an ordinary day interesting.")

M(Q, 1, "When Milo gets home, how much time has passed?",
  ["Much less time than the journey seemed to take", "Exactly as long as the journey felt",
   "A full year, so everyone had been worried", "No time at all, because every clock had stopped"],
  "Think about how long the adventure felt.",
  ["The journey felt like it lasted a long time.",
   "Milo worries that people have missed him.",
   "Back home, much less time has passed than he expected."],
  "**Much less time than the journey seemed to take.** The adventure was huge, but the world at home had hardly moved.",
  "Some of the best experiences feel long and take little time.")
M(Q, 1, "What does Milo find the day after he gets home?",
  ["The tollbooth is gone, and a note is left for him", "A second, bigger tollbooth in its place",
   "Tock asleep at the foot of his bed", "A new box of words from King Azaz"],
  "He goes looking for the tollbooth.",
  ["Milo wants to go back.",
   "When he looks, the tollbooth has vanished.",
   "A note has been left for him instead."],
  "**The tollbooth is gone, and a note is left for him.** The adventure is over, but the note tells him something important.",
  "Endings often take something away and leave something behind.")
M(Q, 2, "According to the note, why is the tollbooth gone?",
  ["Other children need it now", "It was only lent for one trip",
   "The Mathemagician took it back", "Milo broke it on the way home"],
  "Milo is not the only bored child.",
  ["The tollbooth helped Milo.",
   "Other children need that help too.",
   "So it has gone to them."],
  "**Other children need it now.** Milo does not need it anymore, because he has learned what it was there to teach.",
  "Think about who might need the tollbooth next.")
M(Q, 3, "The note says Milo can find his own way to new places. What does that suggest he learned?",
  ["Curiosity and imagination can take him places without the tollbooth", "He should never try to travel anywhere again",
   "Only magic can make an ordinary life interesting", "Grown-ups always know the best places for him to go"],
  "What did Milo have at the end that he lacked at the start?",
  ["At the start Milo was bored.",
   "Now he is curious about everything.",
   "Curiosity and imagination are his own.",
   "So he no longer needs the tollbooth."],
  "**Curiosity and imagination can take him places.** The magic was never really in the tollbooth.",
  "The book's last lesson is one you can use today.")
M(Q, 3, "At the start of the book Milo was bored by everything. How has he changed by the end?",
  ["He notices the world around him and finds plenty to do", "He is still bored but has learned to hide it",
   "He only wants to play with the tollbooth now", "He has decided school is a waste of his time"],
  "Look at what he notices out the window.",
  ["Milo used to find everything boring.",
   "Now he notices the sky and the trees.",
   "He sees how much there is to do."],
  "**He notices the world around him and finds plenty to do.** The journey changed how he looks, not where he lives.",
  "A change in a main character is often the point of the whole story.")
M(Q, 2, "As Milo looks out his window, what does he notice?",
  ["The blue sky and the green trees", "The tollbooth coming back down the street",
   "Tock waving from the corner", "A crowd of demons in the yard"],
  "It is something that was always there.",
  ["Milo looks out his window.",
   "He sees the sky is blue and the trees are green.",
   "They were always there; now he notices them."],
  "**The blue sky and the green trees.** Ordinary things he never noticed before now look worth looking at.",
  "Try noticing three ordinary things today as if for the first time.")
O(Q, 2, "Put these events from the chapter in the order they happen.",
  ["Milo drives home through the tollbooth",
   "Milo finds the tollbooth has vanished",
   "Milo reads the note left for him",
   "Milo looks out at the world with new eyes"],
  "First he has to get home.",
  ["Milo drives home through the tollbooth.",
   "Later he finds it gone.",
   "He reads the note left in its place.",
   "He looks out the window and sees the world differently."],
  "**Home, gone, note, new eyes.** The book ends on what Milo sees, not on the tollbooth.",
  "The last image of a book is often its message.")
chapter(20, C, Q,
  "Chapter 20 of The Phantom Tollbooth: Milo drives home and finds much less time has passed than the journey seemed "
  "to take. The next day the tollbooth has vanished, and a note says other children need it now and that Milo can "
  "find his own way to new places. Looking out his window, the boy who was bored by everything notices the blue sky "
  "and green trees and sees how much there is to do.",
  "The ending gathers up the whole book: the adventure was really about learning to be curious, and that is something "
  "Milo keeps.",
  ["Explain why the tollbooth disappears.",
   "Explain what the note tells Milo.",
   "Describe how Milo has changed since chapter 1.",
   "Retell the chapter's main events in order."],
  NOTE(20, "The exact amount of time that has passed and the exact wording of the note are left out, because the "
       "sources checked did not agree on them."),
  "Read the cards once, then take the quiz.", 8)
