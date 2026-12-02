# CySA+ Academy (JIRSN Cyber Academy): Phase 1 plan

Status: Phases 1-6 complete as of 2026-12-02. All 110 lessons and 194 subobjectives are covered. Phase 4 adds Command Center modes, 40 terminal labs and 7 SOC shifts; Phase 5 adds mastery states, pathways, notes and planner integration; Phase 6 adds 4 simulated capstones and portfolio export. Phase 7 remains: full accuracy/regression, offline/mobile QA and self-audit. See `ACADEMY_PROGRESS.md`.

## 1. Objective source

- **Verified on comptia.org (CySA+ V4 page), 2026-12-01:** exam code CS0-004, launch 2026-06-23, maximum 85 questions, 165 minutes, passing score 750 on 100-900, the 15 objective titles and the weights 34/26/24/16.
- **Subobjectives:** the 194 bullets from the CS0-004 objectives document v2.0, as used for `COVERAGE_MATRIX.md` (2026-11-27). Labels in the registry are short paraphrases of those bullets. The full PDF wasn't re-fetched this session.
- No CS0-003 content is used as a source. Domain weights are CompTIA's; bullet-level weights don't exist and none are invented.
- Machine-readable registry: `ACADEMY_OBJECTIVES.json` (also downloadable in the app: Academy > Objective registry). Fields: domain id, name, weight; objective id and official description; subobjectives with the lessons that teach them; built and planned lesson counts; practice items (MC, PBQs, drills, investigations); the learner's current status from Readiness.

## 2. Coverage today (existing app content vs Academy lessons)

The app already has substantial practice for every objective; what's missing is instruction. As of 2026-12-01, 194 of the 194 subobjectives have at least one built lesson.

| Obj | Description | Subs | Subs taught | Lessons built / planned | MC | PBQs | Drills | Cases |
|---|---|---|---|---|---|---|---|---|
| 1.1 | Explain system and network architecture concepts in security operations | 23 | 23 | 17 / 20 | 125 | 12 | 5 | 3 |
| 1.2 | Analyze indicators of potential malicious activity | 20 | 20 | 7 / 7 | 151 | 20 | 13 | 8 |
| 1.3 | Use tools to determine malicious activity | 20 | 20 | 11 / 12 | 167 | 20 | 8 | 4 |
| 1.4 | Explain threat intelligence and threat-hunting concepts | 17 | 17 | 6 / 6 | 103 | 10 | 9 | 3 |
| 1.5 | Describe efficiency and process improvement in security operations | 8 | 8 | 3 / 5 | 51 | 3 | 1 | 0 |
| 1.6 | Summarize concepts related to the use of AI in security operations | 6 | 6 | 2 / 5 | 66 | 8 | 4 | 2 |
| 2.1 | Implement the appropriate vulnerability scanning method | 10 | 10 | 5 / 5 | 89 | 6 | 2 | 3 |
| 2.2 | Analyze output from vulnerability assessment tools | 9 | 9 | 6 / 6 | 109 | 9 | 5 | 2 |
| 2.3 | Prioritize and mitigate vulnerabilities | 16 | 16 | 10 / 10 | 172 | 11 | 4 | 3 |
| 2.4 | Explain concepts related to control types, risks, and vulnerability management | 11 | 11 | 5 / 5 | 93 | 6 | 2 | 1 |
| 3.1 | Summarize concepts related to attack methodology frameworks | 4 | 4 | 4 / 4 | 67 | 4 | 2 | 2 |
| 3.2 | Outline the incident response process | 7 | 7 | 6 / 6 | 189 | 28 | 4 | 7 |
| 3.3 | Implement incident response techniques | 23 | 23 | 13 / 13 | 164 | 12 | 5 | 9 |
| 4.1 | Explain vulnerability management reporting and communication | 10 | 10 | 5 / 9 | 138 | 8 | 4 | 4 |
| 4.2 | Describe security operations, incident response reporting, and communication | 10 | 10 | 6 / 10 | 155 | 11 | 6 | 6 |

## 3. Curriculum outline (20 modules, 110 lessons)

Lesson counts follow the domain weights (about 36 / 26 / 24 / 18 lessons). Planned titles may be adjusted as lessons are written.

