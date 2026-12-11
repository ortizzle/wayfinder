"""Unit 6 · Test Review: Extra Study (unit-m6-review), Math.

Built from River_Topic_6_Extra_Study.pdf in her Unit 6 - Math folder (12/10):
a 20-item practice sheet (decimal division by whole numbers and by decimals,
powers of 10, estimating, rounding, a hundredths grid, whole-number long
division and multiplication), its strategy reminders and an answer key.

All 20 key answers were re-derived. Two are worth a note and both are in the
parentNote rather than graded: item 5's key mixes 60 ÷ 9 with the nearest-whole
estimate 59 ÷ 9, and item 11's key picks 48 ÷ 8 = 6 when 56 ÷ 8 = 7 is the
closer compatible number for 52.8 ÷ 8 (exact 6.6).

Every quotient and product here is computed with Decimal and asserted; every
wrong option is a named slip; FORBID refuses the sheet's own numbers.
Ships live (no status), prep:true, quarter 2, libv 1, round 10, series Unit 6.
"""
import json, os, re, sys
from decimal import Decimal as D
sys.path.insert(0, os.path.dirname(__file__))
from unit_common import card, q, build, REPO

DV, X = '÷', '×'
C, Q = [], []

def eq(a, b): assert D(str(a)) == D(str(b)), (a, b)

# ---- cards: the sheet's reminders -------------------------------------------
card(C, 'Divide by 10 or 100',
     '**Move the decimal point left: 1 place for 10, 2 places for 100.**\n'
     '• 56.4 %s 10 = 5.64\n• 36.8 %s 100 = 0.368' % (DV, DV),
     'Dividing makes it smaller, so the point moves left.')
card(C, 'Multiply by 10',
     '**Move the decimal point 1 place right.**\n• 4.38 %s 10 = 43.8' % X,
     'Multiplying by 10 makes it bigger: right.')
card(C, 'Powers of 10',
     '**The exponent on 10 is how many places the point moves.**\n'
     '• 10² = 100, so 860 %s 10² = 8.6: two places left.' % DV,
     'Exponent = number of zeros = number of places.')
card(C, 'Divide by a decimal',
     '**Move the point in BOTH numbers the same number of places until the divisor is a whole number.**\n'
     '• 3.15 %s 0.05 → 315 %s 5 = 63\n• 0.48 %s 0.08 → 48 %s 8 = 6' % (DV, DV, DV, DV),
     'Same move to both numbers keeps the answer the same.')
card(C, 'Estimate a quotient',
     '**Round both numbers to friendly whole numbers, then divide.**\n'
     '• For a single divisor, pick the multiple of it closest to the dividend.\n'
     '• 52.8 %s 8: 56 %s 8 = 7 is closer than 48 %s 8 = 6 (the exact answer is 6.6).' % (DV, DV, DV),
     'Closest friendly number, closest estimate.', frm='added')
card(C, 'Long division',
     '**Divide, multiply, subtract, bring down, and repeat.**\n'
     '• With a decimal dividend, put the point in the quotient straight above the point in the dividend.',
     'Does McDonald\'s Sell Burgers? Divide, Multiply, Subtract, Bring down.')
card(C, 'Zeros in the quotient',
     '**If a place has too little to share, write 0 there and bring down the next digit.**\n'
     '• 18.72 %s 4 = 4.68, but 24.36 %s 6 = 4.06, with a 0 in the tenths.' % (DV, DV),
     'Too little to share? Write 0, keep going.', frm='added')
card(C, 'Check by multiplying',
     '**Quotient %s divisor should give back the dividend.**\n'
     '• 7.56 %s 18 = 0.42, and 0.42 %s 18 = 7.56.' % (X, DV, X),
     'Undo division with multiplication.')
card(C, 'Hundredths grid',
     '**A 10 by 10 grid has 100 squares, and each square is 0.01.**\n'
     '• Shade 0.3 one way and 0.6 the other: the overlap is 18 squares, so 0.3 %s 0.6 = 0.18.' % X,
     'The overlap is the product.')
card(C, 'Rounding',
     '**Look one place to the right of the place you are rounding to: 5 to 9 rounds up, 0 to 4 stays.**\n'
     '• 86.247 to the nearest hundredth: the thousandths digit is 7, so 86.25.',
     'Look one place right.')

# ---- questions ----------------------------------------------------------------
def mc(lv, text, opts, hint, steps, main, tip, frm='source'):
    assert len(set(opts)) == 4, opts
    q(Q, lv, text, opts, 0, hint, steps, main, tip, frm)

