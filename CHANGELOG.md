# Changelog

## 2026-11-30: Quiz-only questions rewritten
- **All 869 older quiz-only ("supplemental") CySA+ questions reworked** so they can't be answered by test-taking tricks:
  - Before, the correct answer was the longest option in 93% of them. It's now the longest in 28%, close to chance, and almost never by a wide margin (0.9% are 3+ words longer than every wrong answer).
  - Long correct answers were tightened, and wrong answers were rewritten as plausible mistakes of similar length.
  - Premise-denying wrong answers such as "They're the same", "Nothing", "It has no effect" or "No risk" were replaced, here and in 31 exam questions.
- Question IDs and progress are unchanged. Items already in your review queue keep the wording they had when you missed them.
- `tests/distractor-quality.test.js` now also checks the quiz-only set (no throwaway answers, length cues within limits).

## 2026-11-30: Throwaway wrong answers rewritten
- **About 680 wrong answers in 357 CySA+ questions rewritten** as realistic analyst mistakes. Before, some could be ruled out with no CySA+ knowledge: "the desktop wallpaper", "a larger font", "the marketing intern", "guarantees no breaches", "delete the logs", "post it on social media", "pay the ransom".
  - Scope: every question that can appear in an exam (Practice Exams 1-20 and the exam pool), plus 9 quiz-only questions.
  - Question IDs and progress are unchanged; only wrong options changed. Trap tags were updated to match.
  - The correct answer is now the longest option in 5.7% of exam-eligible questions (correct/wrong length ratio 0.96).
- **New test** `tests/distractor-quality.test.js` fails if a throwaway wrong answer or a length giveaway comes back.
- **Known limit:** the 869 older quiz-only "supplemental" questions (off in exams by default) still often have the correct answer as the longest option. They're recall questions and weren't part of this pass.

## 2026-11-29: Exam-day rehearsal, trap report and messy PBQs
- **🗓 Exam-day rehearsal** (Exam Mode quick start). A full exam under real conditions: 165 minutes and up to 85 questions for CySA+, PBQs first, results only at the end, no pausing and no abbreviation help.
  - Use a fresh mixed exam or any practice exam, including the Gauntlet exams.
  - Choose a PBQ strategy: do them in order, or skip, flag and come back (adds a "Skip this PBQ" button and a reminder at the last question).
  - Pace checks at 25%, 50% and 75% of the time say whether you're on pace.
  - The pacing report shows time used, average time per PBQ and per multiple-choice question, questions over 2.5 minutes, blanks, how many flagged items you got right, and changed answers (wrong to right, right to wrong), with advice.
- **🪤 Which traps you fall for.** Every wrong answer in the Gauntlet exams and the newest 120 practice questions is tagged with a mistake type: score over context, acting before verifying, losing evidence, overreacting, trusting the surface, misleading metrics, skipping governance, or right goal with the wrong method.
  - Missed questions show the trap and a tip. Exam results and the Readiness tab show your trap rates. Saved in Backup/Restore.
  - The tags are the app's own judgement of each wrong answer, not CompTIA's.
- **🧱 Messy PBQs.** 8 new CySA+ PBQs (2 per domain) with long, cluttered, tabbed exhibits: proxy, DNS and EDR logs; sign-in, audit and mailbox logs; scan exports with asset inventory and advisories; containment rules with chat noise; custody records; a draft executive update; board metrics. They're in the practice pool and in the new **Messy PBQs · 4** quick start.

## 2026-11-29: Gauntlet Exams 19-20 (hardest CySA+ exams)
- **Two new full-length CySA+ exams built to be harder than anything else in the app.** 81 MC and 4 PBQs each, with the official domain split. 162 new questions and 8 new PBQs, none used anywhere else.
  - Every distractor is a plausible analyst mistake, such as trusting CVSS over KEV, acting before scoping, or closing a mitigated finding.
  - Stems hide the key detail in log lines, metrics or scope notes. 11 items are Select TWO.
  - Correct answers are the longest option in only 8% of items, so length gives nothing away.
- **Held back until you take them, and left out of readiness**, like the Advanced exams. Take them last. See `GAUNTLET_EXAMS.md`.

## 2026-11-29: Abbreviation meanings and 120 more application questions
- **Abbreviation meanings in questions.** The first time an abbreviation appears in a question, its options or its feedback, the meaning follows in parentheses, for example "SIEM (Security Information and Event Management)".
  - It works in Quizzes (including Adaptive), Exam Mode practice, Analyst Training, Investigations and the SOC Simulator.
  - Meanings come from the official acronym lists, plus about 20 common SOC terms such as KEV, CSPM, DGA and SNI.
  - Turn it on or off with the **(ab)** button next to the theme buttons.
  - **No answer giveaways.** It's off for questions that ask what an abbreviation means. It skips framework acronyms whose meaning lists the answer choices (STRIDE, CIA), and short answer options that are just an abbreviation. It's never used in the Acronyms or Recognition trainers.
  - It's also off during Cold Runs and fixed practice exams, so readiness is still measured exam-style.
