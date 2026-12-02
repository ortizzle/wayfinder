# -*- coding: utf-8 -*-
"""River's Unit 6 — dividing decimals (enVision grade-5, Topic 6), lessons
6-2 to 6-4. There is no 6-1 page in her `Unit 6 - Math` folder (listed to the
end of its page token, 12/2), so there is no Lesson 1 here.

Same shape as Unit 4 (build_math_unit4.py): one lesson per unit record,
shelved on the `Unit 6` book with `series`, `round:10`, no `order`, no `prep`.
Source: her `6-2_` to `6-4_ Student Edition Practice.pdf` pages, read for what
they ASK, never for her answers. Each title is the page's Essential Question
shortened into the skill it names:
  6-2 "How Can You Use Estimation to Find Quotients?"
  6-3 "How Can You Use Models to Find a Decimal Quotient?"
  6-4 "How Do You Divide Decimals by 2-Digit Numbers?"

UNLIKE every earlier math unit, these ship LIVE (Chris, 12/2): the builder
removes `status`, so the record counts as approved on arrival.

Nothing is worked by hand. Every quotient is computed below with Decimal and
asserted exact (q × divisor == dividend). Every wrong option on a worked
"What is a ÷ b?" comes from a named slip function and is asserted to be a
different number from the real quotient. `use()` refuses every division
printed on the three pages.
"""
import json, io, os, sys
from decimal import Decimal as Dm, ROUND_DOWN
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import unit_common as U

X, DV, MINUS = '×', '÷', '−'

def d(x): return x if isinstance(x, Dm) else Dm(str(x))

def f(x):
    """Plain decimal with thousands commas and no trailing zeros."""
    s = format(d(x).normalize(), 'f')
    if '.' in s:
        i, frac = s.split('.'); frac = frac.rstrip('0')
    else:
        i, frac = s, ''
    neg = i.startswith('-'); i = i.lstrip('-')
    i = '{:,}'.format(int(i))
    return ('-' if neg else '') + i + ('.' + frac if frac else '')

def money(x): return '$' + format(d(x).quantize(Dm('0.01')), 'f')

def places(x):
    s = format(d(x).normalize(), 'f')
    return len(s.split('.')[1]) if '.' in s else 0

# Every division printed on the three practice pages (dividend, divisor).
def key(a, b): return (d(a).normalize(), d(b).normalize())
BOOK = set(key(a, b) for a, b in [
    # 6-2
    (473.89, 12), (480, 12), (470, 10), (48, 12), (53.1, 8.4), (53, 8), (54, 9),
    (0.2, 4), (1.35, 0.6), (42, 6.8), (102, 9.6), (48.9, 4), (72.59, 7), (15.4, 1.9),
    (44.07, 6.3), (64.5, 12.3), (65, 10), (60, 12), (7, 0.85), (9.6, 0.91), (17.7, 3.2),
    (91.02, 4.9), (45.64, 6.87), (821.22, 79.4), (22.5, 3), (15.66, 9.3), (156.3, 14.5),
    (4.2, 5), (40, 5), (7.50, 8), (28.5, 14.5), (34.42, 5), (35, 5), (35, 7), (30, 10),
    (40, 10), (117.50, 18),
    # 6-3
    (2.58, 3), (2.40, 3), (0.18, 3), (8.24, 4), (2.16, 4), (2.38, 7), (4.71, 3), (1.76, 8),
    (5.36, 2), (1.35, 3), (5.72, 4), (2.65, 5), (791.3, 7.913), (5.16, 6), (264, 52),
    (49.50, 6), (38.60, 4),
    # 6-4
    (84.8, 16), (80, 16), (4.8, 16), (306.25, 49), (28.5, 15), (78.2, 17), (68, 17),
    (10.2, 17), (304.75, 53), (265, 53), (37.1, 53), (2.65, 53), (91.8, 27), (3.9, 15),
    (39.6, 12), (247.5, 50), (98.75, 25), (479.76, 24), (20.4, 12), (20.4, 10),
    (27.3, 13), (73.5, 21),
])
USED = set()

def use(a, b):
    """Every division a question asks goes through here."""
    k = key(a, b)
    assert k not in BOOK, ('reuses the practice page', a, b)
    USED.add(k)
    return d(a) / d(b)

def exact(a, b):
    q = use(a, b)
    assert q * d(b) == d(a), (a, b, q)
    return q

def opts4(ans, *wrong):
    o = [ans] + list(wrong)
    assert len(o) == 4 and len(set(o)) == 4, o
    return o

# ── Named slips for a ÷ b ──────────────────────────────────────────────────
def s_right(a, b): return d(a) / d(b) * 10              # point one place too far right
def s_left(a, b):  return d(a) / d(b) / 10              # point one place too far left
def s_whole(a, b):                                      # decimal point left out
    return Dm(int(format((d(a) / d(b)).normalize(), 'f').replace('.', '')))
def s_mul(a, b):   return d(a) * d(b)                   # multiplied instead of dividing
def s_skip0(a, b):
    """A zero inside the quotient skipped: 3.05 → 3.5."""
    s = format((d(a) / d(b)).normalize(), 'f')
    i, fr = s.split('.')
    t = fr.lstrip('0')
    assert t != fr, ('no zero to skip', a, b)
    return Dm(i + '.' + t)
def s_tenths(a, b):                                     # stopped at the tenths
    return (d(a) / d(b)).quantize(Dm('0.1'), rounding=ROUND_DOWN)