eq(D('8.4') / 7, '1.2')
mc(1, 'Divide: 8.4 %s 7' % DV, ['1.2', '12', '0.12', '58.8'],
   'Estimate first: 8.4 is a bit more than 7.',
   ['8 %s 7 = 1 with 1 left over.' % DV, 'Bring down the 4: 14 %s 7 = 2.' % DV,
    'The point goes straight above the point: 1.2.', 'Check: 1.2 %s 7 = 8.4.' % X],
   '**1.2.** 8.4 is a little more than 7, so the answer is a little more than 1. 12 leaves the point out, 0.12 puts it one place too far left, and 58.8 multiplies instead.',
   'Estimate first, then place the point.')
eq(D('24.36') / 6, '4.06')
mc(2, 'A hiker walked 24.36 miles over 6 days, the same distance each day. How far did she walk each day?',
   ['4.06 miles', '4.6 miles', '40.6 miles', '0.406 miles'],
   'Watch the tenths place: is there enough to share?',
   ['24 %s 6 = 4.' % DV, 'Tenths: 3 %s 6 is too little, so write 0.' % DV,
    'Bring down: 36 hundredths %s 6 = 6 hundredths.' % DV, '4.06 miles each day.',
    'Check: 4.06 %s 6 = 24.36.' % X],
   '**4.06 miles.** 3 tenths cannot be shared among 6, so a 0 holds the tenths place. Writing 4.6 skips that zero; 40.6 and 0.406 put the point in the wrong place.',
   'Too little to share? Write 0.')
eq(D('73.5') / 10, '7.35')
mc(1, 'Mentally divide: 73.5 %s 10' % DV, ['7.35', '735', '0.735', '0.0735'],
   'Dividing by 10: which way does the point move?',
   ['Dividing by 10 makes the number smaller.', 'Move the point 1 place left.', '73.5 becomes 7.35.'],
   '**7.35.** Dividing by 10 moves the point one place left. 735 moves it the wrong way; 0.735 and 0.0735 move it too far.',
   'Divide: left. Multiply: right.')
eq(D('4700') / 10**3, '4.7')
mc(2, 'What is the missing exponent? 4,700 %s 10^? = 4.7' % DV, ['3', '2', '4', '1'],
   'Count how many places the point moved.',
   ['4,700 is 4700.0.', 'To reach 4.7, the point moves 3 places left.', 'Three places means 10³ = 1,000.',
    'The exponent is 3.'],
   '**3.** 4,700 %s 1,000 = 4.7, and 1,000 is 10³. An exponent of 2 gives 47, 4 gives 0.47, and 1 gives 470.' % DV,
   'Exponent = places moved.')
eq(D(48) / 6, 8)
mc(2, 'Estimate 47.8 %s 6.1 by rounding each number to the nearest whole number.' % DV, ['8', '7', '9', '80'],
   'Round 47.8 and 6.1 first.',
   ['47.8 rounds to 48.', '6.1 rounds to 6.', '48 %s 6 = 8.' % DV],
   '**8.** 47.8 rounds to 48 and 6.1 rounds to 6, and 48 %s 6 = 8. The exact answer is about 7.8, so 8 is a good estimate. 80 would mean the point slipped.' % DV,
   'Round both, then divide.')
eq(D(135) / 15, 9)
mc(2, 'A club spent $135 on 15 identical folders. What did each folder cost?',
   ['$9.00', '$90.00', '$0.90', '$1.11'],
   'Total cost divided by the number of folders.',
   ['Divide 135 by 15.', '15 %s 9 = 135.' % X, 'Each folder cost $9.00.'],
   '**$9.00.** 135 %s 15 = 9. $90.00 and $0.90 put the point in the wrong place, and $1.11 divides 15 by 135, the wrong way round.' % DV,
   'Check: 15 folders %s $9 = $135.' % X)
eq(D('52.6') / 100, '0.526')
mc(2, 'Which equation is true?',
   ['52.6 %s 100 = 0.526' % DV, '52.6 %s 10 = 526' % DV, '52.6 %s 1 = 5.26' % DV, '52.6 %s 100 = 5.26' % DV],
   'Check each one by counting places.',
   ['%s 10 moves the point 1 place left: 5.26, not 526.' % DV, '%s 1 changes nothing: 52.6.' % DV,
    '%s 100 moves the point 2 places left: 0.526.' % DV, 'So 52.6 %s 100 = 0.526 is the true one.' % DV],
   '**52.6 %s 100 = 0.526.** Dividing by 100 moves the point two places left. 526 moves it the wrong way, dividing by 1 changes nothing, and 5.26 moves it only one place.' % DV,
   'Count the zeros, count the places.')
