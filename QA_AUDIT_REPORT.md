# Psychometric QA audit — report, part 1 (2026-12-12)

The audit runs in batches. Remaining work is tracked in `QA_AUDIT_CHECKLIST.md`, and no bank is marked done until it has been edited and measured. This part covers:

- answer-order randomization across every mode (finished);
- the length-cue fix for all 22 CySA+ practice exams (finished);
- baseline measurements for every cert.

Only aggregate figures are reported for the reserved CySA+ exams: no question text, options or answers appear here.

## 1. Summary table

| Metric | Before | After | Expected baseline | Status |
|---|---|---|---|---|
| PBQ dropdowns: correct answer shown first | 39.3% of 585 (authored order) | 12,748 vs 12,836 expected by chance in 10,000 attempts (0.7% under) | ≈ 1/n | Fixed, tested |
| Evidence "pick items" PBQs: first item correct | 100% (18 PBQs) | 3,928 vs 4,000 by chance in 10,000 attempts | 40% | Fixed, tested |
| Job-simulator decisions: correct first | 96.3% (27) | shuffled per run (persisted) | ≈ 1/n | Fixed |
| Recon interpretation: correct first | 100% (4) | shuffled per run (persisted) | ≈ 1/n | Fixed |
| Academy checks / assessments: correct first | 24.3% / 24.0% (authored) | shuffled per view (stable during a visit) | ≈ 1/n | Fixed |
| Quiz option position (correct answer at index 0–3, 10,000 draws) | authored order in some entry points | 2,398 / 2,564 / 2,550 / 2,488 | 2,500 each | Fixed, tested |
| CySA+ practice exams: key is uniquely longest (range over 22 exams) | 19.2% – 50.8% | 19.2% – 30.4%¹ | ~24% | Done |
| CySA+ practice exams, pooled: "pick the longest" strategy | 37.5% | 28.0% | 24.3% | Done |
| CySA+ practice exams, pooled: "pick the shortest" strategy | — | 24.3% | 24.3% | No reverse cue |
| CySA+ whole bank: "pick the longest" (n = 2,885) | 39.8% | 33.9% (95% CI 32.1–35.6) | 24.3% | Partly done (quiz-only items queued) |
| CySA+ whole bank: "pick the most qualified" | 38.9% | 34.0% | 24.3% | Partly done |
| All certs: key is uniquely longest | 41.0% | 38.9% | ~25% | Queued per cert |
| Fisher-Yates shuffle, n = 2..6, 10,000 runs each | — | χ² below p = 0.001 critical value for all | uniform | Tested |
| Master bank mutated by shuffling | possible in one entry point | never (JSON identical after 500+ instantiations) | never | Tested |

¹ "Uniquely longest" can be slightly under the "pick the longest" figure, because ties and Select-TWO items are scored by simulation.

## 2. What was wrong

1. **Config-PBQ dropdowns were shown in authored order**, and authors tended to list the correct answer first (39% vs 25% by chance). This matches what you saw.
2. **Evidence PBQs in item mode were also shown in authored order**, and the first item was always correct.
3. **Several engines showed authored order**: job sims, recon, Academy, terminal-lab choice steps and the daily challenge. Two entry points used the biased `sort(() => Math.random() - 0.5)` instead of a proper shuffle.
4. **Some CySA+ exams had a length cue.** In the advanced, validation and toolkit exams, the correct answer was the longest option in 42–51% of questions; it is usually the most careful, fully qualified wording. A "pick the longest" strategy scored about 40% across the bank against 24% by chance.

## 3. What changed

**Randomization**

The patch is `tools/apply_qa_randomization.py` (idempotent) and touches the build base and `academy_src/engine.js`.

- **Config dropdowns** are shuffled independently per dropdown with an unbiased Fisher-Yates shuffle.
  - A dropdown that shares its option pool with others in the same PBQ uses one order for the whole PBQ, so the shared pool stays easy to scan.
  - Numeric, duration and priority/severity scales keep their natural order (67 of 585 dropdowns).
  - Grading is by value, so it doesn't depend on position.
- **Evidence items** are permuted, and the key is remapped by identity.
- **Order is saved with the attempt.** It is part of the attempt's question object and is stored with exam saves, so back/forward, refresh and resume show the same order. A new attempt gets a new order.
- **Placeholder** is now "Select an answer…" ("Select a zone…" for zones). It is never preselected and never counts as an answer.
- **Other choice screens** (daily challenge, Academy, lab and terminal choice steps, recon, job sim) use a stored display order. Each option keeps its authored index for grading, so scoring, partial credit, explanations and review are unchanged.

**Length cues (CySA+)**