- **120 new CySA+ application (scenario) questions** across all 15 objectives, in the practice pool only.
  - 27 drafts that were too close to the held-back Validation Exams were replaced with new scenarios, so the validation exams stay fresh.
  - Distractors were balanced: the correct answer is the longest option in 2% of items.

- **PBQ tagging.** All 152 CySA+ PBQs now carry a CS0-004 objective. 60 older PBQs had none, which kept them out of objective readiness and coverage. This also makes it possible to target PBQs by objective.
- **12 new PBQs** for the thinnest objectives: 2.1 scan planning, 2.4 control types and remediation, 2.3 context-based prioritization, 3.1 Kill Chain and Diamond Model, 4.1 reporting by audience and remediation inhibitors, 4.2 escalation order and metrics, and 1.5 automation decisions.
- **4 new Investigations** with more weight on vulnerability management and reporting: Patch Tuesday triage, lateral movement mapped to ATT&CK and the Kill Chain, the first 24 hours of a data breach, and a public cloud bucket found by CSPM. That makes 18 cases and 108 stages.
- **🧩 PBQ workout** in the Exam Mode quick start (also offered in 60-minute planner sessions): 5 untimed PBQs with instant feedback, aimed at your weakest or least-practised PBQ objectives. It never uses held-back exam PBQs.

## 2026-11-28: Phase 4 (post-acceptance follow-ups)
- **Live phone-width audit** of the new Phase 3 screens on the published app. Fixed a Coverage explorer dropdown overflow at 320-375 px.
- **Subresource Integrity** for the jszip and pdf.js CDN scripts, with a clear message if a library is blocked.
- **Applied practice for every objective bullet:** 22 new Analyst Training drills (including a new 🏗️ Architecture & Identity module) for the 43 bullets that had only multiple choice. The coverage matrix is now 133 Strong and 61 Adequate, and no bullet is MC-only.
- **SOC Simulator:** 3 new shifts (insider data loss at a law firm, e-commerce web attacks, an IT/OT manufacturing plant). That makes 6 shifts and 36 alerts.
- **Commands & Queries syntax pass** over 17 lessons and 60 questions: 2 fixes (a journalctl `--until` date, an `openssl x509 -enddate` example missing its input file).

## 2026-11-28: Phase 3 "Excellence, Validation and Exam Readiness"
- **P14 Security.**
  - Backups are validated before restore, with an undo copy kept.
  - Notes are sanitized on load, and note-ID escaping was fixed (an XSS bug).
  - Storage repair runs at startup; it fixed real startup crashes on wrong-shaped data.
  - Backups now include all user data.
- **P1 Accuracy.**
  - Automated cross-checks for Event IDs, Sysmon IDs, ports, CVSS and ATT&CK.
  - A 60-item manual sample.
  - Five fixes, including wrong Defender Event IDs in a note.
- **P4 Fidelity.** Advanced exams are excluded from readiness, and the app notes that PBQ counts are not published.
- **P2 Coverage.** A 194-bullet coverage matrix, a Coverage explorer and 48 gap-fill questions.
- **P3 AI in Security Operations (objective 1.6).** 24 MC, 8 PBQs, 4 drills, 2 investigations and 20 recognition items.
- **P4 Validation Exams 16-18.** 243 new MC and 12 PBQs, with a documented verification pass.
- **P5-P7.**
  - An evidence log and confidence ratings.
  - Adaptive practice.
  - Readiness split into certification readiness and analyst proficiency.
  - A Weakness Notebook.
- **P8 SOC Simulator.** 3 shifts and 18 alerts, with Tier 1, Tier 2 and a shift report.
- **P9 PBQ engine.** More tolerant command answers, keyboard and screen-reader drag-and-drop, and a grading sanity sweep.
- **P10 Query sandbox.** Simulated SPL, KQL and Wireshark filters, with 8 challenges.
- **P11 Accessibility.**
  - Overflow fixes at 320 px.
  - Light-theme contrast, labels, focus, reduced motion and landmarks.
- **P12 Study planner.** 5/15/30/60/custom sessions, a weekly summary, exam-weighted emphasis and no streak pressure.
- **P13 Docs and report export.** ARCHITECTURE, DATA_MODEL, SECURITY, TESTING, ACCESSIBILITY, METHODOLOGY and this changelog, plus a Markdown progress report.

## 2026-11-27 and earlier
CySA+ Phase 2 (rewritten pool, Analyst Training, Investigations, Recognition, Commands & Queries, Acronyms, Exams 11-15, objective readiness), three rounds of UI work, and the Security+ and Network+ work described in README.md.