eq(D('2.56') / 4, '0.64')
mc(1, 'A model shows 2.56 split equally into 4 groups. How much is in each group?',
   ['0.64', '6.4', '0.064', '10.24'],
   'Is each group more or less than 1?',
   ['2.56 %s 4.' % DV, '2 %s 4 is too little: write 0 in the ones.' % DV, '25 tenths %s 4 = 6 tenths, 1 left.' % DV,
    '16 hundredths %s 4 = 4 hundredths: 0.64.' % DV],
   '**0.64.** 2.56 is less than 4, so each group is less than 1. 6.4 and 0.064 put the point in the wrong place; 10.24 multiplies instead.',
   'Smaller divided by bigger: less than 1.')
eq(D('8.64') / 16, '0.54')
mc(2, 'Divide: 8.64 %s 16' % DV, ['0.54', '5.4', '0.054', '138.24'],
   'Is the answer more or less than 1?',
   ['8.64 is less than 16, so the answer is less than 1.', '86 tenths %s 16 = 5 tenths, 6 left.' % DV,
    '64 hundredths %s 16 = 4 hundredths.' % DV, 'So 0.54. Check: 0.54 %s 16 = 8.64.' % X],
   '**0.54.** 0.54 %s 16 = 8.64. 5.4 and 0.054 put the point one place off, and 138.24 multiplies instead of dividing.' % X,
   'Multiply back to check.')
eq(D('2.45') / D('0.05'), 49)
mc(3, 'Divide: 2.45 %s 0.05' % DV, ['49', '0.49', '4.9', '490'],
   'Make the divisor a whole number first.',
   ['Move the point 2 places right in 0.05: 5.', 'Move it 2 places right in 2.45 too: 245.',
    '245 %s 5 = 49.' % DV, 'Check: 49 %s 0.05 = 2.45.' % X],
   '**49.** Both numbers move two places: 245 %s 5 = 49. 0.49 moves only the divisor (2.45 %s 5), 4.9 moves the dividend only one place, and 490 moves it three.' % (DV, DV),
   'Same number of places, both numbers.')
assert abs(D('61.6') / 9 - 7) < abs(D('61.6') / 9 - 6)
mc(3, 'A cook has 61.6 ounces of soup to share equally among 9 bowls. Which estimate is best?',
   ['63 %s 9 = 7, because 63 is the multiple of 9 closest to 61.6' % DV,
    '54 %s 9 = 6, because 54 is a multiple of 9 that is easy' % DV,
    '60 %s 10 = 6, because both of those numbers are round' % DV,
    '61 %s 9 = 61, because the point can be left out' % DV],
   'Which multiple of 9 is closest to 61.6?',
   ['Multiples of 9 near 61.6: 54 and 63.', '61.6 is 1.4 from 63 and 7.6 from 54.',
    '63 %s 9 = 7.' % DV, 'The exact answer is about 6.8, so 7 is closest.'],
   '**63 %s 9 = 7.** 63 is the multiple of 9 nearest 61.6, so it gives the closest estimate; the exact answer is about 6.8. 54 is a multiple too, but it is much farther away.' % DV,
   'Pick the compatible number closest to the real one.', frm='added')
eq(D('0.56') / D('0.07'), 8)
mc(2, 'Divide: 0.56 %s 0.07' % DV, ['8', '0.8', '80', '0.08'],
   'Move both points the same number of places.',
   ['Move both points 2 places right.', '0.56 becomes 56; 0.07 becomes 7.', '56 %s 7 = 8.' % DV],
   '**8.** 56 %s 7 = 8. 0.8, 80 and 0.08 come from moving the two points different numbers of places.' % DV,
   'Make the divisor whole.')
eq(D('0.74') / 10, '0.074')
mc(1, 'Mentally divide: 0.74 %s 10' % DV, ['0.074', '7.4', '0.0074', '74'],
   'Dividing by 10: one place left.',
   ['Dividing by 10 moves the point 1 place left.', '0.74 becomes 0.074.', 'A 0 fills the tenths place.'],
   '**0.074.** One place left, with a 0 holding the tenths. 7.4 and 74 move the point the wrong way; 0.0074 moves it two places.',
   'Fill empty places with 0.')
