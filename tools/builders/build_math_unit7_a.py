# -*- coding: utf-8 -*-
"""River's Unit 7 — adding and subtracting fractions (enVision grade-5,
Topic 7), lessons 7-1, 7-2, 7-3, 7-5 and 7-6. There is no 7-4 page in her
`Unit 7 - Math` folder, so there is no Lesson 4 here. Lessons 7-7 onward are
built separately (build_math_unit7_b.py) and shelve on the same `Unit 7` book.

Same shape as Unit 6 (build_math_unit6.py): one lesson per unit record,
shelved with `series`, `round:10`, no `order`, no `prep`, and shipped LIVE
(no `status`). quarter 3.

Source: her `7-N_ Student Edition Practice.pdf` pages, read for what they ASK,
never for her answers. Each title is the page's Essential Question shortened
into the skill it names:
  7-1 "How Can You Estimate the Sum of Two Fractions?"
  7-2 "How Can You Find Common Denominators?"
  7-3 "How Can You Add Fractions with Unlike Denominators?"
  7-5 "How Can Adding and Subtracting Fractions Help You Solve Problems?"
  7-6 "What Are Some Ways to Estimate?"  (mixed numbers: round to the nearest
       whole, or to the nearest 1/2)

Nothing is worked by hand. Every value is a fractions.Fraction and asserted.
Every wrong option on a worked "What is a + b?" comes from a named slip
function and is asserted to be a different value from the answer and from the
other wrong options. `sweep()` refuses the pages' own number pairs and their
distinctive single numbers in any stem or option.
"""
import json, io, os, re, sys
from fractions import Fraction as Fr
from itertools import combinations
from math import gcd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import unit_common as U

MINUS = '−'
def lcm(a, b): return a * b // gcd(a, b)

def P(s):
    """'3/4', '2 3/4' or '5' → Fraction."""
    s = str(s).strip(); parts = s.split()
    if len(parts) == 2:
        n, d = parts[1].split('/'); return Fr(int(parts[0])) + Fr(int(n), int(d))
    if '/' in s:
        n, d = s.split('/'); return Fr(int(n), int(d))
    return Fr(int(s))

def raw(s):
    n, d = s.split('/'); return int(n), int(d)

def fs(x):
    """Simplest form as plain text: 3/4, 2 3/4, 5."""
    x = Fr(x); assert x >= 0, x
    if x.denominator == 1: return str(x.numerator)
    w = x.numerator // x.denominator; r = x - w
    return ('%d %d/%d' % (w, r.numerator, r.denominator)) if w else '%d/%d' % (r.numerator, r.denominator)

def distinct(ans, wrong):
    v = [P(ans) if isinstance(ans, str) else Fr(ans)] + [P(w) if isinstance(w, str) else Fr(w) for w in wrong]
    assert len(set(v)) == len(v), (ans, wrong)

# ── The pages' own numbers ─────────────────────────────────────────────────
# Groups of operands printed together on 7-1, 7-2, 7-3, 7-5, 7-6.
BOOK_GROUPS = [
    # 7-1
    ['1/6', '5/12'], ['2/6', '7/12'], ['11/12', '1/6'], ['14/16', '5/8'], ['7/8', '5/12'],
    ['9/10', '5/6'], ['11/18', '2/9'], ['1/16', '2/15'], ['24/25', '1/9'], ['3/36', '1/10'],
    ['37/40', '26/50'], ['27/50', '1/2'], ['3/8', '3/5', '1/2'], ['7/8', '3/4'],
    # 7-2
    ['1/3', '1/4'], ['2/5', '1/3'], ['2/3', '5/6'], ['3/8', '2/3'], ['1/6', '4/3'], ['1/6', '3/4'],
    ['2/5', '1/6'], ['1/3', '4/5'], ['5/8', '3/4'], ['3/10', '8/9'], ['3/7', '1/2'], ['5/12', '3/5'],
    ['7/9', '2/3'], ['3/8', '9/20'], ['3/4', '9/12'], ['2/3', '6/12'], ['2/3', '3/4'], ['11/12', '4/5'],
    # 7-3
    ['1/2', '1/3'], ['1/8', '1/3'], ['5/12', '1/4'], ['1/2', '1/4'], ['1/2', '2/5'], ['1/6', '1/3'],
    ['6/8', '3/4'], ['1/4', '1/10'], ['2/36', '25/36'], ['1/3', '3/8', '1/8', '1/6'],
    ['5/5', '3/2'], ['1/14', '9/14'], ['4/7', '1/14'], ['1/10', '2/5'], ['2/4', '2/3'],
    ['2/7', '6/7'], ['1/10', '47/70'],
    # 7-5
    ['9/10', '2/3', '1/5'], ['13/15', '27/30'], ['9/10', '4/8'], ['1/15', '1/6'], ['7/16', '1/4'],
    ['7/8', '3/6'], ['7/8', '4/8', '2/4'], ['4/50', '3/5'], ['2/3', '7/12'], ['9/10', '2/100'],
    ['4/9', '1/4'], ['17/15', '1/3'], ['15/17', '1/3'], ['7/16', '3/8'], ['2/5', '1/4'], ['1/7', '1/2'],
    ['1/2', '3/16'], ['7/8', '2/3'], ['11/12', '4/6'], ['7/18', '5/9'], ['7/8', '1/12', '1/2'],
    ['11/18', '4/9', '1/6'], ['13/14', '1/2', '2/7'], ['1/6', '7/10'], ['3/4', '1/3', '1/4'],
    ['2/3', '5/6', '1/4'], ['1/4', '1/3', '1/2'], ['1/4', '3/8'], ['1/4', '1/4', '3/8'],
    # 7-6
    ['2 1/4', '1 5/8'], ['2 5/9', '1 1/3'], ['2 4/10', '3 5/8'], ['2 1/8', '5/7'],
    ['12 1/3', '2 1/4'], ['2 2/3', '7/8', '6 7/12'], ['1 10/15', '8/9'], ['10 5/6', '2 3/8'],
    ['12 8/25', '13 5/9'], ['48 1/10', '2 7/9'], ['33 14/15', '23 9/25'],
    ['14 4/9', '25 1/6', '7 11/18'], ['4 5/8', '3 1/4'], ['2 2/9', '9 3/4'], ['13 1/12', '1 9/10'],
]
BENCH = {Fr(0), Fr(1, 2), Fr(1)}
BOOK_PAIRS, BOOK_LITERAL = set(), set()
for g in BOOK_GROUPS:
    for a, b in combinations(g, 2):
        va, vb = P(a), P(b)
        if va == vb: continue
        if va in BENCH or vb in BENCH or va.denominator == 1 or vb.denominator == 1:
            BOOK_LITERAL.add(frozenset((a, b)))
        else:
            BOOK_PAIRS.add(frozenset((va, vb)))
# Distinctive single numbers: the pages' unusual fractions and every mixed number on 7-6.
BOOK_SINGLE = set(P(s) for s in [
    '27/50', '37/40', '13/25', '24/25', '2/15', '1/16', '11/18', '13/15', '1/30', '2/25', '1/50',
    '17/15', '15/17', '7/16', '3/16', '7/18', '13/14', '47/70', '9/14', '1/14', '25/36', '1/18',
    '2 1/4', '1 5/8', '2 7/8', '2 3/4', '1 5/7', '2 3/10', '2 5/9', '1 1/3', '2 2/5', '3 5/8',
    '11 2/3', '11 1/4', '11 2/5', '2 1/8', '12 1/3', '6 7/12', '2 2/3', '1 2/3', '10 5/6', '2 3/8',
    '12 8/25', '13 5/9', '48 1/10', '2 7/9', '33 14/15', '23 9/25', '14 4/9', '25 1/6', '7 11/18',
    '60 3/4', '4 5/8', '3 1/4', '2 2/9', '9 3/4', '13 1/12', '1 9/10'])
FRX = re.compile(r'(?<![\d/])(\d+ \d+/\d+|\d+/\d+)(?![\d/])')

def sweep(text, where):
    vals = [P(m) for m in FRX.findall(text)]
    for v in vals: assert v not in BOOK_SINGLE, ('reuses a page number', fs(v), where)
    for a, b in combinations(set(vals), 2):
        assert frozenset((a, b)) not in BOOK_PAIRS, ('reuses a page pair', fs(a), fs(b), where)
    for pr in BOOK_LITERAL:
        a, b = sorted(pr)
        for x, y in ((a, b), (b, a)):
            for op in (' + ', ' %s ' % MINUS):
                assert (x + op + y) not in text, ('reuses a page expression', x, y, where)

# ── Named slips for a ± b (fractions as written) ───────────────────────────
def _parts(a, b):
    (na, da), (nb, db) = raw(a), raw(b)
    return na, da, nb, db, lcm(da, db)
