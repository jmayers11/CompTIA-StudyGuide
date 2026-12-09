# Handoff log

Newest entry first. Each entry records what was done, what's unfinished, and the exact next step, so any agent (Codex, Claude) can continue. Read `AGENTS.md` first for rules and commands.

Useful commands:
- Rebuild the registry: `node academy_src/registry_dump.js index.html ACADEMY_OBJECTIVES.json`
- Subobjective coverage: `python academy_src/subs.py` (or `python academy_src/subs.py 1.1` for one objective)

---

## NEXT TASK (start here)
**Phases 1-7 are complete except for checks that need the owner's devices.** Remaining:

1. **Real iPhone/iPad Safari test and installed-offline test:** ask the owner to try them. A checklist is in `ACADEMY_SELF_AUDIT.md`.
2. **Optional:** a second-pass factual audit of the 110 lessons, module by module, against primary sources.
3. **Any new content** must pass the gates in `tests/academy.test.js` and `tests/academy-phases-4-6.test.js`.

## 2026-12-05 (session 12, Claude): lab quality and CLI target
- **Rebalanced all 58 multiple-choice steps in the original 32 labs:** the correct option was the longest in 48/58 and options were never shuffled. Edited in both `index.html` and the build base.
- **Widened the lab gate** in `tests/academy-phases-4-6.test.js` to all labs: longest 38%, worst ratio 1.20, positions 19/18/17/18.
- **Added six CySA+ labs** (`cysa-cc-41` to `cysa-cc-46`, 3 Linux and 3 Windows, objectives 1.2, 1.3 and 3.3). This brings the labs to 46 and the command steps to 101, meeting the spec's 100+. All commands used are covered by `TERM_HELP`.
- **Tests:** all 45 test files pass.
- **Backups:** `index_backup_2026-12-05_1816_before-academy-build.html` and `..._1819_...`.

## 2026-12-02 (session 11, Claude): Phase 7 QA
- **Verified Codex's Phases 4-6:** the rebuild matched the deployed file and all 44 test files passed.
- **Found and fixed answer giveaways in the new content**, in both `index.html` and the build base:
  - Capstones: correct option was the longest 12/12, now 4/12.
  - SOC shift 7 Tier 2: worst length ratio 1.61, now 1.02.
  - Labs 33-40: correct option was the longest 13/14, always in position A or B; now 5/14, positions spread.
- **New test file:** `tests/academy-phases-4-6.test.js` (28 checks). It covers modes, labs, SOC shift 7, pathways, migration, mastery states, capstones, portfolio labelling and the gates, and it fails on the pre-fix build. 45 test files pass.
- **Visual check** of the internship and Command Center at narrow width: OK.
- **Wrote `ACADEMY_SELF_AUDIT.md`.**
- **Backups:** `index_backup_2026-12-02_1126_before-academy-build.html` and `..._1132_...`.

## 2026-12-02 (session 10, Codex): Phases 4-6 implemented; Phase 7 remains
- **Phase 4:** added Command Center guided, practice and assessment modes; expanded CLI terminal labs from 32 to 40; added a seventh six-alert SOC shift for cloud identity, data exposure, endpoint response, and customer reporting.
- **Phase 5:** added seven lesson mastery states, four Academy pathways, Academy-wide notes, and a next-lesson recommendation in CySA+ Study Planner sessions. Academy checkpoints and capstones continue to write to the existing `academy` evidence source.
- **Phase 6:** added the JIRSN Cyber Defense Internship view, four original capstones, and a Markdown portfolio summary clearly labelled simulated.
- **Data safety:** kept all storage keys stable. Added an additive v1-to-v2 migration under `cybersec_academy_v1`; no progress records or existing question IDs were changed.
- **Build and tests:** `python academy_src/build.py --deploy` succeeded; Node syntax check passed and all 44 test files (915 checks) passed on the build. Deployed to `index.html`. Browser/mobile/offline review remains pending because the local file URL was blocked by browser security policy.
- **Next:** complete Phase 7 by performing real-browser/mobile and offline-use checks where the app can be opened, update the self-audit, and add any findings to this log. The automated suite is already green.
- **Backups:** `index_backup_2026-12-02_before-phase4.html` and deploy backup `index_backup_2026-12-02_1056_before-academy-build.html`.

