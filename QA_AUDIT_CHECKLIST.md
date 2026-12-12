# Psychometric QA audit — persistent checklist

Started 2026-12-12 (Session 78). This file is the source of truth for what has and hasn't been audited, so work can
continue across sessions without silently skipping a bank. Update the status column whenever a batch lands.

## How to run

| Step | Command |
|---|---|
| Measure (any build) | `node tools/qa_audit.js index.html --json qa/after.json --md qa/after.md --flags qa/after_flags.json` |
| List flagged items for one exam (editor only, prints item text) | `node tools/qa_audit.js index.html --dump cysa --exam 15 --limit 80` |
| Key length-rank spread for an exam | `node tools/qa_audit.js academy_build.html --ranks cysa --exam 15` |
| Check that no rewrite moved a key | `node tools/qa_fix_review.js qa/baseline_index_2026-12-12.html academy_build.html cysa` |
| Apply option fixes to the build base | `python3 tools/inject_qa_fixes.py` then `python3 academy_src/build.py` |
| Randomization tests | `node tests/qa-randomization.test.js` |

Baseline snapshot: `qa/baseline_index_2026-12-12.html`, `qa/baseline.json`, `qa/baseline.md`, `qa/baseline_flags.json`.

## Editorial rules for option rewrites (banks/qa_fixes/<cert>_bNN.py)

- Options only. Stems, question IDs, key index and key meaning stay the same (the review tool checks the index).
- Target: across an exam, the key's length rank is spread evenly (about a quarter longest, a quarter shortest).
  Driving "longest" to zero creates a reverse cue, so the shortest-answer strategy is checked too.
- Each distractor must be wrong for a reason a candidate can defend; no padding words, no absurd options.
- When a stem lists candidate answers, the options keep matching that list.
- Natural orders are left alone; gauntlet trap tags stay valid because option order is unchanged.

## Phase status

| Phase | Item | Status |
|---|---|---|
| 1 | Baseline length/wording metrics for every cert, exam, revision group | Done (qa/baseline.*) |
| 2 | PBQ dropdown shuffling (config), evidence item shuffling, placeholder, persistence | Done, deployed 2026-12-12 |
| 3 | MC position randomization in every mode (quiz entry, missed review, daily, Academy, labs, terminal PBQs, recon, job sim) | Done, deployed 2026-12-12 |
| 4 | Giveaway heuristics (absolutes, echo, qualifiers, multi-action, tech detail) | Measured in qa_audit; remediated together with length batches |
| 5 | Distractor realism | Done per item inside each length batch |
| 6 | Validation script + tests | qa_audit.js; tests qa-randomization (26 checks, 10,000-run simulations) and qa-option-fixes (11 checks) |
| 8 | Report | Part 1 written: QA_AUDIT_REPORT.md (update after each cert batch) |

## Length/wording remediation batches

Status key: Done / Next / Queued. Figures are uniquely-longest key rate (chars), before → after.

### CySA+ practice exams (priority) — DONE 2026-12-12 (188 items, batches b01-b12)

| Exam | Before | After | Batch |
|---|---|---|---|
| #1 | 25.3% | 25.3% | within range, unchanged |
| #2 | 36.2% | 25.0% | b10 |
| #3 | 31.2% | 25.0% | b12 |
| #4 | 32.5% | 26.2% | b12 |
| #5 | 38.0% | 24.1% | b09 |
| #6 | 30.4% | 25.3% | b12 |
| #7 | 39.2% | 25.3% | b08 |
| #8 | 31.2% | 26.2% | b12 |
| #9 | 30.4% | 30.4% | within range, unchanged |
| #10 | 40.7% | 24.7% | b07 |
| #11 (standard) | 26.0% | 26.0% | within range, unchanged |
| #12 (standard) | 23.4% | 23.4% | within range, unchanged |
| #13 (standard) | 19.2% | 19.2% | within range, unchanged |
| #14 (advanced) | 50.8% | 23.1% | b01 |
| #15 (advanced) | 50.0% | 22.6% | b02 |
| #16 (validation) | 42.1% | 23.7% | b05 |
| #17 (validation) | 30.3% | 23.7% | b12 |
| #18 (validation) | 44.7% | 25.0% | b03 |
| #19 (gauntlet) | 36.0% | 24.0% | b11 |
| #20 (gauntlet) | 23.7% | 23.7% | within range, unchanged |
| #21 (toolkit) | 41.9% | 24.3% | b06 |
| #22 (toolkit) | 46.7% | 22.7% | b04 |

CySA+ items outside the practice exams: 108 items edited (b13-b15); key-longest rate 40.7% -> 31.2%; whole CySA+ bank 37.0% -> 27.1%. Remaining longest keys are small margins, mirror pairs or formal names (left as is). Second review of all exam rewrites done (b01-b12 corrections, b16 qualifier fix). Limits tightened in tests/qa-option-fixes.

### Other certs (whole bank)

| Cert | Items | Before | Status |
|---|---|---|---|
| A+ Core 2 | 209 | 79.9% | Next |
| Linux Fundamentals | 494 | 75.3% | Queued |
| A+ Core 1 | 161 | 62.7% | Queued |
| Network+ | 1227 | 49.3% | Queued |
| SecAI+ | 289 | 40.5% | Queued |
| Security+ | 1880 | 36.9% | Queued |
| Linux+ | 440 | 33.6% | Queued |
| Cloud+ | 441 | 29.7% | Within range; spot-check |
| SecurityX | 438 | 16.4% | Below range (key tends to be shortest, 26.3%); check reverse cue |
