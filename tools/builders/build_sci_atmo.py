# -*- coding: utf-8 -*-
"""River's Atmosphere test material (Unit 3), the v122 / v190 pattern.

A) unit-sci-atmo-guide: the teacher's "Atmosphere Test Study Guide (30 Points)"
   transcribed VERBATIM as a guide unit, so she can do it on paper and enter her
   letters. Option order is FIXED, never balanced. Questions 1-29 are graded;
   question 30 ("Name 2 impacts of climate change") is free response on the
   paper, so it is a card here and has no row on the entry grid.
   Every answer was re-derived independently and matched the circled key.
   The pictures (four instruments, four front diagrams, three weather maps) are
   described in words: the instrument and diagram questions carry a short
   description of each lettered picture as their options, in the paper's A-D
   order, and the map questions say what the map shows in the stem, so a miss
   that comes back in the Growth Zone can be answered without the paper.

B) unit-sci-atmo-test: a parallel study test over the same skills with fresh
   examples, plus two sort sets (weather or climate; high or low pressure), a
   layers-of-the-atmosphere order question and two data tables.

These ship LIVE (no `status`), on Chris's instruction of 12/2: the test is 12/3.
"""
import json, io, time, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from unit_common import card, q, build, REPO

STAMP = int(time.time() * 1000) - 3 * 3600 * 1000

def V(text, opts, ans, main, steps):
    """A rescue-round variant: same skill, fresh example, hand-verified."""
    return {'q': text, 'opts': [str(o) for o in opts], 'ans': ans,
            'steps': steps, 'ex': {'main': main}}

# Arithmetic the study test leans on, checked here.
assert round(0.2 + 0 + 0.5 + 0.3 + 0.4, 2) == 1.4      # rain-gauge week
assert 1022 > 1016 > 1009 > 1003                       # falling barometer

# ============================================================ A — the replica
C, Q = [], []

card(C, 'Where the weather happens',
     '**All of Earth\'s weather happens in the troposphere, the layer closest to the ground.**'
     '\n• The stratosphere is the next layer up, above the weather.',
     'Your teacher wrote "Troposphere" on the key, next to the word stratosphere.')
card(C, 'Convection',
     '**Convection moves heat in a loop: warm air rises and cold air sinks.**'
     '\n• Warm air is less dense, so it floats up; as it cools, it sinks back down.')
card(C, 'Which way wind blows',
     '**Wind blows from high pressure toward low pressure.**'
     '\n• Air moves from where it is packed tight to where there is less of it.',
     'Your teacher\'s note on the key: high to low.')
card(C, 'Weather or climate',
     '**Weather is what the air is doing over hours or days. Climate is the usual pattern in a place over many years.**'
     '\n• "Showers Sunday, then cooler" is weather: it names days.'
     '\n• "Long, very cold winters" is climate: it is true year after year.',
     'Look for day names, like Saturday or next week. Your teacher underlined them on the key.')
card(C, 'Anemometer',
     '**An anemometer measures wind speed.**'
     '\n• It has little cups on arms that spin around a post as the wind blows.',
     'Your teacher\'s note: wind speed.')
card(C, 'Thermometer',
     '**A thermometer measures temperature.**'
     '\n• A tall, thin tube with a number scale beside it.',
     'Your teacher\'s note: temp.')
card(C, 'Barometer',
     '**A barometer measures air pressure.**'
     '\n• A round dial with a needle, often marked with words like CHANGE and RAIN.',
     'BARO sounds like the BIG weight of the air pressing down.')
card(C, 'Rain gauge',
     '**A rain gauge measures precipitation: how much rain fell.**'
     '\n• A clear tube, open at the top, with a measuring scale on the side.',
     'Your teacher\'s note: rain gauge.')
card(C, 'Cloud name parts',
     '**Cirrus means thin and wispy. Cumulus means puffy. Stratus means a layer. Alto means middle height. Nimbus means rain.**'
     '\n• Put the parts together to read a cloud\'s name.',
     'Your teacher\'s notes on the key: cirrus, thin and wispy; cumulus, fluffy; stratus, layer; alto, middle; nimbus, rain.')
card(C, 'The rain cloud',
     '**Cumulonimbus clouds bring rain, often with thunder and lightning.**'
     '\n• Cumulo (puffy) + nimbus (rain): tall, dark, piled-up towers.')
card(C, 'Reading a weather map',
     '**To predict the weather, look at the fronts and the pressure systems.**'
     '\n• Fronts show where two air masses meet.'
     '\n• H and L mark high and low pressure.')
card(C, 'High and low pressure',
     '**High pressure usually means calm, nice weather. Low pressure, with enough moisture, often has rain or thunderstorms nearby.**',
     'Your teacher\'s note: high pressure, nice weather.')
card(C, 'The four fronts on a map',
     '**Cold front: blue triangles. Warm front: red half-circles. Stationary front: red half-circles and blue triangles pointing opposite ways. Occluded front: purple, with both shapes on the same side.**')
card(C, 'Which way a front moves',
     '**A front moves the way its triangles or half-circles point.**'
     '\n• A stationary front\'s shapes point both ways, so it is not really moving.',
     'Your teacher\'s notes: symbols point in the direction it is moving; stationary does not move.')
card(C, 'The air at each front',
     '**Cold front: cold air pushes under warm air and shoves it up. Warm front: warm air slides up over cold air. Stationary: the two sit side by side. Occluded: warm air is lifted off the ground, with cold air on both sides.**',
     'Your teacher labeled the diagrams on the key: warm front, and cold front.')
card(C, 'Cooler side of a cold front',
     '**Behind a cold front it is cooler; ahead of it, it is still warm.**'
     '\n• The triangles point toward the warm air the front is about to reach.',
     'Your teacher wrote "cold" on the side the front came from and "warm" on the side it is heading to.')
card(C, 'Weather at a front',
     '**A stationary front can bring rain and thunderstorms that linger. A warm front brings high cirrus, cirrostratus and altostratus clouds.**'
     '\n• A stationary front stays put, so its weather does too.')
card(C, 'Extreme weather',
     '**Any dangerous act of nature fueled by the atmosphere that puts people, animals or buildings at risk.**'
     '\n• Tornadoes, hurricanes, blizzards and big thunderstorms count.'
     '\n• Earthquakes, tsunamis and volcanoes do not: the atmosphere does not drive them.')
card(C, 'Tornado',
     '**A tornado is a spinning funnel with its wide part at the top, attached to the clouds.**')
card(C, 'Hurricane',
     '**A hurricane is a huge spinning storm with a calm center, the eye, ringed by the strongest winds, the eye wall.**')
card(C, 'The greenhouse effect',
     '**The greenhouse effect traps energy from the Sun, keeping the atmosphere warmer.**')
card(C, 'Greenhouse gases',
     '**Carbon dioxide (CO₂), methane (CH₄) and nitrous oxide (N₂O) are greenhouse gases. Nitrogen (N₂) and oxygen (O₂) are not.**'
     '\n• Nitrogen and oxygen make up most of the air, but they do not trap heat.',
     'Your teacher\'s note: nitrogen and oxygen, not greenhouse gases.')
card(C, 'What is warming Earth now',
     '**The current rapid warming of Earth is due mostly to human activity.**'
     '\n• Burning fuels like gasoline and coal adds greenhouse gases to the air.')
card(C, 'Impacts of climate change',
     '**Sea levels rising, ice melting, more extreme weather, animals needing to move, and more human health problems.**'
     '\n• The test asks you to name two. Pick two you can explain.',
     'Question 30 on the paper: these five are the ones your teacher wrote on the key.')

def gq(lv, text, opts, ans, hint, steps, main, tip, variant):
    q(Q, lv, text, opts, ans, hint, steps, main, tip, frm='source')
    Q[-1]['variant'] = variant

TF = ['True', 'False']
WC = ['Weather', 'Climate']
INSTR = ['A clear tube, open at the top, with a measuring scale',
         'A tall, thin glass tube with a number scale beside it',
         'A round dial with a needle, marked 28 to 31, CHANGE and RAIN',
         'Little cups on arms that spin around a post']