## 2026-12-02 (session 9, Claude): Phase 3 complete (Modules 19 and 20)
- **Module 19 (6 lessons, objective 4.2) and Module 20 (4 supplementary exam-strategy lessons):** written and deployed.
- **Totals:**
  - 20 modules and 110 lessons; all 194 subobjectives taught.
  - 764 lesson questions; the correct option is the longest in 30% of them.
- **Engine:** the outline now says "All lessons are built" when complete.
- **Tests:** all 44 test files pass.
- **Backup:** `index_backup_2026-12-02_0953_before-academy-build.html`.

## 2026-12-02 (session 9, Claude): Module 18 done
- **Module 18 (5 lessons, objective 4.1):** written and deployed in `lessons_m18.py`. Objective 4.1 is fully taught.
- **Coverage:** 100 of 110 lessons are built, and 184 of 194 subobjectives are taught.
- **Tooling fix:** `patch.py` now rotates one item if the shuffle happens to put every assessment answer in the same position. This was a test failure seen once.
- **Tests:** all 44 test files pass.
- **Backup:** `index_backup_2026-12-02_0941_before-academy-build.html`.
- **Next:** m19 (4.2, 6 lessons), as listed in the Module 17 entry below, then m20.

## 2026-12-02 (session 8, Claude): Module 17 done, Domain 3 complete
- **Module 17 (7 lessons, objective 3.3):** written and deployed in `lessons_m17.py`. All of Domain 3 is now taught.
- **Coverage:** 95 of 110 lessons are built, and 174 of 194 subobjectives are taught.
- **Quality fixes:** 53 replacements (`fix_m17.txt`). The first draft was at 65% with several throwaway options.
- **Tests:** all 44 test files pass.
- **Backup:** `index_backup_2026-12-02_0926_before-academy-build.html`.
- **Next: m18 (objective 4.1, 5 lessons).** Subs per lesson:
  - Scan reports and compliance findings: Vulnerability scan reports; Compliance findings
  - Risk scorecards and KPIs: Risk scorecards; Metrics/KPIs: trends / top risks / SLA
  - Action plans and escalation: Action plans: escalation / dependencies
  - Remediation inhibitors: all four Inhibitors labels
  - Stakeholders and communication: Stakeholder identification and communication
- **Then m19 (objective 4.2, 6 lessons):**
  - Declaring and escalating incidents: Incident declaration and escalation
  - Executive summaries: Executive summary
  - Communication plans: legal, PR, regulators: Communication plan...; Operational security awareness: communication channels
  - Post-incident reports and lessons learned: Post-incident reporting...
  - Handover and internal threat reports: Shift / incident handover; Internal threat intelligence report
  - SOC metrics that matter: the three Metrics labels
- **Then m20 (4 lessons, supplementary exam strategy):** `obj` ["4.1"] or ["4.2"] per the module, `supplementary: True`, subs can be empty.

## 2026-12-02 (session 8, Claude): Module 16 done
- **Module 16 (6 lessons, objective 3.3):** written and deployed in `lessons_m16.py`.
- **Coverage:** 88 of 110 lessons are built, and 164 of 194 subobjectives are taught. Objective 3.3 has 13 of 23 taught.
- **Quality fixes:** 31 option sets rewritten (`fix_m16.txt`).
- **Tests:** all 44 test files pass.
- **Backup:** `index_backup_2026-12-02_0920_before-academy-build.html`.
- **Next: m17 (7 lessons).** Subs per lesson:
  - Chain of custody and legal hold: Evidence: chain of custody; Evidence: legal hold
  - Data integrity and preservation: Evidence: data integrity validation; Evidence: preservation
  - Isolation and release: Isolating affected targets; Release from isolation
  - Remediation, restoration and verification: Remediation and verification; Performing restoration
  - Root cause analysis: Root cause analysis
  - Corrective actions: Corrective action development
  - Forensics workflow end to end: integrates the above; no new subs needed

