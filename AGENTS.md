# Instructions for AI coding agents (Codex, Claude, others)

Read this file first, then `HANDOFF_LOG.md` (latest entry at the top), then `ACADEMY_PROGRESS.md`.

## The project
- **What it is:** an offline, single-file study app (`index.html`, about 7.7 MB) for CompTIA Network+, Security+, CySA+, Linux+, Cloud+, SecurityX and SecAI+.
- **Who uses it:** the owner, John, on iPhone, iPad and Windows.
- **Current focus:** the CySA+ exam CS0-004. The owner has a voucher.
- **Not a git repo locally.** The owner uploads changed files to GitHub (`jmayers11/CompTIA-StudyGuide`) by hand. At the end of every session, list exactly which files changed.
- **Current major project:** the **CySA+ Academy** (the "🎓 CySA+ Academy" tab, branded "JIRSN Cyber Academy" inside that tab only). It's a self-paced course: 20 modules and 110 slide lessons built on the official CS0-004 objectives. Plan: `ACADEMY_PLAN.md`. Status: `ACADEMY_PROGRESS.md`.

## Standing rules (from the owner; do not break)
1. **Copyright:**
   - No Professor Messer content, and no copying from any copyrighted course, book or practice test.
   - Everything must be original writing.
   - Built-in notes: edit banks/notes/seed_notes.json, never the array in BASE. Never paste text from a course, book, slide deck or quiz; the deploy runs a copied-text check.
   - The PDFs and EPUBs in this folder are the owner's reference books. Do not copy text from them into the app.
2. **Back up before modifying.** Copy `index.html` to `index_backup_<date>_before-<change>.html` first. `academy_src/build.py --deploy` does this for you.
3. **Never lose progress data:**
   - Keep question IDs (`oid`) and all `localStorage` keys stable.
   - If a data shape changes, write a migration.
   - New storage keys must be added to `BACKUP_KEYS` and to the storage-repair `OBJ` list.
4. **Scores:** never present official CompTIA scores or pass predictions. Practice scores are labelled as practice estimates.
5. **Keep the look and behaviour:** the dark theme and colours, the boot animation, Study-Bot, and offline, mobile-friendly use. Don't add network dependencies.
6. **Accuracy over quantity.**
   - Objectives: use only the official CS0-004 objectives (registry: `ACADEMY_OBJECTIVES.json`, verified 2026-12-01). Do not invent objectives or use CS0-003 material.
   - Facts must be correct and current. If unsure, leave it out, or check a primary source (vendor docs, RFCs, NIST, PCI SSC).
7. **Hard questions, no giveaways.** The owner explicitly does not want easy questions.
   - **Distractors** must be plausible mistakes a half-prepared candidate would make, never throwaways ("time travel", "pick option A", "the analyst's shift schedule").
   - **Length:** the correct answer must not stand out by length.
   - **Position:** the correct answer must not stand out by position. `patch.py` shuffles positions; tests enforce the limits.
8. **Honest claims:** describe quality as self-assessed, not independently verified.
9. **Web access:** don't fetch blocked web content through workarounds.

## How to build and test (Windows PowerShell, from this folder)
Requires Python 3.8+ and Node.js (no packages needed).
```powershell
python academy_src/build.py             # builds academy_build.html (nothing deployed)
Get-ChildItem tests/*.test.js | ForEach-Object { node $_.FullName academy_build.html *> $null; if($LASTEXITCODE){ "FAIL $($_.Name)" } }
python academy_src/build.py --deploy     # backs up index.html, then deploys the build
```
Bash equivalent: `for f in tests/*.test.js; do node "$f" academy_build.html >/dev/null 2>&1 || echo "FAIL $f"; done`
- All 44 test files must pass before deploying.
- Show one test's details with `node tests/academy.test.js academy_build.html`. With no argument, tests run against `index.html`.

### Important: how the Academy build works
- `build.py` starts from `index_backup_2026-12-01_before-academy.html` (the **base**) and inserts the Academy with `academy_src/patch.py`.
- So **editing Academy code directly inside index.html gets overwritten** on the next build. Edit the files in `academy_src/` instead.
- **For non-Academy changes** (anything outside the Academy markers), make the change in `index.html` **and** the same change in the base file. Otherwise the next Academy build drops it. Check with `fc` or `diff` that the build only differs from `index.html` where you expect.
- `index LIVE.html` and the dated backups are the owner's copies. Don't edit them.

