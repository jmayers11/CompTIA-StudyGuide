# Refinement pass: QA checklist (Phase 2 onward)

Phase 1 (UI, progression, dashboard) shipped on 2026-12-13. This checklist tracks the question-quality and system QA that follows, one certification at a time. Results are self-assessed reviews and automated checks; they do not prove every item is correct.

Rules for every step: back up first, keep question IDs (oid), exam membership, grading and all saved progress; no Professor Messer content, no copied book or practice-test content, no exam dumps; never show reserved exam questions or answers in reports.

## A. Question quality, by certification

For each cert: accuracy, ambiguity (exactly one defensible answer), plausible distractors, no length or position giveaways, explanation supports the key.

| Cert | Accuracy + ambiguity | Distractors | Length/position stats | Status |
|---|---|---|---|---|
| CySA+ | done (sessions 70-80) | done (d08-d22) | done | complete |
| Security+ | [ ] | [ ] | [ ] | next |
| Network+ | [ ] | [ ] | [ ] | queued |
| SecAI+ | [ ] | [ ] | [ ] | queued |
| Linux+ | [ ] | [ ] | [ ] | queued |
| Cloud+ | [ ] | [ ] | [ ] | queued |
| SecurityX | [ ] | [ ] | [ ] | queued |
| Linux Fundamentals | [ ] | [ ] | [ ] | queued |

Carry over: task #211 (length remediation for certs other than CySA+) belongs in the "Length/position stats" column.

## B. PBQ scoring
- [ ] Every PBQ type: full marks for a fully correct answer, zero for blank, partial credit proportional to correct parts.
- [ ] Partial credit flows into exam points, the evidence log (credit 0-1) and first-attempt XP the same way.
- [ ] Dropdown/option order randomized per attempt and restored for saved exams.

## C. Freshness and exposure
- [ ] Cold Run (Strict) never serves a question already seen in Exam Mode for that cert.
- [ ] Reserved practice-exam questions never appear in quizzes, flashcards, the daily challenge or the PBQ workout.
- [ ] "Never-seen accuracy" on Home matches the Readiness page for the same cert.

## D. Coverage against official objectives
- [ ] Each cert: every objective has bank questions; flag thin objectives (fewer than 3 items).
- [ ] Objective tags on PBQs and quiz items are valid for that cert's registry.

## E. App behaviour
- [ ] Navigation: every section reachable on every track (automated real-browser check: 44/44 on 2026-12-13).
- [ ] Settings and Data Management: every control works and persists.
- [ ] Backup, then restore into a clean profile: notes, progress, XP, XP ledger (cybersec_xpl_v1), badges, exam history and saved exams all return.
- [ ] Installed app (PWA) on desktop and phone: launches offline, icons and launch screen correct, updates appear after reload.
- [ ] Progression: XP caps and once-only awards hold across a day boundary and after restore.