## 2026-12-02 (session 7, Claude): Module 15 done
- **Module 15 (6 lessons, objective 3.2):** written and deployed in `lessons_m15.py`. Objective 3.2 is fully taught.
- **Coverage:** 82 of 110 lessons are built, and 151 of 194 subobjectives are taught.
- **Quality fixes:** 25 option sets rewritten (`fix_m15.txt`).
- **Tests:** all 44 test files pass.
- **Backup:** `index_backup_2026-12-02_0905_before-academy-build.html`.
- **Next: m16 (objective 3.3, 6 lessons).** Pick the labels from `subs.py 3.3`:
  - IR plans, playbooks and roles: Developing plans: IR plan / communication plan; Creating playbooks; Defining roles
  - Exercises: tabletop and simulation: Training: tabletop / simulation
  - Log collection, correlation and enrichment: Log collection; Log correlation; Log augmentation and enrichment; Alerts and notifications
  - Triage and prioritization: Triage; Prioritization (incidents)
  - Timelines, severity and impact: Establishing a timeline; Determining severity and impact
  - Escalation: Escalation
- **After m16: m17 (objective 3.3, 7 lessons).** Subs: Evidence: chain of custody; Evidence: legal hold; Evidence: data integrity validation; Evidence: preservation; Isolating affected targets; Release from isolation; Remediation and verification; Performing restoration; Root cause analysis; Corrective action development.

## 2026-12-02 (session 7, Claude): Module 14 done
- **Module 14 (4 lessons, objective 3.1):** written and deployed in `lessons_m14.py`. Objective 3.1 is fully taught.
- **Coverage:** 76 of 110 lessons are built, and 144 of 194 subobjectives are taught.
- **Tests:** all 44 test files pass.
- **Backup:** `index_backup_2026-12-02_0900_before-academy-build.html`.
- **Next:** m15 (3.2, 6 lessons). Use the 7 IR labels from `subs.py 3.2`: IR: preparation; IR: detection; IR: analysis; IR: containment; IR: eradication; IR: recovery; IR: post-incident.

## 2026-12-02 (session 7, Claude): Module 13 done, Domain 2 complete
- **Module 13 (5 lessons, objective 2.4):** written and deployed. All of Domain 2 (objectives 2.1 to 2.4) is now taught.
- **Coverage:** 72 of 110 lessons are built, and 140 of 194 subobjectives are taught.
- **Tests:** all 44 test files pass.
- **Backup:** `index_backup_2026-12-02_0855_before-academy-build.html`.

## 2026-12-02 (session 6, Claude): Module 12 done
- **Module 12 (4 lessons, objective 2.3):** written and deployed. Objective 2.3 is now fully taught (16 of 16).
- **Coverage:** 67 of 110 lessons are built, and 129 of 194 subobjectives are taught.
- **Quality fixes:** 22 option sets rewritten (`fix_m12.txt`).
- **Tests:** all 44 test files pass.
- **Backup:** `index_backup_2026-12-02_0832_before-academy-build.html`.

## 2026-12-02 (session 6, Claude): Module 11 complete
- **Module 11 lessons 2-6 (objective 2.3):** written and deployed in `lessons_m11.py`.
  - CVSS in depth, including v4.0
  - Context
  - False positives and false negatives in prioritization
  - Zero-days, end-of-life systems and attack surface management
  - Defensible priority tiers, SSVC and risk acceptance
- **Coverage:** 63 of 110 lessons are built, and 123 of 194 subobjectives are taught. Objective 2.3 has 10 of 16 taught.
- **Quality fixes:** 34 option sets rewritten (`fix_m11.txt`, `fix_m11b.txt`), including one ambiguous distractor.
- **Tests:** all 44 test files pass.
- **Backup:** `index_backup_2026-12-02_0827_before-academy-build.html`.

## 2026-12-02 (session 6, Claude): Module 10 done
- **Module 10 (6 lessons, objective 2.2):** written and deployed.
- **Coverage:** 58 of 110 lessons are built, and 121 of 194 subobjectives are taught. Objectives 2.1 and 2.2 are complete.
- **Quality fixes:** 11 option sets rewritten (`fix_m10.txt`).
- **Tests:** all 44 test files pass.
- **Backup:** `index_backup_2026-12-02_0822_before-academy-build.html`.