eq(D('45.6') / D('0.8'), 57)
mc(3, 'Divide: 45.6 %s 0.8' % DV, ['57', '5.7', '570', '0.57'],
   'Make 0.8 a whole number.',
   ['Move both points 1 place right.', '45.6 becomes 456; 0.8 becomes 8.', '456 %s 8 = 57.' % DV,
    'Check: 57 %s 0.8 = 45.6.' % X],
   '**57.** 456 %s 8 = 57. 5.7 forgets to move the dividend\'s point; 570 moves it two places; 0.57 moves it the wrong way.' % DV,
   'Dividing by a number less than 1 gives a bigger answer.')
eq(D('3.6') / D('0.4'), 9)
mc(2, 'Divide: 3.6 %s 0.4' % DV, ['9', '0.9', '90', '4'],
   'Move both points 1 place.',
   ['Move both points 1 place right.', '36 %s 4 = 9.' % DV, 'Check: 9 %s 0.4 = 3.6.' % X],
   '**9.** 36 %s 4 = 9. 0.9 and 90 move the points by different amounts, and 4 adds 3.6 and 0.4.' % DV,
   'How many 0.4s fit in 3.6? Nine.')
eq(D('6.25') * 10, '62.5')
mc(1, 'Mentally multiply: 6.25 %s 10' % X, ['62.5', '0.625', '625', '16.25'],
   'Multiplying by 10: which way?',
   ['Multiplying by 10 makes the number bigger.', 'Move the point 1 place right.', '6.25 becomes 62.5.'],
   '**62.5.** One place right. 0.625 moves it the wrong way, 625 moves it two places, and 16.25 adds 10 instead.',
   'Multiply: right.')
mc(1, 'Round 53.684 to the nearest hundredth.', ['53.68', '53.69', '53.7', '54'],
   'Look at the thousandths digit.',
   ['The hundredths digit is 8.', 'The digit to its right is 4.', '0 to 4 stays: 53.68.'],
   '**53.68.** The thousandths digit is 4, so the hundredths digit stays 8. 53.69 rounds up when it should not; 53.7 and 54 round to the wrong place.',
   'Look one place to the right.')
eq(D('0.4') * D('0.7'), '0.28')
mc(2, 'On a 10 by 10 hundredths grid, 0.4 is shaded one way and 0.7 the other. What does the overlap show?',
   ['0.4 %s 0.7 = 0.28' % X, '0.4 + 0.7 = 1.1', '0.4 %s 0.7 = 2.8' % X, '0.4 %s 0.7 = 0.028' % X],
   'Count the squares where both shadings meet.',
   ['4 columns and 7 rows overlap.', '4 %s 7 = 28 squares.' % X, 'Each square is 0.01, so 28 squares is 0.28.'],
   '**0.4 %s 0.7 = 0.28.** The overlap is 28 of the 100 squares. Adding gives 1.1, which the overlap cannot show; 2.8 and 0.028 put the point in the wrong place.' % X,
   'Tenths times tenths makes hundredths.')
eq(D(5676) / 12, 473)
mc(2, 'Divide: 5,676 %s 12' % DV, ['473', '47', '4,730', '483'],
   'Estimate: 12 %s 500 = 6,000.' % X,
   ['56 %s 12 = 4, 8 left.' % DV, '87 %s 12 = 7, 3 left.' % DV, '36 %s 12 = 3.' % DV, 'So 473. Check: 473 %s 12 = 5,676.' % X],
   '**473.** 473 %s 12 = 5,676. 47 drops a digit, 4,730 adds one, and 483 slips in the tens step.' % X,
   'The estimate says about 500.')
eq(158 * 46, 7268); eq(158 * 6 + 158 * 4, 1580)
mc(2, 'Multiply: 158 %s 46' % X, ['7,268', '1,580', '6,320', '948'],
   'Two rows: 158 %s 6, then 158 %s 40.' % (X, X),
   ['158 %s 6 = 948.' % X, '158 %s 40 = 6,320.' % X, '948 + 6,320 = 7,268.'],
   '**7,268.** 948 + 6,320. 1,580 forgets the zero in the second row (158 %s 4 instead of %s 40); 6,320 and 948 are only one row each.' % (X, X),
   'The tens row needs its placeholder zero.')