FRONTPIX = ['A cold air mass and a warm air mass sitting side by side',
            'Warm air sliding up over a wedge of cold air',
            'Warm air lifted off the ground, with cold air on both sides',
            'Cold air pushing under warm air and shoving it straight up']
FRONTS = ['Warm front', 'Cold Front', 'Stationary Front', 'Occluded Front']
FRONTS2 = ['Warm Front', 'Cold Front', 'Stationary Front', 'Occluded Front']

# 1
gq(1, 'True or False: All of Earth\'s weather occurs in the layer closest to the surface called the stratosphere.',
   TF, 1, 'Is the stratosphere really the layer closest to the ground?',
   ['The layer closest to the ground is the troposphere.', 'All of Earth\'s weather happens there.',
    'The stratosphere is the layer above it.', 'So the statement is false.'],
   '**False.** The weather layer closest to the surface is the troposphere, not the stratosphere.',
   'Your teacher crossed out stratosphere and wrote troposphere.',
   V('Which layer of the atmosphere is closest to the ground and holds nearly all of the weather?',
     ['Stratosphere', 'Troposphere', 'Mesosphere', 'Thermosphere'], 1,
     '**Troposphere.** It is the bottom layer, and the clouds, rain and storms are all in it.',
     ['Start at the ground and go up.', 'The first layer is the troposphere.',
      'Clouds, rain and storms all form there.', 'So the answer is the troposphere.']))
# 2
gq(1, 'True or False: Convection is a way to transfer heat in which warm air rises and cold air sinks.',
   TF, 0, 'Which way does warm air go?',
   ['Warm air is less dense than cold air.', 'So warm air rises and cold air sinks.',
    'That loop is how convection carries heat.', 'So the statement is true.'],
   '**True.** In convection, warm, less dense air rises and cooler, denser air sinks, moving heat in a loop.',
   'Warm rises, cold sinks: that loop is convection.',
   V('Hot soup at the bottom of a pot rises, cools at the top and sinks again. What is this way of moving heat called?',
     ['Conduction', 'Condensation', 'Convection', 'Evaporation'], 2,
     '**Convection.** Warm soup rises and cool soup sinks, carrying heat around in a loop.',
     ['The warm part rises and the cool part sinks.', 'Heat moves around in a loop.',
      'A rising-and-sinking loop is convection.', 'So the answer is convection.']))
# 3
gq(2, 'True or False: Wind travels from areas of low pressure towards areas of high pressure.',
   TF, 1, 'Air moves from where there is more of it to where there is less.',
   ['High pressure means the air is packed tight.', 'Air spreads out toward where there is less of it.',
    'So wind blows from high pressure to low pressure.', 'The statement has it backward, so it is false.'],
   '**False.** Wind blows from HIGH pressure toward LOW pressure, not the other way.',
   'Your teacher\'s note: high to low.',
   V('Air pressure is high over the ocean and low over a beach town. Which way does the wind blow?',
     ['From the ocean toward the town', 'From the town toward the ocean',
      'Straight up into the sky', 'There is no wind when pressures differ'], 0,
     '**From the ocean toward the town.** Wind blows from high pressure to low pressure.',
     ['The ocean has high pressure.', 'The town has low pressure.',
      'Wind blows from high to low.', 'So it blows from the ocean toward the town.']))
# 4
gq(2, '"Saturday will be very warm with high temperatures well above normal. A cold front will bring a slight '
      'chance for showers Sunday and then cooler, drier air. Dry weather will continue into the middle of next '
      'week with near normal temperatures." Does this describe weather or climate?',
   WC, 0, 'Does it talk about a few days, or many years?',
   ['It names days: Saturday, Sunday, next week.', 'It is a forecast for the next few days.',
    'A few days of conditions is weather.', 'So it describes weather.'],
   '**Weather.** It is a forecast for a few named days, not the usual pattern over many years.',
   'Day names, like Saturday or next week, are a clue that it is weather.',
   V('Which of these describes WEATHER rather than climate?',
     ['Thunderstorms are expected Tuesday night', 'Deserts get very little rain year after year',
      'Seattle has rainy winters most years', 'Florida is warm almost all year'], 0,
     '**Thunderstorms are expected Tuesday night.** It is about one night, so it is weather. The others are long-term patterns.',
     ['Weather is a few hours or days.', 'Climate is the usual pattern over many years.',
      'Only the Tuesday-night storm is about a short time.', 'So that one is weather.']))
# 5
gq(2, '"Alaska has long, very cold winters and short, cool summers. The sun does not rise at all during some weeks '
      'in the winter and is out for 24 hours during some weeks in the summer." Does this describe weather or climate?',
   WC, 1, 'Is this true for one week, or every year?',
   ['It describes every winter and every summer.', 'It is the usual pattern, year after year.',
    'A long-term pattern is climate.', 'So it describes climate.'],
   '**Climate.** It describes what Alaska is usually like every year, not the conditions on a particular day.',
   'Winters and summers, every year, is climate.',
   V('Which of these describes CLIMATE rather than weather?',
     ['Heavy snow is falling across the city right now', 'Tomorrow will be windy and cool, with some sun',
      'The Sahara is hot and dry nearly every year', 'The fog will clear by noon, then turn sunny'], 2,
     '**The Sahara is hot and dry nearly every year.** That is a pattern over many years, so it is climate.',
     ['Look for a time span of many years.', 'Snow now, wind tomorrow and fog this morning are all short.',
      'Hot and dry nearly every year is a long-term pattern.', 'So the Sahara one is climate.']))
# 6-9: the four instrument pictures, described in the paper's A-D order
gq(1, 'Use the pictures of four instruments to answer this. Which of these instruments is an ANEMOMETER?',
   INSTR, 3, 'An anemometer catches the wind.',
   ['An anemometer measures wind speed.', 'It has cups that the wind pushes around.',
    'Picture D shows little cups on arms spinning around a post.', 'So the answer is D.'],
   '**D, the spinning cups.** An anemometer measures wind speed: the faster the wind, the faster the cups spin.',
   'Your teacher\'s note: wind speed.',
   V('Which instrument measures wind speed?', ['Barometer', 'Thermometer', 'Rain gauge', 'Anemometer'], 3,
     '**Anemometer.** Its cups spin faster as the wind blows harder.',
     ['A barometer measures air pressure.', 'A thermometer measures temperature.',
      'A rain gauge measures rain.', 'An anemometer measures wind speed.']))
gq(1, 'Use the pictures of four instruments to answer this. Which of these instruments is a THERMOMETER?',
   INSTR, 1, 'A thermometer reads temperature off a scale.',
   ['A thermometer measures temperature.', 'It is a tall, thin tube with a number scale beside it.',
    'Picture B matches.', 'So the answer is B.'],
   '**B, the tall thin tube with a scale.** A thermometer measures temperature.',
   'Your teacher\'s note: temp.',
   V('A student wants to know how hot it is outside. Which instrument should she use?',
     ['Thermometer', 'Anemometer', 'Barometer', 'Rain gauge'], 0,
     '**Thermometer.** It measures temperature.',
     ['How hot it is means the temperature.', 'Temperature is measured with a thermometer.',
      'So she should use a thermometer.']))
gq(1, 'Use the pictures of four instruments to answer this. Which of these instruments measures AIR PRESSURE?',
   INSTR, 2, 'Air pressure is read on a dial.',
   ['Air pressure is measured with a barometer.', 'A barometer is a round dial with a needle.',
    'Picture C shows a dial marked CHANGE and RAIN.', 'So the answer is C.'],
   '**C, the round dial.** That is a barometer, which measures air pressure.',
   'Your teacher\'s note: barometer.',
   V('Which instrument measures air pressure?', ['Rain gauge', 'Thermometer', 'Barometer', 'Anemometer'], 2,
     '**Barometer.** It measures air pressure, which helps predict the weather.',
     ['Air pressure is the weight of the air pressing down.', 'The instrument for it is the barometer.',
      'So the answer is barometer.']))
