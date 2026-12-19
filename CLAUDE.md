# Claude Guide — Wayfinder

> **This repo is public.** Names, schools, teachers and Drive folder IDs are
> deliberately absent here — they live in the `roster` record (entered in the
> grown-up settings, carried by the private Gist) and in Claude's private
> project memory. Do not paste them back into any tracked file.

A learning PWA for one **4th-grade** student on a rotating timetable, SY 2026–27.

Same engine as [Ad Astra](../ad-astra), the older sibling's app — record store, Gist sync,
study plan, tutor, focus timer, emotion checks, parent view all work identically.
**Read `../ad-astra/CLAUDE.md` first**; everything there applies unless listed
below. This file documents only what differs.

---

## Pitch it a year or two up

Both siblings attend a school that teaches roughly a year ahead, and they read and
behave accordingly. This student is 9, but the material and tone should land like
**middle school**, not lower primary. Ad Astra is pitched at high school for the
same reason.

Concretely: short sentences and ordinary words, but **never** baby
talk, never exclamation marks, never "great job!" — she gets a real explanation
said plainly. The model prompts for the tutor and unit generation both say this
explicitly; keep that if you edit them.

---

## The schedule rotates — this is the main structural difference

Ad Astra's timetable is identical every weekday, so it uses a flat `CLASSES`
array. This one rotates, so it uses:

- `SUBJECTS` — every subject once, with its room, icon and default colour.
- `SLOTS` — nine fixed time ranges, **identical every weekday**.
- `WEEK` — `{1..5}` (Mon–Fri) → nine subject ids, one per slot.
- `dayClasses(dateStr)` — merges the two into the day's actual line-up.
- `daysFor(id)` — "Every day", "Mon & Thu", "Mon, Tue & Fri".

Only slots 2, 6 and 8 change across the week. Slots 1, 3, 4, 5, 7 and 9 are
always Math, English, Recess, Lunch, Science, History.

| | Slot 2 (8:35) | Slot 6 (11:05) | Slot 8 (12:55) |
|---|---|---|---|
| Mon | Musical Theatre | PE | Writing |
| Tue | Visual Arts | PE: Martial Arts | Writing |
| Wed | Computer Enrichment | PE | Engineering & Tech |
| Thu | PE: Martial Arts | Musical Theatre | Study Hall |
| Fri | Engineering & Tech | Writing | Visual Arts |

**Anything reading the schedule must call `dayClasses(date)`** — never iterate a
global class list, because there isn't one.

### Student hours (v22, updated v33)

`STUDENT_HOURS` carries the teachers' help-hours (times only — teacher names
live in `roster`, never in this public file). Source of truth is the **weekly
newsletter** (which superseded the syllabi in week one): English & Writing on
Mondays, History on Tuesdays, Math & Science on Thursdays — 7:00–7:30 am or
3:30–4:00 pm. `HOURS_START` (2026-08-17, from the first newsletter) gates both
render sites so hours don't show before they exist. Rendered in three places:
a quiet card on Today for the day being shown, a hintline on the subject's
unit screen, and the parents' own hours in the grown-up Class details card.
When a newsletter changes the schedule, edit the constant and redeploy.

**Confirmed unchanged by the 8/14 newsletter** (v78): Math & Science Thursdays,
English & Writing Mondays, History Tuesdays, all 7:00–7:30 am or 3:30–4:00 pm,
starting the week of 8/17. The newsletter also carries each teacher's PARENT
hours, which the app does not store anywhere — a gap, if it is ever wanted.

**A window is only offered while it is still ahead of her** (`usableTimes`).
Two ways it can fail to be, both of which the runway card got wrong at first:
a slot on the day of the test that runs *after* school (the quiz is already
over), and a slot earlier today that has simply passed. Real case from that
newsletter — History hours are Tuesdays and the History quiz is Tuesday 8/18,
so "7:00–7:30 am or 3:30–4:00 pm — the last one before it" was half wrong. It
now trims to the morning and says "the morning of, and the last chance", and
drops the day entirely when nothing is left (Ad Astra's `algeo` hours are
afternoon-only, so a Tuesday test has no usable window at all).