eq(D('5.6') / D('0.7'), 8); eq(D('5.6') / 7, '0.8')
mc(3, 'Which equation is NOT true?',
   ['5.6 %s 7 = 8' % DV, '5.6 %s 0.7 = 8' % DV, '56 %s 7 = 8' % DV, '0.56 %s 0.07 = 8' % DV],
   'Which one did not move both points the same way?',
   ['5.6 %s 0.7: move both 1 place, 56 %s 7 = 8. True.' % (DV, DV), '56 %s 7 = 8. True.' % DV,
    '0.56 %s 0.07: move both 2 places, 56 %s 7 = 8. True.' % (DV, DV),
    '5.6 %s 7 = 0.8, not 8. Not true.' % DV],
   '**5.6 %s 7 = 8.** 5.6 %s 7 is 0.8. The other three are the same division, 56 %s 7, with both points moved the same number of places.' % (DV, DV, DV),
   'Moving only one point changes the answer.')
eq(D('0.78') * 12, '9.36')
mc(3, 'Lena says 9.36 %s 12 = 0.78. Which check proves it?' % DV,
   ['0.78 %s 12 = 9.36' % X, '0.78 + 12 = 12.78', '9.36 %s 12 = 112.32' % X, '12 %s 0.78 = 15.38' % DV],
   'Undo division with multiplication.',
   ['Multiply the quotient by the divisor.', '0.78 %s 12 = 9.36.' % X, 'That is the dividend, so 0.78 is right.'],
   '**0.78 %s 12 = 9.36.** Multiplying the quotient by the divisor gives back the dividend. Adding, multiplying the dividend, or dividing the other way round proves nothing.' % X,
   'Quotient times divisor equals dividend.')

# ---- guards ---------------------------------------------------------------------
FORBID = re.compile(r'(?<![\d.])(6\.3|18\.72|56\.4|860|58\.7|9\.2|126|36\.8|1\.44|7\.56|3\.15|52\.8|0\.48|'
                    r'0\.93|63\.7|4\.2|4\.38|86\.247|6,384|146)(?![\d])')
for x in Q:
    blob = ' '.join([x['q']] + x['opts'])
    assert not FORBID.search(blob), (x['id'], FORBID.search(blob).group(0))

PATH = 'content/math-u6-review.json'
build('wayfinder', C, Q, 'unit-m6-review', 'Unit 6 · Test Review: Extra Study', 'math',
      'The Topic 6 extra study sheet in your Unit 6 folder: dividing decimals by whole numbers and by '
      'decimals, powers of 10, estimating quotients, rounding to the hundredth, a hundredths grid, and '
      'whole-number long division and multiplication.',
      'This is the whole unit in one place, mixed the way a test mixes it, so the job is deciding which '
      'move each problem needs.',
      [('Divide a decimal by a whole number, placing the point and writing zeros where needed', 'source'),
       ('Divide by a decimal by moving both points until the divisor is whole', 'source'),
       ('Multiply and divide by 10, 100 and powers of 10 mentally', 'source'),
       ('Estimate a quotient with compatible numbers, and check by multiplying', 'source'),
       ('Round to the nearest hundredth and read a hundredths-grid product', 'source')],
      'Built from River_Topic_6_Extra_Study.pdf in her Unit 6 - Math folder: a 20-item practice sheet, its '
      'strategy reminders and an answer key. The numbers here are fresh; the sheet stays her own practice. '
      'Every quotient and product is computed and checked in the builder, and every wrong option is a named '
      'slip (the point one place off, the point moved the wrong way, only one number\'s point moved, a skipped '
      'zero, a missing placeholder zero, multiplying instead of dividing).\n\n'
      'All 20 key answers were re-derived and are right, with two small notes. Item 5 asks to round each '
      'number to the nearest whole, and its key mentions both 60 %s 9 and 59 %s 9; 59 %s 9 is the one that '
      'follows the instruction. Item 11\'s key picks 48 %s 8 = 6 as the best estimate for 52.8 %s 8, but 56 %s 8 = 7 '
      'is closer (the exact answer is 6.6). The unit teaches the closer compatible number and grades neither '
      'item.\n\n'
      'Dividing by a decimal (items 10, 12, 14 and 15) is new to the shelf: Lessons 2 to 4 cover dividing by '
      'whole numbers only.' % (DV, DV, DV, DV, DV, DV),
      ('Read the cards, then take a round of 10. Estimate first on every problem.', 15),
      PATH, 'River_Topic_6_Extra_Study.pdf (Unit 6 - Math, Drive)', 'source',
      offset_hours=3, round_=10)

p = os.path.join(REPO, PATH)
d = json.load(open(p, encoding='utf-8'))
u = d['records']['unit-m6-review']
u.pop('status', None)
u['quarter'] = 2
u['libv'] = 1
u['prep'] = True
u['series'] = 'Unit 6'
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('live, prep, series Unit 6')