gq(1, 'Use the pictures of four instruments to answer this. Which of these instruments measures PRECIPITATION?',
   INSTR, 0, 'Precipitation is rain. What would collect it?',
   ['Precipitation means rain, snow, sleet or hail.', 'A rain gauge collects it in a clear tube with a scale.',
    'Picture A matches.', 'So the answer is A.'],
   '**A, the clear tube with a scale.** That is a rain gauge, which measures how much rain fell.',
   'Your teacher\'s note: rain gauge.',
   V('After a storm, which instrument tells you how much rain fell?',
     ['Anemometer', 'Rain gauge', 'Barometer', 'Thermometer'], 1,
     '**Rain gauge.** It collects the rain and has a scale to read how much fell.',
     ['How much rain fell is precipitation.', 'A rain gauge collects and measures it.',
      'So the answer is the rain gauge.']))
# 10
gq(1, 'Which of these types of clouds typically brings rain?',
   ['Cirrus', 'Cumulonimbus', 'Cirrostratus', 'Altocumulus'], 1,
   'Look for the name part that means rain.',
   ['Nimbus means rain.', 'Cirrus is thin and wispy, stratus is a layer, alto means middle height.',
    'Only cumulonimbus has nimbus in it.', 'So cumulonimbus brings rain.'],
   '**Cumulonimbus.** Nimbus means rain: these are the tall, dark storm clouds.',
   'Your teacher underlined nimbus on the key.',
   V('A tall, dark cloud tower is rumbling with thunder. Which type of cloud is it?',
     ['Cirrostratus', 'Altostratus', 'Altocumulus', 'Cumulonimbus'], 3,
     '**Cumulonimbus.** Tall, dark towers that bring rain and thunder are cumulonimbus.',
     ['Thunder and rain point to a storm cloud.', 'Nimbus means rain.',
      'Cumulus means puffy and piled up.', 'Together: cumulonimbus.']))
# 11
gq(2, 'What are the two main things we should look at on a weather map when trying to predict the weather?',
   ['Fronts and pressure systems', 'Wind speed and air pressure', 'Temperature and moisture',
    'Air masses and temperature'], 0,
   'What lines and letters does a weather map draw?',
   ['A weather map draws fronts as colored lines.', 'It marks pressure systems with H and L.',
    'Those two show where the weather is changing.', 'So look at fronts and pressure systems.'],
   '**Fronts and pressure systems.** Fronts show where air masses meet, and H and L show high and low pressure.',
   'Fronts plus H and L: that is how you read the map.',
   V('A forecaster opens a weather map to predict tomorrow. Which two things should she study first?',
     ['Cities and highways', 'Fronts and pressure systems', 'Rivers and mountains', 'State lines and time zones'], 1,
     '**Fronts and pressure systems.** They show where air masses meet and where the pressure is high or low.',
     ['A weather map is about the air, not the land.', 'Fronts show where air masses meet.',
      'H and L show pressure systems.', 'So she studies fronts and pressure systems.']))
# 12
gq(2, 'If there is enough moisture in the air, which pressure system often has rain or thunderstorms nearby?',
   ['High pressure system', 'Low pressure system', 'Neither', 'Both'], 1,
   'Which one usually means nice weather?',
   ['High pressure usually means calm, nice weather.', 'In low pressure, air rises and cools.',
    'With moisture, rising air makes clouds and rain.', 'So low pressure has the rain and storms.'],
   '**Low pressure system.** Air rises in low pressure, and with enough moisture it forms clouds, rain and thunderstorms.',
   'Your teacher\'s note: high pressure, nice weather.',
   V('A big H is drawn over a town on the weather map. What weather is most likely there?',
     ['Thunderstorms and lightning', 'Steady rain all afternoon', 'Calm, clear and dry', 'A blizzard with deep snow'], 2,
     '**Calm, clear and dry.** H means high pressure, which usually brings nice weather.',
     ['H stands for high pressure.', 'High pressure usually means nice weather.',
      'So expect calm, clear and dry.']))
# 13-14: the four front diagrams, described in the paper's A-D order
gq(2, 'Use the four pictures of air masses to answer this. Which picture shows how air at a STATIONARY front behaves?',
   FRONTPIX, 0, 'Stationary means it is not moving.',
   ['A stationary front does not move.', 'Neither air mass pushes the other out of the way.',
    'Picture A shows the two masses sitting side by side.', 'So the answer is A.'],
   '**A, the two air masses side by side.** At a stationary front, neither air mass is winning, so they sit next to each other.',
   'Your teacher labeled B as the warm front and D as the cold front.',
   V('At which kind of front do a cold air mass and a warm air mass sit side by side, with neither pushing the other away?',
     ['Cold front', 'Warm front', 'Occluded front', 'Stationary front'], 3,
     '**Stationary front.** Neither air mass is moving the other, so the front stays put.',
     ['At a cold front, cold air pushes warm air up.', 'At a warm front, warm air slides over cold air.',
      'At an occluded front, warm air is lifted off the ground.', 'Side by side is a stationary front.']))
gq(3, 'Use the four pictures of air masses to answer this. Which picture shows how air at an OCCLUDED front behaves?',
   FRONTPIX, 2, 'Occluded means the warm air gets cut off from the ground.',
   ['At an occluded front, a cold front catches up to a warm front.', 'The warm air is lifted right off the ground.',
    'Cold air ends up underneath, on both sides.', 'Picture C shows that, so the answer is C.'],
   '**C, warm air lifted off the ground between cold air.** At an occluded front, cold air catches up and lifts the warm air up and away from the ground.',
   'B is the warm front and D is the cold front, so you can rule them out.',
   V('At which kind of front is warm air lifted completely off the ground, with cold air underneath on both sides?',
     ['Occluded front', 'Stationary front', 'Warm front', 'Cold front'], 0,
     '**Occluded front.** Cold air catches up and lifts the warm air off the ground.',
     ['A stationary front does not lift anything.', 'At a warm front, warm air slides up over cold air.',
      'At a cold front, cold air pushes under one warm air mass.', 'Cold air on both sides is an occluded front.']))
# 15-17: map 1
M1 = ('(The weather map shows a blue line with triangles on one side, pointing southeast. Minot, North Dakota, '
      'is on the northwest side of the line, and Bismarck is on the southeast side.) ')
gq(1, M1 + 'What type of FRONT is shown on this weather map?', FRONTS, 1,
   'What does a blue line with triangles stand for?',
   ['A blue line with triangles is a cold front.', 'A warm front is red half-circles.',
    'A stationary front has both, pointing opposite ways; an occluded front is purple.', 'So this is a cold front.'],
   '**Cold Front.** Cold fronts are drawn in blue with triangles.',
   'Blue and triangles: cold front.',
   V('On a weather map, a blue line has triangles all along one side. What type of front is it?',
     ['Warm front', 'Stationary front', 'Cold front', 'Occluded front'], 2,
     '**Cold front.** Blue with triangles means a cold front.',
     ['Look at the color and the shape.', 'Blue triangles stand for a cold front.', 'So it is a cold front.']))
gq(2, M1 + 'What direction is this front moving near Bismarck, ND?',
   ['North', 'Northwest', 'It is not really moving much', 'Southeast'], 3,
   'Which way do the triangles point?',
   ['A front moves the way its symbols point.', 'These triangles point southeast.',
    'So the front is moving southeast.'],
   '**Southeast.** A front moves in the direction its triangles point, and these point southeast.',
   'Your teacher\'s note: symbols point in the direction it is moving.',
   V('A cold front\'s triangles point toward the northeast. Which way is the front moving?',
     ['Southwest', 'Northeast', 'It is not really moving much', 'North'], 1,
     '**Northeast.** A front moves the way its triangles point.',
     ['The triangles show the direction.', 'They point northeast.', 'So the front moves northeast.']))
