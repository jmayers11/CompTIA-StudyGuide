# Handoff log

Newest entry first. Each entry records what was done, what's unfinished, and the exact next step, so any agent (Codex, Claude) can continue. Read `AGENTS.md` first for rules and commands.

Useful commands:
- Rebuild the registry: `node academy_src/registry_dump.js index.html ACADEMY_OBJECTIVES.json`
- Subobjective coverage: `python academy_src/subs.py` (or `python academy_src/subs.py 1.1` for one objective)

---








## 2026-12-23 — SY0-801 work in progress (nothing visible in the app)
- SY0801_MAP.md: topic map of the official objectives. tools/sy0801/: topics.txt, map.js, check_bank.py (length, duplicates, structure).
- banks/secplus801_a.py (51, AI), _b.py (90, Domain 5 gaps), _c.py (17, Gauntlet-level AI), _d.py (37, Domain 2 gaps), _e.py (59, Domain 4 gaps). _f.py (44, Domains 1 and 3 gaps). All 298 MC written; every gap in SY0801_MAP.md is covered. Next: tag the existing 1,720 questions (801 objective or 701 only), 8 PBQs, 5 exams (1-2 levels 1-2, 3-4 harder, 5 Gauntlet and left out of readiness), version choice. Owner's rule: each topic rises from level 1 (foundation) to 2 (applied) to 3 (Gauntlet, like CySA+ exams 19-20); no throwaway wrong answers. Not injected yet. Next batches: 5.4-5.6 and 5.1-5.3; 2.x and 4.x gaps; 1.x and 3.x gaps; then PBQs, tagging, exams, version choice.

## 2026-12-23 — Shareable result cards
- Images for study rank, first case and campaign, drawn on the device (share sheet or save). Optional name, never stored. Every card says it is not a CompTIA certification or exam score. No web address until the app has its own domain (SHARE_URL in tools/welcome/share.js).
- Tests: tests/welcome.test.js (26). sw.js v50.

## 2026-12-23 — Simple menu for new users
- New visitors start with about 10 essentials (Start, Learn, Practice, Exams, Progress). Other tools join "Tools you've opened" when used. "Show all 23 tools" in the menu; Settings > Menu switches Simple/Full. Phone sub-tabs match.
- Existing users keep the full menu. Stored in cybersec_nav_v1 (simple, used). Code: tools/nav2/nav2.js, tools/welcome/inject_welcome.py. Tests: tests/nav2.test.js (35). sw.js v49.

## 2026-12-23 — Explanations for every CySA+ and Network+ question
- 781 short, original explanations added (Network+ 504, CySA+ 277). Security+ already had them all. Source: banks/explanations.json, keyed by question ID; an existing reason always wins.
- Five questions reworded (one doubtful WAN question, four that referred to an exam note, tip or study guide). Same IDs.
- Still without explanations: A+ Core 1 (159) and A+ Core 2 (209).
- Tests: tests/welcome.test.js (22). sw.js v48.

## 2026-12-23 — First Five Minutes: welcome page, first case, level check, link preview
- New visitors (no track, no saved progress) see a welcome page with three choices: first case, Find my level, or choose a certification. Existing users go straight to the app. Reopen from Settings > Welcome page.
- First case "The Invoice Rule": five decisions with hints and an after-action report. 25 XP once.
- Find my level: 15 CySA+ questions from outside the practice exams (5/4/4/2 by domain), unofficial level, first-week plan, exam-date hand-off to the Study Planner, reasons for every answer. Results go to the normal history.
- Link preview: description, Open Graph tags and images/social-card.jpg. Boot screen greets new users correctly.
- Source: tools/welcome/. New key cybersec_welcome_v1 (in Backup and storage repair). Tests: tests/welcome.test.js (19). sw.js v47.

## 2026-12-23 — Course-derived questions retired, Linux Fundamentals merged into Linux+
- Removed 759 quiz-only questions first written from third-party course notes (CySA+ 587, Security+ 160, Network+ 12). Practice exams are unchanged. IDs: banks/retired_questions.json.
- Six Network+ port-check questions used in practice exams were rewritten with the same IDs.
- Linux Fundamentals track removed (494 questions, 13 PBQs). Its 10 original notes are now "Linux+ Basics". A saved Linux Fundamentals track opens Linux+, the user's own notes move there, and old exam results stay in the history.
- Retired questions also leave the saved review queue. Tests: tests/note-rename.test.js (17 checks). sw.js cache v46.

## 2026-12-23 — Content cleanup, CompTIA naming, About & Legal
- Built-in notes: 131 notes retired (third-party course material and class logistics), 157 kept with neutral titles and labels, about 40 passages reworded, 23 original notes added (180 total). Source of truth: banks/notes/seed_notes.json + tools/content_rights/new_notes.py.
- Saved notes: unedited copies of retired notes are removed on load; edited copies stay with the user's text; renamed notes follow the new title. Replacement notes are added once for affected tracks. Tests: tests/note-rename.test.js (12 checks).
- Questions: 37 rewritten with original wording, same question IDs, practice exams and history unchanged. A few others had a course name or "according to the text" removed. Source: tools/content_rights/question_rewrites.py.
- Naming: certification names now read "CompTIA ..." in the certification lists, selectors, page headers and Academy titles; the phone header chip shows the exam code.
- Settings > About & Legal: independence statement, trademarks, draft terms and draft privacy notice; a short notice on the track picker.
- Deploy gate: build.py --deploy runs tools/content_rights/check_copied_text.py and stops if text is too close to a local reference file. Standard facts can be allowed in allowed_phrases.json after review.
- sw.js cache v45.

## 2026-12-14 — Study Notes domain chooser, Flashcards deck chooser
- Study Notes: "Browse by domain" cards above the list (All notes, each official domain of the active track, Other notes) with real note counts. Picking one filters the list; search and tag filters still apply on top. The choice is per track and not stored.
- Flashcards: "Choose a deck" cards (My notes, Quick Recall, Built-in bank, Due for review, Acronyms) with real counts. They drive the existing source buttons; Acronyms opens the Acronym Library. Nothing removed.
- Code: tools/nav2/jirsn.js (jxNoteDomains, jxNoteFilter, jxRenderNoteDomains, jxFcDecks, jxRenderFcDecks), tools/nav2/jirsn_inject.py (markup + renderList hook), nav2.css (.jx-pick*). Tests: tests/jirsn.test.js now 19 checks.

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

## Session 24 (2026-12-09, Claude): multi-exam expansion, Phase 0
- PenTest+ dropped by the owner. New scope: expand Network+; add SecAI+, Linux+, Cloud+, SecurityX.
- Saved official objectives: SECAI_OBJECTIVES.json, LINUXPLUS_OBJECTIVES.json, CLOUDPLUS_OBJECTIVES.json, SECURITYX_OBJECTIVES.json (and PENTEST_OBJECTIVES.json, unused).
- EXPANSION_PLAN.md has the order and phases. NEXT TASK: platform work (multi-course Academy engine, generic objective readiness, track registration helper), then Network+ expansion.
- No app code changed this session.

