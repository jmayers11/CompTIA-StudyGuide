# CySA+ Academy: audit of the existing app (2026-12-01)

## Architecture
- One offline single-page file (`index.html`, about 7.5 MB) with a service worker (`sw.js`, network-first). All code is one script; features are separated by markers such as `/* ACADEMY_START */`.
- Storage: `localStorage` keys prefixed `cybersec_`, repaired on startup and listed in `BACKUP_KEYS` for Backup/Restore.
- Navigation: sidebar `tab-btn` buttons and `switchTab()`; track-aware grouping in `NAV_LAYOUTS`; mobile shell maps tabs to names in `M_TAB_NAMES`.
- Tests: 44 Node test files that run the real script against a mock DOM.

## CySA+ assets already in the app (all kept)
| Asset | Count |
|---|---|
| Multiple-choice questions (objective-tagged) | 2,708 |
| PBQs | 168 |
| Fixed practice exams (Standard, Advanced, Validation, Gauntlet) | 20 |
| Analyst Training drills | 74 (172 questions) |
| Investigations | 18 (108 stages) |
| SOC Simulator shifts | 6 (36 alerts) |
| Terminal labs (CLI Mastery) | 32 |
| Command flashcards / command reference entries | 94 / 43 |
| Commands & Queries lessons | 17 (60 questions) |
| Recognition items | 233 |
| Acronyms | 374 |
| Objective study notes | 15 |
| Subobjective coverage concepts | 194 |
| Evidence log, confidence ratings, adaptive practice, weakness notebook, readiness, planner, exam-day rehearsal, trap report | yes |

## Gaps the Academy fills
- **Instruction.** The app tests well but teaches mostly through short notes and explanations. There were no lessons, lectures or worked demonstrations.
- **Structure.** No course path from start to finish, no lesson progress, bookmarks or slide-level notes.
- **Callouts.** No consistent MUST KNOW / EXAM FOCUS / COMMON MISTAKE system.

## Preservation checks
- No existing data key, question ID or form changed. The Academy adds one key (`cybersec_academy_v1`) and one evidence source (`academy`).
- All 44 test files pass after the change, including saved-exam, repetition, readiness, accessibility and backup tests.
- The Academy tab sits first in the CySA+ "Learn" group; every other tab is where it was.

## 2026-12-02 update: Phases 4-6 source build
- CySA+ SOC Simulator: 7 shifts and 42 alert records.
- CLI terminal labs: 40 total (32 existing and 8 new). Guided, practice and one-try assessment modes share the existing lab progress key; assessment stats are kept separate from exam stats.
- Academy: four pathways, seven lesson mastery labels, Academy-wide notes, four simulated capstones, and simulated portfolio export.
- Storage: existing key names remain stable. `cybersec_academy_v1` migrates from version 1 to 2 by adding pathway and capstone fields while preserving lessons, bookmarks and notes.
- `python academy_src/build.py --deploy` completed after all 44 test files passed (915 checks); Node syntax check passed. Real-browser/mobile and offline-use checks remain outstanding.