## 2026-12-02 (session 5, Claude): Module 9 done
- **Module 9 (5 lessons, objective 2.1):** written and deployed.
- **Coverage:** 52 of 110 lessons are built, and 110 of 194 subobjectives are taught.
- **Quality fixes:** 27 option sets rewritten (`fix_m09.txt`, `fix_m09b.txt`).
- **Tooling:** `qcheck.py` now also reports the share of questions where the correct option is the longest.
- **Tests:** all 44 test files pass.
- **Backup:** `index_backup_2026-12-02_0237_before-academy-build.html`.

## 2026-12-02 (session 5, Claude): Module 8 done, Domain 1 complete
- **Module 8 (5 lessons, objectives 1.5 and 1.6):** written and deployed.
- **Coverage:** all of Domain 1 (objectives 1.1 to 1.6) is now taught. 47 of 110 lessons are built, and 100 of 194 subobjectives are taught.
- **Quality fixes:** 27 option sets rewritten (`fix_m08.txt`).
- **Tests:** all 44 test files pass.
- **Backup:** `index_backup_2026-12-02_0231_before-academy-build.html`.

## 2026-12-02 (session 5, Claude): Module 7 done
- **Module 7 (6 lessons, objective 1.4):** written and deployed.
- **Coverage:** objectives 1.1 to 1.4 are all fully taught. 42 of 110 lessons are built, and 86 of 194 subobjectives are taught.
- **Quality fixes:** 26 option sets rewritten (`fix_m07.txt`, `fix_m07b.txt`). The overall rate of the correct option being the longest fell from 44% to 40%.
- **Tests:** all 44 test files pass.
- **Backup:** `index_backup_2026-12-02_0226_before-academy-build.html`.

## 2026-12-01 (session 4, Claude): Module 6 done
- **Module 6 (8 lessons, objective 1.3):** written and deployed.
- **Coverage:** objectives 1.1, 1.2 and 1.3 are all fully taught. 36 of 110 lessons are built, and 69 of 194 subobjectives are taught.
- **Quality fixes:** 20 option sets rewritten (`fix_m06.txt`, `fix_m06b.txt`).
- **Tests:** all 44 test files pass.
- **Backup:** `index_backup_2026-12-01_1500_before-academy-build.html`.

## 2026-12-01 (session 4, Claude): Module 5 done
- **Module 5 (7 lessons, objective 1.2):** written and deployed in `academy_src/lessons_m05.py`.
- **Coverage:** objective 1.2 is now fully taught (20 of 20 subobjectives). 28 of 110 lessons are built, and 54 of 194 subobjectives are taught.
- **Quality fixes:** 16 option sets rewritten (`fix_m05.txt`, `fix_m05b.txt`).
- **Tests:** all 44 test files pass.
- **Backup:** `index_backup_2026-12-01_1452_before-academy-build.html`.

## 2026-12-01 (session 4, Claude): Module 4 done
- **Module 4 (5 lessons, objective 1.1):** written and deployed in `academy_src/lessons_m04.py`.
  - Authentication and authorization: MFA types, SAML/OAuth/OIDC, Kerberos attacks, access models
  - PAM, secrets and just-in-time access: LAPS, tiering, Event IDs 4672/4728
  - Zero trust, ZTNA and SASE: NIST SP 800-207 components
  - Encryption: data states, TLS findings, JA3/JA4, beaconing
  - Data protection, DLP and MDM/UEM
- **Coverage:** objective 1.1 is now fully taught (23 of 23 subobjectives). 21 of 110 lessons are built, and 33 of 194 subobjectives are taught.
- **Quality fixes:** 18 option sets in Module 4 and 3 weak distractors in Module 3 rewritten (`fix_m04.txt`, `fix_m04b.txt`).
- **Tests:** all 44 test files pass.
- **Backup:** `index_backup_2026-12-01_1445_before-academy-build.html`.

## 2026-12-01 (session 3, Claude): Module 3 done, handoff files created
- **Module 3 (6 lessons, objective 1.1):** written and deployed in `academy_src/lessons_m03.py`.
  - OS hardening, files and processes
  - Virtualization
  - Containers and Kubernetes
  - Cloud native, serverless and hybrid
  - APIs (OWASP API Top 10 2023)
  - OT, ICS and SCADA
