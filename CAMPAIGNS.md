# Security Operations Campaigns

Campaigns have their own page: sidebar → Operations · Apply → **Operations Campaigns**. They are fictional, synthetic training scenarios and are kept separate from certification readiness.

## Adding a campaign
1. Create `campaigns/<id>/` with `data/campaign.json` (same schema as Operation Black Feather), `evidence/*.csv` (`id,time_utc,source,synthetic_event`), `images/*.webp`, optional `data/extras.json` (subtitle, storyline, focus, objectives, mission subtitles, report criteria) and optional `FINAL_REPORT_TEMPLATE.md` (its `##` headings become the report sections).
2. Run `python tools/make_campaigns.py`. It validates prerequisites, evidence IDs, option keys, points (100 per mission) and the XP total, then writes `tools/campaigns/campaign_data.js` and copies images to `images/campaigns/<id>/`.
3. Run `python tools/inject_nav2.py` and `python academy_src/build.py`, then the test suite. Add the new images to `OPTIONAL_URLS` in `sw.js` (and bump its version) for full offline use.
No application code changes are needed; the landing page lists every installed campaign.

## Rules (from the Black Feather README)
- First mission open; each later mission needs the previous one passed (70/100 and every required evidence line marked).
- Unlimited retries. XP through `progOnce`: each mission once, the completion bonus once, the report bonus once (Black Feather total 5,000).
- Options are shuffled with a seed of mission + attempt number; grading uses option IDs.
- TALON hints mark the attempt as assisted.
- The final report is self-assessed against five criteria (20 points each); 80/100 plus the review box earns the bonus. There is no automated grading of free text.
- Storage: `cybersec_campaigns_v1` (in backups and storage repair). Campaigns never call `evidenceAdd` and never change exam history.
- The page works offline, so answer keys are in the page source; they are only shown after submitting. This is not tamper-proof.

## Content notes for Operation Black Feather (v2)
Decisions were rewritten on 2026-12-14 with a difficulty curve (2 → 5 decisions, 2 → 4 key evidence lines), select-all questions with partial credit and balanced option lengths. Edit campaigns/black-feather/data/build_content.py, run it, then tools/make_campaigns.py. Question types: "single" (correctOptionId) and "multi" (correctOptionIds; needs at least one wrong option). The content is self-reviewed, not independently validated.

## Immersion (optional, per campaign)
`data/extras.json` can include `immersion` (hero, talon, badges, reportArt, executiveArt, missionArt per mission, locations, narrative and debrief lines, organization, adversary with symbolAfter/imageAfter mission IDs), `competencies` ([name, [mission IDs]]) and `estimatedTime`. Paths starting with `/` are taken from the app root (for example `/images/source/operations/<id>/x.webp`). Artwork is decorative only: never use images whose text could be mistaken for evidence or that reveal answers.
