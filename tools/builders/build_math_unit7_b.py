# -*- coding: utf-8 -*-
"""River's Unit 7 — adding and subtracting mixed numbers (enVision grade-5,
Topic 7), lessons 7-7 to 7-11. Lessons 7-1 to 7-6 are built separately
(build_math_unit7_a.py); this file never touches them.

Same shape as Unit 6 (build_math_unit6.py): one lesson per unit record,
shelved on the `Unit 7` book with `series`, `round:10`, `quarter:3`, no
`order`, no `prep`, and shipped LIVE (no `status`).

Source: her `7-7_` to `7-11_ Student Edition Practice.pdf` pages, read for
what they ASK (the skills and problem shapes), never for her answers. Each
title is the page's Essential Question shortened into the skill it names:
  7-7  "How Can You Model Addition of Mixed Numbers?"
  7-8  "How Can You Add Mixed Numbers?"
  7-9  "How Can You Model Subtraction of Mixed Numbers?"
  7-10 "How Can You Subtract Mixed Numbers?"
  7-11 "How Can Adding and Subtracting Mixed Numbers Help You Solve Problems?"

Nothing is worked by hand. Every value is a fractions.Fraction and every
answer is computed and asserted below. Every wrong option on a worked sum or
difference comes from a NAMED slip function, and the builder asserts that
each is a different value from the answer and from every other option.
`use()` refuses every pair of numbers printed together on the five pages.
"""
import json, io, os, re, sys
from fractions import Fraction as Fr
from math import gcd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import unit_common as U

MINUS = '−'
CLS, APP, SERIES = 'math', 'wayfinder', 'Unit 7'
SRC = 'enVision Topic 7 Student Edition practice pages — adding and subtracting mixed numbers (Drive)'

def lcm(a, b): return a * b // gcd(a, b)

# ── Reading and writing mixed numbers ──────────────────────────────────────
def parts(s):
    """'2 3/4' -> (2, 3, 4); '3/4' -> (0, 3, 4); '5' -> (5, 0, 1)."""
    s = str(s).strip()
    m = re.fullmatch(r'(\d+) (\d+)/(\d+)', s)
    if m: return int(m[1]), int(m[2]), int(m[3])
    m = re.fullmatch(r'(\d+)/(\d+)', s)
    if m: return 0, int(m[1]), int(m[2])
    assert re.fullmatch(r'\d+', s), s
    return int(s), 0, 1

def val(s):
    w, n, d = parts(s)
    return w + Fr(n, d)

def mx(x):
    """Fraction -> simplest mixed number text."""
    x = Fr(x); assert x >= 0, x
    w, r = divmod(x.numerator, x.denominator)
    if r == 0: return str(w)
    f = Fr(r, x.denominator)
    return ('%d %d/%d' % (w, f.numerator, f.denominator)) if w else '%d/%d' % (f.numerator, f.denominator)

def unit(v, u):
    """('foot','feet') -> '1/12 foot', '1 foot', '2 1/2 feet'."""
    if not u: return mx(v)
    return '%s %s' % (mx(v), u[0] if Fr(v) <= 1 else u[1])

def rnd(s):
    """Nearest whole number; a half rounds up."""
    v = val(s); w = v.numerator // v.denominator
    return w + 1 if v - w >= Fr(1, 2) else w

# ── Every pair of numbers printed together on the five pages ───────────────
P = [
 # 7-7
 ('2 1/3','1 11/12'), ('28/12','23/12'), ('1 1/10','2 4/5'), ('1 1/2','2 3/4'), ('3 2/3','1 4/6'),
 ('3 2/3','1 2/3'), ('3 1/6','2 2/3'), ('2 1/6','1 2/3'), ('2 6/10','1 3/5'), ('4 5/6','1 7/12'),
 ('4 2/5','3 7/10'), ('3 1/2','1 3/4'), ('1 7/8','5 1/4'), ('2 6/12','1 1/2'), ('3 2/5','1 9/10'),
 ('2 7/12','1 3/4'), ('2 7/8','5 1/2'), ('1 1/4','4 3/8'), ('2 3/4','2 1/2'), ('1 1/3','2 5/6'),
 ('17 7/8','21 1/2'),
 # 7-8
 ('2 2/3','1 1/2'), ('3 1/6','5 7/8'), ('1 7/8','1 1/4'), ('2 2/5','5 5/6'), ('4 1/9','1 1/3'),
 ('6 5/12','4 5/8'), ('3 1/6','5 2/3'), ('11 1/2','10 3/5'), ('9 3/16','7 5/8'), ('9 3/16','8 1/14'),
 ('5 6/7','7 5/8'), ('5 6/7','8 1/14'), ('6 1/2','4 1/10'), ('4 3/4','9 7/12'), ('3 1/8','5'),
 ('8 3/4','7 3/4'), ('2 3/4','7 3/5'), ('3 8/9','8 1/2'), ('1 7/12','2 3/8'), ('3 11/12','9 1/16'),
 ('3 7/8','2 5/6'), ('2 7/12','5 2/3'), ('1 3/4','1 1/3'),
 # 7-9
 ('2 1/2','1 11/12'), ('5 1/2','2 3/4'), ('4 5/6','2 1/3'), ('4 1/8','3 3/4'), ('5 1/2','2 5/6'),
 ('5 4/10','3 4/5'), ('4 1/3','2 5/6'), ('3 1/2','1 1/2'), ('3 1/2','2 1/4'), ('1 1/2','2 1/4'),
 ('12 3/4','9 5/8'), ('8 1/6','7 2/3'), ('13 7/9','10 2/3'), ('3 1/12','2 3/4'), ('6 3/4','3 11/12'),
 ('4 3/5','1 1/10'), ('6 1/2','3 7/10'), ('6 2/3','4 2/9'), ('6 3/4','8 1/2'), ('8 1/2','3 5/8'),
 ('6 3/4','3 5/8'), ('3 1/2','5 3/8'), ('3 1/2','4 3/4'), ('5 3/8','4 3/4'), ('12 1/2','10 11/12'),
 # 7-10
 ('4 1/4','1 2/3'), ('8 1/3','3 3/4'), ('6','2 3/8'), ('7 2/3','3 5/6'), ('5','2 3/4'),
 ('6 3/10','1 4/5'), ('9 1/3','4 3/4'), ('8 1/4','2 7/8'), ('3 1/2','1 1/3'), ('4 1/8','1 1/2'),
 ('6','2 4/5'), ('6 1/3','5 2/3'), ('9 1/2','6 3/4'), ('8 3/16','3 5/8'), ('7 1/2','7/10'),
 ('15 1/6','4 3/8'), ('13 1/12','8 1/4'), ('6 1/3','2 3/5'), ('10 5/12','4 7/8'), ('21 1/10','5 1/4'),
 ('1 21/50','1 9/50'), ('2 5/12','1 7/12'), ('3 5/8','2 3/8'),
 # 7-11
 ('5 3/4','7 5/6'), ('13 7/12','9 2/3'), ('14 3/4','9 1/6'), ('14 3/4','4 1/3'), ('9 1/6','4 1/3'),
 ('5 1/9','2 2/3'), ('2 1/4','8 2/3'), ('6 7/25','3 9/50'), ('4 3/5','11 2/15'), ('8 2/3','3 3/4'),
 ('7 2/3','3 4/5'), ('3 4/5','1 4/15'), ('3 2/3','2 3/5'), ('8 2/5','3 2/3'), ('9 1/3','4 1/6'),
 ('12 1/4','9 3/5'), ('6 3/5','1 3/25'), ('3 4/9','2 2/3'), ('5 31/75','3 2/25'), ('2 5/8','2 1/2'),
 ('5 3/4','1 5/6'), ('4 3/5','8 1/5'), ('8 1/5','7 3/10'), ('13','10 1/3'), ('10 1/3','2 2/3'),
 ('2 1/2','3 1/4'), ('3 1/4','1 1/4'), ('2 3/14','15 4/7'), ('15 4/7','6 3/4'), ('20 3/10','213 1/2'),
 ('12 1/2','162 1/2'), ('7 3/5','334 2/5'), ('334 2/5','162 1/2'), ('5 3/8','4 1/6'), ('10 11/12','5 3/8'),
 ('5 3/8','1 1/4'), ('3 1/8','1 3/4'), ('3 1/3','2 2/5'), ('9 1/12','6 3/4'), ('3 1/3','3 1/9'),
]
def key(a, b): return frozenset([val(a), val(b)]) if val(a) != val(b) else frozenset([val(a)])
BOOK = set(key(a, b) for a, b in P)
USED = set()

def use(a, b):
    """Every pair of numbers a question puts together goes through here."""
    k = key(a, b)
    assert k not in BOOK, ('reuses the practice page', a, b)
    USED.add(k)

# ── Named slips ─────────────────────────────────────────────────────────────
def A_across(a, b):
    wa, na, da = parts(a); wb, nb, db = parts(b)
    return wa + wb + Fr(na + nb, da + db)
def A_nocarry(a, b):
    fs = val(a) % 1 + val(b) % 1; assert fs >= 1, (a, b)
    return parts(a)[0] + parts(b)[0] + fs - 1
def A_bigden(a, b):
    wa, na, da = parts(a); wb, nb, db = parts(b); assert da != db
    return wa + wb + Fr(na + nb, max(da, db))
def A_extra(a, b):
    fs = val(a) % 1 + val(b) % 1; assert fs < 1, (a, b)
    return val(a) + val(b) + 1
def A_sub(a, b): return abs(val(a) - val(b))
A_NM = {A_across: 'adding the tops and adding the bottoms of the fractions',
        A_nocarry: 'renaming the fraction sum but never adding the 1 whole to the whole numbers',
        A_bigden: 'adding the numerators over the bigger denominator without renaming',
        A_extra: 'adding an extra 1 when the fractions did not make a whole',
        A_sub: 'subtracting instead of adding'}

def _lcd(a, b):
    L = lcm(parts(a)[2], parts(b)[2])
    return L, val(a) % 1 * L, val(b) % 1 * L
def S_flip(a, b):
    fa, fb = val(a) % 1, val(b) % 1; assert fa < fb, (a, b)
    return parts(a)[0] - parts(b)[0] + (fb - fa)
def S_keep(a, b):
    fa, fb = val(a) % 1, val(b) % 1; assert fa < fb, (a, b)
    return parts(a)[0] - parts(b)[0] + (fa + 1 - fb)
def S_ten(a, b):
    L, xa, xb = _lcd(a, b); assert L != 10 and xa < xb, (a, b)
    return parts(a)[0] - 1 - parts(b)[0] + Fr(int(xa) + 10 - int(xb), L)
def S_copy(a, b):
    assert parts(a)[1] == 0, (a, b)
    return parts(a)[0] - parts(b)[0] + val(b) % 1
def S_wholes(a, b): return parts(a)[0] - parts(b)[0]
def S_add(a, b): return val(a) + val(b)
def S_anyway(a, b):
    fa, fb = val(a) % 1, val(b) % 1; assert fa >= fb, (a, b)
    return val(a) - val(b) - 1
def S_bigden(a, b):
    wa, na, da = parts(a); wb, nb, db = parts(b); assert da != db and na >= nb
    return wa - wb + Fr(na - nb, max(da, db))
S_NM = {S_flip: 'subtracting the smaller fraction from the larger instead of renaming a whole',
        S_keep: 'renaming a whole as fraction pieces but never taking 1 from the whole number',
        S_ten: 'renaming the whole as 10 pieces instead of a full set of pieces',
        S_copy: 'bringing the fraction down instead of subtracting it',
        S_wholes: 'subtracting only the whole numbers',
        S_add: 'adding instead of subtracting',
        S_anyway: 'taking 1 from the wholes when no renaming was needed',
        S_bigden: 'subtracting the numerators over the bigger denominator without renaming'}
