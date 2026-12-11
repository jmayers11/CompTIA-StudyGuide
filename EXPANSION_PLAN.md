# Multi-exam expansion plan

Decided 2026-12-09. The owner chose to expand Network+ and add Linux+, Cloud+, SecurityX and SecAI+. PenTest+ was dropped (see the note at the end).

## Official objectives (all saved from CompTIA PDFs)

| Track | Exam | File | Domains | Objectives | Format |
|---|---|---|---|---|---|
| Network+ | N10-009 | existing (app data, COVERAGE work to do) | 5 | 23 | 90 q, 90 min, pass 720 |
| SecAI+ | CY0-001 V1 | `SECAI_OBJECTIVES.json` | 4 (17/40/24/19%) | 15 | 60 q, 60 min, pass 600 |
| Linux+ | XK0-006 V8 | `LINUXPLUS_OBJECTIVES.json` | 5 (23/20/18/17/22%) | 28 | 90 q, 90 min, pass 720 |
| Cloud+ | CV0-004 | `CLOUDPLUS_OBJECTIVES.json` | 6 (23/19/17/19/10/12%) | 33 | 90 q, 90 min, pass 750 |
| SecurityX | CAS-005 | `SECURITYX_OBJECTIVES.json` | 4 (20/27/31/22%) | 23 | 90 q, 165 min, pass/fail only |

SecurityX has no scaled score, so the app must not show a 100-900 estimate for it. It will show a percentage against a practice target instead.

## Ground rules (same as CySA+)
- Official objectives only; original content; no Professor Messer, course, book or dump material.
- Scenario-first questions, plausible distractors, the CySA+ length and position gates, explanations for every option.
- Scores are unofficial estimates. Back up first; keep storage keys stable; new keys go into Backup/Restore.
- Defensive and administrative framing. Attack topics that appear in objectives (for example SecurityX 4.2, SecAI+ 2.6 and 3.2) are covered at the recognise-and-mitigate level only.

## Order and phases

1. **Platform work (once, before new tracks):**
   - Generalise the Academy engine so it can hold more than one course (course key per track, separate progress per course, existing CySA+ progress migrated untouched).
   - Generalise objective readiness (`OBJ_NOTES` is CySA+-only today) and the coverage explorer to any track with an objectives file.
   - Track skeleton helper: one function registers TRACKS, NAV_LAYOUTS, CERTIFICATIONS, domains and banks.
2. **Network+ expansion:**
   - Objective-tag the remaining 582 untagged questions.
   - Fill objective gaps with new scenario questions and PBQs.
   - Add a subnetting trainer and troubleshooting labs (CLI), a ports/protocols drill refresh, and an Academy course (about 15 modules).
   - Add the newer features: readiness by objective, adaptive, trends and results.
3. **SecAI+ (smallest exam, closest to CySA+):** track, ~350 questions, ~30 PBQs, 5 practice exams (60 q / 60 min), acronyms, Academy course (~10 modules).
4. **Linux+:** track (separate from the HTB Linux Fundamentals track), ~500 questions, PBQs, terminal labs reusing the CLI lab engine, 10 practice exams, Academy course.
5. **Cloud+:** track, ~500 questions, PBQs (architecture choice, IaC/YAML reading, scaling, troubleshooting), 10 practice exams, Academy course.
6. **SecurityX:** track, ~500 harder scenario questions, PBQs, 10 practice exams (pass/fail reporting), Academy course.

Each new track follows the CySA+ pattern: questions and acronyms first, then PBQs and exams, then the Academy course, then drills and labs.

## Network+ baseline (audit 2026-12-09)
- 1,227 multiple-choice questions across the 5 domains; 645 carry an objective tag (25 objectives seen), 582 do not.
- 10 fixed practice exams. Network+ PBQs exist.
- No Academy course, no objective readiness, no Network+-specific labs beyond the shared ones.

## PenTest+ (dropped)
`PENTEST_OBJECTIVES.json` and `PENTEST_PLAN.md` are kept for reference only. The owner decided against a PenTest+ track because its content is mostly offensive.

## Progress
- 2026-12-09: Platform step 1 done (multi-course Academy). Network+ course outline (20 modules, 91 lessons) and lesson 1 built. Official N10-009 objectives saved in NETPLUS_OBJECTIVES.json.