## Session 25 (2026-12-09, Claude): multi-course Academy + Network+ course start
- `patch.py` now emits `ACADEMY_COURSES` (cysa plus every folder in `academy_src/courses/<track key>/`) and `let ACADEMY_MODULES/ACADEMY_LESSONS` (default cysa). Each course folder has `curriculum.py` (META: title, brand, prefix, intro, objs; MODULES like the CySA+ format) and `lessons_*.py` (same `lib.py` builders; lesson ids must start with META['prefix']).
- `engine.js`: `acUseCourse(key)` swaps modules, lessons, pathways (non-CySA+ get one Classroom pathway), capstones (CySA+ only) and the objective list; `renderAcademy` picks the course from `activeTrack`. Registry and Internship tabs are CySA+-only. Home Continue and the planner call `acUseCourse('cysa')` first.
- Network+: `NETPLUS_OBJECTIVES.json` (official N10-009 v6.0), `academy_src/courses/network_plus/curriculum.py` (20 modules, 91 lessons), `lessons_m01.py` with n10-m01-l1.
- NEXT TASK: write Network+ lessons module by module (n10-m01-l2 onward), then objective-tag the 582 untagged Network+ questions and add generic objective readiness. 47 test files pass.

## Session 26 (2026-12-09, Claude): Network+ lessons
- Built n10-m01-l2..l4 (lessons_m01b.py), n10-m02-l1..l4 (lessons_m02.py), n10-m03-l1..l5 (lessons_m03.py). 13/91 lessons. Run `node tests/academy-courses.test.js academy_build.html` after each module.
- NEXT TASK: Module 4 (media, cabling and transceivers, 1.5) onward. Then tag the 582 untagged Network+ questions and add generic objective readiness.

## Session 27 (2026-12-09, Claude): Network+ Modules 4-6
- New shared helper `academy_src/courses/network_plus/n10lib.py` (mk/head/tail). Careful: `tail(misc, mistake, summary, qs, note)` takes the note as its 5th argument; passing it to `mk` instead sets `minutes` to a string (the test now catches this).
- Built lessons_m04.py (4), lessons_m05.py (3), lessons_m06.py (6). 26/91 lessons.
- NEXT TASK: Module 7 (cloud and modern networks, 1.3/1.8) onward.

## Session 28 (2026-12-09, Claude): Network+ Modules 7-8
- Built lessons_m07.py (6) and lessons_m08.py (5). 37/91 lessons.
- QA note for later: the quick-assessment reasons in Modules 3-8 are often very short ("No."). A polish pass should expand them into one-line explanations.
- NEXT TASK: Module 9 (switching and VLANs, 2.2) onward.

## Session 29 (2026-12-09, Claude): Network+ Modules 9-10
- Built lessons_m09.py (5) and lessons_m10.py (5). 47/91 lessons (Modules 1-10 done; domain 1 and objectives 2.1-2.3 covered).
- NEXT TASK: Module 11 (physical installations, 2.4), then domain 3 (Modules 12-15).

## Session 30 (2026-12-09, Claude): Network+ Modules 11-13
- Built lessons_m11.py (3), lessons_m12.py (4), lessons_m13.py (4). 58/91 lessons.
- NEXT TASK: Module 14 (DHCP, DNS and time, 3.4), Module 15 (remote access and DR, 3.5/3.3), then domain 4 (Modules 16-17) and domain 5 (18-20).

## Session 31 (2026-12-09, Claude): Network+ Modules 14-15
- Built lessons_m14.py (5) and lessons_m15.py (5). 68/91 lessons; domains 1-3 done.
- NEXT TASK: Module 16 (security concepts, 4.1), Module 17 (attacks and defenses, 4.2/4.3, recognise-and-mitigate level only), then Modules 18-20 (troubleshooting).


## Session 32 (2026-12-10, Claude): Network+ Modules 16-17
- Built lessons_m16.py (5) and lessons_m17.py (5). 78/91 lessons; domains 1-4 done. Module 17 stays at recognise-and-mitigate level (no attack how-to).
- NEXT TASK: Modules 18-20 (troubleshooting 5.1-5.5), then the reason-polish pass for Modules 3-8.

## Session 33 (2026-12-10, Claude): Network+ Modules 18-20, course complete
- Built lessons_m18.py (4), lessons_m19.py (4), lessons_m20.py (5). 91/91 Network+ lessons.
- NEXT TASK: polish terse assessment reasons in Network+ Modules 3-8; tag the 582 untagged Network+ bank questions with objectives; then start SecAI+ per EXPANSION_PLAN.md.

## Session 34 (2026-12-10, Claude): Network+ reason polish
- Added academy_src/courses/network_plus/reasons.py (REASONS keyed "question||option"); patch.py applies it per course before the option shuffle and asserts every key is used. If a question or option text is edited, update its key too.
- academy-courses test now rejects bare "No."/"Unrelated." reasons outside CySA+.
- NEXT TASK: tag the 582 untagged Network+ bank questions with N10-009 objectives; then generic objective readiness; then SecAI+.

## Session 35 (2026-12-10, Claude): Network+ objective tags
- Tagged 578 Network+ RAW_QUESTION_BANK entries in the build base (obj:"x.y" inserted at the start of each entry); STATIC_QUESTION_BANK now keeps obj. Pre-change copy: index_backup_2026-12-01_before-academy.pre-nettags_2026-12-10.html.
- Review flag for John: bank items about Nmap evasion/stealth and pentest enumeration (about 50 questions: decoy scans, source-port tricks, NSE vuln/dos categories, timing to avoid detection) sit outside the recognise-and-mitigate scope agreed for attack topics. They were tagged (4.3/5.5) but not changed; ask before rewriting or retiring them.
- NEXT TASK: generic objective readiness for Network+ (reuse the CySA+ readiness view with N10-009 objectives), then SecAI+.

## Session 36 (2026-12-10, Claude): Network+ objective readiness
- Build base: NETPLUS_OBJS, NETPLUS_DOMAIN_W, netObjectiveReadinessData(), renderNetObjectiveReadiness() between NETPLUS_OBJ_READINESS_START/END; readiness view renders #obj-readiness for network_plus; evidenceMeta files network_plus quiz evidence under q.obj. Pre-change copy: index_backup_2026-12-01_before-academy.pre-netreadiness_2026-12-10.html.
- Still waiting on John: whether to rewrite the ~50 Nmap evasion/pentest-enumeration Network+ questions as defender-side questions.
- NEXT TASK: SecAI+ (CY0-001) track per EXPANSION_PLAN.md: track wiring, curriculum outline, first lessons and questions.

