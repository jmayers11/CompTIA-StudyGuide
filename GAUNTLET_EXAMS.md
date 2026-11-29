# Gauntlet Exams 19-20

The hardest CySA+ (CS0-004) practice exams in the app. They are meant to be taken last, after the Standard, Advanced and Validation exams.

## Format
- 81 multiple choice and 4 PBQs per exam. The domain split is 28/21/19/13, matching the official weights, with a per-objective quota.
- 162 new questions and 8 new PBQs (rev `2026-11-cs4h`). None appear in any other exam, quiz or the practice pool.
- 11 Select TWO items (6 on Exam 19, 5 on Exam 20).
- The PBQs need no terminal typing. Each exam has one per domain, covering Kerberoasting evidence, KEV/EPSS triage under a fix budget, domain-admin eviction order, breach-notice content, detection logic, scan validation, after-action fixes and board report structure.

## How they are harder
- Every wrong option is a mistake a working analyst could make: trusting CVSS over active exploitation, isolating before scoping, closing a "mitigated" finding, averaging severities, matching on a renamed binary's path.
- The deciding detail sits in a log line, metric or scope note, not in the stem's wording.
- Correct answers were shortened and distractors lengthened. The correct answer is the uniquely longest option in 8% of single-answer items, with a correct/distractor length ratio of 0.95. Answer positions are spread A-D.
- No stem is a near copy of an existing bank question (word overlap of 0.7 or more: 0).

## How they count
- Each exam is held back until you take it.
- They are left out of the readiness estimate, like the Advanced Analyst exams, because they are deliberately harder than the real exam. A low score here does not mean you'd fail the real exam.
- Scores are not official CompTIA scores and are not a validated pass prediction.

## Limits
- The questions were written and checked by the same author (Claude), using automated checks (`tests/gauntlet-exams.test.js`) and a manual review. They have not been reviewed independently or calibrated on real candidates, so some items may be harder or easier than intended, and an item could have a flaw. Use the explanation, and report anything that looks wrong.