## Sidebar (nav2)
- The sidebar is built by `tools/inject_nav2.py` from `tools/nav2/nav2.css` and `tools/nav2/nav2.js` (edits the base between NAV2 markers). Edit those files, re-run the injector, then build.
- Other base injectors: `tools/inject_recall_cards.py`, `tools/inject_pwa.py`, `tools/inject_brand.py`. All are safe to re-run.
- Progression and the Home command center live in `tools/nav2/progress.js` (same injector). XP rules: answers earn XP only through `progOnEvidence` (called by `evidenceAdd`); never add a new uncapped `awardXp(...)` call — use `progOnce(key, xp)` for one-time work or `progCapTake(kind, xp)` for repeatable work. Never lower or reset a user's existing XP; earned badges stay earned (`cybersec_badges_seen_v1`).
- Security Operations Campaigns: see CAMPAIGNS.md. Content in campaigns/<id>/, built by tools/make_campaigns.py; never route campaign answers into evidenceAdd or readiness.
- Section banners: put owner-supplied art in `images/source/sections/<academy|soc|invest|command|exam|career>.*`, run `tools/make_section_banners.py`, then the injector. Sections without an image get no banner. No third-party or watermarked images.

## Academy source files (`academy_src/`)
| File | Purpose |
|---|---|
| `curriculum.py` | `MODULES`: 20 tuples `(id, domain, [objectives], title, [lesson titles])`. A lesson's `title` must equal its outline title exactly. |
| `lib.py` | Builders: `S` slide, `P` paragraph, `UL` list, `C` callout, `T` table, `LOG` monospace lines, `DEMO` steps, `CHK` checkpoint, `ORD` ordering exercise, `AQ`/`AS` assessment, `SVG`+`DIAG` interactive diagram |
| `lessons_mNN.py` | One file per module, each defining `LESSONS = [...]`. `patch.py` picks up every `lessons_m*.py` automatically. |
| `lesson_m11_l1.py` | The approved sample lesson (older dict format, `LESSON = {...}`) |
| `engine.js`, `academy.css` | Slide player and styles |
| `patch.py`, `build.py` | Build scripts |
| `subs.py` | `python academy_src/subs.py 1.1` lists valid subobjective labels for an objective and which lessons teach them |

### Lesson schema (validated by `tests/academy.test.js`)
`{id: "m03-l1", module: "m03", n: 1, obj: ["1.1"], subs: [...], title, minutes, sources: [...], slides: [...], supplementary?: true}`

- **obj:** must be in the module's objective list.
- **subs:** must be labels printed by `subs.py`.
- **sources:** primary sources such as NIST, RFCs and vendor docs, named in plain text.

**Slides.** Each slide: `S(id, kind, title, blocks, notes)`.
- Notes are required on every slide.
- Required kinds: `Introduction`, `Learning objectives`, `Knowledge checkpoint`, `Common misconceptions`, `Lesson summary`, `Knowledge assessment`.
- Usual order, 12-15 slides: intro → objectives → (prerequisites) → concept with diagram → technical → visual/compare → demonstration → checkpoint → practical → misconceptions → exam concepts → scenario → summary → assessment.

**Callouts:** `C(kind, text, why)`. Kinds: `must`, `exam`, `tip`, `mistake`, `remember`, `compare`, `real`, `cmd`, `pbq`, `warn`. Every callout needs a "why it matters".

**Checkpoints:** `CHK(id, q, opts[4], ans, why[4], hint, variants=((q, opts, ans, why[4]),))`. Give one explanation per option, and at least one variant scenario.

**Assessments:** `AS(AQ(q, opts, ans, why), ...)`. At least 5 items with distinct options.

**Diagrams:** every `data-part` in a diagram needs an explanation in `parts`.

**Demonstrations:** at least 2 steps.

**Quality gates enforced by tests, across all lesson questions:**
- No answer position is correct more than 40% of the time.
- The correct option is the longest in at most 50% of questions.
- No correct option is more than 1.3 times longer than the longest distractor (when it's over 30 characters).

Aim for options of similar length. When a correct answer needs detail, lengthen the distractors with plausible wrong reasoning rather than padding.

### Writing style
- Plain, direct English with short sentences; explain jargon on first use.
- Scenario-driven: realistic logs, hosts, users and timestamps. Use documentation IP ranges (192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24) and `.local` or `[.]` for fake domains.
- No claims about what is "on the exam" beyond the published objectives and the exam facts: up to 85 questions, 165 minutes, passing score 750 on a 100-900 scale.

## End-of-session checklist
1. Build, run all tests, deploy.
2. Update:
   - `ACADEMY_PROGRESS.md`: the lessons-built table and the status checkboxes.
   - The `ACADEMY_PLAN.md` coverage numbers.
   - `CHANGELOG.md`.
   - The `TESTING.md` check count, if it changed.
3. Regenerate `ACADEMY_OBJECTIVES.json` (see `HANDOFF_LOG.md` for the command).
4. Add a dated entry at the top of `HANDOFF_LOG.md`: what was done, what's half-done, and what's next.
5. Tell the owner which files to upload.