gq(3, M1 + 'Which city would you expect to have COOLER temperatures on this day: Minot or Bismarck?',
   ['Minot', 'Bismarck', 'They would be the same', 'It is impossible to tell'], 0,
   'Which city has the cold front already passed?',
   ['The front is moving southeast.', 'It has already passed Minot, on the northwest side.',
    'Cold air is behind a cold front.', 'So Minot is cooler.'],
   '**Minot.** The cold front came from the northwest and has already passed Minot, so the cold air is there. Bismarck is still ahead of it, in the warm air.',
   'Your teacher wrote "cold" on Minot\'s side and "warm" on Bismarck\'s.',
   V('A cold front is moving east. Town A is just west of the front; Town B is just east of it. Which town is cooler?',
     ['Town B', 'They are the same', 'Town A', 'It is impossible to tell'], 2,
     '**Town A.** The front is moving east, so it has already passed Town A, which is now in the cold air behind it.',
     ['The front is moving east.', 'It has passed Town A, to the west.', 'Cold air is behind a cold front.',
      'So Town A is cooler.']))
# 18-20: map 2
M2 = ('(The weather map shows a line of red half-circles and blue triangles, pointing to opposite sides, '
      'running east to west through Waco, Texas.) ')
gq(2, M2 + 'What type of FRONT is shown near Waco, TX on this weather map?', FRONTS2, 2,
   'Red half-circles AND blue triangles, pointing opposite ways.',
   ['A warm front is only red half-circles.', 'A cold front is only blue triangles.',
    'Both, pointing opposite ways, is a stationary front.', 'So this is a stationary front.'],
   '**Stationary Front.** Red half-circles and blue triangles pointing opposite ways mean the front is not moving.',
   'An occluded front is purple, with both shapes on the same side.',
   V('A front is drawn with red half-circles on one side and blue triangles on the other, pointing opposite ways. What type is it?',
     ['Cold front', 'Warm front', 'Stationary front', 'Occluded front'], 2,
     '**Stationary front.** The shapes push both ways, so it stays put.',
     ['Red half-circles alone would be a warm front.', 'Blue triangles alone would be a cold front.',
      'Both, pointing opposite ways, is a stationary front.']))
gq(2, M2 + 'What DIRECTION is the front moving near Waco, TX?',
   ['Northwest', 'Southeast', 'It is not really moving much', 'South'], 2,
   'What kind of front is it?',
   ['This is a stationary front.', 'Its symbols point in opposite directions.',
    'So it is not really moving much.'],
   '**It is not really moving much.** A stationary front\'s symbols point both ways because it is stalled.',
   'Your teacher\'s note: stationary does not move.',
   V('A stationary front lies across a state. Which way is it moving?',
     ['Steadily east, toward the coast', 'It is not really moving much', 'Quickly north into the next state', 'Slowly south across the border'], 1,
     '**It is not really moving much.** Stationary means it stays in place.',
     ['Stationary means staying still.', 'Its symbols point both ways.', 'So it is not really moving much.']))
gq(3, M2 + 'What WEATHER would you predict in Waco, TX today?',
   ['Rain and possible thunderstorms', 'Warm, moist air and clear skies',
    'High cirrus clouds and cooler temperatures', 'Cool, dry weather'], 0,
   'Two air masses are meeting right over the city and not moving on.',
   ['A stationary front is sitting over Waco.', 'Warm and cold air meet there and the warm air rises.',
    'Rising moist air makes clouds, rain and storms.', 'So predict rain and possible thunderstorms.'],
   '**Rain and possible thunderstorms.** Where two air masses meet, air rises and makes clouds and rain, and a stalled front keeps it coming.',
   'Fronts bring changing, often wet weather. Clear skies are high-pressure weather.',
   V('A stationary front has stalled over a city with plenty of moist air. What weather is likely there?',
     ['Clear skies and calm air for days on end', 'Only a few high, wispy clouds all week', 'Rain and storms that can last for days',
      'Cold, dry air with no clouds at all'], 2,
     '**Rain and storms that can last for days.** The front stays put, so its wet weather does too.',
     ['Air rises where two air masses meet.', 'Moist rising air makes clouds and rain.',
      'A stationary front does not move on.', 'So the rain and storms can last for days.']))
# 21-23: map 3
M3 = ('(The weather map shows a red line with half-circles pointing northeast, running past Rapid City, '
      'South Dakota.) ')
gq(1, M3 + 'What type of FRONT is shown near Rapid City, SD in this weather map?', FRONTS2, 0,
   'Red with half-circles.',
   ['A red line with half-circles is a warm front.', 'Blue triangles would be a cold front.',
    'So this is a warm front.'],
   '**Warm Front.** Warm fronts are drawn in red with half-circles.',
   'Red and round: warm front.',
   V('A red line with half-circles appears on a weather map. What type of front is it?',
     ['Occluded front', 'Cold front', 'Stationary front', 'Warm front'], 3,
     '**Warm front.** Red with half-circles means a warm front.',
     ['Look at the color and the shape.', 'Red half-circles stand for a warm front.', 'So it is a warm front.']))
gq(2, M3 + 'What DIRECTION is the front moving near Rapid City, SD?',
   ['Southwest', 'Northeast', 'North', 'It\'s not really moving much'], 1,
   'Which way do the half-circles point?',
   ['A front moves the way its symbols point.', 'These half-circles point northeast.',
    'So the front is moving northeast.'],
   '**Northeast.** The half-circles point northeast, so that is the way the front is moving.',
   'Symbols point in the direction it is moving.',
   V('A warm front\'s half-circles point toward the southeast. Which way is it moving?',
     ['Northwest', 'It is not really moving much', 'Southeast', 'East'], 2,
     '**Southeast.** A front moves the way its half-circles point.',
     ['The half-circles show the direction.', 'They point southeast.', 'So the front moves southeast.']))
gq(3, M3 + 'What type of CLOUDS are likely present in Rapid City, SD today?',
   ['Cumulonimbus', 'Cumulus', 'Cirrus, cirrostratus, and altostratus', 'Clear skies - no clouds'], 2,
   'At a warm front, warm air slides gently up over cold air.',
   ['This is a warm front.', 'Warm air slides slowly up over the cold air.',
    'That gentle climb makes high, thin and layered clouds.', 'So expect cirrus, cirrostratus and altostratus.'],
   '**Cirrus, cirrostratus, and altostratus.** Warm air sliding gently up over cold air makes high, thin and layered clouds.',
   'Tall cumulonimbus towers go with the sudden push of a cold front.',
   V('A warm front is on its way. Which clouds would you expect to see?',
     ['Cirrus, cirrostratus and altostratus', 'Tall cumulonimbus towers and thunder', 'Low, puffy cumulus clouds only', 'A clear sky with no clouds at all'], 0,
     '**Cirrus, cirrostratus and altostratus.** Warm air slides gently up over cold air and makes high, thin, layered clouds.',
     ['A warm front lifts air gently.', 'Gentle lifting makes thin, layered clouds.',
      'Those are cirrus, cirrostratus and altostratus.']))
# 24
gq(2, 'What is "Extreme Weather"?',
   ['Any dangerous act of nature fueled by the atmosphere that puts people, animals, or buildings at risk',
    'Acts of nature including tsunamis, earthquakes, and volcanic eruptions that put people, animals, or buildings at risk',
    'Weather that occurs at extremely high altitudes', 'Weather that occurs in outer space'], 0,
   'Weather comes from the atmosphere. Do earthquakes?',
   ['Extreme weather is weather, so it comes from the atmosphere.', 'It is dangerous to people, animals or buildings.',
    'Earthquakes, tsunamis and volcanoes come from inside the Earth, not the air.', 'So it is any dangerous act of nature fueled by the atmosphere.'],
   '**Any dangerous act of nature fueled by the atmosphere that puts people, animals, or buildings at risk.** Earthquakes and volcanoes are dangerous, but the atmosphere does not drive them.',
   'Your teacher underlined "the atmosphere" on the key.',
   V('Which of these is an example of extreme weather?',
     ['An earthquake that cracks a road', 'A blizzard that buries roads in snow', 'A meteor shower at night',
      'A light breeze on a sunny day'], 1,
     '**A blizzard that buries roads in snow.** It is dangerous and the atmosphere drives it.',
     ['Extreme weather is dangerous and comes from the atmosphere.', 'An earthquake comes from inside the Earth.',
      'A meteor shower is in space, and a light breeze is not dangerous.', 'So the blizzard is extreme weather.']))
