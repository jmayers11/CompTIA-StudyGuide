# Distractor review: report, part 1 (2026-12-12)

**Scope:** CySA+ Advanced, Validation and Gauntlet exams (14–20), the priority set.

**Method:** I read every one of the 567 multiple-choice items in context: stem, exhibit, all options, key and explanation together. The revisions live in `banks/qa_fixes/cysa_d01.py` … `cysa_d07.py`.

Reserved exam questions and answers aren't reproduced here. The examples below are invented, not taken from your exams.

## 1. What was reviewed and changed

| Exam | Format | Items reviewed in context | Items revised | Stems given a missing constraint | Notes |
|---|---|---|---|---|---|
| 14 | Advanced | 81 | 37 | 1 | most giveaway options of any exam |
| 15 | Advanced | 81 | 45 | 4 | includes 2 ambiguities resolved |
| 16 | Validation | 81 | 17 | 0 | validation difficulty kept |
| 17 | Validation | 81 | 31 | 1 | one candidate list replaced |
| 18 | Validation | 81 | 19 | 1 | one ambiguity resolved |
| 19 | Gauntlet | 81 | 7 | 0 | trap tags kept |
| 20 | Gauntlet | 81 | 9 | 0 | trap tags kept |
| **Total** | | **567** | **165** | **7** | |

**Distractors replaced:** about 330 wrong options across the 165 items.

- Every revised item has a new explanation that says why the key fits the evidence and why each wrong option fails in that scenario. Where it helps, it also says when the wrong option would be right.
- The gauntlet exams were already strong. Most of their wrong options are deliberate, tagged traps that need the evidence to reject. Only options a candidate could dismiss without the evidence were replaced, each with a mistake of the same trap type, so "Your traps" still reports correctly.

## 2. Patterns removed, with invented examples

**Options that need no CySA+ knowledge to reject.**
- *Before:* "Increase the cluster's node count", offered against an exposed, anonymous-access Kubernetes API.
- *After:* "Enable API audit logging and forward it to the SIEM". This is a real control, but it detects abuse rather than closing the exposure.

**Right action, wrong goal.**
- *Before:* a question asks which steps *preserve evidence*, and the distractors are absurd.
- *After:* "Change the security group to isolate the instance". That's valid containment, but it doesn't preserve evidence, which is what the question asks.

**Contradicted by one fact in the exhibit.**
- *Before:* "a larger backup than usual".
- *After:* the same option is kept, but the exhibit shows the destination changed from the backup vendor to an unused cloud service. The candidate has to notice that one fact.

**Symptom versus cause.**
- *Before:* an exposed secret question offered "increase the function's memory".
- *After:* "Make the bucket private and redeploy". That closes the leak path, but the already-leaked key still works.

**Attempted versus successful.**
- A traversal request is answered with 200 and a passwd-sized body.
- The new distractor "a blocked traversal attempt" only fails if the candidate reads the status code and the size.

## 3. Ambiguities resolved

In each case I built the strongest argument for the competing option first. Where a second option was defensible, I fixed the stem rather than claiming the key was "more correct".

| Item | Competing option | Fix |
|---|---|---|
| Exam 15, cloud VM evidence (Select TWO) | Detaching the VM from auto-scaling is also a valid first step | Stem now says termination protection is already on |
| Exam 18, cloud VM evidence (Select TWO) | Same issue | Stem now says scale-in protection is on |
| Exam 15, Prowler findings, "fix FIRST" | A public bucket ACL could rival unprotected root | Exhibit now shows account-level Block Public Access is on, so the ACL has no effect |
| Exam 15, WMI hunt data sources | Only one candidate was a plausible persistence source | Candidates replaced with real but different persistence sources (scheduled tasks, Run keys, DCOM) |
| Exam 18, public sandbox upload | The explanation recommended a hash search, which competed with the key | Options reworked so the key is the confidentiality check and the hash search sits in the explanation |
| Exam 14, exposed serverless key | Making the bucket private could rival key rotation | Exhibit now shows the package was public for 3 months with no access logs, so rotation is required |
| Exam 17, timeline source | Only one listed source could produce a timeline | Candidate list replaced: logon events, proxy logs, EDR process events and Prefetch |

## 4. Answer-key corrections

None in exams 14–20. I found no factually wrong keys there.

The two key corrections earlier today were outside these exams:
- Windows Server 2003 added forest trusts; forests themselves date from Windows 2000.
- AD FS first shipped with Windows Server 2003 R2, not Server 2008.

