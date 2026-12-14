"""Unit 4 · Hydrosphere Study Test (unit-sci-hydro), Science.

Built from "Study guide.pdf" in River's Science "Unit 4 - Hydrosphere" folder
(12/13): the teacher's Hydrosphere Study Guide for the Unit Test, 27 practice
problems. The Drive copy is her filled-in one and is 16 MB, over the download
cap, so it was read through Drive's text layer only. It was read for what it
asks, never for her marks (the v198 rule). Its three picture questions (which
processes a set of pictures shows) could not be seen and are not transcribed.

This is a STUDY TEST, not a guide:true transcription: the paper's option order
could not be confirmed from the text layer on every item, so the skills are
asked fresh. FORBID refuses the guide's own scenarios (the glacier meltwater,
Mt. Everest, the cloud moving to colder air, comet tails, showering) in any
graded stem or option.

Ships live (no status), prep:true (the Hydrosphere test on 12/15), quarter 2,
libv 1, round 12. Shelves as its own `Unit 4` book, matching the Drive folder.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from unit_common import card, q, build, REPO

C, Q = [], []

# ---- cards ------------------------------------------------------------------
card(C, 'Hydrosphere',
     '**All of Earth’s water: in the ground, on the surface, and in the air above it.**\n'
     '• Oceans, lakes, rivers, glaciers, groundwater, clouds and water vapor all count.\n'
     '• Salt water and fresh water, liquid, ice and gas.',
     'Hydro means water. If it is water and it is on Earth, it belongs.')
card(C, 'Salt water and fresh water',
     '**Salt water holds far more dissolved salts and minerals than fresh water.**\n'
     '• Salt water: the oceans.\n'
     '• Fresh water: glaciers, groundwater, lakes, rivers, rain.',
     'Fresh water is not "salt free", it just has very little salt.')
card(C, 'Water and land by the numbers',
     '**About 71% of Earth’s surface is water and about 29% is land.**\n'
     '• About 97.5% of all Earth’s water is salt water.\n'
     '• Only about 2.5% is fresh water.',
     '71 and 29 add to 100. So do 97.5 and 2.5.')
card(C, 'Where the fresh water is',
     '**Most fresh water is frozen in glaciers and ice caps; groundwater comes next.**\n'
     '• Glaciers and ice caps hold the most, about two thirds.\n'
     '• Groundwater holds most of the rest.\n'
     '• Lakes, rivers and wetlands hold a little; soil and the atmosphere hold the least.',
     'Biggest to smallest: ice, ground, lakes and rivers, then soil and air.')
card(C, 'The fresh water people use',
     '**Mostly from lakes, rivers and some groundwater.**\n'
     '• Most fresh water is frozen or deep underground, so it is not easy to use.\n'
     '• Groundwater is pumped up from aquifers through wells.',
     'Plenty of water on Earth; very little of it is ready to use.')
card(C, 'Aquifer',
     '**An underground layer of rock, sand or gravel that holds groundwater.**\n'
     '• Wells reach down into aquifers.',
     'A buried sponge of rock.', frm='added')
card(C, 'Watershed',
     '**All the land where water drains into the same river, lake or ocean.**\n'
     '• Every person on Earth lives in a watershed.\n'
     '• It includes towns, roads, farms and people, not just natural land.',
     'Wherever you stand, the rain there drains somewhere. That somewhere names your watershed.')
card(C, 'Direct and indirect water use',
     '**Direct use is water you use yourself; indirect use is water used to make things you use.**\n'
     '• Direct: drinking, cooking, washing, watering a garden.\n'
     '• Indirect: water used to grow food, make clothes, paper or electricity.',
     'Did the water touch your hands? Direct. Was it used in a factory or field far away? Indirect.')
card(C, 'Saving water',
     '**Simple changes in how people use water can help save it for everyone.**\n'
     '• Turn off the tap while brushing, take shorter showers, fix leaks.\n'
     '• Water plants in the cool morning so less evaporates.',
     'Small changes, made by many people, add up.')
card(C, 'The water cycle',
     '**Where water is on Earth and how it moves from place to place.**\n'
     '• It is more complex than a simple circle: water can take many different paths.\n'
     '• Earth keeps about the same amount of water; the same water is used over and over.',
     'Not a circle, a web of paths.')
card(C, 'What makes water move',
     '**Heat energy from the Sun and Earth’s gravity.**\n'
     '• The Sun’s heat lifts water up as vapor.\n'
     '• Gravity pulls it back down and downhill.',
     'Sun lifts, gravity drops.')
card(C, 'Going up into the air',
     '**Evaporation, transpiration and sublimation all turn water into vapor.**\n'
     '• Evaporation: liquid water on the surface becomes gas.\n'
     '• Transpiration: water leaves plant leaves as gas.\n'
     '• Sublimation: ice turns straight into gas, with no melting.',
     'TRANSpiration is plants; SUBlimation skips the liquid.')
card(C, 'Changes up in the sky',
     '**Condensation, freezing and deposition happen as water vapor and clouds cool.**\n'
     '• Condensation: vapor becomes liquid droplets, forming clouds.\n'
     '• Freezing: liquid droplets turn to ice.\n'
     '• Deposition: vapor turns straight into ice, with no liquid in between.',
     'Deposition is the reverse of sublimation.')
card(C, 'Coming back down',
     '**Precipitation, runoff, infiltration and stream flow bring water down and across the land.**\n'
     '• Precipitation: rain, snow, sleet or hail falling from clouds.\n'
     '• Runoff: water flowing downhill over the ground.\n'
     '• Infiltration: water soaking down into the ground.\n'
     '• Stream flow: water moving along in streams and rivers.',
     'Over the ground is runoff; into the ground is infiltration.')
card(C, 'Saturated ground',
     '**Soil that is so full of water it cannot soak up any more.**\n'
     '• Once the ground is saturated, new rain becomes runoff.',
     'A soaked sponge cannot take another drop.', frm='added')

# ---- questions ---------------------------------------------------------------
q(Q, 1, 'Which of these is NOT part of the hydrosphere?',
  ['Sand in a desert dune', 'Water vapor in a cloud', 'Ice on a mountain top', 'Water in an underground aquifer'], 0,
  'The hydrosphere is water, wherever it is.',
  ['The hydrosphere is all of Earth’s water, in, on and above the surface.',
   'A cloud, mountain ice and an aquifer all hold water.',
   'Dry sand is rock, not water.', 'So sand in a desert dune is not part of it.'],
  'Water vapor, ice and groundwater are all water, so they are all part of the hydrosphere. Sand is broken rock.',
  'Water in any form, anywhere on Earth, counts.')
q(Q, 1, 'What makes ocean water different from the water in a river?',
  ['It holds far more dissolved salts and minerals', 'It is always much colder than river water',
   'It has no living things in it at all', 'It never evaporates into the air'], 0,
  'Think about the taste of seawater.',
  ['Ocean water is salt water.', 'River water is fresh water.',
   'The difference is how much dissolved salt and minerals each holds.', 'Ocean water holds far more.'],
  'Salt water holds far more dissolved salts and minerals than fresh water. That is the difference, not temperature or life.',
  'Fresh water still has a little salt, just much less.')
q(Q, 1, 'Water covers about 71% of Earth’s surface. About how much of the surface is land?',
  ['29%', '71%', '50%', '97.5%'], 0,
  'The two parts make the whole surface.',
  ['Water and land together make 100% of the surface.', 'Water is about 71%.',
   '100 − 71 = 29.', 'So land is about 29%.'],
  'Land and water together cover the whole surface, so land is 100% minus 71%, about 29%.',
  '97.5% is a different fact: how much of the water is salty.')
q(Q, 1, 'Of all the water on Earth, about how much is salt water?',
  ['97.5%', '71%', '2.5%', '50%'], 0,
  'Almost all of it.',
  ['Most of Earth’s water is in the oceans.', 'Ocean water is salt water.',
   'Only about 2.5% is fresh.', 'So about 97.5% is salt water.'],
  'The oceans hold nearly all Earth’s water, so about 97.5% is salt water and only about 2.5% is fresh.',
  '71% is how much of the SURFACE is covered by water, a different number.')
q(Q, 1, 'Where is most of Earth’s salt water found?',
  ['In the oceans', 'In lakes', 'In glaciers', 'In groundwater'], 0,
  'Where is the water salty?',
  ['Salt water has lots of dissolved salt.', 'Lakes, glaciers and most groundwater are fresh.',
   'The oceans are salty.', 'So most salt water is in the oceans.'],
  'Nearly all salt water is in the oceans. Most lakes are fresh water.',
  'A few lakes are salty, but they are tiny next to the oceans.')
q(Q, 1, 'Which place holds the MOST of Earth’s fresh water?',
  ['Glaciers and ice caps', 'Groundwater', 'Lakes, rivers and wetlands', 'Soil and the atmosphere'], 0,
  'Most fresh water is frozen.',
  ['Fresh water is about 2.5% of all water.', 'About two thirds of that is frozen in glaciers and ice caps.',
   'Groundwater is next.', 'So glaciers and ice caps hold the most.'],
  'Glaciers and ice caps hold the largest share of fresh water, about two thirds. Groundwater is second.',
  'Biggest to smallest: ice, ground, lakes and rivers, soil and air.')
q(Q, 2, 'Which place holds the LEAST of Earth’s fresh water?',
  ['Soil and the atmosphere', 'Glaciers and ice caps', 'Groundwater', 'Lakes, rivers and wetlands'], 0,
  'Think about the bottom of the list.',
  ['Glaciers and ice caps hold the most.', 'Groundwater comes next.',
   'Lakes, rivers and wetlands hold a little.', 'Soil and the atmosphere hold the least.'],
  'Soil moisture and water vapor in the atmosphere are the smallest stores of fresh water.',
  'A cloud looks huge, but the water in all the air is a tiny share.')
q(Q, 2, 'There is plenty of fresh water on Earth. Why can people use only a small part of it?',
  ['Most of it is frozen in ice or deep underground', 'Most of it is floating in clouds',
   'Fresh water turns salty after a few days', 'Fresh water is only found near the oceans'], 0,
  'Where is most fresh water stored?',
  ['Most fresh water is in glaciers and ice caps.', 'Much of the rest is deep groundwater.',
   'Frozen or deep water is hard to reach and use.', 'So only a small part is easy to use.'],
  'Most fresh water is locked in ice or deep underground, so only a small share is readily available.',
  'Lots of water on Earth does not mean lots of water ready to use.')
q(Q, 2, 'Where does most of the fresh water that people use come from?',
  ['Lakes, rivers and some groundwater', 'Glaciers and polar ice caps', 'Ocean water straight from the sea', 'Clouds, fog and morning dew'], 0,
  'Where can people actually reach it?',
  ['People need water they can reach.', 'Ice caps are frozen and far away.',
   'Ocean water is salty.', 'So people mostly use lakes, rivers and some groundwater.'],
  'Lakes and rivers are easy to reach, and wells pump up some groundwater. That is where most of the water people use comes from.',
  'Wells reach groundwater in aquifers.')
q(Q, 2, 'Rain falling anywhere in a town drains into the same creek, and the creek flows into one river. What is all that land called?',
  ['A watershed', 'An aquifer', 'A glacier', 'A reservoir'], 0,
  'It is the land that sheds water into the same place.',
  ['The land drains into one creek and one river.', 'Land that drains to the same body of water is a watershed.',
   'An aquifer is underground rock holding water.', 'So it is a watershed.'],
  'A watershed is all the land that drains into the same river, lake or ocean.',
  'An aquifer is underground; a watershed is the land on top.')
q(Q, 2, 'Which statement about watersheds is true?',
  ['A watershed includes towns, roads and farms as well as natural land',
   'A watershed includes only forests and other natural land',
   'Only people who live near a river live in a watershed',
   'A watershed is the water stored inside an aquifer'], 0,
  'Does a city stop rain from draining somewhere?',
  ['Rain drains somewhere wherever it falls.', 'That includes towns, roads and farms.',
   'So every place, and every person, is in a watershed.', 'A watershed includes people and what they build.'],
  'Every place on land drains somewhere, so a watershed includes people and everything they build, and every person lives in one.',
  'Pollution on a street can travel through the watershed to a river.')
q(Q, 1, 'Which is an example of DIRECT water use?',
  ['Brushing your teeth', 'Growing cotton to make jeans', 'Making the paper in a notebook',
   'Producing electricity at a power plant'], 0,
  'Direct means you use the water yourself.',
  ['Direct use is water you use yourself.', 'Indirect use is water used to make things.',
   'Brushing your teeth uses water right in your hands.', 'So brushing your teeth is direct.'],
  'Brushing your teeth uses water yourself. Jeans, paper and electricity all took water to make, which is indirect use.',
  'Ask: did the water touch my hands?')
q(Q, 2, 'Which is an example of INDIRECT water use?',
  ['The water used on a farm to grow the apples you eat', 'Filling a glass of water to drink with lunch',
   'Washing your hands with soap before dinner', 'Rinsing carrots in the kitchen sink at home'], 0,
  'Indirect use happens somewhere else, to make something.',
  ['Indirect use is water used to make or grow things you use.', 'A farm used water to grow the apples.',
   'Drinking, washing and rinsing use water yourself.', 'So the farm water is indirect.'],
  'The farm used water to grow the apples you eat, so that is indirect use. The other three are direct.',
  'Food, clothes and electricity all carry hidden water.')
q(Q, 1, 'Which simple change helps save water?',
  ['Turning off the tap while you brush', 'Running the dishwasher half full',
   'Leaving the hose running', 'Watering the lawn at noon'], 0,
  'Which one uses less water?',
  ['Saving water means using less.', 'Half-full loads and a running hose use more.',
   'Watering at noon loses more to evaporation.', 'Turning off the tap saves water.'],
  'Turning off the tap while brushing saves water. Simple changes like this, made by many people, help everyone.',
  'Water plants in the cool morning so less evaporates.')
q(Q, 2, 'What two things keep water moving through the water cycle?',
  ['Heat energy from the Sun and Earth’s gravity', 'The Moon’s gravity and the salt in the ocean',
   'Wind, earthquakes and erupting volcanoes', 'Clouds, thunder and flashes of lightning'], 0,
  'One lifts water up, one pulls it down.',
  ['The Sun’s heat turns water into vapor that rises.', 'Gravity pulls precipitation down.',
   'Gravity also pulls water downhill.', 'So the Sun and gravity drive the cycle.'],
  'Heat from the Sun lifts water up as vapor, and Earth’s gravity pulls it back down and downhill.',
  'Sun lifts, gravity drops.')
q(Q, 1, 'A puddle on the playground is gone by the end of a hot, sunny afternoon. What happened to the water?',
  ['Evaporation', 'Infiltration', 'Condensation', 'Precipitation'], 0,
  'It went up into the air.',
  ['The puddle was liquid water on the surface.', 'The Sun’s heat warmed it.',
   'Liquid water turned into water vapor.', 'That is evaporation.'],
  'Liquid water on the surface turned into water vapor in the air. That is evaporation.',
  'On a sunny paved playground, little soaks in.')
q(Q, 2, 'On a hot day, a cornfield gives off water vapor from the leaves of its plants. What process is this?',
  ['Transpiration', 'Evaporation', 'Sublimation', 'Condensation'], 0,
  'Plants have their own word.',
  ['The water comes out of plant leaves.', 'It leaves as a gas.',
   'Water leaving plants as gas is transpiration.', 'So the answer is transpiration.'],
  'Water leaving the leaves of plants as vapor is transpiration. Evaporation is from water on the ground or a surface.',
  'TRANSpiration: water TRAveling out of plaNtS.')
q(Q, 3, 'On a cold, dry, windy day, snow on a rooftop slowly disappears without ever melting into a puddle. What process is this?',
  ['Sublimation', 'Evaporation', 'Deposition', 'Runoff'], 0,
  'It went from ice to gas and skipped the liquid.',
  ['The snow is solid ice.', 'It never became liquid water.',
   'Ice turning straight into gas is sublimation.', 'So the answer is sublimation.'],
  'Solid ice turning straight into vapor, with no liquid in between, is sublimation.',
  'Deposition is the reverse: vapor straight to ice.')
q(Q, 3, 'On a freezing night, water vapor in the air turns straight into feathery ice crystals on a car window, with no liquid in between. What process is this?',
  ['Deposition', 'Sublimation', 'Condensation', 'Freezing'], 0,
  'Gas to solid, skipping the liquid.',
  ['The water started as vapor, a gas.', 'It ended as ice, a solid.',
   'It never became liquid.', 'Gas straight to solid is deposition.'],
  'Water vapor becoming ice with no liquid stage is deposition, the reverse of sublimation.',
  'Freezing starts from a liquid.')
q(Q, 2, 'As warm, moist air rises over a mountain and cools, tiny water droplets form a cloud. What process is this?',
  ['Condensation', 'Evaporation', 'Infiltration', 'Transpiration'], 0,
  'Gas is turning back into liquid.',
  ['The air holds water vapor, a gas.', 'As it cools, the vapor turns into tiny liquid droplets.',
   'Gas becoming liquid is condensation.', 'So the cloud forms by condensation.'],
  'Water vapor cooling into liquid droplets is condensation. That is how clouds form.',
  'The same thing makes drops on a cold glass.')
q(Q, 2, 'After a storm, rainwater soaks down into a garden’s soil. What process is this?',
  ['Infiltration', 'Runoff', 'Transpiration', 'Stream flow'], 0,
  'The water went INTO the ground.',
  ['The water is moving down into the soil.', 'Moving into the ground is infiltration.',
   'Runoff flows over the ground instead.', 'So this is infiltration.'],
  'Water soaking down into the ground is infiltration. Water flowing across the top is runoff.',
  'INfiltration goes IN.')
q(Q, 2, 'During a storm, rain flows across a parking lot and down the street into a drain. What process is this?',
  ['Runoff', 'Infiltration', 'Evaporation', 'Precipitation'], 0,
  'It is flowing over the surface.',
  ['The pavement does not let water soak in.', 'Gravity pulls the water downhill.',
   'Water flowing over the land is runoff.', 'So this is runoff.'],
  'Water flowing over the surface, pulled downhill by gravity, is runoff.',
  'Pavement turns most rain into runoff.')
q(Q, 1, 'Hail drops out of a thunderstorm cloud onto a roof. What part of the water cycle is this?',
  ['Precipitation', 'Condensation', 'Deposition', 'Runoff'], 0,
  'Anything that falls from a cloud.',
  ['Water is falling from a cloud.', 'Rain, snow, sleet and hail are all falling water.',
   'Falling water is precipitation.', 'So hail is precipitation.'],
  'Hail is water falling from a cloud, so it is precipitation, just like rain and snow.',
  'Precipitation comes in four main kinds: rain, snow, sleet and hail.')
q(Q, 3, 'After three days of rain, the soil in a field cannot soak up any more water. What happens to the next rain that falls there?',
  ['More of it becomes runoff', 'More of it soaks into the ground',
   'It all turns into water vapor at once', 'It becomes salt water'], 0,
  'The ground is full.',
  ['Soil that cannot hold more water is saturated.', 'Saturated ground cannot take in more water.',
   'So less infiltrates.', 'More of the rain flows over the surface as runoff.'],
  'Saturated ground cannot soak up more water, so new rain flows over the surface as runoff.',
  'That is why long rains can cause floods.')
q(Q, 3, 'Which statement about the water cycle is true?',
  ['Water can take many different paths, not just one circle',
   'Water always goes from ocean to cloud to rain and straight back to the ocean',
   'Every drop of water goes through every step in the same order',
   'Water only moves during rainstorms'], 0,
  'Think about all the places one raindrop could go.',
  ['A raindrop can soak in, run off, or be taken up by a plant.',
   'It can sit in a glacier for years.', 'So there is no single path.',
   'The water cycle is more complex than a simple circle.'],
  'Water can move in many ways: soak in, run off, freeze, be used by plants. The cycle is more complex than one simple circle.',
  'The water cycle is a web of paths.')
q(Q, 3, 'Does Earth get a lot of brand-new water every year?',
  ['No, the same water keeps moving through the water cycle', 'Yes, every rainstorm makes brand-new water in the sky',
   'Yes, the oceans make new water every single night', 'No, Earth loses about half its water every year'], 0,
  'Think about where rain comes from.',
  ['Rain comes from water that evaporated earlier.', 'It falls, flows and evaporates again.',
   'The water is recycled, not made new.', 'Earth keeps about the same amount of water.'],
  'Earth keeps about the same amount of water. The same water is used over and over as it moves through the cycle.',
  'The water you drink may once have been in a glacier.')
q(Q, 2, 'Put these in the order they happen, starting with water in a lake.',
  ['The lake water evaporates into vapor', 'The vapor condenses into a cloud',
   'Rain falls as precipitation', 'The rain runs off downhill into a stream'], 0,
  'Up, cool, fall, flow.',
  ['The Sun warms the lake and water evaporates.', 'The vapor rises, cools and condenses into a cloud.',
   'The cloud drops rain: precipitation.', 'The rain flows downhill as runoff into a stream.'],
  'Evaporation lifts the water, condensation makes the cloud, precipitation brings it down, and runoff carries it downhill.',
  'Sun lifts, gravity drops.', kind='order')

# Bold the explanation's lead sentence (the house style: answer first, in bold).
for x in Q:
    m = x['ex']['main']
    i = m.find('. ')
    x['ex']['main'] = ('**' + m[:i+1] + '**' + m[i+1:]) if i > 0 else '**' + m + '**'

FORBID = re.compile(r'glacier melt|melted water from a glacier|Everest|comet|shower|cloud moves to', re.I)
for x in Q:
    assert not FORBID.search(x['q'] + ' ' + ' '.join(x['opts'])), x['q']

PATH = 'content/science-hydrosphere.json'
build('wayfinder', C, Q, 'unit-sci-hydro', 'Unit 4 · Hydrosphere Study Test', 'science',
      'The Hydrosphere study guide: what the hydrosphere is, salt and fresh water, where Earth’s '
      'fresh water is and which of it people use, watersheds, direct and indirect water use, saving '
      'water, and every process in the water cycle.',
      'The Hydrosphere test on Tuesday asks all of this, and the water cycle is the bridge into weather and climate.',
      [('Say what the hydrosphere includes and how salt water differs from fresh water', 'source'),
       ('Rank where Earth’s fresh water is stored, and say where people get theirs', 'source'),
       ('Explain watersheds, direct and indirect use, and simple ways to save water', 'source'),
       ('Name each water cycle process from a description of what the water does', 'source')],
      'Built from "Study guide.pdf" in River\'s Science "Unit 4 - Hydrosphere" folder (12/13), the '
      'teacher\'s Hydrosphere Study Guide for the Unit Test. The copy in Drive is a filled-in one; it was '
      'read for what it asks, not for marks. It is 16 MB, too large to download, so it was read through '
      'Drive\'s text layer, and its three picture questions (which processes a row of pictures shows) '
      'could not be seen. Every question here uses a fresh scenario; the guide\'s own examples are not graded.\n\n'
      'One item worth a look: which store holds the LEAST fresh water. The unit teaches soil and the '
      'atmosphere, which matches the guide\'s own option wording and the current USGS chart. An older, '
      'common chart lumps soil and air into "other" and shows lakes and rivers as smaller. If her class '
      'used that chart, the teacher\'s answer may differ.\n\n'
      'Two cards are ours, and say so: aquifers, and saturated ground (the guide offers "Saturated" as an '
      'option without defining it). The test is Tuesday 12/15.',
      ('Read the cards, sort the twelve, then take the test. It runs about twelve questions a sitting.', 15),
      PATH, 'Study guide.pdf (Science · Unit 4 - Hydrosphere, Drive)', 'source',
      offset_hours=3, round_=12)

SORT_ITEMS = [
    ('A puddle shrinks on a hot afternoon', 'a', 'Liquid water becoming vapor: evaporation.'),
    ('Tree leaves give off water vapor', 'a', 'Water leaving plants as gas: transpiration.'),
    ('Snow turns straight into vapor', 'a', 'Ice to gas with no liquid: sublimation.'),
    ('A wet sidewalk dries in the sun', 'a', 'The water on it evaporates.'),
    ('Wet laundry dries on a line', 'a', 'The water evaporates into the air.'),
    ('Sweat dries off your arm', 'a', 'The sweat evaporates.'),
    ('Rain drops from a cloud', 'b', 'Precipitation brings water down.'),
    ('Hail bounces off a roof', 'b', 'Hail is precipitation.'),
    ('Rain soaks into a garden', 'b', 'Infiltration moves water down into the ground.'),
    ('Meltwater flows downhill over rocks', 'b', 'Runoff, pulled downhill by gravity.'),
    ('Water trickles into an aquifer', 'b', 'Infiltration down to groundwater.'),
    ('A river carries water to the sea', 'b', 'Stream flow moves water downhill.'),
]
for t, k, w in SORT_ITEMS:
    assert not FORBID.search(t), t

p = os.path.join(REPO, PATH)
d = json.load(open(p, encoding='utf-8'))
u = d['records']['unit-sci-hydro']
u.pop('status', None)
u['quarter'] = 2
u['libv'] = 1
u['prep'] = True
u['sorts'] = [{'id': 's1', 'title': 'Up into the air, or down to the ground?',
               'a': 'Up into the air', 'b': 'Down to the ground',
               'items': [{'t': t, 'k': k, 'why': w} for t, k, w in SORT_ITEMS]}]
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('live, prep, sort set of', len(SORT_ITEMS))
