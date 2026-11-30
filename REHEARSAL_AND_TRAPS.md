# Exam-day rehearsal, trap report and messy PBQs

## Exam-day rehearsal
Exam Mode → Quick start → **🗓 Exam-day rehearsal**.

- **Conditions:** the certification's full length and time limit (CySA+: up to 85 questions, 165 minutes). PBQs come first, as on the real exam. No feedback until the end, no pausing, and no abbreviation meanings.
- **Questions:** a fresh mixed exam (never-seen first) or any practice exam, including Gauntlet Exams 19-20.
- **PBQ strategy:** "in order" or "skip, flag and come back". The second adds a *Skip this PBQ and flag it for later* button that jumps to the first multiple-choice question, plus a reminder when you reach the last question.
- **Pace checks:** a message at 25%, 50% and 75% of the time compares questions answered with the even-pace target.
- **Pacing report:** time used, average per PBQ and per multiple-choice question, questions over 2.5 minutes (the five slowest are listed), blanks, flagged items right, pace-check results, and changed answers. An answer counts as changed when you leave a question and later come back and change it.
- A rehearsal is also recorded as a Cold Run (and as a practice exam attempt when you pick one), so readiness treats it like any other attempt.

## Which traps you fall for
Each wrong option in the 162 Gauntlet questions and the 120 newest practice questions (282 in total) has one tag:

| Letter | Trap | Typical wrong answer |
|---|---|---|
| S | Score over context | Fix the highest CVSS first, ignoring KEV, EPSS, exposure and asset value |
| A | Acting before verifying | Close, contain or conclude before scoping or validating |
| E | Losing evidence | Reboot, reimage or delete before preserving; break a legal hold |
| O | Overreacting | Shut everything down, block a whole provider, disable every account |
| T | Trusting the surface | Believe a file name, banner, "approved" label or one tool's verdict; treat "nothing seen" as safe |
| M | Misleading metrics | Use counts, averages or activity instead of outcomes |
| G | Skipping governance | Go around the owner, approval, audience or process |
| W | Right goal, wrong method | Use the wrong log source, control, query logic or framework |
| x | Knowledge slip | A plain factual error, not a judgement trap (counted separately) |

- Each time you answer a tagged question, every trap type among its wrong options counts as "offered"; picking one counts a hit. The rate is hits ÷ offered.
- It's recorded in Quizzes and in exams (at the end of the exam). Missed questions show the trap and a tip. Exam results and the Readiness tab show the rates once you've answered 10 tagged questions.
- **Limit:** the tags are this app's judgement of each wrong answer (written by the same author as the questions), not CompTIA's, and many wrong answers could fit more than one type.

## Messy PBQs
8 CySA+ PBQs (rev `2026-11-cs4m`, two per domain) with tabbed exhibits of 2-3 sources and deliberate noise: other hosts, routine traffic, approved changes and chat. They're in the practice pool, so they can appear in Cold Runs, rehearsals and the **🧱 Messy PBQs · 4** quick start (untimed, instant feedback). Grading is unchanged: evidence PBQs give credit for each right line and take it away for each wrong one; config PBQs give credit per cell.

## Tests
`tests/rehearsal-traps.test.js` (25 checks) covers the trap tags, the hit and exposure counting, the messy PBQ structure, rehearsal start conditions, pace checks, the skip strategy, the classification of changed answers and the tabbed exhibit helper.
