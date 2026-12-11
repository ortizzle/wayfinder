"""Grammar · Predicate Nouns and Adjectives (unit-wri-pnpa), shelved under English
(moved from Writing on 12/11 at Chris's request; the id keeps its old prefix).

Built from Predicate_Nouns_and_Adjectives_Grade_4_Guide.pdf in River's new
Writing "Grammar" folder (12/10): a four-page study guide with a practice
worksheet and its answer key. The guide's own sentences live on the CARDS;
every graded question and sort item uses a fresh sentence, and FORBID refuses
the guide's examples so a rebuild cannot slip one back in.

Ships live (no status), prep:true (the 12/11 grammar quiz, and quiz fixers are
due 12/17), quarter 2, libv 1, round 10. Shelves as its own `Grammar` book.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from unit_common import card, q, build, REPO

C, Q = [], []
PN, PA, LV, SJ = 'A predicate noun', 'A predicate adjective', 'The linking verb', "The sentence's subject"

# ---- cards: the guide's teaching, with its examples -------------------------
card(C, 'Predicate noun',
     '**A noun after a linking verb that RENAMES the subject.**\n'
     '• My mom is a teacher: teacher is another name for Mom.\n'
     '• Sarah became the captain. That animal is a rabbit.',
     'Renames: the subject and the predicate noun are the same person or thing.')
card(C, 'Predicate adjective',
     '**An adjective after a linking verb that DESCRIBES the subject.**\n'
     '• The flowers are beautiful: beautiful tells what the flowers are like.\n'
     '• The soup smells delicious. The sky looks cloudy.',
     'Describes: it tells what the subject is like.')
card(C, 'Linking verb',
     '**A verb that shows no action. It links the subject to a word that renames or describes it.**\n'
     '• Forms of be: am, is, are, was, were.\n'
     '• Others from the guide: become, seem, feel, look, smell.',
     'A linking verb works like an equals sign.')
card(C, 'Linking verbs to remember',
     '**am, is, are, was, were, become, seem, feel, look, smell.**\n'
     '• I am a student. They are friends. We were winners.\n'
     '• The room seems quiet. The blanket feels soft. The cookies smell sweet.\n'
     '• Taste works the same way: the ice cream tastes cold.',
     'Be-verbs, plus the senses: feel, look, smell, taste.')
card(C, 'Rename or describe?',
     '**Ask two questions about the word after the linking verb.**\n'
     '• "What IS the subject?" If it names a person, place, thing or animal, it is a predicate noun.\n'
     '• "What is the subject LIKE?" If it describes, it is a predicate adjective.\n'
     '• My brother is a firefighter (noun). My brother is brave (adjective).',
     'Names it? Noun. Describes it? Adjective.')
card(C, 'Noun and adjective',
     '**A noun names a person, place, thing or animal. An adjective describes a noun.**\n'
     '• Nouns: doctor, kitchen, kite, owl.\n'
     '• Adjectives: tall, sticky, brave, quiet.',
     'Can you put "the" in front of it? Then it is probably a noun.')
card(C, 'Three parts to find',
     '**Find the subject, then the linking verb, then the word after it.**\n'
     '• The dog is friendly: subject dog, linking verb is, predicate adjective friendly.\n'
     '• Then decide: does that last word rename the subject or describe it?',
     'Subject, link, then the word on the other side.')
card(C, 'A, an or the is a clue',
     '**When a, an or the comes right after the linking verb, a predicate noun is usually coming.**\n'
     '• My uncle is a pilot: "a" points to the noun pilot.\n'
     '• An adjective can sit in front of that noun, and the noun is still the predicate noun: '
     '"Our van is an old car" renames the van as a car; old just describes the car.',
     'a / an / the: look for the noun after it.', frm='added')
card(C, 'Action verb or linking verb?',
     '**Some verbs can do either job. If someone is DOING it, it is an action verb.**\n'
     '• The bread smells warm: smells links, warm describes the bread.\n'
     '• The dog smells the bread: the dog is doing the smelling, so smells is an action verb and bread is not a predicate noun.\n'
     '• Test: swap in "is". "The bread is warm" still makes sense; "The dog is the bread" does not.',
     'Swap in "is". If it still makes sense, the verb is linking.', frm='added')
card(C, 'Study tip',
     '**Does the word rename the subject? Predicate noun. Does it describe the subject? Predicate adjective.**\n'
     '• Both come AFTER a linking verb, so where the word sits does not decide it. What it does decides it.',
     'Same place in the sentence, different job.')

# ---- questions: fresh sentences only ----------------------------------------
JOB = [PN, PA, LV, SJ]
def job(lv, sent, word, ans, hint, steps, main, tip):
    q(Q, lv, 'In "%s", what job does the word "%s" do?' % (sent, word),
      JOB, JOB.index(ans), hint, steps, main, tip)

job(1, 'Grandpa is a carpenter.', 'carpenter', PN,
    'Ask: what IS Grandpa?',
    ['Subject: Grandpa.', 'Linking verb: is.', 'Carpenter is a noun, a person\'s job.',
     'It renames Grandpa, so it is a predicate noun.'],
    '**Predicate noun.** Carpenter comes after the linking verb is and renames Grandpa: Grandpa and the carpenter are the same person.',
    'The "a" before carpenter is a clue that a noun is coming.')
job(1, 'The hallway seems narrow.', 'narrow', PA,
    'Ask: what is the hallway LIKE?',
    ['Subject: hallway.', 'Linking verb: seems.', 'Narrow describes the hallway; it does not name it.',
     'So it is a predicate adjective.'],
    '**Predicate adjective.** Narrow follows the linking verb seems and describes the hallway.',
    'Seem is on the linking-verb list.')
job(1, 'The tomatoes look ripe.', 'look', LV,
    'Is anyone doing any looking?',
    ['Nobody is looking at anything; the tomatoes just appear ripe.',
     'Swap in "are": "The tomatoes are ripe" still makes sense.',
     'So look links the subject to ripe.', 'Look is a linking verb here.'],
    '**Linking verb.** Look connects the tomatoes to ripe, the word that describes them. Swap in "are" and the sentence still works.',
    'The senses (look, feel, smell, taste) are often linking verbs.')
job(1, 'My aunt became a nurse.', 'aunt', SJ,
    'Who is the sentence about?',
    ['The sentence is about my aunt.', 'Became is the linking verb.',
     'Nurse is the predicate noun.', 'So aunt is the subject.'],
    '**Subject.** The sentence is about the aunt. Became links her to nurse, which renames her.',
    'Find the subject first; everything else hangs on it.')
q(Q, 1, 'Which word is a linking verb?',
  ['became', 'jumped', 'painted', 'carried'], 0,
  'Which one shows no action?',
  ['Jumped, painted and carried are all actions you can see someone do.',
   'Became shows no action; it links a subject to what it turned into.',
   'Became is on the linking-verb list.', 'The answer is became.'],
  '**Became.** It shows no action: "The caterpillar became a butterfly" links the caterpillar to what it turned into. Jumped, painted and carried are actions.',
  'Can you act it out? Then it is probably an action verb.')
q(Q, 1, 'What does a predicate adjective do?',
  ['It describes the subject', 'It renames the subject', 'It shows an action', 'It is the subject'], 0,
  'Adjectives describe.',
  ['A predicate adjective is an adjective.', 'Adjectives describe nouns.',
   'It comes after a linking verb and describes the subject.', 'It describes the subject.'],
  '**It describes the subject.** Renaming is the predicate noun\'s job; showing an action is an action verb\'s job.',
  'Adjective: describes. Noun: renames.')

q(Q, 2, 'Which sentence has a predicate noun?',
  ['Our coach is a swimmer.', 'Our coach is tall.', 'Our coach swims fast.', 'Our coach seems calm.'], 0,
  'Look for a word after the linking verb that names a person.',
  ['"Is tall" and "seems calm" describe the coach: adjectives.',
   '"Swims fast" is an action, with no linking verb.',
   '"Is a swimmer" renames the coach as a swimmer.', 'So the swimmer sentence has the predicate noun.'],
  '**Our coach is a swimmer.** Swimmer is a noun that renames the coach. Tall and calm describe the coach (predicate adjectives), and swims is an action.',
  'Ask "What IS the coach?" Only one answer is a noun.')
q(Q, 2, 'Which sentence has a predicate adjective?',
  ['The lemonade tastes sour.', 'The lemonade is a drink.', 'Leo poured the lemonade.', 'The champion was Leo.'], 0,
  'Find the sentence where the word after the linking verb describes.',
  ['"Is a drink" renames the lemonade: a noun.', '"Poured" is an action verb.',
   '"Was Leo" renames the champion: a noun.', '"Tastes sour" describes the lemonade.',
   'So sour is the predicate adjective.'],
  '**The lemonade tastes sour.** Sour describes the lemonade after the linking verb tastes. Drink and Leo rename; poured is an action.',
  'Taste can be a linking verb, just like smell.')
q(Q, 2, 'What is the predicate adjective in "The old bridge feels shaky."?',
  ['shaky', 'old', 'bridge', 'feels'], 0,
  'It must come AFTER the linking verb.',
  ['Old is an adjective, but it sits before the noun bridge.',
   'Feels is the linking verb.', 'Shaky comes after feels and describes the bridge.',
   'So shaky is the predicate adjective.'],
  '**Shaky.** Old is an adjective too, but it sits in front of bridge. A predicate adjective comes after the linking verb, and shaky is the one that does.',
  'Not every adjective is a predicate adjective. Check where it sits.')
q(Q, 2, 'What is the predicate noun in "The tall player is the goalie."?',
  ['goalie', 'player', 'tall', 'is'], 0,
  'Which noun comes after the linking verb?',
  ['Player is the subject.', 'Is is the linking verb.', 'Goalie comes after is and renames the player.',
   'So goalie is the predicate noun.'],
  '**Goalie.** It follows the linking verb is and renames the player. Player is the subject, and tall describes the player from in front.',
  'The subject and the predicate noun are the same person.')
q(Q, 2, 'Which word completes "My grandma is a ____." with a predicate noun?',
  ['gardener', 'gentle', 'gardened', 'gently'], 0,
  'After "a", you need a noun.',
  ['Gentle is an adjective; "is a gentle" is unfinished.', 'Gardened is a verb.',
   'Gently is an adverb.', 'Gardener is a noun that can rename Grandma.',
   'The answer is gardener.'],
  '**Gardener.** "My grandma is a gardener" renames Grandma. Gentle would need a noun after it, gardened is a verb and gently is an adverb.',
  'A, an or the right after the linking verb is a clue that a noun comes next.')
q(Q, 2, 'Which word completes "The hot cocoa smells ____." with a predicate adjective?',
  ['rich', 'richly', 'richness', 'enriched'], 0,
  'You need a word that describes the cocoa.',
  ['Richly is an adverb.', 'Richness is a noun.', 'Enriched is a verb form here.',
   'Rich is an adjective that describes the cocoa.', 'The answer is rich.'],
  '**Rich.** "The hot cocoa smells rich" describes the cocoa. Richness is a noun, richly an adverb, and enriched a verb form.',
  'After smell, look, feel or taste, an adjective usually follows.')
q(Q, 2, 'In "The cookies seem crunchy," which question helps you decide what kind of word "crunchy" is?',
  ['What are the cookies like?', 'Who baked the cookies?', 'When were the cookies made?', 'How many cookies are there?'], 0,
  'One question tests for describing.',
  ['"What are the cookies like?" checks whether the word describes them.',
   'The answer is crunchy, a describing word.',
   'So crunchy is a predicate adjective.', 'The other questions are about things the sentence never says.'],
  '**What are the cookies like?** Crunchy answers it, so crunchy describes the cookies: a predicate adjective. "What ARE the cookies?" would test for a predicate noun instead.',
  'What is it? Noun. What is it like? Adjective.')

q(Q, 3, 'In which sentence is "smells" a linking verb?',
  ['The bread smells warm.', 'The dog smells the bread.', 'Mia smells the roses.', 'The chef smells the sauce.'], 0,
  'Swap in "is". Which sentence still makes sense?',
  ['In three sentences, someone is doing the smelling: the dog, Mia, the chef.',
   'Those are action verbs.', '"The bread is warm" still makes sense.',
   'So in the bread sentence, smells is a linking verb.'],
  '**The bread smells warm.** The bread is not doing any smelling; smells links it to warm. In the others, the dog, Mia and the chef are doing the smelling, so smells is an action verb.',
  'Swap in "is". If the sentence still makes sense, the verb is linking.')
q(Q, 3, 'Why is "salsa" NOT a predicate noun in "Dad tasted the salsa."?',
  ['Tasted is an action here, so salsa is what Dad tasted',
   'Salsa describes Dad, so it is an adjective',
   'Salsa comes after the verb, so it is the subject',
   'Tasted can never be a linking verb in any sentence'], 0,
  'Is Dad doing something, or is he being something?',
  ['Dad is doing the tasting: an action.', 'With an action verb there is no linking verb.',
   'Salsa is what Dad tasted, not another name for Dad.',
   'So salsa is not a predicate noun.'],
  '**Tasted is an action here.** Dad is doing the tasting, and salsa is what he tasted. Dad is not the salsa, so nothing is renamed. In "The salsa tasted spicy", tasted would be linking.',
  'A predicate noun names the SAME thing as the subject.')
q(Q, 3, 'What is the predicate noun in "Our van is an old car."?',
  ['car', 'old', 'van', 'an'], 0,
  'Which word renames the van?',
  ['Van is the subject; is is the linking verb.', 'Old describes car from in front.',
   'Car renames the van: the van is a car.', 'So car is the predicate noun.'],
  '**Car.** The van IS a car, so car renames it. Old is an adjective, but it describes car and sits in front of it, so it is not the predicate.',
  'An adjective in front of the noun does not change which word renames the subject.')
q(Q, 3, 'Which sentence does NOT have a predicate adjective?',
  ['The leader is a ranger.', 'The hikers are tired.', 'The trail looks steep.', 'The map was wrong.'], 0,
  'Find the sentence whose word after the linking verb renames.',
  ['Tired describes the hikers.', 'Steep describes the trail.', 'Wrong describes the map.',
   'Ranger renames the leader: a predicate noun.', 'So the ranger sentence has no predicate adjective.'],
  '**The leader is a ranger.** Ranger is a noun that renames the leader. Tired, steep and wrong all describe their subjects.',
  'Watch for a, an or the after the linking verb.')
q(Q, 3, 'Kai says "easy" in "The test was easy" is a predicate noun because it comes after "was". What is wrong with that?',
  ['Both kinds come after a linking verb, and easy describes, so it is a predicate adjective',
   'Nothing is wrong, because every word that comes after was must be a predicate noun',
   'Easy is really the subject of the sentence, because the subject always comes last',
   'Was is an action verb here, so easy is the thing that receives the action'], 0,
  'Where a word sits does not decide which kind it is.',
  ['Predicate nouns AND predicate adjectives both come after a linking verb.',
   'So "after was" cannot decide it.', 'Easy describes the test; it does not name it.',
   'So easy is a predicate adjective.'],
  '**Both kinds come after a linking verb.** Position cannot decide it. Easy tells what the test was like, so it is a predicate adjective.',
  'Same place in the sentence, different job.')
q(Q, 3, 'In "The garden became a jungle," which shows the subject, the linking verb and the predicate, in that order?',
  ['garden · became · jungle (predicate noun)', 'garden · became · jungle (predicate adjective)',
   'jungle · became · garden (predicate noun)', 'garden · jungle · became (predicate noun)'], 0,
  'Subject first, then the link, then the word that renames or describes.',
  ['The sentence is about the garden: subject.', 'Became is the linking verb.',
   'Jungle is a noun that renames the garden.', 'So: garden · became · jungle (predicate noun).'],
  '**garden · became · jungle (predicate noun).** Jungle is a noun naming what the garden turned into, so it renames the subject.',
  'Jungle has "a" in front of it: a noun.')
q(Q, 3, 'In "The streets were quiet," which shows the subject, the linking verb and the predicate, in that order?',
  ['streets · were · quiet (predicate adjective)', 'streets · were · quiet (predicate noun)',
   'quiet · were · streets (predicate adjective)', 'streets · quiet · were (predicate adjective)'], 0,
  'Does quiet rename the streets, or describe them?',
  ['Subject: streets.', 'Linking verb: were.', 'Quiet describes the streets.',
   'So: streets · were · quiet (predicate adjective).'],
  '**streets · were · quiet (predicate adjective).** Quiet tells what the streets were like, so it describes the subject.',
  'Were is a form of be: a linking verb.')

# ---- guards -----------------------------------------------------------------
# The guide's own example and worksheet words, kept off every graded stem/option.
FORBID = re.compile(r'\b(teacher|pet|captain|rabbit|beautiful|soup|cloudy|firefighter|brave|doctor|'
                    r'sleepy|dancer|pizza|dark|student|baby|runner|noisy|cake|pilot|classroom|'
                    r'dolphin|movie|blanket|ice cream|neighbor|kind(?! of)|musician|fresh|clear|winners?)\b', re.I)
for x in Q:
    blob = ' '.join([x['q']] + x['opts'])
    assert not FORBID.search(blob), (x['id'], FORBID.search(blob).group(0))

SORT_ITEMS = [
    ('My brother is a goalie.', 'a', 'Goalie renames my brother.'),
    ('The towel feels damp.', 'b', 'Damp describes the towel.'),
    ('Our cat became a hunter.', 'a', 'Hunter renames the cat.'),
    ('The lake looks calm.', 'b', 'Calm describes the lake.'),
    ('That tree is an oak.', 'a', 'Oak renames the tree.'),
    ('The crackers taste salty.', 'b', 'Salty describes the crackers.'),
    ('Grandma was a nurse.', 'a', 'Nurse renames Grandma.'),
    ('The hallway seems empty.', 'b', 'Empty describes the hallway.'),
    ('My cousins are twins.', 'a', 'Twins renames my cousins.'),
    ('The gym smells smoky.', 'b', 'Smoky describes the gym.'),
    ('The pitcher is Maya.', 'a', 'Maya renames the pitcher.'),
    ('The puzzle was tricky.', 'b', 'Tricky describes the puzzle.'),
]
for t, k, w in SORT_ITEMS:
    assert not FORBID.search(t), t
    assert 'predicate' not in t.lower()

PATH = 'content/writing-predicate-nouns-adjs.json'
build('wayfinder', C, Q, 'unit-wri-pnpa', 'Grammar · Predicate Nouns and Adjectives', 'english',
      'The predicate nouns and adjectives study guide in your Grammar folder: what a linking verb does, '
      'how a predicate noun renames the subject, how a predicate adjective describes it, the linking '
      'verbs to know, and the two questions that tell them apart.',
      'Telling a renaming word from a describing word is the whole grammar quiz, and it is the same skill '
      'behind choosing the right word when you write.',
      [('Name the linking verb in a sentence and tell it from an action verb', 'source'),
       ('Find the subject, the linking verb and the word after it', 'source'),
       ('Decide whether that word renames the subject (predicate noun) or describes it (predicate adjective)', 'source'),
       ('Spot an adjective that sits in front of a noun, and know it is not the predicate', 'added')],
      'Built from Predicate_Nouns_and_Adjectives_Grade_4_Guide.pdf, the one file in River\'s new Writing '
      '"Grammar" folder: a study guide, a practice worksheet and its answer key. The guide\'s examples are '
      'on the cards; every graded question and sort card uses a fresh sentence, so the worksheet stays '
      'her own practice.\n\n'
      'The key was checked item by item and agrees. One thing worth knowing: in Activity 3, blanks 3 and 6 '
      '(the children are ___, the puppy seems ___) can each take either happy or friendly, so a swapped '
      'pair is not wrong, only different from the key. Nothing here grades it.\n\n'
      'Two cards are ours rather than the guide\'s, and say so: a/an/the as a clue that a predicate noun is '
      'coming, and how to tell a linking verb from the same verb used as an action ("The bread smells warm" '
      'against "The dog smells the bread").\n\n'
      'The 12/4 newsletter also listed degrees of adjectives for this quiz; the guide does not cover them, '
      'so neither does this unit. Grammar quiz fixers are due Thursday 12/17.\n\n'
      'It shelves under English, where you look for grammar, even though the newsletters list the '
      'grammar quizzes as Writing grades. The quiz dates stay under Writing for that reason.',
      ('Read the cards, then sort the twelve sentences: renames, or describes?', 10),
      PATH, 'Predicate_Nouns_and_Adjectives_Grade_4_Guide.pdf (Writing · Grammar, Drive)', 'source',
      offset_hours=3, round_=10)

# Post-process: ships live (Chris, 12/2), prep for the grammar quiz, quarter 2, the sort set.
p = os.path.join(REPO, PATH)
d = json.load(open(p, encoding='utf-8'))
u = d['records']['unit-wri-pnpa']
u.pop('status', None)
u['quarter'] = 2
u['libv'] = 2   # 2: moved from Writing to English (12/11)
u['prep'] = True
u['sorts'] = [{'id': 's1', 'title': 'Renames the subject, or describes it?',
               'a': 'Predicate noun', 'b': 'Predicate adjective',
               'items': [{'t': t, 'k': k, 'why': w} for t, k, w in SORT_ITEMS]}]
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('live, prep, sort set of', len(SORT_ITEMS))
