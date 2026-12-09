# Changelog

## 2026-12-09: UI round 13 (Notes filters, flashcard rating, Violet check)
- Notes on phones: the module and tag filters, which sat below the whole note list, now live under the note buttons behind a "▾ Filter by module or tag" toggle. Desktop is unchanged.
- Flashcards: after you flip a card, the Flip button turns into a quieter "↺ Show front" button so the Again/Hard/Good/Easy ratings stand out. The rating buttons are taller with rounder corners.
- Checked Home, Notes, Flashcards and Readiness in the Violet theme; no contrast problems found.

## 2026-12-09: UI round 12 (Notes on phones, Dashboard, cards)
- Fix: on phones, tapping a note opened its editor far below the whole note list (about 16,000 px down), so it looked like nothing happened. The list and the open note are now separate screens: tapping a note opens it at the top with a "← All notes" button, and going back returns to that note in the list. Desktop is unchanged.
- Dashboard empty state: a clearer "Your dashboard starts here" screen with three first steps (Learn, Practise, Test yourself).
- Practice cards (Analyst Training, Recognition, Investigations, SOC Simulator and others) share rounder corners, a subtle top tint, larger titles and full-width buttons on phones.

## 2026-12-09: UI round 11 (badges, headings, goal celebration)
- Every exam-style option (Exam Mode, Academy checkpoints and assessments, Analyst Training, Recognition and the other drills) now shows its letter in a round badge that fills with the accent colour when picked, turns green with the right answer and red on a wrong pick. Option text stays readable instead of turning green or red.
- On phones, section headings are now a large sentence-case title (for example "Investigations (CySA+)") instead of a small all-caps line repeating the top bar. Desktop keeps the HUD style.
- Reaching your daily goal shows a one-time "Daily goal reached" message with confetti (skipped with reduced motion) and a Study-Bot line.
- The option letter no longer carries a trailing full stop; `tests/app-integration.test.js` updated to match.

## 2026-12-09: UI round 10 (quiz screen polish and two answer-checking fixes)
- Quiz answers now look like the exam screen: larger rounded options with a lettered badge, a filled badge for your pick, a green ✓ on the correct answer, a red ✗ on a wrong pick, and the other options dimmed after you submit.
- Fix: after a wrong answer, the correct option is highlighted again. It used to be missed whenever abbreviation meanings were added to the option text.
- Fix: "Practise the N missed" on exam results (added in round 9) passed exam questions whose answer is stored as a list, so right answers could be marked wrong. Quizzes started this way now convert those answers first and skip multi-select items.
- Flashcards: full-width Flip button on phones.

## 2026-12-05: UI round 9 (exam results, light theme)
- Exam results now open with a summary card: the unofficial estimate ring, a pass-line verdict, chips for right, missed, time used (and the time limit on timed exams), average time per question and PBQ points.
- New buttons: "Practise the N missed" (multiple-choice misses as a quiz), "New exam" and "See readiness". The long scoring explanation moved into "How this score is calculated". The review list opens on Missed, with an All filter.
- The official-score disclaimer and banner wording are unchanged.
- Light theme: the Home Continue button, Settings toggles and results filters now use white text on the accent colour for contrast.

## 2026-12-05: UI round 8 (spaced review on Home, shared results header)
- The review queue already scheduled misses with spaced repetition; it's now visible. Home shows a "🔁 N reviews due" chip (tap to start), and Continue switches to "Review missed questions" when 5 or more are due (after a saved exam or an Academy lesson in progress).
- The Quizzes quick start shows "Review · N due" with how many are in the queue, and highlights it when reviews are due.
- Command Quiz, Ports, Attacks, Acronyms, Recognition, Commands & Queries, Sim Command Recognition, Analyst Training and the Help Drill now open their results with the same score ring, verdict and right/missed chips as the main quiz. Six test files were updated for the new wording.

## 2026-12-05: UI round 7 (results and 30-day trend)
- New quiz results screen: score ring and verdict, chips for right, missed, time taken and XP earned, a by-domain breakdown (weakest first), a "Practise the N missed" button that starts a quiz with just those questions, and a Missed/All filter on the review list (Missed shown first).
- Readiness now opens with "Last 30 days": answers, accuracy, active days, change against the previous 30 days, a bar for each day coloured by accuracy, and every objective you practised ranked weakest first with a trend arrow. It reads the existing evidence log, so past answers already count.
- Fix: the Academy no longer appears in the Practice chips, and the bottom bar highlights Learn while you're in it.