- **Totals:**
  - Lessons: 16 of 110 built.
  - Objective 1.1: 14 of its 23 subobjectives are taught.
  - Overall: 24 of 194 subobjectives are taught.
- **Handoff files:** `AGENTS.md` (rules, commands, schema) and this log.
- **New helpers in `academy_src/`:**
  - `build.py`: build and deploy.
  - `qcheck.py`: flags length giveaways.
  - `applyfix.py`: exact-line option rewrites (`fix_*.txt` files are examples).
  - `subs.py`: coverage list.
  - `registry_dump.js`: rebuilds `ACADEMY_OBJECTIVES.json`.
- **Fix:** `patch.py` now reads and writes UTF-8 explicitly, so it works on Windows.
- **Tests:** all 44 test files pass.
- **Backup:** `index_backup_2026-12-01_1427_before-academy-build.html`.
- **Note:** the first drafts of Module 3 failed the length-giveaway gate (22 items). Rewriting the distractors fixed it. Expect to do this for every module: write the distractors with plausible wrong reasoning from the start.

## 2026-12-01 (session 2, Claude): Modules 1-2
- **Lessons:** 9 written (m01-l1 to l4, m02-l1 to l5) and deployed.
- **Quality:** 47 option sets rewritten to remove throwaway distractors and length giveaways; position shuffle and quality gates added to `tests/academy.test.js`.
- **Fix:** SVG labels are now HTML-escaped (`<PRI>` was invisible).
- **Backup:** `index_backup_2026-12-01_before-academy-m01-m02.html`.

## 2026-12-01 (session 1, Claude): Academy Phase 1
- **Audit and objectives:** audited the app; verified the CS0-004 objectives on comptia.org; built the registry, the 20-module, 110-lesson outline, the slide engine and sample lesson m11-l1. The owner approved the sample.
- **Owner decisions:**
  - Audit and plan first.
  - "JIRSN Cyber Academy" branding goes inside the Academy tab only; keep the app name and boot screen.
  - Cover all topics thoroughly.

## Remaining roadmap (from ACADEMY_PLAN.md)
- **Phase 3:** the remaining lessons, 100 after Module 2.
- **Phase 4:** Command Center (guided, practice and assessment modes), SOC expansion, 40-60 labs.
- **Phase 5:** mastery engine with these states: Not started, Introduced, Learning, Practicing, Proficient, Mastered, Review required. Also four pathways (Classroom, Accelerated, Career, Exam cram) and a study planner.
- **Phase 6:** JIRSN Cyber Defense Internship, 4-6 capstones, and portfolio exports labelled as simulated.
- **Phase 7:** final QA and self-audit rubric.

## Session 13 (2026-12-05, Claude)
- Compared the bank with CompTIA's official CS0-004 (V4) sample questions. Gap found: few "which process/port/session doesn't fit" log items.
- Added 15 original items (rev `2026-12-cs4p`) to `RAW_CYSA_BANK` in both `index.html` and the build base; `.qz-review-q` now uses `white-space:pre-line`. Rebuild reproduces the deployed file byte for byte.
- Backup: `index_backup_2026-12-05_before-port-process-questions.html`. New test `tests/cysa-port-anomaly.test.js`; all 46 test files pass.

## Session 14 (2026-12-05, Claude): UI round 4
- Audited every tab at 390 px using a two-iframe harness (outputs/qa_make.py, not in the repo); no horizontal overflow found.
- Fixes in the build base (CSS block "UI round 4" before </style>), `academy_src/engine.js` and `academy_src/academy.css`; rebuilt with `build.py --deploy`. Pre-change backup: `index_backup_2026-12-05_2011_before-academy-build.html`.
- `tests/ux.test.js` now checks the new What's-new key `cybersec_whatsnew_2026_12_05`. All 46 test files pass.

## Session 15 (2026-12-05, Claude): UI round 5
- Phone bottom nav `#m-bottomnav` (HTML after `#m-topbar`), sub-nav chips `#m-subnav` (created in `#main-inner` by `mSubnavRender`), group mapping `mGroupOf` (uses NAV_LAYOUTS), scroll reset in `mobileShellAfterSwitch`. CSS blocks "UI round 5" before </style>; Academy controls offset in academy.css. All in the build base; rebuilt with --deploy. All 46 test files pass.