def s_across(a, b, sg):     na, da, nb, db, L = _parts(a, b); return Fr(na + sg*nb, da + sg*db)
def s_keepfirst(a, b, sg):  na, da, nb, db, L = _parts(a, b); return Fr(na + sg*nb, da)
def s_keeplarger(a, b, sg): na, da, nb, db, L = _parts(a, b); return Fr(na + sg*nb, max(da, db))
def s_denonly(a, b, sg):    na, da, nb, db, L = _parts(a, b); return Fr(na + sg*nb, L)
def s_proddens(a, b, sg):   na, da, nb, db, L = _parts(a, b); return Fr(na + sg*nb, da*db)
def s_onlyone(a, b, sg):
    """Both moved to the common denominator, but one numerator left as it was
    (the last fraction that needed renaming)."""
    na, da, nb, db, L = _parts(a, b)
    if db != L: return Fr(na*(L//da) + sg*nb, L)
    return Fr(na + sg*nb*(L//db), L)
def s_wrongop(a, b, sg):    return P(a) - sg*P(b)
NM = {s_across: 'adding the numerators and adding the denominators',
      s_keepfirst: 'the numerators combined over the first denominator, with nothing renamed',
      s_keeplarger: 'the numerators combined over the larger denominator, with nothing renamed',
      s_denonly: 'the denominators changed but not the numerators',
      s_proddens: 'the numerators combined over the product of the denominators, with nothing renamed',
      s_onlyone: 'one fraction renamed and the other given the new denominator without changing its numerator',
      s_wrongop: 'subtracting instead of adding'}
NM_SUB = dict(NM); NM_SUB[s_across] = 'subtracting the numerators and subtracting the denominators'
NM_SUB[s_wrongop] = 'adding instead of subtracting'

def worked(lv, a, op, b, slips, hint, tip):
    sg = 1 if op == '+' else -1
    na, da, nb, db, L = _parts(a, b)
    ans = P(a) + sg*P(b); assert ans > 0
    vals = [fn(a, b, sg) for fn in slips]
    for v in vals: assert v > 0, (a, b, fn)
    distinct(ans, vals)
    wrong = [fs(v) for v in vals]
    nm = NM if sg == 1 else NM_SUB
    why = '; '.join('%s comes from %s' % (w, nm[fn]) for w, fn in zip(wrong, slips))
    A, B = na*(L//da), nb*(L//db)
    opw = '+' if sg == 1 else MINUS
    ren = []
    for (n, dd, N) in ((na, da, A), (nb, db, B)):
        ren.append('%d/%d already has that denominator' % (n, dd) if dd == L else '%d/%d = %d/%d' % (n, dd, N, L))
    steps = ['Find a common denominator: %d is a multiple of both %d and %d.' % (L, da, db),
             'Rename: %s, and %s.' % (ren[0], ren[1]),
             '%s the numerators: %d %s %d = %d, so the answer is %d/%d.' % (
                 'Add' if sg == 1 else 'Subtract', A, opw, B, A + sg*B, A + sg*B, L)]
    C_ = A + sg*B
    if fs(ans) != '%d/%d' % (C_, L):
        steps.append('Write it in simplest form: %d/%d = %s.' % (C_, L, fs(ans)))
    steps.append('So %s %s %s = %s.' % (a, opw, b, fs(ans)))
    text = 'What is %s %s %s?' % (a, opw, b)
    return (lv, text, [fs(ans)] + wrong, 0, hint, steps,
            '**%s.** Renamed with %d as the denominator, the fractions are %d/%d and %d/%d, and %d %s %d = %d, so the answer is %d/%d%s. The wrong answers come from real slips: %s.' % (
                fs(ans), L, A, L, B, L, A, opw, B, C_, C_, L,
                '' if fs(ans) == '%d/%d' % (C_, L) else ', which is %s' % fs(ans), why),
            tip)

def bm(x):
    """Nearest of 0, 1/2, 1 — and never a tie."""
    x = Fr(x); d = sorted((abs(x - t), t) for t in (Fr(0), Fr(1, 2), Fr(1)))
    assert d[0][0] != d[1][0], ('tie', x); return d[0][1]

def rwhole(m):
    m = P(m); f = m - int(m); assert f != Fr(1, 2), m
    return int(m) + (1 if f > Fr(1, 2) else 0)

def rhalf(m):
    m = P(m); w = int(m); f = m - w
    c = sorted((abs(f - t), t) for t in (Fr(0), Fr(1, 2), Fr(1)))
    assert c[0][0] != c[1][0], ('tie', m); return w + c[0][1]

CLS, APP, SERIES = 'math', 'wayfinder', 'Unit 7'
SRC = 'enVision Topic 7 Student Edition practice pages — adding and subtracting fractions (Drive)'
ALLQ = []

def go(n, title, cards, qs, summary, why, objs, note, nxt, graphs=None):
    C, Q = [], []
    for a in cards: U.card(C, *a)
    for i, g in (graphs or {}).items(): C[i]['graph'] = g
    for a in qs:
        sweep(a[1], 'L%d stem: %s' % (n, a[1]))
        for o in a[2]: sweep(o, 'L%d option: %s' % (n, o))
        assert len(a[2]) == 4 and len(set(a[2])) == 4, a[2]
        assert not re.search(r'\b(the|that) same\b|from before|worksheet', a[1], re.I), a[1]
        assert '!' not in a[1] + a[6] + a[7], a[1]
        U.q(Q, *a)
    ALLQ.extend(Q)
    slug, uid = 'math-u7-l%d' % n, 'unit-m7u%d' % n
    U.build(APP, C, Q, uid, '%s · Lesson %d: %s' % (SERIES, n, title), CLS,
            summary, why, objs, note, nxt, 'content/%s.json' % slug,
            'Lesson 7-%d Student Edition practice pages (Drive)' % n, SRC,
            offset_hours=3, round_=10)
    fp = '%s/content/%s.json' % (U.REPO, slug)
    j = json.load(io.open(fp, encoding='utf-8'))
    rec = j['records'][uid]
    rec['series'] = SERIES
    rec['libv'] = 1
    rec['quarter'] = 3
    rec.pop('status', None)          # ships live: absent = approved
    io.open(fp, 'w', encoding='utf-8').write(json.dumps(j, ensure_ascii=False, indent=1))

NOTE = ('Built from the lesson 7-%d practice pages in the Unit 7 folder, read for what they ask, '
        'not for anything written on them. There is no 7-4 page in the folder, so the shelf skips '
        'Lesson 4. Every number is fresh rather than the page\'s own, and every value was computed '
        'and checked. ')

# ══ Lesson 1 · Estimate sums and differences with benchmarks ══════════════════
# Closest-to questions: exactly one option sits nearest the asked benchmark.
def closest(target, fr):
    hits = [f for f in fr if bm(P(f)) == target]
    assert len(hits) == 1 and hits[0] == fr[0], (target, fr)
    return fr
C1A = closest(Fr(0), ['2/17', '9/17', '16/17', '8/15'])
C1B = closest(Fr(1, 2), ['7/15', '1/13', '12/13', '2/11'])
C1C = closest(Fr(1), ['10/11', '5/11', '1/11', '3/7'])
assert bm(P('6/13')) == Fr(1, 2) and 13 > 2 * 6
assert bm(P('11/12')) == 1 and bm(P('3/7')) == Fr(1, 2)
E5 = bm(P('11/12')) + bm(P('3/7')); assert E5 == Fr(3, 2)
E5w = [Fr(1) + 0, Fr(2), bm(Fr(11 + 3, 12 + 7))]          # 3/7 to 0; both to 1; add across 14/19
distinct(E5, E5w)
E6 = bm(P('14/15')) - bm(P('1/8')); assert E6 == 1
E6w = [Fr(1, 2), Fr(0), Fr(2)]
assert Fr(1, 2) - 0 == E6w[0]              # 14/15 taken as 1/2
assert Fr(1) - 1 == E6w[1]                 # 1/8 rounded up to 1
assert Fr(14 - 1, 15 - 8) == Fr(13, 7) and round(Fr(13, 7)) == E6w[2]   # subtracting across: 13/7, about 2
distinct(E6, E6w)
assert bm(P('5/6')) == 1 and bm(P('1/10')) == 0
assert bm(P('9/10')) == 1 and bm(P('5/11')) == Fr(1, 2)
assert P('8/15') + P('7/12') > 1 and P('8/15') > Fr(1, 2) and P('7/12') > Fr(1, 2)
DANI = ['9/19', '1/9', '2/11', '3/25']
assert all(P(f).denominator > 2 * P(f).numerator for f in DANI)
assert [bm(P(f)) for f in DANI] == [Fr(1, 2), 0, 0, 0]
SUMS = [('7/15', '6/11'), ('1/7', '2/13'), ('9/10', '11/12'), ('1/8', '6/13')]
gap = [abs(P(a) + P(b) - 1) for a, b in SUMS]
assert gap.index(min(gap)) == 0 and gap.count(min(gap)) == 1
assert bm(P('7/15')) + bm(P('6/11')) == 1
assert bm(P('12/13')) - bm(P('1/11')) == 1 and P('12/13') - P('1/11') > Fr(3, 4)
assert bm(P('5/9')) + bm(P('11/12')) == Fr(3, 2) and P('5/9') + P('11/12') - 1 == Fr(17, 36)
assert abs(Fr(17, 36) - Fr(1, 2)) < Fr(1, 10)
assert P('1/8') + P('1/10') < Fr(1, 2) and bm(P('1/8')) == 0 and bm(P('1/10')) == 0

L1 = [
 (1, 'Which fraction is closest to 0?', C1A, 0,
  'Compare each numerator with its denominator.',
  ['A fraction is close to 0 when its numerator is tiny next to its denominator.',
   '2 is much less than half of 17.', '9/17 is about 1/2, 16/17 is about 1, and 8/15 is about 1/2.', 'So 2/17 is closest to 0.'],
  '**2/17.** 2 is tiny next to 17. 9/17 and 8/15 are each about half their denominator, so they sit near 1/2, and 16/17 is nearly a whole.',
  'Tiny top, big bottom: close to 0.'),
 (1, 'Which fraction is closest to 1/2?', C1B, 0,
  'Double each numerator and compare with the denominator.',
  ['Double the numerators: 14, 2, 24 and 4.', '14 is very close to 15, so 7/15 is close to 1/2.',
   '1/13 and 2/11 are close to 0; 12/13 is close to 1.', 'So 7/15 is closest to 1/2.'],
  '**7/15.** Doubling 7 gives 14, almost exactly 15, so 7/15 is just under 1/2. 1/13 and 2/11 are near 0, and 12/13 is near 1.',
  'Double the top. If it is close to the bottom, the fraction is close to 1/2.'),
 (1, 'Which fraction is closest to 1?', C1C, 0,
  'Which numerator is almost as big as its denominator?',
  ['10 is just 1 less than 11.', '5/11 and 3/7 are each about half their denominators.', '1/11 is tiny.', 'So 10/11 is closest to 1.'],
  '**10/11.** It is only 1/11 short of a whole. 5/11 and 3/7 sit near 1/2, and 1/11 sits near 0.',
  'Numerator almost equal to the denominator: close to 1.'),
 (2, 'Which benchmark is 6/13 closest to, and why?',
  ['1/2, because double 6 is 12, which is almost 13', '0, because 13 is more than twice 6',
   '1, because 6 and 13 are both small numbers', '0, because 6 is less than half of 13'], 0,
  'How far is 6/13 from 1/2? How far from 0?',
  ['Half of 13 is 6 1/2.', '6 is only 1/2 less than 6 1/2, so 6/13 is just under 1/2.', '6/13 is a long way from 0.', 'So 6/13 is closest to 1/2.'],
  '**1/2.** 6/13 is a little less than 1/2, but being less than 1/2 is not the same as being close to 0. The distance to 1/2 is tiny; the distance to 0 is almost 1/2.',
  'Less than half does not mean close to 0. Check the distance.'),
 (2, 'Estimate 11/12 + 3/7 using the benchmarks 0, 1/2 and 1.',
  ['About ' + fs(v) for v in [E5] + E5w], 0,
  'Replace each fraction with its nearest benchmark first.',
  ['11/12 is close to 1.', '3/7 is close to 1/2: double 3 is 6, almost 7.', '1 + 1/2 = 1 1/2.', 'So the estimate is 1 1/2.'],
  '**About 1 1/2.** 11/12 is about 1 and 3/7 is about 1/2. 1 comes from rounding 3/7 down to 0; 2 rounds 3/7 all the way up to 1; 1/2 comes from adding the numerators and denominators, which gives 14/19.',
  'Round each fraction, then add the benchmarks.'),
 (2, 'Estimate 14/15 %s 1/8 using the benchmarks 0, 1/2 and 1.' % MINUS,
  ['About ' + fs(v) for v in [E6] + E6w], 0,
  'Which benchmark is each fraction nearest?',
  ['14/15 is close to 1.', '1/8 is close to 0.', '1 %s 0 = 1.' % MINUS, 'So the estimate is 1.'],
  '**About 1.** 14/15 is about 1 and 1/8 is about 0. 1/2 treats 14/15 as 1/2; 0 rounds 1/8 all the way up to 1; 2 comes from subtracting the numerators and denominators, which gives 13/7, about 2.',
  'Round, then subtract.'),
 (2, 'Mara walks 5/6 mile to the library and then 1/10 mile to the bakery. About how far does she walk in all?',
  ['About 1 mile', 'About 1/2 mile', 'About 1 1/2 miles', 'About 2 miles'], 0,
  'Round each distance to 0, 1/2 or 1.',
  ['5/6 is close to 1.', '1/10 is close to 0.', '1 + 0 = 1.', 'So she walks about 1 mile.'],
  '**About 1 mile.** 5/6 is about 1 and 1/10 is about 0. 1 1/2 rounds 1/10 up to 1/2, and 2 rounds both up to 1.',
  '"About" means an estimate is enough.'),
 (2, 'A jug holds 9/10 liter of juice. Teo pours out 5/11 liter. About how much juice is left?',
  ['About 1/2 liter', 'About 1 liter', 'About 0 liters', 'About 1 1/2 liters'], 0,
  'Round each amount, then subtract.',
  ['9/10 is close to 1.', '5/11 is close to 1/2.', '1 %s 1/2 = 1/2.' % MINUS, 'So about 1/2 liter is left.'],
  '**About 1/2 liter.** 9/10 is about 1, and 5/11 is about 1/2. 1 liter treats 5/11 as 0, 0 treats it as 1, and 1 1/2 adds instead of subtracting.',
  '"Left" means subtract.'),
 (3, 'Without finding the exact sum, is 8/15 + 7/12 more or less than 1?',
  ['More than 1, because each fraction is a little more than 1/2', 'Less than 1, because each fraction is close to 1/2',
   'Exactly 1, because each fraction is equal to 1/2', 'Less than 1, because 15 and 12 are large denominators'], 0,
  'Is each fraction a little more or a little less than 1/2?',
  ['Half of 15 is 7 1/2, and 8 is more, so 8/15 is more than 1/2.', 'Half of 12 is 6, and 7 is more, so 7/12 is more than 1/2.',
   'Two numbers that are each more than 1/2 add to more than 1.', 'So the sum is more than 1.'],
  '**More than 1.** Each fraction is a little more than 1/2, so together they pass 1. Being close to 1/2 is not enough to decide; which side of 1/2 they are on decides it.',
  'Ask which side of the benchmark each fraction is on.'),
 (3, 'Dani says any fraction whose denominator is more than twice its numerator can be replaced with 0. Which fraction shows she is wrong?',
  DANI, 0,
  'Each of these has a denominator more than twice its numerator. Which one is still close to 1/2?',
  ['Check each: is the denominator more than twice the numerator? Yes, for all four.', '9/19: double 9 is 18, almost 19, so 9/19 is close to 1/2.',
   '1/9, 2/11 and 3/25 really are close to 0.', 'So 9/19 shows the rule is wrong.'],
  '**9/19.** 19 is more than twice 9, yet 9/19 is only a hair less than 1/2. Less than half is not the same as close to 0.',
  'A rule with "always" needs only one example to break it.'),
 (2, 'Which sum is closest to 1?',
  ['%s + %s' % s for s in SUMS], 0,
  'Estimate each sum with benchmarks.',
  ['7/15 + 6/11 is about 1/2 + 1/2 = 1.', '1/7 + 2/13 is about 0 + 0 = 0.', '9/10 + 11/12 is about 1 + 1 = 2.', '1/8 + 6/13 is about 0 + 1/2 = 1/2.', 'So 7/15 + 6/11 is closest to 1.'],
  '**7/15 + 6/11.** Each is about 1/2, so the sum is about 1. The others come out near 0, 2 and 1/2.',
  'Estimate every choice before you pick.'),
 (3, 'Ken says 12/13 %s 1/11 is about 1/2. Is his estimate reasonable?' % MINUS,
  ['No: 12/13 is close to 1 and 1/11 is close to 0, so the difference is about 1',
   'Yes: both fractions are less than 1, so the difference is about 1/2',
   'Yes: 1/11 is close to 1/2, so taking it away leaves about 1/2',
   'No: the difference is about 0, because both fractions are small'], 0,
  'Round each fraction to a benchmark.',
  ['12/13 is close to 1.', '1/11 is close to 0.', '1 %s 0 = 1.' % MINUS, 'So a fair estimate is 1, not 1/2.'],
  '**No.** 12/13 is almost 1 and 1/11 is almost 0, so the difference is close to 1. (It is a little more than 3/4.)',
  'An estimate is a check, so it has to use the real sizes of the fractions.'),
 (1, 'To estimate 4/5 + 1/9, what do you do first?',
  ['Replace each fraction with the nearest of 0, 1/2 and 1', 'Find a common denominator',
   'Add the numerators and add the denominators', 'Round each denominator to the nearest ten'], 0,
  'An estimate swaps in easy numbers.',
  ['Estimating means using easy numbers.', 'The easy numbers for fractions are 0, 1/2 and 1.', '4/5 is about 1 and 1/9 is about 0, so the estimate is 1.'],
  '**Replace each fraction with the nearest benchmark.** A common denominator is for the exact answer, and adding tops and bottoms is never right.',
  'Benchmarks first, then the easy math.'),
 (3, 'Ari needs 5/9 yard of ribbon for one bow and 11/12 yard for another. She has 1 yard. Does she have enough?',
  ['No, she needs about 1/2 yard more', 'Yes, with about 1/2 yard left over', 'Yes, it is exactly enough', 'No, she needs about 1 1/2 yards more'], 0,
  'Estimate the total she needs, then compare it with 1 yard.',
  ['5/9 is close to 1/2.', '11/12 is close to 1.', 'She needs about 1/2 + 1 = 1 1/2 yards.', '1 1/2 %s 1 = 1/2, so she needs about 1/2 yard more.' % MINUS],
  '**No, she needs about 1/2 yard more.** She needs about 1 1/2 yards and has 1. 1 1/2 yards more is the whole amount she needs, not the amount she is short.',
  'Compare the estimate with what you have.'),
 (3, 'Without finding the exact sum, which is greater: 1/8 + 1/10, or 1/2?',
  ['1/2, because both fractions are close to 0', '1/8 + 1/10, because two fractions are more than one',
   'They are equal, because 8 + 10 = 18 and half of that is 9', '1/8 + 1/10, because 10 is more than 2'], 0,
  'Where does each fraction sit: near 0, 1/2 or 1?',
  ['1/8 is close to 0.', '1/10 is close to 0.', 'Two small fractions make a small sum, about 0.', 'So 1/2 is greater.'],
  '**1/2.** Both fractions are close to 0, so their sum is small. (It is 9/40, less than 1/4.)',
  'Two tiny pieces still make a small amount.'),
]

go(1, 'Estimate Sums and Differences of Fractions', [
 ('Benchmark fractions',
  '**0, 1/2 and 1 are benchmark fractions: easy numbers you swap in to estimate.**\n'
  '• Replace each fraction with the benchmark it is closest to.\n• Then add or subtract the benchmarks in your head.',
  'Zero, half, whole.'),
 ('Close to 0',
  '**A fraction is close to 0 when its numerator is tiny next to its denominator.**\n• 2/19: 2 is much less than half of 19.',
  'Tiny top, big bottom.'),
 ('Close to 1/2',
  '**A fraction is close to 1/2 when its numerator is about half its denominator.**\n• 8/17: half of 17 is 8 1/2, and 8 is close to that.',
  'Top is about half the bottom.'),
 ('Close to 1',
  '**A fraction is close to 1 when its numerator is almost as big as its denominator.**\n• 15/16 is just 1/16 short of 1.',
  'Top almost equals the bottom.'),
 ('Double the numerator',
  '**Double the numerator and compare it with the denominator to find the nearest benchmark.**\n'
  '• Double about equal to the denominator: close to 1/2.\n• Double far below the denominator: close to 0.\n'
  '• Numerator about equal to the denominator: close to 1.',
  'Double the top, look at the bottom.'),
 ('Less than half is not close to 0',
  '**A fraction can be less than 1/2 and still be closest to 1/2.**\n• 9/20 is less than 1/2, but only by 1/20.\n'
  '• A denominator more than twice the numerator does not mean "replace it with 0".',
  'Check the distance, not just the side.'),
 ('Estimate a sum',
  '**Replace each fraction with its nearest benchmark, then add.**\n• 7/8 + 4/9 is about 1 + 1/2 = 1 1/2.',
  'Round, then add.'),
 ('Estimate a difference',
  '**Replace each fraction with its nearest benchmark, then subtract.**\n• 11/13 %s 1/10 is about 1 %s 0 = 1.' % (MINUS, MINUS),
  'Round, then subtract.'),
 ('Is the answer reasonable?',
  '**Compare an exact answer with your estimate. If they are far apart, check the work.**\n'
  '• 1/9 + 6/7 is about 0 + 1 = 1, so an answer near 1/2 is too small.',
  'Estimate, then compare.'),
 ('Estimate or exact?',
  '**Estimate when the question says "about" or only asks whether there is enough.**\n'
  '• Find the exact answer when you need the precise amount.',
  'Read what the question needs.'),
], L1,
 'Lesson 7-1 practice pages: deciding whether a fraction is closest to 0, 1/2 or 1, estimating sums and differences with those benchmarks, checking whether an answer is reasonable, and deciding when an estimate is enough.',
 'Estimating first tells you roughly where the exact answer must land, which catches most adding mistakes before they happen.',
 [('Decide whether a fraction is closest to 0, 1/2 or 1', 'source'),
  ('Estimate a sum or difference of fractions with benchmarks', 'source'),
  ('Use an estimate to judge whether an answer is reasonable', 'source'),
  ('Spot why "less than half" does not always mean "close to 0"', 'source')],
 NOTE % 1 + 'The page asks whether a fraction with a denominator more than twice its numerator can always be replaced with 0; the unit answers that with 9/19-style counterexamples, since being less than 1/2 is not the same as being close to 0.',
 ('Round each fraction to 0, 1/2 or 1, then add or subtract the benchmarks.', 10),
 graphs={0: {'table': {'title': 'Which benchmark?', 'head': ['Fraction', 'Numerator × 2', 'Denominator', 'Closest to'],
                       'rows': [['2/19', '4', '19', '0'], ['8/17', '16', '17', '1/2'], ['15/16', '30', '16', '1']],
                       'rowHead': True, 'hl': [[0, 3], [1, 3], [2, 3]],
                       'note': 'Numerator about equal to the denominator means close to 1.'}}})

# ══ Lesson 2 · Find common denominators ═══════════════════════════════════════
def common(n, a, b): return n % a == 0 and n % b == 0
assert lcm(6, 9) == 18 and [common(x, 6, 9) for x in (18, 15, 9, 24)] == [True, False, False, False]
assert lcm(9, 6) == 18 and common(54, 9, 6) and not common(15, 9, 6) and not common(9, 9, 6)
assert Fr(3, 5) == Fr(12, 20) and Fr(3, 20) != Fr(3, 5) and Fr(18, 20) != Fr(3, 5) and Fr(15, 20) != Fr(3, 5)
assert lcm(7, 3) == 21 and Fr(6, 21) == Fr(2, 7) and Fr(7, 21) == Fr(1, 3)
assert Fr(2, 21) != Fr(2, 7) and Fr(1, 21) != Fr(1, 3) and Fr(2, 10) != Fr(2, 7)
assert all(common(x, 10, 4) for x in (20, 40, 60)) and not common(14, 10, 4) and not common(10, 10, 4) and not common(30, 10, 4) and not common(4, 10, 4)
assert Fr(10, 12) == Fr(5, 6) and Fr(6, 12) != Fr(3, 4) and Fr(9, 12) == Fr(3, 4)
assert lcm(4, 10) == 20 and common(40, 4, 10)
assert Fr(5, 6) * 12 == 10
assert lcm(8, 12) == 24 and 8 * 12 == 96
for n_, d_ in ((6, 9), (10, 15), (14, 21)): assert Fr(n_, d_) == Fr(2, 3)
assert Fr(2 + 6, 3 + 6) == Fr(8, 9) != Fr(2, 3)
assert not common(30, 4, 6) and lcm(4, 6) == 12
assert Fr(4, 9) == Fr(12, 27) and 4 + 18 == 22 and 4 * 9 == 36
assert lcm(5, 15) == 15 and 5 * 15 == 75
assert lcm(lcm(2, 6), 8) == 24 and 2 * 6 * 8 == 96 and 2 + 6 + 8 == 16 and 12 % 8 != 0 and 16 % 6 != 0
# Week bars: what goes in the box must be a whole number of months.

L2 = [
 (1, 'Which number is a common denominator for 5/6 and 1/9?', ['18', '15', '9', '24'], 0,
  'A common denominator is a multiple of BOTH denominators.',
  ['List multiples of 9: 9, 18, 27, …', 'Is 18 a multiple of 6? Yes, 6 × 3 = 18.', '15 is not a multiple of either; 9 is not a multiple of 6; 24 is not a multiple of 9.', 'So 18 is a common denominator.'],
  '**18.** 18 is a multiple of 6 and of 9. 15 is 6 + 9, which is not a multiple of either; 9 works for ninths only; 24 works for sixths only.',
  'Check the number against both denominators.'),
 (1, 'What is the least common denominator of 2/9 and 1/6?', ['18', '54', '15', '9'], 0,
  'List the multiples of 9 until one is also a multiple of 6.',
  ['Multiples of 9: 9, 18, 27, …', '9 is not a multiple of 6.', '18 is: 6 × 3 = 18.', 'So 18 is the least common denominator.'],
  '**18.** It is the first multiple of 9 that 6 also goes into. 54 is the product, which works but is not the least; 15 is the sum; 9 is not a multiple of 6.',
  'The least common denominator is the smallest shared multiple.'),
 (1, 'Rename 3/5 with a denominator of 20.', ['12/20', '3/20', '18/20', '15/20'], 0,
  'What do you multiply 5 by to get 20? Do the same to 3.',
  ['5 × 4 = 20.', 'Multiply the numerator by the same 4: 3 × 4 = 12.', 'So 3/5 = 12/20.'],
  '**12/20.** Multiply top and bottom by 4. 3/20 changes only the bottom; 18/20 adds 15 to both; 15/20 multiplies the top by 5 instead of 4.',
  'Whatever the bottom is multiplied by, the top is multiplied by too.'),
 (2, 'Which pair shows 2/7 and 1/3 renamed with a common denominator?',
  ['6/21 and 7/21', '2/21 and 1/21', '6/21 and 1/21', '2/10 and 1/10'], 0,
  'Find a multiple of 7 and 3, then rename both fractions.',
  ['7 × 3 = 21, a multiple of both.', '2/7: multiply top and bottom by 3 to get 6/21.', '1/3: multiply top and bottom by 7 to get 7/21.', 'So the pair is 6/21 and 7/21.'],
  '**6/21 and 7/21.** Both fractions keep their size. 2/21 and 1/21 change only the denominators; 6/21 and 1/21 forgets to rename 1/3\'s numerator; 2/10 and 1/10 adds the denominators.',
  'Rename both fractions, top and bottom.'),
 (2, 'Which list contains only common denominators for 3/10 and 1/4?',
  ['20, 40 and 60', '14, 20 and 40', '10, 20 and 30', '4, 10 and 40'], 0,
  'Every number in the list must be a multiple of 10 AND of 4.',
  ['Multiples of 10: 10, 20, 30, 40, 50, 60, …', 'Which of those are also multiples of 4? 20, 40, 60.', '14, 10, 30 and 4 each fail for one of the denominators.', 'So the list is 20, 40 and 60.'],
  '**20, 40 and 60.** Each is a multiple of both 10 and 4. 14 is the sum 10 + 4; 10 and 30 are not multiples of 4; 4 is not a multiple of 10.',
  'One number that fails spoils the list.'),
 (3, 'Sam writes 5/6 = 10/12 and 3/4 = 6/12. What went wrong?',
  ['3/4 should be 9/12: 4 × 3 = 12, so 3 × 3 = 9', '5/6 should be 5/12', '12 is not a common denominator for 5/6 and 3/4', 'Nothing: both are correct'], 0,
  'Check each renaming: was the top multiplied by the same number as the bottom?',
  ['5/6: 6 × 2 = 12 and 5 × 2 = 10, so 10/12 is right.', '3/4: 4 × 3 = 12, so the top should be 3 × 3 = 9.', 'Sam wrote 6, which would be 3 × 2.', 'So 3/4 should be 9/12.'],
  '**3/4 should be 9/12.** The denominator was multiplied by 3, so the numerator must be too. 12 is a fine common denominator, and 10/12 is correct.',
  'Same multiplier, top and bottom.'),
 (2, 'One pizza is cut into 4 equal slices and a same-size pizza into 10. What is the fewest number of equal slices each pizza could be cut into so that every slice on both pizzas matches in size?',
  ['20', '40', '14', '10'], 0,
  'Look for the least common multiple of 4 and 10.',
  ['Multiples of 10: 10, 20, …', '10 is not a multiple of 4.', '20 is: 4 × 5 = 20.', 'So 20 slices each.'],
  '**20.** It is the smallest number of slices that both 4 and 10 divide into evenly. 40 also works but is not the fewest; 14 is the sum; 10 cannot be made from fourths.',
  'Fewest means least common multiple.'),
 (2, 'A year has 12 months. How many months are in 5/6 of a year?', ['10', '5', '12', '2'], 0,
  'Rename 5/6 with a denominator of 12.',
  ['6 × 2 = 12.', '5 × 2 = 10.', '5/6 = 10/12.', 'So 5/6 of a year is 10 months.'],
  '**10.** 5/6 = 10/12, and each twelfth of a year is one month. 2 is the size of one sixth, not five of them; 5 reads only the numerator; 12 is the whole year.',
  'Rename to the denominator you can count.'),
 (1, 'Why does multiplying two denominators always give a common denominator?',
  ['The product is a multiple of each denominator', 'The product is always the least common denominator',
   'The product is always smaller than both denominators', 'The product makes the numerators equal'], 0,
  'Is 7 × 4 a multiple of 7? Of 4?',
  ['7 × 4 = 28.', '28 is 7 groups of 4 and also 4 groups of 7.', 'So it is a multiple of both.'],
  '**The product is a multiple of each denominator.** It always works, but it is not always the least: 6 × 9 = 54, and 18 also works.',
  'Product always works; least is smaller sometimes.'),
 (3, 'Is 24 the least common denominator of 3/8 and 5/12?',
  ['Yes: 24 is the first number in both lists of multiples', 'No: the least common denominator is 96, the product',
   'No: 12 works, because 12 is bigger than 8', 'No: 20 works, because 8 + 12 = 20'], 0,
  'List multiples of 12 and check each against 8.',
  ['Multiples of 12: 12, 24, 36, …', '12 is not a multiple of 8.', '24 is: 8 × 3 = 24.', 'So 24 is the least.'],
  '**Yes.** 24 is the first multiple of 12 that 8 divides. 96 works but is larger; 12 is not a multiple of 8; 20 is not a multiple of either.',
  'Walk up the bigger denominator\'s multiples.'),
 (2, 'Which fraction is NOT equivalent to 2/3?', ['8/9', '6/9', '10/15', '14/21'], 0,
  'Check each: was the top multiplied by the same number as the bottom?',
  ['6/9: ×3 top and bottom.', '10/15: ×5 top and bottom.', '14/21: ×7 top and bottom.', '8/9 adds 6 to the top and bottom, which changes the size.', 'So 8/9 is not equivalent.'],
  '**8/9.** Adding the same number to top and bottom changes a fraction\'s size. The other three multiply top and bottom by the same number.',
  'Equivalent means multiplied, never added.'),
 (3, 'Kai says 30 is a common denominator for 1/4 and 1/6 because 30 is a multiple of 6. Is he right?',
  ['No: 30 is not a multiple of 4, so 1/4 cannot be renamed in thirtieths', 'Yes: any multiple of either denominator works for both fractions',
   'Yes: 30 is bigger than both denominators, so both of them fit into it', 'No: the only common denominator for fourths and sixths is 24, their product'], 0,
  'Does 4 go into 30 evenly?',
  ['30 ÷ 6 = 5, so sixths work.', '30 ÷ 4 = 7 with 2 left over, so fourths do not.', '12 is a multiple of both 4 and 6.', 'So Kai is not right.'],
  '**No.** A common denominator has to work for both fractions. 30 fails for 4. 12 works, and so do 24, 36 and more, so 24 is not the only one.',
  'Both denominators must divide it.'),
 (1, 'Which number goes in the box?  4/9 = □/27', ['12', '4', '22', '36'], 0,
  'What do you multiply 9 by to get 27?',
  ['9 × 3 = 27.', 'Multiply the top by 3 too: 4 × 3 = 12.', 'So 4/9 = 12/27.'],
  '**12.** 9 was multiplied by 3, so 4 is too. 4 forgets to change the top; 22 adds 18; 36 multiplies 4 by 9.',
  'Find the multiplier from the denominators.'),
 (2, 'What is the least common denominator of 1/5 and 7/15, and why?',
  ['15, because 15 is already a multiple of 5', '75, because 5 × 15 = 75', '20, because 5 + 15 = 20', '5, because 5 is the smaller denominator'], 0,
  'Is one denominator a multiple of the other?',
  ['5 × 3 = 15.', 'So 15 is already a multiple of 5.', 'Only 1/5 needs renaming: 1/5 = 3/15.', 'So the least common denominator is 15.'],
  '**15.** When one denominator is a multiple of the other, the larger one is the least common denominator. 75 works but is not least; 20 is not a multiple of 15; 15 does not go into 5.',
  'Check whether the bigger denominator already works.'),
 (3, 'What is the least common denominator of 1/2, 5/6 and 3/8?', ['24', '96', '16', '12'], 0,
  'Find the smallest number that 2, 6 and 8 all go into.',
  ['Multiples of 8: 8, 16, 24, …', '8 and 16 are not multiples of 6.', '24 is a multiple of 2, 6 and 8.', 'So the least common denominator is 24.'],
  '**24.** 2, 6 and 8 all go into 24. 96 is the product, which works but is not least; 16 is the sum; 12 does not work for eighths.',
  'With three fractions, check all three denominators.'),
]
assert lcm(5, 15) == 15

go(2, 'Find Common Denominators', [
 ('Common denominator',
  '**A common denominator is a number that is a multiple of both denominators.**\n• 12 is a common denominator for 1/4 and 1/6.',
  'Shared multiple.'),
 ('Equivalent fractions',
  '**Multiply the numerator and the denominator by the same number to rename a fraction without changing its size.**\n• 2/5 = 6/15 (both × 3).',
  'Same multiplier, top and bottom.'),
 ('Multiply the denominators',
  '**Multiplying the two denominators always gives a common denominator.**\n• 2/3 and 1/5: 3 × 5 = 15.',
  'The product always works.'),
 ('One denominator is a multiple of the other',
  '**If one denominator is a multiple of the other, use the bigger one.**\n• 1/3 and 5/9: 9 is a multiple of 3, so use 9.\n• Only 1/3 needs renaming: 1/3 = 3/9.',
  'Check the bigger one first.'),
 ('Least common denominator',
  '**The least common denominator is the smallest number both denominators go into.**\n• List the multiples of the bigger denominator until the other one divides it.\n• 1/6 and 3/10: 10, 20, 30. Use 30, not 60.',
  'Walk up the bigger one\'s multiples.'),
 ('Rename the top too',
  '**When you change the denominator, change the numerator by the same factor.**\n• 3/4 = 9/12, not 3/12.',
  'Top and bottom move together.'),
 ('Adding is not renaming',
  '**Adding the same number to the top and bottom changes the size of a fraction.**\n• 1/2 is not equal to 3/4, even though 2 was added to both.',
  'Multiply, never add.'),
 ('Same size, smaller pieces',
  '**Renaming cuts the same whole into more, smaller pieces; the amount does not change.**\n• A third of a bar is the same as four twelfths of it.',
  'More pieces, same amount.'),
 ('Check a common denominator',
  '**Divide the number by each denominator. If both divide evenly, it works.**\n• 30 ÷ 6 = 5, but 30 ÷ 4 leaves 2, so 30 does not work for 1/4 and 1/6.',
  'Both must divide it evenly.'),
], L2,
 'Lesson 7-2 practice pages: finding a common denominator by multiplying the denominators or by noticing one is a multiple of the other, writing equivalent fractions, finding which numbers can be common denominators, and spotting renaming mistakes.',
 'Fractions can only be added or subtracted once their pieces are the same size, and a common denominator is how you make them the same size.',
 [('Find a common denominator for two or three fractions', 'source'),
  ('Find the least common denominator', 'added'),
  ('Rename fractions as equivalent fractions with a common denominator', 'source'),
  ('Spot and fix a renaming mistake', 'source')],
 NOTE % 2 + 'Wrong options come from named slips: changing only the denominator, adding the same number to top and bottom, using the sum of the denominators, or using a multiple of only one denominator.',
 ('Find a multiple of both denominators, then multiply top and bottom of each fraction by the same number.', 10),
 graphs={4: {'table': {'title': 'Least common denominator of 1/6 and 3/10',
                       'head': ['', '× 1', '× 2', '× 3'],
                       'rows': [['Multiples of 10', '10', '20', '30'], ['Does 6 divide it?', 'no', 'no', 'yes']],
                       'rowHead': True, 'hl': [[0, 3], [1, 3]],
                       'note': '30 is the first multiple of 10 that 6 also goes into.'}}})

# ══ Lesson 3 · Add fractions with unlike denominators ═════════════════════════
A1 = worked(1, '1/5', '+', '3/10', [s_across, s_keepfirst, s_denonly],
            '10 is already a multiple of 5.', 'Rename only the fraction that needs it.')
A2 = worked(1, '2/9', '+', '1/3', [s_across, s_denonly, s_proddens],
            '9 is a multiple of 3, so use ninths.', 'Check whether one denominator already works.')
A3 = worked(2, '1/4', '+', '2/7', [s_across, s_onlyone, s_keepfirst],
            '4 and 7 share no factors, so multiply them.', 'Rename both, top and bottom.')
A4 = worked(2, '3/8', '+', '1/10', [s_across, s_proddens, s_onlyone],
            'Walk up the multiples of 10 until 8 goes in.', 'Least common denominator keeps the numbers small.')
A5 = worked(2, '3/5', '+', '1/4', [s_across, s_keepfirst, s_onlyone],
            '20 is a multiple of both 5 and 4.', 'Least common denominator first, then rename both fractions.')
A6 = worked(2, '5/6', '+', '3/4', [s_across, s_onlyone, s_denonly],
            'Find the least multiple of 6 and 4.', 'Estimate: about 1 + 1 = 2, so the sum should be between 1 and 2.')
# Three addends.
T3 = P('2/3') + P('1/9') + P('1/6'); assert T3 == Fr(17, 18)
T3w = [Fr(2 + 1 + 1, 3 + 9 + 6), Fr(12 + 1 + 1, 18), Fr(2 + 1 + 1, 3 * 9 * 6)]
distinct(T3, T3w)
# Word problems.
ANA = P('3/8') + P('1/5'); assert ANA == Fr(23, 40)
ANAw = [s_across('3/8', '1/5', 1), s_onlyone('3/8', '1/5', 1), s_keeplarger('3/8', '1/5', 1)]
distinct(ANA, ANAw)
BK = P('1/6') + P('3/5'); assert BK == Fr(23, 30)
BKw = [s_across('1/6', '3/5', 1), s_onlyone('1/6', '3/5', 1), s_keepfirst('1/6', '3/5', 1)]
distinct(BK, BKw)
assert P('3/10') + P('1/5') == Fr(5, 10) == Fr(1, 2) and s_across('3/10', '1/5', 1) == Fr(4, 15)
assert Fr(1, 4) + Fr(1, 6) == Fr(10, 24) == Fr(5, 12)
BOX = P('7/10') - P('1/5'); assert BOX == Fr(1, 2) and P('1/5') + BOX == P('7/10')
BOXw = [Fr(7 - 1, 10), Fr(7 - 1, 10 - 5), P('7/10') + P('1/5')]   # 1/5 not renamed; across; added
distinct(BOX, BOXw)
SS = P('1/3') + P('5/12'); assert SS == Fr(3, 4)
SSw = [s_across('1/3', '5/12', 1), Fr(1 + 5, 12), s_keepfirst('1/3', '5/12', 1)]
distinct(SS, SSw)

L3 = [A1, A2, A3, A4, A5, A6,
 (3, 'What is 2/3 + 1/9 + 1/6?', [fs(T3)] + [fs(v) for v in T3w], 0,
  'Find one denominator that 3, 9 and 6 all go into.',
  ['18 is a multiple of 3, 9 and 6.', '2/3 = 12/18, 1/9 = 2/18, 1/6 = 3/18.', '12 + 2 + 3 = 17, so the sum is 17/18.', 'So 2/3 + 1/9 + 1/6 = 17/18.'],
  '**17/18.** All three fractions become eighteenths: 12/18 + 2/18 + 3/18. 2/9 adds all the tops and all the bottoms; 7/9 renames 2/3 but gives 1/9 and 1/6 the new denominator without changing their tops; 2/81 puts the tops over the product of the bottoms.',
  'One denominator for all three.'),
 (1, 'To add 1/4 + 1/6, what must you do first?',
  ['Rename both fractions with a common denominator', 'Add the numerators and add the denominators',
   'Multiply the two fractions', 'Change 1/6 to 1/4 because 4 is smaller'], 0,
  'You can only add pieces of the same size.',
  ['Fourths and sixths are different-size pieces.', 'Rename them as twelfths: 3/12 and 2/12.', 'Then add the numerators.'],
  '**Rename with a common denominator.** Fourths and sixths are different sizes, so they must become the same size, twelfths, before you can count them together.',
  'Same-size pieces first.'),
 (2, 'Ana walks 3/8 mile to the pool and then 1/5 mile to the park. How far does she walk in all?',
  ['%s mile' % fs(ANA)] + ['%s mile' % fs(v) for v in ANAw], 0,
  'Rename both distances with 40 as the denominator.',
  ['40 is a multiple of 8 and 5.', '3/8 = 15/40 and 1/5 = 8/40.', '15 + 8 = 23.', 'So she walks 23/40 mile.'],
  '**23/40 mile.** 15/40 + 8/40 = 23/40. 4/13 adds tops and bottoms; 2/5 renames 3/8 but leaves 1/5\'s top at 1; 1/2 puts 3 + 1 over the larger denominator 8.',
  'Add the parts of a trip to get the total.'),
 (2, 'On a shelf, 1/6 of the books are mysteries and 3/5 are science books. What fraction of the books are mysteries or science books?',
  [fs(BK)] + [fs(v) for v in BKw], 0,
  '"Or" means put the two groups together.',
  ['30 is a multiple of 6 and 5.', '1/6 = 5/30 and 3/5 = 18/30.', '5 + 18 = 23.', 'So 23/30 of the books.'],
  '**23/30.** 5/30 + 18/30 = 23/30. 4/11 adds tops and bottoms; 4/15 renames 1/6 but leaves 3/5\'s top at 3; 2/3 puts 1 + 3 over 6 without renaming.',
  'Rename both, then add.'),
 (3, 'Lee and Ruth both add 3/10 + 1/5. Lee writes 5/10 and Ruth writes 1/2. Who is right?',
  ['Both: 5/10 and 1/2 are equivalent fractions', 'Only Lee, because 10 is the common denominator',
   'Only Ruth, because 5/10 is a different amount', 'Neither: the sum is 4/15'], 0,
  'Find the sum, then check whether the two answers name the same amount.',
  ['1/5 = 2/10.', '3/10 + 2/10 = 5/10.', '5/10 simplifies: divide top and bottom by 5 to get 1/2.', 'So both answers are the same amount.'],
  '**Both.** 5/10 and 1/2 are equivalent: same size, written two ways. 1/2 is in simplest form. 4/15 adds tops and bottoms.',
  'Equivalent answers are both correct; simplest form is just tidier.'),
 (3, 'If you add 1/4 + 1/6 using 24 as the denominator instead of 12, does the sum change?',
  ['No: 10/24 and 5/12 name the same amount', 'Yes: a larger denominator always gives a larger sum',
   'Yes: 24 is not a multiple of 6, so it cannot be used', 'No, but only because 24 is the least common denominator'], 0,
  'Work it both ways and compare.',
  ['With 12: 3/12 + 2/12 = 5/12.', 'With 24: 6/24 + 4/24 = 10/24.', '10/24 simplifies to 5/12.', 'So the sum does not change.'],
  '**No.** Any common denominator gives the same amount; a bigger one just gives bigger numbers to simplify. 24 is a multiple of 6, and the least common denominator is 12, not 24.',
  'Any common denominator works; the least one saves simplifying.'),
 (3, 'Which fraction goes in the box?  1/5 + □ = 7/10', [fs(BOX)] + [fs(v) for v in BOXw], 0,
  'What do you add to 1/5 to reach 7/10? Rename 1/5 in tenths first.',
  ['1/5 = 2/10.', '2/10 + □ = 7/10.', '7 %s 2 = 5, so □ = 5/10.' % MINUS, '5/10 = 1/2.'],
  '**1/2.** 2/10 + 5/10 = 7/10. 3/5 forgets to rename 1/5 and takes away 1/10; 1 1/5 subtracts tops and bottoms; 9/10 adds instead of finding the missing part.',
  'Check by adding it back.'),
 (2, 'Why does the denominator stay 9 when you add 2/9 + 5/9 = 7/9?',
  ['The pieces are all ninths; adding counts how many ninths there are', 'Denominators are always copied from the first fraction',
   'The denominators should be added, so 7/9 is wrong', 'Denominators are only changed when you subtract'], 0,
  'What does the denominator tell you about the pieces?',
  ['The denominator names the size of the pieces: ninths.', '2 ninths and 5 ninths make 7 ninths.', 'The pieces do not change size, so the denominator stays 9.'],
  '**The pieces are all ninths.** Adding counts pieces of one size, so only the count, the numerator, changes. Adding the denominators would give 7/18, which is smaller than 5/9 alone.',
  'The denominator is the name of the piece.'),
 (3, 'Maya spends 1/3 of a day at school and 5/12 of the day sleeping. What fraction of the day is that in all?',
  [fs(SS)] + [fs(v) for v in SSw], 0,
  '12 is already a multiple of 3.',
  ['1/3 = 4/12.', '4/12 + 5/12 = 9/12.', '9/12 = 3/4 in simplest form.', 'So it is 3/4 of the day.'],
  '**3/4.** 4/12 + 5/12 = 9/12 = 3/4. 2/5 adds tops and bottoms; 1/2 writes 1/3 as 1/12 by changing only the denominator; 2 puts 1 + 5 over 3.',
  'Simplify at the end.'),
]

go(3, 'Add Fractions with Unlike Denominators', [
 ('Unlike denominators',
  '**Fractions with different denominators have different-size pieces, so rename them before adding.**\n• 1/3 + 1/4: thirds and fourths, then twelfths.',
  'Same-size pieces first.'),
 ('Step 1: common denominator',
  '**Find a multiple of both denominators, the least one if you can.**\n• 1/4 and 1/6: 12.',
  'Least keeps numbers small.'),
 ('Step 2: rename',
  '**Rename each fraction with the common denominator, multiplying top and bottom by the same number.**\n• 1/4 = 3/12, 1/6 = 2/12.',
  'Top and bottom together.'),
 ('Step 3: add the numerators',
  '**Add the numerators and keep the common denominator.**\n• 3/12 + 2/12 = 5/12.',
  'Count pieces, keep the size.'),
 ('Step 4: simplest form',
  '**Divide the top and bottom by a common factor until none is left.**\n• 6/8 = 3/4.\n• A sum bigger than 1 is written as a mixed number: 13/10 = 1 3/10.',
  'Tidy the answer.'),
 ('Never add the denominators',
  '**Adding the denominators is always wrong.**\n• 1/2 + 1/3 is not 2/5: 2/5 is less than 1/2 alone.',
  'The sum must be bigger than each part.'),
 ('Equivalent answers',
  '**Different-looking answers can name the same amount.**\n• 9/12 and 3/4 are both right; 3/4 is in simplest form.',
  'Same amount, two names.'),
 ('More than two fractions',
  '**For three fractions, find one denominator all three go into.**\n• 1/2 + 1/3 + 1/6: sixths, 3/6 + 2/6 + 1/6 = 1.',
  'One denominator for all.'),
 ('Check with an estimate',
  '**Estimate with 0, 1/2 and 1 to see whether a sum makes sense.**\n• 5/6 + 3/4 is about 1 + 1 = 2, so 1 7/12 is reasonable.',
  'Estimate, then compare.'),
], L3,
 'Lesson 7-3 practice pages: adding two or three fractions with unlike denominators by renaming them with a common denominator, writing sums in simplest form, recognizing equivalent answers, and finding a missing addend.',
 'Adding unlike fractions shows up in every recipe, measurement and trip, and it is the base for subtracting and for mixed numbers later in the unit.',
 [('Add fractions with unlike denominators', 'source'),
  ('Add three fractions using one common denominator', 'source'),
  ('Write a sum in simplest form and recognize equivalent answers', 'source'),
  ('Find a missing fraction in an addition equation', 'source')],
 NOTE % 3 + 'Wrong options come from named slips: adding numerators and denominators, combining numerators over one original denominator, or giving a fraction the new denominator without changing its numerator.',
 ('Find a common denominator, rename both fractions, add the numerators, and simplify.', 12),
 graphs={2: {'table': {'title': 'Renaming 1/4 + 1/6 in twelfths', 'head': ['Fraction', 'Multiply by', 'Twelfths'],
                       'rows': [['1/4', '3/3', '3/12'], ['1/6', '2/2', '2/12'], ['Sum', '', '5/12']],
                       'rowHead': True, 'hl': [[2, 2]], 'note': '3/12 + 2/12 = 5/12.'}}})

# ══ Lesson 5 · Add and subtract fractions to solve problems ═══════════════════
S1 = worked(2, '5/6', '−', '1/10', [s_keepfirst, s_onlyone, s_wrongop],
            'Rename both in thirtieths.', 'Check by adding the answer back to the part you took away.')
S2 = worked(2, '7/10', '−', '1/3', [s_onlyone, s_keepfirst, s_wrongop],
            '10 and 3 share no factors, so use 30.', 'Rename both, top and bottom.')
S3 = worked(1, '4/5', '−', '3/10', [s_keepfirst, s_denonly, s_wrongop],
            '10 is a multiple of 5.', 'Only rename the fraction that needs it.')
S4 = worked(1, '2/3', '−', '1/6', [s_keepfirst, s_denonly, s_wrongop],
            '6 is a multiple of 3.', 'Simplify at the end.')
PAR = P('5/6') - (P('1/5') + P('1/10')); assert PAR == Fr(8, 15)
PARw = [P('5/6') - P('1/5') + P('1/10'), P('5/6') - P('1/5'), P('5/6') - Fr(1 + 1, 5 + 10)]
distinct(PAR, PARw)
TRI = P('1/2') + P('1/5') + P('1/10'); assert TRI == Fr(4, 5)
TRIw = [Fr(3, 17), Fr(3, 100), Fr(5 + 1 + 1, 10)]
distinct(TRI, TRIw)
IVY = P('5/6') - P('1/8') - P('1/2'); assert IVY == Fr(5, 24)
IVYw = [P('5/6') - P('1/2'), P('1/8') + P('1/2'), P('5/6') + P('1/8') + P('1/2')]
distinct(IVY, IVYw)
FL = P('7/10') - P('1/4'); assert FL == Fr(9, 20)
FLw = [P('7/10') + P('1/4'), s_keepfirst('7/10', '1/4', -1), s_onlyone('7/10', '1/4', -1)]
distinct(FL, FLw)
MS = 1 - (P('1/6') + P('3/10')); assert MS == Fr(8, 15)
MSw = [P('1/6') + P('3/10'), 1 - s_across('1/6', '3/10', 1), 1 + P('1/6') + P('3/10')]
distinct(MS, MSw)
OM = P('3/5') + P('1/6') + P('1/4'); assert OM == Fr(61, 60) and OM - 1 == Fr(1, 60)
assert Fr(3 + 1 + 1, 5 + 6 + 4) == Fr(1, 3)
DIF = [('5/6', '7/12'), ('5/7', '1/2'), ('2/3', '1/6'), ('4/5', '1/2')]
assert [P(a) - P(b) == Fr(1, 4) for a, b in DIF] == [True, False, False, False]
LU = P('11/12') - P('3/8'); assert LU == Fr(13, 24) and s_across('11/12', '3/8', -1) == 2
assert bm(P('11/12')) == 1 and bm(P('3/8')) == Fr(1, 2)
assert Fr(11, 24) + Fr(1, 6) == Fr(5, 8) and P('5/8') - P('1/6') == Fr(11, 24)
assert lcm(9, 6) == 18
RB = 1 - P('7/10'); assert RB == Fr(3, 10)
RBw = [1 + P('7/10'), P('7/10'), Fr(7 - 1, 10 - 1)]
distinct(RB, RBw)

L5 = [S1, S2, S3, S4,
 (3, 'What is 5/6 %s (1/5 + 1/10)?' % MINUS, [fs(PAR)] + [fs(v) for v in PARw], 0,
  'Work inside the parentheses first.',
  ['1/5 + 1/10 = 2/10 + 1/10 = 3/10.', '30 is a multiple of 6 and 10.', '5/6 = 25/30 and 3/10 = 9/30.', '25 %s 9 = 16, and 16/30 = 8/15.' % MINUS],
  '**8/15.** The parentheses say add 1/5 and 1/10 first, then take that from 5/6. 11/15 ignores the parentheses and adds 1/10 back; 19/30 takes away only 1/5; 7/10 adds 1/5 + 1/10 as 2/15 by adding tops and bottoms.',
  'Parentheses first.'),
 (2, 'What is 1/2 + 1/5 + 1/10?', [fs(TRI)] + [fs(v) for v in TRIw], 0,
  'All three denominators go into 10.',
  ['1/2 = 5/10 and 1/5 = 2/10.', '5/10 + 2/10 + 1/10 = 8/10.', '8/10 = 4/5.', 'So 1/2 + 1/5 + 1/10 = 4/5.'],
  '**4/5.** 5/10 + 2/10 + 1/10 = 8/10 = 4/5. 3/17 adds all the tops and bottoms; 3/100 puts the tops over the product of the bottoms; 7/10 renames 1/2 but gives 1/5 the new denominator without changing its top.',
  'One denominator for all three.'),
 (2, 'Ivy has 5/6 gallon of paint. She uses 1/8 gallon on a door and 1/2 gallon on a fence. How much paint is left?',
  ['%s gallon' % fs(v) for v in [IVY] + IVYw], 0,
  'Two steps: add what she used, then subtract it from what she had.',
  ['She used 1/8 + 1/2 = 1/8 + 4/8 = 5/8 gallon.', '24 is a multiple of 6 and 8.', '5/6 = 20/24 and 5/8 = 15/24.', '20 %s 15 = 5, so 5/24 gallon is left.' % MINUS],
  '**5/24 gallon.** She used 5/8 gallon and had 5/6. 1/3 subtracts only the fence; 5/8 is the amount used, not left; 1 11/24 adds everything.',
  'Used is added; left is subtracted.'),
 (2, 'A recipe uses 7/10 cup of flour and 1/4 cup of sugar. How much more flour than sugar does it use?',
  ['%s cup' % fs(v) for v in [FL] + FLw], 0,
  '"How much more" means subtract.',
  ['20 is a multiple of 10 and 4.', '7/10 = 14/20 and 1/4 = 5/20.', '14 %s 5 = 9.' % MINUS, 'So it uses 9/20 cup more flour.'],
  '**9/20 cup.** 14/20 %s 5/20 = 9/20. 19/20 adds instead of comparing; 3/5 subtracts the tops over 10 without renaming; 13/20 renames 7/10 but leaves 1/4\'s top at 1.' % MINUS,
  'Comparing two amounts is subtraction.'),
 (3, 'Which fraction goes in the box?  1 %s □ = 1/6 + 3/10' % MINUS, [fs(v) for v in [MS] + MSw], 0,
  'Find the right side first, then ask what to take from 1 to get it.',
  ['1/6 + 3/10 = 5/30 + 9/30 = 14/30 = 7/15.', '1 = 15/15.', '15/15 %s 7/15 = 8/15.' % MINUS, 'So □ = 8/15.'],
  '**8/15.** 1 %s 8/15 = 7/15, which matches 1/6 + 3/10. 7/15 stops at the sum; 3/4 adds 1/6 + 3/10 as 4/16 by adding tops and bottoms; 1 7/15 adds the sum to 1.' % MINUS,
  'Write 1 as a fraction with the common denominator.'),
 (3, 'Omar practices piano for 3/5 hour on Monday, 1/6 hour on Tuesday and 1/4 hour on Wednesday. Did he practice more or less than 1 hour in all?',
  ['More than 1 hour, by 1/60 hour', 'Less than 1 hour, by 1/60 hour', 'Exactly 1 hour', 'Less than 1 hour: about 1/3 hour in all'], 0,
  'Use 60 as the common denominator.',
  ['3/5 = 36/60, 1/6 = 10/60, 1/4 = 15/60.', '36 + 10 + 15 = 61.', '61/60 is 1/60 more than 60/60.', 'So he practiced 1/60 hour more than 1 hour.'],
  '**More than 1 hour, by 1/60 hour.** The total is 61/60 hour, just over 1. About 1/3 hour comes from adding tops and bottoms, 5/15.',
  'Compare the sum with 1 written as 60/60.'),
 (3, 'Which pair of fractions has a difference of 1/4?', ['%s and %s' % p for p in DIF], 0,
  'Subtract each pair.',
  ['5/6 %s 7/12 = 10/12 %s 7/12 = 3/12 = 1/4.' % (MINUS, MINUS), '5/7 %s 1/2 = 3/14.' % MINUS, '2/3 %s 1/6 = 1/2.' % MINUS, '4/5 %s 1/2 = 3/10.' % MINUS, 'So 5/6 and 7/12.'],
  '**5/6 and 7/12.** 10/12 %s 7/12 = 3/12 = 1/4. The other differences are 3/14, 1/2 and 3/10.' % MINUS,
  'Test every choice.'),
 (2, 'Lu writes 11/12 %s 3/8 = 8/4 = 2. Which estimate shows the answer cannot be right?' % MINUS,
  ['11/12 is about 1 and 3/8 is about 1/2, so the difference is about 1/2',
   '11/12 is about 1 and 3/8 is about 0, so the difference is about 1',
   '11 %s 3 = 8 and 12 %s 8 = 4, so 2 is about right' % (MINUS, MINUS),
   'Both fractions are close to 1, so the difference is about 0'], 0,
  'Round each fraction to 0, 1/2 or 1.',
  ['11/12 is close to 1.', '3/8 is closer to 1/2 than to 0: double 3 is 6, near 8.', 'So the difference is about 1/2.', 'A difference of two fractions less than 1 cannot be 2. (It is 13/24.)'],
  '**About 1/2.** 11/12 is about 1 and 3/8 is about 1/2. Lu subtracted the tops and the bottoms. Rounding 3/8 to 0 is the wrong way, since 3/8 is closer to 1/2.',
  'Estimate first and you catch impossible answers.'),
 (2, 'Which addition checks that 5/8 %s 1/6 = 11/24?' % MINUS,
  ['11/24 + 1/6 = 5/8', '11/24 + 5/8 = 1/6', '5/8 + 1/6 = 11/24', '11/24 %s 1/6 = 5/8' % MINUS], 0,
  'Add the answer to the part that was taken away.',
  ['Subtraction undoes addition.', 'If 5/8 %s 1/6 = 11/24, then 11/24 + 1/6 should give back 5/8.' % MINUS, '11/24 + 4/24 = 15/24 = 5/8, so it checks.'],
  '**11/24 + 1/6 = 5/8.** The difference plus the part taken away gives back the whole. The other equations mix up which number is the whole.',
  'Difference + part taken away = starting amount.'),
 (1, 'What is the least common denominator for 7/9 and 1/6?', ['18', '54', '15', '9'], 0,
  'Walk up the multiples of 9.',
  ['Multiples of 9: 9, 18, …', '9 is not a multiple of 6.', '18 is.', 'So 18.'],
  '**18.** It is the first multiple of 9 that 6 goes into. 54 is the product, which works but is not least; 15 is the sum; 9 does not work for sixths.',
  'Least common denominator, then subtract.'),
 (1, 'A ribbon is 1 yard long. Jen cuts off 7/10 yard. How much is left?',
  ['%s yard' % fs(RB), '%s yards' % fs(RBw[0]), '%s yard' % fs(RBw[1]), '%s yard' % fs(RBw[2])], 0,
  'Write 1 as tenths.',
  ['1 = 10/10.', '10/10 %s 7/10 = 3/10.' % MINUS, 'So 3/10 yard is left.'],
  '**3/10 yard.** 1 whole is 10/10. 1 7/10 adds; 7/10 is the piece cut off; 2/3 takes 1 away from both the top and the bottom of 7/10.',
  'Write 1 with the denominator you need.'),
]

go(5, 'Add and Subtract Fractions to Solve Problems', [
 ('Subtract unlike fractions',
  '**Rename both fractions with a common denominator, then subtract the numerators.**\n• 5/6 %s 1/10 = 25/30 %s 3/30 = 22/30 = 11/15.' % (MINUS, MINUS),
  'Same steps as adding.'),
 ('Two-step problems',
  '**When a problem uses several amounts from one whole, add what was used, then subtract it from the whole.**\n'
  '• Had 7/8, used 1/4 and 1/8: used 3/8, so 4/8 = 1/2 is left.',
  'Used: add. Left: subtract.'),
 ('Parentheses first',
  '**Do the work inside parentheses before anything else.**\n• 3/4 %s (1/8 + 1/8) = 3/4 %s 1/4 = 1/2.' % (MINUS, MINUS),
  'Inside first.'),
 ('One denominator for all',
  '**With three fractions, find one common denominator for all three.**\n• 1/2, 1/3 and 1/6: sixths.',
  'All three must divide it.'),
 ('"How much more" means subtract',
  '**To compare two amounts, subtract the smaller from the larger.**\n• 3/4 cup is 1/4 cup more than 1/2 cup.',
  'Compare by subtracting.'),
 ('Write 1 as a fraction',
  '**To subtract from 1, write 1 with the denominator you need.**\n• 1 = 8/8, so 1 %s 3/8 = 5/8.' % MINUS,
  'A whole is d/d.'),
 ('Missing number',
  '**Find a missing part by subtracting the known part from the total.**\n• □ + 1/3 = 5/6: 5/6 %s 2/6 = 3/6 = 1/2.' % MINUS,
  'Total minus part.'),
 ('Estimate to check',
  '**Round each fraction to 0, 1/2 or 1 to see whether an answer makes sense.**\n• 7/8 %s 1/10 is about 1, so 3/2 or 0 would be wrong.' % MINUS,
  'Estimate first.'),
 ('Check subtraction by adding',
  '**Add the difference to the part you took away; you should get back where you started.**\n• 11/15 + 1/10 = 22/30 + 3/30 = 25/30 = 5/6.',
  'Undo it to check it.'),
], L5,
 'Lesson 7-5 practice pages: adding and subtracting fractions with unlike denominators, working with parentheses, solving multi-step word problems, finding missing fractions, and using estimates to check answers.',
 'Real problems rarely use one step: you often add what was used and subtract it from what you had, and an estimate tells you whether the answer is believable.',
 [('Subtract fractions with unlike denominators', 'source'),
  ('Solve multi-step problems by adding and subtracting fractions', 'source'),
  ('Evaluate expressions with parentheses', 'source'),
  ('Use an estimate to check whether an answer is reasonable', 'source')],
 NOTE % 5 + 'Since 7-4 (subtracting fractions with unlike denominators) is missing, the cards here teach the subtraction steps directly.',
 ('Rename with a common denominator, add or subtract, simplify, then check with an estimate.', 12),
 graphs={1: {'table': {'title': 'Two steps: had 7/8, used 1/4 and 1/8', 'head': ['Step', 'Work', 'Result'],
                       'rows': [['Add what was used', '2/8 + 1/8', '3/8'], ['Subtract from what you had', '7/8 %s 3/8' % MINUS, '4/8 = 1/2']],
                       'rowHead': True, 'hl': [[1, 2]], 'note': '1/2 is left.'}}})

# ══ Lesson 6 · Estimate sums and differences of mixed numbers ═════════════════
assert rwhole('4 5/9') == 5 and rhalf('4 5/9') == Fr(9, 2)
assert rwhole('7 3/10') == 7 and rhalf('7 3/10') == Fr(15, 2)
assert rhalf('5 3/7') == Fr(11, 2) and rwhole('5 3/7') == 5
E4 = rwhole('3 7/8') + rwhole('2 1/6'); assert E4 == 6
assert rhalf('2 1/6') == 2
E4w = [Fr(3 + 2), Fr(4 + 3), 4 + Fr(5, 2)]   # whole parts only; both up; 2 1/6 treated as 2 1/2
distinct(E4, E4w)
E5m = rwhole('9 2/9') - rwhole('4 5/6'); assert E5m == 4
E5mw = [Fr(9 - 4), Fr(10 - 4), Fr(9 + 5)]
distinct(E5m, E5mw)
DOG = rwhole('23 5/8') - rwhole('9 1/5'); assert DOG == 15
DOGw = [23 - 9, 24 + 9, 23 - 10]   # dog rounded down; added; both the wrong way
distinct(DOG, DOGw)
TR = rwhole('2 4/5') + rwhole('4 1/3'); assert TR == 7
TRw = [2 + 4, 3 + 5, rwhole('4 1/3') - rwhole('2 4/5')]   # whole parts only; both up; subtracted
distinct(TR, TRw)
THR = rwhole('1 5/6') + rwhole('3 1/12') + rwhole('6 4/7'); assert THR == 12
THRw = [1 + 3 + 6, 2 + 4 + 7, 2 + 3 + 6]
distinct(THR, THRw)
HV = rhalf('3 1/10') + rhalf('1 9/20'); assert HV == Fr(9, 2)
HVw = [Fr(rwhole('3 1/10') + rwhole('1 9/20')), Fr(7, 2) + Fr(3, 2), Fr(7, 2) + 2]   # nearest whole; each up to the next half; 3 1/10 up to 3 1/2 and 1 9/20 up to 2
assert HVw[0] == 4
distinct(HV, HVw)
assert abs(P('3 1/10') + P('1 9/20') - HV) < abs(P('3 1/10') + P('1 9/20') - HVw[0])
ZOE = P('8 1/6') - P('2 6/7'); assert ZOE == P('5 13/42')
assert rwhole('8 1/6') - rwhole('2 6/7') == 5 and abs(P('6 13/42') - 5) > 1
BEN = P('4 3/5') + P('2 5/8'); assert BEN < 5 + 3
PAM = P('3 7/8') + P('5 4/9'); assert rwhole('3 7/8') + rwhole('5 4/9') == 9 and PAM < 10
ARI = rwhole('3 1/8') + rwhole('6 5/7'); assert ARI == 10
ARIw = [3 + 6, 4 + 7, 7 - 3]
distinct(ARI, ARIw)
WHOLE = 'by rounding each to the nearest whole number'

L6 = [
 (1, 'What is 4 5/9 rounded to the nearest whole number?', ['5', '4', '9', '4 1/2'], 0,
  'Is 5/9 more or less than 1/2?',
  ['Half of 9 is 4 1/2.', '5 is more than 4 1/2, so 5/9 is more than 1/2.', 'More than 1/2 rounds up.', 'So 4 5/9 rounds to 5.'],
  '**5.** 5/9 is more than 1/2, so 4 5/9 is closer to 5. 4 rounds the wrong way; 9 reads the denominator; 4 1/2 is the nearest half, not the nearest whole.',
  'Fraction part more than 1/2: round up.'),
 (1, 'What is 7 3/10 rounded to the nearest whole number?', ['7', '8', '10', '7 1/2'], 0,
  'Is 3/10 more or less than 1/2?',
  ['Half of 10 is 5.', '3 is less than 5, so 3/10 is less than 1/2.', 'Less than 1/2 rounds down.', 'So 7 3/10 rounds to 7.'],
  '**7.** 3/10 is less than 1/2, so 7 3/10 is closer to 7. 8 rounds the wrong way; 10 reads the denominator; 7 1/2 is the nearest half, not the nearest whole.',
  'Fraction part less than 1/2: round down.'),
 (1, 'What is 5 3/7 rounded to the nearest half?', ['5 1/2', '5', '6', '4 1/2'], 0,
  'Is 3/7 closest to 0, 1/2 or 1?',
  ['Double 3 is 6, almost 7, so 3/7 is close to 1/2.', '3/7 is much closer to 1/2 than to 0 or 1.', 'So 5 3/7 is about 5 1/2.'],
  '**5 1/2.** 3/7 is just under 1/2. 5 is the nearest whole, not the nearest half; 6 rounds up a whole; 4 1/2 goes the wrong way.',
  'Nearest half: 0, 1/2 or 1 for the fraction part.'),
 (2, 'Estimate 3 7/8 + 2 1/6 %s.' % WHOLE, [fs(v) for v in [E4] + E4w], 0,
  'Round each mixed number first.',
  ['3 7/8 rounds to 4.', '2 1/6 rounds to 2.', '4 + 2 = 6.', 'So the estimate is 6.'],
  '**6.** 3 7/8 is about 4 and 2 1/6 is about 2. 5 keeps only the whole numbers; 7 rounds both up; 6 1/2 treats 2 1/6 as 2 1/2.',
  'Round, then add.'),
 (2, 'Estimate 9 2/9 %s 4 5/6 %s.' % (MINUS, WHOLE), [fs(v) for v in [E5m] + E5mw], 0,
  'Round each mixed number first.',
  ['9 2/9 rounds to 9.', '4 5/6 rounds to 5.', '9 %s 5 = 4.' % MINUS, 'So the estimate is 4.'],
  '**4.** 9 2/9 is about 9 and 4 5/6 is about 5. 5 rounds 4 5/6 down; 6 rounds both the wrong way; 14 adds instead of subtracting.',
  'Round, then subtract.'),
 (2, 'Rosa\'s dog is 23 5/8 inches tall and her cat is 9 1/5 inches tall. About how much taller is the dog?',
  ['About %d inches' % v for v in [DOG] + DOGw], 0,
  '"How much taller" means subtract. Round first.',
  ['23 5/8 rounds to 24.', '9 1/5 rounds to 9.', '24 %s 9 = 15.' % MINUS, 'So about 15 inches taller.'],
  '**About 15 inches.** 24 %s 9 = 15. 14 rounds 23 5/8 down; 33 adds the heights; 13 rounds both the wrong way, 23 %s 10.' % (MINUS, MINUS),
  'Comparing heights is subtraction.'),
 (2, 'A park has two trails, one 2 4/5 miles long and one 4 1/3 miles long. About how far is it to walk both?',
  ['About %d miles' % v for v in [TR] + TRw], 0,
  'Round each length to the nearest whole mile.',
  ['2 4/5 rounds to 3.', '4 1/3 rounds to 4.', '3 + 4 = 7.', 'So about 7 miles.'],
  '**About 7 miles.** 3 + 4 = 7. 6 keeps only the whole numbers; 8 rounds both up; 1 subtracts instead of adding.',
  'Round each, then add.'),
 (3, 'Estimate 1 5/6 + 3 1/12 + 6 4/7 %s.' % WHOLE, [fs(v) for v in [THR] + THRw], 0,
  'Round all three mixed numbers.',
  ['1 5/6 rounds to 2.', '3 1/12 rounds to 3.', '6 4/7 rounds to 7.', '2 + 3 + 7 = 12.'],
  '**12.** 2 + 3 + 7 = 12. 10 keeps only the whole numbers; 13 rounds all three up; 11 rounds 6 4/7 down, but 4/7 is more than 1/2.',
  'Check each fraction part against 1/2.'),
 (2, 'Estimate 3 1/10 + 1 9/20 by rounding each to the nearest half.', [fs(v) for v in [HV] + HVw], 0,
  'Replace each fraction part with 0, 1/2 or 1.',
  ['1/10 is closest to 0, so 3 1/10 is about 3.', '9/20 is closest to 1/2, so 1 9/20 is about 1 1/2.', '3 + 1 1/2 = 4 1/2.', 'So the estimate is 4 1/2.'],
  '**4 1/2.** Rounding to halves keeps 1 9/20 at 1 1/2, which is closer to the truth (the exact sum is 4 11/20). 4 rounds to whole numbers; 5 pushes each up to the next half, 3 1/2 + 1 1/2; 5 1/2 pushes 3 1/10 up to 3 1/2 and 1 9/20 up to 2.',
  'Halves give a closer estimate when a fraction part is near 1/2.'),
 (2, 'When does rounding to the nearest half give a better estimate than rounding to the nearest whole number?',
  ['When the fraction parts are close to 1/2', 'When the fraction parts are close to 0',
   'When the whole-number parts are large', 'Never: whole numbers always give the closer estimate'], 0,
  'What happens to 6 9/20 when you round it each way?',
  ['6 9/20 to the nearest whole is 6, which is off by almost 1/2.', 'To the nearest half it is 6 1/2, which is off by only 1/20.', 'Halves help most when the fraction part sits near 1/2.'],
  '**When the fraction parts are close to 1/2.** Rounding a number like 6 9/20 to a whole throws away almost half; rounding to a half keeps it. When the fraction part is near 0 or 1, both ways give the same estimate.',
  'Pick the rounding that keeps the most information.'),
 (3, 'Zoe works out 8 1/6 %s 2 6/7 = 6 13/42. Is her answer reasonable?' % MINUS,
  ['No: 8 %s 3 = 5, and 6 13/42 is more than 1 away from that' % MINUS, 'Yes: 8 %s 2 = 6, so 6 13/42 is about right' % MINUS,
   'Yes: the answer is between 6 and 7, like the whole numbers', 'No: the answer should be about 11, since 8 + 3 = 11'], 0,
  'Round each mixed number to the nearest whole, then subtract.',
  ['8 1/6 rounds to 8.', '2 6/7 rounds to 3.', '8 %s 3 = 5.' % MINUS, '6 13/42 is more than 1 away from 5, so it is not reasonable. (The exact answer is 5 13/42.)'],
  '**No.** The estimate is 8 %s 3 = 5. Rounding 2 6/7 down to 2 gives 6, which only looks like it agrees; 6/7 is close to 1, so 2 6/7 is about 3.' % MINUS,
  'Round each number the right way before you trust an estimate.'),
 (3, 'Ben rounds both 4 3/5 and 2 5/8 up to the next whole number to estimate their sum. How does his estimate compare with the exact sum?',
  ['It is more than the exact sum, because both numbers were rounded up', 'It is less than the exact sum, because rounding makes numbers smaller',
   'It is exactly equal, because rounding never changes a sum', 'It could be more or less; there is no way to tell'], 0,
  'If every number goes up, what happens to the total?',
  ['4 3/5 becomes 5, which is bigger.', '2 5/8 becomes 3, which is bigger.', 'So 5 + 3 = 8 is more than the exact sum.', 'So it is an overestimate.'],
  '**It is more than the exact sum.** Both numbers went up, so the total went up too. That is an overestimate, which is useful when you want to be sure you have enough.',
  'Round both up: overestimate. Both down: underestimate.'),
 (3, 'Pam has 10 yards of fabric. She needs 3 7/8 yards for a dress and 5 4/9 yards for a coat. Does she have enough?',
  ['Yes: about 4 + 5 = 9 yards, which is less than 10', 'No: about 4 + 6 = 10 yards, and she needs more',
   'No: 3 + 5 = 8 yards, plus the fractions make more than 10', 'Yes: she needs exactly 10 yards'], 0,
  'Estimate the total she needs, then compare with 10.',
  ['3 7/8 rounds to 4.', '5 4/9 rounds to 5: 4/9 is less than 1/2.', '4 + 5 = 9.', '9 is less than 10, so she has enough.'],
  '**Yes.** She needs about 9 yards. 4 + 6 rounds 5 4/9 up, but 4/9 is less than 1/2. Adding the fraction parts 7/8 + 4/9 gives less than 2, so the total stays under 10.',
  'Round, add, then compare.'),
 (2, 'Ari uses 3 1/8 cups of milk in soup and 6 5/7 cups in pudding. About how much milk does he use in all?',
  ['About %d cups' % v for v in [ARI] + ARIw], 0,
  'Round each amount to the nearest whole cup.',
  ['3 1/8 rounds to 3.', '6 5/7 rounds to 7.', '3 + 7 = 10.', 'So about 10 cups.'],
  '**About 10 cups.** 3 + 7 = 10. 9 keeps only the whole numbers; 11 rounds both up; 4 subtracts instead of adding.',
  '"In all" means add.'),
 (1, 'To round a mixed number to the nearest whole number, which part do you look at?',
  ['The fraction part: is it more or less than 1/2?', 'The whole-number part: is it odd or even?',
   'The denominator: is it more than 5?', 'The numerator: is it more than 5?'], 0,
  'What decides whether 3 4/9 is closer to 3 or 4?',
  ['The whole number tells you which two whole numbers it sits between.', 'The fraction part tells you which one it is closer to.', 'More than 1/2 rounds up; less than 1/2 rounds down.'],
  '**The fraction part.** Compare it with 1/2: more rounds up, less rounds down. The numerator alone tells you nothing; 4/9 and 4/5 have the same top but round differently.',
  'Compare the fraction part with 1/2.'),
]

go(6, 'Estimate Sums and Differences of Mixed Numbers', [
 ('Round to the nearest whole',
  '**Look at the fraction part: more than 1/2 rounds up, less than 1/2 rounds down.**\n• 6 5/8 rounds to 7.\n• 6 3/8 rounds to 6.',
  'Compare the fraction part with 1/2.'),
 ('Exactly one half',
  '**A fraction part of exactly 1/2 sits halfway; most classes round it up.**\n• 4 1/2 rounds to 5.',
  'Halfway goes up.'),
 ('Round to the nearest half',
  '**Replace the fraction part with 0, 1/2 or 1, whichever it is closest to.**\n• 5 4/9 is about 5 1/2.\n• 5 1/10 is about 5.',
  'Benchmarks again.'),
 ('Estimate a sum',
  '**Round each mixed number, then add.**\n• 3 5/6 + 1 2/9 is about 4 + 1 = 5.',
  'Round, then add.'),
 ('Estimate a difference',
  '**Round each mixed number, then subtract.**\n• 7 1/7 %s 2 4/5 is about 7 %s 3 = 4.' % (MINUS, MINUS),
  'Round, then subtract.'),
 ('Halves can be closer',
  '**Rounding to the nearest half gives a closer estimate when fraction parts are near 1/2.**\n• 1 5/11 + 2 6/13 is about 1 1/2 + 2 1/2 = 4, closer than 1 + 2 = 3.',
  'Near a half? Use halves.'),
 ('Overestimates and underestimates',
  '**Rounding every number up gives an overestimate; rounding every number down gives an underestimate.**\n• Overestimate when you need to be sure you have enough.',
  'Up is over, down is under.'),
 ('Is it reasonable?',
  '**Compare an exact answer with an estimate. If they are more than about 1 apart, check the work.**\n• 6 1/8 + 1 7/9 is about 6 + 2 = 8, so an answer of 7 8/9 makes sense.',
  'Estimate, then compare.'),
 ('When to estimate',
  '**Estimate when the question says "about", or asks whether there is enough.**\n• "Does 9 1/3 yards cover a 10-yard job?" needs only an estimate.',
  'Read what the question asks.'),
], L6,
 'Lesson 7-6 practice pages: rounding mixed numbers to the nearest whole number or the nearest half, estimating sums and differences of mixed numbers, and using estimates to decide whether there is enough and whether an answer is reasonable.',
 'Estimating with mixed numbers is how you check a recipe, a trip or a piece of fabric quickly, and it catches mistakes before the exact work starts.',
 [('Round a mixed number to the nearest whole number or half', 'source'),
  ('Estimate sums and differences of mixed numbers', 'source'),
  ('Decide whether there is enough using an estimate', 'source'),
  ('Tell an overestimate from an underestimate', 'added')],
 NOTE % 6 + 'No graded question rounds a fraction part of exactly 1/2, since classes differ on that; the card gives the usual round-up rule.',
 ('Round each mixed number, then add or subtract, and compare with what the question asks.', 10),
 graphs={0: {'table': {'title': 'Rounding to the nearest whole', 'head': ['Mixed number', 'Fraction part vs 1/2', 'Rounds to'],
                       'rows': [['6 5/8', 'more', '7'], ['6 3/8', 'less', '6'], ['2 9/10', 'more', '3']],
                       'rowHead': True, 'hl': [[0, 2], [1, 2], [2, 2]],
                       'note': 'Only the fraction part decides which way it rounds.'}}})

print('questions swept:', len(ALLQ), '— none reuses a page pair or number')