| Module | Domain | Objectives | Title | Lessons | Lesson titles |
|---|---|---|---|---|---|
| M01 | secops | 1.1, 1.3 | Orientation: how a SOC analyst thinks | 4 | The analyst's job and the SOC tiers; Alert to incident: the life of a ticket; Reading evidence: logs, telemetry and context; How CySA+ scenario questions are built |
| M02 | secops | 1.1 | Logging foundations | 5 | Log sources and ingestion; Logging configuration and verbosity; Time synchronization and normalization; Log integrity, security and retention; Windows, Linux and cloud log formats |
| M03 | secops | 1.1 | Architecture through an analyst's eyes | 6 | Operating system hardening, files and processes; Virtualization and the hypervisor boundary; Containers and Kubernetes; Cloud native and serverless; APIs as an attack surface; OT, ICS and SCADA |
| M04 | secops | 1.1 | Identity, zero trust and data protection | 5 | Authentication and authorization methods; PAM, secrets and just-in-time access; Zero trust, ZTNA and SASE; Encryption techniques for analysts; Data protection and DLP |
| M05 | secops | 1.2 | Indicators of malicious activity | 7 | Network indicators: rogue devices, scans, beaconing; Host indicators: processes, LOLBins, persistence; File system and configuration changes; Application and cloud anomalies; Identity indicators: impossible travel and account compromise; Email and social engineering indicators; Data exfiltration patterns |
| M06 | secops | 1.3 | The analyst's toolkit | 8 | SIEM searching and correlation; EDR and XDR telemetry; Wireshark and tcpdump; Snort, Suricata and Zeek; Reputation lookups: WHOIS, AbuseIPDB, VirusTotal; Sandboxes, strings and YARA; Regular expressions for analysts; Scripting and data formats: Python, PowerShell, JSON |
| M07 | secops | 1.4 | Threat intelligence and threat hunting | 6 | Threat actors and TTPs; Intelligence sources and confidence; IoCs: atomic, behavioral and the Pyramid of Pain; STRIDE, threat modeling and threat mapping; Hypothesis-driven threat hunting; Cyber deception |
| M08 | secops | 1.5, 1.6 | Efficiency, automation and AI | 5 | Playbooks, runbooks and standardization; SOAR, APIs and webhooks; Enrichment, tuning and dashboards; AI use cases in the SOC; AI risks and governance |
| M09 | vulnmgmt | 2.1 | Scanning strategy | 5 | Asset inventory and discovery; Planning scans around operations; Internal, external, credentialed and agent scans; Passive scanning and fragile systems; Baselines and regulatory scanning |
| M10 | vulnmgmt | 2.2 | Reading tool output | 6 | Nmap and network scanner output; Vulnerability scanner reports; Web application scanners; Cloud assessment tools; Exploitation frameworks and BAS; Validating findings: true and false results |
| M11 | vulnmgmt | 2.3 | Risk-based prioritization | 6 | CVSS, EPSS and KEV: three signals, one decision; CVSS metrics in depth; Context: exposure, asset value and isolation; False positives and false negatives; Zero-days and patch availability; Building a defensible priority list |
| M12 | vulnmgmt | 2.3 | Mitigation and validation | 4 | Patching and configuration management; Exceptions and compensating controls; Secure coding and web vulnerabilities; Validating remediation |
| M13 | vulnmgmt | 2.4 | Controls, risk and application security | 5 | Control types and functions; Risk appetite and risk strategies; Policies, governance and SLOs; SAST, DAST and SAMM; Supply chain: SCA and SBOM |
| M14 | ir_mgmt | 3.1 | Attack methodology frameworks | 4 | The Cyber Kill Chain; The Diamond Model; MITRE ATT&CK in practice; OSSTMM and OWASP testing guides |
| M15 | ir_mgmt | 3.2 | The incident response process | 6 | Preparation; Detection and analysis; Containment strategies; Eradication; Recovery; Post-incident activity |
| M16 | ir_mgmt | 3.3 | Incident response techniques | 6 | IR plans, playbooks and roles; Exercises: tabletop and simulation; Log collection, correlation and enrichment; Triage and prioritization; Timelines, severity and impact; Escalation |
| M17 | ir_mgmt | 3.3 | Evidence and recovery | 7 | Chain of custody and legal hold; Data integrity and preservation; Isolation and release; Remediation, restoration and verification; Root cause analysis; Corrective actions; Forensics workflow end to end |
| M18 | reporting | 4.1 | Vulnerability reporting | 5 | Scan reports and compliance findings; Risk scorecards and KPIs; Action plans and escalation; Remediation inhibitors; Stakeholders and communication |
| M19 | reporting | 4.2 | Incident reporting and metrics | 6 | Declaring and escalating incidents; Executive summaries; Communication plans: legal, PR, regulators; Post-incident reports and lessons learned; Handover and internal threat reports; SOC metrics that matter |
| M20 | reporting | 4.1, 4.2 | Exam strategy and capstone preparation | 4 | Reading CySA+ scenario questions; PBQ strategy and time management; Cross-domain case review; Final review plan |