## 2026-12-05: UI round 6 (Home hero and Settings)
- Home now opens with a daily-goal ring (XP earned today against your goal), your streak and level, and one big Continue button. Continue resumes, in order: a saved untimed exam, the Academy lesson you're partway through, the next lesson on your pathway (CySA+), or the app's usual recommendation.
- Daily goal of 50, 100, 200 or 300 XP (default 100). XP earned today is tracked from now on; the goal is included in Backup/Restore.
- New Settings sheet (⚙️ in the phone top bar, and "⚙️ Settings" in the sidebar): daily goal, track, abbreviation meanings, theme, text size, compact layout, dyslexia-friendly font, sound, backup/restore, notes import/export and the app tour. It uses the same functions as the sidebar icon row, so both stay in sync.

## 2026-12-05: UI round 5 (app-style navigation on phones)
- New bottom navigation bar on phones and narrow tablets: Home, Learn (Academy), Practice, Exams, Progress. It hides during exams and while the menu is open; tapping the current tab scrolls back to the top.
- Practice and Progress pages get a swipeable row of section chips (for example Quizzes, Flashcards, Acronyms, Recognition, Analyst Training, Investigations, SOC Simulator, CLI Mastery), built from the active track's menu.
- Changing section now starts at the top of the page.
- Buttons give a slight press response on touch screens (off with reduced motion).
- Study-Bot and the Academy's Previous/Next bar sit above the new bar; the floating Focus mode pill is hidden on phones unless Focus mode is on.

## 2026-12-05: UI round 4 (phone layout)
- Academy: section tabs on one swipeable row; lessons numbered inside their cards; pathway buttons in a 2x2 grid; Previous/Next now stays pinned at the bottom of the screen while you read; less-used lesson tools (narration, full screen, summary, print) moved under "More".
- Fixed broken characters in the Academy ("??" icons, a stray replacement character, a duplicated Bookmarks section) and in the planner's Academy step.
- Home: Today's plan buttons sit under their text instead of squeezing it; the "New in this update" card lists the current features.
- Menu drawer: left-aligned, larger nav labels.
- Stat tiles use three columns on phones (two when there are 2 or 4), so no tile sits alone; Investigation levels fit on one row; CLI Mastery and Job Sim filters scroll sideways instead of stacking.
- Text fixes: CLI Mastery no longer mentions SY0-701 on the CySA+ track; Recognition and Investigations intros no longer quote out-of-date counts; Readiness says "no first attempts yet" instead of a stray dash; Windows Event IDs icon replaced with one older iPhones can show.

## 2026-12-05: Odd-process scenario questions
- 15 new original CySA+ exam-pool questions (rev `2026-12-cs4p`, objectives 1.2, 1.3 and 3.2). Each gives EDR, netstat/ss, Sysmon, IDS or Zeek output and asks which process, port or session doesn't fit. Three are Select TWO. Added after comparing the bank with CompTIA's official V4 sample questions, where this pattern was under-represented.
- Question review lists now keep line breaks, so log lines stay on separate lines.
- New test file `tests/cysa-port-anomaly.test.js` (13 checks).

## 2026-12-05: Terminal lab quality and six new labs
- All 58 multiple-choice steps in the original terminal labs rewritten so the correct answer no longer stands out by length or always sits in position A or B.
- Six new CySA+ terminal labs: outbound shell on Linux, web shell drop, SSH key leak review, unexpected local admin, ransomware precursors, dropped file and persistence. Labs now total 46 with 101 command steps.
- The lab quality gate in `tests/academy-phases-4-6.test.js` now covers every lab.

## 2026-12-02: Phase 7 QA
- Fixed answer-length giveaways and throwaway distractors in the internship capstones, SOC shift 7 Tier 2 questions and the new CySA+ terminal labs (33-40); lab answer positions now spread across A-D.
- New test file `tests/academy-phases-4-6.test.js` (28 checks) covering Phases 4-6 features and quality gates.
- New `ACADEMY_SELF_AUDIT.md` with targets, results and known gaps.