## Session 37 (2026-12-10, Claude): SecAI+ track and first 60 questions
- Build base wiring: TRACKS.secai, SECAI_DOMAINS, CERTIFICATIONS.secai (60 q / 60 min / 600), QUESTION_BANKS.secai, NAV_LAYOUTS.secai, <option value="secai"> in the exam and note cert selects. Pre-change copy: index_backup_2026-12-01_before-academy.pre-secai_2026-12-10.html.
- Question source: banks/secai_bank.py -> python3 tools/inject_secai.py (rewrites between SECAI_BANK_START/END) -> python3 academy_src/build.py --deploy.
- Checked at phone width: SecAI+ Exam Mode starts a 60-question exam. Note: the Custom exam timer field keeps its 90-minute default for every cert (Cold Run sets 60 correctly); pre-existing behaviour.
- NEXT TASK: SecAI+ Academy outline (academy_src/courses/secai/) and Module 1 lessons; grow the bank toward ~350 questions; SecAI+ objective readiness (reuse the Network+ pattern); acronyms; PBQs.

## Session 38 (2026-12-10, Claude): Network+ defender-side rewrites
- John approved rewriting the evasion/enumeration items. 34 RAW_QUESTION_BANK entries replaced in the build base (src:"defender-rewrite-2026-12-10", oid = the old question's ID). Source: banks/netplus_defender_rewrites.py; applied with a one-off script by element index (pre-change copy: index_backup_2026-12-01_before-academy.pre-defender_2026-12-10.html).
- STATIC_QUESTION_BANK now maps oid. netplus-objectives.test.js checks the rewrites, their IDs, option-length balance, and that no evasion how-to text remains.

## Session 39 (2026-12-10, Claude): SecAI+ Academy outline and Module 1
- academy_src/courses/secai/: META prefix "sai-", 10 modules / 41 lessons; sailib.py mirrors n10lib.py (mk/head/tail). lessons_m01.py (5 lessons) built; academy-courses test gates pass for both extra courses.
- Checked at phone width: Academy · SecAI+ CY0-001 home and a lesson slide render.
- NEXT TASK: SecAI+ Module 2 (data and the AI life cycle, 1.2/1.3) onward; grow the SecAI+ bank; SecAI+ objective readiness.

## Session 40 (2026-12-10, Claude): SecAI+ Modules 2-3
- Built lessons_m02.py (4) and lessons_m03.py (3). 12/41 SecAI+ lessons.
- NEXT TASK: Module 4 (security controls for AI, 2.2) onward; grow the SecAI+ bank; SecAI+ objective readiness.

## Session 41 (2026-12-10, Claude): SecAI+ Modules 4-5
- Built lessons_m04.py (4) and lessons_m05.py (4). 20/41 SecAI+ lessons. Watch the course-wide gate "correct option longest in at most 50%": write distractors at similar or longer length from the start.
- NEXT TASK: Module 6 (monitoring and auditing, 2.5), Module 7 (recognising attacks, 2.6, recognise-and-mitigate only), then Modules 8-10.

## Session 42 (2026-12-10, Claude): SecAI+ Modules 6-7
- Built lessons_m06.py (3) and lessons_m07.py (5). 28/41 SecAI+ lessons. Helper: outputs/chk.py <module> lists questions where the correct option is longest and bare reasons (run from academy_src).
- NEXT TASK: Module 8 (AI-assisted security operations, 3.1/3.3), Module 9 (how AI changes attacks, 3.2, awareness and defence only), Module 10 (GRC, 4.1-4.3).

## Session 43 (2026-12-10, Claude): SecAI+ Modules 8-10, course complete
- Built lessons_m08.py (5), lessons_m09.py (3), lessons_m10.py (5). 41/41 SecAI+ lessons.
- NEXT TASK: grow the SecAI+ question bank (60 -> ~350) with banks/secai_bank.py + tools/inject_secai.py; SecAI+ objective readiness (reuse the Network+ pattern); SecAI+ acronyms and PBQs; then Linux+ per EXPANSION_PLAN.md.

## Session 44 (2026-12-10, Claude): SecAI+ bank batch 2
- banks/secai_bank_b2.py (81 questions); tools/inject_secai.py now reads secai_bank.Q + secai_bank_b2.Q. Bank: 141.
- NEXT TASK: SecAI+ objective readiness (generalise netObjectiveReadinessData), more SecAI+ questions toward ~350, acronyms, PBQs, practice exam forms.

## Session 45 (2026-12-10, Claude): SecAI+ objective readiness
- Build base: OBJ_READINESS_CFG {network_plus, secai}; certObjectiveReadinessData(ck) and renderCertObjectiveReadiness(ck) (netObjectiveReadinessData/renderNetObjectiveReadiness kept as wrappers); SECAI_OBJS; QUESTION_BANKS.secai keeps obj; evidenceMeta files secai quiz evidence by objective. Pre-change copy: index_backup_2026-12-01_before-academy.pre-secaireadiness_2026-12-10.html.
- NEXT TASK: SecAI+ acronyms list, SecAI+ PBQs, more questions toward ~350, fixed SecAI+ practice exams (60 q).

## Session 46 (2026-12-10, Claude): SecAI+ acronyms
- ACRONYMS gains set "ai" (exp.ai) and category "ai"; ACR_SETS.ai; acr-set option; acrDefaultSet for secai; acrExp/acrExpandBuild fall back to exp.ai; planner acronym item for secai; NAV_LAYOUTS.secai includes acronyms. acronyms.test.js accepts exp.ai. Pre-change copy: index_backup_2026-12-01_before-academy.pre-secaiacr_2026-12-10.html.
- NEXT TASK: SecAI+ PBQs, more questions toward ~350, fixed 60-question SecAI+ practice exams.

## Session 47 (2026-12-10, Claude): SecAI+ PBQs
- banks/secai_pbqs.py (15 PBQs: match, order, evidence, config). tools/inject_secai.py now also writes them into PBQ_BANK between /* SECAI_PBQ_START/END */. secai-bank.test.js checks structure.
- NEXT TASK: more SecAI+ questions toward ~350 (batch 3), then 5 fixed 60-question SecAI+ practice exams (PRACTICE_FORMS), then Linux+.

## Session 48 (2026-12-10, Claude): SecAI+ bank batch 3
- banks/secai_bank_b3.py (84). inject_secai.py reads Q + b2 + b3. Bank: 225 questions, 15 PBQs.
- NEXT TASK: 5 fixed 60-question SecAI+ practice exams (PRACTICE_FORMS, weighted 17/40/24/19), then batch 4 toward ~350, then Linux+.

## Session 49 (2026-12-10, Claude): SecAI+ practice exams
- inject_secai.py now writes PRACTICE_FORMS.secai: up to 5 disjoint forms of 56 MC (10/22/13/11 by domain, round-robin across objectives) + 4 PBQs. Currently 3 (domain 1 has 33 questions; each form needs 10). Python qid() mirrors exposure.qid (UTF-16 djb2).
- NEXT TASK: SecAI+ batch 4 (+ at least 17 domain-1, +14 domain-3 questions, more domain 2/4) and 5+ more PBQs, which unlocks practice exams 4-5 automatically; then Linux+.

## Session 50 (2026-12-10, Claude): SecAI+ batch 4, PBQs, exams 4-5
- banks/secai_bank_b4.py (64); secai_pbqs.py +5 (20). Bank 289 (53/112/67/57 by domain).
- inject_secai.py: practice exams are frozen in banks/secai_forms.json (exams 1-3 restored from the deployed build so their questions didn't change); new exams are filled only from unused questions/PBQs, up to 5. The injector fails if a frozen exam references a removed question. Don't edit secai_forms.json by hand.
- NEXT TASK: Linux+ (XK0-006) track per EXPANSION_PLAN.md: wiring, first questions, Academy outline; reuse OBJ_READINESS_CFG for readiness.

## Session 51 (2026-12-10, Claude): Linux+ track
- Build base: TRACKS.linux_plus, LINUXPLUS_DOMAINS, CERTIFICATIONS.linux_plus (90/90/720), QUESTION_BANKS.linux_plus (keeps obj), NAV_LAYOUTS.linux_plus, cert <option>s, OBJ_READINESS_CFG.linux_plus + LINUXPLUS_OBJS. Readiness rendering now keys off OBJ_READINESS_CFG. Pre-change copy: index_backup_2026-12-01_before-academy.pre-linuxplus_2026-12-10.html.
- Questions: banks/linuxplus_bank*.py (any file matching is loaded) -> tools/inject_linuxplus.py.
- NEXT TASK: Linux+ bank batch 2 (toward ~500), Linux+ Academy outline (academy_src/courses/linux_plus) and lessons, PBQs/terminal labs reusing the CLI lab engine, practice exams.

## Session 52 (2026-12-10, Claude): Linux+ batch 2
- banks/linuxplus_bank_b2.py (112). Bank 199.
- NEXT TASK: Linux+ Academy outline (academy_src/courses/linux_plus, prefix "lx-") and Module 1; Linux+ PBQs and terminal labs; more questions; practice exams (frozen-forms pattern from SecAI+).

## Session 53 (2026-12-10, Claude): Linux+ Academy start; LOG fix
- academy_src/courses/linux_plus/: curriculum.py (prefix "lx-", 14 modules / 51 lessons), lxlib.py, lessons_m01.py (3). patch.py adds Academy to the Linux+ menu.
- lib.LOG now accepts LOG("a", "b") or LOG(["a", "b"]); academy-courses test checks log lines are strings.
- NEXT TASK: Linux+ Modules 2-3 onward; Linux+ PBQs/terminal labs; more questions; practice exams.

## Session 54 (2026-12-10, Claude): Linux+ Modules 2-3
- Built lessons_m02.py (3) and lessons_m03.py (3). 9/51 Linux+ lessons. outputs/chk.py now takes C=<course dir> (e.g. C=linux_plus python3 chk.py lessons_m02 from academy_src).
- NEXT TASK: Linux+ Modules 4-6 (network config, shell and backups, virtualization).

## Session 55 (2026-12-10, Claude): Linux+ Modules 4-6
- Built lessons_m04.py (3), lessons_m05.py (4), lessons_m06.py (2). 18/51 Linux+ lessons.
- NEXT TASK: Linux+ Modules 7-9 (files and accounts, processes and software, systemd and containers).

## Session 56 (2026-12-10, Claude): Linux+ Modules 7-9
- Built lessons_m07.py, lessons_m08.py, lessons_m09.py (4 each). 30/51 Linux+ lessons.
- Note: chain deploys on a passing academy-courses run (grep -q " 0 failed"), not just on build success.
- NEXT TASK: Linux+ Modules 10-12 (AAA/logging/account hardening, firewalls and hardening, crypto and compliance).

## Session 57 (2026-12-10, Claude): Linux+ Modules 10-12
- Built lessons_m10.py (3), lessons_m11.py (4), lessons_m12.py (3). 40/51 Linux+ lessons.
- NEXT TASK: Linux+ Modules 13 (automation, 6 lessons) and 14 (troubleshooting, 5 lessons) to finish the course.

## Session 58 (2026-12-10, Claude): Linux+ Modules 13-14, course complete
- Built lessons_m13.py (6) and lessons_m14.py (5). 51/51 Linux+ lessons.
- NEXT TASK: Linux+ PBQs (config tables, log evidence, ordering) and terminal labs, more questions (~300+), 5 fixed Linux+ practice exams (frozen-forms pattern), Linux+ acronyms; then Cloud+.

## Session 59 (2026-12-10, Claude): Linux+ PBQs
- banks/linuxplus_pbqs.py (17). inject_linuxplus.py writes them between /* LINUXPLUS_PBQ_START/END */ (placed before the SecAI+ block). linuxplus-bank.test.js checks structure.
- NEXT TASK: Linux+ question batch 3 (toward ~300+ so 5 disjoint exams of 86 MC + 4 PBQs fit; needs ~430 MC, so start with 3 exams), practice exams (frozen forms), Linux+ acronyms; then Cloud+.

## Session 60 (2026-12-10, Claude): Linux+ batch 3 and practice exams
- banks/linuxplus_bank_b3.py (75); bank 274. inject_linuxplus.py builds PRACTICE_FORMS.linux_plus (frozen in banks/linuxplus_forms.json; 86 MC + 4 PBQs; up to 5 as questions allow). Run inject_secai.py before inject_linuxplus.py or either order; both now replace only their own array.
- NEXT TASK: Linux+ acronyms; more Linux+ questions/PBQs for exams 4-5 (needs about +86 per exam spread by domain and +8 PBQs); then Cloud+ (CV0-004).

## Session 61 (2026-12-10, Claude): Linux+ acronyms
- ACRONYMS set "lx" (exp.lx, category lx), ACR_SETS.lx, option, default, planner and menu. Pre-change copy: index_backup_2026-12-01_before-academy.pre-lxacr_2026-12-10.html.
- NEXT TASK: Cloud+ (CV0-004): track wiring, first question set, Academy outline (follow the Linux+ pattern: banks/cloudplus_bank*.py + tools/inject_cloudplus.py, OBJ_READINESS_CFG entry).

## Session 62 (2026-12-10, Claude): Cloud+ track
- Wiring: cert options, TRACKS, NAV_LAYOUTS, CLOUDPLUS_DOMAINS, CERTIFICATIONS (90/90/750), QUESTION_BANKS (keeps obj), OBJ_READINESS_CFG, CLOUDPLUS_OBJS, evidenceMeta. Pre-change copy: index_backup_2026-12-01_before-academy.pre-cloudplus_2026-12-10.html.
- banks/cloudplus_bank.py (99 Qs, 3 per objective) + tools/inject_cloudplus.py (bank only; PBQs and forms still to add). tests/cloudplus-bank.test.js (15 checks). Full suite 53/53 on deployed index.html; readiness and Cold Run checked at phone width.
- (done in Session 63)

## Session 63 (2026-12-10, Claude): Cloud+ Academy outline + Modules 1-3
- academy_src/courses/cloud_plus/: curriculum.py (prefix "cl-", 16 modules / 41 lessons), cllib.py, lessons_m01-m03 (8 lessons). patch.py adds 'academy' to the cloud_plus menu; academy-courses.test.js checks it.
- Correct option longest in 18 of 56 Cloud+ assessment items; no 1.3x failures. Full suite 53/53 on the deployed index.html (run in two halves; a single run can exceed the 2-minute shell limit, which interrupted one deploy copy. index.html was re-copied from academy_build.html and verified with cmp).
- (done in Session 64)

## Session 64 (2026-12-10, Claude): Cloud+ Academy Modules 4-6
- lessons_m04-m06 (9 lessons; 17 of 41 built). Correct option longest in 41 of 119 Cloud+ items. Full suite 53/53 (run in two halves); index.html verified identical to the tested build.
- Note: build.py --deploy moves academy_build.html into place, so compare against a copy taken before deploying.
- (done in Session 65)

## Session 65 (2026-12-10, Claude): Cloud+ Academy Modules 7-9
- lessons_m07-m09 (6 lessons; 23 of 41 built). Full suite 53/53; deployed index.html identical to the tested build.
- (done in Session 66)

## Session 66 (2026-12-10, Claude): Cloud+ Academy Modules 10-12
- lessons_m10-m12 (7 lessons; 30 of 41 built). Length gates rebalanced (correct option longest in 6 of 49 items in these modules). Full suite 53/53; deployed index.html identical to the tested build.
- (done in Session 67)

## Session 67 (2026-12-10, Claude): Cloud+ Academy Modules 13-16 (course complete)
- lessons_m13-m16 (11 lessons). Cloud+ Academy complete: 16 modules, 41 lessons. Full suite 53/53; deployed index.html identical to the tested build.
- (batch 2 done in Session 68)

## Session 68 (2026-12-10, Claude): Cloud+ bank batch 2
- banks/cloudplus_bank_b2.py (101 Qs; correct longest in 29). Bank total 200. Pre-change copy: index_backup_2026-12-01_before-academy.pre-cloudb2_2026-12-10.html. cloudplus-bank test minimum raised to 200. Full suite 53/53; deployed index.html identical to the tested build.
- (PBQs done in Session 69)

## Session 69 (2026-12-10, Claude): Cloud+ PBQs
- banks/cloudplus_pbqs.py (18 PBQs: 10 config, 3 evidence, 3 order, 2 match), injector section in tools/inject_cloudplus.py (CLOUDPLUS_PBQ markers placed before LINUXPLUS_PBQ). Pre-change copy: index_backup_2026-12-01_before-academy.pre-cloudpbq_2026-12-10.html. cloudplus-bank test now 21 checks. Full suite 53/53; Cold Run evidence and order PBQs checked at phone width.
- (done in Session 70)

## Session 70 (2026-12-10, Claude): Cloud+ batch 3 + Practice Exams 1-3
- banks/cloudplus_bank_b3.py (64 Qs). First draft had the correct option longest in 52 of 63 with several throwaway distractors; all 52 rewritten with plausible same-length distractors (now 20 of 64). Bank total 264.
- Forms section added to tools/inject_cloudplus.py (frozen banks/cloudplus_forms.json; PBQ domain order rotates per exam). 3 exams of 86 MC + 4 PBQ. Pre-change copy: index_backup_2026-12-01_before-academy.pre-cloudb3_2026-12-10.html. cloudplus-bank test 26 checks. Full suite 53/53; Practice Exam 1 checked at phone width.
- (acronyms done in Session 71)

## Session 71 (2026-12-10, Claude): Cloud+ acronyms
- tools/add_cloud_acronyms.py: ACRONYMS set "cl" (exp.cl), ACR_SETS.cl, option with count, intro text, default, planner, menu, exp fallbacks, ACR_EXPAND_SKIP (AZ, JIT, CAB, RUM). Idempotent. Pre-change copy: index_backup_2026-12-01_before-academy.pre-clacr_2026-12-10.html.
- acronyms.test.js accepts exp.cl; cloudplus-bank test 28 checks. Full suite 53/53; Acronym Trainer checked at phone width (Cloud+ list default, 119 cards).
- Cloud+ track status: Academy 41 lessons, 264 questions, 18 PBQs, 3 practice exams, readiness, acronyms. Practice exams 4-5 need ~172 more questions and 2 more PBQs.
- (done in Session 72)

## Session 72 (2026-12-10, Claude): SecurityX track
- tools/wire_securityx.py (idempotent): cert options, TRACKS, NAV_LAYOUTS, SECURITYX_DOMAINS, CERTIFICATIONS.securityx (passingScore 700 = internal 75% line, passFail: true, practiceTarget: 75, 90 q / 165 min), QUESTION_BANKS, SECURITYX_OBJS, OBJ_READINESS_CFG, evidenceMeta/titleOf.
- Pass/fail display: certIsPassFail()/scaledToPct() helpers; blueprint line, results banner/gauge/verdict/toasts/bot, activity log, readiness stats and disclaimer, readiness advice ("practice target" instead of "estimated passing line").
- banks/securityx_bank.py (69 Qs). First draft had the correct option longest in 48 of 69 with weak distractors; rewritten (now 7 of 69). Pre-change copy: index_backup_2026-12-01_before-academy.pre-securityx_2026-12-10.html.
- tests/securityx-bank.test.js (17 checks, stricter: correct longest in at most a third). Full suite 54/54; exam results and readiness checked at phone width.
- (done in Session 73)

## Session 73 (2026-12-10, Claude): SecurityX completed
- Academy: academy_src/courses/securityx (curriculum.py prefix "sx-", sxlib.py, lessons_m01-m12; 25 lessons). patch.py nav rep + academy-courses menu check.
- Banks: securityx_bank_b2.py (91, domains 1-2) and _b3.py (106, domains 3-4); total 266. PBQs: banks/securityx_pbqs.py (18). Forms: banks/securityx_forms.json (3). tools/inject_securityx.py now handles bank, PBQs (SECURITYX_PBQ markers before CLOUDPLUS_PBQ) and forms.
- Acronyms: tools/add_securityx_acronyms.py (set "sx", 139). acronyms.test.js accepts exp.sx.
- Quality: first drafts again made the correct option longest far too often; all rewritten. Authoring helpers saved in tools/authoring/: chk.py (length check), fixopts.py / fixwhy.py (lesson options and per-option reasons), fixbank.py (bank tuples), rp.py (exact replacements). After distractor rewrites in lessons, per-option reasons were re-checked with a dump and fixed where they no longer matched.
- Tests: securityx-bank.test.js 29 checks. Full suite 54/54; Practice Exam 1 (90 q, 165 min timer), a PBQ, the Academy and readiness checked at phone width. Pre-change copy: index_backup_2026-12-01_before-academy.pre-sxb23_2026-12-10.html.
- Expansion plan status: Network+ expanded; SecAI+, Linux+, Cloud+ and SecurityX tracks all have Academy, bank, PBQs, practice exams, readiness and acronyms. Optional later work: more practice exams per track (needs ~86 new MC + 4 PBQs each).

## Session 74 (2026-12-11, Claude): practice exams 4-5 for Linux+, Cloud+, SecurityX
- Banks: linuxplus_bank_b4/b5, cloudplus_bank_b4/b5, securityx_bank_b4/b5; PBQs appended to each *_pbqs.py. Forms 4-5 frozen in banks/*_forms.json (forms 1-3 unchanged).
- Injector fix in inject_linuxplus/cloudplus/securityx: PBQ picker tops up from any domain (form 5 had only 2 PBQs before the fix; regenerated before release).
- Near-duplicate check: /tmp-style word-overlap (Jaccard on words >3 letters of question + correct answer). Cloud+ 77 and Linux+ 11 re-asked items replaced; SecurityX rewritten from unused subtopics. tests/form-overlap.test.js (threshold 0.6 between different exams) guards this for cloud_plus, linux_plus, securityx.
- Lesson learned: when writing new batches, check against earlier batches' questions first; my drafts tend to recycle topics and make the correct option the longest.
- Pre-change copies: index_backup_2026-12-01_before-academy.pre-lxforms45 / pre-clforms45 / pre-sxforms45_2026-12-11.html. Full suite 55/55.
- NEXT (optional): SecAI+ forms 6+, or more exams for any track; each needs ~86 new MC + 4 PBQs and an overlap check.

## Session 75 (2026-12-11, Claude): CySA+ Tool Lab exams 21-22
- Engine: tools/add_pbq_console.py puts the console JS (between PBQ_CONSOLE_START/END) and CSS into the build base. A config PBQ with a `console` object {kind: siem|pcap|scan|edr, title, fields, rows, help, examples} renders a query console above its table. pbqConsoleRun(con, query) is pure and unit-tested. Fix: a query starting with "|" means no filter.
- Content: banks/cysa_toolkit_pbqs.py (8 console PBQs; data generated with fixed seeds, answers asserted from the data, dropdown options shuffled per row) and banks/cysa_toolkit_bank_a/b/c.py (162 MC; a list for `correct` marks Select TWO).
- tools/inject_cysa_toolkit.py: MC goes inside RAW_CYSA_BANK between CYSA_TOOLKIT markers (rev 2026-12-cs4t, src toolkit-2026-12-11, oid=qid). PBQs go into PBQ_BANK before SECURITYX_PBQ_START. Forms 21-22 (reserved, format 'toolkit') are frozen in banks/cysa_toolkit_forms.json. It also adds the practiceFormTag label and the exam-note line (tkLine). Idempotent.
- Example queries in each console must not reveal answers (e.g. avoid `flags=SYN | count by src` on the scan PBQ); the test checks that every example returns rows.
- Visual QA at phone width was not captured this session (the preview panel was closed); outputs/qa4_tk2.html renders two console PBQs for a later check.
- Pre-change copy: index_backup_2026-12-01_before-academy.pre-cysatoolkit_2026-12-11.html. Full suite 56/56.

## Session 76 (2026-12-11, Claude): CySA+ exhibit rewrites, exams 1-20
- Benchmark: CompTIA's public CS0-004 practice questions page (10 items). Measured gap: exhibits in 1-8% of exams 1-20 questions against ~45% officially; no 6-option items.
- banks/cysa_exhibits_eNN.py: X = {id: dict(q=...)}. Add o/c/why only when the answer set changes; then any trap tag is dropped. tools/inject_cysa_exhibits.py writes CYSA_EXHIBITS after RAW_CYSA_BANK's closing ']' and applies it in an IIFE (pins oid = original id, sets q.exhibit = 1). It also adds examQTextSet() (first line prose, middle lines in a .q-exhibit monospace box, last line the question) and its CSS. Static tests that read RAW_CYSA_BANK still see the original text; the runtime sees the rewrites.
- Rule for rewrites: keep the original options and answer valid, put the evidence in the exhibit, and end with the question line.
- Answer keys fixed: #1x9aex21m, #1qvruzb2i, #qhgeq23w. Other wrong keys may still exist in the Standard exams 11-13; an item-by-item answer audit of those exams is a sensible next step.
- Pre-change copy: index_backup_2026-12-01_before-academy.pre-cysaexhibits_2026-12-11.html. Full suite 57/57. Phone-width visual check not captured (preview panel closed).

## Session 77 (2026-12-11, Claude): CySA+ exhibit share raised to ~60%
- Targets per exam (81 MC): secops 20/28, vulnmgmt 13/21, ir 13/19, reporting 5/13; Validation 16-18: 13/10/9/5. Helper used: a node script that lists each exam's non-exhibit items by domain with the remaining need (reproduce via the cysa-exhibits test output).
- Round-2 files: banks/cysa_exhibits_e01b.py ... e20b.py. Same format; the injector globs cysa_exhibits_e*.py.
- cysa-new-exams 'Advanced longer' check now measures prose (first and last line) plus half of the option words; exhibits made raw stem length meaningless for that comparison.
- outputs/ft.sh now refuses to deploy if half 1 failed (half 2 previously ignored it; one deploy at 20:18 went out with that test failing and was fixed and redeployed at 20:21).
- Full suite 57/57.

## Session 78 (2026-12-12, Claude): Psychometric QA audit, part 1
- Baseline: qa/baseline_index_2026-12-12.html + qa/baseline.{json,md} + qa/baseline_flags.json (tools/qa_audit.js). After: qa/after.*.
- Randomization patch: tools/apply_qa_randomization.py (idempotent) patches the build base and academy_src/engine.js. Helpers between /* QA_RANDOMIZE_START */ and /* QA_RANDOMIZE_END */: qaHash, qaRng, qaShuffleWith, qaDisplayOrder(key, n, seed), qaIsNaturalOrder, pbqShuffleConfigRows. data-i always carries the authored index, so grading is untouched.
- Three tests changed to grade evidence items by identity (app-integration, cysa-pbq-v2, standard-practice-exams).
- Option fixes: banks/qa_fixes/<cert>_bNN.py -> tools/inject_qa_fixes.py writes QA_OPTION_FIXES blocks A (before STATIC_QUESTION_BANK) and B (before QUESTION_BANKS). Options only, ID pinned as oid, applied only when the option count matches.
- Editing workflow: --dump (flagged items for one exam), --ranks (key length-rank histogram; aim for an even spread, not "never longest"), qa_fix_review.js (catches a moved key; it caught one in batch 1). Lesson: driving "longest" to ~0 creates a reverse cue; exam 14 first went to 9% longest / 37% shortest-strategy and was rebalanced.
- Remaining work is listed in QA_AUDIT_CHECKLIST.md (other certs' banks, next: A+ Core 2, Linux Fundamentals, A+ Core 1, Network+).
- Full suite 59/59; deployed 15:08.
- Follow-up (same session): fix files may now carry 'why' (explanation override). qa_audit modes: --exam none (items in no practice exam), --keys includes q and why. Natural-order handling changed to qaNaturalOrder (sorted display); qaIsNaturalOrder now means "is a scale". Batches b13-b16 added (299 CySA+ fixes). Deployed 16:59, 59/59.
- Housekeeping (2026-12-12): old index backups deleted at the user's request; backups/ keeps the 3 newest deploy backups (backups/deploys, written there by build.py --deploy), the 2 newest build-base backups and the engine backup. Build base stays at the top level. tools/make_upload.py <label> collects files changed since the last upload into _github_upload/<stamp>_<label>/ for one drag-and-drop GitHub upload.

## Session 79 (2026-12-12, Claude): CySA+ distractor review, exams 14-20
- Series "d" fix files (banks/qa_fixes/cysa_dNN.py) may supersede a "b" entry once; fields o, why (required, >=150 chars), q, trap, c + keyfix (reason required). Injector enforces this; qa-option-fixes allows moved keys only with keyfix.
- Workflow per exam: dump with stem/exhibit/options/key/why (see qa_audit --keys), contextual review, write dNN, then qa_fix_review + --ranks + qa_audit strategies.
- Checklist: DISTRACTOR_REVIEW_CHECKLIST.md. Report: DISTRACTOR_REVIEW_REPORT.md. Next: exams 1-13, 21-22, then the bank. Watch exam 20 shortest-answer rate (34.0%, limit 35%).


## Session 80 (2026-12-12, Claude): CySA+ distractor review, exams 1-13 and 21-22
- Batches cysa_d08..d21 (one per exam) plus cysa_d22 (length rebalance for exams 12 and 20). 373 items revised, 0 key moves. Exam 22 reviewed, unchanged.
- Workflow per batch: inject, build, qa-option-fixes (key-text guard), qa_fix_review, then a per-exam uniquely-longest check (/tmp/longk.py logic: count items where the key is uniquely longest; keep it at or below 25 of 81).
- Deployed 18:38. Report: DISTRACTOR_REVIEW_REPORT.md part 2. Checklist updated.
- Follow-up: tests/evidence.test.js 'user notes are shown and escaped' failed once inside the full run and passed alone; looks order or random dependent.
- Deferred by user: the CySA+ bank outside the exams.

## Session 81 (2026-12-12, Claude): Quick Recall flashcard deck
- Owner compared the app's CySA+ exams with the Chapple/Seidl CySA+ Study Guide (CS0-004): no topic gaps; owner keeps the current exam style. Asked for quick-review flashcards for recall items (mostly Security+ carry-over).
- Added banks/recall_cards.py (128 original cards) + tools/inject_recall_cards.py (idempotent; edits the BASE file between RECALL_CARDS markers and wires the 'recall' flashcard source, due-review and domain filter). Re-run it, then build, after editing cards. Editing a card's text resets its schedule (key is front::back).
- tests/recall-cards.test.js added (13 checks). Full suite passed; deployed 20:17. Base backup in backups/.

## Session 82 (2026-12-13, Claude): installable app (PWA) + icon
- Owner chose: installable web app (not Electron), original teal 'cyber falcon' icon in the style of his Forge brand.
- Files: manifest.webmanifest, icons/* (from tools/make_app_icon.py, pycairo), tools/inject_pwa.py (head tags in BASE), sw.js v36 (OPTIONAL_URLS cached best-effort), tests/pwa-install.test.js.
- The icons/ folder and manifest MUST be uploaded to GitHub next to index.html, or install shows a generic icon.
- Icon replaced the same day with the owner's 'Cyber Hawk Shield' emblem (icons/source/). Re-run tools/make_app_icon.py after replacing the source PNG; bump CACHE_VERSION in sw.js so installed apps pick up new icons (now v37).

## Session 83 (2026-12-13, Claude): Sentinel Hawk branding
- Owner chose Home banner + launch splash. Files: images/ (source, hero webp x2, boot webp, splash/*.jpg), tools/make_brand_images.py, tools/inject_brand.py (BASE edits: splash links, CSS, banner markup, JS image fallback), sw.js v38, tests/brand-images.test.js. Deployed 19:41.
- Follow-up: owner thought the hawk looked duplicated (my mockup stacked banner + boot screen). Boot screen now shows the full hawk continuously with the log in a glass panel at the bottom; iOS splashes are full-bleed. sw.js v39. Deployed 19:46.

## Session 84 (2026-12-13, Claude): sidebar redesign (nav2)
- Sidebar rebuilt per owner spec. Edit tools/nav2/nav2.css and tools/nav2/nav2.js, then run tools/inject_nav2.py (idempotent, edits BASE between NAV2 markers) and build. Do not hand-edit the sidebar in index.html.
- Tab buttons stay in the #tab-bar markup (patch.py still inserts Academy there); nav2BuildSections() moves them into sections at runtime and restyles them. Original utility buttons live hidden in #nav2-legacy so their handlers keep working (Settings/Data Management click them).
- New key cybersec_nav_v1 {rail, closed[]} in BACKUP_KEYS and storage-repair OBJ. Analyst rank is display-only (nav2Meta().ranks).
- Verified in a real browser preview: 44/44 (all 8 tracks, all 22 sections reachable, every item opens its panel, dialogs, rail, sections, overflow). tests/nav2.test.js added; acronyms/analyst-training/recognition mobile-title assertions updated. Deployed 20:19.
- Not done: PBQ Simulator nav item (no standalone PBQ mode exists).
- Background: server-room image behind #main via a fixed #main::before (nav2.css), toggle in Settings (nav2SetBg, key cybersec_bg_v1). Source images/source/server-room.jpg; regenerate with tools/make_brand_images.py. Deployed 20:34.

## Session 85 (2026-12-13, Claude): refinement pass, phase 1 (command center, ranks, mastery XP, badges)
- User asked for a full product refinement pass and chose: polish first, then question QA; keep existing XP and apply new rules from now on; they will supply their own section-banner images.
- Done: tools/nav2/progress.js (ranks + rankBadgeSvg, XP ledger cybersec_xpl_v1 with progOnce/progCapTake, progOnEvidence hooked into evidenceAdd, mastery badges, command-center HTML, Today's mission extras, rank ladder, secBannerInit). inject_nav2.py now also rewires every awardXp call site (quiz, exam, fcMark, recon/jobsim phases and decisions, career prep), BADGE_DEFS, renderBadges, renderHome greeting, buildTodayPlan and the Settings sheet.
- Known limits: the "first attempt" flag comes from the evidence log, which keeps the latest 6000 rows, so an item last seen before the trim can pay first-attempt XP once more. Mastery badges unlock on the next XP award after their condition is met.
- Phase 2 checklist: REFINEMENT_QA_CHECKLIST.md (Security+ question QA next).
- Tests: full suite 0 failures; real-browser sidebar check 44/44; screenshots of Home, Progress Analytics (rank ladder, badges) and a test banner.

## Session 86 (2026-12-13, Claude): three pillars + design system round 1
- User spec: organize around Academy (learn), Operations (apply), Certification (validate); centralized design system; Lucide instead of emoji; premium ops-platform look. Answers: blue hawk image = Operations banner; recommended pillar layout; ship in stages.
- nav2.js sections changed (ids workspace/academy/operations/certification/career). make_section_banners.py gained an 'ops' key covering all Operations panels (specific soc/invest/command banners, if added later, win). progress.js gained uiIconize/uiIconizeStart (MutationObserver on #main-inner and #settings-sheet; browser only). nav2.css gained the token block.
- Round 2 to do: tables, charts, in-session screens (exam, SOC shift, investigations, labs), card titles that are not headings (for example investigation case titles still start with an emoji).

## Session 87 (2026-12-13, Claude): Home landing (hero card + pillar tiles)
- progress.js: progTiles/progTilesHtml/progWireTiles; tiles are prepended to the command center HTML. inject_nav2.py rewrites the hero text (eyebrow/title/sub) and wires tiles in renderHome. make_section_banners.py now also writes <key>-tile.webp (16:10, 640x400); secBannerList entries carry tile:true/false.
- Waiting on owner art for soc, invest, command, exam tiles (realistic, owned or licensed, no watermarks).

## Session 88 (2026-12-13, Claude): design system round 2
- nav2.css: table, chart, in-session and card-title rules (round 2 block). progress.js uiIconize: wider selector list (card titles, summary, label, drill headers); an emoji followed by other markup is now replaced too (only a lone emoji label is kept).
- Still waiting on owner art for tiles/banners: soc, invest, command, exam, academy, career.

## Session 89 (2026-12-13, Claude): section images + consistency fixes
- Owner images in images/source/sections/*.png (from JIRSN_Redtail_Section_Images.zip); built with tools/make_section_banners.py. Banner priority = SECTIONS order (specific keys before ops).
- inject_nav2.py section 7: title, apple title, notes welcome (.nw-cert, filled by nav2Cert), PBQ count text, static heading emoji -> <span class="ui-ic" data-ic>, legacy block aria-hidden. academy_src/patch.py heading uses an icon slot. sw.js comment renamed (no version bump needed).
- Observation for the owner: one built-in note is titled "Professor Messer Course Notes Gap-Fill" (Network+). It is the owner's own note data and was left unchanged.
- Follow-up (session 89): renamed the "Professor Messer Course Notes" built-in note (inject_nav2.py section 8). SEED_TOPIC_RENAMES in hydrateNotes maps old saved titles to the new one so slim saved copies still hydrate. recognition.test.js has a rare random flake (mixed session < 4 types).
- Session 89, later: Study-Bot avatar (inject_nav2.py section 9, botAvatarInit in progress.js, make_bot_avatar.py), depth gradients in nav2.css (body/sidebar/cards; Redtail warm variants; Redtail backdrop filter now grayscale 0.55 + sepia 0.28). sw.js v41.

## Session 90 (2026-12-13, Claude): TALON assistant
- progress.js: talonRole/talonTip/talonInsight/talonActions/talonSearch/talonRender/talonOpen/talonToggle. inject_nav2.py section 10 renames labels, routes mascot click to talonToggle, and routes sgtSay through botSay (silent for isColdRun or form exams). nav2Sync re-renders an open panel.
- Owner said to ignore the browser-tab title suggestion (already "JIRSN CyberSec Academy").

## Session 91 (2026-12-14, Claude): Security Operations Campaigns (Operation Black Feather)
- Pack unpacked to campaigns/black-feather/ (concept.png kept only as reference, not shown). tools/make_campaigns.py builds tools/campaigns/campaign_data.js; tools/campaigns/campaigns.js + campaigns.css are injected by inject_nav2.py section 11 (CAMPAIGNS_JS / CAMPAIGNS_CSS markers). Mode switch + #campaign-area added inside #soc-panel.
- XP keys: cmp:<campaign>:<mission>, cmp:<campaign>:all, cmp:<campaign>:report (progOnce ledger). Badge via campaignBadgeDefs() appended to BADGE_DEFS. TALON via campaignTalonActions().
- Gaps to raise with the owner: the pack's decisions have length tells and some throwaway distractors; storyline/objectives text was taken from the pack's concept board into data/extras.json; mission art is 244x139 (soft when large); answer keys are in the page source (offline, not tamper-proof).

## Session 92 (2026-12-14, Claude): Operations Campaigns immersive UX
- New tab 'campaigns' (tools/campaigns/inject_campaigns_tab.py via inject_nav2.py section 12): button, campaigns-tab, campaigns-panel with #campaign-area, switchTab branch, M_BN_GROUP. nav2.js: label/icon 'flag', first in Operations, in `always`, body.ops-wide toggle in nav2Sync.
- campaigns.js views rewritten: landing, cinematic brief/debrief/exec, 3-panel workstation (cmp-pl/cmp-pc/cmp-pr), mobile tabs (ui.mtab), collapse (ui.hideL/hideR), ui.skipCine, st.briefed/openedTs. Logic functions (grading, XP, storage) unchanged.
- extras.json immersion block (mission art, locations, narrative, debrief lines, organization, adversary reveal rules, competencies, estimatedTime); make_campaigns.py copies '/images/...' paths into images/campaigns/<id>/immersion/.
- Unused on purpose: auth_log_analysis, containment_recovery, data_exfiltration, endpoint_compromise, phishing_email_alert, threat_intelligence (text conflicts with evidence).

## Session 93 (2026-12-14, Claude): JIRSN redesign
- tools/nav2/jirsn.js (JIRSN_START/END block): jxPages (subtitles), jxSync(tab) called from nav2Sync (shared #jx-head at top of #main-inner; hides the panel's matching h2; body.jx-on hides .sec-banner), jxAnalyticsTop/jxWireAnalytics/jxQuizDomain. tools/nav2/jirsn_inject.py (inject_nav2.py section 14) rewires renderDashboard and adds dialog thumbnails. Data Management thumbnail lives in nav2.js dataSheetHtml.
- Not done: per-page "choice" layouts from the preview (they are layout examples only), App Tour thumbnail, optional reward art.


## 2026-12-23: Security+ SY0-801 built, waiting for John's approval (NOT deployed; live index.html unchanged)
- Existing questions tagged: 1,577 fit SY0-801, 143 are SY0-701 only. Hand decisions: `banks/secplus801_overrides.json`; run `node tools/sy0801/tag.js`.
- New: 344 questions (`banks/secplus801_a-g.py`), 10 PBQs (`secplus801_pbqs.py`), 7 notes (`banks/notes/sy0801_notes.py`), official acronym list of 106 (`banks/sy0801_acronyms.py`).
- `python3 tools/sy0801/build_exams.py` writes `banks/secplus801_data.json` (exams 801-805). Rebuilding after a question edit can reshuffle exams, so avoid it once users have taken them.
- Injected as section 18 of `inject_nav2.py`. The version is stored in `cybersec_secplus_v1` ({v, notes}). New visitors get 801; anyone with saved data stays on 701. Attempts carry `ver`.
- Test: `tests/sy0801.test.js`. The other tests that use a fake store now pin SY0-701.
- To deploy after approval: bump sw.js to v51, run ft.sh 1 and 2, update CHANGELOG/README, make the upload folder.

- John approved SY0-801 and it was DEPLOYED 2026-12-23 (sw v51, all tests passed). Next: retire 701 after June 11, 2027; smaller first download; A+ explanations.