NM = dict(A_NM); NM.update(S_NM)

def distinct(ans, vals):
    allv = [Fr(ans)] + [Fr(v) for v in vals]
    assert all(v >= 0 for v in allv), allv
    assert len(set(allv)) == len(allv), allv
    return allv

# ── Step writers. Every "x op y = z" they print is asserted here and
#    re-derived in the test. ───────────────────────────────────────────────
def eq(a, op, b, c):
    r = val(a) + val(b) if op == '+' else val(a) - val(b)
    assert r == val(c), (a, op, b, c)
    return '%s %s %s = %s' % (a, op, b, c)

def frac(n, L): return '%d/%d' % (n, L)

def add_steps(a, b, est=False):
    wa, na, da = parts(a); wb, nb, db = parts(b)
    L = lcm(da, db); xa, xb = na * L // da, nb * L // db
    s = []
    if est:
        s.append('Estimate first: about %s.' % eq(str(rnd(a)), '+', str(rnd(b)), str(rnd(a) + rnd(b))))
    if da != db:
        s.append('Rename the fractions with a common denominator of %d: %s is %s and %s is %s.' % (
            L, frac(na, da), frac(xa, L), frac(nb, db), frac(xb, L)))
    fs = xa + xb
    s.append('Add the fractions: %s.' % eq(frac(xa, L), '+', frac(xb, L), frac(fs, L)))
    W = wa + wb
    if wa and wb: s.append('Add the whole numbers: %s.' % eq(str(wa), '+', str(wb), str(W)))
    ans = mx(val(a) + val(b))
    if fs >= L:
        r = fs - L
        s.append('%s is more than 1. Trade %s for 1 whole: %s.' % (
            frac(fs, L), frac(L, L), eq(str(W), '+', '1 ' + frac(r, L) if r else '1', ('%d %s' % (W + 1, frac(r, L))) if r else str(W + 1))))
    elif gcd(fs, L) != 1:
        s.append('Simplify: %s is the same as %s.' % (frac(fs, L), mx(Fr(fs, L))))
    s.append('So %s.' % eq(a, '+', b, ans))
    assert len(s) <= 6, s
    return s

def sub_steps(a, b, est=False, check=True):
    wa, na, da = parts(a); wb, nb, db = parts(b)
    L = lcm(da, db); xa, xb = na * L // da, nb * L // db
    s = []
    if est:
        s.append('Estimate first: about %s.' % eq(str(rnd(a)), MINUS, str(rnd(b)), str(rnd(a) - rnd(b))))
    if da != db and na:
        s.append('Rename the fractions with a common denominator of %d: %s is %s and %s is %s.' % (
            L, frac(na, da), frac(xa, L), frac(nb, db), frac(xb, L)))
    W = wa
    if xa < xb:
        if na:
            s.append('%s is less than %s, so rename 1 whole: %d %s becomes %d %s.' % (
                frac(xa, L), frac(xb, L), wa, frac(xa, L), wa - 1, frac(xa + L, L)))
        else:
            s.append('There is no fraction to take %s from, so rename 1 whole: %d becomes %d %s.' % (
                frac(xb, L), wa, wa - 1, frac(L, L)))
        xa += L; W -= 1
    if xb:
        s.append('Subtract the fractions: %s.' % eq(frac(xa, L), MINUS, frac(xb, L), frac(xa - xb, L)))
    s.append('Subtract the whole numbers: %s.' % eq(str(W), MINUS, str(wb), str(W - wb)))
    ans = mx(val(a) - val(b))
    s.append('So %s.' % eq(a, MINUS, b, ans))
    if check and len(s) < 6:
        s.append('Check by adding: %s.' % eq(ans, '+', b, mx(val(a))))
    assert len(s) <= 6, s
    return s

def why(names):
    return '; '.join('%s is %s' % (w, NM[fn]) for w, fn in names)

def worked(lv, op, a, b, slips, hint, tip, simplest=False, est=False):
    """'What is a + b?' / 'What is a − b?' with named-slip options."""
    use(a, b)
    if op == '+':
        ans = val(a) + val(b); steps = add_steps(a, b, est)
    else:
        assert val(a) > val(b); ans = val(a) - val(b); steps = sub_steps(a, b, est)
    vals = [fn(a, b) for fn in slips]
    distinct(ans, vals)
    wrong = [mx(v) for v in vals]
    stem = 'What is %s %s %s?' % (a, op, b)
    if simplest: stem += ' Write the answer in simplest form.'
    main = '**%s.** %s The wrong answers come from real slips: %s.' % (
        mx(ans), steps[-1] if op == '+' else steps[-2] if steps[-1].startswith('Check') else steps[-1],
        why(list(zip(wrong, slips))))
    return (lv, stem, [mx(ans)] + wrong, 0, hint, steps, main, tip)

def story(lv, text, op, a, b, u, slips, hint, tip, est=False):
    """A one-step word problem with named-slip options, carrying a unit."""
    use(a, b)
    if op == '+':
        ans = val(a) + val(b); steps = add_steps(a, b, est)
    else:
        ans = val(a) - val(b); steps = sub_steps(a, b, est, check=False)
    vals = [fn(a, b) for fn in slips]
    distinct(ans, vals)
    steps = steps[:-1] + [steps[-1][:-1] + ', so the answer is %s.' % unit(ans, u)]
    assert len(steps) <= 6
    opts = [unit(ans, u)] + [unit(v, u) for v in vals]
    main = '**%s.** The wrong answers come from real slips: %s.' % (
        unit(ans, u), why(list(zip(opts[1:], slips))))
    return (lv, text, opts, 0, hint, steps, main, tip)

def opts4(o):
    assert len(o) == 4 and len(set(o)) == 4, o
    return o