## 2026-12-02: CySA+ Academy Phases 4-6
- **Command Center:** added guided, practice and one-try assessment modes; expanded terminal labs from 32 to 40; added a seventh six-alert SOC shift focused on cloud identity, storage exposure, endpoint response, and customer reporting.
- **Mastery and pathways:** added Not started, Introduced, Learning, Practicing, Proficient, Mastered, and Review required states; added Classroom, Accelerated, Career, and Exam cram orders; added Academy-wide notes and a next-lesson recommendation to the CySA+ Study Planner.
- **Internship:** added four original capstones and a downloadable portfolio summary. Each is clearly labelled simulated. No new storage key was added; the existing Academy key migrates additively from v1 to v2.
- **Build and regression:** all 44 test files (915 checks) passed against the rebuilt app; the main script syntax check passed. The app was deployed to `index.html`. Real-browser/mobile review remains outstanding.

## 2026-12-02: CySA+ Academy, Module 20 (all 110 lessons complete)
- **4 supplementary lessons:** reading CySA+ scenario questions by domain; PBQ strategy and time management; a cross-domain case review; a final review plan.
- **Phase 3 is complete:** 20 modules, 110 lessons, all 194 CS0-004 subobjectives taught. Across 764 lesson questions the correct option is the longest in 30%, and answer positions are spread across A-D.
- The course outline now says 'All lessons are built' when the outline is complete.

## 2026-12-02: CySA+ Academy, Module 19 (every subobjective taught)
- **6 new lessons (106 built)** on objective 4.2: declaring and escalating incidents (awareness times, notification examples); executive summaries; communication plans and operational security (out-of-band channels); post-incident reports; shift handover and internal threat intelligence reports; SOC metrics (FP/TP rates, MTTD, MTTR, phishing click and report rates).
- **All 194 CS0-004 subobjectives now have at least one lesson.**

## 2026-12-02: CySA+ Academy, Module 18
- **5 new lessons (100 built)** on objective 4.1, vulnerability reporting: scan reports and compliance findings; risk scorecards and KPIs; action plans, dependencies and escalation; remediation inhibitors (contractual, governance, business interruption, degraded functionality, legacy, patch availability); stakeholders and communication.
- **Objective 4.1 is now fully taught.** `patch.py` now prevents a lesson's assessment from ending up with every answer in the same position after shuffling.

## 2026-12-02: CySA+ Academy, Module 17 (Domain 3 complete)
- **7 new lessons (95 built)** on objective 3.3 evidence and recovery: chain of custody and legal hold; data integrity and preservation (order of volatility, write blockers, SHA-256); isolation and release criteria; remediation, restoration and verification; root cause analysis (5 Whys, fishbone, fault tree); corrective actions (SMART, verification); the forensic workflow end to end (NIST SP 800-86, Volatility, KAPE, Autopsy).
- **The whole Incident Response and Management domain (objectives 3.1-3.3, 24% of the exam) is now taught.**

## 2026-12-02: CySA+ Academy, Module 16
- **6 new lessons (88 built)** on objective 3.3 techniques: IR plans, communication plans, playbooks and roles (incident commander, scribe); tabletop and simulation exercises; log collection, correlation, enrichment and notifications; incident triage and prioritization; timelines (Plaso super timelines), severity and impact; functional and hierarchical escalation.

## 2026-12-02: CySA+ Academy, Module 15
- **6 new lessons (82 built)** on objective 3.2, the incident response process: preparation (plans, team, jump kit, out-of-band communications); detection and analysis (precursors vs indicators, scoping, NIST impact categories); containment strategies; eradication (footholds, clean vs rebuild, krbtgt resets, coordinated eviction); recovery (RTO/RPO, clean restore points, verification); post-incident activity (blameless lessons learned, owned actions).
- **Objective 3.2 is now fully taught.**

## 2026-12-02: CySA+ Academy, Module 14
- **4 new lessons (76 built)** on objective 3.1: the Cyber Kill Chain (stages, courses of action, limits); the Diamond Model (features, meta-features, pivoting); MITRE ATT&CK in practice (structure, 14 Enterprise tactics, mapping incidents and detections); OSSTMM and OWASP testing guides (WSTG, ASVS, MASVS/MASTG).

