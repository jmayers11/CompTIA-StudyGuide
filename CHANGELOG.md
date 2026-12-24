# Changelog







## 2026-12-23 — CompTIA Security+ SY0-801
- Security+ now has two exam versions, SY0-801 and SY0-701. Choose on Practice Exams or in Settings. New visitors start on 801; anyone with saved data stays on 701. Each version keeps its own exam history.
- 1,921 questions for 801 (1,577 existing, 344 new), 5 practice exams that rise to Gauntlet level, 10 new PBQs, 7 notes, the official 106 acronyms, and readiness for all 27 objectives. SY0-701 content is unchanged.
- Code: tools/sy0801/, banks/secplus801_*. Saved in cybersec_secplus_v1. Tests: tests/sy0801.test.js. sw.js v51.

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

## 2026-12-14 (evening, 4): JIRSN redesign integrated
- Every section except Home and Operations Campaigns now opens with a JIRSN page header: title, a short subtitle and the section's artwork on the right 30% (assets/jirsn/headers). The section's old heading becomes a small context line under the title (so track-specific details such as "(CySA+)" stay visible) and the older photo banners are hidden on those pages.
- Progress Analytics follows the new layout using the existing calculations: four lifetime KPIs (overall accuracy, average exam score labelled as an unofficial estimate, exams passed, questions to review), "This week: accuracy by domain" shown separately from lifetime accuracy, and a Recommended practice card for the weakest domain that opens the quiz builder with only that domain selected. The recommendation is hidden when there are no results this week. The heatmap, score trends, rank ladder, achievements, radar, lifetime accuracy by domain, recent activity, activity log and Refresh all stay; the old gauges and stat tiles moved into an "Additional study metrics" section.
- Settings, Data Management, Keyboard Shortcuts and the Binary/Decimal reference show their JIRSN card art as a small thumbnail.
- The design preview (index.html, pages.js, style.css) is kept for reference in assets/jirsn/source and is not loaded by the app. Raven, medal and diamond artwork are copied but not used yet (optional rewards). All artwork is cached offline (sw.js v44). New test: tests/jirsn.test.js (10 checks).

## 2026-12-14 (evening, 3): Home shortcut tiles removed
- The eight shortcut tiles at the bottom of Home (Notes, Flashcards, Quizzes, Exam Mode, Recon Ops, Dashboard, Readiness, Cram Sheet) are hidden because the sidebar already links to every section; they also overflowed the right column on wide screens. The element stays in the page (hidden) so nothing else breaks.