def go(n, title, cards, qs, summary, whyx, objs, note, nxt, graphs=None):
    C, Q = [], []
    for a in cards: U.card(C, *a)
    for i, g in (graphs or {}).items(): C[i]['graph'] = g
    for a in qs: U.q(Q, *a)
    assert 8 <= len(C) <= 10 and len(Q) == 15, (n, len(C), len(Q))
    slug, uid = 'math-u7-l%d' % n, 'unit-m7u%d' % n
    U.build(APP, C, Q, uid, '%s · Lesson %d: %s' % (SERIES, n, title), CLS,
            summary, whyx, objs, note, nxt, 'content/%s.json' % slug,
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

NOTE = ('Built from the lesson 7-%d practice pages in the Unit 7 folder, read for what they ask, not for the answers '
        'written on them. The numbers are fresh, not the pages\' own. ')

# ══ Lesson 7 · Model adding mixed numbers ═════════════════════════════════════
use('1 1/5', '2 2/5'); assert val('1 1/5') + val('2 2/5') == val('3 3/5')
use('1 1/4', '2 2/4'); use('1 1/3', '2 1/6'); use('1 2/6', '2 1/6')
use('2 1/6', '1 1/2')
use('3 2/3', '1 1/2'); use('2 1/4', '1 3/4'); use('3 2/5', '4 4/5'); use('1 5/6', '2 1/3')

L7 = [
 (1, 'Which fraction-strip model shows 2 3/4?',
  opts4(['Two 1 strips and three 1/4 strips', 'Three 1 strips and two 1/4 strips',
         'Two 1 strips and four 1/3 strips', 'Two 1 strips and three 1/3 strips']), 0,
  'The whole number tells how many 1 strips. The fraction tells the strip size and how many.',
  ['2 3/4 means 2 wholes and 3/4.', 'Two 1 strips show the 2 wholes.', 'The 3/4 is three strips that are each 1/4.',
   'So the model is two 1 strips and three 1/4 strips.'],
  '**Two 1 strips and three 1/4 strips.** The whole number counts the 1 strips; the denominator picks the strip size and the numerator counts them.',
  'Whole number first, then the fraction strips.'),
 (1, 'To add 1 1/3 + 2 1/6 with fraction strips, what size strips do you use for the fraction parts?',
  opts4(['Sixths, because 1/3 is the same size as 2/6', 'Ninths, because 3 + 6 = 9',
         'Thirds, because the smaller denominator always works', 'Halves, because 3 and 6 both split into halves']), 0,
  'The pieces must be the same size. Which strip can show both 1/3 and 1/6?',
  ['1/6 is already in sixths.', 'Two 1/6 strips are as long as one 1/3 strip.', 'So 1/3 = 2/6, and sixths fit both.',
   '1 2/6 + 2 1/6 = 3 3/6 = 3 1/2.'],
  '**Sixths.** Both fractions can be shown with 1/6 strips: 1/3 is two of them. Adding the denominators (ninths) does not make same-size pieces.',
  'Pick a strip size that both fractions can be built from.'),
 (1, 'You add the fraction parts of two mixed numbers and get 17/12. What do you do with it?',
  opts4(['Trade 12/12 for 1 whole and keep 5/12', 'Leave it as 17/12, since it is already a fraction',
         'Trade 17/12 for 17 wholes', 'Drop the 12/12, since it is too many pieces']), 0,
  'How many twelfths make 1 whole?',
  ['12/12 is 1 whole.', '17/12 is 12/12 and 5/12 more.', 'So 17/12 = 1 5/12.', 'Add the 1 to the whole numbers and keep 5/12.'],
  '**Trade 12/12 for 1 whole.** 17/12 is 1 5/12, so the whole numbers go up by 1 and 5/12 is the fraction part.',
  'A fraction part of 1 or more always gets traded for a whole.'),
 (1, 'Which mixed number is the same as 4 + 11/10?',
  opts4(['5 1/10', '4 1/10', '6 1/10', '15 1/10']), 0,
  'How many tenths make 1 whole?',
  ['10/10 is 1 whole.', '11/10 is 1 1/10.', eq('4', '+', '1 1/10', '5 1/10') + '.'],
  '**5 1/10.** 11/10 is 1 whole and 1/10, so the 4 becomes 5. 4 1/10 drops the traded whole, 6 1/10 trades two, and 15 1/10 adds 4 and 11 as if they were the same kind of number.',
  'Count how many full wholes are hiding in the fraction.'),
 worked(2, '+', '1 3/8', '2 1/4', [A_across, A_bigden, A_extra],
        'Rename 1/4 in eighths first.', 'Same-size pieces first, then add.'),
 worked(2, '+', '2 2/3', '1 5/6', [A_nocarry, A_across, A_bigden],
        'Show 2/3 with sixth strips.', 'If the fraction strips make a whole, trade them in.'),
 worked(2, '+', '3 3/5', '2 7/10', [A_nocarry, A_across, A_bigden],
        'Fifths fit inside tenths: 3/5 is 6/10.', 'More than 10 tenths means one more whole.'),
 worked(2, '+', '1 5/6', '4 3/4', [A_nocarry, A_across, A_bigden],
        'Twelfths fit both sixths and fourths.', 'Use a strip size both fractions can be built from.'),
 worked(2, '+', '2 1/2', '3 2/5', [A_across, A_bigden, A_extra],
        'Tenths fit both halves and fifths.', 'Fractions that add to less than 1 need no trade.'),
 story(2, 'A hiking trail has two parts: 1 3/4 miles through the woods and 2 5/8 miles beside a creek. How long is the whole trail?',
       '+', '1 3/4', '2 5/8', ('mile', 'miles'), [A_nocarry, A_across, A_bigden],
       'Show the 3/4 with eighth strips.', 'Parts of one trip add up to the whole trip.'),
 story(3, 'A baker mixes 2 1/3 cups of white flour with 1 3/4 cups of wheat flour. How much flour is in the bowl?',
       '+', '2 1/3', '1 3/4', ('cup', 'cups'), [A_nocarry, A_across, A_bigden],
       'Twelfths fit both thirds and fourths.', 'Mixing two amounts together means add.'),
 (3, 'Tess adds 3 2/3 + 1 1/2 by renaming both fractions as sixths. She writes 4 7/6 and stops. Is she finished?',
  opts4(['No: 7/6 is more than 1, so the sum is 5 1/6', 'Yes: 4 7/6 is fine, because 7 and 6 share no factor',
         'No: she should have used ninths, so the sum is 4 7/9', 'No: the extra sixth is left over, so the sum is 4 1/6']), 0,
  'Is 7/6 more or less than 1 whole?',
  ['Sixths: 2/3 is 4/6 and 1/2 is 3/6.', eq('4/6', '+', '3/6', '7/6') + '.', eq('3', '+', '1', '4') + '.',
   '7/6 is 1 1/6, so ' + eq('4', '+', '1 1/6', '5 1/6') + '.'],
  '**No: the sum is 5 1/6.** A fraction part bigger than 1 still has a whole inside it. 4 1/6 throws that whole away instead of adding it.',
  'Before you stop, check that the fraction part is less than 1.'),
 (3, 'Max adds 2 1/4 + 1 3/4 by writing 9/4 + 7/4. Does that work, and what is the sum?',
  opts4(['Yes: 16/4 = 4, the same as adding the parts', 'No: fourths only work for numbers less than 1',
         'Yes, but the sum is 16/8 = 2, since you add the bottoms too', 'No: you must always add the whole numbers before anything else']), 0,
  'How many fourths are in 2 1/4?',
  ['2 1/4 is 8/4 + 1/4 = 9/4.', '1 3/4 is 4/4 + 3/4 = 7/4.', eq('9/4', '+', '7/4', '16/4') + '.', '16/4 = 4, so ' + eq('2 1/4', '+', '1 3/4', '4') + '.'],
  '**Yes: the sum is 4.** Renaming each mixed number as fourths gives the same total as adding wholes and parts. Adding the denominators would shrink the answer.',
  'Fractions greater than 1 are another fair way to add mixed numbers.'),
 (3, 'Without finding the exact sum, which is true about 3 2/5 + 4 4/5?',
  opts4(['It is more than 8, because 2/5 + 4/5 is more than 1', 'It is less than 7, because 3 + 4 = 7',
         'It is exactly 7 6/10, because 2 + 4 = 6 and 5 + 5 = 10', 'It is between 7 and 8, because each fraction is less than 1']), 0,
  'Add the whole numbers, then ask whether the fractions make another whole.',
  [eq('3', '+', '4', '7') + '.', eq('2/5', '+', '4/5', '6/5') + ', which is more than 1.', 'So the sum is more than 7 + 1 = 8.',
   'Exactly: ' + eq('3 2/5', '+', '4 4/5', '8 1/5') + '.'],
  '**More than 8.** The wholes give 7 and the fractions give more than 1 more. Each fraction being under 1 does not stop the two of them together passing 1.',
  'The wholes set the floor; the fractions can add up to one more whole.'),
 (2, 'On a number line, Ana starts at 1 5/6, jumps 2, then jumps 1/3. Where does she land?',
  opts4(['4 1/6', '3 2/3', '3 1/6', '5 1/6']), 0,
  'Jump the whole number first, then the fraction.',
  [eq('1 5/6', '+', '2', '3 5/6') + '.', '1/3 is 2/6.', eq('3 5/6', '+', '2/6', '4 1/6') + '.', 'She lands at 4 1/6.'],
  '**4 1/6.** 3 5/6 plus 2/6 passes 4 by 1/6. 3 2/3 adds 5/6 + 1/3 as 6/9; 3 1/6 forgets the whole the sixths made; 5 1/6 jumps 3 instead of 2.',
  'On a number line, the whole jump comes first.'),
]

go(7, 'Model Adding Mixed Numbers', [
 ('Mixed number',
  '**A mixed number is a whole number and a fraction together, like 3 2/5.**\n'
  '• It means 3 + 2/5.\n'
  '• 3 2/5 sits between 3 and 4 on a number line.',
  'Wholes and a piece.'),
 ('Fraction-strip model',
  '**Show each whole with a 1 strip and the fraction with strips of one size.**\n'
  '• 1 2/3 is one 1 strip and two 1/3 strips.',
  'Strips for wholes, strips for parts.'),
 ('Same-size pieces',
  '**Fraction parts must be the same size before you add them, so rename them with a common denominator.**\n'
  '• 1/4 and 5/6 become 3/12 and 10/12.',
  'Match the strips first.'),
 ('Add the parts',
  '**Add the fractions, add the whole numbers, then put them together.**\n'
  '• 1 1/5 + 2 2/5: the fractions make 3/5 and the wholes make 3, so the sum is 3 3/5.',
  'Parts with parts, wholes with wholes.'),
 ('Trade for a whole',
  '**When the fractions add up to 1 or more, trade a full set of pieces for 1 whole.**\n'
  '• 13/10 is 1 3/10.\n'
  '• Add that 1 to the whole numbers.',
  'Ten tenths make a whole; so do six sixths.'),
 ('Simplest form',
  '**Write the final answer in simplest form: 4 6/8 becomes 4 3/4.**\n'
  '• Divide the numerator and denominator by the same number.',
  'Smallest numbers, same amount.'),
 ('Another way: fractions greater than 1',
  '**You can rename each mixed number as a fraction greater than 1, add, and rename back.**\n'
  '• 1 1/4 + 2 2/4 is 5/4 + 10/4 = 15/4, which is 3 3/4.',
  'All fourths, then back to wholes.'),
 ('On a number line',
  '**Start at the first number, jump the whole number, then jump the fraction.**\n'
  '• 2 1/6 + 1 1/2: 2 1/6 to 3 1/6, then 3/6 more to 3 4/6, which is 3 2/3.',
  'Big jump, then small jump.'),
 ('Does the sum make sense?',
  '**The sum of two mixed numbers is always between the sum of the wholes and 2 more than that.**\n'
  '• 3 2/3 + 1 1/2 must be between 4 and 6. It is 5 1/6.',
  'Wholes set the floor.'),
], L7,
 'Lesson 7-7 practice pages: modeling the sum of two mixed numbers with fraction strips and number lines, renaming the fraction parts with a common denominator, trading a fraction sum greater than 1 for a whole, adding with fractions greater than 1, and word problems about lengths, time and recipes.',
 'Seeing the strips makes it clear why the fraction parts must match and why a big fraction sum turns into a whole.',
 [('Model the sum of two mixed numbers with fraction strips', 'source'),
  ('Rename fraction parts with a common denominator before adding', 'source'),
  ('Rename a fraction sum greater than 1 as a whole and a fraction', 'source'),
  ('Solve word problems by adding mixed numbers', 'source')],
 NOTE % 7 + 'Every wrong option on a worked sum comes from a named slip: adding the tops and the bottoms (1/3 + 1/4 as 2/7), adding numerators over the bigger denominator without renaming, renaming the fraction sum but never carrying the 1 whole, or adding a whole that the fractions never made.',
 ('Match the strip size, add the parts, add the wholes, and trade in any full whole.', 12),
 graphs={4: {'table': {'title': 'Adding 2 2/3 + 1 5/6 with sixth strips',
                       'head': ['', 'Wholes', 'Sixths'],
                       'rows': [['2 2/3', '2', '4'], ['1 5/6', '1', '5'], ['Together', '3', '9'],
                                ['Trade 6 sixths', '3 + 1 = 4', '9 − 6 = 3']],
                       'rowHead': True, 'hl': [[3, 1], [3, 2]],
                       'note': '4 and 3/6 is 4 1/2.'}}})

# ══ Lesson 8 · Add mixed numbers ══════════════════════════════════════════════
use('2 5/6', '3 3/8'); use('3 7/8', '5 1/5'); use('2 7/8', '4 1/6'); use('4 2/9', '1 5/9')
use('2 1/4', '3 3/8'); use('4 5/6', '3 7/12'); use('1 2/3', '2 1/4'); use('3 11/12', '1/2'); use('2 3/4', '1 1/3')
assert rnd('3 7/8') + rnd('5 1/5') == 9 and abs(val('3 7/8') + val('5 1/5') - 9) < Fr(1, 2)
GT6 = [('2 3/5', '3 1/2'), ('3 1/4', '2 2/3'), ('1 5/8', '4 1/4'), ('2 1/3', '3 1/2')]
assert [i for i, (a, b) in enumerate(GT6) if val(a) + val(b) > 6] == [0]
for a, b in GT6: use(a, b)

L8 = [
 (1, 'What is the least common denominator for adding 2 5/6 + 3 3/8?',
  opts4(['24', '48', '14', '8']), 0,
  'List multiples of 8 until one is also a multiple of 6.',
  ['Multiples of 8: 8, 16, 24.', '24 is also a multiple of 6.', 'So 24 is the least common denominator.'],
  '**24.** It is the smallest number both 6 and 8 divide into. 48 works too but is not the least, 14 adds the denominators, and 8 is not a multiple of 6.',
  'Count by the bigger denominator until the smaller one fits.'),
 (1, 'Which is the best whole-number estimate of 3 7/8 + 5 1/5?',
  opts4(['9', '8', '10', '1']), 0,
  'Round each mixed number to the nearest whole number.',
  ['3 7/8 is close to 4.', '5 1/5 is close to 5.', 'About ' + eq('4', '+', '5', '9') + '.'],
  '**9.** 3 7/8 rounds up to 4 and 5 1/5 rounds down to 5. 8 adds only the whole numbers, 10 rounds both up, and 1 subtracts.',
  'A fraction of 1/2 or more rounds up; less than 1/2 rounds down.'),
 (1, 'Which mixed number is the same as 6 13/10?',
  opts4(['7 3/10', '6 3/10', '8 3/10', '19 3/10']), 0,
  'How many tenths make 1 whole?',
  ['13/10 is 10/10 and 3/10 more.', '10/10 is 1 whole.', eq('6', '+', '1 3/10', '7 3/10') + '.'],
  '**7 3/10.** 13/10 holds one whole, so 6 becomes 7. 6 3/10 drops that whole, 8 3/10 trades two, and 19 3/10 adds 6 and 13.',
  'Trade every full set of pieces for a whole.'),
 (1, 'To add 4 2/9 + 1 5/9, do you need to rename the fractions?',
  opts4(['No: the denominators already match, so the sum is 5 7/9', 'Yes: rename both as eighteenths, because ninths cannot be added',
         'No, and the sum is 5 7/18, adding the bottoms too', 'Yes: change both to tenths so they are easier']), 0,
  'Are the pieces already the same size?',
  ['Both fractions are ninths.', eq('2/9', '+', '5/9', '7/9') + '.', eq('4', '+', '1', '5') + '.', 'So ' + eq('4 2/9', '+', '1 5/9', '5 7/9') + '.'],
  '**No renaming needed.** Same-size pieces add straight away: 2/9 + 5/9 = 7/9. Adding the denominators would change the piece size.',
  'Rename only when the denominators differ.'),
 worked(2, '+', '4 5/12', '2 3/4', [A_nocarry, A_across, A_bigden],
        'Twelfths fit both twelfths and fourths.', 'Check whether the fractions make a whole.', est=True),
 worked(2, '+', '3 2/9', '5 1/6', [A_across, A_bigden, A_extra],
        'Count by 9 until 6 divides it.', 'Fractions that add to less than 1 need no trade.', est=True),
 worked(2, '+', '6 7/10', '1 3/4', [A_nocarry, A_across, A_bigden],
        'Twentieths fit both tenths and fourths.', 'Estimate first so you can check the answer.', est=True),
 worked(2, '+', '2 5/8', '7 2/3', [A_nocarry, A_across, A_bigden],
        'Twenty-fourths fit both eighths and thirds.', 'Big fraction parts usually mean a trade.'),
 worked(2, '+', '1 7/12', '4 1/4', [A_across, A_bigden, A_extra],
        'Rename 1/4 as twelfths, then simplify at the end.', 'Always check the fraction part for a common factor.', simplest=True),
 story(2, 'Lena rides her bike 3 5/6 miles to the library, then 2 3/8 miles to the park. How far does she ride?',
       '+', '3 5/6', '2 3/8', ('mile', 'miles'), [A_nocarry, A_across, A_bigden],
       'Twenty-fourths fit both sixths and eighths.', 'One trip in two parts: add the parts.', est=True),
 (2, 'What number makes 2 1/4 + ? = 5 5/8 true?',
  opts4(['3 3/8', '7 7/8', '4', '3 1/2']), 0,
  'Undo the addition: subtract 2 1/4 from 5 5/8.',
  ['The missing number is 5 5/8 − 2 1/4.', '1/4 is 2/8.', eq('5/8', MINUS, '2/8', '3/8') + '.', eq('5', MINUS, '2', '3') + '.',
   'Check: ' + eq('2 1/4', '+', '3 3/8', '5 5/8') + '.'],
  '**3 3/8.** 5 5/8 − 2 1/4 = 3 3/8, and adding it back gives 5 5/8. 7 7/8 adds instead of subtracting; 4 subtracts tops and bottoms (4/4); 3 1/2 takes 1 from 5 without renaming the fourths.',
  'A missing addend is found by subtracting.'),
 (3, 'Dev adds 4 5/6 + 3 7/12 and gets 7 1/12. Is that reasonable?',
  opts4(['No: about 5 + 4 = 9, and the exact sum is 8 5/12', 'Yes: 4 + 3 = 7, so 7 and a bit is right',
         'Yes: anything between 7 and 9 is close enough', 'No: both fractions are big, so the sum must be more than 10']), 0,
  'Estimate each mixed number to the nearest whole, then compare.',
  ['Estimate: about ' + eq('5', '+', '4', '9') + '.', '5/6 is 10/12, and ' + eq('10/12', '+', '7/12', '17/12') + '.',
   '17/12 is 1 5/12, so ' + eq('7', '+', '1 5/12', '8 5/12') + '.', 'Dev forgot to add the whole that 17/12 made.'],
  '**No.** The estimate is 9 and the exact sum is 8 5/12. Dev\'s 7 1/12 is too far below; he dropped the traded whole and his fraction part is off too.',
  'An answer far from the estimate is a signal to look again.'),
 (3, 'Jo walks 1 2/3 miles, then 2 1/4 miles, then another 1/2 mile. How far does she walk?',
  opts4(['4 5/12 miles', '3 5/12 miles', '3 4/9 miles', '4 11/12 miles']), 0,
  'Use twelfths for all three fractions.',
  ['Twelfths: 2/3 is 8/12, 1/4 is 3/12, 1/2 is 6/12.', eq('1 2/3', '+', '2 1/4', '3 11/12') + '.',
   eq('3 11/12', '+', '1/2', '4 5/12') + '.', 'She walks 4 5/12 miles.'],
  '**4 5/12 miles.** 3 5/12 drops the whole that 17/12 made, 3 4/9 adds tops and bottoms (4/9), and 4 11/12 adds 1 instead of 1/2.',
  'More than two parts: add two, then add the next.'),
 (3, 'Pancakes need 2 3/4 cups of milk and the sauce needs 1 1/3 cups. The jug holds 4 cups. Is that enough?',
  opts4(['No: together they need 4 1/12 cups, a little more than 4', 'Yes: 2 + 1 = 3, so a whole cup would be left over',
         'Yes: together they need exactly 4 cups, not a drop more', 'No: together they need 5 1/12 cups, far more than 4']), 0,
  'Find the exact total, then compare it with 4.',
  ['Twelfths: 3/4 is 9/12 and 1/3 is 4/12.', eq('9/12', '+', '4/12', '13/12') + ', which is 1 1/12.',
   eq('2 3/4', '+', '1 1/3', '4 1/12') + '.', '4 1/12 is more than 4, so the jug is 1/12 cup short.'],
  '**No.** The two parts need 4 1/12 cups. Adding only the wholes hides the extra cup the fractions make.',
  'For "is it enough", find the total, then compare.'),
 (3, 'Which sum is greater than 6?',
  opts4(['%s + %s' % GT6[0], '%s + %s' % GT6[1], '%s + %s' % GT6[2], '%s + %s' % GT6[3]]), 0,
  'The wholes in each make 5. Do the fractions add to more than 1?',
  ['Each pair of wholes adds to 5.', eq('3/5', '+', '1/2', '11/10') + ', more than 1.',
   eq('1/4', '+', '2/3', '11/12') + ', ' + eq('5/8', '+', '1/4', '7/8') + ' and ' + eq('1/3', '+', '1/2', '5/6') + ' are less than 1.',
   'So only ' + eq(GT6[0][0], '+', GT6[0][1], '6 1/10') + ' passes 6.'],
  '**%s + %s.** It is 6 1/10. The others are 5 11/12, 5 7/8 and 5 5/6, all just short.' % GT6[0],
  'With equal wholes, the fractions decide.'),
]

go(8, 'Add Mixed Numbers', [
 ('Adding mixed numbers',
  '**Rename the fractions with a common denominator, add the fractions, then add the whole numbers.**\n'
  '• Trade a fraction sum of 1 or more for a whole.',
  'Rename, add, add, trade.'),
 ('Least common denominator',
  '**Use the smallest number both denominators divide into: for 3 and 4, that is 12.**\n'
  '• Count by the bigger denominator until the smaller one fits.',
  'Count up by the bigger one.'),
 ('Trading for a whole',
  '**A fraction part of 1 or more holds a whole: 3 9/8 is 4 1/8.**\n'
  '• Take out 8/8, add 1 to the whole number.',
  'Full set of pieces = 1.'),
 ('Estimate first',
  '**Round each mixed number to the nearest whole number and add.**\n'
  '• 2 7/8 + 4 1/6 is about 3 + 4 = 7.\n'
  '• A fraction of 1/2 or more rounds up.',
  'Halfway or more goes up.'),
 ('Is it reasonable?',
  '**Compare the exact sum with your estimate; if they are far apart, look for a slip.**\n'
  '• The commonest slip is forgetting the traded whole.',
  'Close to the estimate, or check again.'),
 ('Missing addend',
  '**To find the missing number in a + ? = c, subtract: c − a.**\n'
  '• Then add it back to check.',
  'Undo adding with subtracting.'),
 ('Matching denominators',
  '**If the denominators already match, skip renaming and add.**\n'
  '• 2 3/7 + 1 2/7 = 3 5/7.',
  'Same pieces, add straight away.'),
 ('Simplest form',
  '**Simplify the fraction part at the end: 5 10/12 becomes 5 5/6.**',
  'Look for a common factor.'),
 ('Never add the denominators',
  '**The denominator names the piece size, so it does not get added: 1/3 + 1/4 is 7/12, not 2/7.**\n'
  '• 2/7 is less than 1/3, which cannot be right for a sum.',
  'Add counts of pieces, not piece names.'),
], L8,
 'Lesson 7-8 practice pages: adding mixed numbers with unlike denominators by renaming, trading a fraction sum greater than 1, estimating first and judging whether an answer is reasonable, finding a missing addend, and word problems on a trail map and in recipes.',
 'This is the standard written method for adding mixed numbers; the rest of the unit leans on it.',
 [('Add mixed numbers with unlike denominators', 'source'),
  ('Estimate a sum of mixed numbers and use it to check an answer', 'source'),
  ('Find a missing addend in an equation with mixed numbers', 'source'),
  ('Solve word problems by adding mixed numbers', 'source')],
 NOTE % 8 + 'Every wrong option on a worked sum comes from a named slip: adding tops and bottoms, adding numerators over the bigger denominator without renaming, renaming the fraction sum without carrying the whole, or adding a whole the fractions never made.',
 ('Estimate, rename, add, trade, and compare with your estimate.', 12),
 graphs={1: {'table': {'title': 'Finding the least common denominator of 6 and 8',
                       'head': ['Count by 8', 'Does 6 divide it?'],
                       'rows': [['8', 'no'], ['16', 'no'], ['24', 'yes']],
                       'hl': [[2, 0], [2, 1]],
                       'note': '24 is the least common denominator.'}}})

# ══ Lesson 9 · Model subtracting mixed numbers ════════════════════════════════
use('3 1/2', '1 1/6'); use('4 5/8', '1 3/8'); use('4 1/6', '2 2/3'); use('3 1/5', '2 3/5')
use('6 1/4', '2 5/8'); use('3 3/4', '5 1/8'); use('6 2/5', '3 4/5'); use('1 7/10', '4 1/2'); use('4 2/3', '6 1/4')
NEED = [('5 1/3', '2 3/4'), ('5 3/4', '2 1/3'), ('6 5/6', '4 1/2'), ('7 2/3', '3 1/6')]
assert [i for i, (a, b) in enumerate(NEED) if val(a) % 1 < val(b) % 1] == [0]
for a, b in NEED: use(a, b)

L9 = [
 (1, 'Which subtraction needs 1 whole renamed as fraction pieces?',
  opts4(['%s %s %s' % (NEED[0][0], MINUS, NEED[0][1]), '%s %s %s' % (NEED[1][0], MINUS, NEED[1][1]),
         '%s %s %s' % (NEED[2][0], MINUS, NEED[2][1]), '%s %s %s' % (NEED[3][0], MINUS, NEED[3][1])]), 0,
  'Rename each pair of fractions with a common denominator and compare.',
  ['1/3 is 4/12 and 3/4 is 9/12: 4/12 is less than 9/12.', '3/4 is more than 1/3, 5/6 is more than 1/2, and 2/3 is more than 1/6.',
   'Only 5 1/3 %s 2 3/4 takes away more of a fraction than it has.' % MINUS],
  '**5 1/3 %s 2 3/4.** 1/3 is less than 3/4, so a whole has to be broken into twelfths first. In the others, the first fraction is already the bigger one.' % MINUS,
  'Rename when the fraction you take away is bigger than the one you have.'),
 (1, 'In a model of 4 1/5, you break 1 whole into fifths so you can take some away. What does the model show now?',
  opts4(['3 wholes and 6/5', '4 wholes and 6/5', '3 wholes and 1/5', '3 wholes and 5/5']), 0,
  'One whole leaves the wholes and joins the fifths as 5/5.',
  ['Breaking 1 whole leaves 3 wholes.', 'That whole becomes 5/5.', eq('5/5', '+', '1/5', '6/5') + '.', 'So the model shows 3 wholes and 6/5.'],
  '**3 wholes and 6/5.** The value has not changed: it is still 4 1/5. Keeping 4 wholes double-counts the broken one; 3 and 1/5 or 3 and 5/5 lose pieces.',
  'Renaming moves a whole into the fraction part. Nothing is lost.'),
 (1, 'Ravi walks 3 3/4 miles and Gwen walks 5 1/8 miles. Which tells how much farther Gwen walks?',
  opts4(['5 1/8 %s 3 3/4' % MINUS, '3 3/4 %s 5 1/8' % MINUS, '5 1/8 + 3 3/4', '5 3/4 %s 3 1/8' % MINUS]), 0,
  '"How much farther" compares two distances.',
  ['Gwen walks farther, so start with her distance.', 'Take away Ravi\'s distance.', 'So the expression is 5 1/8 %s 3 3/4.' % MINUS,
   eq('5 1/8', MINUS, '3 3/4', '1 3/8') + ' miles.'],
  '**5 1/8 %s 3 3/4.** Start with the larger distance and subtract the smaller. Adding gives the total; swapping the fractions between the numbers changes both distances.' % MINUS,
  '"How much farther" means subtract the smaller from the larger.'),
 (1, 'Pia found 6 1/4 %s 2 5/8 = 3 5/8. Which addition checks her answer?' % MINUS,
  opts4(['3 5/8 + 2 5/8 = 6 1/4', '3 5/8 + 6 1/4 = 2 5/8', '6 1/4 + 2 5/8 = 3 5/8', '2 5/8 + 6 1/4 = 3 5/8']), 0,
  'Add the difference to the number that was taken away.',
  ['The difference plus the part taken away gives back the start.', eq('5/8', '+', '5/8', '10/8') + ', which is 1 2/8.',
   eq('3 5/8', '+', '2 5/8', '6 1/4') + '.', 'It matches, so her answer is right.'],
  '**3 5/8 + 2 5/8 = 6 1/4.** Adding the difference to what was taken away rebuilds the starting number. The other sentences add the wrong pair.',
  'Check subtraction by adding back.'),
 worked(2, MINUS, '5 1/4', '2 5/6', [S_flip, S_keep, S_ten],
        'Twelfths: 1/4 is 3/12 and 5/6 is 10/12. Is 3/12 enough?', 'Rename a whole when the top fraction is too small.'),
 worked(2, MINUS, '4 2/5', '1 7/10', [S_flip, S_keep, S_add],
        '2/5 is 4/10. Can you take 7/10 from it?', 'Break a whole into tenths when you run short.'),
 worked(2, MINUS, '6 3/4', '2 1/6', [S_add, S_anyway, S_bigden],
        'Twelfths: is 9/12 enough to take 2/12 from?', 'Only rename a whole when you need to.'),
 worked(2, MINUS, '7 1/8', '4 1/2', [S_flip, S_keep, S_ten],
        '1/2 is 4/8. Is 1/8 enough?', 'A whole is 8/8 here, not 10/8.'),
 story(2, 'A ribbon is 4 1/6 feet long. Mia cuts off 2 3/4 feet for a bow. How much ribbon is left?',
       MINUS, '4 1/6', '2 3/4', ('foot', 'feet'), [S_flip, S_keep, S_add],
       'Twelfths: 1/6 is 2/12 and 3/4 is 9/12.', '"Left" means subtract what was cut off.'),
 story(2, 'A sunflower grew 8 1/10 inches in May and 5 4/5 inches in June. How much more did it grow in May?',
       MINUS, '8 1/10', '5 4/5', ('inch', 'inches'), [S_flip, S_keep, S_add],
       '4/5 is 8/10. Is 1/10 enough?', '"How much more" compares by subtracting.'),
 worked(3, MINUS, '5 1/6', '4 3/4', [S_flip, S_keep, S_add],
        'The whole numbers are 1 apart, so the answer may be less than 1.', 'After renaming, the wholes can cancel out completely.'),
 (3, 'Zoe models 6 2/5 %s 3 4/5. She crosses out 3 wholes, then says 4/5 cannot come out of 2/5, so she takes 2/5 from 4/5 and writes 3 2/5. What should she do instead?' % MINUS,
  opts4(['Break 1 whole into fifths: 2 7/5 %s 4/5 leaves 2 3/5' % MINUS,
         'Nothing: fractions always subtract the smaller from the larger',
         'Add the 4/5 instead, so the answer is 4 1/5',
         'Break 1 whole into tenths, so the answer is 2 8/10']), 0,
  'Fractions must come out of the number you start with, in order.',
  ['6 2/5 becomes 5 7/5 when 1 whole is broken into fifths.', eq('7/5', MINUS, '4/5', '3/5') + '.',
   eq('5', MINUS, '3', '2') + '.', 'So ' + eq('6 2/5', MINUS, '3 4/5', '2 3/5') + '.'],
  '**Break a whole into fifths.** Taking 2/5 from 4/5 subtracts the wrong way round and gives an answer 4/5 too big. The pieces must be fifths, not tenths.',
  'Never swap the fractions; rename a whole instead.'),
 (3, 'Count up on a number line from 1 7/10 to 4 1/2. How far is it?',
  opts4(['2 4/5', '3 1/5', '3 4/5', '6 1/5']), 0,
  'Jump to the next whole number, then to 4, then the last piece.',
  ['From 1 7/10 to 2 is 3/10.', 'From 2 to 4 is 2.', 'From 4 to 4 1/2 is 5/10.',
   eq('2 3/10', '+', '5/10', '2 8/10') + ', which is 2 4/5.'],
  '**2 4/5.** Counting up finds 4 1/2 %s 1 7/10 without renaming. 3 1/5 subtracts 5/10 from 7/10 instead; 3 4/5 forgets that a whole was broken; 6 1/5 adds.' % MINUS,
  'Counting up is subtraction without the renaming.'),
 (3, 'Ava\'s kite string is 12 1/3 yards and Ben\'s is 9 7/9 yards. Ben says the difference is 3 4/9 yards, because 7/9 %s 3/9 = 4/9. What is the real difference?' % MINUS,
  opts4(['2 5/9 yards', '3 4/9 yards', '3 5/9 yards', '22 1/9 yards']), 0,
  '1/3 is 3/9. Is 3/9 enough to take 7/9 from?',
  ['1/3 is 3/9, which is less than 7/9.', 'Rename: 12 3/9 becomes 11 12/9.', eq('12/9', MINUS, '7/9', '5/9') + '.',
   eq('11', MINUS, '9', '2') + '.', 'So ' + eq('12 1/3', MINUS, '9 7/9', '2 5/9') + ' yards.'],
  '**2 5/9 yards.** Ben subtracted the fractions the wrong way round. 3 5/9 breaks a whole but never takes it away; 22 1/9 adds the strings.',
  'Subtract the fraction you are taking away, from the one you have.'),
 (3, 'Carla walks 4 2/3 miles and Dina walks 6 1/4 miles. Who walks farther, and by how much?',
  opts4(['Dina, by 1 7/12 miles', 'Dina, by 2 5/12 miles', 'Carla, by 1 7/12 miles', 'Dina, by 10 11/12 miles']), 0,
  'Compare the whole numbers first, then subtract.',
  ['6 1/4 is more than 4 2/3, so Dina walks farther.', 'Twelfths: 1/4 is 3/12, 2/3 is 8/12.', 'Rename 6 3/12 as 5 15/12.',
   eq('15/12', MINUS, '8/12', '7/12') + ' and ' + eq('5', MINUS, '4', '1') + '.', 'So ' + eq('6 1/4', MINUS, '4 2/3', '1 7/12') + ' miles.'],
  '**Dina, by 1 7/12 miles.** 2 5/12 subtracts the smaller fraction from the larger; 10 11/12 is the total, not the difference.',
  'Name who, then say how much.'),
]

go(9, 'Model Subtracting Mixed Numbers', [
 ('Model the starting number',
  '**Model only the number you subtract from, then cross out the amount you take away.**\n'
  '• What is left is the difference.',
  'Build one number, take part away.'),
 ('Same-size pieces',
  '**Rename both fractions with a common denominator first: 3 1/2 − 1 1/6 becomes 3 3/6 − 1 1/6.**',
  'Match the strips before you cross out.'),
 ('No renaming needed',
  '**If the first fraction is the bigger one, subtract the fractions, then the wholes.**\n'
  '• 4 5/8 − 1 3/8 = 3 2/8, which is 3 1/4.',
  'Enough pieces? Just take them.'),
 ('Rename 1 whole',
  '**If you need to take away more of a fraction than you have, break 1 whole into fraction pieces.**\n'
  '• 3 1/4 becomes 2 5/4.\n'
  '• The value stays the same.',
  'One whole is a full set of pieces.'),
 ('Never swap the fractions',
  '**Always subtract the fraction you take away from the fraction you have, even when it is smaller.**\n'
  '• Swapping them makes the answer too big.',
  'Top minus bottom, in order.'),
 ('Count up on a number line',
  '**To find 4 1/6 − 2 2/3, count up from 2 2/3: 1/3 to reach 3, 1 more to reach 4, then 1/6.**\n'
  '• 1/3 + 1 + 1/6 is 1 1/2.',
  'Jump to whole numbers first.'),
 ('A difference less than 1',
  '**When the whole numbers are 1 apart and you rename, the answer can be less than 1.**\n'
  '• 3 1/5 − 2 3/5 = 3/5.',
  'Wholes can cancel out.'),
 ('How much farther or longer',
  '**"How much farther" or "how much longer" means subtract the smaller amount from the larger.**',
  'Compare means subtract.'),
 ('Check by adding',
  '**Add the difference to the amount you took away; you should get the number you started with.**\n'
  '• 6 1/4 − 2 5/8 = 3 5/8, and 3 5/8 + 2 5/8 = 6 1/4.',
  'Add back to check.'),
], L9,
 'Lesson 7-9 practice pages: modeling the difference of two mixed numbers with fraction strips, deciding when 1 whole must be renamed as fraction pieces, crossing out the amount subtracted, and word problems comparing distances and lengths.',
 'The model shows what renaming a whole really means, which is the step most subtraction mistakes skip.',
 [('Model subtraction of mixed numbers with fraction strips', 'source'),
  ('Decide when to rename 1 whole as fraction pieces', 'source'),
  ('Subtract mixed numbers with unlike denominators', 'source'),
  ('Solve comparison word problems by subtracting', 'source')],
 NOTE % 9 + 'Every wrong option on a worked difference comes from a named slip: subtracting the smaller fraction from the larger instead of renaming, renaming a whole but never taking 1 from the whole number, renaming the whole as 10 pieces, or adding instead of subtracting.',
 ('Build the first number, rename a whole if you run short, cross out, and count what is left.', 12),
 graphs={3: {'table': {'title': 'Renaming 1 whole in 5 1/4 − 2 5/6',
                       'head': ['', 'Wholes', 'Twelfths'],
                       'rows': [['5 1/4', '5', '3'], ['Rename 1 whole', '4', '3 + 12 = 15'],
                                ['Take away 2 5/6', '2', '10'], ['Left', '2', '5']],
                       'rowHead': True, 'hl': [[3, 1], [3, 2]],
                       'note': 'So the difference is 2 5/12.'}}})

# ══ Lesson 10 · Subtract mixed numbers ════════════════════════════════════════
use('5 1/4', '2 3/4'); use('6 1/5', '1'); use('7', '2 1/6'); use('8 5/6', '3 1/8'); use('2 3/7', '1 2/7')
use('7 2/9', '5/9'); use('9', '3 5/7'); use('9 1/8', '3 5/6'); use('8 1/3', '2 3/4')
use('8 1/4', '3 5/8'); use('12 1/5', '6 3/4'); use('8 1/6', '3 3/4'); use('2 5/6', '4 3/8')
GD = [('9 1/4', '3 5/6'), ('8 7/8', '2 3/4'), ('10 1/3', '4 1/2'), ('7 5/6', '1 1/2')]
diffs = [val(a) - val(b) for a, b in GD]
assert diffs.index(max(diffs)) == 3 and diffs.count(max(diffs)) == 1
for a, b in GD: use(a, b)
assert rnd('9 1/8') - rnd('3 5/6') == 5

L10 = [
 (1, 'You want to take 5/9 away from 7 2/9. How do you rename 7 2/9 first?',
  opts4(['6 11/9', '7 11/9', '6 12/9', '6 2/9']), 0,
  'Take 1 from the 7 and add it to the fraction as 9/9.',
  ['2/9 is less than 5/9, so rename 1 whole.', '7 becomes 6.', eq('9/9', '+', '2/9', '11/9') + '.', 'So 7 2/9 becomes 6 11/9.'],
  '**6 11/9.** It is still worth 7 2/9. 7 11/9 forgets to take the whole away; 6 12/9 renames the whole as 10 ninths; 6 2/9 takes the whole and loses it.',
  'One whole out, a full set of pieces in.'),
 (1, 'To find 9 %s 3 5/7, how do you rename the 9?' % MINUS,
  opts4(['8 7/7', '9 7/7', '8 10/7', '8 5/7']), 0,
  'Take 1 whole and write it as sevenths.',
  ['There is no fraction in 9 to take 5/7 from.', 'Take 1 whole: 9 becomes 8.', 'That whole is 7/7, so 9 is 8 7/7.',
   'So rename 9 as 8 7/7, and ' + eq('9', MINUS, '3 5/7', '5 2/7') + '.'],
  '**8 7/7.** One whole becomes 7 sevenths. 9 7/7 adds a whole that was never there; 8 10/7 uses 10 pieces for a whole; 8 5/7 copies the fraction being taken away.',
  'A whole number has a hidden fraction: a full set of pieces.'),
 (1, 'Which is the best whole-number estimate of 9 1/8 %s 3 5/6?' % MINUS,
  opts4(['5', '6', '13', '4']), 0,
  'Round each mixed number to the nearest whole number first.',
  ['9 1/8 rounds to 9.', '3 5/6 rounds to 4.', 'About ' + eq('9', MINUS, '4', '5') + '.'],
  '**5.** 9 minus 4. 6 subtracts only the whole numbers, 13 adds, and 4 rounds 9 1/8 down to 8, which is farther from it than 9.',
  'Round to the nearest whole, then subtract.'),
 (1, 'Which addition checks that 8 1/3 %s 2 3/4 = 5 7/12?' % MINUS,
  opts4(['5 7/12 + 2 3/4 = 8 1/3', '5 7/12 + 8 1/3 = 2 3/4', '8 1/3 + 2 3/4 = 5 7/12', '2 3/4 + 8 1/3 = 5 7/12']), 0,
  'The difference plus what was taken away gives the start.',
  ['Add the difference, 5 7/12, to the part taken away, 2 3/4.', '3/4 is 9/12, and ' + eq('7/12', '+', '9/12', '16/12') + '.',
   eq('5 7/12', '+', '2 3/4', '8 1/3') + '.'],
  '**5 7/12 + 2 3/4 = 8 1/3.** Adding back rebuilds the starting number. The others add the wrong pair, so their sums cannot match.',
  'Check every subtraction by adding back.'),
 worked(2, MINUS, '9 1/6', '3 3/8', [S_flip, S_keep, S_ten],
        'Twenty-fourths: 1/6 is 4/24 and 3/8 is 9/24.', 'Rename when the first fraction is too small.', est=True),
 worked(2, MINUS, '6', '2 4/9', [S_copy, S_ten, S_wholes],
        'Rename 6 as 5 and a full set of ninths.', 'A whole number still needs a fraction to take from.'),
 worked(2, MINUS, '10 2/5', '4 2/3', [S_flip, S_keep, S_ten],
        'Fifteenths: 2/5 is 6/15 and 2/3 is 10/15.', 'A whole is 15/15 here.', est=True),
 worked(2, MINUS, '11 5/12', '7 1/3', [S_add, S_anyway, S_bigden],
        'Twelfths: 1/3 is 4/12. Is 5/12 enough?', 'Rename only when you need to.'),
 worked(2, MINUS, '7 3/10', '2 9/10', [S_flip, S_keep, S_add],
        'Same denominators, but is 3/10 enough to take 9/10 from?', 'Simplify the fraction part at the end.', simplest=True),
 story(2, 'A water cooler held 5 1/3 gallons before practice. After practice, 2 7/8 gallons are left. How much did the team drink?',
       MINUS, '5 1/3', '2 7/8', ('gallon', 'gallons'), [S_flip, S_keep, S_add],
       'Twenty-fourths: 1/3 is 8/24 and 7/8 is 21/24.', 'What was there minus what is left is what was used.', est=True),
 (2, 'What number makes 8 1/4 %s ? = 3 5/8 true?' % MINUS,
  opts4(['4 5/8', '11 7/8', '5 3/8', '5 5/8']), 0,
  'The missing number is the difference between 8 1/4 and 3 5/8.',
  ['The missing number is 8 1/4 − 3 5/8.', '1/4 is 2/8, which is less than 5/8, so rename: 7 10/8.',
   eq('10/8', MINUS, '5/8', '5/8') + ' and ' + eq('7', MINUS, '3', '4') + '.',
   'Check: ' + eq('8 1/4', MINUS, '4 5/8', '3 5/8') + '.'],
  '**4 5/8.** 11 7/8 adds; 5 3/8 subtracts the fractions the wrong way round; 5 5/8 renames a whole but never takes it from the 8.',
  'Subtract to find a missing number in a subtraction, then check it.'),
 (3, 'Lu says 12 1/5 %s 6 3/4 = 6 9/20. Is that reasonable?' % MINUS,
  opts4(['No: about 12 %s 7 = 5, and the exact answer is 5 9/20' % MINUS, 'Yes: 12 %s 6 = 6, so 6 and a bit is right' % MINUS,
         'Yes: anything between 5 and 7 is close enough', 'No: the answer must be less than 5']), 0,
  'Round each number to the nearest whole first.',
  ['Estimate: about ' + eq('12', MINUS, '7', '5') + '.', 'Twentieths: 1/5 is 4/20 and 3/4 is 15/20, so rename 12 4/20 as 11 24/20.',
   eq('24/20', MINUS, '15/20', '9/20') + ' and ' + eq('11', MINUS, '6', '5') + '.', 'Lu renamed a whole but never took 1 from the 12.'],
  '**No.** The exact answer is 5 9/20, close to the estimate of 5. Lu kept the 12 after borrowing from it.',
  'If the answer is a whole away from the estimate, look for a lost whole.'),
 (3, 'Kim works out 8 1/6 %s 3 3/4 and gets 5 7/12. What went wrong?' % MINUS,
  opts4(['She took 2/12 from 9/12 instead of renaming; the answer is 4 5/12',
         'She forgot to take 1 from the 8; the answer is 5 5/12',
         'She added instead of subtracting; the answer is 11 11/12',
         'Nothing went wrong; 5 7/12 is right']), 0,
  'Twelfths: is 2/12 enough to take 9/12 from?',
  ['1/6 is 2/12 and 3/4 is 9/12.', '2/12 is too small, so 8 2/12 becomes 7 14/12.', eq('14/12', MINUS, '9/12', '5/12') + ' and ' + eq('7', MINUS, '3', '4') + '.',
   'So ' + eq('8 1/6', MINUS, '3 3/4', '4 5/12') + '. Kim\'s 7/12 is 9/12 − 2/12, the wrong way round.'],
  '**She subtracted the fractions the wrong way round.** The answer is 4 5/12. 9/12 − 2/12 = 7/12 is the giveaway.',
  'A flipped subtraction leaves a whole too many.'),
 (3, 'Which subtraction has the greatest difference?',
  opts4(['%s %s %s' % (GD[3][0], MINUS, GD[3][1]), '%s %s %s' % (GD[0][0], MINUS, GD[0][1]),
         '%s %s %s' % (GD[1][0], MINUS, GD[1][1]), '%s %s %s' % (GD[2][0], MINUS, GD[2][1])]), 0,
  'Work out each difference, or compare them carefully.',
  [eq(GD[0][0], MINUS, GD[0][1], mx(diffs[0])) + '.', eq(GD[1][0], MINUS, GD[1][1], mx(diffs[1])) + '.',
   eq(GD[2][0], MINUS, GD[2][1], mx(diffs[2])) + '.', eq(GD[3][0], MINUS, GD[3][1], mx(diffs[3])) + ', the greatest.'],
  '**%s %s %s.** It is %s; the others are %s, %s and %s.' % (GD[3][0], MINUS, GD[3][1], mx(diffs[3]), mx(diffs[0]), mx(diffs[1]), mx(diffs[2])),
  'The whole numbers alone can mislead; finish the fractions.'),
 (3, 'What number makes ? %s 4 3/8 = 2 5/6 true?' % MINUS,
  opts4(['7 5/24', '1 13/24', '6 5/24', '6 4/7']), 0,
  'Undo the subtraction: add 4 3/8 back to 2 5/6.',
  ['The missing number is 2 5/6 + 4 3/8.', 'Twenty-fourths: 5/6 is 20/24 and 3/8 is 9/24.', eq('20/24', '+', '9/24', '29/24') + ', which is 1 5/24.',
   eq('2 5/6', '+', '4 3/8', '7 5/24') + '.', 'Check: ' + eq('7 5/24', MINUS, '4 3/8', '2 5/6') + '.'],
  '**7 5/24.** 1 13/24 subtracts instead of adding back; 6 5/24 drops the traded whole; 6 4/7 adds tops and bottoms.',
  'The number you start from is the biggest one in a subtraction.'),
]
assert val('8 1/4') - val('3 5/8') == val('4 5/8') and S_flip('8 1/4', '3 5/8') == val('5 3/8') and S_keep('8 1/4', '3 5/8') == val('5 5/8')
assert val('2 5/6') - val('4 3/8') < 0 and val('4 3/8') - val('2 5/6') == val('1 13/24')
assert A_nocarry('2 5/6', '4 3/8') == val('6 5/24') and A_across('2 5/6', '4 3/8') == val('6 4/7')
assert S_keep('12 1/5', '6 3/4') == val('6 9/20') and S_flip('8 1/6', '3 3/4') == val('5 7/12')

go(10, 'Subtract Mixed Numbers', [
 ('Subtracting mixed numbers',
  '**Rename with a common denominator, rename 1 whole if you need to, subtract the fractions, then subtract the whole numbers.**',
  'Rename, rename, subtract, subtract.'),
 ('Renaming a whole',
  '**Take 1 from the whole number and add it to the fraction as a full set of pieces: 5 1/4 becomes 4 5/4.**',
  'One whole = 4/4, 6/6, 12/12...'),
 ('Whole number minus a mixed number',
  '**Rename the whole number as one less and a full set of pieces: 7 becomes 6 6/6.**\n'
  '• 7 − 2 1/6 = 4 5/6.',
  'A whole number has a hidden fraction.'),
 ('Estimate first',
  '**Round each mixed number to the nearest whole and subtract.**\n'
  '• 8 5/6 − 3 1/8 is about 9 − 3 = 6.',
  'Nearest whole, then subtract.'),
 ('Check by adding',
  '**The difference plus the amount taken away equals the number you started with.**',
  'Add back to check.'),
 ('Slip: flipping the fractions',
  '**Never subtract the fractions the wrong way round; rename a whole instead.**\n'
  '• In 5 1/4 − 2 3/4, 3/4 − 1/4 is the wrong subtraction.',
  'Top minus bottom, always.'),
 ('Slip: the lost whole',
  '**After you rename, the whole number is one less: 6 1/5 becomes 5 6/5, not 6 6/5.**',
  'A whole moved; the whole number shrinks.'),
 ('Missing numbers',
  '**In a − ? = c, find ? as a − c. In ? − b = c, find ? as c + b.**\n'
  '• Check by putting the number back in.',
  'Undo, then check.'),
 ('Simplest form',
  '**Simplify the fraction part at the end: 3 6/8 becomes 3 3/4.**',
  'Look for a common factor.'),
], L10,
 'Lesson 7-10 practice pages: subtracting mixed numbers with unlike denominators, renaming a whole to subtract, subtracting a mixed number from a whole number, estimating first and judging whether an answer is reasonable, finding missing numbers, and comparison word problems with weights and lengths.',
 'This is the written method for subtracting mixed numbers; renaming a whole is the step that decides most answers.',
 [('Subtract mixed numbers with unlike denominators', 'source'),
  ('Rename a whole number or a mixed number to subtract', 'source'),
  ('Estimate a difference and use it to judge an answer', 'source'),
  ('Find a missing number in a subtraction equation', 'source')],
 NOTE % 10 + 'Every wrong option on a worked difference comes from a named slip: subtracting the fractions the wrong way round, renaming without taking 1 from the whole number, renaming a whole as 10 pieces, bringing the fraction down in a whole-number subtraction, or adding instead.',
 ('Estimate, rename a whole if you are short, subtract, and check by adding back.', 12),
 graphs={1: {'table': {'title': 'Renaming 1 whole',
                       'head': ['Number', 'Renamed'],
                       'rows': [['5 1/4', '4 5/4'], ['3 2/5', '2 7/5'], ['7', '6 6/6'], ['9 1/8', '8 9/8']],
                       'note': 'Each pair is the same amount.'}}})

# ══ Lesson 11 · Solve problems ════════════════════════════════════════════════
use('2 1/2', '1 3/4'); use('6', '4 1/4'); use('3 1/2', '1 1/4'); use('4 3/4', '2 1/3'); use('5 1/2', '2 1/3')
use('3 2/3', '5 1/4'); use('5 1/4', '2 1/2'); use('4 3/4', '1 1/2'); use('1 1/2', '2 1/8')
use('5 7/8', '2 1/6'); use('8 1/24', '3 1/4')
use('2 3/8', '1 1/4'); use('3 5/8', '2 5/6')
use('6 2/3', '1 1/4'); use('1 1/4', '2 5/6'); use('6 2/3', '4 1/12')
use('4 1/2', '7 1/5'); use('7 1/5', '3 3/4'); use('4 1/2', '3 9/20')
use('2 3/4', '3 5/8'); use('6 3/8', '4 1/2'); use('10', '3 1/3'); use('3 1/3', '2 5/6'); use('10', '6 1/6')
use('7 1/4', '4 5/6'); use('9 1/2', '3 3/4'); use('3 3/4', '5 2/3')
use('1 5/6', '2 1/4'); use('4 1/12', '3/4'); use('12', '2 3/4'); use('2 3/4', '3 2/3'); use('12', '6 5/12')
use('8 1/2', '2 1/4'); use('2 1/4', '3 1/3'); use('8 1/2', '5 7/12')
BLANK = '2 3/4'
TRUE = [('5 1/6', MINUS, '2 5/12'), ('+', '1 1/3', '4 1/6'), ('6 1/2', MINUS, '4 1/4'), ('+', '3 1/8', '6 7/8')]
ok = [val('5 1/6') - val(BLANK) == val('2 5/12'), val(BLANK) + val('1 1/3') == val('4 1/6'),
      val('6 1/2') - val(BLANK) == val('4 1/4'), val(BLANK) + val('3 1/8') == val('6 7/8')]
assert ok == [True, False, False, False], ok
for p in [('5 1/6', BLANK), (BLANK, '1 1/3'), ('6 1/2', BLANK), (BLANK, '3 1/8')]: use(*p)
# Two-step worked items, each checked step by step.
def two(lv, stem, ans, slips, hint, steps, tip, u=None):
    """A two-step item. Its steps are written with eq(), so every step is
    asserted. slips: list of (value, name), each a different value."""
    vals = [v for v, _ in slips]
    distinct(ans, vals)
    opts = [unit(ans, u)] + [unit(v, u) for v in vals]
    main = '**%s.** The wrong answers come from real slips: %s.' % (
        opts[0], '; '.join('%s is %s' % (o, nm) for o, (_, nm) in zip(opts[1:], slips)))
    return (lv, stem, opts, 0, hint, steps, main, tip)

r1 = val('2 3/8') + val('1 1/4'); r2 = r1 - val('2 5/6'); assert r1 == val('3 5/8') and r2 == Fr(19, 24)
r3 = val('1 1/4') + val('2 5/6'); r4 = val('6 2/3') - r3; assert r3 == val('4 1/12') and r4 == val('2 7/12')
r5 = val('7 1/5') - val('3 3/4'); r6 = val('4 1/2') + r5; assert r5 == val('3 9/20') and r6 == val('7 19/20')
c1 = val('2 3/4') + val('3 5/8'); c2 = c1 - val('4 1/2'); assert c1 == val('6 3/8') and c2 == val('1 7/8')
z1 = val('3 1/3') + val('2 5/6'); z2 = 10 - z1; assert z1 == val('6 1/6') and z2 == val('3 5/6')
g1 = val('3 3/4') + val('5 2/3'); assert g1 == val('9 5/12') and val('9 1/2') - g1 == Fr(1, 12)
i1 = val('1 5/6') + val('2 1/4'); i2 = i1 - Fr(3, 4); assert i1 == val('4 1/12') and i2 == val('3 1/3')
k1 = val('2 3/4') + val('3 2/3'); k2 = 12 - k1; assert k1 == val('6 5/12') and k2 == val('5 7/12')
e1 = val('5 7/8') + val('2 1/6'); e2 = e1 - val('3 1/4'); assert e1 == val('8 1/24') and e2 == val('4 19/24')
assert (rnd('5 7/8') + rnd('2 1/6')) - rnd('3 1/4') == 5 and abs(e2 - 5) < Fr(1, 2)

L11 = [
 (1, 'Ella had 7 1/2 yards of rope and used some for a swing. Which operation finds how much rope is left?',
  opts4(['Subtraction: the amount used comes off the 7 1/2 yards', 'Addition: the rope used joins the rope she had',
         'Addition: "left" always means put together', 'Neither: you cannot tell without a picture']), 0,
  'Is the rope getting longer or shorter?',
  ['She starts with 7 1/2 yards.', 'Some is used, so the amount gets smaller.', 'Finding what is left after some is used is subtraction.'],
  '**Subtraction.** Using some of an amount takes it away, so subtract the amount used from the amount she started with.',
  '"Left" or "remaining" usually means subtract.'),
 (1, 'In 3 2/3 + (5 1/4 %s 2 1/2), which step comes first?' % MINUS,
  opts4(['Subtract 2 1/2 from 5 1/4, because it is in the parentheses', 'Add 3 2/3 and 5 1/4, because addition comes first',
         'Add all three numbers, then take away 2 1/2', 'Subtract 3 2/3 from 5 1/4, because it is bigger']), 0,
  'Parentheses mark the work that happens first.',
  ['The parentheses hold 5 1/4 − 2 1/2.', 'Do that first: ' + eq('5 1/4', MINUS, '2 1/2', '2 3/4') + '.',
   'Then ' + eq('3 2/3', '+', '2 3/4', '6 5/12') + '.'],
  '**The subtraction in the parentheses.** Work inside parentheses always comes first; then add 3 2/3.',
  'Parentheses first, then the rest.'),
 (1, 'A jar holds 4 3/4 cups. Two friends pour in 1 1/2 cups and 2 1/8 cups. Which expression finds how much more the jar can hold?',
  opts4(['4 3/4 %s (1 1/2 + 2 1/8)' % MINUS, '(4 3/4 %s 1 1/2) + 2 1/8' % MINUS, '4 3/4 + 1 1/2 + 2 1/8', '1 1/2 + 2 1/8 %s 4 3/4' % MINUS]), 0,
  'First find how much is in the jar, then compare with what it holds.',
  ['The friends pour in 1 1/2 + 2 1/8 cups in all.', eq('1 1/2', '+', '2 1/8', '3 5/8') + '.',
   'Space left is 4 3/4 minus that: ' + eq('4 3/4', MINUS, '3 5/8', '1 1/8') + ' cups.'],
  '**4 3/4 %s (1 1/2 + 2 1/8).** Add what was poured in, then subtract from what the jar holds. The jar has 1 1/8 cups of space left.' % MINUS,
  'Group the amounts that belong together in parentheses.'),
 (1, 'Which is the best whole-number estimate of (5 7/8 + 2 1/6) %s 3 1/4?' % MINUS,
  opts4(['5', '4', '11', '1']), 0,
  'Round each number to the nearest whole, then follow the same steps.',
  ['5 7/8 rounds to 6, 2 1/6 to 2, 3 1/4 to 3.', 'About ' + eq('6', '+', '2', '8') + '.', 'About ' + eq('8', MINUS, '3', '5') + '.'],
  '**5.** (6 + 2) %s 3 = 5. 4 uses only the whole numbers (5 + 2 %s 3), 11 adds all three, and 1 subtracts both from 6.' % (MINUS, MINUS),
  'Estimate with the same steps the problem uses.'),
 two(2, 'What is (2 3/8 + 1 1/4) %s 2 5/6?' % MINUS, r2,
     [(S_flip(mx(r1), '2 5/6'), 'subtracting the fractions the wrong way round in the second step'),
      (r1 + val('2 5/6'), 'adding all three numbers'),
      (r1, 'stopping after the parentheses')],
     'Add inside the parentheses, then subtract 2 5/6.',
     ['Parentheses first: ' + eq('2 3/8', '+', '1 1/4', '3 5/8') + '.', 'Twenty-fourths: 5/8 is 15/24 and 5/6 is 20/24.',
      '15/24 is too small, so 3 15/24 becomes 2 39/24.', eq('39/24', MINUS, '20/24', '19/24') + ' and ' + eq('2', MINUS, '2', '0') + '.',
      'So ' + eq('3 5/8', MINUS, '2 5/6', '19/24') + '.'],
     'A two-step answer can be less than 1.'),
 two(2, 'What is 6 2/3 %s (1 1/4 + 2 5/6)?' % MINUS, r4,
     [(val('6 2/3') - val('1 1/4') + val('2 5/6'), 'ignoring the parentheses: subtracting 1 1/4, then adding 2 5/6'),
      (val('6 2/3') + r3, 'adding all three numbers'),
      (r3, 'stopping after the parentheses')],
     'Add 1 1/4 and 2 5/6 first.',
     ['Parentheses first: ' + eq('1 1/4', '+', '2 5/6', '4 1/12') + '.', 'Twelfths: 6 2/3 is 6 8/12.',
      eq('8/12', MINUS, '1/12', '7/12') + ' and ' + eq('6', MINUS, '4', '2') + '.', 'So ' + eq('6 2/3', MINUS, '4 1/12', '2 7/12') + '.'],
     'Without the parentheses, the answer changes.'),
 two(2, 'What is 4 1/2 + (7 1/5 %s 3 3/4)?' % MINUS, r6,
     [(val('4 1/2') + S_flip('7 1/5', '3 3/4'), 'subtracting the fractions the wrong way round inside the parentheses'),
      (val('4 1/2') + val('7 1/5') + val('3 3/4'), 'adding all three numbers'),
      (r5, 'stopping after the parentheses')],
     'Subtract inside the parentheses first.',
     ['Twentieths: 1/5 is 4/20 and 3/4 is 15/20, so 7 4/20 becomes 6 24/20.', 'Parentheses first: ' + eq('7 1/5', MINUS, '3 3/4', '3 9/20') + '.',
      'Then 1/2 is 10/20: ' + eq('9/20', '+', '10/20', '19/20') + '.', 'So ' + eq('4 1/2', '+', '3 9/20', '7 19/20') + '.'],
     'Rename in the first step, then add.'),
 two(2, 'Noah has a 2 3/4 pound bag and a 3 5/8 pound bag of clay. He uses 4 1/2 pounds for a pot. How much clay is left?', c2,
     [(S_flip(mx(c1), '4 1/2'), 'subtracting the fractions the wrong way round'),
      (c1 + val('4 1/2'), 'adding all three amounts'),
      (c1, 'finding the total and stopping')],
     'Add the two bags first, then subtract what he used.',
     ['Total clay: ' + eq('2 3/4', '+', '3 5/8', '6 3/8') + ' pounds.', '1/2 is 4/8, and 3/8 is too small, so 6 3/8 becomes 5 11/8.',
      eq('11/8', MINUS, '4/8', '7/8') + ' and ' + eq('5', MINUS, '4', '1') + '.', 'So ' + eq('6 3/8', MINUS, '4 1/2', '1 7/8') + ' pounds are left.'],
     'Two steps: find the total, then take away.', u=('pound', 'pounds')),
 two(2, 'A path is 10 miles long. Zara runs 3 1/3 miles and walks 2 5/6 miles. How much farther does she have to go?', z2,
     [(10 - 6 + val('1/6'), 'bringing the fraction down instead of subtracting it'),
      (10 + z1, 'adding instead of subtracting'),
      (z1, 'finding how far she has gone and stopping')],
     'Find how far she has gone, then subtract from 10.',
     ['Gone so far: ' + eq('3 1/3', '+', '2 5/6', '6 1/6') + ' miles.', 'Rename 10 as 9 6/6.',
      eq('6/6', MINUS, '1/6', '5/6') + ' and ' + eq('9', MINUS, '6', '3') + '.', 'So ' + eq('10', MINUS, '6 1/6', '3 5/6') + ' miles to go.'],
     'Rename a whole number before taking a fraction from it.', u=('mile', 'miles')),
 story(2, 'Three puppies weigh: Bo 5 3/8 pounds, Kit 7 1/4 pounds, and Rue 4 5/6 pounds. How much more does Kit weigh than Rue?',
       MINUS, '7 1/4', '4 5/6', ('pound', 'pounds'), [S_flip, S_keep, S_add],
       'Use only the two weights the question names.', 'A table or list often gives more numbers than you need.'),
 two(3, 'Gia has a board 9 1/2 feet long. She cuts a 3 3/4-foot piece for a shelf and a 5 2/3-foot piece for a step. How much of the board is left?', Fr(1, 12),
     [(val('9 1/2') - A_nocarry('3 3/4', '5 2/3'), 'forgetting the whole that 17/12 makes'),
      (val('9 1/2') + val('3 3/4') - val('5 2/3'), 'adding the shelf instead of subtracting it'),
      (g1, 'finding what she needs and stopping')],
     'Add what she needs, then compare it with 9 1/2.',
     ['Needed: ' + eq('3 3/4', '+', '5 2/3', '9 5/12') + ' feet.', '1/2 is 6/12, so 9 1/2 is 9 6/12.',
      '9 6/12 is more than 9 5/12, so there is enough.', 'Left over: ' + eq('9 1/2', MINUS, '9 5/12', '1/12') + ' foot.'],
     'For "is it enough", find the total needed and compare.', u=('foot', 'feet')),
 (3, 'Which equation is true when %s goes in the blank?' % BLANK,
  opts4(['5 1/6 %s ___ = 2 5/12' % MINUS, '___ + 1 1/3 = 4 1/6', '6 1/2 %s ___ = 4 1/4' % MINUS, '___ + 3 1/8 = 6 7/8']), 0,
  'Put 2 3/4 in each blank and work it out.',
  [eq('5 1/6', MINUS, '2 3/4', '2 5/12') + ': true.', eq('2 3/4', '+', '1 1/3', '4 1/12') + ', not 4 1/6.',
   eq('6 1/2', MINUS, '2 3/4', '3 3/4') + ', not 4 1/4.', eq('2 3/4', '+', '3 1/8', '5 7/8') + ', not 6 7/8.'],
  '**5 1/6 %s ___ = 2 5/12.** With 2 3/4 in the blank it is true. The others give 4 1/12, 3 3/4 and 5 7/8.' % MINUS,
  'Test the number in each equation; do not guess from the look.'),
 two(3, 'Ivan buys 1 5/6 pounds of grapes and 2 1/4 pounds of cherries, then eats 3/4 pound. He says 2 1/3 pounds are left. How much is really left?', i2,
     [(Fr(7, 3), 'Ivan\'s answer, which subtracts a whole too many'),
      (i1, 'finding the total and stopping'),
      (i1 + Fr(3, 4), 'adding the 3/4 pound instead of taking it away')],
     'Estimate: about 2 + 2 − 1. Then work it exactly.',
     ['Estimate: about ' + eq('2', '+', '2', '4') + ', then ' + eq('4', MINUS, '1', '3') + '.',
      'Bought: ' + eq('1 5/6', '+', '2 1/4', '4 1/12') + ' pounds.', '3/4 is 9/12, so 4 1/12 becomes 3 13/12.',
      'Left: ' + eq('4 1/12', MINUS, '3/4', '3 1/3') + ' pounds. Ivan\'s 2 1/3 is a whole below that and below the estimate.'],
     'Compare a two-step answer with a two-step estimate.', u=('pound', 'pounds')),
 two(3, 'A cook has 12 cups of broth. She uses 2 3/4 cups for soup and 3 2/3 cups for rice. How much broth is left?', k2,
     [(S_ten('12', mx(k1)), 'renaming a whole as 10 twelfths'),
      (12 + k1, 'adding instead of subtracting'),
      (k1, 'finding how much she used and stopping')],
     'Add the two amounts used, then subtract from 12.',
     ['Used: ' + eq('2 3/4', '+', '3 2/3', '6 5/12') + ' cups.', 'Rename 12 as 11 12/12.',
      eq('12/12', MINUS, '5/12', '7/12') + ' and ' + eq('11', MINUS, '6', '5') + '.', 'So ' + eq('12', MINUS, '6 5/12', '5 7/12') + ' cups are left.'],
     'Add the parts used, then take them away together.', u=('cup', 'cups')),
 (3, 'Which gives the same answer as 8 1/2 %s 2 1/4 %s 3 1/3?' % (MINUS, MINUS),
  opts4(['8 1/2 %s (2 1/4 + 3 1/3)' % MINUS, '(8 1/2 %s 2 1/4) + 3 1/3' % MINUS, '8 1/2 %s (3 1/3 %s 2 1/4)' % (MINUS, MINUS), '2 1/4 + 3 1/3 %s 8 1/2' % MINUS]), 0,
  'Taking away two amounts one after another is the same as taking away their total.',
  [eq('2 1/4', '+', '3 1/3', '5 7/12') + '.', eq('8 1/2', MINUS, '5 7/12', '2 11/12') + '.',
   eq('8 1/2', MINUS, '2 1/4', '6 1/4') + ', then ' + eq('6 1/4', MINUS, '3 1/3', '2 11/12') + ': the same.'],
  '**8 1/2 %s (2 1/4 + 3 1/3).** Both give 2 11/12. Adding 3 1/3 back, or subtracting only the gap between the two amounts, changes the answer.' % MINUS,
  'Two take-aways in a row: add them, then take the total away.'),
]
assert val('8 1/2') - val('2 1/4') == val('6 1/4') and val('6 1/4') - val('3 1/3') == val('2 11/12')
assert val('5 1/4') - val('2 1/2') == val('2 3/4') and val('3 2/3') + val('2 3/4') == val('6 5/12')

go(11, 'Solve Problems with Mixed Numbers', [
 ('Choose the operation',
  '**Add to find a total; subtract to find what is left or how much more.**\n'
  '• "In all" and "together" mean add.\n'
  '• "Left", "how much more" and "how much farther" mean subtract.',
  'Read the question, then pick.'),
 ('Two-step problems',
  '**Some problems need two steps: add first to find a total, then subtract what is used.**\n'
  '• 2 1/2 + 1 3/4 = 4 1/4, then 6 − 4 1/4 = 1 3/4.',
  'Total first, then take away.'),
 ('Parentheses first',
  '**Do the work inside the parentheses before anything else.**\n'
  '• (3 1/2 + 1 1/4) − 2 1/3: first 4 3/4, then 4 3/4 − 2 1/3 = 2 5/12.',
  'Inside out.'),
 ('Is it enough?',
  '**Find the total needed, then compare it with what you have.**\n'
  '• Enough means the amount you have is at least the amount needed.',
  'Total, then compare.'),
 ('Estimate to check',
  '**Round each number to the nearest whole, do the same steps, and compare with your answer.**',
  'Same steps, easier numbers.'),
 ('Use the numbers you need',
  '**A table or a list may give more numbers than the question uses; pick only the ones it names.**',
  'Underline what the question asks about.'),
 ('A number in the blank',
  '**Put the number in the blank and work out the equation; it is true only if both sides match.**\n'
  '• Or undo it: ___ + 2 1/3 = 5 1/2 means the blank is 5 1/2 − 2 1/3 = 3 1/6.',
  'Test it, or undo it.'),
 ('Two take-aways',
  '**Subtracting two amounts one after another is the same as subtracting their total.**\n'
  '• Order matters in subtraction: 6 1/4 − 2 is not the same as 2 − 6 1/4.',
  'Add what goes, then subtract once.'),
 ('Answer the question',
  '**Give the answer with its unit, and check that it answers what was asked.**\n'
  '• A "does she have enough" question needs a yes or no as well as a number.',
  'Number, unit, and the answer to the question.'),
], L11,
 'Lesson 7-11 practice pages: choosing whether to add or subtract, two-step problems that add a total and then subtract what is used, expressions with parentheses, finding which equation is true with a number in the blank, and reading the numbers a question needs from a table.',
 'Real problems rarely say "add" or "subtract"; this lesson is about deciding which, and in what order.',
 [('Decide whether a problem needs addition, subtraction, or both', 'source'),
  ('Work expressions with parentheses that add and subtract mixed numbers', 'source'),
  ('Solve two-step word problems with mixed numbers', 'source'),
  ('Use an estimate to judge a two-step answer', 'source')],
 NOTE % 11 + 'Every wrong option on a worked item comes from a named slip: subtracting fractions the wrong way round, adding all three numbers, ignoring the parentheses, stopping after the first step, or renaming a whole as 10 pieces.',
 ('Decide the operations, do the parentheses first, and check with an estimate.', 12),
 graphs={1: {'table': {'title': 'Two steps: a 6-foot board, two cuts',
                       'head': ['Step', 'Work', 'Result'],
                       'rows': [['1. Total cut', '2 1/2 + 1 3/4', '4 1/4'], ['2. Left over', '6 − 4 1/4', '1 3/4']],
                       'rowHead': True, 'hl': [[1, 2]],
                       'note': 'Add the cuts, then subtract from the board.'}}})

print('number pairs used:', len(USED), '— none printed together on the practice pages')