# 25
gq(1, 'What type of storm does this describe? It looks like a funnel with the wide part at the top attached to the clouds.',
   ['Tornado', 'Thunderstorm', 'Blizzard', 'Hurricane'], 0,
   'Which storm is a spinning funnel?',
   ['A funnel hanging from the clouds is a tornado.', 'A hurricane is much bigger, with an eye.',
    'So the answer is tornado.'],
   '**Tornado.** A tornado is a spinning funnel, wide at the top where it joins the clouds.',
   'Funnel: tornado. Eye: hurricane.',
   V('A spinning column hangs down from a storm cloud, wide at the top and narrow at the ground. What is it?',
     ['Hurricane', 'Blizzard', 'Thunderstorm', 'Tornado'], 3,
     '**Tornado.** A spinning funnel from a cloud is a tornado.',
     ['A spinning funnel from a cloud is the clue.', 'A hurricane has an eye, not a funnel.',
      'So it is a tornado.']))
# 26
gq(2, 'True or False: The greenhouse effect describes trapping energy from the Sun making the atmosphere warmer.',
   TF, 0, 'What does a greenhouse do to the air inside it?',
   ['Some gases in the air trap energy from the Sun.', 'That keeps the atmosphere warmer.',
    'That is what the greenhouse effect means.', 'So the statement is true.'],
   '**True.** The greenhouse effect is gases in the atmosphere trapping energy from the Sun and keeping it warmer.',
   'Like the air in a closed car on a sunny day.',
   V('What does the greenhouse effect do to Earth\'s atmosphere?',
     ['It blocks all of the sunlight and cools it down', 'It traps the Sun\'s energy and keeps it warmer',
      'It adds extra oxygen to the air we breathe', 'It pushes the clouds higher into the sky'], 1,
     '**It traps the Sun\'s energy and keeps it warmer.** That is the greenhouse effect.',
     ['Greenhouse gases hold in energy.', 'Held-in energy warms the air.', 'So it keeps the atmosphere warmer.']))
# 27
gq(2, 'True or False: The current rapid warming of the Earth is due primarily to human activity.',
   TF, 0, 'What do people burn that adds greenhouse gases?',
   ['People burn fuels like gasoline and coal.', 'That adds carbon dioxide and other greenhouse gases.',
    'More greenhouse gases trap more heat.', 'So the statement is true.'],
   '**True.** Today\'s rapid warming is mostly caused by human activity adding greenhouse gases to the air.',
   'Primarily means mostly.',
   V('Scientists say the rapid warming of Earth today is mostly caused by what?',
     ['The Sun burning hotter every year', 'Earth moving closer to the Sun', 'Human activity, like burning fuels',
      'More volcanoes erupting'], 2,
     '**Human activity, like burning fuels.** Burning fuels adds greenhouse gases that trap heat.',
     ['Burning fuels adds greenhouse gases.', 'Greenhouse gases trap heat.', 'So human activity is the main cause.']))
# 28
gq(2, 'Which of the following in the atmosphere do NOT contribute to the greenhouse effect?',
   ['Carbon Dioxide, CO₂', 'Methane, CH₄', 'Nitrous oxide, N₂O', 'Nitrogen and oxygen gases, N₂ and O₂'], 3,
   'Most of the air is made of two gases. Do they trap heat?',
   ['Carbon dioxide, methane and nitrous oxide are greenhouse gases.', 'Nitrogen and oxygen make up most of the air.',
    'But they do not trap heat.', 'So nitrogen and oxygen do NOT contribute.'],
   '**Nitrogen and oxygen gases, N₂ and O₂.** They are most of the air, but they are not greenhouse gases.',
   'Your teacher\'s note: not greenhouse gases.',
   V('Which gas in the atmosphere does NOT trap heat?',
     ['Carbon dioxide, CO₂', 'Methane, CH₄', 'Nitrous oxide, N₂O', 'Oxygen, O₂'], 3,
     '**Oxygen, O₂.** Oxygen is not a greenhouse gas. The other three are.',
     ['Carbon dioxide, methane and nitrous oxide trap heat.', 'Oxygen and nitrogen do not.',
      'So the answer is oxygen.']))
# 29
gq(1, 'What type of storm does this describe? It has a structure that includes a calm center called the eye '
      'surrounded by an area of the highest winds called the eye wall.',
   ['Tornado', 'Thunderstorm', 'Blizzard', 'Hurricane'], 3,
   'Which storm has an eye?',
   ['An eye and an eye wall are parts of a hurricane.', 'A tornado is a funnel, with no eye.',
    'So the answer is hurricane.'],
   '**Hurricane.** A hurricane has a calm eye in the middle, ringed by the eye wall, where the winds are strongest.',
   'Eye: hurricane. Funnel: tornado.',
   V('In a hurricane, what is the calm center called?',
     ['The eye wall', 'The funnel', 'The eye', 'The front'], 2,
     '**The eye.** The calm center is the eye; the eye wall around it has the strongest winds.',
     ['A hurricane spins around a center.', 'The calm center is the eye.',
      'The strongest winds are in the eye wall around it.', 'So the calm center is the eye.']))

assert len(Q) == 29, len(Q)
for x in Q:
    v = x['variant']
    assert len(v['opts']) == 4 and len(set(v['opts'])) == 4 and 0 <= v['ans'] < 4, x['id']
    assert v['q'].strip() != x['q'].strip()
    assert 3 <= len(v['steps']) <= 6 and 3 <= len(x['steps']) <= 6, x['id']
    assert len(set(x['opts'])) == len(x['opts']) and len(x['opts']) in (2, 4), x['id']

PAPER_KEY = 'BABABDBCABABACBDACCAABCAAAADD'
got = ''.join('ABCD'[x['ans']] for x in Q)
assert got == PAPER_KEY, (got, PAPER_KEY)   # option order is FIXED: never _balance a guide unit

unitA = {
  'id': 'unit-sci-atmo-guide', 'type': 'unit', 'classId': 'science',
  'title': 'Unit 3 · Atmosphere Test Study Guide',
  'guide': True, 'prep': True, 'order': 1, 'quarter': 2, 'libv': 1,
  'srcName': 'Atmosphere Test Study Guide + answer key (Drive)',
  'source': 'source',
  'summary': {'from': 'source', 'text':
    'Your teacher\'s "Atmosphere Test Study Guide", questions 1 to 29, in the same A/B/C/D order as the '
    'paper: the layer where weather happens, convection, wind and pressure, weather or climate, weather '
    'instruments, clouds, fronts on a weather map, extreme weather, and the greenhouse effect. Question 30 '
    'asks you to write two impacts of climate change; it is on the last flashcard.'},
  'why': {'from': 'added', 'text':
    'This is the shape of the real Atmosphere test. Doing it on paper first and then checking it here '
    'shows exactly which ideas still need a second look.'},
  'objectives': [
    {'from': 'source', 'text': 'Name the troposphere as the layer where weather happens.'},
    {'from': 'source', 'text': 'Explain convection and which way wind blows between high and low pressure.'},
    {'from': 'source', 'text': 'Tell weather from climate.'},
    {'from': 'source', 'text': 'Match the anemometer, thermometer, barometer and rain gauge to what they measure.'},
    {'from': 'source', 'text': 'Read fronts on a weather map: type, direction, and the weather they bring.'},
    {'from': 'source', 'text': 'Describe extreme weather, tornadoes and hurricanes, and the greenhouse effect.'}],
  'parentNote': {'from': 'added', 'text':
    'This is the teacher\'s Atmosphere study guide copied out word for word, with the options in the paper\'s '
    'order, so the "I did it on paper" door works: she does the paper and taps in her letters for questions '
    '1 to 29. Every answer was re-derived independently and all 29 match the teacher\'s circled key. '
    'Question 30 ("Name 2 impacts of climate change") is free response, so it has no row on the grid; the '
    'five answers written on the key are on the last flashcard. The paper\'s pictures are described in words: '
    'the four instruments (questions 6 to 9) and the four front diagrams (13 and 14) appear as a short '
    'description of each lettered picture, in A to D order, and the three weather-map questions say what the '
    'map shows. The teacher\'s margin notes on the key are on the flashcards: troposphere, high to low, the '
    'instrument names, the cloud word parts, "high pressure, nice weather", "symbols point in the direction '
    'moving", "stationary does not move", and "not greenhouse gases". The test is Thursday 12/3.'},
  'nextUp': {'from': 'added', 'minutes': 25, 'text':
    'Do the paper first with the printout in front of you, then tap in your letters. '
    'Anything you miss, the rescue round asks again with a fresh example.'},
  'cards': C, 'questions': Q,
  'updatedAt': STAMP,
}