## 2026-12-02: CySA+ Academy, Module 13 (Domain 2 complete)
- **5 new lessons (72 built)** on objective 2.4: control types and functions; risk appetite, inherent and residual risk, the four risk strategies and SLE/ALE; policies, governance, SLIs/SLOs/SLAs; SAST, DAST and OWASP SAMM; supply chain security with SCA, SBOM (SPDX, CycloneDX) and VEX.
- **The whole Vulnerability Management domain (objectives 2.1-2.4, 26% of the exam) is now taught.**

## 2026-12-02: CySA+ Academy, Module 12
- **4 new lessons (67 built)** on objective 2.3 mitigation: patching and configuration management (lifecycle, rings, drift, emergency patches); exceptions and compensating controls (process, PCI DSS criteria); secure coding and web vulnerabilities (SQLi, XSS types, traversal, LFI, RFI, SSRF, deserialization, command injection, with fixes); validating remediation.
- **Objective 2.3 is now fully taught** (16/16).

## 2026-12-02: CySA+ Academy, Module 11 complete
- **5 new lessons (63 built)** on objective 2.3, risk-based prioritization: CVSS metrics in depth (v3.1 base, temporal and environmental; v4.0 changes); context (exposure, asset value, verifying isolation); false positives and false negatives in prioritization; zero-days, patch availability, EOL systems and attack surface management; building a defensible priority list (tiers, CISA SSVC, SLAs, risk acceptance).

## 2026-12-02: CySA+ Academy, Module 10
- **6 new lessons (58 built)** on objective 2.2, reading tool output: Nmap port states, versions and NSE, plus Masscan and Angry IP Scanner; vulnerability scanner reports (Nessus plugins, OpenVAS QoD, Nuclei templates, evidence lines, grouping by solution); web application scanners (Burp, ZAP, Nikto; crawl, passive and active modes); cloud assessment (ScoutSuite, Prowler, Trivy, Checkov); Metasploit, Atomic Red Team, Caldera, Maltego and Recon-ng; validating true and false results.
- **Objective 2.2 is now fully taught.**

## 2026-12-02: CySA+ Academy, Module 9
- **5 new lessons (52 built)** on objective 2.1, scanning strategy: asset inventory and discovery (Nmap -sn/-sV/-O, passive fingerprinting); planning scans around operations and segmentation; internal vs external, credentialed vs non-credentialed, agent vs agentless; passive scanning and fragile OT/medical systems; baselines (CIS, STIGs) and regulatory scanning (PCI DSS 11.3, ASVs, ISO 27001/27002).
- `academy_src/qcheck.py` now also reports the share of questions where the correct option is longest.

## 2026-12-02: CySA+ Academy, Module 8 (Domain 1 complete)
- **5 new lessons (47 built)** on objectives 1.5 and 1.6: playbooks, runbooks and standardization; SOAR, APIs, webhooks and infrastructure as code; enrichment, tuning and dashboards; AI use cases in the SOC; AI risks (hallucinations, data exposure, model poisoning, prompt injection) and governance.
- **The whole Security Operations domain (objectives 1.1-1.6, 34% of the exam) is now taught.**

## 2026-12-02: CySA+ Academy, Module 7
- **6 new lessons (42 built)** on objective 1.4: threat actors and TTPs (APT, insider types, attribution); intelligence sources and confidence (OSINT, closed source, STIX/TAXII, TLP 2.0); IoCs and the Pyramid of Pain; STRIDE, threat mapping and ATT&CK heat maps; hypothesis-driven threat hunting (stacking, baselining); cyber deception (honeypots, honeyfiles, honeytokens).
- **Objectives 1.1-1.4 are now fully taught.** Correct-answer length balance improved to 40% across all lesson questions.

## 2026-12-01: CySA+ Academy, Module 6
- **8 new lessons (36 built)** on objective 1.3, the analyst's toolkit: SIEM searching and correlation (SPL and KQL, distinct counts, UEBA); EDR and XDR (Sysmon IDs, isolation, MDM data); Wireshark and tcpdump (BPF vs display filters, Export Objects); Snort, Suricata and Zeek (rule anatomy, IDS vs IPS, Zeek logs and uid pivots); reputation lookups and threat intel platforms (hash search vs upload OPSEC); sandboxes, strings and YARA; regular expressions and CyberChef decoding; scripting and data formats (jq, PowerShell, reverse shells and download cradles).
- **Objectives 1.1, 1.2 and 1.3 are now fully taught.**