**Sources cited in explanations:**
- GDPR Art. 33(1) and 33(4): the 72-hour notification window, and notifying in phases.
- PCI DSS v4.0 requirement 11.3.2: quarterly ASV scans.
- RFC 3227: order of volatility.
- MITRE ATT&CK technique IDs as named.

## 5. Questions whose exhibit wasn't needed

10 items were revised so the answer depends on the exhibit:
- Sometimes a distractor is now only ruled out by a specific value: a status code, a byte count, a destination, a split such as 60/340, or event time versus ingestion time.
- Sometimes the exhibit gained the fact that separates two otherwise defensible options.

Other flagged exhibit items, mainly in exams 16–18, already needed the evidence once their distractors were plausible.

## 6. Guessing strategies, exams 14–20 pooled (n = 567, chance 23.4%)

| Strategy | Before | After |
|---|---|---|
| Pick the longest option | 27.4% | 24.6% |
| Pick the shortest option | 23.1% | 26.4% |
| Most technical terms | 25.5% | 22.2% |
| Most qualifiers ("verify", "approved", "before") | 28.7% | 25.9% |
| Most action verbs | 26.4% | 23.5% |
| Most words copied from the stem | 24.4% | 22.3% |
| Most words | 15.8% | 14.9% |

Every strategy is now within 3 points of chance.

**Watch item:** "pick the shortest" moved slightly above chance (+3.0), mostly on gauntlet exam 20, at 34.0% (its limit is 35%). It's still inside every test limit and is queued for the next pass.

The automated phrase screen (`qa/distractor_screen_before.json` and `_after.json`) only partly reflects these fixes. The new, plausible distractors still contain words like "close", "wait" or "block" that the regular expression flags. Treat the screen as a source of leads; the contextual review is what decides.

## 7. Preservation

- **Unchanged:** question IDs, exam membership, objective mappings, question counts, grading, randomization, progress and history. The fix layer replaces options, explanations and, for 7 items, the stem, while the ID stays pinned.
- **Saved attempts:** an in-progress saved attempt keeps the copy of each question it started with, so options, key and explanation stay consistent within that attempt.
- **Trap tags:** gauntlet trap tags were re-stated for every revised gauntlet item.

## 8. Tests run (actual results)

**Before release**
- `tools/qa_fix_review.js` (key positions against the baseline): 0 problems.
- `tests/qa-option-fixes.test.js`: 22 of 22.

**Full suite:** 59 of 59 test files pass, including academy-courses (2,782 checks), qa-randomization (29 checks), the distractor-quality test and the exam tests.

**Deployed:** 17:48.

These statistical checks show the absence of surface cues. They don't establish technical correctness or real-exam difficulty; that rests on the contextual review described above.

## 9. Remaining (see DISTRACTOR_REVIEW_CHECKLIST.md)

- CySA+ standard exams 1–13 and toolkit exams 21–22.
- The CySA+ bank outside the exams (about 1,100 items).
- Exam 20's "shortest" tilt.

---

# Distractor review: report, part 2 (2026-12-12, exams 1–13 and 21–22)

Scope, as you asked: the practice exams only. The bank outside the exams is deferred.

## 1. Reviewed and revised, per exam

Every multiple-choice item was read together with its stem, exhibit, options, key and explanation. "Revised" means the options and explanation were rewritten; wrong options became specific, plausible mistakes, and every explanation now covers each option.

| Exam | Format | Items read | Revised | Batch file |
|---|---|---|---|---|
| 1 | standard | 81 | 39 | cysa_d08 |
| 2 | standard | 81 | 30 | cysa_d09 |
| 3 | standard | 81 | 37 | cysa_d10 |
| 4 | standard | 81 | 34 | cysa_d11 |
| 5 | standard | 81 | 27 | cysa_d12 |
| 6 | standard | 81 | 37 | cysa_d13 |
| 7 | standard | 81 | 36 (+1 earlier item superseded) | cysa_d14 |
| 8 | standard | 81 | 31 | cysa_d15 |
| 9 | standard | 81 | 25 | cysa_d16 |
| 10 | standard | 81 | 25 | cysa_d17 |
| 11 | standard | 81 | 13 | cysa_d18 |
| 12 | standard | 81 | 21 | cysa_d19, cysa_d22 |
| 13 | standard | 81 | 12 | cysa_d20 |
| 21 | toolkit | 81 | 6 | cysa_d21 |
| 22 | toolkit | 81 | 0 (already sound) | none |
| **Total** | | **1,215** | **373** | |

