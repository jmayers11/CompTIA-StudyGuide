# Operation Black Feather — integration pack
Original fictional defensive SOC training. All logs are synthetic; IPs use documentation ranges and domains use .example. No live systems or attack execution.

## Integration
Give this entire folder to Claude. Read data/campaign.json and evidence/*.csv. Images are a generated concept board and cropped concept artwork, not eight independent high-resolution illustrations. Reuse existing JIRSN assets or commission replacements if needed. Do not display the concept board as a functional UI.

## Progression
Start BF-01 unlocked. Each mission has two scored decisions (50 points each); require at least 70/100 and the two required evidence selections before unlocking the next mission. Retry freely; award 500 XP once per passed mission, 500 once for all eight, and 500 once for a reviewed passing final report (maximum 5,000). Store campaign state separately from certification readiness. Save notes, selected evidence, attempts, timestamps and decisions locally. Preserve prior findings across missions. Show feedback after submission; randomize options by stable ID. TALON offers hints in training mode only; mark assisted attempts. Do not claim official certification alignment or professional experience.

## Report scoring
Five criteria worth 20 points each: accurate timeline, evidence citations, scope/impact with uncertainty, justified containment/recovery, actionable recommendations with owners. Require 80/100 for report bonus. Free text requires human review or clearly labeled self-assessment; do not fabricate automated grading.

## QA
Test unlock gates, retry, XP idempotency, reload, backup/restore, mobile navigation, offline images, missing evidence, option shuffling and report export. This is a content starter pack, not tested application code. The 16 scored decisions are a baseline; expand with independently reviewed scenarios before public release.