- 188 questions in the 22 practice exams had their **options** edited in 12 batches (`banks/qa_fixes/cysa_b01..b12.py`).
- These are applied at load time by `tools/inject_qa_fixes.py`. Stems, keys (index and meaning), IDs, exam membership, domain mix and gauntlet trap tags are unchanged.
- **Method.** For each flagged item, either the key was tightened or one or two distractors were made as specific as the key. Weak "throwaway" distractors were replaced with plausible mistakes (for example a compensating control offered as a root-cause fix, or a correct action in the wrong order).
- **Target.** The key's length rank should be spread evenly across each exam, rather than never being the longest.
- **Course correction.** The first attempt on exam 14 overcorrected: the key was longest in only 9% of items, and "pick the shortest" scored 37%. The batch was rebalanced, and every exam was then checked with the rank histogram.
- **Difficulty.** No distractor was made easier. Gauntlet exam distractors only became more specific.

## 4. Tests and checks

**Added**

- `tests/qa-randomization.test.js` (26 checks), all run on the real app code:
  - 10,000-run simulations of the shuffle for n = 2 to 6;
  - dropdown and evidence-item positions over 10,000 instantiations;
  - "always pick the first dropdown option" vs chance;
  - grading by value and by identity, and partial credit;
  - placeholder and blank answers score zero;
  - save/resume keeps the order and the grading;
  - natural-order detection;
  - the master bank is never changed;
  - quiz shuffling.
- `tests/qa-option-fixes.test.js` (11 checks):
  - every fix keeps its key index, option count, distinct options and ID;
  - all 22 CySA+ exams stay under the limits: uniquely longest ≤ 33%, "longest" strategy ≤ 38%, "shortest" strategy ≤ 36%.
- `tools/qa_audit.js`: a reusable audit that reports per cert, per exam and per revision group, including length, words, technical detail, qualifiers, absolute words, stem echo and strategy simulations with 95% Wilson confidence intervals. It also has editor modes (`--dump`, `--ranks`, `--keys`).
- `tools/qa_fix_review.js`: compares every key before and after a batch. It caught one misplaced key during batch 1, which was fixed before release.

**Changed**

Three existing tests assumed authored evidence order; they now grade by item identity.

**Results**

All 59 test files pass. The build was deployed after both halves of the suite passed.

## 5. Data preservation

- Question IDs are unchanged, because the ID of every edited question is pinned.
- No storage keys were changed, and progress, XP, streaks, notes, flashcards and exam history are untouched.
- Saved in-progress exams still load: they carry their own question copies.
- No questions, PBQs or exams were removed, and objective weights are unchanged.
- No external dependencies were added, and the app still works offline.

**Backups**

- `index_backup_2026-12-12_1447_before-academy-build.html` (before randomization)
- `index_backup_2026-12-12_1508_before-academy-build.html` (before the CySA+ option fixes)
- `index_backup_2026-12-01_before-academy.pre-qarandom_2026-12-12.html`
- `academy_src/engine.pre-qarandom_2026-12-12.js`

## 6. What was and wasn't reviewed

- **Reviewed by me item by item:** the 188 CySA+ items I edited. For each, I read the stem and all options and checked that the key still holds and each distractor is wrong for a reason a candidate could defend. This was editorial review by an AI, not a review by a certified subject-matter expert.
- **Automated heuristics only:** every other item in every bank. The flags in `qa/after_flags.json` are leads, not findings.
- **Limits of the statistics:** they show whether surface cues predict the key. They do not show that a question is technically correct or that an exam is valid.

## 7. Remaining work (next batches, in order)

These are all listed in `QA_AUDIT_CHECKLIST.md`.

**Length-cue remediation by cert** (uniquely-longest rate now):

1. A+ Core 2: 79.9%
2. Linux Fundamentals: 75.3%
3. A+ Core 1: 62.7%
4. Network+: 49.3%
5. SecAI+: 40.5%
6. Security+: 36.9%
7. Linux+: 33.6%
8. CySA+ quiz-only items

**Checks**

- Cloud+ (29.7%): spot-check.
- SecurityX: check for a reverse cue (the key tends to be the shortest).

**Not yet audited this round**

- Near-duplicate questions, and leakage of PBQ answer pools between questions.
- The absolute-word, stem-echo and qualifier flags outside the CySA+ exams.

## 8. Files changed

**Core files**

| File | Change |
|---|---|
| `index.html` | deployed |
| `index_backup_2026-12-01_before-academy.html` | build base |
| `academy_src/engine.js` | Academy randomization |

**New**

| Location | Files |
|---|---|
| Fix data | `banks/qa_fixes/cysa_b01.py` … `cysa_b12.py` |
| Tools | `tools/apply_qa_randomization.py`, `tools/inject_qa_fixes.py`, `tools/qa_audit.js`, `tools/qa_fix_review.js` |
| Tests | `tests/qa-randomization.test.js`, `tests/qa-option-fixes.test.js` |
| Audit data | `qa/` (baseline and after) |
| Docs | `QA_AUDIT_CHECKLIST.md`, this report |

**Edited**

| Location | Files |
|---|---|
| Tests | `tests/app-integration.test.js`, `tests/cysa-pbq-v2.test.js`, `tests/standard-practice-exams.test.js` |
| Docs | `CHANGELOG.md`, `HANDOFF_LOG.md`, `TESTING.md` |