## 2026-12-14 (evening, 2): wide Home on desktop
- On screens 1200 px and wider, Home uses the same wide workspace as the operations pages (up to 1360 px): a shorter hero, the four training tiles in one row, and two columns below (mission, what's new, daily challenge and weekly recap on the left; exam countdown, knowledge briefing, status board and activity log on the right). Phones and narrow windows keep the single-column order. Source: tools/nav2/home_wide.py (inject_nav2.py section 13) and nav2.css.

## 2026-12-14 (evening): Operations Campaigns — immersive workspace
- Operations Campaigns now has its own sidebar page under Operations · Apply (first item), separate from SOC shifts; the SOC page links to it. Operational pages (campaigns, SOC, investigations, labs, drills, readiness, analytics) use up to 1360 px on large screens; lessons and notes keep their narrower reading width.
- Campaign landing: the cinematic campaign art, difficulty, mission count, estimated time, XP available, a completion ring, Begin Operation / Resume Operation, live stats, a mission timeline with locked, available, completed and mastered states (mastered = 100/100 without a hint), analyst competency bars, achievements, a fictional organization profile and an adversary dossier that reveals the symbol after mission 4 and the full profile after mission 5.
- Cinematic mission briefings (location, scene art, TALON's operations avatar and a narrative line; skippable, with "skip briefings from now on"), mission completion screens with an after-action report (what went well, what to improve with the reason for each missed decision, evidence, attempts, time, hint use) and earned achievements, and an executive debrief after mission 8 that leads into the final report.
- Three-panel mission workstation: briefing, objectives, live progress and status on the left; evidence viewer with source filters (email, authentication, endpoint, network and data, intelligence, case), an evidence correlation board that highlights shared hosts, accounts and addresses, and the decisions in the centre; TALON guidance and hint, case notebook, collected evidence, indicators of compromise and an investigation timeline (all built from the evidence you marked, across missions) on the right. Side panels collapse on desktop; on phones and narrow windows the panels become Briefing / Investigate / Case file tabs.
- Artwork: owner's immersion pack in images/source/operations/black-feather/ plus the Rivershore HQ night image; each mission has its own scene. Images that show logs, figures or reports (for example "4.8 GB", "High (85%)") are not used, because they conflict with the mission evidence. Non-hero art is lazy-loaded; all used art is cached offline (sw.js v43). Animations respect reduced motion.
- Scoring, evidence, XP, rewards and saved progress are unchanged. Tests: campaigns.test.js now 39 checks.

## 2026-12-14 (later): Operation Black Feather v2 — rewritten decisions, rising difficulty
- All decisions and evidence were rewritten as a realistic, continuous case (look-alike invoice domain, MFA push fatigue, inbox-rule hiding, a script loader with scheduled-task persistence, a stolen service account, staged data and an upload to the C2, a second infected PC, legal and comms pressure).
- Difficulty climbs: missions 1-2 (Foundation) have 2-3 decisions, 5-6 evidence lines and 2 key lines; missions 3-4 (Intermediate) 3 decisions and 3 key lines; missions 5-7 (Advanced) 4 decisions; mission 8 (Capstone) 5 decisions and 4 key lines among 8. Every mission still totals 100 points and passes at 70.
- New select-all decisions from mission 2 on, with partial credit: each correct pick earns its share, each wrong pick takes one away, full marks only for exactly the right set.
- Every option is plausible and options are balanced in length (no correct answer is the uniquely longest); feedback explains why each wrong choice is wrong. Decoy evidence lines (approved jobs, normal sign-ins, streaming traffic, unverified forum claims) must be told apart from real signals. Mission-specific TALON hints.
- Mission headers show the number of decisions, evidence lines and key lines to find. Content source: campaigns/black-feather/data/build_content.py (previous version kept in backups/campaign_black-feather_v1). Tests: campaigns.test.js now 27 checks, including the difficulty curve, select-all scoring and the length check.

## 2026-12-14: Security Operations Campaigns — Operation Black Feather
- SOC Simulator now has two modes: SOC shifts and Security Operations Campaigns. Operation Black Feather (from the owner's campaign pack) is the first campaign: eight connected missions at the fictional Rivershore Technologies.
- Landing page: campaign art, overview, storyline, objectives, rewards, campaign stats (missions, XP, average best score, key evidence found, first-try passes, TALON-assisted attempts) and an interactive mission map with locked, current and completed missions.
- Missions: synthetic evidence viewer (key=value chips), mark the key evidence lines, two scored analyst decisions (options shuffled per attempt), a written finding per mission, and a whole-campaign notebook. Evidence you marked and your findings carry into every later mission as the case file.
- Rules follow the pack README: 70/100 plus all required evidence to pass and unlock the next mission, free retries, feedback after submission, TALON hints mark the attempt as assisted, 500 XP once per mission, 500 for finishing and 500 for a self-reviewed report scoring 80/100 or more (5,000 total). Badge "Black Feather Defender" and the title "Campaign Response Analyst" on completion.
- Final incident report: the pack's template sections, helpers that insert your evidence timeline, findings and evidence register, a five-criterion self-assessment (clearly labelled, not automated grading), and export as Markdown or print/PDF.
- TALON offers "Continue Operation Black Feather" and a hint for the open mission.
- Campaign results are stored in cybersec_campaigns_v1 (backed up) and never affect certification readiness or the evidence log. New campaigns can be added by dropping a pack into campaigns/<id>/ and running tools/make_campaigns.py (see CAMPAIGNS.md). sw.js v42 caches the campaign art. New test: tests/campaigns.test.js (24 checks).

## 2026-12-13 (late night, 9): PBQ count wording
- Removed the last "3-5 PBQs" claim (a code comment in the page source). The only remaining PBQ counts describe this app's own practice exams (for example "86 questions + 4 PBQs"), which are accurate.

## 2026-12-13 (late night, 8): TALON training assistant
- Study-Bot and Sgt. Byte are now one assistant, TALON. Clicking the hawk opens a panel: a greeting by rank, one insight from your own results (strongest and weakest domain from recent full exams, or from first-attempt answers), a module-specific role and tip (training advisor, cybersecurity instructor, supervising analyst, investigation mentor, technical instructor, performance analyst, career development advisor), and up to five recommended actions that run real steps (continue training, Today's mission items, Exam Readiness, search).
- "Ask TALON" answers from the app's own material on this device: the acronym list, quick-recall cards and the active course's lessons, with a link into full search for notes, questions and PBQs. No AI service is called and nothing is made up; unmatched questions say so.
- TALON stays offline while an exam is in progress, and the exam proctor lines are silent during Cold Runs and fixed practice exams.
- Escape closes the panel; it re-targets itself when you change sections. New test: tests/talon.test.js (9 checks).

## 2026-12-13 (late night, 7): hawk Study-Bot + depth gradients
- Study-Bot's corner button is now the owner's red-tailed hawk badge (headset, red ring) with a soft red glow; mood colors show as a ring around it. Keyboard users can open it with Enter or Space. If the image is missing it falls back to the robot emoji. Source: images/source/bot-hawk.png; tools/make_bot_avatar.py writes images/bot-hawk-128.webp and -256.webp; sw.js v41 caches both.
- Dark themes get gentle depth: charcoal-to-black page gradients with a faint accent glow, and cards that fade from a lighter top edge to a darker base. Redtail adds warm crimson and ember tones to the page, sidebar, cards and the server-room backdrop for a more rustic look. Theme colors themselves are unchanged; the light theme is untouched.

## 2026-12-13 (late night, 6): built-in note renamed
- The built-in Network+ note "PoE Power Modes, Ethernet Frame Fields & Fiber Optics Math" no longer names a third-party course in its title or module. Saved copies are renamed automatically on load and keep their text; nothing else changes. New test: tests/note-rename.test.js (4 checks).
- Known flaky check: tests/recognition.test.js "mixed session spans several types" can fail rarely because the session is random; it passed on re-run.

## 2026-12-13 (late night, 5): Redtail section images + consistency fixes
- Six owner-supplied section images (soc, invest, command, exam, academy, career; 1600x900, no watermarks) now drive the four Home tiles and the banners for SOC Simulator, Investigations, Command Line Lab and Commands & Queries, Practice Exams, Academy and Career Prep. Other Operations pages keep the analyst-console hawk banner. The Academy banner puts its title on the right because the hawk sits on the left.
- Browser tab and iOS home-screen titles now read "JIRSN CyberSec Academy" / "JIRSN CyberSec" (was "CyberSec Notes").
- The Notes welcome message names the active certification instead of always saying Network+.
- Exam Mode no longer claims a fixed "3-5 PBQs": CompTIA publishes no fixed PBQ count.
- The hidden original sidebar controls (kept because scripts, shortcuts and tests use their IDs) are now also aria-hidden and commented in the page source; their visible versions are in System and Data Management.
- Panel headings in the page source use icon slots instead of leading emoji, so the page reads cleanly even before scripts run; note titles in the Notes list use an icon too.

## 2026-12-13 (late night, 4): design system round 2
- Tables (SOC queue, readiness and practice-exam tables, exposure, coverage, attack comparisons, cram tables, lesson tables) share one style: framed with rounded corners, small uppercase column headers, roomier rows, row highlight on hover.
- Charts use the app font for labels and legends.
- In-session screens: investigation and command drills use a wider column; drill, SOC and case headers are bolder with icons; the Focus Mode button matches the other buttons.
- Card titles that started with an emoji (investigation cases, SOC shifts, drills, labs, daily challenge, cram domains, collapsible "How these are calculated" sections and others) now show a Lucide icon instead.

## 2026-12-13 (late night, 3): Home landing redesign
- Home now opens like the owner's concept: the red-tailed hawk banner as an image card with "Redtail · Training environment / Your mission continues. / Detect. Analyze. Respond. Certify." underneath, then four image tiles — SOC Operations, Investigations, Command Center (Commands & Queries on CySA+, Command Line Lab elsewhere) and Certification Center — then the command center.
- Tiles use the owner's art: images/source/sections/<soc|invest|command|exam>.* become images/sections/<key>-tile.webp via tools/make_section_banners.py. SOC uses the Operations hawk art until a dedicated image is added; the other three use a tinted crop of the server-room photo with the section icon.
- The concept's watermarked third-party photos were not used.

## 2026-12-13 (late night, 2): three pillars and design system round 1
- Sidebar regrouped into three pillars: Workspace (Dashboard, Progress Analytics); Academy · Learn (Academy, Study Notes, Flashcards, Acronym Library, Cram Sheets, Ports & Protocols, Binary/Decimal Reference, Study Planner); Operations · Apply (SOC Simulator, Investigations, Log Analysis, Command Line Lab, Commands & Queries, Recognition Drills, Recon Ops, Job Simulations, Attack Comparisons); Certification · Validate (Practice Exams, Practice Quizzes, Exam Readiness); then Career and System. Nothing was removed; tools outside the active track still go to More Tools.
- Operations banner: the owner's analyst-console hawk image heads every Operations page (images/source/sections/ops.jpg, built to images/sections/ops-1400.webp and ops-720.webp).
- Shared design tokens (type scale, radii, spacing, icon sizes, elevation, focus ring) now drive buttons, cards, form fields, dialogs and toasts. Buttons are a consistent 36px with a visible keyboard focus ring; cards share one radius and shadow; toasts use the regular font.
- Leading emoji in page and card headings, buttons and Today's mission are replaced with Lucide icons (or removed when there is no good match). Emoji-only buttons keep their emoji as their label.
- Round 2 (next): tables, charts and in-session screens (exam, SOC shifts, investigations, labs).

## 2026-12-13 (late night): command center, analyst ranks, mastery-based XP
- Home opens with a command center under the hawk banner: your rank insignia and "Welcome back, <rank>", XP to the next level, and five KPIs for the active certification (exam readiness, accuracy on never-seen questions, average practice score of the last 5 full exams, study streak, practice exams passed). A large Continue training button and a compact daily-goal bar sit below. Scores and readiness are labelled as practice estimates, not official CompTIA results.
- "Today's plan" is now "Today's mission". It puts a close exam date (within 14 days) and overdue reviews first, and for non-CySA+ tracks adds your weakest domain from recent full exams.
- Six analyst ranks by level: Recruit (1-4), Junior Analyst (5-9), SOC Analyst (10-19), Threat Hunter (20-29), Incident Commander (30-39), Redtail Elite (40+), each with a shield insignia (one pip per tier). Shown in the sidebar footer, on Home and as a rank ladder in Progress Analytics.
- XP now rewards demonstrated learning. About 4 XP per question right on the first try (5 for exams, SOC shifts and investigations, scaled by PBQ partial credit); 6 XP once for fixing a question you had missed; 1 XP for a repeat correct answer (max 25 a day); nothing for wrong answers. Small capped bonuses for finishing quizzes (5, max 30 a day) and exams (25, max 75 a day), plus 50 once per exam form the first time you pass it. Flashcards pay only when the card is new or due (max 40 a day). Recon Ops and Job Sim phases, decisions and career checklist items pay once each, and a wrong decision pays nothing. XP earned before this change is kept.
- Nine new mastery badges (Baseline Established, Cold Run Cleared, PBQ Operator, Domain Specialist, Full Spectrum, Misconceptions Cleared, Analyst in the Loop, Academy Scholar, 30-Day Discipline) join the original eight. Badges use Lucide icons with descriptions, and a badge once earned stays earned.
- Visual consistency: page headings and buttons use the regular sans font in sentence case, the corner-bracket decorations and the arrow markers before headings are gone, and button press effects are calmer. The dark palette is unchanged.
- Section banners: tools/make_section_banners.py turns your own images in images/source/sections/ (academy, soc, invest, command, exam, career) into slim banners. A banner appears only for sections that have an image; none yet.
- Sidebar footer drops its duplicate Settings/Data buttons (they are in the System section); Settings drops its duplicate app-tour button. The daily-goal hint now states the new XP rates.
- New storage key cybersec_xpl_v1 (once-only awards and daily caps) is in backups and storage repair. Sources: tools/nav2/progress.js and nav2.css, applied by tools/inject_nav2.py. New test: tests/progression.test.js (22 checks); nav2 and ux tests updated for the new ranks and heading.

## 2026-12-13 (late night): server-room background
- Dark themes (Dark, Violet, Redtail) now show a darkened server-corridor image behind the main area; Redtail gets a desaturated version and Violet a tinted one. Light theme is unchanged.
- Settings > Appearance > Background image turns it off (saved as cybersec_bg_v1, included in backups). Images: images/bg-server-1376.webp and -900.webp (phones), cached offline; sw.js v40.

## 2026-12-13 (night): JIRSN CyberSec Academy sidebar redesign
- New 260px sidebar: JIRSN emblem and branding, system status, a compact certification selector (replaces Switch Track), a Ctrl+K quick-search field, and collapsible sections — Workspace, Knowledge Center, Training Operations, Reference Library, More Tools (tools not central to the active track) and System. Choices are remembered.
- Collapsible 64px icon rail with tooltips; remembered. Lucide icons replace the emoji in the sidebar, phone top bar and bottom bar. 38px rows, subtle hover, accent bar on the current page, visible keyboard focus.
- Footer: level, analyst rank (display-only, from your level) and XP toward the next level, with Settings and Data Management buttons.
- Data Management: one dialog for backup, restore, export and import, with a storage summary. Settings gains an Appearance group and a Redtail theme (crimson, gunmetal, charcoal, muted silver).
- Each section's own controls (notes list, planner form, cram options, refresh buttons) now sit in the main area; Notes and Planner use a side column on wide screens.
- Thinner, quieter scrollbars and fainter scanlines. Every feature stays reachable on every track; no progress or settings change. PBQ Simulator was not added because there is no standalone PBQ mode yet (PBQs run inside Exam Mode).
- Sources: tools/nav2/nav2.css and nav2.js, applied by tools/inject_nav2.py. New test: tests/nav2.test.js (27 checks); three tests updated for the new mobile titles.

## 2026-12-13 (later): Sentinel Hawk branding
- Home now opens with a banner of the owner's Sentinel Hawk image ("JIRSN CyberSec Academy — Detect. Analyze. Respond. Certify."). If the image file is missing, only the text shows.
- Launch screen: the full hawk fills the screen as one continuous image (head at the top), with the unchanged boot animation in a dark glass panel at the bottom.
- iPhone/iPad launch screens (14 common portrait sizes) show the same full-height hawk with the title over a dark fade at the bottom.
- Source image: images/source/sentinel-hawk.png. tools/make_brand_images.py builds the WebP banner/boot images and the JPEG launch screens; tools/inject_brand.py adds the markup to the build base. sw.js v39 caches the banner and boot images best-effort. New test: tests/brand-images.test.js (8 checks).

## 2026-12-13: Installable app with its own icon
- The app can now be installed from the GitHub Pages site (Edge/Chrome "Install app" on Windows; "Add to Home Screen" on iPhone/iPad): own window, desktop/Start-menu/home-screen icon, offline after first load.
- App icon: the owner's Cyber Hawk Shield emblem (icons/source/cyber-hawk-shield.png). tools/make_app_icon.py builds 512, 192, maskable 512 (inside the round safe zone), Apple 180, favicons and a small SVG wrapper from it.
- manifest.webmanifest added; head tags added through tools/inject_pwa.py (build base). sw.js v37 caches the manifest and icons best-effort, so a missing icon can't break offline use. New test: tests/pwa-install.test.js (13 checks).

## 2026-12-12 (late): Quick Recall flashcard deck
- New Flashcards source, "⚡ Quick Recall": 128 original one-line cards, mostly Security+ carry-over facts CySA+ still asks (control types, policies vs standards, risk responses, laws and notice deadlines, federation, cloud models, email authentication, frameworks, Windows Event IDs and logon types, ports, Nmap flags, SCAP/CVSS/EPSS, sanitization, order of volatility) plus CySA+ tool details (secpol.msc, services.msc, resmon, PRTG, Recon-ng, Fagan and over-the-shoulder reviews).
- Cards are tagged by CySA+ domain, use the existing spaced-repetition ratings and appear in "Due for Review". No new storage key. Source buttons now wrap two per row on phones.
- Deck source: banks/recall_cards.py, applied by tools/inject_recall_cards.py (edits the build base). New test: tests/recall-cards.test.js (13 checks).

## 2026-12-12 (night): CySA+ distractor review, exams 1-13 and 21-22
- All 1,215 items in the standard and toolkit practice exams read in context; 373 revised (banks/qa_fixes/cysa_d08..d22.py): joke or wrong-domain options replaced with plausible analyst mistakes, explanations cover every option. Exam 22 needed no changes.
- No answer keys changed. Per-exam length cues rebalanced (exams 6, 9, 12, 20); every exam is now within all per-exam strategy limits.

## 2026-12-12 (evening): CySA+ distractor review, exams 14-20
- All 567 multiple-choice items in the Advanced, Validation and Gauntlet exams read in context; 165 revised (banks/qa_fixes/cysa_d01..d07.py) so every wrong option is a specific, plausible mistake, with explanations covering each option.
- 7 stems or exhibits gained the fact needed for one defensible answer (two cloud-VM evidence questions, Prowler priority, a hunt data-source list, a timeline-source list, an exposed-key exhibit, a sandbox-upload option set). No answer keys changed in these exams.
- Gauntlet trap tags kept accurate (replacements use the same trap type).
- Fix layer extended: distractor-review entries may also carry a stem, explanation and trap tags; key changes require a written reason (keyfix), enforced by tests. New audit mode: --screen.

## 2026-12-12 (later): CySA+ QA follow-up
- Second review of the 188 exam rewrites: 3 too-defensible distractors replaced, 10 explanations updated to match the current options.
- Live check on the published site at phone width: PBQ order holds through Back, refresh and resume; answers persist; new attempts reshuffle. Found and fixed: scale-type dropdowns (times, numbers, severities) kept their authored order; they are now always shown sorted.
- 108 more CySA+ items outside the practice exams edited (299 in total); two keys corrected for accuracy (Server 2003 forest trusts; AD FS in Server 2003 R2) and one ambiguous distractor replaced (Conti CVEs).
- Tighter statistical limits in tests/qa-option-fixes (22 checks), including pooled limits; qa-randomization now 29 checks.

## 2026-12-12: Psychometric QA audit, part 1 (answer order and CySA+ length cues)
- PBQ dropdowns (config PBQs, 585 dropdowns) are now shuffled per attempt. The correct answer used to be listed first 39% of the time (chance 25%). Shared answer pools keep one order per PBQ, numeric/duration/severity scales keep their natural order, grading is by value, and the order is saved with the attempt so back/forward, refresh and resume show the same order. A new attempt gets a new order. The placeholder now reads "Select an answer…" and never counts as an answer.
- Evidence PBQs in "pick the items" mode (18 PBQs) now shuffle their items; the first item used to be correct every time. Grading follows the items, not their positions.
- Answer order is now shuffled in the places that still showed authored order: quiz entry points (copies are shuffled; the bank is never changed), missed-question review (replaced a biased sort with Fisher-Yates), daily challenge (stable for the day), Academy checks and assessments, terminal-lab and terminal-PBQ choice steps, recon interpretation and job-simulator decisions (the last two had the correct answer first 100% and 96% of the time).
- CySA+ length cues: 188 questions in the 22 practice exams had their answer options edited (banks/qa_fixes/cysa_b01..b12.py) so the correct answer no longer tends to be the longest one. Exam rates of "correct answer is uniquely longest" went from 19-51% to 17-30%; the pooled "always pick the longest" strategy fell from 37.5% to 28.0% (chance about 24%), without creating a "pick the shortest" cue (24.3%). Stems, keys, IDs, exam membership and trap tags are unchanged; weak distractors were replaced with plausible ones.
- New tools: tools/qa_audit.js (metrics, strategy simulations, editor dump/rank modes), tools/inject_qa_fixes.py, tools/qa_fix_review.js. New tests: qa-randomization (26 checks, 10,000-run simulations) and qa-option-fixes (11 checks). QA_AUDIT_CHECKLIST.md tracks the remaining banks.

## 2026-12-11 (later): CySA+ exams now ~60% evidence-based
- Exams 1-15 and 19-20: 51-55 of 81 questions (63-65%) now show their evidence as an exhibit, weighted by domain (Security Operations ~70%, Vulnerability Management ~60%, Incident Response ~70%, Reporting ~35%).
- Validation exams 16-18 stay near the real exam's ratio (37-38 of 81, ~46%), so they still work as a realistic readiness check.
- 991 questions rewritten in total (banks/cysa_exhibits_e*.py, including the round-2 *_e??b.py files). IDs, exam membership and progress are unchanged.
- Answer-key read-through of all 1,620 questions in exams 1-20: no further wrong keys found beyond the three fixed earlier. Throwaway options were replaced on two items (#17dwwtt22, #bez7ia2e; the latter is now a 6-option Select TWO).
- Test changes: cysa-exhibits checks the new ratios. cysa-new-exams now compares Advanced and Standard wordiness on the scenario wording plus options rather than raw stem length, because exhibits now appear in both profiles.

## 2026-12-11: CySA+ exams 1-20 now show their evidence (CompTIA sample style)
- Compared against CompTIA's 10 official CS0-004 sample questions: about 40-50% of those put a log, table or list in front of you, while exams 1-20 did so in 1-8% of questions. 481 questions across exams 1-20 (24-25 per exam, 30%) were rewritten so the evidence appears as an exhibit, such as SIEM events, Sysmon/EDR records, Nmap/Nessus/Nikto output, packet lines, headers, CVSS vectors, risk worksheets, metrics tables and timelines. The exam screen shows exhibits in a monospace box that scrolls sideways on phones.
- 14 questions became 6-option "Select TWO" items, like CompTIA's own sample.
- Question IDs, exam membership and progress are unchanged. Rewrites live in banks/cysa_exhibits_e01-e20.py and are applied at load time, keyed by the original ID. Gauntlet trap tags are kept because those options didn't change.
- Three wrong answer keys found during the rewrite were fixed: a "share of harmless alerts" question now has false-positive rate as its answer; an "unclear server ownership" inhibitor is now organizational governance; and "continuous discovery of forgotten internet-facing servers" is now attack surface management.
- New test: tests/cysa-exhibits.test.js.

## 2026-12-11: CySA+ Tool Lab (Practice Exams 21-22)
- Two new reserved CySA+ practice exams labelled "Tool Lab". Each has 81 brand-new multiple-choice questions (28/21/19/13 by domain, per-objective quotas like the Gauntlet exams) and 4 console PBQs. Nothing is shared with exams 1-20, and the items stay out of other study modes until each exam is taken. Tool Lab exams count toward readiness.
- New PBQ console: a SIEM search, packet list (Wireshark-style), EDR process-event or scan-report console sits above the answer table. You type filters (`result=failure`, `bytes>1000`, `host=WS-1*`, `dport!=443`, `info~TXT`, OR groups) and pipe commands (`count by f`, `sort -f`, `head N`, `table a,b`, `dedup f`) to dig out the answers. A "? help" panel lists the fields and syntax, and example buttons run sample queries. Grading is the usual config-table partial credit.
- 8 console PBQs: password spray vs brute force, HTTPS beaconing in proxy logs, an Office macro to PowerShell process chain, a SYN scan with cleartext FTP credentials, DNS tunnelling plus HTTP exfiltration, scan-report triage (KEV, exposure, false positives, compensating controls), root cause in an application-tier scan, and a cloud audit-trail timeline. The datasets are generated, and every answer is computed from the data and asserted.
- 162 new questions written around tool output: logs, scanner lines, packet rows, query results and timelines. They were checked against all 2,723 existing CySA+ questions, and 9 that re-asked older ones were rewritten. The correct option is the longest in about 8% of items.
- New test: tests/cysa-toolkit.test.js. practice-forms, gauntlet-exams, cysa-depth and cysa-new-exams tests were updated for 22 exams.

## 2026-12-11: Practice Exams 4-5 for Linux+, Cloud+ and SecurityX
- Each of the three tracks now has 5 fixed practice exams (86 multiple-choice + 4 PBQs each, weighted by exam domain, no shared items). SecAI+ already had 5.
- New original questions: Linux+ 166 (bank 440), Cloud+ 177 (bank 441), SecurityX 172 (bank 438). New PBQs: Linux+ 4, Cloud+ 3, SecurityX 3 (21 each).
- SecurityX batches 4-5 are written from CAS-005 subtopics not used before (for example CAPEC, e-discovery, export controls, vTPM, shimming, SCAP components, Sigma/YARA/RITA, code stylometry, JTAG).
- Quality fix before release: a similarity check found that some new Cloud+ (77) and Linux+ (11) questions re-asked earlier ones in different words. They were replaced with new topics, and exams 4-5 were rebuilt. New test tests/form-overlap.test.js fails if two practice exams contain near-duplicate questions.
- Fix: the practice-exam builders now top up PBQs from any domain when one domain runs out, so every exam gets 4 PBQs.

## 2026-12-10: SecurityX (CAS-005) track complete
- Academy: 12 modules and 25 expert-level lessons across all 23 objectives (governance, risk, compliance, threat modeling, AI risk; resilience, secure SDLC, architecture controls, access design, enterprise cloud, Zero Trust; IAM troubleshooting, endpoint, network and hardware security, OT/legacy, automation, advanced and applied cryptography; monitoring, attack surface reduction, threat hunting and incident analysis). Defender-side throughout.
- Question bank: 266 original scenario questions (batches 2-3 added 197), at least 3 per objective; the correct option is the longest in about 9% of questions.
- 18 performance-based questions: document types, risk treatment, ALE calculation, STRIDE, recovery design, secure SDLC order, access capabilities, key management models, Zero Trust components, an SSO outage, network fixes, hardware security, OT controls, crypto use cases, an account-compromise timeline, vulnerability fixes, intel classification and cloud evidence handling.
- Three fixed practice exams (86 multiple-choice + 4 PBQs, 165 minutes), weighted 17/23/27/19 by domain, frozen in banks/securityx_forms.json. Results show a practice percentage against a 75% practice target; SecurityX is pass/fail with no published score.
- SecurityX acronym study list (139 entries; 48 new, 91 existing) as the default list on the track.
- Lesson explanations re-checked after distractor rewrites so each wrong option's reason matches it.

## 2026-12-10: SecurityX (CAS-005) track
- New SecurityX track (🏛️) in the cert picker: Cold Run and custom exams (up to 90 questions, 165 minutes), quizzes, notes, flashcards, dashboard, planner and objective readiness for all 23 CAS-005 objectives (weights 20/27/31/22).
- SecurityX is pass/fail with no published score, so the app never shows a 100-900 figure for it. Exam results, the blueprint line, readiness and activity log show a practice percentage against a 75% practice target, labelled as a study signal.
- 69 original expert-level scenario questions, 3 per objective, written from the defender's side (attack topics at recognise-and-mitigate level only).
- Source: banks/securityx_bank.py, tools/inject_securityx.py, tools/wire_securityx.py. New test: tests/securityx-bank.test.js (17 checks).

## 2026-12-10: Cloud+ acronym list
- New "Cloud+ CV0-004" list in the Acronym Trainer (119 entries): 46 new cloud terms (FaaS, DBaaS, CaaS, DaaS, CDN, AZ, OIDC, OAuth, ABAC, KMS, CMK, CSPM, CWPP, REST, vCPU, IOPS, iSCSI, VXLAN, TTL, ACID, NoSQL, ETL, HIPAA, FedRAMP, SOC 2, CMDB, CAB, CLI, WORM, JIT, SSRF, QoS, SR-IOV, ELK, P2V, V2V, TCO, OpEx, CapEx, HCI, RUM, IPsec, MACsec, FinOps, SRE, ENI) plus 73 existing acronyms the objectives use.
- Default list on the Cloud+ track; Acronyms added to the Cloud+ menu; the daily plan suggests Cloud+ cards when due. Labelled as a study list built from the objectives, not an official CompTIA list.
- Source: tools/add_cloud_acronyms.py (re-runnable).

## 2026-12-10: Cloud+ batch 3 and Practice Exams 1-3
- 64 more original Cloud+ questions (banks/cloudplus_bank_b3.py), weighted toward deployment, operations, security and troubleshooting. Bank: 264 questions.
- Three fixed Cloud+ practice exams, each 86 multiple-choice + 4 PBQs (90 questions, 90 minutes), weighted 20/16/15/16/9/10 by domain, with no shared questions or PBQs. They appear as "Practice Exam 1-3" in Cloud+ Exam Mode. Published exams are frozen in banks/cloudplus_forms.json.
- The Cloud+ test adds five practice-exam checks and now requires 260+ questions.

## 2026-12-10: Cloud+ PBQs
- 18 original Cloud+ performance-based questions across all six domains: service model, pricing, deployment, migration, scaling, DR and control-selection tables; VPC route tables; storage and DevOps tool matching; IaC change, CI/CD and leaked-key response ordering; trace, identity review and connectivity evidence (select the lines); deployment-error and security-symptom diagnosis.
- They appear in Cloud+ Cold Runs and custom exams. Source: banks/cloudplus_pbqs.py, injected by tools/inject_cloudplus.py between CLOUDPLUS_PBQ markers. The Cloud+ test adds six PBQ checks.

## 2026-12-10: Cloud+ question bank batch 2
- 101 more original Cloud+ scenario questions (banks/cloudplus_bank_b2.py), weighted by exam domain (24/19/17/19/10/12). Cloud+ bank: 200 questions.
- Covers SLA maths, NAT single points of failure, transit gateways, private endpoints, object lock, circuit breakers, OOMKilled pods, oversubscription ratios, IaC state locking and destroy plans, quota planning, dynamic baselines, flapping, immutable backups, dangling DNS, scanner false positives, conditional access, CSPM/CASB, defender-side incident first steps, CI/CD gates, idempotency keys and common deployment, network and security faults.
- The Cloud+ bank test now requires at least 200 questions.

## 2026-12-10: Cloud+ Academy, Modules 13-16 (course complete)
- Module 13 (4.4, 4.5): hardened images, encryption at rest and in transit, segmentation with security-group references, private endpoints, zero trust and separate accounts; WAF, DDoS protection, CSPM, CWPP, CASB and DLP, and preventive, detective and corrective controls.
- Module 14 (4.6, defender side): recognising credential compromise, cryptojacking, DDoS, exfiltration, injection and supply-chain issues from logs and billing; investigating with audit and flow logs, quarantine security groups, evidence snapshots and protected central logging.
- Module 15 (5.1-5.4): Git branching, protection, revert and secrets in history; CI, continuous delivery and deployment, quality gates, build-once-promote and signed artifacts; REST, webhooks, queues, 401/403/429, backoff and idempotency; DevOps tool categories.
- Module 16 (6.1-6.3): the troubleshooting method; quota, permission, image and capacity errors; timeouts vs. refused, DNS, NAT routes, overlap, MTU, NACL return traffic and peering; explicit deny, KMS keys, certificates, clock skew and public-bucket response.
- All 41 Cloud+ lessons built across the six exam domains.

## 2026-12-10: Cloud+ Academy, Modules 10-12
- Module 10 (3.3, 3.4): full, incremental, differential and snapshot backups, 3-2-1, immutable separate-account backups, application-consistent backups and restore tests; RPO/RTO and backup-and-restore, pilot light, warm standby and active-active DR; patching, change management, end-of-life planning, immutable infrastructure, decommissioning, dangling DNS and crypto-shredding.
- Module 11 (4.1, 4.2): the vulnerability management cycle, credentialed and agent-based scanning, image and posture scanning, risk-based prioritisation and compensating controls; GDPR, PCI DSS, HIPAA, SOC 2, ISO 27001 and FedRAMP, data sovereignty and residency, classification, legal hold and continuous compliance.
- Module 12 (4.3): users, groups, roles and workload identities, SSO and federation (SAML/OIDC), MFA, conditional access, RBAC/ABAC; secrets managers, KMS and customer-managed keys, root and break-glass accounts, just-in-time access, separation of duties and leaked-key response.
- 30 of 41 Cloud+ lessons built.

## 2026-12-10: Cloud+ Academy, Modules 7-9
- Module 7 (2.2, 2.3): in-place, rolling, blue-green and canary deployments, feature flags and backward-compatible schema changes; migration strategies (rehost, replatform, refactor, repurchase, retain, retire), discovery, dependency mapping, offline transfer and cutover.
- Module 8 (2.4, 2.5): declarative vs. imperative IaC, idempotency, state files, drift, provisioning vs. configuration management, secrets in code; mapping requirements to resources, golden images, quotas and least-privilege pipeline roles.
- Module 9 (3.1, 3.2): metrics, logs and traces, baselines, alert fatigue, synthetic monitoring and retention; vertical vs. horizontal, scheduled, dynamic and predictive scaling, cooldowns, flapping and queue-based scaling.
- 23 of 41 Cloud+ lessons built.

## 2026-12-10: Cloud+ Academy, Modules 4-6
- Module 4 (1.4): block, file and object storage, protocols (iSCSI, NFS, SMB, HTTPS), ephemeral vs. persistent storage and versioning; hot, cool and archive tiers, IOPS vs. throughput, lifecycle rules, thin provisioning, and why replication isn't a backup.
- Module 5 (1.5-1.7): microservices, queues, pub/sub, API gateways, serverless and statelessness; containers vs. VMs, images, registries, persistent volumes and Kubernetes basics; type 1/2 hypervisors, instance families, burstable credits, oversubscription and affinity rules.
- Module 6 (1.8-1.11): on-demand, committed, spot and dedicated pricing, tagging, budgets, showback/chargeback; relational and NoSQL databases, read replicas, consistency and sharding; rightsizing, caching and placement; AI services, edge computing, IoT and digital twins.
- 17 of 41 Cloud+ lessons built.

## 2026-12-10: Cloud+ Academy, outline and Modules 1-3
- New Cloud+ CV0-004 Academy (Learn menu on the Cloud+ track): 16 modules and 41 planned lessons across the six exam domains, vendor-neutral.
- Module 1 (1.1, 2.1): IaaS/PaaS/SaaS and FaaS/DBaaS; the shared responsibility model; public, private, community, hybrid and multicloud, multitenancy and noisy neighbours.
- Module 2 (1.2): regions, availability zones, edge locations and data residency; high availability, fault domains, active-active vs. active-passive and the "nines".
- Module 3 (1.3): VPCs, subnets, route tables, internet and NAT gateways and address planning; site-to-site VPN, dedicated links, peering and transit gateways; layer 4 vs. layer 7 load balancing, DNS TTL and routing policies, security groups vs. network ACLs.
- 8 of 41 lessons built.

## 2026-12-10: Cloud+ (CV0-004) track
- New Cloud+ track (☁️) in the cert picker: Cold Run and custom exams (90 questions, 90 minutes, practice pass mark 750 on the 100-900 scale), quizzes, notes, flashcards, dashboard and planner.
- 99 original scenario questions, 3 for each of the 33 CV0-004 objectives, weighted by domain 23/19/17/19/10/12.
- Objective readiness view for Cloud+ (same rules as Network+, SecAI+ and Linux+: practice estimate only, at least 8 answers before a rating).
- Source: banks/cloudplus_bank.py, injected by tools/inject_cloudplus.py. New test: tests/cloudplus-bank.test.js.

## 2026-12-10: Linux+ acronym list
- New "Linux+ XK0-006" list in the Acronym Trainer (75 entries): 32 new Linux terms (FHS, LVM, PV, VG, LV, GPT, UUID, GRUB, PXE, KVM, QEMU, NFS, CIFS, NAS, SSSD, SELinux, LUKS, SUID, SGID, PID, PPID, OOM, TTY, AIDE, SNAT, SLI, NIC, CPU, RAM, UFW, POSIX, PEP) plus 43 existing acronyms the objectives use. New topic "Linux systems & storage".
- Default list on the Linux+ track; Acronyms added to the Linux+ menu; the daily plan suggests Linux+ cards when due. Labelled as a study list built from the objectives.
- Very short terms (PV, VG, LV, PEP, TTY) are excluded from automatic expansion in question text to avoid false matches.

## 2026-12-10: Linux+ batch 3 and Practice Exams 1-3
- 75 more original Linux+ questions (banks/linuxplus_bank_b3.py), weighted toward troubleshooting and automation. Bank: 274 questions.
- Three fixed Linux+ practice exams, each 86 multiple-choice + 4 PBQs (90 questions, 90 minutes), weighted 20/17/15/15/19 by domain, with no shared questions. They appear as "Practice Exam 1-3" in Linux+ Exam Mode. Published exams are frozen in banks/linuxplus_forms.json; more will be added as the bank grows.
- Fix in tools/inject_secai.py: rebuilding SecAI+ exams now replaces only the SecAI+ entry in PRACTICE_FORMS, so tracks added after it (Linux+) are kept.

## 2026-12-10: Linux+ PBQs
- 17 original Linux+ performance-based questions across all five domains: boot and LVM ordering; network file/tool and backup tool tables; /etc/passwd and audit-log evidence (select the lines); process signals, systemd commands, firewalld steps and permission requirements; crypto tool matching; ordering a Bash script; Git and automation tools; inode exhaustion evidence, network symptom-to-cause and performance bottleneck tables.
- They appear in Linux+ Cold Runs and custom exams (up to 4 per exam) and in PBQ practice.
- Source: banks/linuxplus_pbqs.py, injected by tools/inject_linuxplus.py between LINUXPLUS_PBQ markers.

## 2026-12-10: Linux+ Academy, Modules 13-14 (course complete)
- Module 13 (automation, scripting and version control, 4.1-4.5): Ansible, Puppet and OpenTofu; Kickstart, cloud-init, CI/CD, GitOps, shift-left and DevSecOps; Bash variables, tests, loops, functions, exit codes and set -euo pipefail; Python data types, venvs, built-in modules and PEP 8; Git workflows; responsible AI use.
- Module 14 (monitoring and troubleshooting, 5.1-5.5): SLI/SLO/SLA and alerting; full disks, inodes, read-only and unmountable filesystems, kernel panics; bottom-up network troubleshooting (DHCP, DNS, MTU, conflicts, bonding, dual stack); SELinux, permission, SSH, certificate and repository issues; CPU, memory (OOM, swapping) and disk I/O performance.
- All 51 Linux+ lessons built across the five exam domains. The course test now also rejects bare "Not this." explanations.

## 2026-12-10: Linux+ Academy, Modules 10-12
- Module 10 (authentication, logging, account hardening, 3.1/3.4): PAM module types, SSSD/realm, Winbind, LDAP, Kerberos and Polkit; journalctl, rsyslog, logrotate, auditd rules and ausearch; pwquality, pwhistory, pam_faillock, MFA, nologin/rbash and avoiding root.
- Module 11 (firewalls and OS hardening, 3.2/3.3): firewalld zones/services/rich rules and ufw; nftables, stateful rules, NAT and IP forwarding; sudoers least privilege, NOEXEC, sudoedit, su - vs. sudo -i; permissions, special bits, umask, ACLs, chattr and SELinux modes, contexts and Booleans.
- Module 12 (cryptography and compliance, 3.5/3.6): LUKS2/Argon2, GPG, TLS, SSH and WireGuard; SHA-256, HMAC, certificates and trust stores, removing weak algorithms; CVE/CVSS and backports, OpenSCAP/CIS, AIDE, rkhunter and rpm -V.
- 40 of 51 Linux+ lessons built.

## 2026-12-10: Linux+ Academy, Modules 7-9
- Module 7 (files and accounts, 2.1/2.2): file utilities, hard vs. symbolic links; find, locate, lsof and device types; useradd/usermod -aG/groupmod/userdel and the account files; locking, expiry (chage), and who/w/last/lastlog, with an offboarding example.
- Module 8 (processes and software, 2.3/2.4): process states, ps/top/pstree, /proc and strace; signals, jobs, nice/renice and limits; dnf/apt, repositories, GPG keys and holds; pip/npm/cargo isolation, alternatives and sandboxed apps.
- Module 9 (systemd and containers, 2.5/2.6): unit types and states, drop-ins and daemon-reload; hostnamectl, timedatectl, resolvectl, sysctl, systemd-analyze and timers; runtimes, Dockerfile instructions, image layers and tags; running containers with ports, volumes, env vars, networks, logs, exec and inspect.
- 30 of 51 Linux+ lessons built.

## 2026-12-10: Linux+ Academy, Modules 4-6
- Module 4 (network configuration, 1.4): /etc/hosts, resolv.conf, nsswitch.conf and systemd-resolved; NetworkManager (nmcli) and Netplan (try/apply/status) vs. runtime ip changes; ip, ss, curl, dig, ethtool, ip neigh and tracepath.
- Module 5 (shell and backups, 1.5/1.6): environment variables, paths and login vs. interactive startup files; redirection, pipes, tee, here-docs and here-strings; tar flags and gzip/bzip2/xz/zip/cpio, zgrep; rsync (-a, --delete, dry runs, trailing slashes), dd and ddrescue.
- Module 6 (virtualization, 1.7): KVM, QEMU, libvirt and VirtIO; bare metal vs. VMs; snapshots, clones, templates, migration, qemu-img and bridged/NAT/host-only networking.
- 18 of 51 Linux+ lessons built.

## 2026-12-10: Linux+ Academy, Modules 2-3
- Module 2 (devices and the kernel, 1.2): kernel modules (lsmod, modinfo, modprobe, blacklists, modprobe.d); hardware inventory (lspci -k, lsusb, lscpu, lsmem, lshw, dmidecode, dmesg, sensors, ipmitool); rebuilding the initramfs, GPU and embedded use cases.
- Module 3 (storage, 1.3): GPT vs. MBR, ext4/XFS/Btrfs, mkfs and growing filesystems; LVM PVs, VGs and LVs (vgextend, lvextend -r, pvmove, vgexport/vgimport); fstab with UUIDs, mount -a testing, mount options, mdadm RAID and multipath.
- 9 of 51 Linux+ lessons built.

## 2026-12-10: Linux+ Academy outline and Module 1; log-block fix
- New Linux+ XK0-006 course in the Academy (Learn → Academy on the Linux+ track): 14 modules, 51 planned lessons covering all 28 objectives.
- Module 1 (Linux foundations, 1.1): the boot chain from firmware to systemd (GRUB, kernel parameters, initramfs, PXE, targets); the Filesystem Hierarchy Standard; architectures (x86_64, AArch64, RISC-V) and distribution families.
- Fix: terminal/log example blocks written as a list were shown on one line joined by commas in 14 Network+, SecAI+ and Linux+ slides. They now show one line per row. A test now checks every log block.

## 2026-12-10: Linux+ question bank, batch 2
- 112 more original Linux+ questions (banks/linuxplus_bank_b2.py). The bank now holds 199 questions, at least 6 per objective, so a full 90-question Cold Run is now possible.
- Same gates as the other tracks: explanations for every item, balanced option lengths and positions, plausible distractors.

## 2026-12-10: Linux+ (XK0-006) track, first question set
- New 🐧 Linux+ track (separate from the HTB Linux Fundamentals track): track card, exam/notes certification lists, menu (Notes, Flashcards, CLI Mastery, Quizzes, Exam Mode, Readiness, Dashboard, Planner).
- Exam format from the official objectives: 90 questions, 90 minutes, passing 720; domain weights 23/20/18/17/22%.
- 87 original scenario questions, at least 3 for each of the 28 objectives: boot and FHS, kernel modules, LVM and filesystems, NetworkManager/Netplan, shell redirection, backups, KVM, files and links, accounts, processes, packages, systemd, containers, logging and SSSD, firewalld, sudo and permissions, PAM, LUKS/GPG, OpenSCAP/AIDE, Ansible/cloud-init/OpenTofu, Bash, Python, Git, responsible AI, monitoring, and troubleshooting of storage, network, SELinux and performance.
- Readiness by objective works for Linux+ (shared code). Until the bank reaches 90, a Cold Run uses every available question.
- Source: banks/linuxplus_bank.py; tools/inject_linuxplus.py. New test: tests/linuxplus-bank.test.js.

## 2026-12-10: SecAI+ batch 4, 5 more PBQs, practice exams 4-5
- 64 more original SecAI+ questions (banks/secai_bank_b4.py), focused on AI concepts and AI-assisted security. Bank: 289 questions.
- 5 more PBQs (training-approach table, gateway-log evidence, monitoring/audit table, SOC automation levels, responsible AI principles). Total: 20.
- Practice Exams 4 and 5 added (56 MC + 4 PBQs each). Exams 1-3 are unchanged: published exams are now frozen in banks/secai_forms.json, and new exams use only questions and PBQs no earlier exam uses. All 5 exams share no questions.

## 2026-12-10: SecAI+ fixed practice exams 1-3
- Three fixed SecAI+ practice exams, each 56 multiple-choice + 4 PBQs (60 questions, 60 minutes, like the real exam), weighted 10/22/13/11 by domain (17/40/24/19%). No question appears in more than one exam, and each spreads across all objectives in its domains.
- They appear as "Practice Exam 1-3" in SecAI+ Exam Mode with first and best scores tracked, like the other tracks.
- Exams 4-5 will be added once the bank grows (domain 1 currently has enough unique questions for three exams).
- Built by tools/inject_secai.py (deterministic).

## 2026-12-10: SecAI+ question bank, batch 3
- 84 more original SecAI+ scenario questions (banks/secai_bank_b3.py). The bank now holds 225 questions; domain 2 (Securing AI Systems, 40% of the exam) has the most.
- Same gates as before: explanations for every question, balanced option lengths and positions, plausible wrong answers.

## 2026-12-10: SecAI+ PBQs
- 15 original SecAI+ performance-based questions across all four domains: technique matching, life-cycle and release ordering, RAG retrieval-log and usage-log analysis (select the evidence lines), gateway, agent-permission and data-security configuration tables, attack-evidence matching and compensating controls, AI tool placement, AI-enabled threat defences, AI roles, and compliance instruments.
- They appear in SecAI+ Cold Runs and custom exams (up to 4 per exam) and in PBQ practice. Attack PBQs are recognise-and-respond only.
- Source: banks/secai_pbqs.py, injected by tools/inject_secai.py between SECAI_PBQ markers in PBQ_BANK.

## 2026-12-10: SecAI+ acronym list
- New "SecAI+ CY0-001" list in the Acronym Trainer (46 entries): 22 new AI terms (LLM, SLM, NLP, GAN, RAG, MCP, ATLAS, AI RMF, TEE, CI/CD, MLOps, CoE, OECD, HITL, XAI, RLHF, CNN, RNN, AIBOM, PET, ISO/IEC 42001, TPU) plus 24 existing security acronyms the objectives use. Each has a meaning, what it does and a short scenario; new topic "AI & machine learning".
- It's the default list on the SecAI+ track and Acronyms is now in the SecAI+ menu. Labelled as a study list built from the objectives, not an official CompTIA list. Today's plan suggests SecAI+ acronym cards when due.

## 2026-12-10: SecAI+ objective readiness
- Progress → Readiness on the SecAI+ track now shows all 15 CY0-001 objectives with status, accuracy, exam questions seen and quiz answers, plus three suggested next steps linking to the matching SecAI+ Academy lessons and a practice quiz.
- Same rules as Network+: practice exams 70%, quizzes 30%, 8 answers before a rating, labelled as study signals rather than CompTIA scores.
- The Network+ and SecAI+ views now share one implementation (OBJ_READINESS_CFG), so later tracks (Linux+, Cloud+, SecurityX) only need a config entry.
- SecAI+ quiz answers are logged under their objective.
- New test: tests/secai-readiness.test.js.

## 2026-12-10: SecAI+ question bank, batch 2
- 81 new original SecAI+ scenario questions (banks/secai_bank_b2.py), weighted toward the heaviest domain (Securing AI Systems, 40%). The bank now holds 141 questions across all 15 objectives.
- Every question passes the no-giveaway gates (correct answer never stands out by length or position) and has a full explanation; weak "throwaway" distractors were replaced with plausible ones.

## 2026-12-10: SecAI+ Academy, Modules 8-10 (course complete)
- Module 8 (AI-assisted security operations, 3.1/3.3): AI tool placements (IDE, browser, CLI, chatbots, MCP servers); anomaly and pattern detection with precision/recall; SOC agents and MCP with least privilege; AI for tickets, reports, change management and low-code flows; AI in CI/CD (SAST, SCA, regression and model tests, canary and rollback).
- Module 9 (how AI changes attacks, 3.2), awareness and defence only: deepfakes and AI-written phishing vs. out-of-band verification; AI-assisted recon and obfuscation vs. exposure reduction and behaviour detection; mapping AI-enabled threats to fundamentals.
- Module 10 (governance, risk and compliance, 4.1-4.3): CoE, policies and AI roles; responsible AI principles; organisational AI risks and over-reliance; EU AI Act, NIST AI RMF, OECD principles, ISO/IEC 42001/23894 and vendor evaluations; sanctioned tools, public vs. private models and data sovereignty.
- All 41 SecAI+ lessons built across the four exam domains.

## 2026-12-10: SecAI+ Academy, Modules 6-7
- Module 6 (monitoring and auditing, 2.5): prompt, response and tool-call monitoring with protected logs; rate and cost monitoring per client (leaked keys, agent loops); audits for hallucination, accuracy, bias/fairness and access, with response confidence.
- Module 7 (recognising attacks on AI systems, 2.6), recognise-and-mitigate only: prompt injection and jailbreaking; poisoning, backdoors and the AI supply chain; model theft, inversion and membership inference; manipulated integrations, model skewing and output integrity; matching evidence to compensating controls and the IR steps.
- 28 of 41 SecAI+ lessons built.

## 2026-12-10: SecAI+ Academy, Modules 4-5
- Module 4 (security controls for AI, 2.2): model evaluation and input/output guardrails; gateway controls (prompt firewalls, rate, token, input-quota and modality limits, endpoint access control); prompt templates and safe output handling; testing guardrails (false positives/negatives, bypass rate, regression tests).
- Module 5 (access and data security, 2.3/2.4): least privilege for weights, data and vector stores; agent identities, scoped tools, confirmation for high-impact actions and API access; encryption in transit, at rest and in use; classification, redaction, masking, anonymization and minimization.
- 20 of 41 SecAI+ lessons built.

## 2026-12-10: SecAI+ Academy, Modules 2-3
- Module 2 (data and the AI life cycle, 1.2/1.3): cleansing, lineage and provenance; data types, balancing, augmentation and watermarking; RAG, embeddings and vector store security; security at each life-cycle stage and human-in-the-loop oversight.
- Module 3 (AI threat modeling, 2.1): OWASP Top 10 for LLM Applications and ML Security Top 10 (summarised in our own words); MITRE ATLAS, the MIT AI Risk Repository and the CVE AI Working Group; STRIDE threat modeling of an AI agent.
- 12 of 41 SecAI+ lessons built.

## 2026-12-10: SecAI+ Academy, outline and Module 1
- New SecAI+ CY0-001 course in the Academy (Learn → Academy on the SecAI+ track): 10 modules, 41 planned lessons covering all 15 objectives.
- Module 1 (AI types and techniques, 1.1) is written: AI vs. ML vs. deep learning; generative AI, transformers, LLMs vs. SLMs and GANs; supervised, unsupervised, reinforcement and federated training; fine-tuning, pruning and quantization; prompt engineering for security work.
- Files: academy_src/courses/secai/ (curriculum.py, sailib.py, lessons_m01.py); patch.py adds Academy to the SecAI+ menu.

## 2026-12-10: Network+ evasion questions rewritten from the defender's side
- 34 older Network+ questions that taught scan evasion, stealth or attacker enumeration (decoy scans, source-port tricks, stealth timing, NSE vuln/dos use, enumeration methodology) are now detection, hardening and authorised-scanning questions: spotting SYN/ACK/decoy scans in logs, anti-spoofing filters, stateful rules, banner hardening, scheduled authorised scans.
- Each keeps its original question ID, so exam history, exposure tracking and practice forms carry over. Objective tags were updated where the topic moved (for example to 4.2 or 4.3).
- Neutral admin Nmap facts (port states, output formats, syntax) were kept.
- Source: banks/netplus_defender_rewrites.py. The Network+ bank now passes oid through to the app.

## 2026-12-10: SecAI+ (CY0-001) track, first question set
- New 🤖 SecAI+ track: track picker card, exam/notes certification lists, navigation (Notes, Flashcards, Quizzes, Exam Mode, Readiness, Dashboard, Planner).
- Exam format from the official objectives: 60 questions, 60 minutes, scored 100-900, passing 600; domain weights 17/40/24/19%.
- 60 original scenario questions, 4 per objective across all 15 objectives. Attack topics (2.6, 3.2) are framed as recognise-and-mitigate.
- Questions live in banks/secai_bank.py; tools/inject_secai.py writes them into the build base (deterministic option shuffle).
- New test: tests/secai-bank.test.js.

## 2026-12-10: Network+ objective readiness
- Progress → Readiness on the Network+ track now shows all 25 N10-009 objectives with a status (Not enough data / Needs work / Developing / Strong), accuracy, exam questions seen and quiz answers, plus the three suggested next steps.
- Accuracy blends practice-exam answers (70%) and quiz answers (30%); 8 answers are needed before a rating. Labelled as study signals, not CompTIA scores or pass predictions.
- Each suggestion links straight to the matching Network+ Academy lessons and a practice quiz.
- Network+ quiz answers are now logged under their objective (previously under the domain), so the 30-day trend and the planner's "weakest area" use objectives too. Older entries keep their domain label.
- Objectives you are scoring poorly on now rank above ones you haven't practised yet (Network+ only).
- New test: tests/netplus-readiness.test.js.

## 2026-12-10: Network+ question bank tagged by objective
- 578 previously untagged Network+ questions now carry an N10-009 objective (1.1-5.5); 1,223 of 1,227 are tagged, all 25 objectives covered. The 4 left untagged ask about the exam itself (length, time, scoring, PBQ strategy).
- Tags were suggested by keyword scoring and then reviewed by hand; about 300 suggestions were corrected. Tags follow content, so some questions filed under one domain carry another domain's objective (e.g. a VPN question in "fundamentals" is tagged 3.5).
- The Network+ bank now passes the obj field through to the app, ready for objective readiness.
- New test: tests/netplus-objectives.test.js.

## 2026-12-10: Network+ Academy answer explanations
- 348 wrong-answer explanations that said only "No." or "Unrelated." now explain why the option is wrong (new file academy_src/courses/network_plus/reasons.py, applied at build time; unused entries fail the build).
- New test gate: non-CySA+ courses may not use bare "No." / "Unrelated." reasons.

## 2026-12-10: Network+ Academy, Modules 18-20 (course complete)
- Module 18 (5.1/5.2): the seven-step troubleshooting method; cable faults and signal loss; interface counters and port states; PoE budgets and transceiver mismatches.
- Module 19 (5.3/5.4): VLAN, trunk and loop problems; addressing and routing faults; bandwidth, latency, loss and jitter; wireless signal, interference and roaming.
- Module 20 (5.5): ping and traceroute; ipconfig/ip, arp and netstat/ss; nslookup and dig; protocol analyzers, tcpdump and Nmap (authorised use only); hardware tools and show commands.
- All 91 Network+ lessons built across all five exam domains.

## 2026-12-10: Network+ Academy, Modules 16-17 (domain 4 complete)
- Module 16 (security concepts, 4.1): CIA triad and risk terms; encryption in transit and at rest, PKI and self-signed certificates; MFA, SSO, RADIUS vs. TACACS+, LDAP, SAML, least privilege, RBAC and geofencing; segmentation of IoT/OT/guest/BYOD with PCI DSS, GDPR and data locality; physical security, honeypots and honeynets.
- Module 17 (attacks and defenses, 4.2/4.3), recognise-and-mitigate level only: MAC flooding, ARP spoofing and VLAN hopping vs. port security, DHCP snooping and DAI; DNS poisoning, rogue DHCP, rogue APs and evil twins; DoS/DDoS, on-path, social engineering and malware; device hardening and NAC; ACL order, URL/content filtering and zones.
- 78 of 91 Network+ lessons built; domains 1-4 covered.

## 2026-12-09: Network+ Academy, Modules 14-15 (domain 3 complete)
- Module 14 (network services, 3.4): DHCP DORA, scopes, exclusions, reservations, leases and options; DHCP relay and SLAAC/DHCPv6; DNS records and zones; resolution, hosts file, DNSSEC and DoH/DoT; NTP, PTP and NTS.
- Module 15 (access and recovery, 3.5/3.3): site-to-site, client and clientless VPNs with split vs. full tunnel; SSH, GUI, API, console and jump hosts; in-band vs. out-of-band management; RPO, RTO, MTTR, MTBF and cold/warm/hot sites; active-active vs. active-passive and DR testing.
- 68 of 91 Network+ lessons built; domains 1-3 fully covered.

## 2026-12-09: Network+ Academy, Modules 11-13
- Module 11 (physical installations, 2.4): MDF/IDF, racks, airflow and panels; UPS, PDU and power load; temperature, humidity and fire suppression.
- Module 12 (processes, 3.1): diagrams and documentation; asset inventory, IPAM and SLAs; life-cycle management (EOL vs. EOS, decommissioning); change and configuration management.
- Module 13 (monitoring, 3.2): SNMP (MIBs, OIDs, traps, v2c vs. v3); flow data, packet capture, SPAN and taps; baselines, syslog and SIEM; discovery and monitoring solutions.
- 58 of 91 Network+ lessons built.

## 2026-12-09: Network+ Academy, Modules 9-10
- Module 9 (switching, 2.2): MAC learning and flooding; VLANs, trunks and 802.1Q; native and voice VLANs and SVIs; spanning tree (root election, port states, RSTP, PortFast, BPDU guard); link aggregation, speed, duplex and MTU.
- Module 10 (wireless, 2.3): bands and band steering; channel width, interference and 802.11h DFS/TPC; SSID/BSSID/ESSID, network types and antennas; WPA2, WPA3, PSK and Enterprise; guest networks and AP types.
- 47 of 91 Network+ lessons built. Module 9-10 option reasons are full sentences for the main checkpoints.

## 2026-12-09: Network+ Academy, Modules 7-8
- Module 7 (cloud and modern networks, 1.3/1.8): service and deployment models; VPCs, security groups and cloud gateways; SDN and SD-WAN; VXLAN, zero trust and SASE/SSE; infrastructure as code and source control; IPv6 and transition methods.
- Module 8 (routing, 2.1): static routes and the routing table; OSPF, EIGRP and BGP; route selection by prefix, administrative distance and metric; NAT and PAT; FHRP, virtual IPs and subinterfaces.
- 37 of 91 Network+ lessons built.

## 2026-12-09: Network+ Academy, Modules 4-6
- Module 4 (media and transceivers, 1.5): copper categories, plenum and shielding; single-mode vs. multimode fiber and connectors; SFP/QSFP transceivers and copper connectors; Wi-Fi generations, cellular and satellite.
- Module 5 (topologies, 1.6): classic topologies and mesh link counts; three-tier, collapsed core and spine-and-leaf; north-south vs. east-west traffic.
- Module 6 (IPv4 addressing, 1.7): binary and masks; private, APIPA and loopback ranges; classes and CIDR summarisation; block-size subnetting; VLSM design; fast subnetting for exam questions.
- 26 of 91 Network+ lessons built. The course test now also checks lesson length values.

## 2026-12-09: Network+ Academy, Modules 1-3
- Module 1 finished (OSI layers 1-3, layers 4-7, encapsulation and troubleshooting direction).
- Module 2 (appliances and functions): routers, switches and firewalls; IDS, IPS, proxies and load balancers; NAS, SAN and wireless appliances; CDN, VPN, QoS and TTL.
- Module 3 (ports, protocols and traffic types): TCP/UDP/ICMP; file, remote access and mail ports; DNS, DHCP, NTP, SNMP and syslog; directory, database, voice and web ports; GRE, IPSec and traffic types.
- 13 of 91 Network+ lessons built. All pass the course test's gates.

## 2026-12-09: Multi-course Academy and the Network+ course
- The Academy can now hold a course per track. It follows the active track: CySA+ keeps its course, pathways, internship and objective registry unchanged; other tracks get their own course with a Classroom pathway. Tracks without a course show a short "no course yet" screen. Progress for all courses stays in the same saved data (lesson ids are unique), so nothing was migrated.
- The menu item is now "🎓 Academy".
- New Network+ N10-009 course outline: 20 modules and 91 planned lessons built from the official objectives (saved in NETPLUS_OBJECTIVES.json). First lesson built: "Why layered models matter" (objective 1.1). The Academy appears in the Network+ menu.
- New test `tests/academy-courses.test.js` checks every non-CySA+ course: id prefixes, objectives, required slide kinds, a reason for every option, and the answer-length and position gates.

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