# ======================================================== B — the study test
C2, Q2 = [], []

card(C2, 'Layers of the atmosphere',
     '**From the ground up: troposphere, stratosphere, mesosphere, thermosphere.**'
     '\n• The weather is all in the bottom layer, the troposphere.', frm='added',
     hint='Tropo, Strato, Meso, Thermo: "Tall Stacks Make Towers."')
card(C2, 'Convection',
     '**Warm air rises, cools and sinks again, carrying heat around in a loop.**'
     '\n• Rising warm, moist air is how clouds and storms get started.')
card(C2, 'Pressure and wind',
     '**Wind blows from high pressure to low pressure. High pressure brings calm, nice weather; low pressure brings clouds and rain.**'
     '\n• A barometer that keeps falling means low pressure is on the way.')
card(C2, 'Weather or climate',
     '**Weather is the next few hours or days. Climate is the usual pattern over many years.**'
     '\n• A forecast is about weather; "every winter" is about climate.')
card(C2, 'Four instruments',
     '**Anemometer: wind speed. Thermometer: temperature. Barometer: air pressure. Rain gauge: precipitation.**')
card(C2, 'Clouds by name',
     '**Cirrus is high and wispy, cumulus is puffy, stratus is a flat layer, and nimbus means rain.**'
     '\n• Cumulonimbus is the thunderstorm cloud.')
card(C2, 'Fronts',
     '**A front is where two air masses meet. It moves the way its triangles or half-circles point.**'
     '\n• Cold: blue triangles. Warm: red half-circles.'
     '\n• Stationary: both, pointing opposite ways. Occluded: purple, both on one side.')
card(C2, 'Cold front and warm front weather',
     '**A cold front shoves warm air up fast, making tall storm clouds; behind it, the air is cooler. A warm front slides warm air up gently, making high, thin, layered clouds.**')
card(C2, 'Extreme weather',
     '**Dangerous weather driven by the atmosphere: tornadoes, hurricanes, blizzards and severe thunderstorms.**'
     '\n• A tornado is a funnel from a cloud; a hurricane is a huge spiral with a calm eye.'
     '\n• Earthquakes and volcanoes are not weather.')
card(C2, 'Greenhouse effect and climate change',
     '**Greenhouse gases like carbon dioxide and methane trap the Sun\'s energy. People adding more of them is warming Earth quickly.**'
     '\n• Nitrogen and oxygen are not greenhouse gases.'
     '\n• Impacts: rising seas, melting ice, more extreme weather, animals moving, health problems.')

def sq(lv, text, opts, ans, hint, steps, main, tip, frm='source', **extra):
    q(Q2, lv, text, opts, ans, hint, steps, main, tip, frm=frm)
    Q2[-1].update(extra)

sq(1, 'An airplane climbs high above the clouds and into smooth air. Which layer of the atmosphere holds nearly all the clouds, rain and storms it left below?',
   ['Troposphere', 'Stratosphere', 'Mesosphere', 'Thermosphere'], 0,
   'Weather happens in the bottom layer.',
   ['The clouds and storms are below the plane.', 'All weather happens in the layer closest to the ground.',
    'That layer is the troposphere.'],
   '**Troposphere.** It is the bottom layer, where all of Earth\'s weather happens. Planes often fly near its top to stay above the bumps.',
   'Above the troposphere is the stratosphere, with no weather.')
q(Q2, 2, 'Put the layers of the atmosphere in order, starting at the ground and going up.',
  ['Troposphere', 'Stratosphere', 'Mesosphere', 'Thermosphere'], 0,
  'The weather layer comes first.',
  ['The troposphere is closest to the ground; it holds the weather.', 'The stratosphere is next.',
   'The mesosphere is above that.', 'The thermosphere is highest: troposphere, stratosphere, mesosphere, thermosphere.'],
  '**Troposphere, stratosphere, mesosphere, thermosphere.** The weather is all in the troposphere at the bottom.',
  'Tall Stacks Make Towers: T, S, M, T.', frm='added', kind='order')
sq(2, 'A space heater sits on the floor of a cold bedroom. How does the warm air move around the room?',
   ['It rises to the ceiling, cools, sinks and flows back toward the heater',
    'It spreads along the floor and stays there while cold air rises',
    'It stays in one warm spot right next to the heater all night',
    'It sinks into the floor first and then comes up the walls'], 0,
   'Warm air is less dense than cold air.',
   ['Warm air is less dense, so it rises.', 'Near the ceiling it cools.', 'Cooler air is denser, so it sinks.',
    'It flows back to the heater and the loop repeats: that is convection.'],
   '**It rises to the ceiling, cools, sinks and flows back toward the heater.** That loop is convection.',
   'Warm rises, cold sinks.')
sq(2, 'On a summer afternoon, the air pressure is high over a cool lake and low over the hot town beside it. Which way does the breeze blow?',
   ['From the lake toward the town', 'From the town toward the lake', 'Straight up from the lake',
    'Nowhere, since the two pressures are different'], 0,
   'Wind moves from high pressure to low pressure.',
   ['The lake has high pressure.', 'The town has low pressure.', 'Wind blows from high to low.',
    'So the breeze blows from the lake toward the town.'],
   '**From the lake toward the town.** Air flows from high pressure to low pressure, and that moving air is the breeze.',
   'Wind is air evening out the pressure.')
sq(1, 'Which of these statements describes CLIMATE?',
   ['Phoenix gets little rain and has hot summers most years', 'Tomorrow will be windy with a high of 68°F and sun',
    'A thunderstorm rolled through town late last night', 'It is foggy this morning near the river and the park'], 0,
   'Climate is a pattern over many years.',
   ['Tomorrow, last night and this morning are short times.', 'Those are weather.',
    'Most years is a long-term pattern.', 'So the Phoenix statement is climate.'],
   '**Phoenix gets little rain and has hot summers most years.** It describes the usual pattern over many years.',
   'Look for "most years" or "every winter".')
sq(1, 'A weather station needs to record how fast the wind is blowing. Which instrument does it need?',
   ['Anemometer', 'Barometer', 'Thermometer', 'Rain gauge'], 0,
   'It has cups that spin.',
   ['How fast the wind blows is wind speed.', 'Wind speed is measured with an anemometer.',
    'So it needs an anemometer.'],
   '**Anemometer.** Its cups spin faster as the wind blows harder.',
   'Barometer: pressure. Thermometer: temperature. Rain gauge: rain.')
sq(3, 'A student records the reading on her barometer each morning, shown in the table. What weather is most likely on its way?',
   ['Clouds and rain, since low pressure is moving in', 'Clear, sunny skies, since high pressure is building',
    'No change at all, since the readings are close', 'Hotter weather, since a barometer measures heat'], 0,
   'Is the pressure going up or down?',
   ['A barometer measures air pressure.', 'The readings drop every day: 1022, 1016, 1009, 1003.',
    'Falling pressure means low pressure is moving in.', 'Low pressure with moisture brings clouds and rain.'],
   '**Clouds and rain, since low pressure is moving in.** A barometer that keeps falling means a low-pressure system is arriving.',
   'Rising barometer: nice weather coming. Falling: wet weather coming.',
   graph={'table': {'title': 'Barometer readings (millibars)', 'head': ['Day', 'Reading'],
                    'rows': [['Monday', '1022'], ['Tuesday', '1016'], ['Wednesday', '1009'], ['Thursday', '1003']],
                    'rowHead': True}})