At roughly 14 slides per lesson that is about 1,500 slides, inside your 1,200-1,800 target. Each lesson follows the 15-part structure from your spec (introduction through assessment).

## 4. Lesson schema (as implemented)

```
lesson: { id, module, n, obj: ['2.3'], subs: [subobjective labels], title, minutes, sources: [...], slides: [slide] }
slide:  { id, kind, title, blocks: [block], notes }           // notes = instructor notes
block:  p | ul | table | log | callout {k, x, why} | svg {svg, parts} | demo {steps}
        | check {q, opts, ans, why[], hint, variants[]} | order {prompt, items, ans, why, hint}
        | assess {items: [{q, opts, ans, why}]}
callout types: must, exam, tip, mistake, remember, compare, real, cmd, pbq, warn
```

Validation (`tests/academy.test.js`) checks unique ids, outline membership, valid objectives and subobjectives, sources present, instructor notes on every slide, callouts with a type and a reason, checkpoint answers and per-option explanations, ordering answers, assessment items (at least 5), diagram parts with explanations, and the required slide kinds.

## 5. Storage and migration

- New key `cybersec_academy_v1`: `{ v, lessons: { id: { slide, seen[], checks, assess: {best,last,tries} } }, bookmarks[], notes{}, prefs{rate, autoNarrate, motion} }`. Repaired on load if malformed; included in Backup/Restore.
- Checkpoint, ordering and assessment results also go into the existing evidence log (source `academy`), so the Readiness tab and planner see lesson practice. No existing key changes shape, so no migration is needed. Future schema changes will bump `v` and migrate in `acLoad()`.

## 6. Reuse plan (what the Academy builds on instead of duplicating)

- Exercises and assessments: existing MC bank (2,700+ CySA+ items), 168 CySA+ PBQs, 74 Analyst Training drills, 18 investigations.
- Command Center (Phase 4): extends the existing CLI Mastery terminal labs, Commands & Queries lessons and query sandbox.
- SOC Simulator (Phase 4): extends the 6-shift SOC simulator rather than replacing it.
- Mastery (Phase 5): extends the evidence log, confidence ratings and objective Readiness.
- Planner (Phase 5): extends the existing Study Planner with Academy lessons and pathways.

## 7. Roadmap and honest size estimate

| Phase | Scope | Estimated sessions |
|---|---|---|
| 1 | Audit, registry, schema, outline, progress file | Done |
| 2 | Presentation engine and classroom progress | Done (2026-12-02), including Academy-wide notes and mastery states |
| 3 | 109 more lessons | Done (2026-12-02) |
| 4 | Command Center modes, SOC expansion, 40-60 labs | Done (40 terminal labs, 7 SOC shifts; 2026-12-02) |
| 5 | Mastery engine, spaced repetition, pathways, planner integration | Done (2026-12-02) |
| 6 | Internship, four capstones, portfolio exports | Done (2026-12-02; all artifacts labelled simulated) |
| 7 | Accuracy audit, regression, offline and mobile QA, self-audit score | In progress; 44-file suite passes, real-browser/mobile and offline-use review outstanding |

Suggested order for Phase 3, weighted toward your exam: Module 11 (prioritization), then Domains 1 and 3, then 2 and 4.

## 8. Known limitations

- All 110 lessons are built. Each module also links to existing practice for its objectives.
- Narration uses the browser's built-in speech synthesis; voices and quality vary by device, and some browsers don't support it.
- Lesson mastery states are study guidance derived from local lesson activity; they are separate from certification Readiness and are not an official proficiency measure.
- Real-browser, mobile and offline-use review of the Phase 4-6 screens remains outstanding.
- Lesson content is self-reviewed, not independently reviewed.