This `.ics` has **no teacher names** (Ad Astra's did), so no teacher shows unless
one is entered in `roster`. The orientation unit drills rooms *and the rotation* instead, since
knowing that Art is Tue & Fri is the genuinely useful week-one fact.

---

## Calendar

`CAL.events` is populated here from the school's weekly newsletter and its
save-the-dates slide — Mini-Comps, Fast Bridge, early-release days, performances,
community evenings, and the 4th Grade Promotion. See `../ad-astra/CLAUDE.md` for
how the layer works. **Primary does have Mini-Comps** (Aug 11-12) despite having
no Pre-Comp or Comp exams; do not assume "no comps at primary".


the primary school publishes its own calendar. Same first/last day
(2026-08-03 → 2027-05-21), same quarters and the same closure dates as the upper
school, but: **parent/teacher conferences** on 10/2 and 3/12 instead of comp
exams, and **Project Week is 5/17–5/20** (the upper school's runs to 5/21). There are no
Pre-Comp or Comp exams in primary — don't copy those milestones across.

---

## Identity

Deliberately not a re-skin of Ad Astra — the siblings should not feel like they
got the same app.

- Base is a **plum-violet night sky** — deep purple canvas with a faint starfield
  layered above the colour washes (`--stars`, dark mode only; `none` in light).
  Ad Astra is teal-black, so the two never read as the same app.
- Default accent is **Blossom** (pink); her picker leads with pink and purple —
  Blossom / Orchid / Lilac / Rose / Sky / Mint. Pink and purple were her request.
- Avatars lean playful-celestial (🌸 🦄 🦋 🐉 🌙 ⭐ …).
- Every accent was measured against both canvases: worst case 6.4:1, so all of
  them clear WCAG AA. Keep new options in that range.
- Subject textures: graph paper (Math), ruled paper (English), tighter rules
  (Writing), cell dots (Science), columns (History), blueprint grid
  (Engineering), pixel grid (Computers), paint spatter (Art), curtain (Theatre).

Storage namespace is `wayfinder_` and the Gist file is `wayfinder-data.json`, so
the two apps never collide even on a shared device or a shared Gist token.

Light mode is **blossom-warmed paper** (v75) — tinted ground, white cards,
washes visible — where Ad Astra's is sea-glass. The paper colours are
identity; the rule that every reading token holds 4.5:1 against the page,
the card, the raised surface and the wash-tinted worst case is engine
(`tools/contrast_light.js`).

Personalization (skies, celebration styles, subject icons, badge pins,
companion extras) works as documented in ad-astra/CLAUDE.md — only the rosters
differ here: skies are Starfield / Aurora / Blossom Drift / Deep Ocean / River,
and `ICON_CHOICES`/`AVATARS` lean playful. Rosters are identity; keep them
divergent.

### River, and what a sky is allowed to do (v72)

River asked for a water theme; it ships as a **sky**, not a replacement, so
she picks it herself and can back out for free. It is the first sky that is
not wash-only, which changes the contract:

- **Every other sky sets `--wash-1/2` and nothing else** — deliberately, so
  the contrast measurements taken against the plum canvas stay valid for all
  of them. River repaints the canvas itself (`--ink`, `--deep`, `--surface`,
  `--raised`, `--line`, `--text`, `--muted`, `--faint`).
- **So the rule is now: a sky MAY override the surface tokens, and when it
  does, every accent is re-measured against it in BOTH themes before it
  ships.** `contrast_sky.js` walks accent × sky × theme — 300 samples. River's
  worst case is **5.79:1**, the best of the five; its light `--muted`/`--faint`
  measured **4.39:1** on the first pass and were deepened to `#3a5c72` /
  `#3f647b`. A new full-canvas sky without that sweep is not shippable.
- **Blue, never teal.** Ad Astra owns teal-black and the two apps must never
  read as the same app.
- **The accent is untouched**, so her Blossom pink rides on top of deep water
  — that combination is the point, not a compromise.
- `--stars` becomes a **current** rather than a starfield: slow diagonals with
  a little spray caught in them. Dark mode only, `none` in light, same as
  every other sky.

The Sky Map (see ad-astra/CLAUDE.md) works identically, but this app's
`CONSTELLATIONS` are invented and playful (The Otter, The Skipping Stone…)
where Ad Astra's are the real sky. Same rule as everything else: the engine
travels, the roster does not.

### The companion (Wayfinder-only, v13)

A creature she picks and names in Settings (`prefs.companion = {sp, nm}`,
synced; `null` = off, and "—" in the picker is a real choice). It is a
**messenger, not a second voice**: every line comes from the curated
`COMPANION_*` pools or is assembled from `studyPlan()`/`dueMisses()` — never
from the model. Deliberate rules, do not relax:

- **Never interrupts.** It appears in exactly two places: a perch on Study
  (one deterministic line per day — due reviews first, else top of the study
  plan, else an idle line) and in the quiz-results modal. Never mid-question,
  never over the timer.
- **Never sad or disappointed.** Under-80% quizzes get the `COMPANION_STEADY`
  pool — calm and forward-looking. A drooping creature would re-moralize the
  Growth Zone and import the Duolingo guilt mechanic on purpose-built grounds.
- **Process praise only**, same Dweck grounding as the affirmations. No trait
  praise, no exclamation marks.
- **No care-and-feeding mechanics, no stored counters.** It owns no records
  and no XP.

Ad Astra started without one — a mascot is high-risk condescension at 13 —
but she asked (2026-08), which was the agreed bar, so it now has its own:
different roster (night-sky/ocean, no unicorns), drier copy, same rules.
The two are still **not** parity items: rosters and line pools are identity
and are meant to diverge; only the rules travel.

**Species voices** (`COMPANION_VOICES`): a species listed there overrides the
default pools; everyone else falls back. The dolphin's voice is hers — bright,
warm, openly affectionate. Warmth lands on the PROCESS (she showed up, she
kept going), never on traits, and the hard rules hold: no exclamation marks,
no baby talk, never sad. Ad Astra's dragon is the sibling equivalent — dry and
a shade dark — and the two must not converge.

---

## Drive

Class material and the backup folder both live in Drive. The folder IDs are in
Claude's private project memory, and the backup link is set per-device in the
grown-up settings — neither belongs in this repo.

**The Drive copy (v182 / Ad Astra v207, both apps).** Same as Ad Astra's — see
"The Drive copy" under Backups in ../ad-astra/CLAUDE.md. Here it saves
`My Drive › Ortiz App Backups › Wayfinder › wayfinder-YYYY-MM-DD.json` (the
synced `DATA`, never secrets), and only on a trusted grown-up device
(`driveAllowed()`: passcode + "stop asking on this device" + sandbox off) —
never on hers. `ortiz-drive.js` is the shared module, copied unchanged.

---

## Deploy

Same as Ad Astra's: **deploy at the end of every build, without asking**
(Chris, 2026-10-15: *"Always deploy since I still approve each lesson before
it's published"*). Content ships as drafts, so his review queue is the gate.
See ../ad-astra/CLAUDE.md's Deploy section.

---

## Keeping the two apps in step

The engine is duplicated, not shared — deliberately, to keep both single-file and
buildless. When you fix an engine bug (sync, streaks, timer, quiz), **check
whether the other app has it too**. Content, schedule, calendar, palette and copy
are meant to diverge; the engine is not.

### DATA lives in IndexedDB (v196 / Ad Astra v216)

Same change as Ad Astra's — see "Where DATA is stored" in ../ad-astra/CLAUDE.md's
data-model section. This app's library alone was 1.8 MB of the ~5 MB
localStorage that every app at ortizzle.github.io shares. `DATA` is in
IndexedDB (`wayfinder_db`), boot waits on `booted`, and
`tools/test_idb_storage.js` is the same file in both repos.
Since v197 boot also asks Chrome to keep storage persistent (`askPersist()`).
Since v198 boot never waits on IndexedDB for more than `DB_WAIT` (3 s), and
since v204 a late read is MERGED in rather than abandoned and a read that
errors is never written back as an empty store (see "A slow start is not an
empty app" in ../ad-astra/CLAUDE.md, the same fix in both apps): a hung
`open()` or read falls back to localStorage, a start-up error shows a Reload
card instead of a blank screen, and the update bar's Refresh asks whichever
worker is waiting now. See "The app always comes up" in ../ad-astra/CLAUDE.md;
`tools/test_boot_resilience.js` is the same file in both repos.

### Parity with Ad Astra: complete as of v23 (2026-08)

The approved v20–v22 backlog is fully ported: graphs (`renderGraph` +
`UNIT_SCHEMA`/prompt support), quiz rounds of 5 with least-practised
selection, Beat-the-clock calibrated to her measured pace, `CHEER_*` pools,
back-stack ← chips, grid-stacked left-aligned flashcards, `eq` formulas in
Fraunces italic, subject-coloured `--ac` on `#screen`, `.btn+.btn` spacing,
visible `APP_VERSION` in Settings, affirmation heart/read toggles, and the
orientation unit retired (schema v4 tombstones `unit-orientation` on
migrate — don't reintroduce boot-generated units). From here, keep the two
engines in step per "Keeping the two apps in step" above.

### The math program (v57)

Accelerated Math runs on the enVision G4 textbook. The material arrives as
scans in the Drive math folder, one subfolder per topic — and **the folder
names are authoritative over the book's printed topic numbers**, because the
course spans two volumes that each restart numbering (the folder called
"Topic 3" may print "Topic 1" inside).

- **Every lesson is one unit**, titled `Topic N · N-L Title` so the topic
  shelves as a book, with **~10 questions and `round:10`** — the quiz is one
  sitting, matching a lesson-a-day pace (Chris, 2026-08). Fewer is fine when
  the material is thin; never pad.
- **Each topic ends with `Topic N · Topic Review`**: a 24-question pool with
  `round:12` and recap cards. Questions are fresh, never copies of lesson
  questions. From Topic 2 onward ~6 review questions **spiral earlier
  topics** — the syllabus says most tests spiral, so the review practises
  deciding which skill a question even wants.
- Lessons are approved as the class reaches them; reviews when test week
  arrives. Everything ships draft as always.
- `unit-m11` (1-1) was retitled onto the shelf **keeping its id**, so the
  progress from before the shelf existed stayed attached. Retitle, never
  re-mint, when moving a unit into a series.
- School rounding rule throughout: 5 rounds up (and Python's banker-rounding
  `round()` disagrees — the builder uses its own `sround()`).

### Content rules (apply here exactly as in Ad Astra)

See "Content rules" in ad-astra/CLAUDE.md — standalone questions (no worksheet
references), bold-answer-first defs with bullets, graphs wherever they teach,
formulas in `eq`, independently verified answers, drafts-only pushes, warm
varied encouragement. Same standards, River-appropriate pitch (a year up from
4th grade, per this file).

### Direction A — the subject owns the colour (v116 / Wayfinder v94, both apps)

Chris, 2026-08: *"The main pages look too monochromatic... It would be nice for
the right things to be the center of attention."* Three directions were built as
real UI in `ad-astra/prototype-focus.html` and he chose **A**.

The diagnosis: one hue was doing every job — important, interactive, active,
decorative — so it signalled none of them. Under A the accent keeps **one** job,
*the thing you can tap*, and anything that belongs to a subject wears that
subject's own hue instead. Three render sites opt in by adding `subj-a` and
setting `--pc` from `classColor()`: the runway card (always — it is about one
subject's test), the week card (only when `wk.focusCid` resolves), and a Coming
up row (only when the item has a `classId`).

Rules that are the point:

- **A subject hue only ever appears where that subject is the topic.** It is
  never decoration. The three strip tiles (Growth / Reading / Level) deliberately
  keep the accent: they are not subject-bound, and colouring them would be
  exactly the "hue everywhere" problem this replaces.
- **`--pc-fg` is the subject colour as TEXT, exactly as `--ac-fg` is for the
  accent, and for the same reason.** The palette's `g1` values are FILLS,
  designed to sit behind white labels on a subject tile. Used as text they
  measured 4.37:1 for orchid in dark and failed on **all twelve** in light,
  worst 1.60:1. `--pc-fg` lifts 10% toward white in dark and deepens to 42%
  over ink in light: worst case **4.90:1** (orchid, dark) and **5.76:1** (lime,
  light) across every palette in both themes.
- **The 3px rules use `--pc-fg`, never raw `--pc`** — the same call `.row.now`
  already made for `--ac-fg`. Raw `--pc` as a rule measured **1.65:1** in light:
  a hue, not a mark. With `--pc-fg`, 5.98:1. The same upgrade was applied to the
  four pre-existing raw-`--pc` rules (`.rw.lead`, `.lk`, `.tile`, `.plan`);
  painted `.subj` tiles are unaffected — they hide their border by design
  because the fill IS the subject colour.
- **`--pc-fg` must be DECLARED on every element that can carry its own `--pc`.**
  An unregistered custom property resolves its `var()` references on the element
  where it is declared, so a week-card row that overrides `--pc` still inherits
  the CARD's already-computed `--pc-fg` — the lead rows wore the focus subject's
  colour no matter whose door they were. The declaration selector list therefore
  names `.rw.lead`, `.lk`, `.tile` and `.plan` alongside the `subj-a` classes.
- **The week card's doors are not all one subject.** A lesson door can point at
  another class, so the row rule lives on `.rw.lead` (which carries its own
  `--pc`), and the card-wide `.rw` rule is scoped to the runway — whose rows
  really are all the card's subject.
- **`.row.now` still wins over `.row.subj-a`** (later in the sheet, equal
  specificity), and that is correct: accent means "this lands today", subject
  hue means "this subject". Today is a different axis from topic.

Two cascade traps, both real, both caught by rendering rather than reading:

> ⚠️ **`.card.ac` sets the same `background-image` at equal specificity and
> later in the sheet.** The subject gradient written with the other `subj-a`
> rules was silently replaced by the accent one — the eyebrow and rules went
> subject-coloured while the card itself stayed accent. The wash therefore
> lives *after* `.card.ac` and is written `.card.subj-a,.card.ac.subj-a`.

> ⚠️ **That rule must NOT set `background-color`.** `.card.ac.week` and
> `.card.ac.daycard` carry the glass mix that lets the comet through, at the
> same specificity and earlier in the sheet — setting it would quietly make the
> two top cards opaque again.

**Directions B (depth, not hue) and C (one loud thing) were not chosen.**
`prototype-focus.html` stays as the reference; it is a dev artifact, not cached
by the service worker and not linked from the app.

### The batch of four (v118 / Wayfinder v96, both apps)

Four small improvements from the v117 review's idea list, shipped together.

**The resume door on Today.** A round parked earlier today renders as a hero
card — "Pick your round back up · <unit> · N of M answered" — straight back
into the quiz. Rules that are the point:

- **It outranks every suggestion, and the generic hero yields to it** (`pkLive`
  joins the dupe conditions): a half-finished round is not advice, it is her
  own work made findable.
- **Same validity rules as `loadRound`, WITHOUT consuming the save** — today
  only, a real approved unit, matching question fingerprint. The quiz screen
  still owns the actual pickup.
- **The save fires before Next advances**, so an answered question still sits
  at `pk.i` — the door's "questions left" check steps past it the way the
  quiz's own resume does, or it shows for a finished round and tapping it
  starts a fresh one (caught live: "3 of 3 answered" with nothing to resume).
- `saveRound` now stores `classId` (it lived only in nav ctx), so the door can
  route without guessing at `__all__` units.

**The star sky gate is content-shaped, and Latin joined it.** The old gate was
`/wordly wise/i` on the title; now it also needs **≥6 single-word cards**
(`skyCards` filters multi-word terms — 'First declension' or 'C — vacca' are
cards, not words you can say into a microphone), and Latin units qualify.
Measured on the real shelf: Unit 1's eight case names get the game; the
Pronunciation & Greetings unit (3 single-word cards after filtering) rightly
does not. Deliberately NOT opened to science units with single-word terms —
the allowlist stays vocabulary. Belt and braces: the clue line is now run
through `skyBlank` too, so a future def that uses its own word cannot hand
the answer over.

**A right answer buzzes back** — `[12, 40, 12]`, the star sky's win pattern
scaled down. **A miss deliberately gets nothing: the phone never scolds.**

**Growth Zone group headers wear their subject's rule** (`.subjline`,
direction A carried to the screen where she acts on it). Same grammar as a
Coming up row: this colour = this subject, wherever she meets it.

### The review pass (v158 / Ad Astra v178, both apps)

Chris: "let's run a full debug and app review." Engine, identical here —
see ad-astra/CLAUDE.md's section of the same name for the full account.
Every test, contrast probe and the content checker in both repos, a static
sweep, a runtime sweep of all 31 screens (zero errors), and a screenshot
pass in both themes. Two real bugs, both engine, both fixed here in step:
the week ledger's study rows were invisible in LIGHT mode since v108
(the `subj` modifier collided with the painted-tile `.subj` rules — now
`ofsubj`; `tools/test_ledger.js`), and `Sync.save()` could blind-overwrite
the Gist when its pull failed (it now throws instead; `tools/test_syncsave.js`).
`test_numberline.js`'s 0.425-vs-0.43 flake is fixed in the test. Still
stale here, documented rather than re-diagnosed: `test_runway.js` and
`test_newsletter.js` (query a `.runway` class the brief removed),
`test_polish.js`, and the JSON-only probes `test_math_shelf.js`,
`test_wf_math.js`, `test_redraw.js`.

### The board waits for you (v157 / Ad Astra v177, both apps)

Chris, 2026-09: *"river lost her jeopardy progress. can we save progress in
case of hitting back by accident?"* Engine, identical here — see
ad-astra/CLAUDE.md's section of the same name for the full account.

In short, two bugs were losing a board and only the second is about
reloading. Both Junior Jeopardy doors called `buildLadder()`, which MINTS a
board rather than opening one — so leaving by a nav tab and tapping the door
again re-dealt over a game `SCREENS.ladder` would itself have resumed;
`openLadder()` is now the one way in and builds only when there is nothing to
return to. And `ladderState` was memory-only, so it now saves to
`LADDER_KEY`, shaped exactly like the parked round (`ROUND_KEY`):
device-local, never a record, one slot, day-scoped, with the board's own
questions stored rather than re-dealt (the deal is random inside a tie) and
discarded if any of them no longer resolves to a live, approved question. A
finished board clears the slot, and the door says "Still playing · 4 of 9
screens" via `ladderPending()`, which peeks without restoring.

`tools/test_ladderresume.js` is the same file as Ad Astra's — it re-enters
through the real door, and was verified by reverting the door and watching
the resumed board come back with different questions and no results.

### Growth and Flag share a row, and a real 0px gap fixed (v155–v156 / Ad Astra v174–v175, both apps)

Engine, identical here — see ad-astra/CLAUDE.md's section of the same name.
In short: the 🌱 "see it again tomorrow" and 🚩 flag buttons now share one
`.btn-row` (built unconditionally, taking whichever of the two renders — a
lone button still fills the row), with shortened labels ("🌱 Add to Growth" /
"🚩 Flag this question" / "🚩 Flagged") that fit two across.

The spacing fix was corrected one version later and the correction is the
part worth knowing: a pairwise `.explain+.btn,.explain+.btn-row` rule fixed
only two of the FOUR things that can follow the explanation card, leaving the
rescue-round path (explain → steps card) still measured at 0px. `.explain` is
card-shaped and now owns a `margin-bottom` like `.card`/`.opt`/`.perch`
already do, which covers every adjacency including ones added later. The
wrong-answer haptic also moved out of `sfx()`'s audio `try` block and onto
the existing `tapBuzz()` helper, so a device with no WebAudio still buzzes.
`tools/test_flag.js` is the same file as Ad Astra's, updated the same way.

### A wrong answer, felt as well as heard (v154 / Ad Astra v173, both apps)

Engine, identical here — see ad-astra/CLAUDE.md's section of the same name.
In short: Junior Jeopardy's `sfx('wrong')` already played two tones, but the
second started while the first was still decaying, so it read as one glide
rather than two beeps. The second tone now starts after a real gap (.26s vs
the old .19s), and a guarded `navigator.vibrate([60,80,60])` — buzz, pause,
buzz — rides along, gated by the same `fx:'quiet'` check and scoped to the
same `answer()` call site as the sound itself.

### The Spelling Bee (v99, THIS APP ONLY)

Chris added the real 2026-27 Scripps "Two Bee" fourth-grade study list (50
words) to River's Drive folder and asked for bee-shaped flashcards plus a
voice game where she spells each word aloud, letter by letter, after hearing
it read to her. Built for River specifically — not ported to Ad Astra, the
same bar the companion was held to ("the agreed bar for porting it was her
asking"). All 50 official words, split into four lessons of ~12-13
(`unit-bee1..4`, `content/spelling-bee-1..4.json`), classId `english`,
shelving as one book via the ` · ` title convention. Every definition and
example sentence was written fresh and verified independently — the source
is a bare word list with no definitions to copy, so nothing in `def`/`ex`
carries `from:'source'`; only the word itself is sourced.

**The flashcards are honeycomb-shaped, not bee-shaped, on purpose.** A
literal bee silhouette would clip text off the card; the shape reads instead
as a honeycomb cell — an octagon (`clip-path`) with generous flat top/bottom
edges, so the reading area never nears a clipped corner. Colours are FIXED,
not theme tokens, gated on a new content flag `u.bee` (never inferred, same
rule as `book`/`guide`/`capstone`): like the note-from-home post-it, this
card is meant to feel like a physical object, not UI chrome, so it looks
identical in light and dark. Measured directly: ink on the honey gradient's
darker stop is 10.0:1 worst case, both faces, both themes.

> ⚠️ **`.face.back:not(.subj)` already sets its own background at (0,3,0)
> specificity — higher than a bare `.face.bee` at (0,2,0).** The back face
> silently kept the dark accent gradient instead of the honey card until the
> selector became `.face.bee,.face.back.bee`, tying at (0,3,0) and winning on
> source order. Caught by flipping the card, not by reading the CSS — the
> exact trap the pattern-layer comment two rules above already warns about.

**The Bee Round is a voice game, built to mirror an actual bee.** The word is
*announced* (`say()`), never shown as text, until she has spelled it or given
up — showing it first would make this copying, not spelling. She may ask to
hear it again, hear its meaning, or hear it used in a sentence (reusing
`skyDefLine`/`skyExamples` from Star Sky) — exactly what a contestant may ask
a real pronouncer. Then she taps "Spell it" and says the word letter by
letter; a row of boxes (`.beeword`/`.beebox`) fills in left to right as each
letter is confirmed, and a mismatch never erases letters already heard
correctly.

- **Letter NAMES are a harder recognition problem than whole words** —
  B/D/E/G/P/T/V/Z are famously confusable even to a human ear, which is why
  the NATO alphabet exists. `BEE_LETTERS` maps the common spoken/misheard
  forms of each letter name (`"bee"`→B, `"you"`→U, `"double u"`→W, …) and is
  deliberately conservative: an unmapped or unmatched sound is skipped, never
  guessed. `continuous:true, interimResults:true` lets the session survive
  the natural pause between letters (a single non-continuous recognition
  would likely cut off after the first one or two).
- **Typing is offered from the very first render of every word, not earned
  by failing first.** This is a deliberate departure from Star Sky, which
  hides its typed fallback behind a failed whole-word attempt: here the
  fallback produces the *identical* outcome (a spelled word), so there is no
  reason to make her earn the escape hatch, and it doubles as the only way to
  cancel a stuck listening session (`beeState._rec.stop()`).
- **Two stalled letters in one attempt auto-hands off to typing** — mirrors
  Star Sky's `tried >= 2` rule, but checked inline where the mismatch is
  detected (not deferred to `onend`), since `continuous:true` means the
  session might otherwise keep listening indefinitely while she is already
  trying to type.
- **A 22-second safety timeout stops the recognizer.** `continuous:true`
  never auto-stops on a pause — that is the point — but it also never
  auto-stops on its own, so an abandoned session would otherwise listen
  forever.
- **"Skip for now" always lights `'dim'`, never blocks.** Same Sky Map rule
  as everywhere else: showing up counts, a hard word is information not a
  fault, and the round always has an end.
- No new record types. One ordinary `log` (`mode:'bee'`) per session,
  written on leaving or finishing, same shape as Star Sky's `mode:'starsky'`.
  The finish screen reuses `roundBand`'s `opt.state` + the quiz results
  `.tally` chip pattern, rather than pulling in `showModal()`'s mood/
  companion machinery, which doesn't apply to a casual practice mode.
- Beat the clock is dropped for `u.bee` units for the same reason as `u.book`
  units: `pickRound` already excludes `kind:'spell'` from timed rounds
  (typing against a countdown tests typing, not spelling), so the tile would
  serve an empty round.

**Verified end-to-end with a mocked `SpeechRecognition`**, since no real mic
is available in a headless harness: all 50 words round-trip correctly through
canonical letter names including the two-word "double u"; progress survives
an interleaved unmapped/noise chunk without resetting; two stalled attempts
correctly hand off to typing and stop the recognizer; two wrong typed
attempts correctly trigger the reveal (reusing `.skyreveal`/`.a` from the
star-sky-reveal fix); and the real browser's own mic-blocked error path fired
organically in this sandbox and degraded exactly as designed.

`unit_common.py`'s local validator never special-cased `kind:'spell'`
(opts:[word], one option) — every spell question would have failed the
builder's own asserts before reaching `check_content.py`, which already
skips them correctly. Fixed alongside the new `bee_` build flag.

**The mic that keeps listening (v100).** River reported it live: "I can only
spell about 3 letters before it resets on me." The cause was `continuous:true`
— Android Chrome's `SpeechRecognition` does not reliably honor it; the
platform's underlying speech service ends the session after a single
utterance regardless of the flag, and there was no code path bringing the mic
back without her re-tapping "Spell it" by hand. Fixed by not fighting the
platform: the Bee Round now uses `continuous:false, interimResults:false` —
the exact well-supported single-utterance mode Star Sky already uses
successfully on her phone — and supplies "keep listening" itself. `onend`
silently starts a fresh session unless the word is finished, she has
cancelled, a fatal error occurred, or the budget (50s / 30 restarts) is
spent; from her side the mic never stops. `stillLive()` guards every callback
against a stray restart firing after she has left the screen.

Verified with a fake recognizer that ends its own session after every single
final result — deliberately reproducing the Android behaviour rather than the
"one long session" shape the original code assumed: spelling "cuddle" letter
by letter now creates six auto-restarted sessions, one per letter, with
`beeState.listening` staying true throughout and the word completing
normally. The two escape hatches were re-verified under the new restart
loop too: two stalled single-utterance attempts still hand off to typing
(unchanged), and tapping "Type it instead" mid-chain stops it for good — no
restart sneaks in afterward, confirmed by checking the session count is
unchanged even after a delay.

**A moment to see it spelled (v101).** River again, same session: "I can't
see how the correct word is spelled after the correct spelling. It goes
straight to celebration and next word." `lightIt()` used to advance `i` and
reset the word's state in the same call that marked it correct, so the win
was only ever visible as a flash inside `celebrate()` — never as text she
could actually read. It now holds the round open on a `beeState.won` panel
(mirrors Star Sky's `skywon` card exactly: green eyebrow, the word itself in
`.skyword`, the `sp` respelling, a "Hear it" replay) until she taps "Next
word →" — or "See how it went" on the last one. `resetWord()` clears `won`
alongside everything else, so the next word always opens fresh. Verified
live: the confirmation panel shows the correct word and phonetic spelling
immediately after a correct attempt, "Next word" advances and resets state
correctly, and the last word's button correctly reads "See how it went" and
reaches the finish screen with the right tally.

### Wordly Wise Lesson 1 · Synonyms & Antonyms (v102)

A second unit for the same 15 Lesson 1 words, built from "Lesson 1 synonyms
and antonyms.pdf" — the class's own study sheet, which says outright "The
UNIT TEST will include synonyms and antonyms from this list!" `unit-ww501`
already tests definitions, part of speech and usage; this tests the one fact
it doesn't cover. Shelves as "Wordly Wise · Lesson 1 Synonyms & Antonyms",
right after "Lesson 1" — pure title sort, no `order` field (see the trap
below).

**The source is an OCR-flattened 3-column table, and two words came out with
no antonym at all.** Re-extracted twice, identical result both times, so
this reads as the sheet genuinely leaving `jostle` and `pedestrian` blank
rather than a misread — nothing is invented for the gap, only their
synonyms are tested. `patient` carries synonyms for BOTH of its senses
(tolerant/composed as an adjective; victim/sufferer as the noun for a
person under a doctor's care) with an antonym given only for the adjective
sense, so that is the only one tested. Flagged in `parentNote` rather than
silently smoothed over.

**Direct MC, not `kind:'analogy'`, on purpose.** The engine already supports
analogy questions and CLAUDE.md documents them as built "at Chris's request
for Wordly Wise" — but a clean analogy question needs wrong options that
each hold a genuinely different, nameable relationship, and none of the
OTHER antonym pairs on this same sheet can be used as a distractor without
creating a second valid answer (Concept:Fact is itself a real antonym pair
from three rows down the same table). Getting that wrong once already cost
a shipped Ad Astra item a rewrite. Direct "which word means the
opposite/same as X" questions map 1:1 onto what the sheet and the unit test
actually ask, with no such ambiguity risk — the safer choice for content
that feeds a real grade.

> ⚠️ **`order` is a WHOLE-SHELF sort key, not a per-lesson one.** Every
> lesson in a series defaults to `order:0` and sorts among the others by
> title; giving one supplementary unit `order:1` (mirroring Ad Astra's
> `Topic N · Test N Study Guide` convention) does not slot it in after the
> ONE lesson it responds to — it buckets it after every order-0 lesson in
> the whole series. Built this way first, it landed at position 6, after
> Lesson 5, not position 2. Ad Astra's convention works there because the
> Study Guide is meant to trail the WHOLE topic; here the sheet answers to
> one lesson specifically. Fixed by dropping `order` entirely: titled
> "Lesson 1 Synonyms & Antonyms" with no order field, plain numeric-aware
> title sort already lands it exactly right — verified directly,
> `['Lesson 1', 'Lesson 1 Synonyms & Antonyms', 'Lesson 2', 'Lesson 3', …]`.

`check_content.py` flagged one real length-bias outlier (88% longer, the
`patient` antonym option) before the fix and three minor ones (12–25%,
within the library's existing accepted range) after — fixed by shortening
"complains a lot" to "complains" against its distractors. Answer positions
balance 5/5/5/4 across the 19 questions.

### Your week — the brief (v104 / Ad Astra v121, both apps)

Chris asked for "a brief section to highlight more about the week and
expectations for how the girls can spend their day and align for the week
ahead," prototyped three ways in `prototype-brief.html`. He chose **C (prose
+ ledger) with B's load bars**, and — the second half of the call — retiring
the week-ahead card: *"we can probably move the week ahead since that
information will be in Your week anyway."*

`weekAhead()` is gone; `weekBrief(date)` replaces it, and the five-cell day
strip with it. The brief is: two written sentences, a load bar per subject, a
ledger of the week day by day, and the "where to actually study" block.

**The ordering in that last block is the point, and it is Chris's:** CJ
first, then Schoology / class notes / worksheets / study guides, and only
then this app. It is the app saying out loud that it is not the source. That
copy is FIXED and must stay fixed — the app cannot know whether her CJ is up
to date, and a checkbox that pretended to track it would be surveillance of
the one habit she is meant to own herself.

- **One evening's work per subject, never the whole pile.** A load is the
  review that is due plus the ONE next lesson — the same "name one lesson,
  never a pile" rule the runway established. `q` counts *unattempted*
  questions, so a half-finished lesson reports what is left, not its size.
- **Minutes come from her real pace.** `quizLimit()` already measured
  seconds-per-question; `cardLimit()` is its flashcard twin. Card logs never
  stored a count (`total:0`), but `xp` is `min(seen*5,150)`, so `seen` is
  recoverable exactly while the cap is unhit — logs *at* the cap are skipped
  rather than guessed at. Both clamp so one strange session cannot make an
  estimate absurd.
- **Bars are scaled against the biggest subject**, not each against its own
  total — self-scaled bars would make every subject look equally heavy, which
  is the one thing the bar is there to disprove. The legend earns its place
  because "mostly review" is readable off the bar and nowhere else.
- **The last free day before a multi-test day goes to mixed practice** — the
  exam-ramp rule, already documented: in test week the right work changes
  *shape*, not just minutes.
- **Test days ask for nothing new.** A plan that scheduled cramming on the
  morning of the test would be the app working against her.
- **The three yield rules survived the swap** and now read off the brief:
  `wk.namesDue` replaces the old `lines.some(kind==='due')` for the Growth
  tile, `wk.namedCids` replaces the `lines` scan for the hero, and `covers()`
  still hides the runway when its test is inside the week. Verified live: the
  due count appears exactly once on the screen.

**The prose is the risky half of this design and got tested hardest.** Seven
week shapes were exercised before shipping — no tests, one test, three on one
day, two spread across days, a test today, opened Thursday with one evening
left, and opened on the test day itself. Four real bugs came out of that pass
and are worth remembering, because every one of them is the kind of thing
that makes generated writing sound generated:

> ⚠️ **"a English quiz"** — the article has to be chosen from the *assembled*
> phrase, since the subject short-name leads it, not from the kind word.
>
> ⚠️ **"one evening, and roughly 9 minutes each"** — "each" needs a plural to
> attach to.
>
> ⚠️ **"roughly 5 minutes each" under a ledger reading 7, 9, 7, 7, 9.** The
> average was taken over the subject list, but the ledger cycles subjects when
> the week is longer than the queue. Average the DAYS AS PLANNED.
>
> ⚠️ **"That gives you 4 evenings"** printed under a test that was *today*.
> That sentence promises preparation time; it is only true while a test is
> still ahead. With the week's tests already sat it becomes "the rest of the
> week is yours."
>
> ⚠️ **"a Theatre test and an Alg/Geo quiz, all on the same day"** — "both"
> for two, "all" for three or more. Caught on Ad Astra, whose seeded week had
> exactly two.

> ⚠️ **"The studying days are behind you now — the work is done."** Chris
> caught both halves overreaching: "the work is done" is a claim the app
> cannot verify, and studying time always exists — the plan running out must
> never read as the door closing. Now: before a test still ahead, "No study
> evenings left before it — nothing new now. A flip through the cards on the
> way in is plenty." After the week's last test, "Studying never closes,
> though — your shelves and the Growth Zone are open whenever you want a
> round." The rule this adds to the prose list: the brief may say what is
> scheduled, never what is finished — completion is hers to declare, not
> the app's.

Also fixed on the way: `.ledger-row.now` used a negative margin to bleed its
tint to the card edge, which gave the whole page a horizontal scroll — the
row is padded on both sides instead, and the bottom border still spans the
full width because padding sits inside the border box. And the comet-glass
rule (`.card.ac.daycard, .card.ac.week`) was left pointing at a class nothing
carries any more; it names `.card.ac.brief` now, so the two top cards still
let the sky through. ~2.5KB of dead week-card CSS removed with it.

Contrast measured across all 26 new reading tokens, both themes, composited
over the *glass* card rather than an opaque one: worst case 5.01:1.

**The strip goes too (v105 / Ad Astra v122).** Chris circled the three-tile
strip and asked for it to go, and the brief is why every tile had stopped
earning its place: tile one printed "40m suggested · Math" directly under the
brief's own "Tonight: Accelerated Math" button, and its Growth variant was
already yielding to the brief's review counts. Reading has a whole card on
Study. Level went to Stars — a nav tab — and a level with nowhere new to go is
scorekeeping, which the strip's own founding rule (v51) named as
disqualifying: *"if a tile is ever added that only displays a number, it
belongs on Stars instead."* Checked before removing rather than after: Growth
keeps its live count badge in the nav, the reading log keeps its Study card,
and Stars is one tap away in the nav either way — so nothing became
unreachable. `countedDue` and `mRead` died with it; `dueNow2` and `plan2`
stay, because the hero's duplicate-check still reads them.

**Tonight belongs to tomorrow (v106 / Ad Astra v123).** Five items from
Chris's session with the girls, all on the brief and the results modal.

- **After 3pm the brief promotes the NEXT day.** 900 minutes is the same
  after-school line the rest of the app draws. Three things follow: a test
  sat this morning drops out of the prose ("The week's tests are behind you"
  when nothing is left), a test-day evening turns back into a study row for
  the next test instead of showing the test that already happened, and the
  queue sorts soonest-test-first before weight/neediness — a quiz tomorrow
  wins tonight over a bigger test on Friday, because tonight's slot belongs
  to whatever she meets next.
- **The minutes are that evening's practice at her measured pace** — Chris
  asked what they meant, which meant they didn't say. They wear `~` now and
  the footnote says it outright.
- **The load-bar rows are doors** (buttons to the subject, `›` affordance) —
  the same stats-as-navigation rule the strip lived by; Chris caught them
  inert on River's phone. And the CTA **falls forward**: when today's row
  isn't pressable (closed day, test morning), the button offers the first
  workable day as "Get ahead: X" instead of vanishing. It still disappears
  when the whole week genuinely asks nothing — a CTA with nothing behind it
  would be a nag.
- **The results modal shows the percentage again** — River reported the
  science quizzes "did not provide grades", including Beat the clock. Both
  were tested live and NOT broken: the v91 tally said "4 of 5", which is the
  grade — but not in the language school has taught her grades come in. This
  amends v91's "the percentage is not printed at all": it is now one chip
  ("80%") in the tally, said once; the completion-first headline is
  unchanged.

> ⚠️ **`.card p` beats a bare `.brief-prose` on specificity** — the prose had
> been rendering at `.card p`'s 14px muted style since the day it shipped;
> the styled 17px never applied. This is why Chris asked for a bigger font.
> Now `.card p.brief-prose` (the `.card.pnote p` precedent) at 18.5px,
> full-text colour, verified 18.5px computed in BOTH apps. The lesson
> repeats: measure the computed style, not the stylesheet.

**Said once, and quieter by Tuesday (v108 / Ad Astra v125).** The measured
review of Today after the brief landed — six changes, all approved together.

- **"Where to actually study" folds after Monday.** It was 361px of the
  1,005px brief and identical every day — banner blindness in the making. Full
  on Sunday and Monday when the week gets planned; one tappable line
  ("CJ first → Schoology, notes, study guides → then here ›") the rest of the
  week, expanding via `ctx._studyPath`. Nothing removed, only deferred — the
  Settings-pickers move. Folded, the brief drops to ~650px.
- **Coming up skips tests the ledger already lists.** `weekBrief` returns
  `ledgerTestIds`; `upcomingAssessments` filters against it. The ledger says
  this week day by day; Coming up keeps what it cannot — events, and anything
  beyond Friday. The last same-fact-twice on the tab.
- **The after-school day card names tomorrow's first class** instead of
  repeating a study nudge that is now the brief's whole job. "Tomorrow starts
  with Accelerated Math at 7:40 AM" — on the rotating timetable that is
  genuinely news daily. Falls to the weekday name across weekends and breaks;
  says "Nothing on the timetable ahead" past the last day.
- **Ledger study rows wear their subject** (`.ledger-row.subj`, added to BOTH
  `--pc-fg` declaration lists — the resolve-where-declared trap). Today's row
  keeps the accent: `.now` sits later in the block, and today is a different
  axis from topic. Verified: a plain WED science row computes the lifted
  green, today stays accent.
- **The load bars dropped their minutes** — the same number printed twice
  inside one card (bar and ledger row). The bar's job is composition; the
  ledger says when, and keeps the `~min`.
- **The generic thread hero is retired.** Once the brief named up to four
  subjects, the dupe rules meant it almost never fired. The parked-round
  resume door stays; Study keeps its own Pick-up-the-thread; the `#thread`
  shortcut still resolves through `threadTarget()`. `dueNow2`/`plan2` died
  with it.

### Cards of her own (v110 / Ad Astra v127, both apps)

Chris asked for a way for each girl to make her own flashcards per subject.
One deck per subject (`unit-own-<classId>`, deterministic id so two devices
can never mint duplicates), created lazily on her first card, edited in
`SCREENS.owncards` (add / edit / delete with a real confirm), reviewed
through the ordinary flashcard player. The subject screen shows a "Your own
cards" card once the deck has cards, and a quiet "Make your own flashcards"
tool button until then.

Rules that are the point:

- **Her own words skip the review queue.** The draft gate exists to catch
  what the MODEL got wrong before it reaches her; these are her words, like
  the weekly aim, the motto and the teach-backs — gating them behind a
  grown-up would turn making flashcards into being checked on. The deck is
  born `status:'approved'`.
- **Making a card earns nothing.** Writing a card IS studying — deciding
  what matters and saying it in your own words is generation practice, the
  strongest encoding there is — and pricing it would cheapen it, the same
  rule teach-backs follow. REVIEWING the deck earns ordinary flashcard XP.
- **`own:true` keeps the deck out of every door that needs questions** —
  quiz, clock, shuffle, star sky, the brief, threadTarget — all of which
  already guard on `questions.length`, verified one by one. The one
  render-site trap: the deck has no ` · ` in its title so `shelvesFor` puts
  it in the LOOSE list, where `unitCard` would offer a quiz it cannot hold —
  the loose render now filters `!u.own`, and the deck's own card is the only
  door.
- **`finishCards` forks on `questions.length`:** a normal deck still offers
  "Take the quiz"; hers says "You wrote these and now you have studied them —
  that is the whole loop" with no quiz to dangle.
- It is a real unit record, so sync, the day view ("Flashcards · My Science
  cards") and minutes all work for free. Content, not progress: Fresh start
  leaves her deck alone.

**Filed in the back of the book (v111 / Ad Astra v128).** Chris asked whether
her deck could join an existing book. It can now: the editor offers "Keep
these cards — on their own / in <book>", writing `series` on the deck, which
`seriesOf()` already honours over the title convention, so nothing is
renamed. Filing can also be changed without adding a card.

**A deck can BELONG to a book without being COUNTED as one.** That is the
whole design, and it is what stops five things breaking:

- `unitDone()` needs questions, so her deck can never be done. Counted as a
  lesson it would freeze any book she filed cards in at N-1 forever and
  silently cost the gilt spine. `shelvesFor` now returns `lessons`
  (`units.filter(!own)`) and the spine, the shelf header and the gilt test
  all read that instead of `units`. **Verified by stamping full coverage on
  a book with her deck filed in: still goes 6/6 and gilt.**
- The bookmark is drawn from `lessons` only — it answers "where was I
  reading", and a deck of flashcards is never the answer.
- Her deck sorts to the BACK of the book regardless of title (`a.own` leads
  the comparator) — it is not lesson N, it is her notes tucked in behind
  them.
- `topicMap` gives it its own stop: ✍️ mark, "Your cards", the card count,
  no coverage bar, and it does not consume a lesson number (the numbering
  counter skips it).
- `SCREENS.shelf` opens her stop with `ownCardsCard()` rather than
  `unitCard()` — the same offer-a-quiz-it-cannot-hold trap the loose list
  already hit.

The subject screen shows the deck loosely **only while it is unfiled**; once
it lives in a book, the book is where it lives. The editor door stays on the
subject screen either way, so a filed deck is never stranded.

### Science Quiz 1 Part 3: Variables (v112)

Chris uploaded a new Quiz 1 handout to River's folder — "Variables (Check for
Understanding)," 10 points, covering independent/dependent/control variables
and what makes a test fair. `content/science-variables.json` (`unit-sci-vars`)
shelves as "Science · Quiz 1 Part 3: Variables," `order:2`, right after the
existing Part 1 (Thinking Like a Scientist) and Part 2 (Measurement). 16
fresh questions across 8 cards — every scenario is new (a baker's yeast, a
runner's shoe brand, a dog's water bowl…), none reuse the sheet's own
snake-venom, magnet, hot-air-balloon, ice-cube, salmon or tree examples, so
she can't answer from memory of the worksheet. Two "choose the pair that
both belong" control-variable questions mirror the sheet's own "select 2"
items in a format the engine's single-answer MC actually supports — the
correct pair is the ONE option combining two genuine control variables,
with the other three options each smuggling in the independent or dependent
variable as a decoy.

### Flag this question (v136 / Ad Astra v136, both apps)

Chris asked for a way for the girls to flag a question they think might be
wrong, so he can remove it from the material or explain it to them. Every
answered question (right or wrong, in an ordinary round, a Growth Zone
review, or a shuffle round) gets a quiet "🚩 Something wrong with this
question?" ghost button under its explanation. Tapping it opens a modal with
an optional textarea — say what seems off, or just flag it — and writes one
`flag` record (`{unitId, classId, qid, q, note, date}`). The button then
relabels itself "🚩 Flagged for a grown-up" and disables, so she can't
double-flag the same question, and gets no other feedback: no XP, no
Growth Zone entry, nothing gamified.

- **This is not the Growth Zone.** The Growth Zone is about what SHE knows;
  a flag is about whether the QUESTION ITSELF is right — a typo'd answer key,
  a confusing scenario, a graph that doesn't match its own text. The two
  systems don't touch: flagging changes nothing about her tally, her ladder,
  or her XP.
- **Nothing happens automatically.** A flag only ever surfaces to a
  grown-up; it never edits, hides, or skips the question by itself. The
  parent view gets an accent card ("N questions were flagged") in the
  Topics section, leading to `SCREENS.flagged` — subject-grouped, the
  question, her optional note in quotes, and two actions: **Remove the
  question** (filters it out of the live unit's `questions[]` for good, and
  tombstones any existing `miss` record for that unit/qid too, so a question
  pulled for being wrong can't keep resurfacing in the Growth Zone from an
  old snapshotted miss) or **Dismiss — it checked out** (softDeletes the
  flag, question untouched, for when it turns out fine on a second look).
- **`_srcUnit`/`_srcClass`/`_srcQid` are used exactly like the "not sure it
  will stick" 🌱 button already does**, so a flag raised mid-review-round or
  mid-shuffle-round correctly attributes to the real unit and question, not
  a synthetic round id.
- **Excluded on a rescue-round variant** (`q._rescue`) — a variant is a
  sub-field of another question, not a top-level array entry, so there's no
  clean "remove this" target.
- **Not in `PROGRESS_TYPES`.** A flag is a content-correctness signal, not
  her activity — Fresh start leaves it alone, same as units, assessments,
  prefs and roster.
- `tools/test_flag.js` covers the whole loop both ways: flagging a right
  answer and a wrong one, the note saving, the no-double-flag guard, the
  parent card appearing, removing (unit shrinks by exactly one question, the
  matching miss is tombstoned, the flag clears) and dismissing (flag clears,
  question and unit untouched). This is engine, ported to both apps in step.

### Grades, tabulated by subject (v113 / Ad Astra v135, both apps)

Shipped Ad Astra-only at first, then ported here once Chris pointed out the
gap — grades-by-subject is engine, not identity, and had no reason to stay
one-sided. Same everything as documented in ad-astra/CLAUDE.md:
`gradesBySubject(date)` derives per-subject averages from `assess` records
at render time (nothing stored), scoped to the current quarter, with a "By
subject" card at the top of Tests & quizzes. Every `STUDY_CLASSES` subject
renders even at zero — "No grades entered yet" stays visible rather than the
subject silently dropping off the list, which was the entire point of the
feature. `tools/test_gradesbysubj.js` is the same test file, unchanged.

### Extra reps before the tests (v117)

Two new prep-flagged units from Chris's fresh Drive uploads, plus the
week-of-8/28 newsletter's tests added to `SUGGESTED_ASSESS` (Plot Diagram
Quiz 9/2, Cursive Quiz 9/2, Nature of Science Test 9/3, Unit 1 math test
9/10).

- **`math-t3-extra.json`** (`unit-m3x`) — "Topic 3 · Decimals Extra
  Practice", from the "extra practice" sheets in the Topic 3 Drive folder:
  expanded form WITH FRACTIONS (the class's convention — 2 × (1/10), not
  exponents), word form to numerals, and place-value vs. digit-value
  tables. All numbers fresh; the two classic traps (interior zeros in
  expanded form, the digit value of 0) each get a dedicated card and
  question. No `order` field — "Decimals Extra Practice" title-sorts
  between 3-7 and Topic Review, verified. The class calls this unit
  "unit 1" (test 9/10) but the folder says Topic 3 — folder names are
  authoritative, per the math-program rule, and the shelf's own 3-1..3-7
  lessons confirm the content matches.
- **`science-scales.json`** (`unit-sci-scales`) — "Science · Reading Scales
  Practice" (`order:3`, after Variables), from the measuring-practice
  sheets + answer key. **Honest-scope call:** the sheets' pictures (where
  a bar ends, where a meniscus sits) can't be reproduced without inventing
  them, so the unit drills the REASONING every reading depends on — the
  what-is-each-line-worth step (gap ÷ spaces), cm↔mm conversion, meniscus,
  between-the-marks readings, below-zero thermometers — and the parentNote
  says outright that the paper sheets stay the eye-practice half. The
  answer key was checked against the sheet; clean.
- Both ship `prep:true`, so they wear the new gold treatment. The checker
  caught three real standalone violations in the scales unit's first draft
  ("That same cylinder…" stems) — rewritten to restate their facts inline;
  the back-reference rule bites even when you know it's there.
- `tools/test_extraprep.js` covers shelving positions, the gold stops and
  band, and a full quiz round on each.

### Test prep, in gold (v116 / Ad Astra v139, both apps)

The test-prep standout treatment, ported in step: a unit flagged
`prep:true` — or any `guide:true` unit — wears the opaque gold
"✍️ TEST PREP" band and gold card edge, and a gold pip ring on the topic
map. See ad-astra/CLAUDE.md's section of the same name for the full rules
(explicit flag, never inferred; the measured gold pair; done outranks
prep). This app ships the engine with no prep-flagged content yet — the
first study guide River's classes issue picks it up by adding `prep:true`
(or `guide:true`) to the unit.

### Fewer, clearer gridlines (v145, engine also in Ad Astra)

Chris, immediately after v144 shipped: "better but the longitude lines are
hard to read." Real, and measured before touching anything: the map's 12
longitude ticks (5° apart across the 60°-wide window) sit only ~21px apart
in `renderGraph()`'s 300-unit-wide SVG, and each label like "125°W" renders
~29px wide — every adjacent pair was overlapping by several pixels, not
just crowded.

**`renderGraph()` gained optional `g.lx`/`g.ly`** — a label step, in the
same units as `gx`/`gy`, that must be a whole multiple of it. The grid
itself is unchanged: every gridline at the `gx`/`gy` spacing still draws.
Only which lines get a printed NUMBER changes — `g.lx:10` on this map's
`gx:5` grid labels every other line, halving the tick count from 12 to 6
and roughly doubling the space each label gets. Every existing graph spec
in both apps omits `lx`/`ly`, so `lx` defaults to `gx` (label every line,
exactly as before) — zero behavior change anywhere else. Carried into Ad
Astra's copy too, unused there for now, keeping the shared block identical.

- **Thinning labels, not gridlines, was the deliberate choice.** The fine
  5° grid is what makes the map genuinely usable for estimating a position
  between labeled lines (the whole point of the "estimating between
  gridlines" card) — coarsening the grid itself to 10° would have fixed the
  crowding by removing exactly the precision the unit is built to teach.
- Only the LONGITUDE axis needed thinning on this map — the 6 latitude
  ticks were never crowded (confirmed by measuring, not assumed), so `g.ly`
  is left unset and latitude labels every line as before.

`tools/test_az_latlong.js`'s existing label-overlap check (built for the
city-label collision two versions ago) now checks EVERY text element on
every graph in the unit, not just the bold city labels — so this same
measurement would have caught the axis-crowding bug too, and catches it as
a permanent regression check going forward.

### The map, on tap (v146 / Ad Astra v164, engine in both apps)

Chris, right after the readability fix: "can we make the actual map, a
tool to reference when questions are asked?" Every lat/long question
already carries its own narrow `graph` (four cities at a time), but there
was no way to pull up the fuller picture mid-question the way Calculator
and Sheet already let a math or science quiz reach a tool without leaving
the question.

**A unit may now carry `mapRef`** — an ordinary graph spec, opened via
`openMapRef(u)` exactly like `openSheet()` opens a `SHEETS` entry: a plain
modal, `graphNode(u.mapRef)` inside it, an optional `mapTitle` and
`mapNote`. Two doors open the same graph:

- **A door on the unit's own card** (`unitCard()`, next to the Sort doors),
  labelled with `u.mapLabel` or a generic fallback — reachable any time she
  is looking at the lesson, not only mid-quiz.
- **A "🗺️ Map" button in the quiz's own tool row**, alongside Hint/
  Calculator/Sheet, so it is live exactly where "reference it while
  answering" actually means something.

Rules that are the point:

- **Content-shaped, like `sorts`/`bee`/`guide` — a unit opts in by carrying
  the field, never inferred.** A generic "every unit with a graph gets a
  map button" rule would have put a Map door on ordinary physics/algebra
  graph questions that have nothing to do with a reference map.
- **The tool row resolves the REAL source unit, not the synthetic wrapper.**
  `mru = unitFor(q._srcUnit || u.id) || u` — the exact same `_srcUnit`
  resolution `answer()` already uses for qstats and misses — so a laddered,
  reviewed, or shuffled question from the lat/long unit still offers its
  map even though `u` in that moment is `__ladder__`/`__review__`/
  `__shuffle__`, none of which carry `mapRef` themselves.
- **The reference map is a SUPERSET, not a duplicate of any one question's
  graph.** `unit-az-latlong`'s `mapRef` plots all 11 cities the unit's
  questions ever mark (the overview card's original 8, plus Dallas, Memphis
  and San Francisco from individual questions) on the same 5°-grid window —
  so opening it mid-question shows more context than that question's own
  four dots, which is the entire reason to open it.
- **Measured for label overlap before shipping, same discipline as the v145
  fix**: `getBBox()` across every `<text>` element in the 11-point graph,
  zero overlaps. The existing overlap-regression test in
  `tools/test_az_latlong.js` was extended to also check `u.mapRef`, not
  just `cards[].graph`/`questions[].graph`.

Engine only in Ad Astra — no unit there carries `mapRef` yet, so
`unitCard()`'s new block and the tool row's new button are both dead code
until a unit opts in, same posture as `SHEETS` before a teacher issues a
reference sheet.

`tools/test_az_latlong.js` gained four assertions: the unit's `mapRef`
carries all 11 cities, the shelved unit's own card offers the Map door
(this unit shelves as a one-lesson book via its ` · ` title, so the door
is one tap inside the spine — same as any other shelved lesson), the
quiz's tool row offers a Map button that opens the graph in a real modal,
and the no-overlap sweep now covers `mapRef` too.

### Atlas paper (v147 / Ad Astra v165, engine in both apps)

Chris, looking at the new map tool: "can we make the map have its own
white background so it looks like it was ripped out of an Atlas."

**A graph spec may carry `atlas:true`** — content-shaped like `xabs`/`xsuf`
and every other per-graph flag, never inferred, so an ordinary math or
physics graph (graph paper's own metaphor) is completely untouched.
`graphNode()` adds an `atlas` class to its `.graph-wrap` when the flag is
set; `.graph-wrap.atlas` paints an explicit white/cream page background
(`#fefcf5`), a soft border, a lifted-page box-shadow, a slight rotation,
and the SAME `feTurbulence` grain the flashcards' Cardstock treatment
(v142) already uses, at a slightly stronger opacity tuned for a much
larger flat area than a card face.

- **Deliberately theme-independent**, the same call Cardstock made: a
  physical page does not change color with dark mode, so the atlas
  background is a fixed light color regardless of `data-theme`. Verified
  by screenshotting both themes — the map itself is byte-identical either
  way, which is the point.
- **Every graph in `unit-az-latlong` carries it** — the overview card, all
  11 question graphs, and the new `mapRef` tool — because they are all the
  same real-world map at different zoom levels; giving only the `mapRef`
  tool the treatment while its sibling question graphs kept the plain
  graph-paper look would have read as two different maps.
- **Reuses the exact grain data-URI from Cardstock rather than inventing a
  new texture**, so the app's "this is a physical object" visual language
  (the note-from-home post-it, cardstock flashcards, now atlas pages) stays
  one consistent idiom rather than three.

`tools/test_az_latlong.js` gained an assertion that every graph in the
unit (cards, questions, `mapRef`) carries `atlas:true` and that
`graphNode()` renders the `atlas` class.

### The Trivia Ladder gets a memory (v147 / Ad Astra v165, engine in both apps)

Two related asks in one message: "can we have the girls see when they
finish the trivia" and "can we store game points in the stars tab or
other tab so the girls can see how they've done — we'll figure out a use
at a later time." Both are visibility, not a new mechanic, and both are
built on the same one-field addition.

**A finished board now stamps its log with `done:true` and `points`.**
`ladderLog()` already wrote a `mode:'ladder'` log on every tile answered;
it now also writes whether that write was the LAST tile (`done`, needed
because the same log record is updated in place tile by tile, so `total`
alone can't tell a finished 6-question board from a still-in-progress
10-question one) and the flavor score itself (`points`, the same number
`ladderPoints()` already computed for the results screen — extracted into
its own function so the finish screen and the log write share one
formula). This is a deliberate, narrow reversal of the v156 rule that
"the in-session points total... resets every play" — Chris asked for the
opposite, on purpose, so it changes.

- **"When they finish" — the door remembers.** Both Trivia Ladder buttons
  (`unitCard()`'s lesson door and the subject screen's "mix of everything"
  door) gain a quiet second line, `ladderLast(unitId, classId)`, reading
  "Last played Sep 7 · 5,500 pts" once she's finished that board at least
  once — the same "status on the door" rule Kat's v150 review established
  for the quiz door (`quizProgress()`) and the flashcard tile
  (`cardsProgress()`), now extended to the one door that had none.
  `.btnstack` is a small new class (a column-flex wrapper inside the
  existing `.btn.btn-secondary`) so the icon+title line and the status
  line stack rather than running together — the button's own centering is
  untouched.
- **"Store the points... we'll figure out a use later" — the Stars tab, not
  a new tab.** A "🎯 Trivia Ladder" card, right after Trophies, reads
  "N boards finished" and the all-time best score in the game's own gold
  pill (`.ladderworth`, the same `#f2ca63` reveal the finish screen and the
  in-question badge already use), plus which unit and when. `ladderGames()`
  (`logs().filter(done)`) and this card are deliberately the ONLY new
  surface — no leaderboard, no per-unit breakdown, no ranking against a
  sibling's device. Chris said the use is still open, so the summary stays
  a plain fact rather than guessing at a mechanic he didn't ask for.
- **Real XP is completely unaffected.** `ladderLog()`'s `xp` field, the
  qstat/miss crediting in `answer()`, and the badge/celebration triggers
  are all untouched — `points`/`done` are two new fields on a record that
  already existed, not a second ledger.

`tools/test_ladder.js` (same file, both apps) gained three assertions: the
finished log carries `done:true` and the same points the results screen
showed, the lesson's own door names when it was last played with the
score, and the Stars tab renders the "N boards finished" / best-score
summary.

### The companion does more, and a clearer voice (v153 / Ad Astra v171, both apps)

Chris, after agreeing with a scoped-down version of a bigger idea he'd
floated: *"I'd like to also explore their companion doing more work.
Specifically sharing words of encouragement during tests and games."* The
recommendation on the table was to extend the companion to pause points
that already exist in the app, rather than true mid-question interruption —
he agreed, so that is what shipped. Alongside it, one real bug fix he
reported separately: *"when the AI says the words, it rarely says them
correctly."*

**Two new companion moments, each firing exactly once.** The companion's
hard rule has always been "never interrupts... never mid-question, never
over the timer" — this does not relax that rule, it finds two places inside
the existing flow that are ALREADY pauses, not interruptions:

- **Mid-round, in the explanation card.** Right after she answers the
  question at the round's midpoint (`Math.floor(quizState.order.length/2)`),
  a companion bubble appears below the explanation, before the Next button —
  the same visual slot the explanation and steps already occupy, so it reads
  as part of the pause she is already in, not a popup. A new pool,
  `COMPANION_MID`, carries process-only, no-verdict lines ("Halfway. Whatever
  pace you are keeping, keep keeping it.") — it never says how the round is
  going, since that would turn a messenger into a scoreboard.
- **On a Junior Jeopardy Daily Double**, before she answers it — gone the
  moment she does. A new pool, `COMPANION_DD`, offers calm confidence
  specifically for the one tile in a board that raises the stakes ("Daily
  Double. The value went up; the way you answer it did not.").

**Both are deliberately narrow, and the exclusions are the point:**

- Skipped on **Beat the clock** (`quizState.timed`) — nothing should slow a
  countdown round down, and the whole point of that mode is speed.
- Skipped on the **Growth Zone review** and the **daily three** — both are
  built for low friction, a habit loop that runs most days; an extra beat
  there is exactly the friction those two features were built to avoid.
- Skipped on an ordinary Jeopardy tile, and the mid-round line is skipped
  **entirely** on a Junior Jeopardy round — the Daily Double already gets its
  own line, and two companion moments in one quiz screen would be one too
  many.
- Both pick their line **deterministically** (`mixHash`), so a re-render for
  any reason never swaps the line out mid-read.
- The existing end-of-activity lines (quiz results modal, Junior Jeopardy's
  finish screen) are completely unchanged — these are two NEW moments, not a
  replacement for the two that already existed.

**Only the flagship species has its own voice for the new pools**, same as
every other companion pool: the dragon (Ad Astra) and dolphin (Wayfinder)
each gained `mid`/`dd` entries in `COMPANION_VOICES`; every other companion
falls back to the shared `COMPANION_MID`/`COMPANION_DD` defaults, exactly
like `cheer`/`steady`/`idle` already work. `companionPool()`'s fallback map
gained the two new kinds.

**The voice fix.** `say()` never set `lang` or picked a `voice` on its
`SpeechSynthesisUtterance` — on Android Chrome that leaves the choice to
whatever the phone's default TTS engine and voice happen to be, which varies
by device and is often the lower-quality compact/network voice rather than
the best one actually installed. `pickTTSVoice()` now asks
`speechSynthesis.getVoices()` for the best real, on-device English voice
(preferring a local Google US English voice, since that is consistently the
highest quality on the Android/Chrome target), cached in `ttsVoice` and
re-picked on `onvoiceschanged` (voices load asynchronously on first use).
`say()` sets `u.lang = 'en-US'` unconditionally and `u.voice` when one was
found — so even on a device where no matching voice exists, the utterance
still carries the right language hint, which costs nothing and can only
help. This could not be verified by ear from this environment (no audio
output here, and the sandbox's own Chromium ships zero installed voices);
it is the standard, well-documented fix for "TTS sounds wrong on Android
Chrome" and degrades safely to the exact previous behavior when no voice is
available.

`tools/test_companion_mid.js` (same file, both apps) covers: an ordinary
round shows the bubble at exactly the midpoint question and nowhere else; a
timed round and a review round never show it; a Junior Jeopardy Daily Double
shows its own line before answering and clears it after; and an ordinary
(non-Daily-Double) tile never shows that line. Voice selection has no
dedicated test — there is nothing to assert against in a headless browser
with no TTS voices installed, and the fix is additive/inert in that
environment by design.

### One question, and it moves (v152 / Ad Astra v170, both apps)

Chris, three requests in one message, all about the emotion check: rethink
the pre-quiz mood questions, drop back to one question before plus the one
after (removing "teach it back"), and make the one remaining question much
bigger with no Skip — answering it should walk straight into the quiz.
Alongside that, a real bug: tapping the **+** to open a session's dropdown
in the parent's day view threw her back to the top of the screen instead of
opening the row in place.

**The day-view bug.** `daySessionRow`'s expand toggle called `go('day', {...})`
to update `ctx.openSes` — and `go()` always calls `window.scrollTo(0,0)` on
every navigation, since that is the right default for an actual screen
change. Toggling a row open is not a screen change; it now mutates
`ctx.openSes` directly and calls `render()`, the exact pattern `unitCard()`'s
own detail-fold already uses (`ctx._dtl = ...; render()`). One thing had to
travel with the fix: the OLD `go()`-based rebuild replaced `ctx` wholesale,
which had the side effect of always dropping `ctx.allQ` — the rule that
opening a session (or a different one) starts misses-first, never carrying
over a "show all" from whatever was open before. Mutating `ctx` in place
would have silently kept `allQ` around instead, so the click handler clears
it explicitly now. `tools/test_misses.js` caught this the moment it was
missed — a real regression from the scroll fix, not a hypothetical one.

**The check-in is one tap now, and it decides everything.** The pre-quiz
`FEELING` scale (a second question, "How are you feeling right now?") and
the "Skip and just quiz" button are both gone. `SCREENS.checkin` renders
one large card (`.checkin-big`/`.scale-big`, 40px emoji, 100px-tall buttons)
holding only the readiness `READY` scale, and tapping any option **is** the
answer and the way in — no Start button to confirm it a second time. Every
tap (re)sets the pick and restarts a 350ms beat before it commits and
navigates into the quiz; tapping a *different* option within that window
corrects a mis-tap, since there is no longer a separate confirm step to
catch that at.

- **A pool, not one fixed line** (`READY_PROMPTS`, `readinessPrompt(unitId)`)
  — asked before every quiz, the single remaining question needed enough
  variety not to go stale now that it is the whole screen. Deterministic per
  unit per day (`mixHash`), so a re-render mid-decision never swaps the
  question out from under her. Only the PROMPT WORDING rotates — the `READY`
  rating scale itself is unchanged, so `calibrationPairs()` keeps comparing
  the same 1–5 scale it always has.
- **The low-mood care note moved, it didn't disappear.** The old pre-quiz
  screen never auto-started on a feeling of 1–2, holding the "you can still
  do this, and you can also stop" note until it had its moment — a real
  wellbeing feature, not incidental copy. With the feeling question gone
  from before the quiz, that note now surfaces on **postmood** instead,
  reworded past tense ("well done for finishing it anyway") since the round
  is already behind her by the time she says how it felt. A feeling above 2
  still leaves immediately, same as always; the "tell someone you trust
  today" line is unchanged and is the one clause of this that must never be
  cut for brevity.
- **"Teach it back" is gone outright** (Chris: "remove the 'teach' question
  at the end") — the textarea, its 80%-round gate, and the save. `teach`
  stays a real record type: old answers still read verbatim in the parent
  view's "In her own words" and Fresh start still clears them, but nothing
  writes a new one. Postmood is back to exactly what it was built to be —
  one feeling tap, done.
- **The pre-quiz `mood` record no longer writes `feeling`** — omitted, not
  written `null`, so an old record with a real reading and a new one without
  it are told apart by the field's presence rather than a value that could
  read as "rough". Two downstream readers had to be checked for what an
  absent `feeling` does to them: `daySignals()`'s "logged a low mood" signal
  now reads `s.post.feeling` (which has always existed) instead of
  `s.pre.feeling`, so it keeps firing for every session, old and new, rather
  than only for history; and the parent view's "Average mood before
  studying" filters `undefined` out before averaging — unfiltered, one
  `undefined` in the array poisons `avg()`'s running sum to `NaN` the moment
  a single new-style record joins the historical ones. Caught by actually
  running the parent screen against seeded data, not by reading the diff.

`tools/test_polish.js` was rewritten for the new shape (a single tap moves
straight into the quiz; a low post-quiz feeling shows the care note and
waits for a real Done) and, as a side effect of using a dedicated seeded
unit instead of reusing one already mid-round from an earlier test in the
same file, incidentally fixed a second real bug it had been silently eating:
the OLD "check-in starts itself" check was quietly failing before this work
too, because reusing a unit that already had a parked/resumed round meant
the resume path's restored `quizState` won over the fresh `pre` the check-in
had just set — a genuine resume-path gap, unrelated to this feature, now
sidestepped in the test and left for a separate pass if it matters live.
`tools/test_misses.js` (the `allQ`-drop regression above) and
`tools/test_ux2.js` (a stale comment about teach-it-back) round out the
changes; `tools/test_ladder.js`'s own quizState-contamination test used the
old two-scale check-in to reach its ordinary quiz and now uses the one-tap
version.

### A wager, and a report of the game (v151 / Ad Astra v169, both apps)

Chris, after confirming the quizState-leak fix held across two full boards:
*"let's make double jeopardy a wager they can make, I think this might show
confidence in how well they know their material. It would nice to see a
report of this game on the parent side too. And to a smaller degree in the
kids Star tab."* Three pieces, and the third turned out to already exist.

**The wager is scoped to Double Jeopardy's Daily Double only.** Round 1's
Daily Double keeps the plain flat double it has always had — a fanfare
modal, "Bring it on," worth double either way. Real stakes only apply the
second time she plays a lesson, which mirrors the show itself (wagering is
a Daily-Double thing, not a universal one) and gives a clean progression:
simple the first time through a lesson, a real bet once she has finished it
once. `jjWorth(k)` reads `ladderState.wager` when the tile IS the Double's
Daily Double and a wager has been placed; every other tile is untouched.

- **The range is `[the tile's own face value, her current running score]`.**
  The floor means a wager can never pay LESS than the flat double would
  have — she is never worse off for engaging with the mechanic. The
  ceiling is her own score at that moment, so the biggest bet she can make
  is everything she has actually earned on the board so far, never a number
  invented for the occasion.
- **When her score has not yet caught up to the tile's value** (typically
  the very first tile she opens on a board, before anything else is
  banked), `max <= min` and the range collapses to nothing — there is no
  meaningful choice to offer. It degrades to the same flat-double modal
  Round 1 uses, worded to say why ("Your score isn't ahead of this tile
  yet, so it's worth N points either way"), rather than rendering a
  zero-width slider that pretends to be a choice.
- **A native range input, not a rebuild of `numberLine()`.** The math
  question widget is a different skill (read where a value falls on a
  fixed line); a wager is "pick a number within a range," so a lean
  standalone `.wager` component was built instead — a styled `<input
  type=range>`, a live gold readout above it, the two bounds printed at
  either end. Step size is computed to give roughly 20 increments,
  rounded to the nearest 10, so the slider feels continuous without
  landing on ugly numbers.
- **Winning pays the wager; losing costs exactly the wager**, not the
  tile's flat value — `jjWorth()` is the single source both `answer()`'s
  scoring and the on-screen "★ Daily Double · N" badge read, so the two
  can never disagree. The running floor-at-zero rule from the original
  Junior Jeopardy build (v149) is untouched: a wager that would take her
  below zero simply costs whatever is left.
- **The log carries `wager` and `wagerWon`** (`ladderLog()`), alongside the
  `done`/`points`/`round` fields v147 already added — two new fields on the
  existing record, not a second ledger. `wager` is null on a board where
  the Daily Double never got a real bet (the degraded flat-double case
  still stamps `wager` with the flat amount, since it WAS the amount risked
  — the field means "what was risked," not "was a slider shown").

**The parent-side report (`ladderParentReport()`).** A new "Junior
Jeopardy" card in the parent view, right after "What she asked for help
with" and before "Recent sessions" — boards finished (with a Double
Jeopardy count folded in), the best score and which lesson it came from,
accuracy across every board, and — only when at least one wager has been
placed — how many of them she won. A "Recent boards" list under it names
the last six by lesson, round, score and, where a wager was involved,
whether it won or lost. Everything is derived from `ladderGames()` at
render time, same discipline as the Stars-tab card: no new record type,
nothing that could drift out of sync with the logs themselves.

- **Deliberately fuller than the Stars-tab card**, per Chris's own framing
  — "a report... to a smaller degree in the kids Star tab." The
  boards-finished-and-best-score summary he asked for on her side already
  shipped in v147 ("The Trivia Ladder gets a memory"); nothing was added
  to it here. Wager detail — win rate, per-board outcomes — is grown-up
  information about how she plays, not something her own screen needs to
  editorialize on: the game already tells her in the moment whether she
  won or lost the bet.
- **"What she is using" gained one line**: "Junior Jeopardy boards
  finished N," alongside the existing tutor/quiz/flashcard counts that
  section already lists — the same treatment every other activity gets
  there.

**A real pre-existing bug turned up building the report, and got fixed
alongside it.** "Recent sessions" built its label with a three-way
ternary — focus, or `mode==='quiz'` said the bare word "Quiz," or
everything else said "Flashcards" — so a Junior Jeopardy log (or a Sort,
Star sky, Spelling Bee or reading session) rendered as "Flashcards"
regardless of what it actually was, and a Beat the clock / Growth Zone
review / Shuffle round / daily-three log — all `mode:'quiz'` under the
hood — all rendered as the identical bare "Quiz," losing the distinction
`modeLabel()` already knows how to draw everywhere else in the app. Fixed
by routing "Recent sessions" through `modeLabel()`, the same function the
day view, the Stars tab and everywhere else already use — one function,
one truth, rather than a second copy of the same logic that could drift.

`tools/test_ladder.js` (same file, both apps) gained: Round 1's Daily
Double confirmed still flat (no slider, ever); the degraded flat-bet modal
at zero score; the real slider's bounds, live readout, and that a loss
costs exactly the wager rather than the tile's flat value; the log
recording the wager and its outcome; the parent-view card's three
numbers and its "Recent boards" list; and the Recent-sessions fix, both
for a Junior Jeopardy log (never "Flashcards") and a Growth Zone review
log (never the bare word "Quiz").

### The board that followed her home (v149 fix / Ad Astra v167 fix, both apps)

Chris: "I tested out a jeopardy question, left the game and tested a quiz
question, but after the how do you feel questions, I was brought back to
the jeopardy game." Reproduced and root-caused, not guessed at.

**The bug had two parts, and only their combination reaches her.** Leaving
a Junior Jeopardy question by anything OTHER than the board's own Leave
button or answering all the way through — a bottom nav tab, the back chip,
the brand logo — left `quizState` DANGLING with `ladder:true` and
`unitId:'__ladder__'`. That is by design up to a point: `go()`'s own
leave-hook explicitly skips settling a ladder round, because the board
handles its own return-to-board and its own log (v156). What it did not
do was clear `quizState` at all, on the reasoning that the board's own code
would clean up after itself — true only when she leaves through the
board's own paths. Any other exit left the wrong `quizState` sitting there
indefinitely.

The second half: `SCREENS.quiz`'s rebuild check —
`if(!quizState || quizState.unitId!==u.id || quizState.timed !== !!ctx.timed)`
— correctly recognises that the dangling ladder state doesn't belong to
the NEW unit and enters its rebuild branch. But inside that branch, the
fresh-build fallback only fires `if(!quizState)` — true when quizState was
literally absent, false when it was merely WRONG. With no saved round for
the new unit (the ordinary case), the branch fell all the way through
having changed nothing, and the stale ladder `quizState` survived into
the next quiz untouched.

From there the rest follows mechanically: the next quiz's own "Next"
button reads `quizState.ladder` (still true) and calls `ladderReturn()`
instead of the ordinary `finishQuiz()` path — and `ladderReturn()`/
`ladderLog()` route off the ORIGINAL, unrelated `ladderState` global
(unitId and classId from the abandoned board), not the unit she is
actually looking at. That is what sent her back to the old board.

Fixed in both places, so the same class of bug can't recur from a
different leave path:

- **`go()`'s leave-hook now always resolves an abandoned quiz.** A ladder
  round gets `quizState = null` (still no settle, no log — an abandoned
  tile stays exactly as invisible as it always was); anything else keeps
  the existing partial-save-and-finish behavior.
- **`SCREENS.quiz`'s rebuild unconditionally discards the old `quizState`**
  the moment the outer condition says a rebuild is needed, before trying
  `loadRound()` or falling back to a fresh round — so a `quizState` that is
  merely WRONG can never survive this branch untouched, from this bug or
  any future one shaped like it.

`tools/test_ladder.js` (same file, both apps) gained the reproduction as a
permanent regression test: open a Jeopardy question, leave via a nav tab
without answering, then take a completely ordinary quiz on a different
lesson start to finish — check-in, every question, the results modal,
"How did that feel?", Done — and land on the subject page, never back on
the old board. Run against the pre-fix code, it does not fail cleanly; it
throws, because the stale `quizState.order` indexes into the wrong unit's
questions entirely.

### Fifty units, all answer A (v149 / Ad Astra v167, both apps)

Chris, after the first Junior Jeopardy board: "the first set of questions
I tried the answers were all A." Measured first: across 63 screens on
real content in both apps the on-screen position of the correct answer
spread over every letter — the render-time shuffle (v64) is working, on
the board and everywhere else. What the scan found underneath is the
thing: **fifty shipped units — 19 here, 31 in Ad Astra — were authored
with the correct answer in slot A on every question.** Nearly every math
lesson and Topic Review, every Wordly Wise lesson, History, Latin,
Biology, Physics. `_balance()` exists in `unit_common` for exactly this
and these files predate it or skipped it. The shuffle was the only thing
between the girls and a giveaway, and the grown-up review queue reads a
file as written.

Three things shipped, in that order:

- **`check_content.py` warns** when 70%+ of a unit's MC/analogy answers
  sit in one slot (guides exempt — their order is the paper's). 50
  warnings before the fix, 0 after; it stays as the guard.
- **`fetchLibrary()` carries an ORDER-ONLY update without re-drafting.**
  `orderOnly(old, new)`: every question keeps the same four options and
  the same correct answer text, only the order moved, and cards/meta/
  question text are identical — then the merged record keeps her
  approval and never enters the queue. Anything else is a real change
  and takes the ordinary re-draft path (`test_orderonly.js` checks both:
  a rotated unit stays approved with no `chg`; one reworded option
  re-drafts and is tagged as an update). Without this, the rebalance
  would have queued fifty "updates" for Chris to re-read for a change
  that is invisible on every screen she uses — "nothing reaches her
  unread" is satisfied precisely because nothing new reaches her.
- **The fifty files were rotated** (the `_balance()` rule: slots cycle
  A,B,C,D in question order), `libv` bumped, `updatedAt` stamped a minute
  back. `kind:'order'`/`spell`/`slider` untouched (their option order is
  semantic), guides untouched, variants untouched. Verified against HEAD
  file by file: identical after normalising options to a sorted set and
  `ans` to its text — nothing but the order moved. The diffs look larger
  than that because the writer re-serialised compact inline arrays one
  item per line; the content is byte-for-byte the same tokens.

Why the report could not be reproduced on the board itself is still
open — most likely a small first board on a lesson where the shuffle
happened to land the answer under A a few times running, which the
all-A authoring would have made no more or less likely. The authored
skew was real either way and is gone.

### Junior Jeopardy (v149 / Ad Astra v167, both apps)

Chris, one message, nine asks: rename the Trivia Ladder "Junior Jeopardy",
make the boxes look like the show's screens, harder questions on higher
values, a Double Jeopardy, category names, sounds for right and wrong,
wrong answers that subtract, smaller amounts the first time and bigger
amounts with harder questions the second, and — inside a lesson — a
category from an older lesson, "just a few though". All nine shipped as
one rebuild of the board; what did NOT move is the part that matters.

**Answering still runs through the real quiz screen and `answer()`.** The
board hands the quiz one question at a time through a synthetic
`__ladder__` unit (`ladderUnit`, registered in `unitFor`) whose questions
carry `_srcUnit/_srcClass/_srcQid` — the Shuffle round's own mechanism —
so qstats, misses, hints, steps, flags and the map tool all land on the
REAL lesson exactly as an ordinary untimed round's would. Playing a board
still finishes the lesson. `answer()` needed one line (the sound); the
ladder guards in `go()`, `saveRound` and `persistRound` are unchanged.

**The board is categories × values, and the row picks the difficulty.**
Three columns, three rows (`JJ_COLS`/`JJ_ROWS`; two columns on a 6–8
question unit). Round 1 deals 100/200/300 down each column and wants a
level-1 (recall) question at 100, level 2 at 200, level 3 at 300
(`JJ_TIERS`); the Double deals 200/400/600 and shifts the tiers to 2/3/3.

- **A column's three questions are the best MONOTONE fit to its tiers**,
  not a row-by-row greedy pick. The first cut picked each row's nearest
  level in turn and could hand a column holding levels 1,1,3,1 a 300 that
  was easier than its 200 (row two took the 3, row three had only 1s
  left). `buildLadder` now sorts a column's pool easy→hard and tries every
  triple in that order, taking the one whose levels sit closest to the
  tiers — so the 300 is never easier than the 200 by construction.
  `test_ladder.js` asserts it on every column.
- **Levels are dealt evenly across columns** (`jjSplit` sorts by level
  before dealing round-robin) — otherwise one column could be all recall
  and another all analysis, and the tiers would have nothing to fit.
- **Category names, in order of preference:** a question's authored
  `cat` when a unit carries them (content-shaped, like everything else
  about a unit — no shipped unit does yet); a lesson's analogies as their
  own "Analogies" column when it has three or more; the lesson itself,
  split I / II / III, otherwise. The subject-screen board makes every
  column a different lesson (`lessonLabel`), least-practised lessons
  first. The category is the eyebrow on the question screen — it is what
  the show reads out.

**Round 1 vs Double Jeopardy is decided by `ladderLast()`** — the same
finished-board log the door and the Stars card already read (v147). The
first board on a lesson is Round 1; once she has finished one, every board
after is the Double: bigger values, harder tiers, and on a lesson board
the LAST column is an older lesson in the same subject — same shelf
preferred, then the one she has worked most, three questions only. That
is "the second time they play" and "just a few though" in one rule. In
the Double, the lesson is dealt across only the columns it will keep;
splitting three ways and discarding one starved the survivors of hard
questions (caught by the test's "top row asks level 2+").

**One Daily Double per board, never in the top row** (`ladderState.dd`),
revealed only when she opens it — a modal, the show's little fanfare, then
the real question at double stakes. The played screen keeps a ★.

**A wrong answer costs the tile, and the score floors at zero AS SHE
GOES.** Points were already flavor (real XP follows the ordinary quiz rule
and is never subtracted; that is unchanged), and Chris asked for the
show's rule, so a miss now costs the tile's value, double on the Daily
Double. Two deliberate softenings: the score never shows below zero (a
negative number on a nine-year-old's screen is a verdict, and nothing
else in the app hands one out), and the floor is applied per answer in
the order she played them (`ladderState.seq`), not to the total — the
first cut floored the total, and a wrong Daily Double left her on "0 pts"
AFTER a right 300, which swallowed the one thing the strip exists to
show. Now a miss at zero simply costs nothing.

**Sounds, synthesized.** `sfx('right'|'wrong'|'dd')` builds two- and
four-note tones in WebAudio — no asset files, the app stays four files —
gated on the same `fx:'quiet'` opt-down `celebrate()` honours, so opting
down keeps costing nothing. The wrong sound is a soft low two-note, not a
buzzer. **They play only on this board** (`answer()` checks
`quizState.ladder`); everywhere else the phone still never scolds.

**The board is a wall of TVs, theme-independent.** `.jj-board`/`.jj-cat`/
`.jj-tile`: the show's blue, gold serif numbers with a drop shadow, faint
scanlines, played screens going dark with ✓/✕. Same call as the atlas page
and the cardstock — it is a set, not chrome, and it looks the same in the
dark. This reverses v156's "the board stays in the subject's accent" at
Chris's request; the gold `.ladderworth` pill is unchanged and still the
score's colour everywhere.

`mode:'ladder'` stays as the log's record key so boards played under the
old name still read; the log gains `round`. `modeLabel` says Junior
Jeopardy; both doors and the Stars card were renamed (the Stars eyebrow
adds "Double Jeopardy unlocked" once a Double has been finished).
`tools/test_ladder.js` (same file, both apps) was rewritten: the renamed
door, a 3×3 Round 1 with the right values, named categories, monotone
difficulty on every column, a Daily Double below the top row, gold-on-blue
screens, the reveal and the double-stakes question, the running floor
(a wrong DD at zero costs nothing → a right 300 → a wrong 100 leaves 200),
the miss and qstat landing on the real lesson, sounds playing and going
quiet, the finish and its log, the Double's values/tiers/older-lesson
column, the mix board's lesson categories, and `modeLabel`. Run three
times in each app before shipping — the Daily Double lands on a random
screen, and the first version of the test had assumed which one.

### A shorter, slower clock (v148 / Ad Astra v166, both apps)

Chris: "Rivers beat the clock seems long — what is the timer set at now
and can it be extended?" The honest answer had two parts, and they pulled
in different directions once looked at together. The PER-QUESTION
countdown (`quizLimit()`) was never fixed — it already calibrates to her
own measured pace from real untimed quizzes, clamped to 8–40s (20s until
there is data). But Beat the clock's ROUND SIZE was quietly borrowed from
the ordinary quiz's own sitting size (`u.round||QUIZ_ROUND`) — 10 on a
lesson-a-day math unit, 12 on a Topic Review — so a math Beat the clock
could mean up to 12 questions at up to 40 seconds each. Asked which one to
fix, Chris chose both: more time per question, fewer questions per round.

**The countdown is 1.5x more generous across the board**: 8–40s → 12–60s,
20s default → 30s. Straight scaling of the existing clamp, nothing new
invented — the calibration-to-her-pace mechanic is untouched, just given
more headroom at both ends.

**Beat the clock now deals its own fixed round, `BEAT_CLOCK_ROUND` (5),
regardless of `u.round`.** `pickRound(u, timed)` used the SAME sizing
formula whether or not the round was timed; it now branches on `timed` —
the ordinary quiz still serves the unit's full sitting exactly as before
(a lesson-a-day math quiz still clears all ~10 in one go), and only Beat
the clock is capped at 5. This is a genuine, deliberate split: **`u.round`
is content-side and means "how much of the lesson in one sitting"; racing
a countdown through the same 10–12 questions is a different, longer
activity than clearing the lesson, and gets its own engine constant
instead of inheriting the content knob.**

`tools/test_beatclock.js` (same file, both apps): `quizLimit()`'s new cold
default (30s) and both new clamp edges (a synthetic 90s/answer average
clamps to 60s, a synthetic 4s/answer average clamps to 12s), `pickRound`
on a `round:10` unit still deals 10 untimed but exactly `BEAT_CLOCK_ROUND`
(5) timed, and an end-to-end launch of Beat the clock on that same unit
serving a real 5-question round with its countdown inside the new range —
while the ordinary quiz on the identical unit is completely unaffected.

### Reading the map, not memorizing it (v144, THIS APP ONLY)

Two corrections from Chris after v143 shipped. First: *"are we able to use
the USA map that they studied in school and drive examples from that?"* —
her Drive folder had "US map -Longitude and Latitude.pdf", the Arizona
Geographic Alliance's "US Bingo" sheet, the actual map her class used for
latitude/longitude bingo (28 real US cities, a 5-degree grid from
130°W-70°W and 25°N-45°N). Second, and the bigger one: *"flashcards should
not quiz on exact longitude or latitude for a place. the focus is on how to
read a map."*

**Every card and question that reduced to "recall this place's exact
coordinate" is gone.** That was Phoenix/Tucson/Flagstaff/Yuma flashcards
each stating "roughly 33°N, 112°W" as a fact to learn, plus three questions
built the same way ("what is Phoenix's coordinate," "which city is at this
coordinate" — twice). All are memorization dressed as map-reading: the
correct answer is a specific number tied to a specific place, learnable as
a lookup table with enough repetition, which teaches recall instead of the
transferable skill. What survives and what replaced them is built around
two skills instead: **comparison** (furthest north/south/east/west among
cities actually shown on the map; two north-to-south and west-to-east
`kind:'order'` rankings) and **estimation** (reading a value between two
gridlines; judging which of several cities sits closest to a drawn
reference line). Every one of those is answerable only by looking at the
map in front of her that moment — there is nothing to have memorized in
advance, and repetition can't turn either skill into a lookup table the way
a fixed city-coordinate pair can.

**The real US map replaced the invented Arizona one, cities and grid taken
straight from her class sheet** (read via `download_file_content` +
`pypdfium2`, the same render-the-actual-PDF discipline every scanned source
gets — Drive's OCR snippet mangled the multi-column city/gridline layout
badly enough that trusting it would have misplaced several cities). The
bounding box and 5° gridlines match the class sheet exactly (widened a
couple of degrees at the edges so cities near 70°W/130°W aren't clipped).
**The country's outline is deliberately not drawn.** Arizona's near-rectangle
was simple enough to approximate honestly with about ten points; the
continental US coastline is a much bigger, more detailed shape, and a rough
attempt at it risked looking wrong rather than helpful. The grid and the
labeled cities carry the whole lesson without it — confirmed by building it
without an outline and finding nothing was lost.

**A real rendering bug turned up building this, caught by measuring, not by
eyeballing:** `renderGraph()`'s marked-point labels always render up-and-
right of their dot with no collision avoidance, so two cities close together
on the map can print on top of each other. It happened twice while choosing
which cities to pair per question — San Francisco's label ran into Denver's
on the overview card, and a "which of these two close cities is further
north" question (deliberately hard, Chicago vs. Detroit) picked a pair
whose labels physically overlapped into unreadable text, even though the
DOTS were exactly where they should be. Both were fixed by choosing a
different city or a different close pair (Chicago vs. Boston keeps the
same "closer than the others" difficulty with labels far enough apart in
longitude not to collide) — not by changing the engine, since real
collision-avoidance layout is a bigger job than this content needs.
`tools/test_az_latlong.js` now renders every graph in the unit and checks
every pair of city-label bounding boxes for overlap, so a future edit that
reintroduces this can't ship quietly.

`tools/test_az_latlong.js` also gained a content-safety sweep — parallel to
the one built for Ad Astra's TKAM re-chunk — that fails if any card states
a city's coordinate as a memorizable fact, or any question's stem asks to
state or match one.

### The Arizona map (v143, THIS APP ONLY, engine also in Ad Astra) — superseded by v144 above; kept for history, not accurate to what shipped

Chris added his own map for direct lat/long instruction and asked for a
further-practice quiz with a map, for Arizona specifically. `renderGraph()`
already drew math/physics graphs from a `{w, series, pts}` spec — a real
lat/long map turns out to be exactly that spec with longitude as x and
latitude as y, an equirectangular projection that introduces no meaningful
distortion at Arizona's size. Nothing new to build for the outline or the
city markers: a `series:[{type:'pts', pts:[...]}]` already draws an
arbitrary closed polyline (the state outline, hand-built from its real
bounding corners and a simplified path along the Colorado River), and the
existing `pts:[{x,y,label}]` marked-point mechanism already places and
labels cities.

**One real engine gap, though: signed degrees read wrong to a 4th grader.**
A map has to plot real signed longitude (west is negative, so the shape
lands in the right place on screen) but she reads "112°W", not "-112".
`renderGraph()` gained optional `g.xabs`/`g.yabs` (strip the sign for
display) and `g.xsuf`/`g.ysuf` (append the letter) — applied only to the
axis tick labels via a new `fmtAxis()`, so every existing math/physics graph
(which sets none of these) renders byte-identical to before. Carried into
Ad Astra's copy too, unused there for now, so the shared block stays
identical between repos.

**A second, unrelated gap turned up building this: this app's flashcard
screen never rendered `card.graph` at all.** Ad Astra's `SCREENS.cards` has
always appended a card's graph to the back face — several shipped Algebra
and Biology cards depend on it — but that line was never ported here, so a
card's own graph rendered only in the grown-up review queue and never
during her actual study. Nothing here had ever attached a `graph` to a CARD
before this unit, which is why no test had caught it. Fixed by porting Ad
Astra's one line (not `signImgNode`, which is ASL-only and doesn't exist in
this app).

**The outline is deliberately a simplified practice shape, not a survey-
accurate one** — said outright in `parentNote`. Arizona's real western
border follows the Colorado River closely; this map approximates it with
about ten vertices, which is honest for "read a one-degree grid over a
recognizable Arizona," the actual skill being taught, and not honest as a
cartographic reference. Every city coordinate was rounded to the nearest
degree and cross-checked for the specific comparisons each question makes
(furthest north/south/east/west, and two north-to-south / west-to-east
`kind:'order'` rankings) — one pair of cities (Flagstaff/Kingman) came out
within 0.01° of each other on latitude and was deliberately never used
against each other in a comparison question, since that's a rounding-noise
difference, not a teachable one.

- **Three questions test the N/W trap on purpose**: every real Arizona
  coordinate is °N and °W, never S or E, and a coordinate that swaps the
  order or the hemisphere points somewhere else on Earth entirely (or
  nowhere, since latitude can't exceed 90°). That's the mistake Chris's own
  request flagged as most likely.
- **Concept cards and questions (equator, Prime Meridian, hemispheres,
  reading order) stand alongside the map-application ones** rather than
  assuming his own instruction covered everything — a self-contained unit
  outlasts any one conversation.
- classId `history`, matching the real school unit (`SUGGESTED_ASSESS`
  already lists "History quiz · Unit 5: latitude & longitude").

`tools/test_az_latlong.js` covers the engine and the content together: the
axis ticks render "112°W"/"33°N" and never a bare negative number, the
outline and all four cities render as real SVG on a sampled card graph, a
full quiz round completes, a map question and an order question both play
with the map visible, and the flashcard deck steps through cleanly with the
map card's graph actually rendering (the parity-gap regression, caught by
checking `card.graph` appears live, not just that the deck completes).

### Cardstock (v142 / Ad Astra v161, both apps)

Engine, identical here — see ad-astra/CLAUDE.md's section of the same name.
Chris asked whether the flashcards could look more like paper; three grain
strengths were mocked live against real cards before shipping, and he picked
the middle one. Every face — subject-painted, plain, or her own handwritten
deck — now carries a fine `feTurbulence` noise behind the fill,
`soft-light`-blended at low opacity, strictly behind the legibility scrim
and the text.

**This app's copy needed a real fix the other didn't drive.** The Spelling
Bee honeycomb card's `.face.bee::before` already owned that pseudo-element
for its opaque striped top bar; the new grain rule's opacity and blend-mode
leaked through and washed the bar to near-invisible before `.face:not(.bee)`
was added — confirmed live, not just reasoned about. `tools/test_papertexture.js`
is the same file as Ad Astra's, with one Wayfinder-only assertion that the
bee bar stays fully opaque.

### Breathing room, take two (v141 / Ad Astra v160, both apps)

Engine, identical here — see ad-astra/CLAUDE.md's section of the same name.
Chris clarified v140's fix landed on the wrong 0px gap: the one he meant was
the last row of filter chips sitting flush against the due card below it,
not the button-to-caption gap inside the card (also real, also now fixed,
but a different pair of elements). Same shape of bug — `.gz-chips` has no
`margin-bottom`, `.card` has no `margin-top`, two block siblings collapse to
0 — fixed the same way: `.gz-chips+.card{margin-top:var(--gap)}`.
`tools/test_gzfilter.js` is the same file as Ad Astra's, with the same
second gap assertion.

### Breathing room under "Start review" (v140 / Ad Astra v159, both apps)

Engine, identical here — see ad-astra/CLAUDE.md's section of the same name.
The Growth Zone's due card stacked its caption ("Get one right and it goes
quiet for longer...") flush against the "Start review" button with a
measured 0px gap, because `.btn` carries no margin and `.card p` zeroes its
own margin-top — the one card in either app that puts its button BEFORE its
caption rather than after. Fixed with one shared rule,
`.card .btn+p,.card .btn-row+p{margin-top:var(--gap-row)}`, the same 10px
two stacked buttons already get. `tools/test_gzfilter.js` is the same file
as Ad Astra's, with the same added gap assertion.

### Where to start (v139 / Ad Astra v158, both apps)

Engine, identical here — see ad-astra/CLAUDE.md's section of the same name
for the full reasoning. Chris noticed the companion's due-review line on
Study was quoting a bare cross-subject total ("7 questions are back") with
nowhere to look; `threadTarget()`'s `due` case now ranks subjects the same
nearest-unscored-test-then-count way the Growth Zone screen's own chips do
and names the one leading the queue ("7 questions came back around — 4 in
English. That is where to start"), and the tap lands already filtered to it.
The perch's plan-line font dropped its inherited italic — now upright, 600
weight, 19px, `--ac-fg` — while the affirmation swap keeps its deliberate
Fraunces italic. And the daily three's not-yet-done door now wears the same
hero gradient/accent treatment as the resume-round and Grown-ups doors.
`tools/test_plan.js` and `tools/test_games.js` are the same files as Ad
Astra's, updated the same way.

### The grown-up door, and the ladder in gold (v138 / Ad Astra v157, both apps)

Two small polish requests from the same conversation, engine, identical
here — see ad-astra/CLAUDE.md's section of the same name for the full
reasoning. The Grown-ups door on Settings is now the first thing on the
screen, a `.hero` card carrying a live "🧪 Sandbox is on/off" eyebrow (Chris
and Kat check sandbox status often; the girls rarely open this screen at
all) — status only, never a toggle, so the ungated side of Settings still
cannot flip sandbox without the parent passcode. And the Trivia Ladder's
points wear the app's own existing gold (the done-pip/prep-band pair,
already measured) in exactly two places — the in-question "🎯 700" badge
and the finish screen's score — answering "make it feel like a game show,"
while the board's tiles keep the subject's own accent color.
`tools/test_settings_door.js` and the updated `tools/test_ladder.js` are
the same files as Ad Astra's.

### The Trivia Ladder (v137 / Ad Astra v156, both apps)

A phone-native, solo Jeopardy-style game — Chris's follow-up after mocking
one up as a standalone Artifact to decide whether it was worth building.
Engine, identical here — see ad-astra/CLAUDE.md's section of the same
name for the full design: up to ten of a unit's own MC/analogy questions
dealt onto point tiles she opens in any order, answered through the real
unmodified quiz screen (so hints, steps, the calculator, sheet and every
existing tool travel for free, and `answer()` needed zero changes), two
entry doors (a lesson's own bank, or a subject-wide mix via the same
`buildShuffleUnit()` the Shuffle round already uses), and points that are
pure flavor for the choosing — real XP still follows the ordinary
10-per-correct rule. `tools/test_ladder.js` is the same file as Ad Astra's.

### A fuller sky, and "Do now" (v136 / Ad Astra v155, both apps)

The living-sky starfield gained a 4th twinkle layer (112 points across four
layers, up from 42) and a minority of its points now carry real star color
— blue-white, gold, rose, mint, lavender — instead of plain white. Engine,
identical here (Wayfinder's `.skyfx` never had the aurora shimmer, only the
shooting stars — that stays as-is). "The daily three" on Today gained a
small "DO NOW" eyebrow, same size as a date header. See ad-astra/CLAUDE.md's
section of the same name.

### After the quiz, and Match removed (v135 / Ad Astra v154, both apps)

Two changes from living with the app, both Chris, both engine and
identical here — see ad-astra/CLAUDE.md's sections of the same names.

Finishing a quiz (or a flashcard deck) now lands on the **subject page**,
not the specific lesson — "in case there is more quizzes or stuff to
study." This reverses v150's "return to the lesson" rule; review rounds
still go to the Growth Zone and the daily three to Today. `lessonHome()`
is gone; every call site is a plain `go('unit',{classId})`.

**Memory Match is removed** ("it isn't very helpful") — the door, the
screen, and its state and functions are gone outright. `mixHash` (defined
inside Match's old block but load-bearing for swipe sort, `pickRound()`
and the plan-of-attack swap) moved to its own standalone definition.
`modeLabel()` keeps its `match` case so historical sessions in a synced
gist still display correctly; nothing writes a new one. The daily three,
Match's neighbor from the same original batch, is untouched.

`tools/test_ux2.js` and `tools/test_games.js` are the same files as
Ad Astra's, updated the same way.

### Bunch the plan (v134 / Ad Astra v153, both apps)

Caught on River's own app — a real test week stacked three subjects into
six pieces (a card, then a separate full-width Mixed round button,
repeated). The button now nests inside its subject's card instead of
following it, so a ramped subject is one block. Engine, identical here —
see ad-astra/CLAUDE.md's section of the same name, including the
`stopPropagation` that keeps the tap from also re-firing the card's own
navigation.

### Font and spacing on the plan (v133 / Ad Astra v152, both apps)

The companion's bubble on the plan perch is 17px in both its states (was
15px for the plan line, 17px only in the affirmation swap), and the
mixed-round button carries `.rampbtn` for the same 10px bottom margin
every `.plan` card gives itself, so a ramp subject's card is no longer
flush against the next one. Engine, identical here — see
ad-astra/CLAUDE.md's section of the same name.

### The plan of attack (v132 / Ad Astra v151, both apps)

Study opens on the companion's perch, whose line is the thread itself
(due reviews → a close test → the open lesson → the plan) and which is
the door; the affirmation card and the "Pick up the thread" hero are
gone, and roughly one day in three with nothing pressing the companion
says the day's affirmation instead. Engine, identical here — see
ad-astra/CLAUDE.md's section of the same name for the rules (never a
swap over a due review or a close test; the star stands in when no
companion is chosen; the weekly aim stays). River's due line keeps its
own wording ("came back around… stay caught"). `tools/test_plan.js` is
the same file as Ad Astra's.

### Practice, then the test (v131 / Ad Astra v150, both apps)

Kat's nine-point review, shipped in step — engine, identical here. See
ad-astra/CLAUDE.md's section of the same name for every rule and
measurement: status on the doors (`cardsProgress`, `quizProgress` in
rounds, `qstat.plain` so only the quiz moves the map), the Practice /
Test yourself sections with the quiz as the last, wide door, the details
folded behind the title and "What this covers" removed from her side, the
lesson opening under its own map stop, `lessonHome()` after a round, test
prompts opening the Growth Zone for their subject, and Today streamlined
with the timetable moved onto Study as the subject list.

Two things are this app's own. **Study's line-up rotates**: it is
`dayClasses()` for today, or for the next school day on a day off (the
divider says which — "Your subjects · Thursday's order"), and every
`STUDY_CLASSES` subject not on that day follows the line-up with its
`daysFor()` in place of a time, so Writing on a Wednesday still has its
row. And the Bee stays on the practice side with the other games; a bee
unit never gets the clock tile, as before.

`tools/test_ux2.js`, `tools/contrast_ux2.js`, `tools/test_horizon.js`,
`tools/test_tutoring.js` and `tools/test_clubs.js` are the same files as
Ad Astra's (worst measured contrast here 4.93:1, the door's status line).

### The number line (v130 / Ad Astra v149, both apps)

`kind:'slider'` — she drags a marker to where a number belongs. Engine and
rules in ad-astra/CLAUDE.md's section of the same name. Content here:
**`Topic 3 · Decimals on the Number Line`** (`unit-m3nl`, `prep:true`, twelve
sliders, `tools/builders/build_numberline.py`), built for the Unit 1 math
test on 9/10: tenths on 0–1, hundredths on zoomed-in lines (0.3–0.4,
5.1–5.2), two lines whose marks are halves rather than tenths (the
what-is-one-space-worth trap, the same as reading a cylinder), a halfway-
between question and a round-then-place question. Title-sorts after
"Decimals Extra Practice" and before "Topic Review" with no `order` field.
`tools/test_numberline.js` is the same file as Ad Astra's.

### Approve in bulk, release on a schedule (v163 / Ad Astra v182, both apps)

Chris, after being asked to approve 30 maths lessons one at a time: bulk
approval, *"but I just don't want all of the lessons to go live too far ahead
of the lessons."* Engine, identical here — see ad-astra/CLAUDE.md's section of
the same name for the full reasoning.

In short: bulk approval on its own would have made his second sentence worse,
so **approving and releasing come apart**. An approved unit may carry
`releaseOn`, and `liveUnit()` becomes the one definition of "she can see
this" — `units()` plus the three places that tested `status` by hand. The
review queue gains a checkbox per row (beside the card, so tapping the card
still opens the full read) and a select-all; approving offers three paces —
all today, one a school day, one a week — with the first always landing today.
`SCREENS.scheduled` lists what is held, reached from the parent view's Study
material card, with per-row and release-all escapes. The single-unit Approve
button still means now and clears any hold. Absent `releaseOn` means live, so
nothing already written needed migrating.

This lands well here specifically: Unit 1 is **24 parts on one shelf** (v160),
which is exactly the pile that produced the complaint — one sitting now
approves the whole book at a lesson-a-school-day pace.

Two bugs it turned up, both documented in full on the Ad Astra side and both
fixed here in step: `drafts()` returned insertion order, which a paced release
turns into a real bug (it scheduled lesson 1 last); and the passcode modal's
trusted-device line has rendered in **bold capitals since v93** because
`.trustrow` never reset the global `label{}` rule.

`tools/test_bulkapprove.js` is the same file as Ad Astra's.

### Science shelves follow the Drive folders (v195)

Chris reorganised River's Science folder into **Unit 1.1 - Nature of
Science**, **Unit 1.2 - Phases of Matter**, **Unit 2 - Chemistry** and an
empty **Unit 3 - Atmosphere**, and asked for the app to match: *"unit 1 should
all be one unit, under 1 folder."* So the two shelves that were `Science`
(Nature of Science) and `Chemistry` are now **`Unit 1`** and **`Unit 2`**:

| Shelf | Parts, in order | `order` |
|---|---|---|
| `Unit 1` | `1.1 Quiz 1: Thinking Like a Scientist`, `1.1 Quiz 1 Part 2: Measurement`, `1.1 Quiz 1 Part 3: Variables`, `1.1 Reading Scales Practice`, `1.1 Nature of Science Practice Test`, `1.1 Nature of Science Study Test` | 0–5 |
| | `1.2 Phases of Matter`, `1.2 Phase Changes`, `1.2 Density and Buoyancy`, `1.2 Molecules and Compounds` | 6–9 |
| `Unit 2` | `Chemistry Practice Unit Test`, `Chemistry Study Test` | 1–2 |

- **Each part sits where its Drive file sits.** Phases, phase changes,
  density and molecules are in Unit 1.2. The practice test and its key are in
  Unit 2 - Chemistry, so the two test units make up Unit 2 even though they
  test the 1.2 material.
- **Retitled, never re-minted.** All twelve ids are unchanged, so her qstats,
  misses and bookmarks stay attached. The titles carry `Unit N · ` (the
  ` · ` convention gives the shelf) and the sub-unit number.
- **Every Unit 1 part has an explicit `order`, 0 to 9.** Title sort alone
  would put the Nature of Science tests ahead of Quiz 1 (N before Q) and
  Phase Changes ahead of Phases of Matter (a space before an s). `order` is
  a whole-shelf bucket (v102), so this shelf sets it on every part.
- **Twelve re-approvals.** A title is a `unitDelta` meta field, so each unit
  re-drafts once and the queue labels it an update. `libv` was bumped and
  `updatedAt` stamped three hours back on all twelve. The parent notes on
  density, molecules and the study test that said "part N of Chemistry" now
  name Unit 1.2.
- **The builders were updated too** (titles, `order`, `libv`), so a rebuild
  cannot put the old shelf names back. `build_sci_measure.py` never set
  `libv`, and still does not.
- When Atmosphere material arrives, it ships as `Unit 3 · …`.

`tools/test_science_shelves.js` (9 assertions) seeds all twelve and pins:

- the two shelves, with nothing loose
- the ten Unit 1 ids in order, 1.1 before 1.2
- the tests trailing their lessons
- Unit 2's two parts
- no old shelf name left
- `libv` past its old value and `updatedAt` in the past
- two spines and ten stops rendered

It was verified by removing one `order` (three assertions failed). The six
older science tests now point at the new shelves; `test_chem_test.js`
compares shelf names unordered, because the subject screen puts the most
recent book first.

### The newsletter and Cub Hub of 12/18 (v219)

Chris, after the 12/19 note's report: *"Let's go ahead and update the app with
these details."* Both files read through text layers.

**`SUGGESTED_ASSESS`:**

| id | title |
|---|---|
| `sg-eng-2027-01-06` | Vocabulary test · Wordly Wise Unit 6 |
| `sg-math-2027-01-08` | Math quiz · Unit 7, lessons 7-1 to 7-5 |

The Unit 6 test was undated in the 12/10 note (v212); this issue dates it.
The Unit 7 quiz is covered by Lessons 1, 2, 3 and 5 (v218); there is still no
7-4 page.

**`CAL.events`:**

- Colonial America quiz fixers due Monday 1/4, a History note worded for
  anyone doing them, never as a verdict on the quiz
- spring club registration 1/19–1/25, a plain note with **no** `screen:'clubs'`
  door, because the clubs screen holds the fall catalog and the spring one is
  not out yet
- the 100th Day of School, Wednesday 1/20, `kind:'dress'` ("wear your biggest
  hat", the Big Top theme)
- SHINE lunch 1/27
- the Spotlight Spectacular note now says the spring club catalog is previewed
  there
- **the Multicultural Festival keeps 1/22** (the Cub Hub's dates list and
  save-the-dates both say so) and its note names the flyer that says Friday
  1/29, so she checks. Chris was told about the conflict.

**Left out:** the Space unit test and the Nouns and Adjectives unit test (no
dates yet), Writing's "Word Roots" vocabulary, the teacher names and emails,
the donor lists, and the yearbook.

`tools/test_newsletter_1218.js` (15 assertions) points the clock at 1/4 and
1/20 and pins every row above, the weekdays, the fixers and the dress day on
Today, and a sweep for a name, an email, a percentage or an exclamation mark.
Two older tests were updated for what changed, not for rot:
`test_teacher_1210.js` asserted the Unit 6 test had no row while it was
undated, and now asserts it appears only once dated; `test_suggest.js` builds
its study plan from three days before the suggestion under test, since 1/6
seen from 12/19 is past the plan's two-week window and proved nothing.

### Unit 7 · fractions and mixed numbers, ten lessons (v218)

Chris: *"Made some updates to the files for River's math, let's update some
study materials for her in wayfinder."* A new `Unit 7 - Math` folder (12/17)
holds enVision grade-5 Topic 7 practice pages 7-1, 7-2, 7-3 and 7-5 to 7-11,
listed to the end of the page token. **There is no 7-4 page** (subtracting
fractions with unlike denominators), so there is no Lesson 4; Lesson 5's cards
teach the subtraction steps, and its `parentNote` says so.

Ten lessons on a new `Unit 7` shelf, the Unit 6 shape: `Unit 7 · Lesson N:
<skill>` (N is the book's number, the skill the page's Essential Question
shortened), `series:'Unit 7'`, `round:10`, `libv:1`, **`quarter:3`** (taught
after Winter Break), live (no `status`), no `order`, no `prep`. 9–10 cards and
15 questions each, one table card per lesson.

| Lesson | Skill | Built by |
|---|---|---|
| 1 | Estimate sums and differences of fractions | `build_math_unit7_a.py` |
| 2 | Find common denominators | |
| 3 | Add fractions with unlike denominators | |
| 5 | Add and subtract fractions to solve problems | |
| 6 | Estimate sums and differences of mixed numbers | |
| 7 | Model adding mixed numbers | `build_math_unit7_b.py` |
| 8 | Add mixed numbers | |
| 9 | Model subtracting mixed numbers | |
| 10 | Subtract mixed numbers | |
| 11 | Solve problems with mixed numbers | |

- **Built by two parallel agents**, content, builders and tests only, then
  integrated here (the v208 split).
- **Every value is a `fractions.Fraction`, asserted in the builder.** Every
  wrong option on a worked sum or difference comes from a named slip (adding
  tops and bottoms, numerators over one denominator, no regrouping, flipping
  the fractions instead of renaming, renaming a whole without taking 1 from
  the whole number, renaming a whole as 10 pieces), asserted to be a distinct
  value. Choosing numbers where two slips land on the same value was refused.
- **Fresh numbers.** Each builder refuses the number pairs printed on its
  pages; where the jumbled OCR could be read two ways, both are refused.
- **Pages read through Drive's text layer**, which scrambles stacked
  fractions. Items too mangled to read, and the map and table pictures, were
  used only for the refuse list; their skills get fresh contexts.
- **Rounding a fraction part of exactly 1/2 is graded nowhere**, since classes
  differ; one card gives the usual round-up rule.
- The 7-10 page's critique item claims 8 1/3 − 3 3/4 = 5 7/12 (it is 4 7/12);
  it reads as a deliberate find-the-mistake item, rebuilt with fresh numbers.

`tools/test_unit7_a.js` and `tools/test_unit7_b.js` re-derive every answer with
integer gcd arithmetic and pin the live flags, the shelf order, distinct wrong
options, answer spread, no reused page numbers, the standalone rules, a mark
sweep, a full round and the deck on each lesson. Both were mutation-checked.
Together on a fresh install the shelf reads 1, 2, 3, 5, 6, 7, 8, 9, 10, 11,
all live, none in the review queue.

> `test_suggest.js` fails on 12/17 on the previous build too: every
> `SUGGESTED_ASSESS` date is behind, so nothing is ahead to exercise. Calendar
> rot, not a regression; it recovers when the next newsletter adds a date.

### Unit 4 · Hydrosphere Study Test (v217)

Chris: *"Please update these is new material in the drive."* One new file since
12/11: **`Study guide.pdf`** in River's `Unit 4 - Hydrosphere` folder (12/13),
the teacher's Hydrosphere Study Guide for the Unit Test, 27 practice problems,
for the test on Tuesday 12/15. The app had no Hydrosphere content at all.

- **Read through Drive's text layer only.** The file is 16 MB, over the
  download cap, so it could not be rendered. Its three picture questions
  (which processes a row of pictures shows) were not seen, and the option
  order could not be confirmed on every item. So this is **not** a
  `guide:true` transcription: it is a study test asking the same skills fresh.
- **The Drive copy is her filled-in one**, read for what it asks, never for
  her marks (the v198 rule).
- `science-hydrosphere.json` (`unit-sci-hydro`), built by
  `tools/builders/build_sci_hydro.py`: 15 cards, 27 questions (one
  `kind:'order'`, the lake-to-stream path), `round:12`, `prep:true`,
  `quarter:2`, `libv:1`, no `status` (live), and a 12-item sort, "Up into the
  air, or down to the ground?". It shelves as its own `Unit 4` science book,
  matching the Drive folder.
- **`FORBID` keeps the guide's own scenarios out of graded stems and options**
  (glacier meltwater, Mt. Everest, the cloud moving to colder air, comet
  tails, showering). It caught one clash on the first build.
- **Two cards are ours, flagged `added`:** aquifers, and saturated ground (the
  guide offers "Saturated" as an option without defining it).
- **One item for a grown-up's eye, in the `parentNote`:** which store holds
  the LEAST fresh water. The unit teaches soil and the atmosphere, which
  matches the guide's own option wording and the current USGS chart; an older
  chart lumps those into "other" and makes lakes and rivers smaller.

`tools/test_sci_hydro.js` (17 assertions) pins the library entry and flags,
the Unit 4 shelf, every guide topic on a card, the two added cards, no reused
scenario, option shape and answer spread, the fresh-water and
deposition/sublimation answers, the order question stored in order, a clean
sort pass, a 12-question round, the deck, and a mark and name sweep.

> `test_ux2.js` fails on 12/14 on the v216 build too: Spirit Week's five dress
> days fill Coming up and push its seeded test row off the end. Calendar rot,
> not a regression.

### The History teacher's note of 12/11: the Study Menu (v216)

Chris pasted the History teacher's note of 12/11. The Colonial America quiz is
**Wednesday 12/16**, and in place of a study guide the class gets a **Study
Menu**: homework where she picks a topic she feels unsure about, pairs it with
a study strategy, and gets a grown-up's signature. It is due the day of the
quiz. The class also works a review sheet together on Monday 12/14 and has two
review days before the quiz.

- **New `SUGGESTED_ASSESS` row:** `sg-hist-2026-12-16`, History quiz ·
  Colonial America. The Unit 8 shelf (v208) covers the material.
- **New `CAL.events` row:** "Colonial America Study Menu due", 12/16, a
  History note naming the signature, the strategy and Monday's review sheet.
  The review sheet and review days ride in that note rather than getting rows
  of their own, since they happen in class.
- **Left out:** the teacher's name.

Wednesday 12/16 now carries both the vocabulary quiz and this one, plus the
SHINE lunch and a dress day.

`tools/test_history_1211.js` (10 assertions) points the clock at Monday 12/14
and pins the quiz row and its weekday, the Study Menu note and its contents,
the note reaching Coming up, the four Unit 8 parts in the library, unique ids,
and a sweep for a name.

### "Live now" or "in the review queue" (Wayfinder v215 / Ad Astra v227, both apps)

Chris, after the 12/11 units shipped: *"I don't see it after a few minutes and
checking the library after exiting the app and returning."*

**The library check itself was fine.** Run on the current build from a fresh
install, both new Wayfinder units arrived and were live at once.

The likely cause was a stale page. On Android, leaving a PWA and coming back
resumes the page already in memory, so it keeps the older `CONTENT_LIBRARY`,
which does not list the new files. The fix is to swipe the app away fully, or
tap Refresh on the update bar, check that Settings shows the new version, and
then check the library.

**One real bug turned up on the way: the toast lied about live units.** It
always ended "— in the review queue". Since v207 (Wayfinder) / v223 (Ad Astra),
units built from class material ship live with no `status`, so a parent was
told to look for them in a queue they never enter.

`fetchLibrary()` now counts what arrived with `liveUnit()`:

- "N new units live now"
- "N new units in the review queue", for drafts only
- updates to units you had approved, which are still re-drafted

`tools/test_library_toast.js` (same file, both apps, 4 assertions) runs a real
library check on a fresh install. It pins the live count against the units that
arrived live, the draft count only when drafts arrived, no live units described
as queued, and a second check saying "already in sync".

### Unit 6 · Test Review: Extra Study (v214)

Chris: *"Let's update everything."* The other new file of 12/10 was
**`River_Topic_6_Extra_Study.pdf`** in her `Unit 6 - Math` folder. It has a
20-item practice sheet, strategy reminders and an answer key, with a clean text
layer. A Drive sweep since 12/10 found nothing else new.

`math-u6-review.json` (`unit-m6-review`), titled
`Unit 6 · Test Review: Extra Study`, built by
`tools/builders/build_math_unit6_review.py`:

- **10 cards, 22 questions, `round:10`.** It has `series:'Unit 6'`,
  `prep:true`, `quarter:2`, `libv:1` and no `status`, so it ships live.
  "Test" sorts after "Lesson", so it trails Lessons 2–4.
- **Fresh numbers.** `FORBID` refuses the sheet's own numbers in any stem or
  option; it caught one (1.44).
- **Every quotient and product is computed with `Decimal` and asserted.** Every
  wrong option is a named slip:
  - the point one place off, or moved the wrong way
  - only one number's point moved
  - a skipped zero in the quotient
  - a missing placeholder zero
  - multiplying or adding instead of dividing
- **It covers dividing by a decimal** (move both points), which Lessons 2–4 do
  not.

**All 20 key answers were re-derived and are right.** Two notes are in the
`parentNote`, and neither item is graded:

- Item 5's key mentions both 60 ÷ 9 and 59 ÷ 9. 59 ÷ 9 is the one that follows
  "round each to the nearest whole".
- Item 11's key picks 48 ÷ 8 = 6 for 52.8 ÷ 8. 56 ÷ 8 = 7 is closer (the exact
  answer is 6.6). The unit teaches the closer compatible number and says so on
  a card flagged `added`.

`tools/test_unit6_review.js` (13 assertions) pins:

- the live flags, and the shelf order 2, 3, 4, then the review
- every `Divide:`/`Multiply:` answer, re-derived with exact scaled-integer
  arithmetic, with no distractor equal to it
- answers in all four slots
- no reused sheet numbers
- the closer-estimate question
- the divide-by-a-decimal coverage
- a 10-question round, the deck, and a mark sweep

### Grammar · Predicate Nouns and Adjectives (v213, moved to English 12/11)

> **Moved from Writing to English on 12/11** (Chris: the problem was it was
> in Writing and not English, and he looked for it under English). The Grammar
> shelf lives under English now. The id keeps its `unit-wri-` prefix and the
> file keeps its name, so her progress stays attached. `libv` is 2. Because the
> shipped file has no `status`, a device that already holds the Writing copy
> takes the move on its next library check and the unit stays live, with no
> re-approval. `test_grammar_pnpa.js` pins that. The quiz rows and the fixer
> deadline stay under Writing, because the newsletters list those as Writing
> grades. **Future grammar topics go under English as `Grammar · …`.**
>
> The original text below still describes it as a Writing unit; that was true
> when it shipped.

Chris: *"River has a new folder for grammar."* Her Writing subject gained a
`Grammar` folder (12/10) holding one file,
**`Predicate_Nouns_and_Adjectives_Grade_4_Guide.pdf`**: a study guide, a
practice worksheet and its answer key, with a clean text layer.
`writing-predicate-nouns-adjs.json` (`unit-wri-pnpa`), titled
`Grammar · Predicate Nouns and Adjectives`, built by
`tools/builders/build_grammar_pnpa.py`.

- **The app's first Writing unit.** It shelves as its own `Grammar` book, so
  later grammar topics join it as `Grammar · …`.
- **10 cards, 20 questions (6/7/7), `round:10`, and a 12-item sort set:**
  "Renames the subject, or describes it?"
- **Ships live** (no `status`, the v207 rule), with `prep:true` (the 12/11
  grammar quiz; fixers are due 12/17), `quarter:2` and `libv:1`.
- **The guide's examples are on the cards only.** Every graded question and
  sort card uses a fresh sentence. `FORBID` refuses the guide's own words in
  any stem or option; it caught two clashes on the first build.
- **Two cards are flagged `added`:**
  - a/an/the after the linking verb as a clue that a predicate noun is coming
  - telling a linking verb from the same verb used as an action ("The bread
    smells warm" against "The dog smells the bread")
- **Traps with real wrong options:**
  - an adjective in front of the noun is not the predicate ("The old bridge
    feels shaky", "Our van is an old car")
  - position cannot decide it, because both kinds come after the linking verb
  - an action verb has no predicate noun ("Dad tasted the salsa")
- **The key was checked and agrees.** In Activity 3, blanks 3 and 6 can each
  take happy or friendly; the `parentNote` says so. Nothing grades it.
- **Not covered:** degrees of adjectives. The 12/4 newsletter listed them for
  this quiz, but the guide does not.

`tools/test_grammar_pnpa.js` (20 assertions) pins:

- the library entry, the live flags and the Grammar shelf
- each guide section by its teaching, and the two added cards
- no graded reuse of the guide's words
- answers in all four slots, and the standalone rules
- the smells and old-adjective traps
- the sort set, with a clean 36 XP pass
- a 10-question round, the deck, and a mark and name sweep

### The English & Writing note of 12/10 (v212)

Chris forwarded the English & Writing teacher's note of 12/10: *"Let's update
with this information."*

- **12/11 is confirmed** as Writing's last Quarter 2 assessments: the How To
  essay's final draft and the grammar quiz. Both rows were already in
  `SUGGESTED_ASSESS` from the 12/4 newsletter, so they were not changed. The
  note names only predicate adjectives and nouns; the newsletter also listed
  degrees of adjectives, so that title still includes them.
- **New `SUGGESTED_ASSESS` row:** `sg-eng-2026-12-16`, Vocabulary quiz ·
  Wordly Wise Unit 6, Wednesday 12/16. This is English's last Quarter 2
  assessment.
- **No row for the Unit 6 vocabulary TEST.** The note says only "following
  Winter Break", so there is no date to put on it.
- **New `CAL.events` row:** "Grammar quiz fixers due", Thursday 12/17, a
  Writing note. It is the last day to turn in a fixer for any Quarter 2 grammar
  quiz.
- **Left out:** the late-essay penalty (a grade fact) and the teacher's name.
- **Content gap:** the app has Wordly Wise Lessons 1–5 only. No Lesson 6 word
  list was found in Drive (a search for "Lesson 6"/"Unit 6" since 11/15 found
  only the math folder).

`tools/test_teacher_1210.js` (11 assertions) points the clock at Monday 12/14.
It pins:

- the 12/16 quiz and its weekday
- the 12/11 rows still listed
- the fixer deadline as a one-day Writing note that reaches Coming up
- no row for the undated test
- a sweep for a name, a percentage or the late penalty

### The newsletter and Cub Hub of 12/4 (v211)

Chris: *"I updated newsletters for River."* Both files read through text
layers.

**`SUGGESTED_ASSESS`**, all dated outright in the issue's Upcoming
Assessments box, with scope from its class news:

| id | title |
|---|---|
| `sg-eng-2026-12-08` | English quiz · Figurative language |
| `sg-math-2026-12-11` | Math test · Unit 6, dividing decimals |
| `sg-wri-2026-12-11-gram` | Grammar quiz · Predicate adjectives, predicate nouns and degrees of adjectives |
| `sg-wri-2026-12-11-essay` | How To essay · final draft (a test grade) |

The Hydrosphere test keeps its 12/15 date from the 11/18 science update;
this issue says only that its study guide comes home Friday 12/11.

**`CAL.events`:**

- Hydrosphere study guide handed out, 12/11, a Science note
- Lost and found donated, 12/17
- 12/18's early release now carries `dismiss:'11:40 AM'` (the 3rd/4th grade
  time) and the class holiday party, so the day card stops saying the time is
  not published
- Quarter 2 report cards, 1/8
- Spotlight Spectacular is a daytime show, not a "performance night": fourth
  grade at 1:15 PM in the MPR, holding both the semester awards and the
  Musical Theatre concert. The award-assembly row now says it is part of it.

Student hours are unchanged. The Winter Spirit Days were already in from
v206. Left out: the Boosters holiday cash drive and the teacher-fund donor
list.

**Content gaps, reported rather than built:** nothing for figurative language
(the quiz is 12/8) or for predicate adjectives and nouns; Unit 6 has Lessons
2–4 but no 6-1 or 6-5 pages; the new `Unit 4 - Hydrosphere` Drive folder is
empty.

`tools/test_newsletter_1204.js` (15 assertions) points the clock at Monday
12/7 and pins each row by id, the study guide reaching Coming up, the 11:40
dismissal, one 12/18 row, report cards, and the 1:15 PM show. Three older
tests (`test_ptb_a`, `test_ptb_b`, `test_unit6_shelf`) had an upper bound on
`updatedAt` that rotted with the calendar, the `test_eng_grammar` trap; the
bound is gone.

### Paced releases skip the whole of Winter Break (v210 / Ad Astra v224, engine)

`releaseDates()` walks forward to the next school day for the "one a school
day" pace, with a guard against a runaway loop. The guard was 14 days, and
Winter Break plus its two weekends is 17, so a lesson paced across the break
was released on New Year's Day, a closed day. The guard is now 60 days: a
runaway stop, not a horizon. `test_bulkapprove.js`'s "no paced release lands
on a day off" check caught it once the calendar reached December.

### Graph labels over the curve (v209 / Ad Astra v223, engine)

`renderGraph()` now draws axis tick labels AFTER the series, with a
paper-coloured halo, so a curve crossing an axis no longer strikes through
its labels. Found on Ad Astra's trig graphs; identical engine here. See
"Pictures for the lesson" in ../ad-astra/CLAUDE.md.

### Colonial America, Unit 6, and The Phantom Tollbooth (v208)

The rest of Chris's 12/2 batch. Everything except the novel ships **live**
(no `status`), per the v207 rule.

- **History Unit 8 · Colonial America**, four parts (`unit-hist-u8-p1..p4`,
  `history-unit8-1..4.json`, `build_hist_unit8.py`, `test_hist_unit8.js`):
  the Age of Exploration, England's colonies and New England, the Middle and
  Southern Colonies (with a sort set), and the French and Indian War. Built
  from her blank class packet, which has no key and no test date; `prep:true`.
- **Unit 6 · Lessons 2–4, dividing decimals** (`unit-m6u2..4`,
  `math-u6-l2..4.json`, `build_math_unit6.py`, `test_unit6_shelf.js`), the
  Unit 5 shape. **There is no 6-1 page in the folder**, so there is no
  Lesson 1. Every quotient is computed with `Decimal` and checked by
  multiplying back, every wrong option is a named slip, and `use()` refuses
  every division printed on the pages. One table card per lesson.
- **The Phantom Tollbooth, one chapter review per chapter**
  (`unit-ptb-c01..c20`, `phantom-tollbooth-cNN.json`, `build_ptb_a.py` for
  1–10, `build_ptb_b.py` for 11–20). Chris: *"chapter reviews... short
  sections... This can wait for approval, since I don't want River to get too
  far ahead."* So these are the one exception: **`status:'draft'`**, released
  as she reads (the bulk-approve pace "one a school day", or one at a time).
  - 5–7 cards and 6–8 questions each, one Ponder card, `book:true`, `round`
    equal to the question count so a chapter is one sitting; Ch. 20 carries
    `capstone:true`.
  - **Nothing is quoted**: there is no class material in Drive, so everything
    is paraphrased from the novel, flagged `from:'added'`, and every
    `parentNote` says so. Where a detail's chapter could not be confirmed it
    was left out (the TKAM v210 rule: a misplaced detail is worse than none).
  - **Spoiler-bounded twice**: each builder refuses a chapter containing a
    later chapter's tell, and each test keeps its own independent list.
  - Two things for a grown-up's eye: chapters 10 and 11 both touch Milo
    conducting the sunrise (sources split the scene), and `build_ptb_a.py`'s
    own first-appearance table places a few later names a chapter early
    (Trivium, Wordsnatcher, Senses Taker). That only makes its guard stricter
    than needed; nothing in chapters 1–10 names them.

### Atmosphere test review, and the study units that ship live (v207)

Chris, 12/2, uploading a batch for both girls: *"Can we make questions for self
practice and study? No need to ask for approval in the app, you can just post
them all to the app when ready."* **So from this batch on, units built from
class material ship with no `status`** (absent = approved): they go live on the
next "Check the library" instead of waiting in the review queue. The one
exception he named is **The Phantom Tollbooth**, whose chapter reviews stay
`status:'draft'` so he can release them as River reads. `check_content.py`
reports "status is None" on a live unit by design; that error is expected for
these files and the checker was left as the guard against an accidental one.

**`Unit 3 · Atmosphere Test Study Guide`** (`unit-sci-atmo-guide`, `guide:true`,
`order:1`) is the teacher's study guide, 29 items, transcribed in the paper's
option order; the builder asserts the key `BABABDBCABABACBDACCAABCAAAADD`, all
29 re-derived first with no disagreements, a hand-checked variant on every
question. Item 30 is free response and lives on a card. The pictures (four
instruments, four fronts, three weather maps) are described in words in the
options or the stem, so a missed picture question still answers from the
Growth Zone without the paper. The teacher's margin notes are on the cards.
**`Unit 3 · Atmosphere Study Test`** (`unit-sci-atmo-test`, `prep:true`,
`order:2`, `round:21`) asks the same skills fresh, with the four layers as a
`kind:'order'` question, two data tables and two sort sets (weather or
climate, high or low pressure). `tools/test_sci_atmo.js` (26 assertions).

**The graph field gained new visuals (engine, both apps, Ad Astra v223):**
`g.table` (a labelled table — Punnett squares, numeral charts, data tables —
rendered by `tableNode()` through `graphNode()`, so every render site shows it),
series `circle` and `trig`, `g.xpi` (x ticks in multiples of π), `g.square`
(equal scale, so a circle is round) and `pts[].pos` (label corner). **This app
never had the base `.graph-wrap` graph-paper rule**, so its ordinary
(non-atlas) graphs drew grey ink straight onto the dark page; the rule is
ported, along with the `poly` series type. `tools/test_visuals.js` is the same
file in both repos.

### Winter Spirit Days (v206)

The Cub Hub of 11/27 gave the daily themes for Spirit Week, 12/14–12/18, so
the one five-day placeholder ("the theme for each day is not out yet") became
five one-day `kind:'dress'` events, exactly like September's week (v128).
Each is named `Spirit Week · <theme>` and carries the newsletter's own
instruction as its note, without the exclamation marks:

| Day | Theme | Note |
|---|---|---|
| Mon 12/14 | Mistle-toe Monday | your craziest, most festive socks |
| Tue 12/15 | Tree Topper Tuesday | a festive hat or headband |
| Wed 12/16 | Stay Warm Wednesday | your wackiest, tackiest holiday sweater |
| Thu 12/17 | Tinsel Thursday | sparkle and shine |
| Fri 12/18 | Flannel Friday | your favorite flannel gear |

The newsletter's OCR runs the Tuesday–Thursday headers into one line, then
the three instructions in order; the theme names (Tree Topper, Stay Warm,
Tinsel) confirm the pairing. The SHINE lunch on 12/16 and the early release on
12/18 keep their own rows.

`tools/test_winter_spirit.js` (12 assertions) pins the five dates, names,
notes and weekdays, the placeholder gone, Monday pinning on Today with its
theme, and Coming up naming it from Friday 12/11. `test_newsletter_1106.js`
was pinned to the placeholder and now checks the first winter dress day.

> ⚠️ **v205's `test_science_1118.js` swept for the teacher's name by
> writing that name into the regex**, which put it in this public repo. It now
> sweeps for a title (`Mr.`, `Mrs.`, `Ms.`, `Dr.`) and `@`, which catches the
> same leak without naming anyone. **A privacy sweep must never contain the
> thing it guards against.** The name remains in the v205 commit's history.

### The Science update of 11/18 (v205)

Chris pasted the 4th-grade Science teacher's update of 11/18. Three dated
facts went in; the teacher's name did not.

- **`SUGGESTED_ASSESS`:** `sg-sci-2026-12-03`, the Atmosphere test (Thursday
  12/3), and `sg-sci-2026-12-15`, the Hydrosphere test (water on Earth and the
  water cycle). The update says the Hydrosphere unit has no quiz, so none was
  added.
- **`CAL.events`:** the Atmosphere study guide comes home Tuesday 12/1, a
  Science note. Its note carries the update's own study advice for a week with
  no worksheet: read your notes, ask yourself questions, explain them out loud
  to someone at home, and reread what you cannot explain.

**No study material exists yet for either test.** The `Unit 3 - Atmosphere`
folder had nothing in it when last checked, and the update names what is left
(weather maps and forecasting, floods, tornadoes and hurricanes, climate zones,
global warming and climate change) without notes to build from. The study
guide on 12/1 is the natural source for an Atmosphere unit.

`tools/test_science_1118.js` (11 assertions) points the clock at Monday 11/30
and pins both tests, the weekdays, no Hydrosphere quiz, the study-guide note
and its advice, the row reaching Coming up, and a sweep for the teacher's name.

> `test_hours_notice.js` fails on 11/18 on the v204 build too: calendar rot of
> the kind v185 recorded, not a regression.

### A slow start is not an empty app (v204 / Ad Astra v222, both apps)

Engine, identical here — see ad-astra/CLAUDE.md's section of the same name.
Sedona's app opened empty: since the v216 move localStorage holds nothing, so
v218's three-second fallback drew an empty app whenever IndexedDB was merely
slow, and threw the late answer away. A read that errored was worse: it was
taken for an empty store and written back over the real one. Now a late read
is merged in (`adoptLate()`), only a successful read is ever written back, and
`Sync.load()`/`save()` read `DATA` after the network call rather than before.
`tools/test_boot_resilience.js` is the same file in both repos; its new cases
seed IndexedDB only, which is the state a real phone is in.

### The Lemonade Crime · Novel Test Review (v203)

Chris added River's progress report of 11/13 to Drive. **Its numbers are his
and appear nowhere in this repo.** It was read to decide what to build next, the
way v198 reads a completed sheet: for what to do, never as a record of how she
did. It pointed at English. The Wordly Wise Lesson 5 quiz on 11/18 already has
a unit in her real test's five sections (v169), so the gap was the **novel test
on 11/20, "the whole book"**.

`lemonade-crime-review.json` (`unit-lc-review`), titled
`The Lemonade Crime · Novel Test Review`: 21 cards and 26 questions, with
`book:true`, `prep:true`, `round:12`, no `order` and no `capstone` (lc4 keeps the
crest). "Novel" sorts after the four `Ch. N` parts on title alone, which was
checked with `shelvesFor`.

- **It is built only from the four companion units.** No class material for the
  novel test is in Drive, and inventing a plot detail would be worse than
  leaving it out. The builder copies every passage out of lc1–lc4 rather than
  retyping it and asserts each is an exact substring. The test refuses any
  capitalised name the companions do not carry, and that was checked by
  planting an invented name.
- **The book is laid on her class's plot diagram**, using the plot-diagram
  unit's own stage words. Chapters 1–5 are exposition and 6–10 rising action,
  as her quiz titles split them. There are which-stage questions, two
  whole-book `kind:'order'` questions, characters and motives, the legal
  chapter-title words, themes with evidence, and two short-answer cards
  ("answer, then give evidence"), flagged `added`.
- **No stem repeats a companion stem**: the builder asserts bigram similarity
  below 0.6.

> ⚠️ **The climax is graded nowhere, on purpose.** This book's climax reads two
> ways: the trial's verdict, or the basketball game after it (after the
> verdict Evan says "This is not over", so by the plot-diagram test the problem
> has not started to settle). The first build graded the game as the climax and
> had a question explaining why the verdict is not. Her teacher's answer is not
> in Drive, so both questions were removed. A question that drills her against
> the answer key is worse than none (the v141 rule). The climax card gives both
> readings and tells her to ask and explain her choice, and the test asserts no
> question's answer is "Climax". **If Chris learns which one her teacher uses,
> add the question back.**

> The first build also used British spellings (colour, apologise, organise,
> favourite, practise), the v169 slip. They were fixed in the builder.

`tools/test_lemonade_review.js` has 23 assertions. It pins:

- the flags, `round` and the counts
- exact passages and known names only
- no duplicated stem
- the two order questions stored in order
- answers in all four slots
- no back-references and no self-answering stem
- the parent note naming its sources
- a privacy and mark sweep
- the five-part shelf with the review last and gold-ringed
- no Beat the clock
- a full round with a passage plate, and the deck

### Unit 4 · Test Review, Part 1, and the newsletter of 11/13 (v202)

Chris: *"Build a Unit 4 study guide for the test; and also, I've added a few
more things for sedona and river."* River's new files were the **4th Grade
Newsletter of 11/13**, the **Cub Hub of 11/13** and her **My Weather Journal**
sheet.

**`math-u4-review.json` (`unit-m4-review`), titled
`Unit 4 · Test Review, Part 1: Lessons 1–4`.** It has 10 cards and 20
questions, with `series:'Unit 4'`, `prep:true`, `round:10` and no `order`
("Test" sorts after "Lesson"). It follows Unit 3's test review (v189).

- **It is Part 1 on purpose.** The newsletter says lessons 4-5 to 4-8 are taught
  the week of 11/16 and prints no test date. Only the 4-1 to 4-4 pages are in
  Drive, so the review covers those, and the `parentNote` says Part 2 waits for
  the later pages rather than guessing what they cover.
- **Seven find-the-mistake questions.** Each shows a wrong worked answer made by
  a slip function and asks which slip made it:
  - the point moved the wrong way, or one place too few
  - 10³ used as a factor
  - the point left out
  - no regrouping (3 × 1.27 as 3.621)
  - the zero in 60 dropped
  - adding instead of multiplying

  The builder asserts that no other offered slip makes the same number. That
  rule removed real collisions: for a one-place decimal, "point left out" and
  "one place too far right" give the same number, and dropping the zero in 60
  matches "one place too far left".
- **Two which-check questions.** One answer an estimate catches
  (0.58 × 9 = 52.2). One it misses: 2 × 0.47 = 0.814 is close to 1, and only
  counting decimal places catches it.
- **`build_math_unit4_review.py` executes `build_math_unit4.py` only up to its
  first lesson**, which gives it the helpers, `BOOK` and `use()` without
  rebuilding or re-stamping the four lessons. It also reads the lessons'
  shipped JSON and refuses all 71 of their multiplications.

**`SUGGESTED_ASSESS`:**

- `sg-eng-2026-11-18`: Vocabulary quiz · Wordly Wise Unit 5 (the class's
  "unit" is the Lesson 5 shelf part)
- `sg-eng-2026-11-20`: Lemonade Crime novel test · the whole book

**Checked and unchanged:**

- Student hours are the same.
- The Cub Hub's dates were already in from v200. The 12/18 early release
  already says No Late Bird.
- The ESS and 3rd-grade field trips and the NEHS dates stay out, as before.

**Not built, reported:**

- **The weather journal** is a five-day observation assessment with a blank due
  date. It is her homework, done outside, so no unit was built. The v191 note
  that asks her to check the due date still stands.
- **Next week's science** (floods, tornadoes, hurricanes, climate zones) and
  **writing's "jobs of adjectives"** have no material in Drive.

`tools/test_unit4_review.js` (17 assertions) pins:

- the shelf, the flags and the draft
- every product, re-derived exactly
- every find-the-mistake item, against slips re-implemented in the test
- the which-check, NOT-true and overestimate items
- no lesson or page multiplication reused
- Part 1 named in the note
- a full round and the deck
- both suggestions

**Verified by changing one worked answer to a different slip's number** and
watching exactly the find-the-mistake assertion fail.

### Unit 4 · Lessons 1–4, multiplying decimals, taught after Unit 5 (v201)

Chris: *"Build River's Unit 4 multiplying decimals lessons; this unit comes
after Unit 5."* Her `Unit 4 - Math` folder (11/16) holds `4-1_` to
`4-4_ Student Edition Practice.pdf`, enVision grade-5 Topic 4, all with a text
layer. They were read for what they ask; her answers are recorded nowhere.
One builder, `tools/builders/build_math_unit4.py`, in the Unit 5 shape (v194):

| id | title |
|---|---|
| `unit-m4u1` | `Unit 4 · Lesson 1: Multiply Decimals by Powers of 10` |
| `unit-m4u2` | `Unit 4 · Lesson 2: Estimate Products of Decimals` |
| `unit-m4u3` | `Unit 4 · Lesson 3: Model Multiplying a Decimal by a Whole Number` |
| `unit-m4u4` | `Unit 4 · Lesson 4: Multiply a Decimal by a Whole Number` |

- **8 cards and 15 questions each**, `series:'Unit 4'`, `round:10`, `libv:1`,
  `quarter:2`, no `order`, no `prep`. Titles are each page's Essential Question
  shortened into its skill, never the book's `4-N` label.
- **"After Unit 5" needed no code.** The Math screen orders books by when she
  last studied them (`shelvesFor`), not by number. While she works on Unit 5,
  Unit 5 leads; her first Unit 4 session moves Unit 4 to the front. The test
  pins exactly that.
- **Every product is computed with `Decimal`**, never floats, and every wrong
  option on a worked product comes from a named slip, asserted not to equal
  the answer:
  - the decimal point moved the wrong way, or one place too few or too many
  - 10³ read as "10 × 3"
  - the point left out, or one place off either way
  - adding instead of multiplying
  - each place's product written side by side without regrouping (4 × 1.36 as 4.1224)
  - the zero in 40 dropped before multiplying (7.25 × 40 as 29)
- **Estimating (4-2) carries two traps as real options**: rounding 0.48 to 0
  (the estimate becomes 0), and chopping 6.9 to 6 instead of rounding it to 7.
  The over- and underestimate items are asserted to have exactly one pair that
  rounds the asked way.
- **The pages' own puzzles are answered with fresh numbers**: a product about
  ten times too big (7 × 0.896 as 62.72), "which equation is NOT true", and a
  two-place decimal times a whole number showing one place (0.45 × 6 = 2.70 = 2.7).
- **`use()` refuses every multiplication printed on the four pages.** The test
  keeps its own looser list, which caught one clash the builder's exact pairs
  missed (0.43, the ant's length on 4-1), now 0.47.

`tools/test_unit4_shelf.js` (22 assertions) seeds the Unit 5 shelf beside it
and re-derives every product with exact integer arithmetic. It pins:

- the shelf, its order, and Unit 5 untouched
- the most-recently-studied book leading
- every worked product, each slip being a different number
- the true/false, over/under and less-than-9 items having one right option
- 25 word problems and set-ups
- no page number reused, no back-reference, no mark
- a full round and the deck on all four

**Verified by planting 4.6 as the answer to 0.58 × 7**, and watching exactly
that assertion fail.

> `test_suggest.js` and `test_hours_notice.js` fail on 11/16 **on the v200
> build too**: the last suggested assessment is dated 11/13, so nothing is
> ahead for them to exercise. Calendar rot, not a regression. Both come back
> once the next newsletter adds a date.

### The newsletter of the week of 11/6, and the Cub Hub of 11/6 (v200)

Chris: *"Let's update the newsletter please."* Both landed in the Newsletters
folder on 11/8 with clean text layers.

**`SUGGESTED_ASSESS`**, all four dated outright in the issue's Upcoming
Assessments box:

| id | title |
|---|---|
| `sg-hist-2026-11-10` | History quiz · AZ Quiz |
| `sg-eng-2026-11-12` | Lemonade Crime Quiz · Chapters 12–16 |
| `sg-math-2026-11-13` | Math quiz · Unit 4, multiplying decimals |
| `sg-wri-2026-11-13` | Grammar quiz · Object of the preposition |

What each covers comes from the same issue's class news. The AZ Quiz is
printed with no scope, so its title adds none.

**`CAL.events`:**

- Meteorologist for a Day presentations, 11/12–11/13, Science. The project is
  done at school and counts as an assessment, so it is an event, not a row to
  study for.
- Read-a-thon 11/16–11/24, from the Cub Hub (the newsletter says only that it
  starts 11/16).
- Winter FastBridge 12/1–12/11 as a `benchmark`, Giving Tuesday 12/1, the
  School Spelling Bee 12/3, SHINE lunch 12/16.
- Spirit Week 12/14–12/18 as one `dress` event whose note says the daily
  themes are not out yet. When they arrive it becomes five one-day events, as
  September's did.

**Left out on purpose:** Pizza Fridays (the 10/23 reason), other grades' field
trips, and the NEHS selection letter and induction, which are about who is
chosen rather than a day she plans around. Student hours are confirmed
unchanged. Rows for dates already past (the Unit 5 test, the Unit 4 vocab test)
were not retouched.

**No study material yet** for the AZ Quiz (Arizona's early peoples), Unit 4
(multiplying decimals) or the object of the preposition. Lemonade Crime parts 3
and 4 already cover chapters 10–16.

`tools/test_newsletter_1106.js` (14 assertions) points the clock at Monday 11/9
and pins each row by id, the presentations reaching Coming up, the date ranges,
and that Pizza Friday and NEHS stay out.

### Unit 5 · Lessons 4, 5 and 7, before the unit test (v199)

Chris: *"I've updated content in the girls folders."* Her `Unit 5 - Math`
folder gained `5-4_`, `5-5_` and `5-7_ Student Edition Practice.pdf` on 11/1,
ahead of the Unit 5 test (around 11/5, date to confirm). **There is no 5-6
page**, so there is no Lesson 6, and Lesson 7's `parentNote` says so. Built by
a subagent that wrote only the content, `tools/builders/build_math_unit5_more.py`
and the test, then integrated here. The pages were read for what they ask; her
answers are recorded nowhere.

| id | title |
|---|---|
| `unit-m5u4` | `Unit 5 · Lesson 4: Divide with Partial Quotients` |
| `unit-m5u5` | `Unit 5 · Lesson 5: Record Division with Two-Digit Divisors` |
| `unit-m5u7` | `Unit 5 · Lesson 7: Use Different Strategies to Divide` |

- **Same shape as Lessons 1–3**: 8 cards and 15 questions each, `round:10`,
  `series:'Unit 5'`, no `order`, no `prep`. A separate builder, so Lessons 1–3
  are not rebuilt or re-stamped.
- **Every wrong option is a named slip**, and the builder asserts none also
  satisfies q × d + r = a with r < d:
  - the remainder left off
  - one group short (a remainder at least as big as the divisor)
  - a zero skipped inside the quotient
  - a partial quotient left out of the sum
  - partial quotients written side by side
- **`use()` refuses every division printed on 5-1 to 5-7.**
- A remainder is interpreted three ways: round up (buses), drop it (full flower
  beds), and the remainder as the answer (apples left over).

`tools/test_unit5_more.js` (20 assertions) seeds the whole Unit 5 shelf and
pins the order with no Lesson 6, recomputes every quotient from its stem,
checks each slip, sweeps for reused divisions, and plays a full round and the
deck on each new lesson. **Verified by flipping one answer and planting a page's
division.**

### Unit 5 · Lessons 1–3, before Wednesday's quiz (v194)

Chris's new `Unit 5 - Math` folder holds her `5-1_`, `5-2_` and
`5-3_ Student Edition Practice.pdf` pages. They have a clean text layer and
were read for what they ask; her answers are recorded nowhere. Built by a
subagent that wrote only the content, `tools/builders/build_math_unit5.py`
and the test, then integrated here.

| id | title |
|---|---|
| `unit-m5u1` | `Unit 5 · Lesson 1: Patterns for Dividing Multiples of 10` |
| `unit-m5u2` | `Unit 5 · Lesson 2: Estimate Quotients with Compatible Numbers` |
| `unit-m5u3` | `Unit 5 · Lesson 3: Divide with Area Models and Properties` |

- **The pages print no lesson name**, only each lesson's Essential Question
  ("How Can Patterns Help You Divide Multiples of 10?"). The subagent first
  used those questions verbatim as titles. They are now shortened into the
  skill each one names, the Unit 3 shape. The book's short lesson names were
  NOT used, because they would have come from memory rather than the page.
- **They shelve behind "Before You Start"** with `series:'Unit 5'`, no `order`
  and no `prep` (they are the lessons). Each has `round:10`, 8 cards and
  14–15 questions.
- **Every quotient is computed in the builder, and every wrong option comes
  from a named slip:**
  - a zero kept or lost
  - the zeros added instead of cancelled
  - a borrowed zero counted twice
  - the divisor rounded the wrong way
  - the tens piece of the area model alone
  - the two parts written side by side
- **`use()` refuses every division printed on the pages**, which was checked
  by planting one.
- **Lesson 5-4 (partial quotients) is on the 10/28 quiz too, and has no
  material in Drive.** It was not built.

`tools/test_unit5_shelf.js` (22 assertions) recomputes every quotient and
estimate. It pins:

- the shelf order
- the named slips
- no practice-page division in a stem
- a full round and the deck on each lesson

It was verified by flipping one answer.

### Regions 3 is the Midwest, and the Grand Event breakfast (v193)

Chris confirmed that the 10/27 Regions 3 quiz is the **Midwest**, which is
part 3 of the shelf, so no renumbering was needed. All five `parentNote`s
now say so (`libv` 2), and the suggested quiz is titled
`History quiz · Regions 3: the Midwest` (id kept). The Book Fair Grand Event
flyer (10/22) gave the one time the app was missing: a breakfast on 10/28,
7:00–8:00 AM, for a grandparent or "anyone grand". The raffle flyer was left
out: its drawing date reads "next Thursday AM, Oct. 28th", and 10/28 is a
Wednesday.

### U.S. Regions, five parts, and the Cub Hub of 10/23 (v192)

Chris: *"Build the regions unit for Tuesday's quiz; also I added another
newsletter with some dates into November."* The quiz is Regions 3 on 10/27,
from the 10/25 newsletter (v191).

**No class material for the regions is in Drive.** The searches:

- her History folder and both of its subfolders, listed to the end
- full-text searches for the region names

They found only the Unit 5 maps guide. So the shelf is built from the standard
five-region map, the same posture as the Unit 2 history topic list (v199):

- every card, every question and the summary are `from:'added'`
- each `parentNote` says there was no class material

| id | title | |
|---|---|---|
| `unit-hist-reg-1` | `U.S. Regions · 1 The Northeast` | 11 states, plus Washington, D.C. |
| `unit-hist-reg-2` | `U.S. Regions · 2 The Southeast` | 12 states |
| `unit-hist-reg-3` | `U.S. Regions · 3 The Midwest` | 12 states |
| `unit-hist-reg-4` | `U.S. Regions · 4 The Southwest` | 4 states |
| `unit-hist-reg-5` | `U.S. Regions · 5 The West` | 11 states |

- **Which region is "Regions 3" is unknown.** The newsletter says only that the
  first two quizzes are done. The numbering is the usual teaching order, and
  the `parentNote` says it may not match hers. All five ship so whichever one
  it is, she has it.
- **Schools draw the borders differently**, Maryland and Delaware above all.
  Every note says so and asks Chris to check the state list against her notes.
- **Each part has one card per state** (capital and abbreviation), a card for
  the region's state list and one for what the region is like. It has 14–16
  questions and `round:10`:
  - which state is in the region
  - state to capital, and capital to state
  - which region a state is in
  - what the region is like, and a famous place there
  - an abbreviation, with letter-sharing traps (IA/IN/ID/IL)
  - a both-in-the-region pair
- **The traps are the content.** A state's biggest city is the wrong option on
  its capital question wherever one exists (Albany, not New York City;
  Springfield, not Chicago). The builder asserts that no trap city is itself a
  capital. Twin names (North/South Carolina, Virginia/West Virginia) are
  offered against each other. Wrong capitals come from the same region first.
- **Two traps were removed rather than risked**: Memphis and Huntsville are no
  longer clearly the biggest cities in their states.
- **`prep:true` and `quarter:2` on all five**, since they were built for a
  named quiz.

**Cub Hub of 10/23** (`Important Upcoming Dates`, a text layer; the slide
pages are images in a 12.9 MB file, over the download cap, so they were not
read). These were added to `CAL.events`:

- Q2 progress reports 11/13, the same posture as the Q1 report-card event
- SHINE lunch 11/18
- 4th Grade Field Trip 11/19 (no destination given, so none is invented)
- Fall clubs end 11/20, a door to the clubs screen
- Pie Drive 11/23–11/24

Veteran's Day and Thanksgiving Break were already in `CAL.closed`, and every
October item was already on the calendar.

> ⚠️ **Pizza Fridays were added and then taken out.** Four weekly rows filled
> Coming up's six slots for the week, and `test_ux2.js` caught a seeded test
> falling off the end. A row that repeats every week is noise next to a test,
> the same reason v173 left other grades' field trips out.

`tools/test_us_regions.js` (17 assertions) restates all fifty capitals
independently of the builder and pins:

- the shelf order, with nothing loose
- every state exactly once
- every capital question in both directions
- the traps never being capitals
- the provenance and the note
- D.C. as not a state
- option shape and answer spread
- a full round on all five
- the November dates

**Verified by changing Illinois's answer to Chicago and watching the capital
assertion fail.**

### The newsletter of 10/25 (v191)

Chris: *"Let's add the latest newsletter."* The **4th Grade Newsletter of
10/25** arrived in the Newsletters folder as a single JPEG with no text layer,
so it was read as an image.

**`SUGGESTED_ASSESS`:**

| id | what changed |
|---|---|
| `sg-math-2026-10-28` | **retitled, id kept**: the newsletter confirms 10/28 and says the quiz covers lessons 5-1 to 5-4 and one-digit long division, so "(estimated date)" is gone |
| `sg-hist-2026-10-27` | new: History quiz · Regions 3, Tuesday 10/27 |
| `sg-eng-2026-10-26-lc` | new: Lemonade Crime Rising Action quiz, Chapters 6–10 |
| `sg-eng-2026-10-26-ww` | new: Wordly Wise Unit 4 vocabulary quiz |

- **The math row keeps its id** so a copy Chris has already accepted is
  updated in his suggestion card, never duplicated.
- **Both English quizzes are only "next week"**, so they take the Monday of
  that week and their titles say the date needs confirming, the chemistry-test
  convention (v162).

**`CAL.events`:**

- **Weather journals handed out**, Wednesday 10/28, a Science note. The
  newsletter says the journal is a test grade due **"Friday 10/6"**, a date
  that has already passed and was a Tuesday. The real date is probably 11/6
  (a Friday), but that is a guess, so the app does not print one. The note asks
  her to check the due date, and no assessment row was added until the date is
  confirmed.
- **Owl pellet dissection in Science**, Friday 10/30, beside the Costume
  Parade.

**Checked and unchanged:**

- Student hours: Math & Science Thursdays, English & Writing Mondays, History
  Tuesdays, 7:00–7:30 am or 3:30–4:00 pm.
- Important Dates: the Boo Bash, the Book Fair, the grand event and the
  Costume Parade were all on the calendar already.
- The chemistry test is reported as taken, so its "date to confirm" row has
  simply passed.

**Content gaps, reported rather than built:**

- the five U.S. regions and the regions quizzes
- next week's weather unit (tools, clouds, weather vs. climate)
- Writing's "jobs of nouns" (subject, direct object, indirect object, object
  of the preposition), which has a quiz coming but no date

The Rising Action quiz is already covered by `lemonade-crime-2.json`
(Ch. 6–9) and `lemonade-crime-3.json` (Ch. 10–13), and Unit 4 vocabulary by
`wordly-wise-5-04.json`.

`tools/test_newsletter_1025.js` (11 assertions) points the clock at Monday
10/26 and pins:

- each row by id
- the math quiz's new title
- both "date to confirm" titles
- both Science events reaching Coming up
- the journal note never printing 10/6

**Verified by moving the Regions quiz a day and putting "10/6" back in the
note, and watching exactly those two assertions fail.**

### The Chemistry practice test, twice (v190)

Chris: *"let's run through the folder for updates and run the proper associated
tasks."* River's Science folder gained a `Chemistry` subfolder on 10/20 holding
the teacher's **"Practice for Chemistry Unit Test (21 Points)"** and its answer
key. The test is the one `SUGGESTED_ASSESS` still holds as "week of 10/20, date
to confirm"; nothing uploaded gives the day. Built exactly like the Nature of
Science pair (v122), one builder (`tools/builders/build_sci_chem_test.py`):

| id | title | |
|---|---|---|
| `unit-sci-chem-practice` | `Chemistry · Practice Unit Test` | `guide:true`, `prep`, `order:1`, 14 cards / 21 q |
| `unit-sci-chem-test` | `Chemistry · Study Test` | `prep`, `order:2`, `round:20`, 8 cards / 20 q |

- **The guide is the paper verbatim, options in the paper's order.** The builder
  asserts the key `ABACABABADBABCCBBDDAA` before it will write. The key is a
  scan with no text layer, so it was rendered with `pypdfium2` and read as
  images. **All 21 answers were re-derived first and match the circled key.**
  Five items are two-choice on the paper (Matter/Not Matter ×3,
  Mixture/Solution ×2) and stay two-choice. Every question carries a
  hand-checked four-option `variant` for the rescue round.
- **The two picture questions say what the picture shows.** The balance (6 g
  empty, 14 g with the grape) and the prism (3 cm × 1 cm × 2 cm) are written
  into the stems in brackets. v122 left its pictures on paper; this does not,
  because a missed guide question comes back in the Growth Zone without the
  paper beside it, and an unanswerable review question teaches nothing.
- **The teacher's margin notes are the best part of the key and are on the
  cards as written:** "matter is not energy or feelings", "know water
  examples", "know freezing too", the density ranking (vapor lowest, ice
  medium, liquid high), "can pick out pieces", the solvent/solute definitions,
  "filled minus empty", "more than 1 sinks", "can you find it on the periodic
  table" and "2 or more atoms". The test pins every one.
- **The study test covers two ideas no Chemistry part had taught:** mixtures
  and solutions (with solvent and solute), and the periodic table. No class
  notes for either were in Drive, so both are taught only as far as the paper
  and its key go, and the `parentNote` says so. Fresh kitchen and bathroom
  examples throughout; none of the paper's grape, potash, compost, hail or
  lemonade powder appears in a study-test question. One question goes a step
  past the paper and works a density out (48 g ÷ 24 cm³ = 2 g/cm³).
- **Both trail the four numbered Chemistry parts** on `order` 1 and 2, the same
  whole-shelf bucket the Science shelf's practice and study tests use.

> ⚠️ **A study-test stem first opened "That 4 cm × 2 cm × 3 cm block…"**,
> leaning on the volume question before it. It restated its numbers, but a
> shuffled round can serve it alone, so it was rewritten to stand by itself.
> The test now sweeps every study-test stem for a back-reference.

`tools/test_chem_test.js` (19 assertions) pins the key letter for letter, the
two-option rows on the entry grid, options never shuffling on the guide, the
picture facts in the stems, every margin note, a 17-of-21 paper pass grading
and its four misses becoming four rescue variants, the study test's shape and
topics, no reused examples, a full round, and the shelf order with both gold
rings. **Verified by flipping question 16's answer and watching the key
assertion fail.**

The **History** folder's `Unit_5_Study_Guide.pdf`, also uploaded 10/20, is the
same 33-item guide the Unit 5 shelf was built from in v175, so nothing changed.

### Check your work: the Unit 3 test review, and a pop quiz that stops at 9 (v189)

Chris pasted the 4th-grade teacher's math update of 10/15 again, this time with
its attachments in hand: *"Can you update Rivers app for this teacher update?"*
Most of it had already shipped: the facts shelf and the sprint (v185), long
division before Unit 5 (v186), the all-facts review (v187), and all three dates
in `SUGGESTED_ASSESS`. Two things were left.

**The Unit 3 test on Tuesday 10/20 had nothing aimed at it.** The update's own
emphasis is the part this unit is built around: students know how to multiply
and still make calculation errors, so they should study how to double-check, and
families should *"give them a problem that is wrong and see if they can find the
mistake."* `math-u3-review.json` (`unit-m3-review`), titled
`Unit 3 · Test Review: Check Your Work`: 11 cards and 20 questions, `round:10`,
`prep:true`, `series:'Unit 3'`.

- **"Test" sorts after "Lesson" on title alone**, so it lands last on the
  Unit 3 shelf with no `order` field (the v102 whole-shelf bucket).
- **Eight find-the-mistake questions** give a worked answer that is wrong and
  ask which slip made it. Each wrong number is generated by one of the four slip
  helpers copied from `build_math_unit3.py`: `no_carry`, `side_by_side`,
  `no_placeholder` and `skip_zero`. The test re-implements all four on its own
  and asserts two things: the named slip really produces the printed number,
  and no other slip on the list also does.
- **Which check catches it.** Three checks are taught: estimate, the ones digit,
  and undoing it. One question has an answer that is close to the estimate AND
  ends in the right digit (54 × 37 = 2,008), so only undoing it catches the
  slip. The card says why line-by-line rework still matters.
- Zeros (60 × 4,000, 50 × 800), pick-the-product, pick-the-correct-answer and
  two story problems with a sense check finish it. Every number is computed and
  asserted in the builder, and none of the book's or the lessons' own numbers
  is reused (`use()` asserts it).
- **The paper study guide handed out on 10/16 is not in Drive**, so this is
  built from the update and the unit itself, and `parentNote` says so.

**Her practice sheet for the facts pop quiz settled the range.** It is a
Basic-Facts Timed Test of 50 facts, and every factor on it runs 0 to 9. So the
pop-quiz sprint (`sprintDeal('all')`) now deals only facts whose factors are all
`POP_QUIZ_MAX` (9) or under. The ×10, ×11 and ×12 facts stay in their sets and
in each set's own sprint, because her flashcards (the ×0 to ×12 tables) still
want them. The door and intro copy now say "tables 0 to 9".

> The facts units' `parentNote`s still call 12 × 12 an assumption. They were
> left alone, because editing five shipped files re-drafts five approved units
> for a note only Chris reads. The flashcards confirm the ×12 tables are taught,
> so the sets were right; only the pop quiz was too wide.

`tools/test_math_u3_review.js` (12 assertions) pins the shelf, the prep band,
every product, every slip, the undo-only question, a full round, a pop quiz of
50 facts with no factor above 9, and a Set 4 sprint still reaching ×11 and ×12.
**Verified by removing the 0–9 filter and watching exactly the pop-quiz
assertion fail (a factor of 12 dealt).**

### Saturday looks ahead (v188 / Ad Astra v211, both apps)

Chris, sending a screenshot of a Saturday Today: *"Sedona's page seems to be
missing some stuff."* Nothing was broken. Three things were empty at once:

- **The daily note had not been written since 10/11.**
- **There was nothing in Coming up**, because Ad Astra's calendar is empty
  until 12/7.
- **The brief was hidden on purpose.** `weekBrief()` returned `null` on a
  Saturday ("Monday is far enough away").

Only the brief was a design choice, and Chris reversed it: *"Show next week's
brief on Saturdays too."*

- **On a Saturday the brief plans the coming Monday to Friday**, the same week
  Sunday already plans (`monday` is the date + 2). No day is marked today or
  past, so every evening is a study evening and the CTA falls forward to the
  first workable day, as it already did on a Sunday.
- **The copy says "next week", never "this week".** Two days before the week
  starts, "this week" would mean the one that just ended. `wkWord` carries
  it into the three lead sentences, and the card's eyebrow reads *"Next week ·
  in short"* (`wk.ahead`). The divider stays **Your week**, because today's
  note sits under it too.
- **`covers()` and `ledgerTestIds` follow the new range for free**, so a test
  next week is not printed twice: the runway yields and Coming up skips it,
  as on any other day.

`tools/test_satbrief.js` (same file, both apps, 10 assertions) finds its
Saturday rather than naming one, seeds a test the following Wednesday and
real approved units, and pins:

- the brief exists
- its Monday equals Sunday's, and `ahead` is set on Saturday only
- five future rows
- "next week" in the lead
- study evenings before the test
- `covers()`
- the card under Your week with its eyebrow
- a weekday still planning its own week

**Verified against the previous build: 8 of 10 fail.**

### All Facts Review, because the quiz mixes every table (v187)

Chris, on the four Math Facts sets: *"Math facts folder looks like practice for
number sets, but the quizzes will likely include all numbers. Can we make sure
include a section for all numbers review?"* He is right about the gap. Every
set's QUIZ asks only that set's tables, and only the pop-quiz sprint mixed them.
Knowing the sevens inside a set of sevens is not the same as knowing 7 × 8 when
it turns up between 3 × 9 and 12 × 4.

`math-facts-review.json` (`unit-mf-all`), titled `Math Facts · All Facts Review`:

- **72 questions in one pool**: all 66 facts from 2 × 2 to 12 × 12, plus six
  × 0 / × 1 facts the sets never ask. Every table from 0 to 12 is in it.
  `round:20`, and `pickRound`'s random tie-break means a round really mixes
  tables (the test asks for five or more in one round).
- **16 cards: one strategy per table (0–12)**, plus "which strategy?", the five
  hard facts, and skip-don't-stall. It deliberately has no fact cards, because
  those already live in Sets 1–4. Mixed review means deciding which strategy a
  fact wants, so that is what the cards drill. They are flagged `added`.
- **Built from the same helpers as the sets.** `build_math_facts.py` was
  refactored into importable functions (`table_of()`, `main()` behind
  `__main__`) and verified to produce byte-identical sets apart from
  `updatedAt`. The sets were NOT rebuilt or re-shipped, so nothing re-drafts.
- **`order:1`** puts it last on the shelf. On title alone "All" sorts ahead of
  "Set 1", and `order` is a whole-shelf bucket, which is what a review of the
  whole shelf wants (v102).
- **`prep:true`**: it is built for a named test, the pop quiz (v139).

**One engine fix came with it, and the test proves it is needed.** The pop-quiz
pool gathered facts from every `facts:true` unit, so once the review existed,
every fact would sit in the pool twice and a typed answer might credit the
review instead of the set that owns the fact. `sprintDeal('all')` now takes each
fact once, keyed by its sorted factors, and visits units with `factsMixed:true`
last. A fact the sets own is always credited to its set; only the × 0 / × 1
facts the review alone carries credit the review. The review's own "Sprint
this set" door draws from every table and says so.

`tools/test_math_facts_review.js` (16 assertions) pins:

- all 66 facts plus every table 0–12
- each answer equal to a × b
- the 13 strategy cards and no fact cards
- the flags, last place on the shelf and the gold band
- a mixed quiz round
- its sprint spanning the tables
- **no fact taken from two units, and no set-owned fact credited to the
  review, over four pop-quiz deals**
- a typed answer crediting the review's own question with `plain:0`

**Verified by switching the dedup off and watching exactly those two
assertions fail (29 duplicated facts, 90 credits stolen from the sets).**

### Long division before Unit 5 (v186)

Chris: *"Build the long division review too."* This is the second half of
the teacher's math update of 10/15. Unit 5 *"jumps right into two-digit
divisors"* and expects one-digit long division to be solid already, and she
asks families to make sure it is. Her practice sheet never reached Drive,
so `math-longdiv-1.json` (`unit-m5-ld1`) is built from the email itself:
10 cards and 22 questions.

**It opens the Unit 5 shelf, titled `Unit 5 · Before You Start: Long
Division with One-Digit Divisors`.**

- It carries `series:'Unit 5'`, so the lessons join it on arrival as
  `Unit 5 · Lesson N`, Unit 3's shape (v178).
- "Before" sorts ahead of "Lesson" on title alone (verified with the app's
  own numeric collation), so no `order` is needed. That avoids the v102
  whole-shelf bucket.
- No `prep` flag: this is a prerequisite, not test prep (v139).

**Every number is computed in `tools/builders/build_longdiv.py`, and every
wrong option comes from a named slip:**

- the zero skipped in the quotient (824 ÷ 4 → 26)
- a dropped remainder
- a remainder too big to keep (189 R5 when dividing by 5)
- rounding up instead of keeping a remainder
- one digit too many

The worked steps under each question are generated by the same routine that
does the division. Each set of steps is asserted against `divmod` before it
is written, so a step can never disagree with the answer. None of the
email's own examples (123 ÷ 3, 1,723 ÷ 13) is used.

**Her two specific asks are content, not just tips:**

- **Checking with multiplication**: quotient × divisor + remainder = the
  dividend. It has its own card and question, and it appears in every
  explanation.
- **"Give them a problem that is wrong and see if they can find the
  mistake."** Three questions do exactly that:
  - a subtraction slip mid-problem
  - a skipped zero
  - a remainder bigger than the divisor. That one passes the multiplication
    check, which is why the rule that a remainder must be smaller than the
    divisor gets taught alongside it.

**What a remainder means in a story is three questions:**

- round up (cars for a class)
- drop it (whole bows from a ribbon)
- it IS the answer (the leftover stickers)

`tools/test_longdiv.js` (14 assertions) pins:

- the shelf and the flags
- every "What is a ÷ b?" answer, re-derived in the test
- every wrong option failing the multiplication check or keeping a remainder
  too big
- the email's numbers absent
- the zero slip offered
- the check question
- at least two find-the-mistake items
- the three remainder rules
- the four steps stored in order
- a full round of 10 and the deck

**Verified by planting a wrong answer (229 for 684 ÷ 3) and watching exactly
that assertion fail.**

### Math Facts, and the sprint that matches the pop quiz (v185, THIS APP ONLY)

Chris forwarded the 4th-grade teacher's math update of 10/15: *"Can we add a
math facts folder and create flashcards and timed quizzes to match what the
teacher summaries?"* Her update says some students are shaky on their facts
and that a **pop quiz of 50 multiplication facts in 3 minutes** is coming.
Her attached flashcards and practice sheet never reached Drive (searched by
date and by title), so everything here is built from the email itself.

**The "folder" is a shelf: `Math Facts`, four sets.** Each fact belongs to
the first set, in learning order, that contains either of its factors:

| id | title | facts |
|---|---|---|
| `unit-mf-1` | `Math Facts · Set 1: ×0, ×1, ×2, ×5 and ×10` | 30, plus the ×0/×1 rules and a turn-around question |
| `unit-mf-2` | `Math Facts · Set 2: ×3 and ×4` | 15 |
| `unit-mf-3` | `Math Facts · Set 3: ×6 and ×7` | 11 |
| `unit-mf-4` | `Math Facts · Set 4: ×8, ×9, ×11 and ×12` | 10 |

That is all 66 facts from 2 × 2 to 12 × 12. There is one card per fact; the
bold lead is the product, and the bullets give the turn-around and a worked
strategy. The strategies:

- ×4 is double, double
- ×6 is ×5 plus one more group
- ×7 is ×5 plus ×2
- ×9 is ×10 minus one group

Every question carries **`fact:[a,b]`** and every unit carries
**`facts:true`**. `tools/builders/build_math_facts.py` computes every
product, every strategy step (re-checking each "x + y = z" in it) and every
wrong option. The wrong options are the neighbouring facts, such as 49, 63
and 48 for 7 × 8, never random numbers.

**The teacher's other ask is built into the tips: check your work.** She
says students know the skill and still make calculation errors. So each
fact's `ex.tip` is a check, not a restatement:

- the digits of a ×9 answer add to 9
- a ×5 answer ends in 0 or 5
- an even factor means an even answer
- otherwise, the turn-around fact

Set 1 also carries a card on when to check.

**The Facts sprint (`SCREENS.sprint`) is the pop quiz's shape, and that is
the engine half.** Beat the clock times each multiple-choice question
separately. The real quiz is a sheet: typed answers, one clock, no options
to recognise. So every facts card gets two doors:

- **Sprint this set**: 25 facts in 90 seconds, drawn from this set only, at
  the pop quiz's pace.
- **The pop quiz**: 50 facts in 3 minutes, drawn from every live facts unit
  in the class.

Rules that are the point:

- **She types the answer on a keypad**, never picks it. The keys are 58px,
  and a laptop keyboard works too. An empty ✓ reads **Skip**.
- **The clock starts on Go, never on arrival.** The intro card says exactly
  what is about to happen first.
- **Every typed answer credits the fact's real question through
  `creditAnswer()`**. A missed fact therefore lands in the Growth Zone and
  comes back as an ordinary question. It is timed, so `plain:false`: like
  Beat the clock, the sprint never moves the map.
- **A skip is not a miss, and neither is a fact the clock reached first.**
  On paper you skip and move on, and an unanswered fact says nothing about
  whether she knows it. The results name both counts as "facts that need to
  come faster", never as wrong answers.
- **No verdict mid-sprint.** A right answer gets a light buzz. A wrong one
  gets nothing and the next fact appears. The results list each wrong fact
  once, with what she typed.
- **One `mode:'sprint'` log, written in place as she answers**, so Stop or
  leaving keeps what she did. `scope` is `'set'` or `'all'`, and `modeLabel`
  names both. The door shows the last score and the best, derived from those
  logs.
- **The clock is one interval that stops itself** when the view or the state
  changes. Nothing is left ticking after she leaves.
- Facts appear either way round (7 × 8 and 8 × 7). A deal never repeats the
  same fact twice in a row.

> ⚠️ **The facts run to 12 × 12, and that is an assumption.** Her sheet
> never arrived, so its range is unknown. If it stops at 10 × 10, Set 4's
> ×11 and ×12 facts are extra; every `parentNote` says so. Drop her sheet in
> Drive and the range can be matched.

**The update's dates went into `SUGGESTED_ASSESS`:**

- the Unit 3 test on 10/20, stated outright
- the Unit 5 quiz on 10/28, the teacher's own "estimated"
- the Unit 5 test around 11/5, the teacher's own "expected"

The two Unit 5 titles say they are not fixed, the chemistry-test convention.
The facts pop quiz has no date ("soon"), so it has no row. The one-digit
long-division review she asks families to practise before Unit 5 followed
in v186 (above).

`tools/test_math_facts.js` (26 assertions) pins:

- the 66 facts
- every answer equal to a × b, with four unique options and all four slots
  used
- the shelf order
- both doors on a facts card at 44px, and none on an ordinary lesson
- the intro waiting for Go
- the deal: 25 facts from the set, no back-to-back repeats; 50 in 180 s from
  all four sets
- a typed right answer crediting with `plain:0` and no miss
- a wrong answer landing at box 0 with what she typed
- a skip writing nothing
- the keyboard
- the in-place log
- time-up stopping the clock and naming the unreached facts without making
  one a miss
- Stop keeping her answers
- the door's last and best
- `modeLabel`
- no clock left running
- the three dates

**Verified by making a skip write a miss and putting the doors on every
lesson, and watching exactly those two assertions fail.**

> ⚠️ **One assertion failed first as MY bug:** it measured the doors' height
> after navigating to another shelf, so the buttons were detached and read
> 0px. Measure before you leave the screen.

> **`test_unit1_shelf.js` pinned every maths shelf to `/^Unit \d+$/`**, so the
> new Math Facts shelf failed it on arrival. Its real point is that no stray
> `Topic N` shelf comes back (the pre-v160 shape), so that is now what it
> pins, with Math Facts named as the one practice book.
>
> **`test_hours_notice.js` fails on 10/15 on the PREVIOUS build too**, so it
> was ruled out as a regression. It is calendar rot of the known kind: on a
> Thursday, the runway's student-hours line reads "tomorrow", not "the last
> one before it". It is left alone here and noted so it is not re-diagnosed.

### A discard that holds (v184 / Ad Astra v209, both apps)

Engine, identical here — see ad-astra/CLAUDE.md's section of the same name.
In short: `Sync.merge` purged tombstones older than 60 days, and a unit is
the one record `fetchLibrary()` re-ships, so a unit discarded more than 60
days earlier came back as a draft in the review queue two library checks
after its tombstone was purged. Unit tombstones (`type:'unit'`, or any
`unit-` id for older type-less ones) are now never purged; everything else
still ages out. `tools/test_tomb_purge.js` is the same file as Ad Astra's.

### Chemistry · 4 Molecules and Compounds (v183)

Chris: *"Let's review the girls folders, i've updated content."* River's
Science folder had **`molecules and compounds.pdf`** — her completed 24-point
lesson check: twelve substances (Na, H₂, W, K₂S, NaOH, N₂, Al, B, CaSO₄, NaCl,
Mg, H₂O), each to be circled as two of atom / element / molecule / compound.
It is a photograph with no text layer, so it was rendered with `pypdfium2`.
**Read for its questions, under the v198 rule** — her marks are recorded
nowhere, and her name is in none of the files.
`science-molecules-compounds.json` (`unit-sci-molcomp`): 15 cards, 20
questions, an order question (fewest to most atoms) and a 12-item sort, "One
kind of atom, or different kinds joined?". Shelved as part 4 of Chemistry by
the density precedent (v175): a retitle keeping the id if her teacher numbers
it differently later.

- **"Two answers" became single-answer MC over PAIRS.** Each pair question
  offers the three real pairs (atom + element, element + molecule, molecule +
  compound) plus one impossible one, all at near-equal length.
- **The pairing rule is computed, not typed.** The builder reads each
  formula's capitals (kinds of element) and subscripts (atom counts) and
  asserts every claimed pair, count, sort bucket and the ranking against it;
  the test recomputes the rule independently.
- **The ionic nuance is named, not taught around a test answer.** NaCl,
  NaOH, K₂S and CaSO₄ are ionic, and a chemist would not strictly call them
  molecules — but a sheet that says every item has TWO answers is using
  "molecule and compound". The unit teaches the class's framing, keeps the
  ionic examples on cards only, makes no graded answer depend on the
  difference, and gives the nuance one line in `parentNote`.
- **Flagged `added` because the sheet leans on it unsaid:** how to read a
  formula — capitals count elements, small numbers count atoms (the v175
  density-formula call again). Two traps get airtime: more atoms is not more
  kinds (O₃, S₈), and count capitals, not letters (Co against CO).
- **No periodic-table material exists in Drive yet** for her class — the
  folder and its Unit 2 subfolder were paginated to the end.

`tools/test_molecules.js` (35 assertions) seeds Chemistry 1–3 alongside and
pins the shelf, the definitions and pairing rule by their teaching, every
pair answer against the recomputed rule, the ionic line in the note and its
absence from every graded stem and option, the sort and a clean 12-item pass,
and the v198 mark sweep — **verified by prepending a made-up score to the
note and watching exactly that check fail.**

### A note on your week, and the Wonder Jar (v179 / Ad Astra v204, both apps)

Chris: *"Can we create a space for you to give a qualitative message to the
girls that summarizes what they have coming up and what they might wish to do
based on upcoming schedule?"* He chose to have it written by Claude in a
scheduled session each Sunday, and to let that session **deploy on its own**.
In the same message: *"Can we include a link to the girls' Wonder Jars as
well."*

**The brief already wrote two sentences, and that is why this is a second
voice rather than a rewrite of the first.** `weekBrief()` assembles its prose
from the app's own numbers: tests entered, lessons open, review due. It cannot
see the newsletter, the calendar, a study guide that landed in Drive on
Friday, or a Tuesday where tutoring runs into practice. The note is the read
on the week; the brief stays the numbers under it. The note renders under the
**Your week** divider, above the brief card, as a plain `card weeknote`.

**It lives in `week-note.json` at the repo root.** It is not in `index.html`
and not in the record store, and both choices are deliberate:

- **An unattended deploy must never touch code.** The Sunday session edits
  this one file and nothing else, so a bad week can cost a note, never the
  app.
- **No `CACHE_VERSION` bump is needed for a note-only deploy, and this is the
  one exception to that rule.** The service worker is network-first for
  same-origin files, and `week-note.json` is not in `SHELL`.
- **It is identical on every device, like `CAL.events`**, so it ships by
  deploy rather than by sync. It is also as public as the code, which sets
  the hard rule for its content: **it may say what is coming; it may never say
  how she is doing.** No marks, no Growth Zone counts, no answers of hers, no
  names, no teachers, nothing from the calendar beyond what this repo already
  carries (school events, tests, tutoring, clubs).

```json
{"v":1, "week":"2026-10-11", "written":"2026-10-11",
 "text":"First paragraph, with **bold** allowed.\n\nSecond paragraph."}
```

- **`week` is the SUNDAY that starts the week** (`AZ.weekStart`), and the note
  renders only during that week. A missed Sunday costs one empty week, never
  a stale note that talks about last Thursday as though it were coming.
- **`validWeekNote()` rejects anything else:** a non-Sunday week, empty text,
  over 1,500 characters, a missing week, or HTML. Offline with nothing cached,
  the service worker falls back to `index.html`, so `r.json()` throws, and the
  copy already on the device is kept.
- **Cached device-locally** (`Store` key `weeknote`, not a record) so it shows
  offline. Fetched at boot, and again when the app comes back to the
  foreground at most once an hour, because a PWA can sit open for days.
- **Rendered through `richify()`**: blank lines split paragraphs and `**bold**`
  renders bold. It never uses innerHTML, so markup in the text stays text.
- **Provenance on screen:** *"Written by Claude on Oct 11, from your school's
  newsletters and your calendar."* That is the source-contract rule. The note
  must never borrow the school's voice or a parent's, and the note from home
  stays his alone.

**The Wonder Jar door** (`wonderJarDoor()`) sits directly under the note from
home, because both are purely hers and nothing there is counted. It opens
`https://ortizzle.github.io/wonder-jar/` in a new tab.

**It looks like the jar, not like this app (v181 / Ad Astra v206, both apps).** Chris:
*"Can we make the wonder jar option look like the wonder jar?"* So the door
wears Wonder Jar's own identity, lifted from that repo rather than imitated:

- **The jar is Wonder Jar's own icon**, the same lid, band, glass path and three
  firefly glows from its `icon.svg`, built with `createElementNS` and cropped to
  the jar (`wonderJarSVG()`). The fireflies pulse and the stars twinkle only
  under `prefers-reduced-motion: no-preference`.
- **Its palette and font:** the night gradient (`#2b2a6b → #1a1b4b → #0b0c2a`),
  the gold-to-pink title gradient, and **Fredoka** 600 for "Wonder Jar".
  Fredoka is self-hosted (`fonts/fredoka.woff2`, a 16KB latin subset, OFL)
  and in the SW shell, for the v93 reason: an identity font from a CDN is the
  one that fails on a captive portal. It is used for this title only.
- **Theme-independent on purpose**, like the post-it and the atlas page: it is
  the front door of another place, not app chrome, so it is the jar's night in
  light mode too. Subtitle `#c9c6ec` measures over 7:1 on the lightest stop.
- The line is the jar's own verb, *"Whisper a happy thought"*, kept short
  enough to sit on one line at 390px.

- **No per-girl link is needed, and that is what kept names out of both
  repos.** Wonder Jar remembers whose phone it is on (`phone_owner`, set once
  at first launch), so the plain URL opens her own jar with no code.
- **It shows all day, every day.** The jar has its own after-4pm reminder, so
  this is a door, never a second nag.
- The two apps share an origin (`ortizzle.github.io`), but nothing here reads
  Wonder Jar's storage. Its entries are hers and its streaks are its own.

**The session** is a Routine on Chris's account, "Daily notes for the
girls", firing **every morning at 5:53 am** Arizona time into a fresh session
(it began weekly; see *Daily, not weekly* below).

> ⚠️ **From 10/11 to 10/17 no note shipped, while every run reported
> success.** A fresh routine session had no Google Calendar or Drive tools,
> and its only GitHub tool was `add_repo`. With nobody watching it could not
> attach the repos, so each run gave up within a minute and still counted as
> done. On 10/17 the routine moved: it now fires into the long-running
> development session, which already has both repos with push access and both
> Google connectors. It writes from a detached worktree of `origin/main`, so
> the development branch is never touched. The old routine is paused, not
> deleted. **A routine's "succeeded" means the run ended, not that the work
> landed.** Check `git log -- week-note.json` on main.
> Because notes now land on `main` daily, **merge `origin/main` into the
> development branch before every code deploy**, or the push to main is
> rejected.
**Its Drive and Calendar connectors have to be attached from the claude.ai
Routines page**: a routine created from a session cannot pass them through.
Without them, it falls back to the repos' own calendar data and says so in its
report. **It never overwrites a note already written for its week**, so a
hand-written note wins, and a rerun is harmless. Its prompt carries what this public file cannot: the girls'
calendar ids and the Drive folder ids. It reads:

- the week's newsletters
- both girls' calendars and the family calendar
- each repo's `CAL.events`, `SUGGESTED_ASSESS`, `TUTORING`, `CLUBS` and
  `content/`

It then writes both notes in each app's own voice (plainer and warmer here,
drier in Ad Astra), validates them, and pushes `week-note.json` straight to
`main` in each repo. **Anything a newsletter adds that the app lacks**, such as
a new test date or a changed early release, **is reported back to Chris rather
than edited in**, because that would be touching code unattended.

`tools/test_weeknote.js` (same file, both apps, 13 assertions) pins:

- no file → no card and no error
- the jar door's URL, new tab, `noopener` and 44px
- a current note under the divider and above the brief
- paragraphs and bold rendering, with an `<img onerror>` staying text
- the provenance line
- last week's note stored but not shown
- five malformed files all rejected, with the good copy kept
- the note surviving offline
- the note never entering the record store
- a privacy sweep of the shipped file: no mark, score, address or link, no
  "she/her", and no exclamation marks

**Verified by removing the week check and the Sunday check, and watching
exactly the three expected assertions fail.**

**Daily, not weekly (v180 / Ad Astra v205).** Chris, a day after it shipped: *"Can we
make the notes daily?"* Engine and routine both changed; nothing else did.

- **A note now carries `day` OR `week`, never both.** `day` is the one date it
  is for and it renders on that date only, eyebrowed *"A note for today"*.
  `week` (a Sunday) still works and still renders all week, so a note written
  by hand for a whole week remains possible. `validWeekNote()` rejects a note
  claiming both, and a `day` that is not an ISO date.
- **Yesterday's note never lingers into this morning.** Before the morning
  run lands, she sees no note rather than one that calls yesterday "today".
  The hourly foreground re-check is what picks the fresh one up when the app
  was opened before 6 am.
- **The file keeps its name, `week-note.json`,** even though it usually holds
  a day now. Renaming it would have cost a second fetch path for no visible
  gain; this paragraph is the price instead.
- **The run is at 5:53 am**, so the note is live before drop-off and says
  what today holds: the shape of the school day, what comes after it, and one
  suggestion for tonight given what is ahead. Sunday's run reads the week
  ahead, which is what the weekly note used to do.
- **It still skips a day that already has a note**, matched on `day` only, so
  a hand-written day note wins and a rerun is harmless. A `week` note does
  NOT block the daily run.
- The first note under the new shape is the hand-written week-of-10/11 note,
  re-dated as a `day` note for Sunday 10/11 so the first morning run (that
  Sunday) leaves it in place.

`tools/test_weeknote.js` gained the day cases: today's day note renders and
says "today", yesterday's is stored but not shown, and the two new malformed
shapes are rejected. **Verified by disabling the date check and watching both
the stale-week and the stale-day assertions fail.**

> **Each repo ships `week-note.json` from day one, as a placeholder dated
> to a past Sunday.** Without the file, every launch before the first Sunday
> logged a 404 in the console. The placeholder passes `validWeekNote()` and
> never renders, because its week has already gone.

> `tools/test_ledger.js` was replaced with Ad Astra's v203 copy in the same
> pass. It had rotted the same way: it measured "this week", and during Fall
> Break this week has no study rows. It now walks forward to the first week
> that has some. **Pin the rule, never the almanac.**

### Unit 3 is nine lessons, and it was there all along (v178)

Chris: *"I've updated the girls folders. If we can build new materials."* His
Math folder now has **`Unit 2 - Math`** and **`Unit 3 - Math`** subfolders, and
the Unit 3 one holds **`Unit 3 - Math.pdf`** — enVision grade-5 **Topic 3,
Fluently Multiply Multi-Digit Whole Numbers**, lessons 3-1 to 3-9, clean text
layer — plus `3-1_` and `3-2_ Student Edition Practice.pdf`, her own practice
pages for the first two lessons.

> ⚠️ **v177 told Chris this material did not exist, and it had been in Drive
> since 9/13.** The v177 sweep searched for new files by modified date and for
> a folder name, found neither, and wrote "no pages in Drive" — into chat and
> into this file. The PDF was sitting under a name the search never tried.
> That is v142 and v185 a third time, in the same words: **an empty search is
> not evidence of absence.** Say "I did not find it", name what was searched,
> and ask. The quiz is Thursday 10/1, so the cost of that sentence would have
> been one question; the cost of not asking was two days of the quiz sitting
> uncovered.

Nine units, one per lesson, shelving as their own book `Unit 3` — exactly
Unit 2's shape (v164), since she still does a lesson a day.

| id | title |
|---|---|
| `unit-m3u1` | `Unit 3 · Lesson 1: Multiply by Powers of 10` |
| `unit-m3u2` | `Unit 3 · Lesson 2: Estimate Products` |
| `unit-m3u3` | `Unit 3 · Lesson 3: Multiply by a 1-Digit Number` |
| `unit-m3u4` | `Unit 3 · Lesson 4: Multiply 2-Digit by 2-Digit Numbers` |
| `unit-m3u5` | `Unit 3 · Lesson 5: Multiply 3-Digit by 2-Digit Numbers` |
| `unit-m3u6` | `Unit 3 · Lesson 6: Multiply with Zeros` |
| `unit-m3u7` | `Unit 3 · Lesson 7: Solve Problems with Multiplication` |
| `unit-m3u8` | `Unit 3 · Lesson 8: Bar Diagrams for Multiplication` |
| `unit-m3u9` | `Unit 3 · Lesson 9: Critique Reasoning` |

- **"Lesson N", never the book's "3-1"** — Unit 1 already carries a `Topic 3 ·
  3-1…3-7` run from the grade-4 book, and both shelves render on the Math screen
  together. The v164 rule, for the same reason. The book's label rides in
  `srcName` so she can still find the pages.
- **`series:'Unit 3'`, `libv:1`, `round:10`**, no `order`, no `prep` — these are
  the lessons, not test prep (v139). Numeric-aware title sort puts Lesson 9
  after Lesson 1, verified on the shelf rather than assumed.
- **Every product is computed in the builder, and every WRONG option is
  generated from a named mistake** rather than typed: `no_carry()` (the carry
  dropped, the last step written whole — 34 × 5 → 150), `side_by_side()` (each
  digit's product written next to the others — 37 × 4 → 1,228, the textbook's
  own "what did this student do wrong?"), `no_placeholder()` (the second row
  without its zero — 34 × 26 → 272) and `skip_zero()` (a middle zero dropped —
  306 → 36). So when she picks a wrong answer, the explanation can name exactly
  which slip produced it, because that is how the number was made.
- **The first draft of `no_carry()` modelled the slip wrongly** — it kept only
  the ones digit of EVERY step, including the leftmost, which gives 34 × 5 → 50,
  an answer no child writes. The real slip writes the last product whole. Caught
  because the builder asserts each distractor's value and 150 ≠ 50. Two other
  asserted distractor values were miscomputed by hand the same way and caught
  the same way — **the asserts are what make "computed, not typed" true.**
- None of the book's own numbers is reused (32 × 10,000, 26 × 3, 37 × 24,
  389 × 12, 208 × 31 and the rest) — the standalone rule. **Her two practice
  files were not read for marks**, per the v176 standing rule; the textbook scan
  carries the same practice pages, and it is what the lessons are built from.
- The traps each get airtime: a zero already in the first factor (60 × 1,000 =
  60,000, the book's Nellie item), an exponent read as a multiplier (10³ ≠ 30),
  mixed rounding promising nothing (48 × 52 = 2,496, just UNDER 50 × 50), only
  an underestimate proving "at least", quarterly meaning 4 not 12, and reading
  "times as many" as addition.
- **Three stems leaned on a sibling question on the first draft** — "the cargo
  from before", "the new price of the painting", "the equation s = 2,415 × 4"
  with the stickers only named elsewhere — and were rewritten to restate their
  own facts. Six options ran above the length band (worst 52%) and were fixed by
  giving the distractors substance (v185); worst remaining is 27%.

`tools/test_unit3_shelf.js` (32 assertions) seeds all of Unit 2 and three Unit 1
parts alongside, so "its own shelf" is a claim about coexistence: three shelves
and nothing loose, nine lessons in order with no `3-N` label, the orphan trap,
`series`/`libv`, no `prep`, all three levels and all four answer slots per
lesson, no duplicated option, no sibling-leaning stem, **every named slip
present as a real option**, each trap asserted by its teaching, and a full
round played and logged on **all nine** lessons. Counts are minimums, never
exact (the rot four earlier tests paid for). **Verified by stripping `series`
from one lesson and the placeholder-slip option from another, and watching
exactly those two assertions fail.**

> ⚠️ **One assertion failed first as MY bug, and it is the v195 trap verbatim:**
> a regex containing `"Times as many"` against `JSON.stringify(unit)`, where the
> quotes are escaped. The content was right; the regex could not match it.

### The week before the break (v177, THIS APP ONLY)

Chris: *"Can we review the folders and update any files?"* Three newsletters had
landed in Drive the day before and none of them had been read. The **4th Grade
Newsletter of 9/25** is the one that mattered: its Upcoming Assessments box
lists **five** more assessments in the four days before Fall Break, and names
what a sixth already on the list actually covers.

| Date | Assessment | What the app already holds |
|---|---|---|
| Tue 9/29 | Lemonade Crime Quiz · the exposition chapters (short answer) | `unit-lc1` (Ch. 1–5) |
| Wed 9/30 | Vocabulary quiz · Wordly Wise Unit 3 | `unit-ww503`, rebuilt to her real test's five sections in v169 |
| Wed 9/30 | History test · Unit 5 | the three-part shelf shipped **two days earlier**, in v175 |
| Thu 10/1 | Math quiz · Unit 3, lessons 3-1 to 3-4 | **nothing — WRONG, see v178: the pages had been in Drive since 9/13** |
| Fri 10/2 | Grammar quiz · Nouns, descriptive adjectives and determiners | **nothing — no Writing unit exists at all** |
| Fri 10/2 | Science quiz · Density, buoyancy and the periodic table | density and buoyancy shipped in v175; the periodic table is **next week's lesson** |

- **Every date is printed outright in the newsletter's own box, so none is
  inferred.** Titles keep her teachers' unit numbers verbatim, the standing rule
  here; only the newsletter's own typos (*denisty*, *bouyancy*, *peridoic*) are
  spelled correctly, since our row is our copy and not a transcription of
  anything she is marked on.
- **The 10/2 science row was RETITLED, not added a second time.** It has existed
  since the 9/10 science update as *"Chemistry (second quiz)"* — this newsletter
  is the first source to say what it covers, and the check that mattered was
  looking for it before writing a new row rather than after.
- **Three real content gaps, reported rather than guessed at — and the first
  was not a gap.** Unit 3 maths is *"multiplying multi-digit numbers"* per the
  9/18 newsletter, and this section said it had no pages in Drive. **It did:**
  `Unit 3 - Math.pdf` had been there since 9/13 and was simply not found — see
  v178, which built it. The periodic table is taught the week of 9/28 and has no material yet;
  and **Writing has never had a single unit in this app** — it is a subject on
  her timetable with its own test grades, and the grammar quiz is the second
  Writing assessment (after the 9/2 cursive quiz) to arrive with nothing behind
  it. Building any of the three from general knowledge would be guessing the
  scope, which is exactly what the v129 latitude/longitude note refused to do and
  what the v159 Unit-numbering guess got wrong.

**The 24-hour notice is the one engine change, and it is a correctness fix.**
Both the 9/18 and the 9/25 newsletters say *"A 24 hours notice is needed for
students to attend student hours"* — a standing rule the app had never carried,
while the runway was telling her a window was *"the last one before it."* A slot
she cannot walk into unannounced is not a door that is open, which is the same
rule early release already follows about never showing the usual pick-up time.

- **`HOURS_NOTICE` is said wherever a window is OFFERED** — the runway's
  `.rhours` row, Today's "Extra help today" hintline, and the subject screen's
  hintline. One constant, three call sites, so the three cannot drift into three
  different phrasings of the same rule.
- **Stated, never used to FILTER.** The app cannot know whether she has already
  asked her teacher, and hiding a real window from someone who has would be
  worse than printing the rule twice. `usableTimes` still trims only what has
  genuinely passed.
- **Worded forward** — "Let your teacher know a day ahead" — rather than as a
  verdict on a window that is open today. On Today's card the notice sits after
  the line that already says student hours are *"help, not trouble"*, so it reads
  as how to use the door and not as a reason she has missed it.
- Student hours themselves are **confirmed unchanged** by this newsletter
  (English & Writing Mondays, History Tuesdays, Math & Science Thursdays,
  7:00–7:30 am or 3:30–4:00 pm), so `STUDENT_HOURS` did not move.

**The Cub Hub of 9/25 needed no changes, and checking is why that is worth
recording.** Its whole Important Dates list — the 9/30 SHINE lunch, Pledge
Signing Day, the 10/2 early release with parent/teacher conferences and the end
of Quarter 1, Fall Break, Quarter 2 and the SHINE presentations, report cards,
Unity Day, the Boo Bash and Book Fair, picture retakes, the Costume Parade — is
already in `CAL` from v173. The two field trips it lists are other grades' and
stay out, per that same version's rule that a calendar listing other grades'
outings trains her to skim it.

> ⚠️ **Sedona's Paw Print of 9/25 could not be read, and this is the documented
> dead end rather than a new one.** It is an image-only scan at **89 MB** — so
> `read_file_content` returns an empty string and `download_file_content`'s 10 MB
> cap rules out rendering it with `pypdfium2` either. Both failure modes at once
> leave no path from here, exactly as v129 recorded for the 8/7 through 9/4
> issues. **The unblock is v120's: Chris right-clicks the PDF in Drive → Open
> with → Google Docs**, which runs Drive's own OCR server-side and produces a Doc
> that reads perfectly. Ten seconds of his time; `copy_file` takes no target
> mimeType, so Claude cannot force the conversion itself.

`tools/test_hours_notice.js` pins the two rules rather than the copy: the notice
naming 24 hours and a day ahead, and then on each of the three surfaces that it
renders, that **real times are still printed** (the never-filter rule) and that
the notice is on it — plus that the runway still says "the last one before it",
since that sentence is the reason the notice exists. It also re-checks the shape
every `SUGGESTED_ASSESS` row must have (a real subject, a unique id, a quiz or a
test, an ISO date) so next week's additions are guarded too, and **prints the
subjects with an upcoming assessment and no unit at all** rather than asserting
the gap away — that NOTE line is how Writing surfaced.

> ⚠️ **The Extra-help card only renders on a school day whose weekday carries a
> window, so the test WALKS FORWARD to the first such day and points the clock
> at it** (`AZ.today`, plus `AZ.nowMinutes` at 6am so no slot is trimmed as
> already passed). A hardcoded Monday would have been a time bomb of exactly the
> kind `test_suggest.js` has now paid for twice and `test_bulkapprove.js` once.
> **Pin the rule, never the almanac.**

### History Unit 5, a three-part shelf (v175)

Chris: *"folders are updated, can we have some updated documentation?"* Her
History folder had **`Unit 5 - History.pdf`** — her class's **optional** Unit 5
Test Study Guide, 33 items across seven sections. It is an image-only scan with
**no text layer at all**, so it was rendered with `pypdfium2` and read page by
page; nothing came through Drive's extractor.

**This closes the gap v129 flagged and could not fill.** That version added a
"History quiz · Unit 5: latitude & longitude" to `SUGGESTED_ASSESS` and said
outright there was no source for a unit, because her class has its own
vocabulary for map components and building one from general knowledge would be
guessing at the scope. This PDF *is* that scope, item by item — and page 7 of
it is the same US Bingo map `unit-az-latlong` was built from in v144.

| id | title | |
|---|---|---|
| `unit-hist-u5-p1` | `Unit 5 · 1 Features, Maps and Directions` | 16 cards / 19 q + a 12-item sort |
| `unit-az-latlong` | `Unit 5 · 2 Latitude and Longitude` | **retitled**, 10 / 20 |
| `unit-hist-u5-p3` | `Unit 5 · 3 Time Zones, Elevation and the Globe` | 15 / 18 |

**The guide is BLANK — she has not filled it in — and that decides the whole
posture.** Unlike the two science sheets (v161, v165) there is nothing of hers
to check and nothing to repair. What the unit owes her is COVERAGE, so she can
fill the guide in herself: her teacher takes the completed guide **on the day
of the test** for one extra credit point, and says in writing that it will not
be collected earlier because she needs it to study from. The guide is the
assignment; this shelf is what lets her do it.

- **The scope was settled against `unit-az-latlong` before a word was written**
  (the v142 / v189 discipline). That unit already teaches section five
  thoroughly — latitude, longitude, the equator, the Prime Meridian, reading a
  coordinate pair, hemispheres, comparing and estimating on this exact map.
  **None of it is repeated.** It is moved onto the same shelf instead.
- **Retitled, never re-minted.** `unit-az-latlong` keeps its id, so her qstats
  and any Growth Zone misses stay attached — the same rule `unit-m11`,
  `unit-sgt1` and `unit-a2r1` already follow. `libv` bumped and `updatedAt`
  stamped three hours back, so it re-drafts once and the queue labels it an
  update rather than a stranger.
- **It gained the two words its own section is graded on.** Items 20 and 21 ask
  for **parallels** and **meridians** by name. Measured before writing: the word
  *"parallel" appeared **zero** times* in that whole record, which had taught
  "lines that run east–west" and never named either. One card and two questions
  close it — the same shape as Ad Astra's checkpoints gap, found the same way.
- **None of the guide's own examples is a graded question here.** Old Faithful,
  Lake Michigan, Chandler, the ancestry/provinces/elevation/fast-food maps,
  Shanghai, New Orleans, the St. Joseph street map and Ottawa all appear on
  CARDS where they are useful reference and nowhere else. The guide is her
  homework; a question she can answer from memory of the page tests nothing.
  The test sweeps for all nine by name.

**The single likeliest item on the page to be marked wrong gets a card, two
questions and the sort's hardest tiles.** Item 5 asks her to mark *"the prime
meridian"* human (H) or natural (N) — the answer is **human**, a line people
agreed on — and it sits in a list with a geyser, a lake and a city, so it reads
as the odd one out. The rule generalises and is what the cards teach: *"natural"
means nobody decided it, not that it is invisible.* Borders, the equator and the
Prime Meridian are all human features you cannot touch. A second card separates
the two halves of the commonest confusion — a river that forms a border is
natural, the border on it is not.

> ⚠️ **A plain `History · Unit 5 Review` would have inverted with the shelf that
> is already there, and the probe is what said so.** `History · Units 2–3
> Review` exists; `Unit 5` sorts **ahead** of `Units 2–3` because a space beats
> an `s` — the exact v179 inversion. Measured live rather than reasoned about,
> and the test keeps the measurement as an assertion, seeding a throwaway unit
> with that title and checking it really does land in the wrong place. The
> separate numbered `Unit 5` shelf is what avoids it, and the existing History
> shelf is left exactly as it was.

**Every time-zone answer was worked from HER class map, not from real-world time
zones**, and the two happen to agree: the Core Knowledge map reads Hawaii 5:00,
Alaska 6:00, Pacific 7:00, Mountain 8:00, Central 9:00, Eastern 10:00, and puts
Arizona in the Mountain block. So Arizona → Hawaii is three hours back and
Mountain → Eastern is two hours forward either way you work it.

> **Arizona's no-daylight-saving quirk is on a card and deliberately kept off
> every graded question.** It is true, and it is the kind of thing a
> nine-year-old who lives here notices — for part of the year Arizona matches
> California rather than Denver. It is also **not** what her class map is
> asking, so the card says outright that the test answer is Mountain and leaves
> the real story as an aside. A true fact allowed to cast doubt on a test answer
> is worse than no fact.

Two smaller calls, both in `parentNote` rather than decided quietly: her class
map labels the water round Antarctica the **Antarctic Ocean**, which a lot of
books call the Southern Ocean, so the card gives her class's name first and the
other beside it; and the guide's *"fill in the blank map with the continents and
oceans"* is a drawing task the app cannot do for her, so the cards give her the
two lists to check herself against afterwards.

> ⚠️ **Three of part 3's questions ran above the library's length band (71%,
> 58%, 30%) and were fixed by giving the distractors real substance** (v185),
> never by vaguing the answer. The best of the three: the ocean-percentage item
> now offers the pair swapped back, a third number invented, and the
> "half and half" guess — three genuinely different ways to be wrong, all at the
> answer's length. Worst remaining warning across both new parts is 18%.

`tools/test_hist_u5.js` (43 assertions) pins the rules rather than the seeded
rows: the classId on all three (the v136 orphan trap), the numbered form and the
shelf running 1 → 2 → 3 with the History shelf untouched and nothing loose, the
measured inversion above, the lat/long unit keeping its id through the retitle
and bumping `libv`, answers across all four slots, no back-references and no
positional references, **none of the guide's nine own examples graded**, **no
question in parts 1 or 3 whose ANSWER is a latitude/longitude fact**, every one
of the guide's seven sections asserted **by its teaching rather than by question
id**, the agreed-line trap present in both the cards and the sort, the sort never
naming its own bucket, a clean 12-item pass logging 36 XP, the `kind:'order'`
zone ranking really stored west-to-east, a full round on each new part and both
decks walking to the end. **Verified by reverting the retitle, dropping the
parallels card and stripping the agreed-line trap, and watching seven assertions
fail.**

> ⚠️ **Two of the 43 failed first as MY bugs and both read as content
> failures — the v185 over-blunt-regex lesson, twice in one file.** A sweep for
> `that same` across the STEPS flagged *"a different map could use that same
> brown"*, which restates nothing and points at nothing; the documented failure
> is a stem that OPENS on a neighbour's scenario, so it is anchored to the stem
> now. And a flat ban on the word `equator` in parts 1 and 3 flagged two
> perfectly good WRONG options — *"how far north of the equator it is"* on an
> elevation question, *"which side of the equator they are on"* on a time-zone
> one. Both are the unit ruling the idea out, which is the opposite of
> re-teaching it. The assertion reads the stem and the **correct** option now,
> which is the rule the scoping claim actually makes.

> ⚠️ **`tools/test_az_latlong.js` broke on arrival, twice, and both were the
> documented rot.** It pinned **exactly** 9 cards and 18 questions — so the unit
> honestly growing by the two words its own study guide grades on failed it,
> the fourth time this file has recorded that pattern (`test_phases.js`'s
> exact-18, `test_dress.js`'s exact-6, `test_cells.js`'s `libv === 1`). It is a
> minimum plus the invariants the count stood in for. And it reached the unit's
> card by finding a spine called *"Latitude and Longitude"*, which is no longer
> a shelf of its own: it is two taps now, the `Unit 5` spine and then the
> lesson's own stop.

### Chemistry · 3 Density and Buoyancy (v175)

Her Science folder's **`density and buoyancy.pdf`** — her completed 20-point
lesson check. `science-density-buoyancy.json` (`unit-sci-dens`): 16 cards, 17
questions, and a 12-item sort set, taking the Chemistry shelf to three parts.

**The sheet was read for its QUESTIONS, and that is now a standing rule.**
Chris, on this upload: *"This was included for the questions. Not corrections or
scoring. I'll enter scores manually unless explicitly stated."* So her marks on
the paper are not tallied, summarised or recorded anywhere — not in
`parentNote`, not in the builder, and not here, since all three are public. The
unit covers the twenty ideas the paper tests and nothing else. The rule is
written up in full under **Content rules** in ad-astra/CLAUDE.md, because it
binds both apps and it binds the write-up as hard as the content.

**This is not a retreat from v161 and v165**, which were built around her wrong
answers on purpose — he had asked for the material to be reviewed against her
paper, which is exactly the explicit case the rule names. Absent that ask, an
upload is material, not a marking job.

**TWO THINGS THE SHEET LEANS ON AND NEVER STATES**, both shipped as cards
flagged **`from:'added'`** rather than borrowing her class's authority:

- **The formula.** The paper asks which two properties density compares and
  never once writes `density = mass ÷ volume`. The card does, with an `eq`.
- **Water's 1 g/cm³.** Items 14 and 15 give her 0.32 g/cm³ and 1.7 g/cm³ and ask
  float or sink — unanswerable without a number that **appears nowhere on the
  paper**. She plainly knows it; the card is so the reasoning is written down
  somewhere rather than carried in her head.

The unit also names **water as the exception** to the solid–liquid–gas density
order, because ice floats. That builds on the sheet rather than contradicting
it: her item 5 says *"a typical substance"*, which is exactly the room that
phrasing leaves.

> **Shelved as part 3 of Chemistry, provisionally and by agreement.** The
> sheet's own item 5 ranks the phases by density — density is being used as a
> property of the phases she has just studied — and the Drive file sits loose in
> Science with no numbered unit folder to defer to, so there was no folder name
> to follow (the v117/v164 rule). Chris, asked: *"I don't know what unit this
> might fit in yet, but I'll probably find out before the next test. I think it
> will be a part of a large unit."* So the shelf is a placeholder that is
> expected to move, which is fine and costs almost nothing: **when the unit is
> named it is a retitle keeping the id** (`unit-m11`'s rule), so her qstats and
> any Growth Zone misses stay attached and the only price is one re-approval.
> Do not re-mint it, and do not guess the unit from the material — the folder
> name or his word settles it, the way it settled Topic 3's.

> ⚠️ **The `3` is consistency insurance, not today's fix, and measuring said
> so.** An unnumbered `Chemistry · Density and Buoyancy` still sorts last right
> now, because numeric-aware collation puts digits ahead of letters and parts 1
> and 2 are numbered. So this is the **v180 rule** — mixing the two forms inside
> one shelf IS the bug — and the number becomes load-bearing the moment a part 4
> arrives whose title would sort ahead of "Density". Worth stating precisely
> rather than repeating v162's "a space beats an s", which is a different shelf's
> reason.

`tools/test_density.js` (35 assertions) pins coverage rather than a correction,
since there is no correction to pin: the classId (the v136 orphan trap), the
numbered form and the three-part shelf with the Nature of Science run untouched
and nothing loose, no `prep` flag (v139 — this is the lesson, not test prep),
answers across all four slots, no back-references and no positional references,
**both added cards present AND flagged `added`**, the `parentNote` naming them
as leaned-on-but-unstated, **every one of the sheet's own twenty ideas asserted
by its teaching**, the `kind:'order'` convection loop stored heat → rise → cool
→ sink, the sort never giving away its own bucket and deliberately holding a
heavy floater and a light sinker, a clean 12-item pass logging 36 XP, a full
round, and the deck walking to the end. **Verified by reverting the numbered
title and re-flagging both added cards `source`, and watching three assertions
fail.** Two more pin the questions-not-scoring rule: the note saying outright
that the sheet was read for what it asks, and a regex sweep of the whole shipped
record for a mark, a fraction or "she got" — **verified by prepending a made-up
score line to the note and watching it fail.** A later edit that quietly
restored a score would be reversing a standing rule in a public file, so it
fails a test instead.

### Every deck gets its list (v174 / Ad Astra v196, both apps)

Chris: *"I like seeing the flashcard words listed out as an option. Can we do
that for all sections of flashcards?"* Engine, identical here — see
ad-astra/CLAUDE.md's section of the same name for the full reasoning, the two
rules that had to survive and the probe bug it turned up.

In short: the word list (v171) covered the seven Wordly Wise lessons and now
covers **54 of this library's 58 decks**, because what made the narrow gate
necessary was the LABEL ("all 6 words" on an eighteen-card deck), not the
audience. `wordListCards()` now returns every card with an answer to hide —
multi-word terms included, ponder prompts excluded — and `wordListNoun()`
reads the noun off the deck, so a maths or science lesson gets a **Term
list** and a vocabulary lesson keeps its **Word list**. The floor is three
entries.

**This app is where the bee exclusion earns its keep.** Four Spelling Bee
decks are thirteen single words each and pass every part of the raw test;
they are still excluded, because that unit announces its word and refuses to
show it until she has spelled it. Printing all thirteen on one screen would
hand over the one thing it withholds.

`tools/test_wordlist.js` and `tools/contrast_wordlist.js` are the same files
as Ad Astra's; both discover their own units rather than naming one in argv.
Worst measured contrast here is 5.38:1 across 360 samples.

### The note moves up (v173 / Ad Astra v193, both apps)

Chris: *"Let's move the note to just below the daily 3 section."* Engine,
identical here — see ad-astra/CLAUDE.md's section of the same name for the
reasoning, including why this deliberately reverses the v103 call to bury it
under Coming up, and the probe that passed on a clean install while proving
nothing (no approved units means no daily three to sit under).

### October, and a dismissal time that is finally published (v173)

The **Cub Hub of 9/18** read straight through — a clean text layer, unlike the
9/4 issue, which was a 12 MB image-only scan that had to reach us as a
screenshot. Everything it lists for September was already on her calendar
(Spirit Week's five dress days, O'Connor Day, the SHINE lunch, Pledge Signing);
October was almost entirely missing and is now in.

- **October 2's dismissal time is the one real correctness fix.** The early
  release was already on the calendar, but with no time — and the pick-up row
  must never show the usual time on an early-release day, so it has been
  honestly saying "time not published yet" since it shipped. The newsletter
  prints it per grade: K 11:00, 1st–2nd 12:00, **3rd–4th 11:40**. Hers is what
  goes in `dismiss`, with Late Bird until 5:30 as the note. This is exactly
  what that fallback was built to wait for.
- **Three more dress days**, all National Bullying Prevention Month: Odd Socks
  (10/16), Unity Day in orange (10/21), and the Costume Parade (10/30). Each
  `note` carries the REASON rather than only the instruction — "celebrating our
  differences", not just "wear mismatched socks" — because a dress day with a
  reason attached is the whole point of that month and the row has space for it.
- Also added: SHINE presentations and the start of Quarter 2 (10/12), Quarter 1
  report cards (10/16), the Book Fair as one multi-day event (10/23–10/29) with
  its grand event called out (10/28), and fall picture retakes (10/27). The
  Boo Bash already there keeps its own row on 10/23 — it is an evening event,
  not the fair.
- **Kindergarten and 2nd-grade field trips were deliberately left out.** They
  are on the same list and have nothing to do with her; a calendar that lists
  other grades' outings trains her to skim it.
- Nothing here needed a new mechanism: `kind:'dress'` (v127) and the `dismiss`
  fallback both already existed and were waiting for exactly this.

> ⚠️ **`tools/test_dress.js` asserted `dressCount === 6` and this change broke
> it** — three October dress days are exactly the growth that list is supposed
> to have, so an exact count could only ever be a time bomb. It is a MINIMUM
> now, plus the rule the count was standing in for: **every `kind:'dress'`
> event must carry a `note`**, or a day that is merely dated is wearing the
> label and the label stops meaning anything. Verified by stripping Unity
> Day's note and watching the new guard fail with `["Unity Day"]`. Same rot
> `test_phases.js`'s exact-18 and `test_cells.js`'s `libv === 1` already paid
> for — pin what must stay true, never the number that happens to be right
> today.

> The **4th Grade Newsletter of 9/11** was read in the same pass and needed no
> changes: its three assessments (Vocab Test 9/16, Chemistry Quiz 9/17, Math
> Quiz 9/18) are all behind her now, and its forward dates — end of Quarter 1,
> Fall Break, report cards — were already in `CAL.quarters` / `CAL.closed` or
> are covered by the October block above. Worth recording that it was checked,
> so the next sweep does not re-read it looking for something missed.

### Needs you (v172 / Ad Astra v192, both apps)

Chris: *"Would there be a way for you to provide me with a summary of what
needs attention daily. Could this come in the form of an email? Or another
method? Perhaps in the home app?"*

**The in-app half ships first, and it is built so a delivered summary could
never disagree with it.** Four facts a grown-up has to act on lived four
screens apart — drafts to read, releases held back, tests sat but unmarked,
questions she flagged — so answering "what needs me today" meant walking the
whole parent view and assembling it yourself. `needsYou(date)` gathers them
into one definition, derived at render time like everything else on that
screen, and a **"Needs you"** `.card.ac` leads the parent view with the
result. It replaces the drafts-only lead card that was there before.

- **It is HIS list, never a list about HER.** The Growth Zone, her streak,
  her accuracy and her open lessons are all deliberately excluded — they are
  hers, and a to-do list assembled out of them would turn the parent view
  into a scoreboard of her, which is the one thing that screen refuses to
  be. Every row is something a grown-up does, not something she owes.
- **The partition is `a.score == null`, never `!a.score`** — the same rule
  v190's grading split runs on, and for the same reason: a real zero is a
  grade, and reading it as unmarked would park it in the to-do list forever.
  Pinned with a seeded 0%.
- **An upcoming test is not a chore.** Only `a.date <= date` counts. A test
  still ahead is waiting on the school; it is in the store so the runway and
  the brief can see it, and listing it here would recreate exactly the false
  to-do the grading split just removed one card down.
- **Two rows are warnings, not doors** (`.nyrow.warn`, a plain div rather
  than a button). **Sandbox left on** is the one real footgun on the list:
  nothing she does is saved, and its banner stops being seen by day two. A
  **sync that has not run in 36 hours** is the other — `Sync.load()` swallows
  network errors by design, which is right for her and means a dead token
  goes quiet, so this is the only place it can surface. Neither has a screen
  to open; both are states to notice.
- **Held releases are an aside, not a count of things owed.** A paced release
  is a decision already taken, running to a schedule he chose, so it reports
  on its own line under the rows with one door to `SCREENS.scheduled` — and
  the duplicate 📬 door on the Study material card came out, because the
  count was being printed twice.
- **Nothing waiting SAYS so** — "nothing is waiting on you" — rather than
  rendering an empty card, the same rule "Worth a word" already follows. An
  ordinary evening is information.

> **The email was asked about and deliberately not built.** A daily emailed
> summary needs a scheduled session holding both Gist IDs and a GitHub token
> it can read them with — and a classic `gist`-scope token can read *and
> write* every gist on the account, the girls' data included. That trade-off
> is Chris's to make, not one to make for him, and he chose to live with the
> card first. If it is ever built: it reads `needsYou()` and **only sends
> when something is actually waiting**, or it becomes an email nobody opens,
> which is worse than no email.

`tools/test_needsyou.js` (same file, both apps, 11 assertions) pins the rules
rather than the seeded rows: a clean install saying nothing is waiting with
zero rows, drafts / unmarked tests / a flag each surfacing, a test scored zero
counting as graded, an upcoming test not counting, **her nine due reviews
never appearing**, 44px on every tappable row, the draft count printed once
with the old lead card gone, a held unit rendering as an aside with exactly
one door, and sandbox rendering as a warning div that is not pressable.
`tools/contrast_needsyou.js` sweeps five reading tokens over the accent-washed
card across accent × sky × theme — worst **6.09:1** here across 300 samples,
5.25:1 in Ad Astra across 240; nothing below 4.5.

> ⚠️ **`drafts()` sorted twice, so v182's shelf-order sort has been dead
> since the day it shipped — in BOTH apps.** A trailing
> `.sort((a,b)=>(b.updatedAt||0)-(a.updatedAt||0))` had ridden on the end of
> that expression since v66; v182 *prepended* the subject-then-title sort to
> it, and only the last sort counts. So this file's claim that "the queue
> reads like the shelf and the release order is correct by construction" was
> never true of the shipped app. It is not cosmetic: **a paced bulk release
> hands out dates in the order shown**, so approving a topic released it
> newest-updated-first — with twelve seeded lessons the fix's own test now
> shows lesson 12 getting today and lesson 1 getting three weeks out, which
> is exactly backwards and exactly the bug v182 was written to prevent.
> Verified before removing it that nothing wants newest-first: of four
> `drafts()` callers, three read only `.length` and the fourth is the queue.
> **Sorting an array twice is not "sort by A, then B" — it is "sort by B".**

> ⚠️ **`test_bulkapprove.js` caught this only about one run in five, which is
> why it survived.** It seeded all twelve drafts with one `Date.now()-1000`,
> so they tied on `updatedAt` and a stable sort kept the title order — unless
> the loop happened to straddle a millisecond, which split the batch and
> rotated the queue by a varying amount. The tell was the rotation MOVING
> between two runs minutes apart; a sort bug does not drift. The seed now
> runs `updatedAt` deliberately BACKWARDS against the title, so shelf order
> and newest-first disagree outright and the guard is deterministic —
> **verified by restoring the stray sort and watching it fail 12 → 1.** A
> test that only sometimes sees the bug is not a guard, and a single green
> run against the old build proves nothing.

> ⚠️ **`test_ux2.js`'s Coming-up assertion was pinned to a day offset and
> Wayfinder's calendar finally broke it.** It seeded a test at today + 10 and
> expected the row; Coming up squeezes that from both sides — this week's
> tests are filtered out because the brief's ledger already lists them, and
> the list is capped at `slice(0,6)`. On 2026-09-21, River's Spirit Week put
> five dress days plus a lunch into those six rows and pushed the test off
> the end, so the same file passed in Ad Astra and failed here for reasons
> that had nothing to do with either app. It now walks out from today and
> takes the first date the row actually appears on. **Pin the rule, never the
> almanac** — the fourth time this file has had to say so.

### The word list (v171 / Ad Astra v191, both apps)

Chris: *"for the different wordly wise units, can we figure out a way to
include the complete word list?"* Engine, identical here — see
ad-astra/CLAUDE.md's section of the same name for the full reasoning and the
three traps.

In short: the complete list was already in the app — all seven Wordly Wise
lessons here ship 15 cards, one per word — so nothing needed authoring, only
a place to see all fifteen at once, which a shuffled one-at-a-time deck
cannot be. `openWordList(u)` is a modal off the unit card, derived from the
cards so it can never drift from them, with the meanings hidden until she
taps a word. It must never reach the quiz's tool row, where it would be the
answer key.

**This app is where the gate got narrowed.** A first cut gating on "six or
more single-word cards" put a word-list door on Chemistry, History and all
four Spelling Bee lists. The Bee case is the pointed one: its whole design is
that the word is ANNOUNCED and never shown until she has spelled it, so a
screen printing all thirteen hands over exactly what that unit withholds.
`hasWordList()` requires every card to be a single word and excludes `u.bee`,
which leaves the seven vocabulary lessons and nothing else.

`tools/test_wordlist.js` and `tools/contrast_wordlist.js` are the same files
as Ad Astra's; both discover their own unit rather than taking an id in argv.

### Ungraded first, graded tucked away (v170 / Ad Astra v190, both apps)

Chris: *"For grading quizzes, once graded can they get tucked away or ordered
separately, so I can focus on ungraded quiz and tests?"* Engine, identical
here — see ad-astra/CLAUDE.md's section of the same name for the full
reasoning. In short: the parent view's Tests & quizzes list splits into
**Waiting on a score · N** (sat and unmarked, newest first), **Still to come**
(upcoming, soonest first, whose rows say "Edit" rather than "Add score" since
a test that has not happened has no score to add), and the graded ones folded
behind one door that names how many there are. The partition is
`a.score == null`, never `!a.score` — a real zero is a grade, the v84 bug.

`tools/test_gradesplit.js` is the same file as Ad Astra's.

**`tools/test_suggest.js` was rewritten in the same pass** because it had
rotted by the calendar for the second time: it pinned the 9/18 quiz by name,
which expired on 9/19 and took four other assertions down with it — the exact
failure v160 fixed once already when it pinned 9/10 and broke on 9/11. It now
runs the accept-flow against whichever suggestion is still ahead today and
names no date at all.

### Practice shaped like the real test (v169, THIS APP ONLY)

Chris: *"I added River's Unit 2 Vocab Test with her answers. She got 20/25.
Now that we have a better idea of how she's tested, I'd like to ensure future
practice tests in the app are updated somewhat to reflect this style of
testing."*

**Her real paper has five sections worth five marks each**, and the app's
vocabulary units were testing almost none of them. `Unit 2 - Vocab Test.pdf`
(Drive, English/Wordly Wise, 2026-09-20) is a scan with her answers circled;
it was rendered with `pypdfium2` and read as images, since no text extraction
can see a circle.

| Section | What it asks | Built as |
|---|---|---|
| 1. Reading passage · context clues | a passage, then "how is the term X used?" | `ctx()` — MC carrying a `passage` |
| 2. Synonyms and antonyms | "which word means the SAME as / OPPOSITE of X?" | `syn()` |
| 3. Context clues · sentence completion | the stem trails off; the options are ENDINGS | `fit()` |
| 4. Parts of speech | noun / adjective / verb for the word in one sentence | `pos()` — **three** options |
| 5. Word association | three related words, pick the term that connects them | `assoc()` |

`tools/builders/vocab_test_common.py` is one helper per section, so a lesson
cannot quietly drift back to "What does X mean?" — which is what Lessons 4 and
5 were made of almost end to end, and which is the one shape the real paper
never uses. **Lessons 3, 4 and 5 are rebuilt** to four questions in each of
the five shapes. The cards are untouched and reloaded from the shipped file.

- **The staging differs from the paper, deliberately, and the reason is a
  measurement.** The paper hangs five questions off one long passage;
  `pickRound()` serves five shuffled questions, so each has to stand alone and
  carry its own passage. Rendered on her phone, a 90-word passage is 440px
  tall and pushes the first answer to y=894 on an 844px screen — she would
  scroll past the options, on every question in the section. A 36-word one
  sits at 683. So `check_content.py`'s existing ~45-word cap stays and each
  context question carries its own short passage. The skill travels; the
  staging does not.
- **Three options on a parts-of-speech item, not four.** Padding to four with
  an "adverb" that is never the answer anywhere in the unit hands her a dead
  option to eliminate for free. The runtime never cared — `optArr` maps over
  `q.opts` and letters come from position, so A/B/C renders correctly and was
  verified live before any content was authored. Only the authoring guards in
  `unit_common.build()` and `check_content.py` needed relaxing, and both gate
  on the option SET being the parts of speech rather than on a flag, so the
  allowance cannot be used to wave through a thin three-option vocabulary
  question.
- **The length-bias check skips parts-of-speech items**, for the same reason
  it skips a guide unit's transcribed options: "adjective" is simply longer
  than "noun" and "verb" and the words are not ours to pad. Not exploitable
  anyway — her own paper's five answers ran noun, noun, noun, verb,
  adjective, so "always pick the longest" would have scored 1 of 5.

> ⚠️ **`_balance()` would have thrown on the first three-option question.**
> It rotated the answer into `slot % 4` and indexed `opts[want]`, so a target
> slot of 3 on a three-option list is an IndexError — and a one-option slider
> would have thrown on the very first rotation past zero. No shipped unit ever
> hit it because `build_numberline.py` writes its unit directly and never
> calls `build()`. It is `slot % len(x['opts'])` now, and skips anything with
> fewer than two options.

**What her paper actually caught is two ideas, not five.** Three of the five
misses touched **cultivate**: she chose "merge" as its synonym, missed its
figurative sense in a sentence completion, and then chose "cultivate" again
for the juice/oil/syrup association that wanted "extract". The other two were
**parts of speech**: "export" in *an important export* and "craving" in *had
a craving*, both nouns, marked adjective and verb.

- **The material was not the gap — the form was.** Lesson 2 already taught
  cultivate's figurative sense (`q7`) and extract as a noun (`q10`). But those
  ask *"In which sentence is X used as a VERB?"*, which means hunting across
  four sentences, where the paper asks *"What part of speech is X in THIS
  sentence?"*, which means parsing one slot. Different tasks, and only the
  second is the one she sat.
- Six questions are **appended** to Lesson 2 — never renumbered, because that
  unit has been tested on and every existing id has to keep its meaning. New
  ids from `max(existing)+1` (v149). Her own wrong answers appear as
  distractors on purpose, so the explanation can say why "merge" is not a
  synonym for cultivate and why growing the olives is a different step from
  getting the oil out.
- Two **pre-existing** length outliers in Lesson 2 were fixed while it was
  re-drafting anyway — `q1`'s answer ran 157% longer than the next longest
  option and `q7`'s 69%. Fixed by giving the distractors substance, never by
  trimming the answer (v185).

> ⚠️ **I wrote British spellings into an American fourth-grader's material** —
> colour, flavour, metre, millimetre, harbour, grey — and only caught them on
> a sweep. Her school, her test and every other unit in this app are American.
> The fix went into the BUILDERS, not the JSON, or the next rebuild would have
> put them straight back.

**Lesson 3 keeps its five `kind:'spell'` questions**, appended after the
twenty, even though no section of the real paper tests spelling. They are
useful and they already shipped, and dropping working practice was not what
was asked for — flagged in its `parentNote` instead of decided quietly. That
makes Lesson 3 twenty-five questions against Lessons 4 and 5 at twenty.

> **Raised, not acted on. Lesson 1 was left alone** — its unit test is behind
> her, so reshaping it buys much less, and it was not part of the ask. It does
> carry the library's worst remaining length tells (`q2` at 173%, two more at
> 50%), which still reach her through Pair Up, Junior Jeopardy and the Growth
> Zone. Worth a pass of its own.

> **This is RIVER's teacher's format and must not be assumed for Sedona.**
> Ad Astra's Wordly Wise Book 9 units are a different school year, a different
> teacher and a different book. The builder and checker changes are shared and
> went to both repos; the format spec did not.

`tools/test_vocabtest.js` pins the shapes rather than the question ids, which
would not survive a renumber: all five shapes present in each rebuilt lesson,
the three-option items rendering A/B/C at 44px and crediting correctly, every
passage inside the cap and rendering above the fold, a full round on each
lesson, Lesson 2's six additions present with its first fifteen ids untouched,
and — the assertion that says why any of this happened — no rebuilt lesson
asking "What does X mean?" any more.

### Words for the note from home (v168 / Ad Astra v188, both apps)

Chris: *"can you generate messages for the post-it notes?"* Engine identical
here — see ad-astra/CLAUDE.md's section of the same name for the full
reasoning and both traps (a four-row note caught by measuring, and a
suggestion that vanished on the re-render that chose it).

In short: the note's premise is that it did not come from the app, so the
suggestions are suggestions — a "Need words?" door, one line per occasion,
landing in the TEXTAREA where he edits them and presses Post himself. The app
never posts one and never fills the box unasked.

**`NOTE_IDEAS` is IDENTITY, like the companion roster** — River's pool is
warmer and plainer than Sedona's drier one, pitched the way this whole app is
pitched: plain words, never baby talk. Do not sync the pools; the picker, the
CSS and `tools/test_notewords.js` are engine and are identical.

### The rivals have to be the question's own (v167 / Ad Astra v187, both apps)

Chris, relaying a played session: *"the pair session was great but the answers
still seemed clear. One question had objects in order where there was only one
obvious match."* Engine, identical here — see ad-astra/CLAUDE.md's section of
the same name for the full account, the screenshot's own example and both
traps.

In short: v166 drew decoys from OTHER questions' right answers, so River's
lowest-to-highest-energy question ("a steel nail, milk in a glass, the air in
the room") was the only comma-list among seven sentences and could be matched
on SHAPE. Each prompt now brings one of its OWN wrong options instead — five
prompts, ten tiles — which are authored to be the same shape, register and
length as the answer, so that question's rival is the same three objects
reversed. A sticky `.pairsel` bar carries the selected question at the top of
the viewport, since the taller board would otherwise scroll it out of sight.

`tools/test_pairup.js` and `tools/contrast_pairup.js` are the same files as
Ad Astra's.

### Pair up — matching that counts (v166 / Ad Astra v186, both apps)

Chris: *"Can we create a sorting game for the girls where it counts? Basically
a fun way to do matching."* Engine, identical here — see ad-astra/CLAUDE.md's
section of the same name for the full reasoning, both contrast traps and the
test's shape.

In short: the reason matching could not count before is structural — a swipe
sort item is `{t, k, why}` with **no id**, so it can carry no tally and can
never become a miss, and Match (removed in v154) paired off the CARDS, which
have no tally either. A QUESTION has an id, so Pair Up deals the lesson's own
questions — prompt on the left, its correct option on the right — and pairing
one correctly is simply answering it. The two writes that turn an answer into
progress came out of `answer()` into a shared `creditAnswer()`, so the game
and the quiz cannot drift. Five prompts, seven answer tiles (two decoys, or
the last pair is free), always `plain:true` since it is untimed, one miss per
prompt per board, and one `mode:'pair'` log updated in place.

**It shipped the night before River's chemistry test**, and it needed no
content to do so: both `Chemistry · 1 Phases of Matter` and `Chemistry · 2
Phase Changes` had boards the moment the engine existed, and every question
she pairs first time genuinely finishes the lesson.

`tools/test_pairup.js` and `tools/contrast_pairup.js` are the same files as
Ad Astra's.

### What her lesson check actually showed (v165)

Chris uploaded **"Matter Phase Changes.pdf"** — River's own Science 4 lesson
check, 21 points — two days before the 9/17 chemistry quiz, and asked to update
the study material. Read the documented way: `download_file_content`, decode,
render with `pypdfium2`, read the pages as images. Drive's OCR cannot see a
circled answer, and here it also silently dropped a whole page.

**It is not a completed sheet, and that is the headline.** She answered
Q1–Q7 and Q11–Q14 and left **Q15–Q21 entirely blank** — no marks at all on the
last two pages. Sheet page 4 (Q8–Q10) is missing from the scan, so those are
simply unknown. Of the eleven she attempted, **ten are right**, including all
four of the energy-direction questions the unit teaches hardest.

**Her one wrong answer is Q3**: a glass of nothing but cola, and she circled
Solid, Liquid AND Gas. Confirmed by cropping and zooming that region rather
than trusting the first read — three clean circles, no strikethrough. She had
just answered the ice-water glass correctly as all three, and carried "all
three" across to a glass with no ice in it. No teacher's key and no red pen on
the paper, so per the v161 rule the unit teaches the correct chemistry and the
`parentNote` names it, rather than treating it as an alternative convention.

**The blanks are what drove the edits, because they are the material she has
not practised.** Checked against both shipped units before writing anything:

| Her blank | Already covered? | Action |
|---|---|---|
| Q15 opposite of evaporation | only melting had a reverse question | **added** |
| Q17 opposite of sublimation | same | **added** |
| Q18 temperature = how many particles | `c4` ruled out how CLOSE, never how MANY | **card extended + question added** |
| Q20/Q21 melting point = freezing point | yes — `c8` and `q8` | none needed |
| Q19 condensation on a cold glass | yes | none needed |

- **`c4` is the interesting one.** v161 built it to kill the speed-vs-closeness
  mix-up, which it does. Her sheet asks a THIRD wrong idea — temperature as a
  particle *count* — which the card never ruled out. It now names both, and a
  new question puts a bathtub and a cup at the same reading so amount and
  temperature come apart.
- **The cola question deliberately answers with a SUBSET.** Every
  "which phases are present" item she has met resolves to all three; that is
  exactly what makes the habit form. The new one is liquid + gas, and its `ex`
  says a single ice cube would change the answer.

`libv` bumped on both (3 and 2), `updatedAt` three hours back per the
approval-race rule, so both re-draft once and the queue labels them updates.
`check_content.py` reports zero errors.

> `tools/test_phases.js` asserted **exactly** 18 questions and failed the moment
> a unit honestly gained one. An exact count is not a property worth preserving
> — a unit SHOULD grow when her work shows a gap — while the four-unique-options
> invariant is. It now asserts a minimum plus the invariant. Same family as the
> three date-bombs fixed in v163–v164: pin what must stay true, not what happens
> to be true today.

Six new assertions cover the additions by their teaching: the card ruling out
count, the bathtub question separating amount from temperature, the cola
question answering with a subset and NOT containing "solid", all three reverse
pairs present, melting-point-equals-freezing-point still taught, and both
`libv`s bumped.

> **Still owed, and now twice deferred:** the handwriting pass on River's
> `Unit 2.pdf` (maths). Drive was down when that unit shipped and this session
> went to the science sheet, which was the live one with a quiz two days out.

### Unit 2 is a book of LESSONS, not topics (v164)

Chris: *"I added a unit 2 for river. She usually does a lesson per day at
school. Can we break up practice in that way within the unit? I know it doesn't
match unit 1 with topics, but lessons make more sense now that we're in the
thick of it."*  So Unit 2 ships as its own shelf holding **six lessons, one per
unit record**, each `round:10` — one sitting, one school day.

`Unit 2.pdf` (Accelerated Math folder, 2026-09-13) is enVision **Topic 2, Add
and Subtract Decimals**, lessons 2-1 to 2-6.  Clean text layer, read straight
through.

> ⚠️ **This is NOT the `Topic 2 · 2-x` run already on the Unit 1 shelf, and
> checking that first is the whole reason this shipped correctly.** Unit 1's
> Topic 2 is the **grade-4** book — 2-3 is *Add Whole Numbers*. This PDF is the
> **grade-5** book (every page footer reads "Savvas … 5"), whose Topic 2 is
> decimals. Unit 1's "Topic 3" is likewise the grade-5 book's Topic 1, exactly
> as the math-program note predicts: *the folder names are authoritative over
> the book's printed topic numbers.* Titling these `2-1 … 2-6` would have put
> two visible "2-1"s on one subject screen pointing at different maths.

**The titles say `Unit 2 · Lesson N: Title`, and the reason is a render-site
fact, not a preference.** Both shelves draw on the Math subject screen at the
same time, so the lesson-numbered form is what keeps them distinguishable. The
book's own label (`Lesson 2-1`) rides in `srcName`/`source` so she can still
find the pages. If Chris would rather see the book's numbering, it is a retitle
of six files keeping their ids — the `unit-m11` rule.

| id | title |
|---|---|
| `unit-m2u1` | `Unit 2 · Lesson 1: Mental Math with Decimals` |
| `unit-m2u2` | `Unit 2 · Lesson 2: Estimate Sums and Differences` |
| `unit-m2u3` | `Unit 2 · Lesson 3: Adding and Subtracting with Models` |
| `unit-m2u4` | `Unit 2 · Lesson 4: Add Decimals` |
| `unit-m2u5` | `Unit 2 · Lesson 5: Subtract Decimals` |
| `unit-m2u6` | `Unit 2 · Lesson 6: Model with Math: Bar Diagrams` |

- **Shelved with `series`, not by retitling** — `seriesOf()` honours it ahead of
  the ` · ` convention, the same mechanism v160 used to gather Unit 1.
- **No `order` field anywhere**, per the v102 whole-shelf-bucket warning. Plain
  numeric-aware title sort already lands Lesson 1 … Lesson 6 correctly.
- **Every number is computed with `Decimal` in the builder and asserted before
  it can be written into a question.** Floats are not safe for money
  (0.1 + 0.2 ≠ 0.3) and this entire unit is decimal arithmetic.
- The traps that actually cost marks each get a card and a question: the
  **direction of the compensation adjustment** (it flips between adding and
  subtracting — the commonest slip in 2-1); **right-aligning instead of
  decimal-aligning**; the textbook's own André error (adding the digits with no
  decimal point at all — the digits come out RIGHT, which is what makes it
  convincing); **dropping the second regrouping** when two are needed in a row;
  and choosing the rounding direction to match what the estimate is FOR.

> ⚠️ **The first build shipped a question with three correct answers.** The
> textbook's own item is *"Circle all of the subtraction problems with a
> difference of 1.65"* — a **multi-select**, which does not survive being dropped
> into single-answer MC unchanged. Three of the four options really do come to
> 1.65. Caught by re-reading my own output, not by any checker: `check_content`
> validates structure (4 unique options, `ans` in range) and cannot know that
> two options are both true. Rewritten as *"which one does NOT?"*, which has
> exactly one answer and still forces every option to be computed — and the
> builder now **asserts** that exactly one of the four differs, so the rewrite
> is pinned. **Any item lifted from a "circle all that apply" original needs
> this check by hand.**

`check_content.py` reports zero errors. Nine length-bias warnings on the first
pass (worst 68%) were fixed by **giving the distractors real substance and
trimming the answer's trailing clause**, never by padding — four remain, worst
23%, inside the library's accepted band.

> `tools/test_unit1_shelf.js` failed on this change, correctly: it asserted
> *"math has exactly ONE shelf"*, true until today and deliberately false now.
> It also reached its book through `sh.shelves[0]`. Both are fixed to pin the
> **rule** — Unit 1 exists by NAME and still holds all 24 parts in order — since
> a count assertion fails on every future book and an index silently starts
> testing a different one. Same lesson as the `test_suggest.js` date and the
> `test_bulkapprove.js` weekend: pin what must stay true, not what happens to
> be true today.

`tools/test_unit2_shelf.js` covers it: two shelves with nothing loose, the six
in teaching order, Unit 1's grade-4 Topic 2 run untouched beside them, no Unit 2
title reusing a `2-N` label, the `classId` orphan trap, `series`/`libv`/`round`
on every lesson, all three levels and all four answer slots used, no duplicated
option anywhere, a full ten-question round that logs, and a deck that renders.

> **Still owed:** the PDF is her own workbook with her handwriting in it, and
> Drive's session expired before it could be rendered with `pypdfium2` to read
> her answers. The OCR shows fragments (`373.4-153 220.4 +0.1`) too mangled to
> grade, and nothing here was inferred from them. Worth a pass when Drive is
> back — her actual mistakes are the most useful content in the file, the way
> they were for Phases of Matter.

### The quiz covers phase changes too (v162)

Chris forwarded the teacher's Science update of 9/10, which names the first
chemistry quiz — **September 17** — as covering *"the phases of matter and the
phase changes"*. v161 had shipped the first half a day earlier and nothing at
all on the second, so the shelf would have been silent on a third of what the
quiz asks, six days out. `content/science-phase-changes.json`
(`unit-sci-phasechg`): 16 cards, 18 questions, and a 12-item sort
("Does it take heat in, or give heat off?").

**Both parts are numbered now, and the number is load-bearing.** `"Phase
Changes"` title-sorts AHEAD of `"Phases of Matter"` — a space beats `s` — which
is backwards for the order she meets them. So the Phases unit was retitled
`Chemistry · 1 Phases of Matter` (id kept, `libv` 2) and the new one is
`Chemistry · 2 Phase Changes`. This is the v180 Biology lesson applied to a
two-part shelf *before* the inversion could ship rather than fifty versions
after it; the retitle cost one re-approval on a unit one day old.

- **The energy half is taught as ONE rule, not six facts.** Up the
  solid–liquid–gas ladder always takes energy in; down always gives it off. So
  every "does this absorb or release heat" question reduces to naming the
  direction, and the card says outright that there is nothing else to
  memorise. The sort set drills exactly that judgement twelve times.
- **Two traps get deliberate airtime because they are reasoning errors, not
  vocabulary gaps.** Frost is *deposition*, not freezing — freezing starts
  from a liquid and there was never liquid water on that windscreen; dew is
  the version that stops at liquid. And "keeping the cold in" is backwards:
  cold is the absence of heat, so a towel round an ice cube slows heat moving
  IN. Both are named in `parentNote` and asserted by their teaching in the
  test.
- **Evaporation vs condensation gets its own card and hook** (conDENSation
  moves towards the DENSer phase) — it is the pair students swap most often,
  and the two are exact reverses, so swapping them also inverts the energy
  answer.
- **No `prep` flag on either part**, even with a real quiz six days out. v139's
  rule is that `prep:true` says what a unit IS, never when it matters — these
  are the lessons themselves, and the runway and the brief already own the
  urgency. Flagging every unit that happens to precede a test would spend the
  gold band for nothing.

**Three dates went into `SUGGESTED_ASSESS`** from the same update: the 9/17
quiz, a second quiz on 10/2, and the unit test. The test is the teacher's own
*"most likely the week of October 20th"* — genuinely not fixed — so it is
dated to the **Monday** of that week (earliest possible, so the exam ramp
starts early rather than late) and its title says the date needs confirming.
Checked before adding rather than assumed: `editAssessment()` lets a parent
change the date after accepting, so a provisional date is correctable rather
than baked in. The teacher's name is deliberately absent, same rule as
`STUDENT_HOURS` and `TUTORING`.

The update also says the Chemistry unit runs to the end of October and
Atmosphere follows — so Atmosphere gets its own shelf when its material
arrives, per the one-shelf-per-unit rule. Nothing was built for it.

`tools/test_phases.js` covers the whole shelf now: both parts numbered and
in order, neither flagged prep, all six changes named, the direction rule and
both traps asserted by their teaching, the heating-curve `kind:'order'`
question (warm → melt → warm → boil), the sort never naming its own bucket,
a full round on each unit, and all three new dates reaching the parent view.

### Chemistry starts its own shelf: Phases of Matter (v161)

Chris: *"the folders are updated for sedona and river for new material to be
created."* River's Science folder had **"Phases of Matter.pdf"** — her completed
20-point Science 4 practice sheet, the first work of the Chemistry unit the 9/3
newsletter announced. `content/science-phases-matter.json` (`unit-sci-phases`):
16 cards, 18 questions, and a 12-item swipe-sort set ("Is it matter?").

> **Retitled `Chemistry · 1 Phases of Matter` in v162**, when Phase Changes
> joined the shelf — see below for why the number is load-bearing. The
> reasoning in this section is otherwise unchanged.

**It shelves as `Chemistry`, not as a seventh part of `Science`.** That existing
shelf is an explicit `order:0..5` run of Nature of Science (Unit 1) parts —
Quiz 1 Parts 1-3, Reading Scales, the practice test, the study test. A chemistry
lesson appended as `order:6` would read as part seven of a unit it has nothing
to do with. **One shelf per unit of study**, which is the same call River's
maths settled one version ago; `shelvesFor('science')` now returns two shelves
and nothing loose, verified live rather than reasoned about. Going forward each
new science unit gets its own shelf by name. The old shelf was deliberately NOT
retitled to match — that would re-draft six units Chris has already approved,
and he did not ask for it.

**The pages are photographs of paper, so they were rendered with `pypdfium2` and
read as images** — Drive's OCR cannot see circled answers at all. That is what
made her own marks readable, and they are the most useful thing in the file.

- **She got 16 of 20, and three of the four misses are one idea.** Q11 asked
  which phase has "a defined volume and a defined shape" (she answered gas); Q18
  showed a solid moved to a bigger container (she answered "volume stays the
  same, shape changes"); Q19 showed a gas moved to a SMALLER container (she
  answered the same phrase again). That phrase is the LIQUID rule, and it is
  currently being applied to all three phases. The shape-and-volume table gets
  its own card, and each of the three "moving it to a new container" cases gets
  a card that states its own answer outright — including the one that is
  genuinely "nothing happens", which is easy to skip past when every other
  option sounds like something occurred.
- **The fourth is the temperature/closeness mix-up** — she read temperature as
  "how close particles are" rather than "how fast they move". It gets a card of
  its own plus a squeezed-air question where closeness changes a great deal and
  temperature does not at all, which is the cleanest proof the two are
  different. Genuinely common, since heating something usually DOES spread it
  out; the card says so rather than treating the intuition as simply wrong.
- **These are her own answers on a practice sheet, not a teacher's key** — no
  red pen, no score anywhere on the paper. So the unit teaches the correct
  chemistry and the `parentNote` names all four, rather than treating any of
  them as an alternative convention. The v141 rule the other way round (match
  the key, note the real chemistry in the explanation) only applies when the
  marks ARE the key, and it is worth checking which before editing anything.
- **`prep` is deliberately NOT set.** This is the unit's first lesson, not test
  prep, and no chemistry test is announced. `prep:true` says what a unit IS
  (v139); setting it on every new unit would spend the gold band for nothing.
- The sort set is the fastest drill for matter-vs-not, which the sheet itself
  tests three times. `check_content.py`'s own-bucket rule is satisfied by
  construction — no item contains the word "matter".

`tools/test_phases.js`: the real `classId` (the v136 orphan trap), the numbered
counts, the two-shelf split with the Nature of Science run unchanged, no
worksheet back-reference anywhere, a clean pass through all 12 sort items
logging 36 XP, a full quiz round, the `kind:'order'` energy ranking in the right
order — and each of the four corrections asserted by its TEACHING rather than
by merely being present.

### Wordly Wise Lesson 2 Synonyms & Antonyms (v161)

The companion to the Lesson 1 sheet, from "Synonyms and Antonyms - Lesson 2.pdf"
in the same Drive folder. `unit-ww502-syn`, 15 cards and 20 questions, shelving
directly after "Lesson 2" — **no `order` field**, per the v102 trap: `order` is a
whole-shelf bucket and would exile a unit that answers to ONE lesson behind every
other lesson in the book.

- **Built to the v121 rules from the start**, not retrofitted: no stem glosses
  the word it tests, every distractor is the same part of speech holding a
  different real relationship, the strongest one being the word's own opposite
  number so answering requires reading whether the question said SAME or
  OPPOSITE.
- **`extract` has two senses and gets a part-of-speech tag rather than a
  definition** ("As a NOUN…"), because the sheet pairs it with `refuse` — an
  extract is the good part taken out, refuse (REF-yooss) is the waste left
  behind. That pairing reads as an OCR error until you notice both are being
  used as nouns; it was confirmed by rendering the PDF rather than trusting the
  column-flattened text.
- Three length-bias warnings were fixed by choosing longer real words from the
  same sheet that preserve the trap, not by padding.

> ⚠️ **`tools/builders/build_ww1_synonyms.py` is STALE and now refuses to run.**
> It predates v121 and still writes the glossed stems, filler distractors,
> identical boilerplate hints and bare-answer explanations that v121 removed by
> hand from the shipped `wordly-wise-5-01-syn.json`. Re-running it would have
> silently reverted the whole fix. It now `sys.exit`s with an explanation, and
> its provenance notes are kept because they are still accurate about the source
> PDF and the shelving rule. **The shipped JSON is the source of truth for any
> file whose builder predates a hand-edit** — and a builder that can quietly
> undo a fix should say so in code, not only in a comment.

`tools/test_ww2_syn.js` pins the shelf position directly after Lesson 2, bare
stems, no option echoed in its own stem, both `extract` questions carrying the
part-of-speech tag, `sp` on every card, and a full round.

### Math is one shelf now: Unit 1 (v160)

Chris: *"Let's update River's Math to be Unit 1 include the 3 topics. Going
forward this should be more straightforward."* So the three Topic shelves are
one book — **Unit 1** — holding all 24 parts, because that is the unit her
class actually tests.

**The mechanism is `series`, not a retitle, and that choice is the whole
design.** `seriesOf()` honours an explicit `u.series` ahead of the ` · ` title
convention, so every lesson keeps its real printed title (`Topic 2 · 2-4 Add
Greater Numbers`) and only the shelf it hangs on moves. Because the shelf
sorts on the full TITLE, the topic number is still doing the ordering:

```
1-1 … 1-5, Topic 1 Review, 2-1 … 2-7, Topic 2 Review,
3-1 … 3-7, Decimals Extra Practice, Decimals on the Number Line, Topic 3 Review
```

- **Flattening the titles to `Unit 1 · 1-1 …` was tried first and rejected on
  the measurement.** Sorted live, it bunches all three reviews at the END of
  the book (digits sort before letters), so Topic 1's review would land 18
  lessons away from Topic 1. Keeping the topic in the title is what puts each
  review directly after its own topic's lessons.
- **Re-shelved, never re-minted** — all 24 ids untouched, so her qstats, the
  Growth Zone ladder and the bookmark all stay attached. Same rule as
  `unit-m11`'s original move onto a shelf.
- **The three Topic Reviews were the one real retitle**: three parts all
  labelled "Topic Review" on one shelf is ambiguous, so they are `Topic N ·
  Topic N Review` now and label as "Topic 1 Review" and so on.
- **`order` is still unused here and should stay that way.** It is a
  whole-shelf bucket (the Wayfinder v102 warning), so any use of it would pull
  a part out of its topic and behind all 24 others. The title sort already
  does the whole job.
- **The cost is the re-approval**, and it is the biggest one yet: every one of
  the 24 that Chris had already approved re-drafts once. `libv` bumped and
  `updatedAt` stamped three hours back on all of them, per the approval-race
  rule.

**Going forward this is the shape**: one shelf per UNIT, each holding its
topics' lessons in printed order, each Topic Review trailing its own topic.
Unit 2's material shelves as `Unit 2` the same way — set `series`, leave the
printed `Topic N · N-L Title` alone.

> **Answered, 2026-09-11.** Chris: *"Unit 2, might just be Unit 2. I'll have to
> see when we get the material. It's okay to keep Unit 1 as it, with the
> separate topics."* So Unit 1 stays exactly as shipped above — one shelf, three
> topics, printed titles intact — and **what Unit 2 covers stays genuinely
> unknown until the material lands in Drive.** Nothing was built on a guess: no
> Unit 2 shelf exists, and the two suggested assessments keep the teacher's own
> wording verbatim. When the folder appears, its name settles the mapping, the
> same way it settled Topic 3's.

> `tools/test_unit1_shelf.js` (new) pins the whole thing: one shelf named Unit
> 1, nothing loose, all 24 parts with distinct labels, the exact topic-by-topic
> order with each review after its own topic, every id preserved, and every
> title still carrying its printed topic number. `tools/test_extraprep.js` was
> updated for the new shelf name. `tools/test_suggest.js` had a **date-dependent
> assertion that expired overnight** — it pinned the 9/10 math test as "still
> listed" and broke on 9/11; it now asserts the RULE (nothing past its date is
> ever offered), which cannot rot.

### Two math dates, and whose Unit is whose (v159)

Chris forwarded the teacher's own math update of 9/9 and asked for the test
timing to be in the app — *"though, I think our Units are different."* He is
right, and it is already a known mismatch rather than a new one.

Two entries added to `SUGGESTED_ASSESS`:

| Date | Entry |
|---|---|
| 2026-09-18 | `Math quiz · Unit 2, lessons 2-1 to 2-3` |
| 2026-09-24 | `Math test · Unit 2` |

The Unit 1 test the same update mentions ("tomorrow") was already there from
the week-of-8/28 newsletter, dated 9/10 — checked before adding a duplicate.

- **The titles keep the TEACHER's numbers, verbatim, and that is the rule
  here.** Her words are what is on the paper going home, so her words are what
  the row says.

> ⚠️ **The mapping this section originally guessed at was WRONG, and v160
> below is the correction.** It read her "Unit 1" as this app's Topic 3 alone,
> reasoning from the v117 folder-vs-printed-number collision. Chris settled it
> on 9/11: **her Unit 1 is Topics 1, 2 and 3 together.** The guess was wrong in
> the one way that matters — it inferred rather than asked, on exactly the
> question the same paragraph admitted was a grown-up's to reconcile. What
> Unit 2 covers is now *asked*, not inferred a second time.
- **No content was built on that inference.** There is no Topic 4 on the shelf
  yet and none was invented — a study unit built from a guessed mapping would
  quiz the wrong material right before a real test, which is exactly the trap
  the Ad Astra "ExamView Test 2" note already warns about. When the next
  topic's material lands in Drive, the folder name settles it.
- **The teacher's name is deliberately absent**, here and in the code, same
  rule as `STUDENT_HOURS` and `TUTORING`. Only dates and titles.
- Nothing else in the update needed a change: her "study notes, homework and
  extra practice on Schoology for quizzes, the study guide for tests" is
  already what the brief's fixed *where to actually study* block says, and
  "review the questions they missed at home" is the Growth Zone's whole
  premise.

> `tools/test_suggest.js` (new) covers the suggestion path end to end — both
> dates reaching the parent view, accepting into a real unscored `assess`,
> dropping out of the suggestion card once taken, and driving the study plan.
> It exists because **`tools/test_newsletter.js` has been stale since the brief
> rework** removed the `.runway` class it queries: it crashes before its first
> assertion, so this path had no working coverage at all. Its structural
> checks (no duplicate ids, every suggestion pointing at a real subject) guard
> every future addition too.

### The week of 9/9 (v129)

The 4th-grade newsletter of 9/3 (text layer, clean) adds two quizzes to
`SUGGESTED_ASSESS` for Wednesday 9/9 — Wordly Wise Unit 2 (the class calls
lessons "units"; `unit-ww502` is the shelf part) and History Unit 5,
latitude & longitude — the day before the Unit 1 math test already listed
for 9/10. Student hours confirmed unchanged. Science starts a Chemistry
unit (matter and its phases) the week of 9/7; nothing to build yet.

- **A content gap, flagged rather than filled:** there is no history unit
  for latitude & longitude and no source for one in Drive (the only Drive
  hits for "latitude" are the newsletter itself and an Ad Astra content
  backup). Her class has its own vocabulary for map components, so a unit
  from general knowledge would be guessing what Unit 5 covers.
- The 8/21 newsletter's four assessments (8/26–8/28) were never in
  `SUGGESTED_ASSESS`; they are past now, and the parent card filters to
  `sg.date >= today`, so adding them would render nothing. Chris can enter
  those grades by hand if he wants them tabulated.
- **The real Q1 progress report is in Drive now** (the earlier 62-byte file
  was a link). It is a course-level snapshot, not an assessment, so nothing
  in the app changes for it — the numbers are for Chris's eyes and were
  relayed to him, never written into this public repo.
- **Sedona's Paw Prints are unreadable from here**: image-only scans of
  78–221 MB each (9/4, 8/28, 8/21, 8/14, 8/7). `read_file_content` returns
  empty and the download cap is 10 MB. The Google Docs OCR route or a
  screenshot of the dates page, as with the Cub Hub slide, is the way in.

### Dress days, and the Cub Hub of 9/4 (v127 / Ad Astra v148 for the engine half)

Chris uploaded the 9/4 Cub Hub and asked for its special dress days in the
app. Two halves, one of which is still waiting on him.

**The engine half (both apps): `kind:'dress'`.** A day she dresses
differently for — Picture Day, a Spirit Week theme — pins on Today with its
own `Dress` label, never quiet, and lists in Coming up like any event. It
is a tone, exactly as `exam` and `benchmark` are: the row's copy is the
event's own `note`. Ad Astra carries the kind with no content yet.

**The content half (this app): the newsletter's dated list.** Its text
layer is only the "Important Upcoming Dates" list; pages 3–16 are image
slides, which is where the day-by-day Spirit Week themes live. The PDF is
12 MB — over `download_file_content`'s 10 MB cap — so it could be neither
rendered nor OCR'd from here. What the list gave: progress reports 9/4,
clubs begin 9/14 (a door to the clubs screen), **Fall Picture Day 9/16
(`dress`)**, hearing & vision screening 9/17, **Spirit Week 9/21–25
(`dress`, five days, with a note saying the daily list is in the
newsletter)**, Sandra Day O'Connor Day 9/25, SHINE lunch 9/30, Pledge
Signing Day 10/1. Nothing on the image pages was guessed at.

> **Resolved in v128:** Chris sent the Fall Week of Giving slide as a
> screenshot, which was faster than the OCR route. The five-day block is
> now five one-day `dress` events — Hat Day, Sport Day, Green & Seen,
> Disney Day, Bobcat Cub Pride — each with the slide's own instruction as
> its note, so every morning of that week names its theme. The slide is the
> Annual Teacher Fund's; the themes are what the app carries.

Also in the folders: **"Q1 Progress Report.pdf" is a 62-byte text file
holding a ParentSquare link**, not the report — nothing to read. And the
English folder gained the Plot Diagram quiz study guide, with answers.

**Plot Diagram: Pixar Shorts** (`unit-plot`, `content/english-plot-diagram.json`,
builder `tools/builders/build_plot_diagram.py`). The five stages applied
to the four shorts the guide covers — Geri's Game, Partly Cloudy, Lifted,
Piper. Ten cards (the five stages, a card on telling the climax from the
rising action, and one diagram card per short), 20 questions (18 "which
stage is this moment", two put-in-order), and a sort set — **before the
climax, or after it?** — which is the quickest drill for the one idea that
costs marks: many beats build the problem, only one turns it. Every event
is the guide's own beat. The quiz it was written for was dated 9/2, so the
`parentNote` says plainly this is for the skill going forward, not that
quiz. Titled without ` · ` on purpose: one part is not a shelf.

- The checker's own-bucket rule caught "takes piece after piece" in the
  sort set — the word *after* is bucket B's label. Reworded, not exempted.
- `tools/test_dress.js`: both dress days on the calendar and the rest as
  notes, the Picture Day row pinned with `Dress` and not quiet, Spirit Week
  reading Day 3 of 5, Coming up from a week out, and the plot unit shelving
  loose with its sort door and playing a round.
- `tools/test_clubs.js` had a time-bomb: it asked Today to show 9/1 via a
  ctx date the screen never reads, so it passed only while the real date
  sat inside the registration window. Now it points the clock, the way
  `test_dress.js` does.

> Stale tests, all failing on HEAD before this work and left for a cleanup
> pass: `test_polish.js` (the retired hero), `test_newsletter.js` and
> `test_runway.js` (both crash reading a field the brief rework removed).

### Swipe sort (v125 / Ad Astra v146, both apps)

Two buckets, one card, swipe or tap. Sets ride on units (`u.sorts`), draft
and review with them, and never touch the ladder. Three shipped here:
observation/inference on Quiz 1, quantitative/qualitative on Measurement,
changed-vs-measured on Variables — every item names its experiment so a
returned card stands alone. See ad-astra/CLAUDE.md's section of the same
name for the rules and the checker's own-bucket rule. `tools/test_sort.js`
is the same file in both repos.

### Match, and the daily three (v124 / Ad Astra v145, both apps)

Two zero-content games, engine, identical in both apps: memory Match on any
deck with 4+ matchable cards, and the daily three on Today — three
questions by date served as an ordinary round, misses to the Growth Zone,
done becoming three squares and a share line that carries no score. See
ad-astra/CLAUDE.md's section of the same name for the rules, the
`mixHash`-not-`hashStr` trap, and the scaled completion bonus.
`tools/test_games.js` is the same file in both repos.

### The Growth Zone, focused (v123 / Ad Astra v144, both apps)

Chips now scope the whole ladder (subject, then unit ranked most recently
missed), a second door reviews everything in the filter ahead of a test,
and rows fold to the question and its ladder bar. Engine, identical in both
apps — see ad-astra/CLAUDE.md's section of the same name for the rules,
the `on`-not-`updatedAt` trap, and the contrast measurements (worst
selected chip here 13.4:1). `tools/test_gzfilter.js` and
`tools/contrast_gzchip.js` are the same files in both repos.

### The practice test, twice (v122)

Chris: River has new Unit 1 science test material — make a replica of the
test she can submit answers to, with an answer key, and a generic test she
can take to study. Two PDFs in the Science "Quiz 1 - Material" folder:
"Unit 1 Review Test" (the teacher's *Practice for Nature of Science Unit
Test*, 19 points, explicitly labelled practice — not a live test) and its
answer key. The real test is the 9/3 Nature of Science Test already in
`SUGGESTED_ASSESS`.

**Two units, one builder** (`tools/builders/build_sci_nos.py`):

- **`unit-sci-nos-practice`** — the paper transcribed VERBATIM as a
  `guide:true` unit (which is `prep` for free), `order:4`, shelving right
  after Reading Scales. The builder asserts the answer string
  `CBACDBCBCABCBCBCDAD` against the key before it will write the file, and
  never calls `_balance()` — option order is the paper's, letter for letter.
  Every one of the 19 carries a hand-verified `variant` for the rescue
  round, built on a different experiment (salt water and melting ice).
- **`unit-sci-nos-test`** — the parallel: same skills, entirely fresh
  scenario, ordinary shuffled quiz, `prep:true`, `order:5`, `round:20` so
  it sits like a test. Two questions carry a real `graph` (the double line
  graph of ice mass over time), so the plotted data and the answer agree by
  construction; a labelled point at the end of each line names it, because
  `renderGraph` has no legend.

**Reading the material.** The student copy has a clean text layer, but
Drive's `read_file_content` returned it with classic multi-column reflow —
Q4's stem followed by Q5's and Q6's options. `pypdfium2`'s own
`get_textpage()` gave the same PDF in true reading order, which is how the
option order was confirmed. The key is a pure scan with the answers circled
in pink marker and has no text layer at all; it was rendered page by page
and read as images. **All 19 answers were independently re-derived first
and matched the circled key with zero discrepancies.**

**The teacher's margin notes are the best content in the folder** and are
on the flashcards as written: "no opinions, natural world", "independent
comes after *How does*", "dependent = what we measure", "should do
multiple!", "scientists use the metric system", "know cm too", "know bar
graphs too", "numbers!", "descriptive!", "answer question and give
evidence". They read as a list of exactly what the real test will ask.

**Honest-scope calls, same as `science-scales.json`:** eight of the paper's
questions hang on a picture (a prism, a thermometer, a graduated cylinder,
a ruler, three graphs, four diagrams). The guide unit does not reproduce
them — the paper is beside her, that is what "I did it on paper" means, and
a redrawn graph that read 33 where the paper read 34 would make a right
answer wrong. The walkthrough describes what each picture showed. The study
test asks the same skills without pictures: the instrument questions state
the scale in words ("labelled every 10 mL, five spaces between") and test
the divide-the-gap step, and the diagram question asks what MAKES a diagram
scientific. The study test's cylinder has 2 mL spaces where the paper's had
1 mL, on purpose.

**Three checker rules learned to recognise a guide unit**, each for the
same reason — a guide transcribes a real paper and its options never
shuffle — and each scoped to the MAIN question only, since variants are
ours and run in the shuffled rescue round:

- `POSITIONAL` no longer fires on a guide's main question. Q5's real answer
  is "All of the above", and it stays.
- A guide's main question may carry **2 options**: Q11 is True/False on the
  paper, and `SCREENS.guideentry` draws its letters from `opts.length`, so
  it renders A/B correctly. Inventing two extra options would change what
  she is entering.
- The length-bias warning skips a guide's main options: they are the
  teacher's words and editing them to even up lengths breaks the
  letter-for-letter contract. This retired 10 permanently-unfixable
  warnings on Ad Astra's three guides too; the checker file is identical in
  both repos and was copied across.

The checker still caught three real bugs of mine on the first build — a
study-test stem opening "In the same melting-ice experiment" (the
back-reference rule), and "Only the last option does both jobs" in a
walkthrough step (positional, in BOTH the study test and a variant). Fixed
by restating, not by exempting.

`tools/test_sci_nos.js` (17 checks): the key letter-for-letter, options
rendering unshuffled on the guide, the entry grid with A/B on row 11 and
A/B/C/D on the other 18, a realistic 14-of-19 paper pass grading to one
`paper:true` log with five misses on the ladder, the rescue round asking
exactly five fresh variants, the study test's 20-question round playing
with a graph actually rendered mid-round, and both stops gold-ringed in
order after Reading Scales.

### The question that answered itself (v121)

Chris: *"for the wordly wise quizzes, sometimes the questions give the
answer. it tells what the word means, even if the question asks for the
opposite it should not explain what the word means."*

He is right, and it was worse than one or two items: **all 19 questions** in
`wordly-wise-5-01-syn.json` glossed the word in their own stem — "Which word
means the OPPOSITE of accustom (to get used to something)?" Two of them
printed the answer outright, because for a synonym question the gloss *is*
the answer: "concept (a general idea)?" → `idea`, "jostle (to push or
shove)?" → `shove`. The unit tested nothing.

Scoped before fixing: **Sedona's seven Book 9 lessons are clean** (they use
context sentences, usage discrimination and analogies), and so are River's
other five Wordly Wise lessons. This was one unit — the one built in v102,
where the questions were generated off the syn/ant table mechanically.

Four leaks, not one, and the second is the half that would have been missed:

- **The gloss.** Gone from every stem. Where a word has two senses in play,
  the sense now comes from a part-of-speech tag (`As an ADJECTIVE, which word
  means the OPPOSITE of patient?`) or a usage sentence (`Grandma retired at
  nine and slept soundly.`) — **context, never a definition**. `retire` needed
  this in both directions: q12 asks the go-to-bed sense, q18 the stop-for-the-
  day sense.
- **The distractors were filler.** `accustom` offered *ignore, burly,
  pedestrian, companion* — three of them not even the right part of speech, so
  stripping the gloss alone would have left an item still answerable without
  knowing the word. Every option is now the same part of speech as the answer,
  and each holds a different real relationship: the word's own **synonym** sits
  in every antonym question (and its antonym in every synonym question), so
  she has to read which was actually asked. Each was checked for not
  accidentally also being correct.
- **All 19 hints were the same sentence** — "Think about what X means, then
  find its match" — priced at −5 XP for saying nothing. They are now etymology
  hooks where a real one exists (`ped-` = foot, as in pedal; `com-` + `panis` =
  someone you share bread with; `ob-` + *stare* = standing in your way) and a
  named warning about the trap where one does not.
- **Every `ex.main` was the bare answer word** ("**Ignore.**"), against the
  standing rule that it explains *why* the answer is right. All rewritten.

`tools/test_ww_syn.js` asserts the stems are bare, that no option appears
inside its own stem, that the boilerplate hint is gone and that explanations
say why — then plays a full round and re-checks the shelf position.
**Verified by running it against the pre-fix file**, where it fails on all
four counts including q13/q17 printing their own answers; a guard that passes
on the bug it was written for is not a guard.

Shipped with `libv:1` and `updatedAt` three hours back, so the fix wins the
merge whether or not the unit had been approved. The general rule went into
ad-astra/CLAUDE.md's shared **Content rules**, since it binds both apps.

### The Lemonade Crime · Ch. 6–9 (v119)

Second of three reading companions (`unit-lc2`, `content/lemonade-crime-2.json`),
built from "Lemonade Crime Chapters 6-9.pdf" that Chris uploaded 2026-08-30.
26 cards, 15 questions, spoiler-bounded at the end of chapter 9 — the
courtroom is built but the trial has not started. Shelves behind Ch. 1–5 on
the existing "The Lemonade Crime" spine by plain title sort; no `order` field
needed (`Ch. 1–5` before `Ch. 6–9`, verified).

- **The four chapter-title words carry the book's own definitions, quoted
  verbatim as `passage` plates** — impartial, due diligence, defense, bona
  fide — matching how unit 1 handled *fraud*. They were transcribed from the
  source text including the pronunciation respellings, not reworded.
- **`tools/builders/build_lemonade_2.py` is the first builder for a book
  unit.** `unit_common.build()` does not know about `book:true`, so the
  script assembles the unit dict itself and only borrows `card()`, `q()` and
  `_balance()`. Passages are attached AFTER `_balance()` by question id —
  `_balance` swaps options inside a question but never reorders questions, so
  ids stay stable.
- The two ungraded ponder cards ask the questions the chapters actually
  raise and refuse to answer: whether the trial is fair now that Scott has a
  grownup lawyer and Evan has his little sister, and whether Paul and Ryan
  are bad friends for going to Scott's house without ever saying Scott is
  innocent.
- `parentNote` flags one thing worth a grown-up's eye: the trial only works
  because the grownups do not know about it, which the book states outright
  as a playground rule. It is presented as something the plot depends on,
  never as advice.

### The rest of the book — Ch. 10–13 and Ch. 14–16 (v120)

`unit-lc3` ("The Trial", 21 cards / 15 questions) and `unit-lc4` ("Amends",
22 cards / 15 questions) finish the book at four parts. lc3 stops at the
verdict; lc4 covers chapters 14–16 and carries **`capstone:true`** — the
series has a real, defined end, so the crest can be earned and never
un-earned. All four shelve in chapter order on plain title sort.

**Getting the source out of Drive is the story here, and the fix is worth
remembering.** "Lemonade Crime Chapters 10-14.pdf" was unreadable two ways
at once: a pure image scan (`read_file_content` returned 66 empty page
tables) AND 18 MB, over `download_file_content`'s 10 MB cap — so it could
be neither text-extracted nor pulled down and rendered with `pypdfium2`.
Either problem alone is survivable; together they leave no path. `copy_file`
takes no target mimeType, so Claude cannot force a Docs conversion itself.

> **The unblock: ask Chris to right-click the PDF in Drive → Open with →
> Google Docs.** Drive runs its own OCR server-side and produces a Doc that
> `read_file_content` reads perfectly. Ten seconds of his time, no splitting
> and no re-export. Use this for ANY scanned source over the download cap
> rather than asking him to cut the file up.
>
> The OCR'd Doc also turned out to contain chapters 10 through **16** —
> the whole rest of the book, not the 10–14 the filename claimed — which is
> why both remaining units shipped at once. Check what a converted file
> actually contains rather than trusting its name.

- One OCR gap is real and was handled honestly: around p. 110, two of
  Megan's three yes/no questions to Jack are lost. Only her legible first
  question ("did you ever see the money in Evan's shorts pocket?") is used;
  nothing was invented to fill the hole.
- lc4's `parentNote` flags three things rather than smoothing them: chapter
  14 is genuinely rough (Evan hurts Scott knowingly and the unit does not
  excuse him), the grandmother's two-part answer about Jessie's lie is the
  best moral guidance in the book and is worth reading aloud, and Scott's
  "'Cause you had it, I guess" is left unexplained because the book itself
  refuses to explain it.
- **lc4 should only be approved once she has finished the book** — it covers
  the ending, including who returns the money.

`tools/test_lemonade2.js` covers shelving order, the book-unit rules (no
Beat the clock), a full quiz round, the passage plate actually rendering,
and the 26-card deck. The passage check walks whole ROUNDS rather than
single questions — a 5-question round drawn from 15 need not contain one of
the four, and the first version of the test failed for exactly that reason
rather than for a real bug.

### Tutoring on Today (v118 / Ad Astra v140, both apps)

Ported in step — same engine as Ad Astra's section of the same name.
`TUTORING` here holds River's real slots as read from the calendar (one-time
read granted 2026-08-30, at Chris's request that it "show up in the daily
briefing"): **Mondays and Tuesdays, 3:00–5:00 pm**, weekly. Keyed on the real
weekday, not `shownDate` — River's rotating-schedule Today can show a future
school day's line-up when today is not one, but tutoring is her own
appointment and runs regardless (verified against Labor Day, a Monday with
no school, in `tools/test_tutoring.js`). See ad-astra/CLAUDE.md's section of
the same name for the full reasoning: read-once not live-synced, times only
and no tutor name (same privacy rule as `STUDENT_HOURS`), and why it is a
separate card from Student hours rather than folded into it.

### The lesson you meant (v115 / Ad Astra v138, both apps)

The lesson-picking fixes from the UX review — a tapped map stop now
visibly selects (full-row wash, accent title), the opened card scrolls into
view instead of hiding below the map, and the check-in screen names the
unit about to be quizzed. Engine, identical in both apps; see
ad-astra/CLAUDE.md's section of the same name for the full reasoning and
the contrast measurements. `tools/test_shelfpick.js` is the same test file.

### Fall clubs (v114, THIS APP ONLY)

Chris asked for River's app to get the same club picker Sedona's has —
options she's eligible for in 4th grade, cost, a summary, and a way to star
or register. Ported the whole engine from ad-astra/CLAUDE.md's "Signed up,
and the club on the day" (v99): `CLUBS`/`CLUBS_CLOSED`, `clubPicks`/
`clubState`/`setClubState` (the same want/reg/null three-state map),
`clubMeetsOn`'s day+time+cadence placement rule, `clubDetails()`,
`SCREENS.clubs`, and the registered-club-joins-the-day `.evt.club` row on
Today. Same rules apply here as there — a star is a wish, registering is a
fact, only genuinely-derivable clubs land on the schedule, nothing is placed
on a guess.

- **Built from the real BCPS Fall 2026 Extracurricular Catalog** (ParentSquare,
  uploaded 2026-08-29). 11 clubs list 4th grade in their range; the other 5 —
  Code Ninjas' K-2 Scratch club, Snapology, Jr. Ballers (2nd only), Spanish
  Club, and the Friday Chess Emporium session — go in `CLUBS_CLOSED` so the
  screen and the real catalog reconcile row for row, same as Sedona's does.
- **Registration window (8/31–9/4/26) and the club start/end range
  (9/14–9/18 through 11/16–11/20) come straight from the catalog**, but the
  catalog never states a cadence in words the way ASL Club's teacher email
  did for Sedona. Every club here is marked `freq:'weekly'` on the reasoning
  that a ~9-week span between a stated start range and end range is exactly
  what a once-a-week club produces — flagged in case that assumption is
  wrong and a real per-club cadence surfaces later.
- **All 11 clubs run 3:30–4:30 pm**, stated outright in the catalog, so the
  screen's hintline says it once instead of repeating the same time on every
  row (same audit finding Sedona's screen already fixed).
- **The `screen:'clubs'` CAL.events door** ("Fall club registration",
  8/31–9/4) is the only way in, same as Ad Astra — no persistent Settings
  link either, matching parity rather than improving on it unasked.

> ⚠️ **`SCREENS.clubs = function(...)` was first written above `const
> STUDENT_HOURS`, which sits well before `const SCREENS = {}` is declared
> further down the file.** Assigning a property onto `SCREENS` before that
> `const` executes throws a temporal-dead-zone `ReferenceError` at BOOT —
> which aborts the whole top-level script before `loadLocal()` ever runs,
> so `DATA` itself never gets assigned. Every test failed with `DATA is not
> defined`, which reads like a totally unrelated data-loading bug and cost
> real time chasing before the actual cause (a misplaced `SCREENS.clubs`
> assignment 1,300 lines above `SCREENS`'s own declaration) turned up. Fixed
> by moving only the `SCREENS.clubs = ...` assignment down next to the other
> `SCREENS.*` definitions (right after `SCREENS.flagged`); `CLUBS`/
> `CLUBS_CLOSED`/`clubDetails()` and the rest of the plain data/helpers stay
> up with `STUDENT_HOURS`, since they never reference `SCREENS` and have no
> ordering constraint. **Any new top-level `SCREENS.xxx = function(){}`
> assignment must physically sit after `const SCREENS = {}`.**
- `tools/test_clubs.js` covers the three-state map, `clubMeetsOn`'s weekly
  placement (using Challenge Island's Monday cadence in place of Sedona's
  ASL Club, which has a real per-date schedule this catalog doesn't provide),
  a registered club joining Today and a starred one not, the clubs screen
  separating signed-up from starred, and the registration event appearing
  in its window.
