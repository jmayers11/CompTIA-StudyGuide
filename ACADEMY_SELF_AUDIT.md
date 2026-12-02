# CySA+ Academy self-audit (Phase 7)

Date: 2026-12-02. This is a self-assessment by the agents that built the Academy (Claude and Codex). It hasn't been independently reviewed.

## Against the spec targets

| Spec item | Target | Built | Status |
|---|---|---|---|
| Modules | 15-25 | 20 | Met |
| Lessons | 90-120 | 110 | Met |
| Slides | 1,200-1,800 | 1,204 | Met (low end) |
| Official objectives covered | All 15 / 194 subobjectives | 15 / 194 | Met |
| Exercises | 200+ | 112 checkpoints (each with a variant scenario), 5 ordering exercises, 550 assessment items, 105 interactive diagrams, 110 step demos | Met |
| Labs | 40-60 | 40 terminal labs | Met (minimum) |
| CLI exercises | 100+ | 77 command steps in labs, plus the command flashcard deck and command quizzes | Partly met: labs alone are below 100 |
| PBQs | 100+ | 168 CySA+ PBQs (existing bank) | Met |
| Capstones | 4-6 | 4 | Met (minimum) |
| Exams | 10 | More than 10 CySA+ practice exams, including Gauntlet sets | Met |
| Mastery states | 7 | 7 (Not started to Review required) | Met |
| Pathways | 4 | 4 | Met |
| Offline-first | Yes | Single file plus service worker, no new network dependencies | Met by design; see untested items |

## Quality checks done in Phase 7

- **Answer giveaways in Codex's Phase 4-6 content:** found and fixed.
  - Capstones: the correct option was the longest in 12 of 12 questions, at up to 2.06 times the length. Now 4 of 12, worst ratio 1.04.
  - SOC shift 7, Tier 2: worst ratio was 1.61, now 1.02.
  - New CySA+ labs 33-40: the correct option was the longest in 13 of 14, worst ratio 1.73, and always in position A or B. Now 5 of 14, worst ratio 1.10, positions spread 4/3/3/4.
  - Throwaway distractors replaced, for example "A public social media poll" and "Disable authentication logging".
- **New test file:** `tests/academy-phases-4-6.test.js`, 28 checks.
  - Coverage: Command Center modes and labs, SOC shift 7, pathways, v1-to-v2 migration and repair, all seven mastery states, capstones, portfolio labelling, and the length and position gates.
  - Verified to fail on the pre-fix build.
- **Full suite:** 45 test files pass.
- **Visual check at the narrow preview width (about 626 px):**
  - Rendered correctly: Academy home, lesson slides, the internship and capstone view, and the Command Center guided lab.
  - The "simulated training" labelling is clear.

## Known gaps (honest list)

1. **Older terminal labs (the original 32):** in 48 of 58 multiple-choice lab steps the correct answer is the longest option, and options aren't shuffled. These predate the Academy and weren't covered by the earlier distractor rewrite. This is the next quality task.
2. **Real-device testing:** not done on iPhone or iPad Safari. Codex couldn't open the file in a browser, and Claude's preview panel is a desktop renderer at narrow width, not iOS.
3. **True offline behaviour:** the service worker wasn't exercised in a real installed session; `sw.js` is unchanged and caches `index.html` network-first.
4. **CLI exercise count:** labs alone hold 77 command steps against the 100+ target. More command steps would close it.
5. **Lesson accuracy:** self-reviewed against primary sources while writing. A second-pass factual audit of all 110 lessons hasn't been done.
6. **Narration:** depends on the device's speech synthesis.

## Self-assessed rubric (1-5)

| Area | Score | Note |
|---|---|---|
| Objective coverage | 5 | All 194 subobjectives mapped to lessons |
| Lesson depth and structure | 4 | Full structure; slide count at the low end of the target |
| Question quality (Academy) | 4 | Length and position gates enforced; older labs still need work |
| Hands-on practice | 3 | 40 labs, 7 SOC shifts; CLI step count below target |
| Data safety and migration | 5 | Stable keys, tested migration and repair, included in backups |
| Mobile and offline verification | 2 | Narrow-width preview only; no real-device or offline test |
| Honesty of claims | 5 | Simulated labels on portfolio; practice scores labelled as estimates |