sq(2, 'A class collected the rain shown in the table over five school days. Which instrument collected it, and how much rain fell in all?',
   ['A rain gauge; 1.4 inches', 'A rain gauge; 0.5 inch', 'A barometer; 1.4 inches', 'An anemometer; 1.4 inches'], 0,
   'Add up every day, including the dry one.',
   ['Rain is collected in a rain gauge.', 'Add the days: 0.2 + 0 + 0.5 + 0.3 + 0.4.',
    'That is 1.4 inches.', 'So it was a rain gauge, and 1.4 inches fell.'],
   '**A rain gauge; 1.4 inches.** A rain gauge measures precipitation, and 0.2 + 0 + 0.5 + 0.3 + 0.4 = 1.4.',
   '0.5 inch is only the wettest day, not the total.',
   graph={'table': {'title': 'Rain collected each day (inches)', 'head': ['Day', 'Rain'],
                    'rows': [['Monday', '0.2'], ['Tuesday', '0'], ['Wednesday', '0.5'],
                             ['Thursday', '0.3'], ['Friday', '0.4']], 'rowHead': True}})
sq(1, 'Tall, dark clouds pile up into a tower with a flat top, and thunder starts to rumble. What type of cloud is it?',
   ['Cumulonimbus', 'Cirrus', 'Stratus', 'Altocumulus'], 0,
   'Which name has the part that means rain?',
   ['Nimbus means rain.', 'Cumulus means puffy, piled up.', 'Tall, dark, piled-up storm clouds are cumulonimbus.'],
   '**Cumulonimbus.** These are the thunderstorm clouds: puffy towers that bring rain.',
   'Cirrus is high and wispy; stratus is a flat layer; alto means middle height.')
sq(2, 'A forecaster has one minute with a weather map. Which two features should she check to predict tomorrow\'s weather?',
   ['Fronts and pressure systems', 'Cities and highways', 'Rivers and mountains', 'Time zones and state lines'], 0,
   'What does a weather map draw on top of the land?',
   ['A weather map shows fronts as colored lines.', 'It shows H and L for pressure systems.',
    'Those tell you where weather is changing.', 'So she checks fronts and pressure systems.'],
   '**Fronts and pressure systems.** Fronts show where air masses meet, and H and L show the pressure.',
   'The map is about the air, not the land.')
sq(1, 'A big blue H sits over your town on the weather map. What weather do you expect?',
   ['Calm, clear and dry', 'Thunderstorms nearby', 'Steady rain all day', 'A tornado'], 0,
   'H stands for high pressure.',
   ['H means high pressure.', 'In high pressure, air sinks and clouds do not form easily.',
    'So expect calm, clear and dry weather.'],
   '**Calm, clear and dry.** High pressure usually brings nice weather.',
   'L, low pressure, is where storms are.')
sq(2, 'On a weather map, a line of red half-circles points east across Kansas. What is it, and which way is it moving?',
   ['A warm front moving east', 'A cold front moving east', 'A warm front moving west',
    'A stationary front, not moving much'], 0,
   'Color and shape tell the type; the direction they point tells the way.',
   ['Red half-circles mean a warm front.', 'A front moves the way its symbols point.',
    'They point east.', 'So it is a warm front moving east.'],
   '**A warm front moving east.** Red half-circles are a warm front, and it moves the way they point.',
   'Blue triangles would be a cold front.')
sq(3, 'A front with red half-circles on one side and blue triangles on the other has sat over Omaha for three days, with lots of moist air around. What weather is Omaha likely having?',
   ['Rain and storms, day after day', 'Clear skies, since nothing is moving', 'A short shower, then clear and cool',
    'Dry air with no clouds at all'], 0,
   'What kind of front is it, and is it going anywhere?',
   ['Both shapes, pointing opposite ways, is a stationary front.', 'Two air masses meet there, so air rises.',
    'Moist rising air makes clouds and rain.', 'The front is stalled, so the rain and storms keep coming.'],
   '**Rain and storms, day after day.** A stationary front is stalled, so its wet weather stays too.',
   'A short shower and then clearing is what a fast cold front does.')
sq(2, 'What is happening to the air at an occluded front?',
   ['Warm air is lifted off the ground, with cold air beneath on both sides',
    'Warm air slides gently up over a long, sloping wedge of cold air',
    'Cold air pushes under the warm air and shoves it straight up fast',
    'A warm and a cold air mass sit side by side, and neither one moves'], 0,
   'Occluded means cut off.',
   ['A cold front catches up to a warm front.', 'The warm air gets lifted off the ground.',
    'Cold air ends up underneath on both sides.', 'So warm air is lifted, with cold air beneath on both sides.'],
   '**Warm air is lifted off the ground, with cold air beneath on both sides.** The other three describe a warm front, a cold front and a stationary front.',
   'Occluded fronts are drawn in purple.')
sq(3, 'A cold front moving southeast has already passed Omaha but has not yet reached Kansas City. Which city is cooler today?',
   ['Omaha', 'Kansas City', 'They are the same', 'There is no way to tell'], 0,
   'Where is the cold air: behind the front or ahead of it?',
   ['The cold air is behind a cold front.', 'The front has already passed Omaha.',
    'Kansas City is still ahead of it, in the warm air.', 'So Omaha is cooler.'],
   '**Omaha.** The cold front has passed Omaha, so the cold air is there now. Kansas City is still in the warm air ahead of it.',
   'Behind a cold front: cooler.')
sq(2, 'A warm front is still far away but heading your way. Which clouds usually show up first?',
   ['High, thin, wispy cirrus clouds', 'Tall cumulonimbus storm towers', 'Puffy, fair-weather cumulus clouds', 'Low gray fog right at the ground'], 0,
   'Warm air climbs gently up over the cold air, starting far ahead.',
   ['At a warm front, warm air slides slowly up over cold air.', 'The highest part of that slope is far ahead of the front.',
    'Up there it makes thin, wispy cirrus clouds.', 'So cirrus clouds show up first.'],
   '**High, thin, wispy cirrus clouds.** Warm air slides far up over the cold air ahead of a warm front, so the first sign is high cirrus.',
   'Next come cirrostratus and altostratus, then rain.')
sq(2, 'Which of these is extreme weather?',
   ['A tornado tearing through a town', 'An earthquake cracking a road',
    'A light drizzle on a cool morning', 'A meteor shower at midnight'], 0,
   'It has to be dangerous AND come from the atmosphere.',
   ['An earthquake is dangerous, but it comes from inside the Earth.', 'A drizzle comes from the air but is not dangerous.',
    'A meteor shower happens in space.', 'A tornado is dangerous and driven by the atmosphere, so it is extreme weather.'],
   '**A tornado tearing through a town.** It is dangerous and driven by the atmosphere. An earthquake is dangerous but not weather.',
   'Dangerous plus atmosphere equals extreme weather.')
sq(2, 'Weather radar shows a huge spinning storm over the ocean with a quiet circle in its middle. What is the storm, and what is the quiet circle?',
   ['A hurricane; the eye', 'A hurricane; the eye wall', 'A tornado; the funnel', 'A blizzard; the eye'], 0,
   'Which storm has a calm center?',
   ['A huge spinning storm over the ocean is a hurricane.', 'Its calm center is called the eye.',
    'The eye wall around it has the strongest winds.', 'So it is a hurricane, and the quiet circle is the eye.'],
   '**A hurricane; the eye.** A hurricane\'s calm center is the eye. The eye wall around it is where the winds are strongest.',
   'Eye: calm. Eye wall: strongest winds.')