Distractor texts replaced in exams 5–13 and 21–22: 592, measured against the version deployed at 18:04. Exams 1–4 went into that 18:04 deploy, so they aren't separately counted here. Later exams needed less work because they were written more recently, with exhibits and realistic options.

Seven exam 20 items (cysa_d22) had distractors shortened to remove the shortest-answer tilt noted in part 1; that's a wording-length change only.

## 2. Patterns removed (invented examples, not exam content)

- **Joke options.** For example: "Print the logs and compare them by hand", "a sign asking attackers to stop", "convert the logs into a slideshow". These became real analyst mistakes, such as forwarding alerts to a shared mailbox, copying logs to a USB drive, or relying on an AV scan.
- **Wrong-domain options** that nobody would pick, such as "DHCP relay agent" for a SaaS control problem. These were replaced with near neighbours: a secure web gateway, endpoint DLP, NAC with posture checks.
- **Overreactions as the only alternative**, such as "disconnect every server". These were replaced with tempting partial steps: isolating only the known hosts, a password reset alone, or blocking a single IP.
- **Look-alike tool or metric choices** were added where they test real confusion. Examples: Get-WinEvent piped to Where-Object versus -FilterHashtable, NetFlow versus a full packet capture of TLS, $SI versus $FN timestamps, SRI versus a CSP allow list.

## 3. Ambiguities resolved

- The Telnet item: one distractor ("no key-based authentication") was technically true, so it was replaced.
- The sinkhole item now separates finding infected hosts from identifying the malware family.
- The OAuth consent item: blocking an IP at your own firewall is now clearly wrong, because the API calls go to the cloud provider.
- The fileless-server item: "keep powered on" is now justified by evidence in RAM, not by availability.
- The tokenization and DLP items: options that overlapped the key, such as a canary file versus a honeytoken, were avoided or reworded.

## 4. Answer-key corrections

None. Keys moved 0 times in d08–d22, enforced by `qa_fix_review` (problems: 0) and the key-text guard. One correct answer was reworded without changing its meaning ("Discovery activity after initial access").

## 5. Exhibit fixes

No exhibit changes were needed in these exams. The automated "exhibit may be decorative" lead went from 54 to 52 across the 15 exams. The remaining flags were reviewed: the exhibits there carry the deciding fact, such as a missing change ticket, a source port or a timestamp.

## 6. Guessing strategies, 15 exams pooled (n = 1,215, chance 24.6%)

"Before" is the version deployed at 18:04. Exams 1–4 were already revised in that version, so the improvement shown here is understated.

| Strategy | Before | After |
|---|---|---|
| Pick the longest | 26.6% | 26.5% |
| Pick the shortest | 25.1% | 23.3% |
| Most technical | 27.0% | 25.3% |
| Most qualifiers | 27.2% | 27.1% |
| Most actions | 23.9% | 23.4% |
| Stem echo | 25.3% | 24.3% |

Per-exam watch items fixed during the pass:

- Exam 9's longest-answer rate went from 33% to 24% after 8 distractors were lengthened.
- Exam 6's longest-answer rate went from 33.7% to 28.2%.
- Exam 12's shortest-answer rate went from 34.7% to 23.6%.
- Exam 20's shortest-answer rate went from 34.0% to 21.6%.

All 22 exams are within every per-exam limit.

The automated screen, which only produces leads, went from 179 flagged items to 169 and from 112 throwaway-keyword hits to 100. The remaining hits were reviewed in context and kept on purpose: they are realistic wrong moves, such as "block it and close the ticket" or "wait until the change window". These statistics show no surface cue beats chance by much. They don't prove that items are correct or that they match the real exam's difficulty.

## 7. Tests run

- `qa-option-fixes`: 23/23 after every batch. `qa_fix_review`: problems 0 after every batch.
- Full suite: half 1 passed (0 failures).
- Half 2 failed once in `evidence.test.js` ("user notes are shown and escaped"). That test passed 23/23 when re-run on its own, and half 2 then passed (0 failures).
- Deployed at 18:34, and again at 18:38 after one more distractor fix.
- The intermittent `evidence.test.js` check isn't related to question content. It's logged as follow-up work.

## 8. Remaining

- The bank outside the practice exams (about 1,100 items) is deferred at your request.
- Investigate the intermittent `evidence.test.js` notebook check.