## Session 16 (2026-12-05, Claude): UI round 6
- `renderHome` builds the hero (`.hh-card`, `#hh-continue`); helpers `dailyGoalXp` and `homeContinueTarget` sit just above it. `awardXp` now records `xpState.xpDay`/`xpToday`. The old level row is kept but hidden (`.hh-legacy`).
- Settings sheet: `openSettings`/`closeSettings`/`settingsSheetHtml`, inserted before the onboarding walkthrough block; buttons `#m-settings-btn` (top bar) and `#settings-open-btn` (sidebar). New key `cybersec_daily_goal_v1` is in BACKUP_KEYS.
- All in the build base; rebuilt with --deploy. All 46 test files pass.

## Session 17 (2026-12-05, Claude): UI round 7
- `showQuizSummary` rebuilt (`.rs-*` classes; keeps `#quiz-retry-btn` and `#quiz-save-review-btn`; new `#quiz-practise-missed-btn` uses `startQuizWith`). `showQuizRunner` sets `quizState.t0`.
- `trend30Html(ck)` (above `renderReadiness`) reads `evidenceLoad().ev` rows `[ts, src, cert, id, obj, credit, first, conf]` filtered by cert key.
- `mGroupOf`/`mSubnavTabs` now skip 'academy'. All 46 test files pass.

## Session 18 (2026-12-05, Claude): UI round 8
- `rsHeader(title, right, total, extraChips)` (above `trend30Html`) replaces the plain "Quiz complete: x / n" headings in 9 drill result screens. Tests now match "Quiz complete ... x of n correct".
- `reviewDueCount()` and `startReviewSession()` (next to `missedQueueDueItems`); used by the Quizzes quick start, the Home chip `#hh-due` and `homeContinueTarget`. All 46 test files pass.

## Session 19 (2026-12-05, Claude): UI round 9
- `renderExamResults` uses `.rs-card`, `#exam-practise-missed-btn`, `#exam-readiness-btn`, `.rs-details` and the Missed/All filter; `examState.t0` is set at exam start. Banner text kept for app-integration tests.
- Light-theme contrast fixes in the "UI round 9" CSS block. All 46 test files pass.

## Session 20 (2026-12-09, Claude): UI round 10
- Quiz options carry `data-opt` (raw option text); grading compares it with `q.answer`, adds `.correct`/`.incorrect`/`.dim` and clears `.selected`. CSS block "UI round 10".
- `startQuizWith` now normalises `answer` arrays to a single string and drops multi-select items.
- All 46 test files pass.

## Session 21 (2026-12-09, Claude): UI round 11
- `.opt-letter` markup is now `${String.fromCharCode(65 + i)}` (no dot) in 10 places in the base and 2 in engine.js; badge CSS in the "UI round 11" block.
- `awardXp` records `xpState.goalDay` and celebrates once per day when `xpToday` first reaches `dailyGoalXp()`.
- Phone `#main-inner h2` restyled. All 46 test files pass.

## Session 22 (2026-12-09, Claude): UI round 12
- `mNoteView(open)` (above `renderEditor`) toggles `body.m-note-open` on phones and adds `#m-note-back`; `mobileShellAfterSwitch` clears it so Notes always opens on the list. CSS hides list/toolbar or editor depending on the class.
- Dashboard empty state keeps `#dash-empty-exam`/`#dash-empty-quiz` (ux test) and adds `#dash-empty-learn` on CySA+.
- `.atc-card` restyled. All 46 test files pass.

## Session 23 (2026-12-09, Claude): UI round 13
- `mNotesFilters(on)` (next to `mLastTab`) moves `#notes-toolbar` under `#note-actions` on phones (restored with a comment marker) and adds `#m-notes-filter-btn`; `body.m-notes-filter` shows it.
- `fcSyncFlipBtn()` relabels the flip button (class `fc-flipbtn-back`; note `.fc-flip-back` is the card's back face). All 46 test files pass.