sq(1, 'Which gas in the air traps heat and adds to the greenhouse effect?',
   ['Methane', 'Nitrogen', 'Oxygen', 'Argon'], 0,
   'Three of these do not trap heat.',
   ['Greenhouse gases include carbon dioxide, methane and nitrous oxide.', 'Nitrogen and oxygen are not greenhouse gases.',
    'Argon does not trap heat either.', 'So the answer is methane.'],
   '**Methane.** Methane is a greenhouse gas. Nitrogen and oxygen make up most of the air but do not trap heat.',
   'CO₂, CH₄ (methane) and N₂O are the greenhouse gases to know.')
sq(2, 'Why is Earth warming so quickly right now?',
   ['People burn fuels that add greenhouse gases', 'The Sun is getting much hotter every year',
    'Earth is moving closer to the Sun each year', 'Volcanoes are erupting far more than before'], 0,
   'What adds extra greenhouse gases to the air?',
   ['Burning gasoline and coal adds carbon dioxide.', 'Carbon dioxide is a greenhouse gas.',
    'More greenhouse gases trap more heat.', 'So people burning fuels is the main cause.'],
   '**People burn fuels that add greenhouse gases.** Today\'s rapid warming is mostly from human activity.',
   'Mostly means primarily: the same word the test uses.')
sq(3, 'Which of these is NOT an impact of climate change?',
   ['More earthquakes shaking cities', 'Sea levels rising as ice melts', 'More extreme storms and heat waves',
    'Animals moving to find cooler homes'], 0,
   'Which one starts inside the Earth, not in the air?',
   ['Melting ice raises sea levels.', 'A warmer atmosphere fuels more extreme weather.',
    'Animals move when their homes get too warm.', 'Earthquakes come from inside the Earth, so they are not an impact of climate change.'],
   '**More earthquakes shaking cities.** Earthquakes come from inside the Earth. The other three are real impacts of a warming climate.',
   'Name two impacts you can explain: rising seas and more extreme weather are good ones.')

SORTS = [
  {'id': 's1', 'title': 'Weather or climate?', 'a': 'Weather', 'b': 'Climate', 'items': [
    {'t': 'Thunderstorms are likely this afternoon', 'k': 'a', 'why': 'One afternoon is a short time.'},
    {'t': 'Tomorrow\'s high will be 54°F with a cold wind', 'k': 'a', 'why': 'A forecast for one day.'},
    {'t': 'Six inches of snow fell last night', 'k': 'a', 'why': 'It happened on one night.'},
    {'t': 'The fog should clear by 10 this morning', 'k': 'a', 'why': 'One morning is a short time.'},
    {'t': 'A cold front brings showers on Sunday', 'k': 'a', 'why': 'It names a single day.'},
    {'t': 'Hail fell during recess today', 'k': 'a', 'why': 'It happened today.'},
    {'t': 'Phoenix has hot summers and mild winters', 'k': 'b', 'why': 'It is true year after year.'},
    {'t': 'Seattle is rainy through most winters', 'k': 'b', 'why': 'Most winters is a long-term pattern.'},
    {'t': 'Antarctica stays below freezing almost all year', 'k': 'b', 'why': 'It is the usual pattern, every year.'},
    {'t': 'July in this city has averaged 106°F for 30 years', 'k': 'b', 'why': 'An average over 30 years is a long-term pattern.'},
    {'t': 'Hurricane season in Florida runs from June to November', 'k': 'b', 'why': 'It happens on the same schedule every year.'},
    {'t': 'The rainforest gets rain nearly every day, year after year', 'k': 'b', 'why': 'Year after year is a long-term pattern.'}]},
  {'id': 's2', 'title': 'High pressure or low pressure?', 'a': 'High pressure', 'b': 'Low pressure', 'items': [
    {'t': 'Clear, sunny skies all day', 'k': 'a', 'why': 'Sinking air in high pressure keeps clouds away.'},
    {'t': 'Calm, dry air sinking toward the ground', 'k': 'a', 'why': 'Air sinks in high pressure.'},
    {'t': 'A big blue H on the map', 'k': 'a', 'why': 'H stands for high pressure.'},
    {'t': 'A barometer reading that keeps rising', 'k': 'a', 'why': 'Rising pressure means high pressure is building.'},
    {'t': 'Light winds and a nice day for a picnic', 'k': 'a', 'why': 'High pressure usually means nice weather.'},
    {'t': 'Thunderstorms building nearby', 'k': 'b', 'why': 'Low pressure with moisture brings storms.'},
    {'t': 'Clouds and rain moving in', 'k': 'b', 'why': 'Rising air in low pressure makes clouds and rain.'},
    {'t': 'Warm, moist air rising and cooling into clouds', 'k': 'b', 'why': 'Air rises in low pressure.'},
    {'t': 'A big red L on the map', 'k': 'b', 'why': 'L stands for low pressure.'},
    {'t': 'A barometer reading that keeps falling', 'k': 'b', 'why': 'Falling pressure means low pressure is coming.'}]},
]

OUT_B = 'content/science-atmo-test.json'
build('wayfinder', C2, Q2, 'unit-sci-atmo-test', 'Unit 3 · Atmosphere Study Test', 'science',
      'Fresh practice on everything the Atmosphere test covers: the layers of the atmosphere, convection, '
      'pressure and wind, weather or climate, the four weather instruments, clouds, fronts on a weather map, '
      'extreme weather, and the greenhouse effect and climate change.',
      'The real test asks the same ideas about places and maps you have not seen, so practicing on new '
      'examples is the best check that you know the idea and not just one question.',
      [('Put the layers of the atmosphere in order and name the weather layer.', 'added'),
       ('Use convection and pressure to explain how air and wind move.', 'source'),
       ('Sort statements into weather and climate.', 'source'),
       ('Read fronts and pressure on a weather map and predict the weather.', 'source'),
       ('Name extreme storms, greenhouse gases and impacts of climate change.', 'source')],
      'This is the parallel study test: the same skills as the teacher\'s study guide on all-new examples '
      '(no Minot, Bismarck, Waco, Rapid City or Alaska), so she cannot answer from memory of the paper. It '
      'runs as one 21-question sitting with the options shuffled, and anything she misses lands in the Growth '
      'Zone. It adds two things the guide does not ask outright: the order of the four layers of the atmosphere '
      '(the guide names only the troposphere and the stratosphere), and two data tables, a falling barometer '
      'and a week of rain-gauge readings. There are two swipe-sort sets, weather or climate and high or low '
      'pressure. The test is Thursday 12/3.',
      ('Twenty-one questions in one sitting, then the two sort games. Do it after the paper guide and see which ideas still wobble.', 20),
      OUT_B, 'Atmosphere Test Study Guide + answer key (Drive)', 'source', offset_hours=3, round_=21, order_=2)

# Finish unit B: build() ships everything as a draft; these go live (Chris, 12/2).
pB = os.path.join(REPO, OUT_B)
j = json.load(io.open(pB, encoding='utf-8'))
uB = j['records']['unit-sci-atmo-test']
uB.pop('status', None)
uB.update({'prep': True, 'quarter': 2, 'libv': 1, 'sorts': SORTS, 'updatedAt': STAMP})
ordq = [x for x in uB['questions'] if x.get('kind') == 'order']
assert len(ordq) == 1 and ordq[0]['opts'] == ['Troposphere', 'Stratosphere', 'Mesosphere', 'Thermosphere']
io.open(pB, 'w', encoding='utf-8').write(json.dumps({'v': 1, 'records': {uB['id']: uB}}, ensure_ascii=False, indent=1))

pA = os.path.join(REPO, 'content', 'science-atmo-guide.json')
io.open(pA, 'w', encoding='utf-8').write(json.dumps({'v': 1, 'records': {unitA['id']: unitA}}, ensure_ascii=False, indent=1))
print('wrote science-atmo-guide.json  %d cards %d questions  guide prep order 1' % (len(C), len(Q)))
print('wrote science-atmo-test.json   %d cards %d questions  prep order 2 round 21, %d sort sets'
      % (len(uB['cards']), len(uB['questions']), len(SORTS)))
print('paper key preserved:', got)