## 2026-12-01: CySA+ Academy, Module 5
- **7 new lessons (28 built)** on objective 1.2, indicators of malicious activity: network indicators (rogue devices, scans, beaconing, DNS tunneling, unexpected ports); host indicators (LOLBins, process chains, persistence events, resource hijacking); file system and configuration changes (FIM, ransomware precursors, web shells, Defender and firewall tampering); application and cloud anomalies; identity indicators (spraying vs stuffing, impossible travel, takeover signs); email and social engineering (BEC, headers, SPF/DKIM/DMARC, lookalike domains, shortened links); data exfiltration patterns.
- **Objective 1.2 is now fully taught** (all 20 subobjectives).

## 2026-12-01: CySA+ Academy, Module 4
- **5 new lessons (21 built):** authentication and authorization (phishing-resistant MFA, SAML/OAuth/OIDC, Kerberos attacks, RBAC/ABAC); PAM, secrets and just-in-time access (LAPS, tiering, privileged group events); zero trust, ZTNA and SASE (NIST SP 800-207 components); encryption techniques (data states, TLS findings, analyzing encrypted traffic with JA3/JA4 and beaconing); data protection, DLP and MDM/UEM.
- **Objective 1.1 is now fully taught** (all 23 subobjectives).
- Weak distractors in three Module 3 questions were replaced with plausible ones.

## 2026-12-01: CySA+ Academy, Module 3
- **6 new lessons (16 built):** OS hardening, critical files and the normal process tree; virtualization and the hypervisor boundary; containers and Kubernetes; cloud native, serverless and hybrid cloud; APIs as an attack surface (OWASP API Top 10); OT, ICS and SCADA (Purdue model, industrial protocols).
- **Handoff for other AI agents:** `AGENTS.md` (rules, build and test commands, lesson schema) and `HANDOFF_LOG.md` (session log). New helpers in `academy_src/`: `build.py`, `qcheck.py`, `applyfix.py`, `subs.py`, `registry_dump.js`.

## 2026-12-01: CySA+ Academy, Modules 1 and 2
- **9 new lessons** (10 built in total):
  - **Module 1, Orientation:**
    - SOC tiers and roles
    - Alert to incident: TP/FP/benign TP/FN
    - Reading evidence
    - How scenario questions are built
  - **Module 2, Logging foundations:**
    - Ingestion
    - Configuration and verbosity
    - Time synchronization
    - Integrity, security and retention
    - Windows, Linux and cloud log formats
- **Lesson structure:** each lesson has 12-13 slides with instructor notes, an interactive diagram or comparison table, a step-by-step demonstration, checkpoints with alternative scenarios, a scenario exercise and a 5-question assessment.
- **Answer quality:**
  - Lesson questions (including the sample lesson's) were reviewed for throwaway distractors and length giveaways, and 47 option sets were rewritten.
  - Answer positions are now spread across A-D.
  - New checks in `tests/academy.test.js` enforce both.
- **Fix:** diagram labels containing `<` or `&` (such as `<PRI>`) now display correctly.
- **Lesson sources** now live in `academy_src/`, so the Academy can be rebuilt and extended from the repo.

## 2026-12-01: CySA+ Academy, Phase 1 and sample lesson
- **New 🎓 CySA+ Academy tab (JIRSN Cyber Academy)**, first in the CySA+ Learn group.
  - Course outline: 20 modules and 110 planned lessons across the 4 domains, with links to existing practice for each module's objectives.
  - Slide player: previous and next, slide thumbnails, full screen, keyboard keys, swipe, progress bar, resume where you left off, instructor notes, narration with speed control, bookmarks, personal notes per slide, interactive diagrams, step-by-step demonstrations, checkpoints with hints and alternative scenarios, an ordering exercise, a lesson assessment, summary download, print view and a reduced-motion setting.
  - Key callouts library (MUST KNOW, EXAM FOCUS, COMMON MISTAKE and more), lesson search, and an objective registry with a JSON download.
- **Sample lesson:** M11 "CVSS, EPSS and KEV: three signals, one decision" (objective 2.3, 15 slides).
- **Objectives re-verified** against comptia.org on 2026-12-01. New docs: `ACADEMY_AUDIT.md`, `ACADEMY_PLAN.md`, `ACADEMY_PROGRESS.md`, `ACADEMY_OBJECTIVES.json`. New test: `tests/academy.test.js`.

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
