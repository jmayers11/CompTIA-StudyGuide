# Distractor review checklist (started 2026-12-12)

Goal: every wrong option is a plausible, specific mistake; one defensible best answer; exhibits needed to answer;
explanations say why each option fails. Source of truth for edits: banks/qa_fixes/cysa_dNN.py (series "d").
A "d" entry may replace options, stem ('q'), explanation ('why', required), trap tags ('trap'), and - only with a
written 'keyfix' reason - the key. IDs stay pinned, so progress, exam membership and history are unchanged.
In-progress saved attempts keep the copy of each question they started with.

Screen (automated leads, not findings): `node tools/qa_audit.js academy_build.html --screen cysa`
Before-screen snapshot: qa/distractor_screen_before.json.

| Exam | Format | Items | Screen flags before | Reviewed in context | Revised | Status |
|---|---|---|---|---|---|---|
| 14 | advanced | 81 | 24 | 81/81 | 37 (d01) | Done |
| 15 | advanced | 81 | 22 | 81/81 | 45 (d02; 2 stems given a missing constraint) | Done |
| 16 | validation | 81 | 10 | 81/81 | 17 (d03) | Done |
| 17 | validation | 81 | 11 | 81/81 | 31 (d04) | Done |
| 18 | validation | 81 | 12 | 81/81 | 19 (d05) | Done |
| 19 | gauntlet | 81 | 20 | 81/81 | 7 (d06; trap tags kept) | Done |
| 20 | gauntlet | 81 | 14 | 81/81 | 9 (d07; trap tags kept) | Done (watch: shortest-answer 34.0%) |
| 1-13 | standard | 81 each | 6-18 | | | Next |
| 21-22 | toolkit | 81 each | 15-20 | | | Queued |
| Bank outside exams | | ~1,100 | | | | Queued |

## Log
- d01 (exam 14): 37 items revised. Notable: #8zzakd6n exhibit now states the bucket was public 3 months with no access logs (rotation becomes necessary, not optional); #x3kg1m4t now separates reverse vs bind shell; #9mu7dk3q options require reading the 60/340 split.
- d02 (exam 15): 45 items revised. Ambiguities resolved: #reoccm3l (termination protection now stated, so detaching from auto-scaling isn't a competing first step); #zo2lzv4c (Block Public Access now stated, so the public ACL isn't an equal-priority fix); #1w2i3pk3e candidate data sources replaced with real persistence sources.
- Screen note: the regex screen still flags some revised items because plausible distractors use words like "close", "wait" or "block". Flags are leads; the contextual review decides.
- d03 (exam 16): 17 items revised (validation difficulty kept); #daxde74c explanation rewritten to match its options.
- d04 (exam 17): 31 items revised; #1ogq51b21 candidate list replaced (only one candidate was a timeline source); #q8mej743 now separates event-time offset (clock) from ingestion delay.
- d05 (exam 18): 19 items revised; #vzj0xx2g stem now states scale-in protection is on; #1giuoxw2j options reworked so the hash-search step in the explanation no longer competes with the key.
- d06 (exam 19): gauntlet distractors are mostly deliberate trap-tagged misconceptions; 7 giveaway options replaced with same-trap-type mistakes.
- d07 (exam 20): 9 items revised. Exams 14-20 complete: 567 reviewed in context, 165 revised, 7 stems/exhibits given a missing constraint, 0 key corrections. Deployed 17:48. Report: DISTRACTOR_REVIEW_REPORT.md.