def s_noregroup(a, b):
    """Each place of the dividend shared on its own, leftovers thrown away:
    5.36 ÷ 2 → 2, 1, 3 → 2.13."""
    b = int(d(b)); s = format(d(a).normalize(), 'f'); i, fr = s.split('.')
    return Dm(str(int(i) // b) + '.' + ''.join(str(int(c) // b) for c in fr))
def s_partial(a, b):                                    # only the whole-number partial quotient kept
    return (d(a) / d(b)).to_integral_value(rounding=ROUND_DOWN)
NM = {s_right: 'the point one place too far right', s_left: 'the point one place too far left',
      s_whole: 'the decimal point left out', s_mul: 'multiplying instead of dividing',
      s_skip0: 'the zero inside the quotient skipped', s_tenths: 'stopping at the tenths and dropping what was left',
      s_noregroup: 'each place shared on its own with the leftovers thrown away, no regrouping',
      s_partial: 'only the whole-number part kept, the decimal partial quotient dropped'}

def unit(n, p):
    w = PLACE[p]
    return w[:-1] if n == 1 else w
PLACE = {2: 'hundreds', 1: 'tens', 0: 'ones', -1: 'tenths', -2: 'hundredths', -3: 'thousandths'}

def walk(a, b):
    """Long division place by place, as words. Starts at the first place with
    enough to share and says what was regrouped to get there."""
    a, b = d(a), int(d(b))
    q = a / b
    n = max(places(a), places(q))
    A = int(a.scaleb(n))
    digs = [int(c) for c in str(A)]
    top = len(digs) - 1 - n           # power of ten of the leading digit
    out, rem, started = [], 0, False
    for k, dg in enumerate(digs):
        p = top - k
        cur = rem * 10 + dg
        qd, rem = cur // b, cur % b
        if not started and qd == 0:
            continue
        pre = ''
        if not started and k > 0:
            pre = 'The %s are too few to share, so regroup them: ' % PLACE[p + 1]
        started = True
        e = '%s%d %s %s %d = %d %s' % (pre, cur, unit(cur, p), DV, b, qd, unit(qd, p))
        if rem:
            e += ', with %d %s left to trade for %s' % (rem, unit(rem, p), PLACE[p - 1])
        out.append(e)
    assert rem == 0
    return '; '.join(out) + '.'

def div_q(lv, a, b, slips, est, hint, tip, walk_it=True):
    ans = exact(a, b)
    vals = [fn(a, b) for fn in slips]
    for v in vals: assert v != ans, (a, b, v)
    wrong = [f(v) for v in vals]
    why = '; '.join('%s is %s' % (w, NM[fn]) for w, fn in zip(wrong, slips))
    steps = ['Estimate first: %s.' % est]
    if walk_it and int(d(b)) < 10:
        steps.append('Share place by place: ' + walk(a, b))
    else:
        steps.append('Divide as with whole numbers, putting the decimal point in the quotient straight above the one in %s.' % f(a))
    steps += ['Check by multiplying: %s %s %s = %s.' % (f(ans), X, f(b), f(a)),
              'So %s %s %s = %s.' % (f(a), DV, f(b), f(ans))]
    return (lv, 'What is %s %s %s?' % (f(a), DV, f(b)), opts4(f(ans), *wrong), 0, hint, steps,
            '**%s.** %s %s %s = %s, which checks. The wrong answers come from real slips: %s.' % (
                f(ans), f(ans), X, f(b), f(a), why), tip)

def best_est(a, b, ca, cb, wrongs, how, hint, tip, lv=2):
    """'Which is the best estimate of a ÷ b?' The answer is ca ÷ cb, and it
    must be the option closest to the exact quotient. wrongs: (value, name)."""
    ex = use(a, b); est = d(ca) / d(cb)
    assert est == est.to_integral_value() or places(est) <= 2
    vals = [v for v, _ in wrongs]
    for v in vals: assert d(v) != est
    assert all(abs(est - ex) < abs(d(v) - ex) for v in vals), (a, b)
    why = '; '.join('%s is %s' % (f(v), nm) for v, nm in wrongs)
    return (lv, 'Which is the best estimate of %s %s %s?' % (f(a), DV, f(b)),
            opts4(f(est), *[f(v) for v in vals]), 0, hint,
            [how, '%s %s %s = %s.' % (f(ca), DV, f(cb), f(est)),
             'The exact quotient is %s, close to %s.' % (f(ex.quantize(Dm('0.01'))), f(est))],
            '**%s.** %s %s %s = %s is easy to do in your head and lands close to the exact %s. %s.' % (
                f(est), f(ca), DV, f(cb), f(est), f(ex.quantize(Dm('0.01'))), why[0].upper() + why[1:]), tip)

CLS, APP, SERIES = 'math', 'wayfinder', 'Unit 6'
SRC = 'enVision Topic 6 Student Edition practice pages — dividing decimals (Drive)'

def go(n, title, cards, qs, summary, why, objs, note, nxt, graphs=None):
    C, Q = [], []
    for a in cards: U.card(C, *a)
    for i, g in (graphs or {}).items(): C[i]['graph'] = g
    for a in qs: U.q(Q, *a)
    slug, uid = 'math-u6-l%d' % n, 'unit-m6u%d' % n
    U.build(APP, C, Q, uid, '%s · Lesson %d: %s' % (SERIES, n, title), CLS,
            summary, why, objs, note, nxt, 'content/%s.json' % slug,
            'Lesson 6-%d Student Edition practice pages (Drive)' % n, SRC,
            offset_hours=3, round_=10)
    fp = '%s/content/%s.json' % (U.REPO, slug)
    j = json.load(io.open(fp, encoding='utf-8'))
    rec = j['records'][uid]
    rec['series'] = SERIES
    rec['libv'] = 1
    rec['quarter'] = 2
    rec.pop('status', None)          # ships live (Chris, 12/2): absent = approved
    io.open(fp, 'w', encoding='utf-8').write(json.dumps(j, ensure_ascii=False, indent=1))

# ══ Lesson 2 · Estimate decimal quotients ═════════════════════════════════════
use('0.7', 5); assert d('0.7') / 5 < 1
use('2.45', '0.7'); assert d('2.45') / d('0.7') == d('3.5')
use('3.6', 9); assert d('3.6') / 9 == d('0.4')
use('37.80', 6); assert d('37.80') / 6 == d('6.3') and d('37.80') > 36
use('24.9', '4.2'); assert 24 / 4 == 6 and d('24.9') - d('4.2') == d('20.7')
use('358.20', 12); ex = d('358.20') / 12; assert abs(ex - 30) < abs(ex - 36)
use('287.40', 24); assert d('288') / 24 == 12 and d('288') / 2 == 144
GT1 = [('9.1', 7), ('4.8', 6), ('0.9', 3), ('7.2', 8)]
assert [i for i, (a, b) in enumerate(GT1) if d(a) / d(b) > 1] == [0]
for a, b in GT1: use(a, b)
GT1 = ['%s %s %s' % (f(a), DV, f(b)) for a, b in GT1]
# Which equation is the best way to estimate 34.9 ÷ 6.8? The answer's
# compatible numbers sit closest to the real ones AND give the closest quotient.
EQ_OPTS = [('35', '7'), ('36', '6'), ('32', '8'), ('40', '5')]
use('34.9', '6.8')
ex = d('34.9') / d('6.8')
dist = [abs(d(a) - d('34.9')) + abs(d(b) - d('6.8')) for a, b in EQ_OPTS]
gap = [abs(d(a) / d(b) - ex) for a, b in EQ_OPTS]
assert dist.index(min(dist)) == 0 and gap.index(min(gap)) == 0 and dist.count(min(dist)) == 1
assert len(set(d(a) / d(b) for a, b in EQ_OPTS)) == 4
EQ_OPTS = ['%s %s %s = %s' % (a, DV, b, f(d(a) / d(b))) for a, b in EQ_OPTS]

L2 = [
 (1, 'A question asks about how much each of 8 friends pays when they split a bill. What does it want?',
  ['A division estimate: a close, easy amount per friend', 'The exact amount, to the cent, found by multiplying',
   'The total bill, found by adding the shares', 'The number of friends, found by subtracting'], 0,
  'Splitting into equal shares is one operation. "About" tells you how exact to be.',
  ['Equal shares means divide.', '"About how much" means a close answer is enough.', 'So estimate the quotient.'],
  '**A division estimate.** Splitting a bill equally is division, and "about" says a rounded answer is fine.',
  'Read the question first: it tells you the operation and how exact to be.'),
 (1, 'When you estimate a quotient with compatible numbers, what are you looking for?',
  ['Nearby numbers that divide evenly, often from a basic fact', 'The exact numbers in the problem, copied again',
   'Numbers rounded up, so the answer always comes out bigger', 'Two numbers that add up to exactly 100'], 0,
  'Think of 41.6 %s 7 becoming 42 %s 7.' % (DV, DV),
  ['Compatible numbers are close to the real numbers.', 'They are chosen so the division comes out even.',
   'A basic fact like 42 %s 7 = 6 does the work in your head.' % DV],
  '**Nearby numbers that divide evenly.** 41.6 %s 7 becomes 42 %s 7 = 6, a basic fact.' % (DV, DV),
  'Hunt for a multiplication fact close to the real numbers.'),
 (1, 'Without dividing, is 0.7 %s 5 greater than or less than 1?' % DV,
  ['Less than 1, because 0.7 is smaller than 5', 'Greater than 1, because dividing by 5 is like multiplying by 5',
   'Equal to 1, because both numbers are small', 'Greater than 1, because 7 is more than 5'], 0,
  'Compare the number being shared with the number of shares.',
  ['0.7 is being shared into 5 equal parts.', '0.7 is less than 5.', 'When the dividend is less than the divisor, each part is less than 1.'],
  '**Less than 1.** A dividend smaller than the divisor always gives a quotient less than 1. (It is 0.14.)',
  'Dividend smaller than divisor means quotient smaller than 1.'),
 (1, 'Without dividing, is 2.45 %s 0.7 greater than or less than 1?' % DV,
  ['Greater than 1, because 2.45 is bigger than 0.7', 'Less than 1, because 0.7 is a decimal less than 1',
   'Less than 1, because dividing always makes a number smaller', 'Equal to 1, because both numbers have decimals'], 0,
  'Which is bigger, the number being divided or the number dividing it?',
  ['2.45 is bigger than 0.7.', 'More than one 0.7 fits into 2.45.', 'So the quotient is greater than 1.'],
  '**Greater than 1.** When the dividend is bigger than the divisor, more than one divisor fits, so the quotient is more than 1. (It is 3.5.)',
  'Compare the two numbers before you divide.'),
 best_est('41.6', 7, 42, 7, [(60, 'the point one place too far right'), ('0.6', 'the point one place too far left'),
                             (5, 'from 35 %s 7, which rounds 41.6 the long way down' % DV)],
          '41.6 is close to 42, and 42 %s 7 is a basic fact.' % DV,
          'Which multiple of 7 is close to 41.6?', 'Look for the nearest multiple of the divisor.'),
 best_est('62.7', '9.8', 60, 10, [(600, 'multiplying instead of dividing'), ('0.6', 'the point one place too far left'),
                                  (7, 'from 70 %s 10, which rounds 62.7 up past the nearest ten' % DV)],
          'Round to the nearest ten and the nearest whole: 62.7 is about 60 and 9.8 is about 10.',
          'Round 62.7 to the nearest ten and 9.8 to the nearest whole number.', 'Dividing by 10 is the easiest division there is.'),
 best_est('38.4', 12, 36, 12, [(30, 'the point one place too far right'), ('0.3', 'the point one place too far left'),
                               (4, 'from 48 %s 12, a multiple of 12 that is much farther from 38.4' % DV)],
          'Multiples of 12 are 12, 24, 36, 48. 36 is the one closest to 38.4.',
          'Count by 12s until you get close to 38.4.', 'For a divisor like 12, list its multiples.'),
 best_est('3.4', 6, '3.6', 6, [(6, 'forgetting that 36 here means 36 tenths'), ('0.06', 'the point one place too far left'),
                               ('20.4', 'multiplying instead of dividing')],
          '3.4 is 34 tenths, close to 36 tenths, and 36 tenths %s 6 = 6 tenths.' % DV,
          'Think of 3.4 as 34 tenths.', 'A small dividend is easier in tenths.'),
 (2, 'A box of 8 art kits costs $47.70. About how much is each kit?',
  ['About $6', 'About $60', 'About $0.60', 'About $5'], 0,
  'Which multiple of 8 is close to 47.70?',
  ['48 is a multiple of 8 close to 47.70.', '48 %s 8 = 6.' % DV, 'So each kit is about $6.'],
  '**About $6.** 47.70 is close to 48, and 48 %s 8 = 6. $5 comes from 40 %s 8, a multiple much farther from 47.70; $60 and $0.60 put the point in the wrong place.' % (DV, DV),
  'Pick the compatible number nearest the real one.'),
 (2, 'Which equation is the best way to estimate 34.9 %s 6.8?' % DV,
  EQ_OPTS, 0,
  'Find the compatible numbers closest to 34.9 and to 6.8.',
  ['34.9 is very close to 35.', '6.8 is very close to 7.', '35 %s 7 = 5 is a basic fact.' % DV, 'So 35 %s 7 = 5 is the best estimate.' % DV],
  '**35 %s 7 = 5.** Both numbers barely move: 34.9 to 35 and 6.8 to 7. The others change the numbers much more, so their quotients land farther from the exact 5.13.' % DV,
  'The best compatible numbers move the real numbers the least.'),
 (3, 'Jon says 3.6 %s 9 is about 4, because 36 %s 9 = 4. What went wrong?' % (DV, DV),
  ['3.6 is 36 tenths, so the quotient is 0.4', 'Nothing; 3.6 %s 9 really is about 4' % DV,
   'He should have rounded 9 to 10 to get 3.6', 'His fact is wrong: 36 %s 9 is 5, not 4' % DV], 0,
  'Is 3.6 bigger or smaller than 9?',
  ['3.6 is less than 9, so the quotient must be less than 1.', '3.6 is 36 tenths.',
   '36 tenths %s 9 = 4 tenths.' % DV, 'So 3.6 %s 9 = 0.4.' % DV],
  '**3.6 is 36 tenths, so the answer is 4 tenths, 0.4.** His fact was right but he dropped the tenths, so his answer is ten times too big.',
  'If the dividend is smaller than the divisor, the quotient is less than 1.'),
 (3, 'Six friends share $37.80 equally. Without finding the exact amount, will each friend get more than $6?',
  ['Yes, because $36 %s 6 = $6 and $37.80 is more than $36' % DV, 'No, because $37.80 rounds to $40 and $40 %s 6 is less than 7' % DV,
   'No, because dividing always gives less than the divisor', 'You cannot tell without dividing exactly'], 0,
  'What amount shared by 6 would give exactly $6 each?',
  ['$6 each for 6 friends is $36.', '$37.80 is more than $36.', 'So each share is more than $6.'],
  '**Yes.** $36 %s 6 = $6, and there is $1.80 more than $36 to share, so each friend gets more than $6. (Each gets $6.30.)' % DV,
  'Compare with the amount that gives an even share.'),
 (3, 'A puppy weighs 4.2 kg and its mother weighs 24.9 kg. About how many times as heavy as the puppy is the mother?',
  ['About 6 times', 'About 21 times', 'About 60 times', 'About 0.6 times'], 0,
  '"How many times as heavy" means divide the bigger weight by the smaller one.',
  ['24.9 is close to 24, and 4.2 is close to 4.', '24 %s 4 = 6.' % DV, 'So the mother is about 6 times as heavy.'],
  '**About 6 times.** 24 %s 4 = 6. About 21 comes from subtracting, which tells how much heavier, not how many times. 60 and 0.6 misplace the point.' % DV,
  '"How many times as" means divide; "how much more" means subtract.'),
 (3, 'To estimate $358.20 %s 12, Ana rounds to $360 %s 10 = $36 and Ben uses $360 %s 12 = $30. Whose estimate is closer, and why?' % (DV, DV, DV),
  ['Ben\'s, because he kept the divisor 12 and did not change it', 'Ana\'s, because rounding both numbers to tens is always closer',
   'Both are equally close, because both of them started from $360', 'Neither, because an estimate does not work with money amounts'], 0,
  'Which estimate changed the divisor more?',
  ['Both rounded $358.20 to $360.', 'Ana also changed 12 to 10, which shares among fewer groups.',
   'The exact quotient is $29.85, much closer to $30.'],
  '**Ben\'s.** He kept 12 and found a multiple of 12 near $358.20, so $30 is very close to the exact $29.85. Rounding 12 down to 10 makes each share too big.',
  'Changing the divisor a lot moves the quotient a lot.'),
 (3, 'Which quotient is greater than 1?',
  GT1, 0,
  'Look for the one where the dividend is bigger than the divisor.',
  ['4.8 is less than 6, 0.9 is less than 3, and 7.2 is less than 8.', '9.1 is bigger than 7.',
   'So only 9.1 %s 7 is greater than 1. It is 1.3.' % DV],
  '**9.1 %s 7.** It is the only one whose dividend is bigger than its divisor, so it is the only quotient over 1 (1.3).' % DV,
  'Bigger divided by smaller gives more than 1.'),
 (3, 'A bike costs $287.40, paid in equal monthly amounts over 2 years. About how much is each payment?',
  ['About $12', 'About $144', 'About $120', 'About $1.20'], 0,
  'How many months are in 2 years?',
  ['2 years is 24 months.', '$287.40 is close to $288, a multiple of 24.', '$288 %s 24 = $12.' % DV],
  '**About $12.** 2 years is 24 payments, and $288 %s 24 = $12. $144 divides by 2, the years, not by the 24 months; $120 and $1.20 misplace the point.' % DV,
  'Turn years into months before you divide.'),
]

go(2, 'Estimate Decimal Quotients', [
 ('Estimating a quotient',
  '**To estimate a quotient, swap in nearby numbers that are easy to divide, then divide in your head.**\n'
  '• "About how much each" asks for an estimate.\n'
  '• Division finds the size of equal shares.',
  'About = close, not exact.'),
 ('Estimate by rounding',
  '**Round the dividend and the divisor, then divide.**\n'
  '• 62.7 %s 9.8 → 60 %s 10 = 6.' % (DV, DV),
  'Round to numbers that are easy to divide.'),
 ('Compatible numbers',
  '**Pick nearby numbers that divide evenly, using a basic fact.**\n'
  '• 41.6 %s 7 → 42 %s 7 = 6.\n'
  '• For a divisor like 12, list its multiples: 12, 24, 36, 48, 60.' % (DV, DV),
  'Find the fact hiding near the numbers.'),
 ('Greater or less than 1',
  '**If the dividend is bigger than the divisor, the quotient is greater than 1. If it is smaller, the quotient is less than 1.**\n'
  '• 9.1 %s 7 is more than 1; 4.8 %s 6 is less than 1.' % (DV, DV),
  'Compare the two numbers first.'),
 ('Think in tenths',
  '**When the dividend is small, read it in tenths: 3.6 is 36 tenths, so 3.6 %s 9 is 4 tenths, 0.4.**' % DV,
  'Keep the unit: tenths in, tenths out.'),
 ('Keep the divisor if you can',
  '**Changing the divisor a lot moves the estimate a lot. A multiple of the real divisor is usually closer.**\n'
  '• $358.20 %s 12: $360 %s 12 = $30 beats $360 %s 10 = $36.' % (DV, DV, DV),
  'Move the numbers as little as possible.'),
 ('Deciding with an estimate',
  '**Compare the real dividend with an even one: $37.80 is more than $36, so $37.80 %s 6 is more than $6.**' % DV,
  'More to share means bigger shares.'),
 ('Times as many',
  '**"How many times as" means divide the bigger amount by the smaller one.**\n'
  '• 24.9 kg and 4.2 kg: 24 %s 4 = about 6 times.\n'
  '• "How much more" means subtract instead.' % DV,
  'Times as many: divide.'),
], L2,
 'Lesson 6-2 practice pages: estimating decimal quotients by rounding and with compatible numbers, deciding whether a quotient is greater or less than 1, critiquing an estimate made in tenths, and estimating in money and comparison word problems.',
 'Estimating first is how she will place the decimal point in every quotient for the rest of the unit.',
 [('Estimate a decimal quotient by rounding', 'source'),
  ('Estimate a decimal quotient with compatible numbers', 'source'),
  ('Tell whether a quotient is greater or less than 1 without dividing', 'source'),
  ('Use an estimate to decide or check in a word problem', 'source')],
 'Built from the lesson 6-2 practice pages in her Unit 6 folder, read for what they ask. The numbers are fresh, not the page\'s own. Two slips are worth a word: dropping the tenths in an estimate (3.6 %s 9 "about 4" when it is 0.4), and changing the divisor more than needed (rounding 12 to 10). No 6-1 page was in the folder, so the unit starts at Lesson 2.' % DV,
 ('Pick friendly numbers, divide in your head, and say whether the answer should be more or less than 1.', 12),
 graphs={3: {'table': {'title': 'Greater or less than 1?',
                       'head': ['Division', 'Dividend vs divisor', 'Quotient'],
                       'rows': [['9.1 %s 7' % DV, '9.1 > 7', 'more than 1'],
                                ['4.8 %s 6' % DV, '4.8 < 6', 'less than 1'],
                                ['7 %s 7' % DV, '7 = 7', 'exactly 1']],
                       'note': 'Compare before you divide.'}}})

# ══ Lesson 3 · Model dividing a decimal by a whole number ═════════════════════
use('1.68', 4); use('0.68', 4)
assert d('1.68') / 4 == d('0.42') and d('0.68') / 4 == d('0.17')
use('38.40', 6); use('29.40', 4)
assert d('38.40') / 6 == d('6.40') and d('29.40') / 4 == d('7.35') and d('7.35') - d('6.40') == d('0.95')
use('8.4', 4); assert d('8.4') / 4 == d('2.1')
use('4.32', 6); assert d('4.32') / 6 == d('0.72')
use('9.32', 4); assert d('9.32') / 4 == d('2.33')
use('4.92', 6); assert d('4.92') / 6 == d('0.82')

L3 = [
 (1, 'In a place-value block model, a flat stands for 1. Which block stands for one hundredth?',
  ['A small cube, because 100 of them make a flat', 'A rod, because 10 rods are needed to make a flat',
   'A flat, because every one of the blocks stands for 1', 'Ten flats, because a hundredth is a big amount'], 0,
  'How many small cubes fit in one flat?',
  ['A flat is 10 rods, and a rod is 10 cubes.', 'So a flat is 100 cubes.', 'If the flat is 1, a cube is 0.01, one hundredth.'],
  '**A small cube.** 100 cubes make the flat, so each is one hundredth. A rod is one tenth.',
  'Decide which block is 1 first.'),
 (1, 'You are sharing 3 ones among 4 equal groups. There are not enough ones to give each group one. What do you do?',
  ['Trade the 3 ones for 30 tenths and share those', 'Throw the 3 ones away and start with the tenths',
   'Give 3 groups a one and leave the fourth empty', 'Stop, because the division cannot be done'], 0,
  'What can you trade 1 one for?',
  ['1 one is 10 tenths.', '3 ones are 30 tenths.', '30 tenths can be shared among 4 groups.'],
  '**Trade them for 30 tenths.** Regrouping keeps the value the same and gives you pieces small enough to share.',
  'Not enough to share? Trade for the next smaller place.'),
 (1, 'How is dividing a decimal by a whole number like dividing a whole number by a whole number?',
  ['The steps are the same, and the point goes above the point', 'It is not alike at all; decimals need different steps',
   'You divide only the digits that come after the point', 'You must round the decimal to a whole number first'], 0,
  'Think of 4.68 %s 2 and 468 %s 2.' % (DV, DV),
  ['Divide place by place, regrouping as you go.', 'The digits come out the same as for whole numbers.',
   'The decimal point in the quotient goes straight above the one in the dividend.'],
  '**The steps are the same.** Divide each place, regroup what is left, then put the quotient\'s point straight above the dividend\'s.',
  'Same steps, one extra job: the point.'),
 (1, 'To find 4.92 %s 6, in which place does the first digit of the quotient go?' % DV,
  ['The tenths, because 4 ones are too few for 6 groups', 'The ones, because 4.92 starts with 4 whole ones',
   'The hundredths, because 4.92 has two decimal places', 'The tens, because the divisor 6 has only one digit'], 0,
  'Can 4 ones be shared into 6 groups?',
  ['4 ones are not enough for 6 groups.', 'Trade them: 49 tenths.', '49 tenths %s 6 = 8 tenths, so the first digit is in the tenths.' % DV,
   '4.92 %s 6 = 0.82.' % DV],
  '**The tenths.** 4 ones cannot make 6 groups, so they become 49 tenths, and the first digit of the quotient, 8, is tenths. The quotient is 0.82.',
  'If the first place is too small, the quotient starts in the next place.'),
 (1, 'You have 10 hundredths cubes left over and need to share them. What else could you trade 10 hundredths for, if you had to?',
  ['1 tenth rod', '1 whole flat', '10 tenths rods', '100 ones'], 0,
  'How many hundredths make a tenth?',
  ['10 hundredths = 1 tenth.', 'So 10 cubes make one rod.', 'Trading either way keeps the value the same.'],
  '**1 tenth rod.** 10 hundredths make 1 tenth, the same way 10 ones make 1 ten.',
  'Regroup decimals the way you regroup whole numbers.'),
 div_q(2, '3.42', 6, [s_right, s_left, s_tenths], '3.42 is about 3.6, and 3.6 %s 6 = 0.6' % DV,
       '3 ones cannot make 6 groups. Trade them for tenths.', 'A quotient less than 1 starts in the tenths.'),
 div_q(2, '4.68', 4, [s_left, s_noregroup, s_mul], '4.68 is about 4, and 4 %s 4 = 1' % DV,
       'Share the 4 ones first, then the tenths, then the hundredths.', 'Regroup any leftover before moving on.'),
 div_q(2, '7.35', 5, [s_right, s_noregroup, s_whole], '7.35 is about 7.5, and 7.5 %s 5 = 1.5' % DV,
       '7 ones into 5 groups leaves 2 ones to trade.', 'Leftover ones become tenths.'),
 div_q(2, '2.94', 7, [s_right, s_left, s_mul], '2.94 is about 2.8, and 2.8 %s 7 = 0.4' % DV,
       '2 ones cannot make 7 groups, so start with 29 tenths.', 'Less to share than groups means less than 1 each.'),
 div_q(2, '6.24', 8, [s_right, s_left, s_whole], '6.24 is about 6.4, and 6.4 %s 8 = 0.8' % DV,
       '62 tenths into 8 groups.', 'Estimate first, then place the point.'),
 div_q(2, '9.15', 3, [s_skip0, s_right, s_mul], '9.15 is about 9, and 9 %s 3 = 3' % DV,
       '1 tenth cannot make 3 groups. What goes in the tenths place?', 'When a place has too little to share, write a 0 there.'),
 (3, 'Dev models 1.68 %s 4. He leaves the flat out because it cannot be split 4 ways, shares the rest, and gets 0.17. What should he have done?' % DV,
  ['Traded the flat for 10 tenths, so each group gets 0.42', 'Nothing, because 0.17 is already the right answer',
   'Thrown away the leftover cubes as well, giving 0.1', 'Given the flat to one group whole, giving it 1.17'], 0,
  'A whole that cannot be shared is not thrown away. What is it worth in tenths?',
  ['1 flat = 10 tenths.', 'With the 6 tenths already there, that is 16 tenths.', '16 tenths %s 4 = 4 tenths, and 8 hundredths %s 4 = 2 hundredths.' % (DV, DV),
   'So 1.68 %s 4 = 0.42.' % DV],
  '**Trade the flat for 10 tenths.** Leaving it out lost a whole 1, so he only shared 0.68. With the flat traded, 16 tenths and 8 hundredths share out to 0.42 each.',
  'Never drop a piece you cannot share. Trade it.'),
 (3, 'Maya earned $38.40 for 6 hours of dog walking and $29.40 for 4 hours of raking leaves. Which job paid more per hour, and how much more?',
  ['Raking, by $0.95 an hour', 'Dog walking, by $9.00 an hour', 'Raking, by $9.00 an hour', 'Dog walking, by $0.95 an hour'], 0,
  'Find each hourly rate first.',
  ['Dog walking: $38.40 %s 6 = $6.40 an hour.' % DV, 'Raking: $29.40 %s 4 = $7.35 an hour.' % DV,
   '$7.35 %s $6.40 = $0.95.' % MINUS, 'So raking paid $0.95 more per hour.'],
  '**Raking, by $0.95 an hour.** $7.35 beats $6.40. Comparing the totals, $38.40 and $29.40, ignores the hours and points to the wrong job.',
  'Per hour means divide by the hours before comparing.'),
 (3, 'Four friends share $9.32 equally. How much does each friend get?',
  ['$2.33', '$23.30', '$2.30', '$37.28'], 0,
  'Find 9.32 %s 4.' % DV,
  ['9.32 is about 8, and 8 %s 4 = 2, so the answer is a little more than $2.' % DV,
   '9 ones %s 4 = 2 ones, 1 left; 13 tenths %s 4 = 3 tenths, 1 left; 12 hundredths %s 4 = 3 hundredths.' % (DV, DV, DV),
   'Check: $2.33 %s 4 = $9.32.' % X],
  '**$2.33.** $2.33 %s 4 = $9.32. $23.30 puts the point one place too far right, $2.30 stops at the tenths and drops the last 12 cents, and $37.28 multiplies.' % X,
  'Money keeps two places: dollars and cents.'),
 (3, 'Lin divides 8.4 by 4 and gets 0.21. Which estimate shows the mistake?',
  ['8 %s 4 = 2, so the answer is near 2' % DV, '8 + 4 = 12, so the answer is near 12',
   '84 %s 4 = 21, so 0.21 is right' % DV, '8 %s 4 = 32, so the answer is near 32' % X], 0,
  'Round 8.4 to a whole number and divide.',
  ['8.4 is about 8.', '8 %s 4 = 2.' % DV, '0.21 is ten times too small.', 'The real quotient is 2.1.'],
  '**8 %s 4 = 2.** The answer must be near 2, so 0.21 has the point one place too far left. The real quotient is 2.1.' % DV,
  'An estimate catches a slipped point.'),
 (3, 'What number makes 6 %s n = 4.32 true?' % X,
  ['0.72', '7.2', '25.92', '0.072'], 0,
  'Undo the multiplication: divide 4.32 by 6.',
  ['If 6 %s n = 4.32, then n = 4.32 %s 6.' % (X, DV), '43 tenths %s 6 = 7 tenths, 1 left; 12 hundredths %s 6 = 2 hundredths.' % (DV, DV),
   'So n = 0.72. Check: 6 %s 0.72 = 4.32.' % X],
  '**0.72.** 6 %s 0.72 = 4.32. 25.92 multiplies 4.32 by 6 instead of dividing, and 7.2 and 0.072 put the point in the wrong place.' % X,
  'Division undoes multiplication.'),
]

go(3, 'Model Dividing a Decimal by a Whole Number', [
 ('Place-value blocks',
  '**If a flat is 1, a rod is one tenth, 0.1, and a small cube is one hundredth, 0.01.**\n'
  '• 10 cubes make a rod; 10 rods make a flat.',
  'Pick the one, then the rest follow.'),
 ('Dividing is sharing',
  '**To divide 2.94 by 7, share 2.94 into 7 equal groups and find what one group holds.**',
  'Divide = equal groups.'),
 ('Regroup to share',
  '**When there are not enough pieces in a place to share, trade them for 10 of the next smaller place.**\n'
  '• 2 ones become 20 tenths.\n'
  '• 1 tenth left over becomes 10 hundredths.',
  'Trade down, then keep sharing.'),
 ('Start where you can',
  '**The quotient\'s first digit goes in the first place that has enough to share.**\n'
  '• 4.92 %s 6: 4 ones are too few, so start with 49 tenths. The quotient is 0.82.' % DV,
  'Too few ones means the answer starts in the tenths.'),
 ('Place the point',
  '**Put the decimal point in the quotient straight above the one in the dividend.**\n'
  '• Then divide exactly as you would whole numbers.',
  'Point over point.'),
 ('A zero in the quotient',
  '**If a place has too little to share, write 0 there and regroup.**\n'
  '• 9.15 %s 3 = 3.05: 1 tenth cannot make 3 groups.' % DV,
  'Too little? Write 0, then trade.'),
 ('Check by multiplying',
  '**Multiply the quotient by the divisor; you should get the dividend back.**\n'
  '• 0.42 %s 7 = 2.94.' % X,
  'Division and multiplication undo each other.'),
 ('Estimate to check',
  '**Round, divide in your head, and compare. If the answer is about 10 times too big or small, the point slipped.**\n'
  '• 8.4 %s 4 is near 2, so 0.21 is wrong.' % DV,
  'An estimate catches a slipped point.'),
], L3,
 'Lesson 6-3 practice pages: using place-value blocks to divide a decimal by a one-digit whole number, regrouping ones into tenths and tenths into hundredths, deciding where the quotient starts, finding a mistake in a model, and comparing hourly earnings.',
 'The model shows why the decimal point in the quotient sits straight above the dividend\'s: the pieces being shared never change their size.',
 [('Model dividing a decimal by a whole number with place-value blocks', 'source'),
  ('Regroup ones as tenths and tenths as hundredths to share them', 'source'),
  ('Tell which place the first digit of a quotient goes in', 'source'),
  ('Find and fix a mistake in a division model', 'source')],
 'Built from the lesson 6-3 practice pages in her Unit 6 folder, read for what they ask. The numbers are fresh, not the page\'s own. Every wrong option on a worked quotient comes from a named slip: the point one place off, the point left out, stopping at the tenths, multiplying instead, skipping a zero in the quotient (9.15 %s 3 as 3.5), or sharing each place on its own and throwing the leftovers away instead of regrouping (4.68 %s 4 as 1.12). That last one is the slip the blocks are built to prevent.' % (DV, DV),
 ('Share each place, trade what is left for the next smaller place, put the point above the point, then multiply back to check.', 12),
 graphs={2: {'table': {'title': '2.94 %s 7, place by place' % DV,
                       'head': ['Step', 'Ones', 'Tenths', 'Hundredths'],
                       'rows': [['Start', '2', '9', '4'],
                                ['Trade 2 ones', '0', '29', '4'],
                                ['Share 28 tenths: 4 each', '', '1 left', '4'],
                                ['Trade 1 tenth', '', '0', '14'],
                                ['Share 14 hundredths: 2 each', '', '', '0 left']],
                       'rowHead': True, 'hl': [[1, 2], [3, 3]],
                       'note': 'Each group gets 4 tenths and 2 hundredths: 0.42.'}}})

# ══ Lesson 4 · Divide decimals by two-digit whole numbers ═════════════════════
use('74.4', 31); assert d('74.4') / 31 == d('2.4')
use('91.2', 24)
use('62.4', 12); assert d('62.4') / 12 == d('5.2') and 12 * 5 + 12 * d('0.2') == d('62.4')
use('31.2', 12); assert d('31.2') / 12 == d('2.6') and 2 * (12 + d('2.6')) == d('29.2') and 12 + d('2.6') == d('14.6')
use('41.25', 15); assert d('41.25') / 15 == d('2.75') and d('41.25') * 15 == d('618.75') and d('41.25') - 15 == d('26.25')
use('345.60', 18); assert d('345.60') / 18 == d('19.2') and d('360') / 18 == 20
use('50.4', 14); assert d('50.4') / 14 == d('3.6')
use('64.6', 19); assert d('64.6') / 19 == d('3.4')
use('5.40', 12); use('10.32', 24)
assert d('5.40') / 12 == d('0.45') and d('10.32') / 24 == d('0.43')

L4 = [
 (1, 'An estimate says 74.4 %s 31 is a little more than 2. Long division gives the digits 2 and 4. What is the quotient?' % DV,
  ['2.4', '24', '0.24', '0.024'], 0,
  'Which of these is a little more than 2?',
  ['31 %s 2 = 62 and 31 %s 3 = 93, so 74.4 %s 31 is between 2 and 3.' % (X, X, DV), 'Only 2.4 is between 2 and 3.', 'Check: 2.4 %s 31 = 74.4.' % X],
  '**2.4.** The estimate says a little more than 2, and 2.4 %s 31 = 74.4 checks. 24, 0.24 and 0.024 are ten or more times off.' % X,
  'The estimate tells you where the point goes.'),
 (1, 'How can you check that 91.2 %s 24 = 3.8?' % DV,
  ['Multiply 3.8 %s 24 and see that it makes 91.2' % X, 'Add 3.8 + 24 and see that it makes 91.2',
   'Divide 3.8 by 24 and see that it makes 91.2', 'Subtract 24 from 91.2 and see that it makes 3.8'], 0,
  'Which operation undoes division?',
  ['Multiplication undoes division.', '3.8 %s 24 = 91.2.' % X, 'So the quotient checks.'],
  '**Multiply 3.8 %s 24.** It gives 91.2, the dividend, so 3.8 is right.' % X,
  'Quotient times divisor equals dividend.'),
 (1, 'An area model for 62.4 %s 12 has a side of 12 and two pieces with areas 60 and 2.4. What do the two widths, 5 and 0.2, add up to?' % DV,
  ['The quotient, 5.2', 'The dividend, 62.4', 'The divisor, 12', 'A remainder of 0.2'], 0,
  'The total area is 62.4 and one side is 12. What is the other side?',
  ['12 %s 5 = 60, the first piece.' % X, '12 %s 0.2 = 2.4, the second piece.' % X,
   '60 + 2.4 = 62.4, the whole area.', 'So the width 5 + 0.2 = 5.2 is the quotient.'],
  '**The quotient, 5.2.** The widths are partial quotients; added together they are the whole answer, since 12 %s 5.2 = 62.4.' % X,
  'Partial quotients add up to the quotient.'),
 (1, 'To find 7.8 %s 26, in which place does the first digit of the quotient go?' % DV,
  ['The tenths, because 7 ones are too few for 26 groups', 'The ones, because 7.8 starts with 7 whole ones',
   'The tens, because the divisor 26 has two digits', 'The hundredths, because 7.8 is much smaller than 26'], 0,
  'Can 7 ones be shared among 26 groups?',
  ['7 ones are too few for 26 groups.', 'Trade them: 78 tenths.', '78 tenths %s 26 = 3 tenths, so 7.8 %s 26 = 0.3.' % (DV, DV)],
  '**The tenths.** 7 ones cannot make 26 groups, so you divide 78 tenths, and the quotient is 0.3.',
  'Dividend smaller than divisor means the quotient starts after the point.'),
 div_q(2, '91.2', 24, [s_right, s_left, s_partial], '91.2 is about 96, and 96 %s 24 = 4' % DV,
       'How many 24s are in 91? Then share the tenths.', 'Keep every partial quotient.'),
 div_q(2, '66.3', 17, [s_right, s_left, s_partial], '66.3 is about 68, and 68 %s 17 = 4' % DV,
       'Start with 3 groups of 17. What is left?', 'Partial quotients: 3 + 0.9.'),
 div_q(2, '42.7', 14, [s_skip0, s_right, s_left], '42.7 is about 42, and 42 %s 14 = 3' % DV,
       '3 groups of 14 is 42. Is 7 tenths enough for 14 groups?', 'Too little in a place? Write 0 there.'),
 div_q(2, '7.8', 26, [s_right, s_left, s_mul], '7.8 is about 7.8, and 26 is about 25; 7.5 %s 25 = 0.3' % DV,
       '78 tenths into 26 groups.', 'Dividend less than divisor: the answer is less than 1.'),
 div_q(2, '218.4', 35, [s_right, s_left, s_partial], '218.4 is about 210, and 210 %s 35 = 6' % DV,
       'How many 35s are in 218? Then divide what is left.', 'Estimate with a multiple of 35.'),
 div_q(2, '56.25', 25, [s_right, s_whole, s_mul], '56.25 is about 50, and 50 %s 25 = 2' % DV,
       'Think of quarters: 25 goes into 56 twice.', 'Two decimal places in, often two places out.'),
 (3, 'A rectangle has an area of 31.2 square meters and a width of 12 meters. How many meters of fence go all the way around it?',
  ['29.2 meters', '2.6 meters', '14.6 meters', '374.4 meters'], 0,
  'Find the missing side first, then add all four sides.',
  ['Length = 31.2 %s 12 = 2.6 meters.' % DV, 'The sides are 12, 2.6, 12 and 2.6.', '12 + 2.6 + 12 + 2.6 = 29.2 meters.'],
  '**29.2 meters.** The length is 31.2 %s 12 = 2.6, and the perimeter is 2 %s (12 + 2.6) = 29.2. 2.6 stops at the length, 14.6 adds only two sides, and 374.4 multiplies the area by 12.' % (DV, X),
  'Area gives the missing side; perimeter walks all four.'),
 (3, 'A pack of 15 boxes of crackers costs $41.25. How much is one box?',
  ['$2.75', '$27.50', '$26.25', '$618.75'], 0,
  'Find 41.25 %s 15.' % DV,
  ['$41.25 is about $45, and $45 %s 15 = $3, so the answer is a bit under $3.' % DV,
   '15 %s 2 = 30, leaving 11.25.' % X, '15 %s 0.75 = 11.25.' % X, 'So $2.75 a box. Check: 2.75 %s 15 = 41.25.' % X],
  '**$2.75.** $2.75 %s 15 = $41.25. $27.50 puts the point one place too far right, $26.25 subtracts 15 instead of dividing, and $618.75 multiplies.' % X,
  'One of many: divide the total by how many.'),
 (3, 'A bike is paid off in 18 equal monthly payments that total $345.60. How much is each payment?',
  ['$19.20', '$192.00', '$1.92', '$327.60'], 0,
  'Estimate with a multiple of 18 first.',
  ['$345.60 is about $360, and $360 %s 18 = $20.' % DV, '18 %s 19 = 342, leaving 3.6.' % X, '3.6 %s 18 = 0.2.' % DV,
   'So each payment is $19.20.'],
  '**$19.20.** It is close to the $20 estimate, and $19.20 %s 18 = $345.60. $192 and $1.92 misplace the point, and $327.60 subtracts 18.' % X,
  'Estimate, then divide, then compare.'),
 (3, 'Gus finds 50.4 %s 14 = 36. Which estimate shows his mistake?' % DV,
  ['50 %s 14 is between 3 and 4, so it is 3.6' % DV, '50 %s 14 = 700, so 36 is far too small' % X,
   '50 + 14 = 64, so 36 is close enough', '5 %s 14 is less than 1, so it is 0.36' % DV], 0,
  'How many 14s fit in 50?',
  ['14 %s 3 = 42 and 14 %s 4 = 56.' % (X, X), 'So 50 %s 14 is between 3 and 4.' % DV, '36 is ten times too big; the quotient is 3.6.'],
  '**The answer is between 3 and 4, so it is 3.6.** His digits were right; the point was left out.',
  'An estimate places the point.'),
 (3, 'Which is equal to 64.6 divided by 19?',
  ['3.4', '34', '0.34', '3.04'], 0,
  '19 is close to 20. How many 20s are in 64.6?',
  ['64.6 is about 60, and 60 %s 20 = 3.' % DV, '19 %s 3 = 57, leaving 7.6.' % X, '7.6 %s 19 = 0.4.' % DV, 'So 64.6 %s 19 = 3.4.' % DV],
  '**3.4.** 3.4 %s 19 = 64.6. 34 and 0.34 misplace the point, and 3.04 writes a zero that does not belong in the tenths.' % X,
  'Multiply back to check.'),
 (3, 'A 12-pack of water costs $5.40 and a 24-pack costs $10.32. Which is the better buy per bottle, and by how much?',
  ['The 24-pack, by $0.02 a bottle', 'The 12-pack, by $0.02 a bottle', 'The 12-pack, by $4.92', 'They cost the same per bottle'], 0,
  'Find the price of one bottle in each pack.',
  ['12-pack: $5.40 %s 12 = $0.45 a bottle.' % DV, '24-pack: $10.32 %s 24 = $0.43 a bottle.' % DV,
   '$0.45 %s $0.43 = $0.02.' % MINUS, 'So the 24-pack is cheaper by 2 cents a bottle.'],
  '**The 24-pack, by $0.02 a bottle.** $0.43 is less than $0.45. $4.92 compares the pack prices, which hold different numbers of bottles.',
  'Compare the price of one, not the price of the pack.'),
]

go(4, 'Divide Decimals by Two-Digit Numbers', [
 ('Same steps, bigger divisor',
  '**Divide a decimal by a two-digit number the way you divide whole numbers, then put the point straight above the dividend\'s.**\n'
  '• 91.2 %s 24 = 3.8.' % DV,
  'Point over point.'),
 ('Estimate first',
  '**Use a multiple of the divisor to estimate: 66.3 %s 17 is about 68 %s 17 = 4.**\n'
  '• The estimate tells you where the point goes.' % (DV, DV),
  'Estimate, then divide.'),
 ('Partial quotients',
  '**Take away as many groups of the divisor as you can, then the decimal groups. Add the parts.**\n'
  '• 62.4 %s 12: 5 groups is 60, then 0.2 groups is 2.4. 5 + 0.2 = 5.2.' % DV,
  'Add every part; drop none.'),
 ('The area model',
  '**The divisor is one side, the dividend is the whole area, and the other side is the quotient.**\n'
  '• Each piece\'s width is a partial quotient.',
  'Area %s side = other side.' % DV),
 ('Starting after the point',
  '**If the dividend is smaller than the divisor, the quotient is less than 1 and starts in the tenths.**\n'
  '• 7.8 %s 26 = 0.3.' % DV,
  'Smaller divided by bigger: less than 1.'),
 ('Zeros in the quotient',
  '**If a place has too little to share, write 0 there and bring down the next digit.**\n'
  '• 42.7 %s 14 = 3.05, not 3.5.' % DV,
  'Too little? Write 0.'),
 ('Check by multiplying',
  '**Multiply the quotient by the divisor to get the dividend back.**\n'
  '• 3.8 %s 24 = 91.2.' % X,
  'Quotient %s divisor = dividend.' % X),
 ('Price of one',
  '**To compare packs of different sizes, divide each price by the number in the pack.**\n'
  '• $5.40 %s 12 = $0.45; $10.32 %s 24 = $0.43.' % (DV, DV),
  'Compare one with one.'),
], L4,
 'Lesson 6-4 practice pages: dividing decimals by two-digit whole numbers with partial quotients and an area model, using estimates to place the decimal point and check, and money, area and perimeter word problems.',
 'This is the full division method for decimals: every later lesson in the unit uses the same steps.',
 [('Divide a decimal by a two-digit whole number', 'source'),
  ('Use an area model and partial quotients to divide', 'source'),
  ('Use an estimate to place the decimal point and check a quotient', 'source'),
  ('Solve money and measurement word problems with decimal division', 'source')],
 'Built from the lesson 6-4 practice pages in her Unit 6 folder, read for what they ask. The numbers are fresh, not the page\'s own. Every wrong option on a worked quotient comes from a named slip: the point one place off, the point left out, multiplying instead of dividing, skipping a zero inside the quotient (42.7 %s 14 as 3.5), or keeping only the whole-number partial quotient and dropping the decimal one (91.2 %s 24 as 3).' % (DV, DV),
 ('Estimate with a multiple of the divisor, divide, place the point above the point, then multiply back to check.', 12),
 graphs={3: {'table': {'title': 'Area model for 62.4 %s 12' % DV,
                       'head': ['', '5', '0.2'],
                       'rows': [['12', '12 %s 5 = 60' % X, '12 %s 0.2 = 2.4' % X]],
                       'rowHead': True, 'hl': [[0, 1], [0, 2]],
                       'note': '60 + 2.4 = 62.4, so the width is 5 + 0.2 = 5.2.'}}})

print('divisions asked:', len(USED), '— none from the practice pages')
