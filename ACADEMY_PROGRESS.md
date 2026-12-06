# CySA+ Academy progress (continuation file)

Read this first when continuing the Academy in a new session.

## Where things are
- Plan, schema, outline: `ACADEMY_PLAN.md`. Registry: `ACADEMY_OBJECTIVES.json`. Tests: `tests/academy.test.js`.
- Code in `index.html` between `/* ACADEMY_DATA_START */ ... /* ACADEMY_END */` (data, then engine) and `/* ACADEMY_CSS_START */ ... /* ACADEMY_CSS_END */`.
- Lesson sources and build scripts: `academy_src/`. Agent instructions: `AGENTS.md`. Session log: `HANDOFF_LOG.md`.
- Helpers: `qcheck.py` (length giveaways), `applyfix.py` (exact-line option rewrites), `subs.py` (coverage), `registry_dump.js` (rebuilds ACADEMY_OBJECTIVES.json).
  - `curriculum.py`: the outline.
  - `lib.py`: slide and block builders.
  - `lesson_m11_l1.py` and `lessons_mNN.py`: lesson content, one file per module.
  - `engine.js` and `academy.css`.
  - `patch.py`: the build script.
- To rebuild: copy `index_backup_2026-12-01_before-academy.html` to a scratch file and run `python3 academy_src/patch.py <scratch file>`. The output should match the deployed `index.html`.
  - `patch.py` loads every `lessons_m*.py` file automatically.
  - It also shuffles each question's options deterministically, to spread the answer positions.
- Storage key `cybersec_academy_v1`; evidence source `academy`.

## Quality gates (enforced in tests/academy.test.js)
- **Schema:** valid structure, the required slide kinds, and notes on every slide.
- **Diagrams:** every diagram part has an explanation.
- **Questions:**
  - Checkpoint `why` arrays match the number of options.
  - Assessments have at least 5 items, with distinct options.
- **Answer quality, across all lesson questions:**
  - No answer position is correct more than 40% of the time.
  - The correct option is the longest in at most 50% of questions.
  - No correct option is more than 1.3 times longer than the longest distractor.
- **Distractors:** the authoring rule is that they must be plausible mistakes, not throwaways. Review new lessons against this rule before building.

## Status
- [x] Phase 1: audit, objective verification (2026-12-01), registry, outline (20 modules, 110 lessons), schema, migration plan
- [x] Phase 2: slide player and classroom progress. Includes navigation, notes, narration, bookmarks, search, callouts, interactive exercises, assessment, print/export, reduced motion, Academy-wide notes, and seven lesson mastery states.
- [x] Sample lesson m11-l1 approved by the user (2026-12-01), who asked for thorough topic coverage.
- [x] Phase 3: lessons. All 110 built (Modules 1-20), 2026-12-02. All 194 subobjectives taught.
- [x] Phase 4 (2026-12-02): Command Center guided, practice and assessment modes; 40 terminal labs; 7 SOC shifts.
- [x] Phase 5 (2026-12-02): lesson mastery states, four course pathways, Academy-wide notes, and Academy lesson recommendations in the Study Planner. Existing Academy storage key retained; v1-to-v2 migration adds capstone progress.
- [x] Phase 6 (2026-12-02): JIRSN Cyber Defense Internship view, four original capstones, and Markdown portfolio export clearly labelled simulated.
- [ ] Phase 7: QA done except device checks (2026-12-05): giveaways fixed in capstones, SOC shift 7 and all 46 labs; labs at 101 command steps; self-audit in `ACADEMY_SELF_AUDIT.md`. Remaining: the owner's iPhone/iPad and offline checks (checklist in the self-audit).

## Lessons built
| Id | Module | Title | Slides | Objective | Subobjectives covered |
|---|---|---|---|---|---|
| m01-l1 | M01 | The analyst's job and the SOC tiers | 13 | 1.3 (supplementary) | Tool: SIEM; Tool: EDR / XDR |
| m01-l2 | M01 | Alert to incident: the life of a ticket | 12 | 1.3 (supplementary) | Tool: SIEM |
| m01-l3 | M01 | Reading evidence: logs, telemetry and context | 13 | 1.3 | File formats; Pattern recognition |
| m01-l4 | M01 | How CySA+ scenario questions are built | 12 | 1.1 (supplementary) | none (exam technique) |
| m02-l1 | M02 | Log sources and ingestion | 13 | 1.1 | Logging: ingestion |
| m02-l2 | M02 | Logging configuration and verbosity | 13 | 1.1 | Logging: configuration |
| m02-l3 | M02 | Time synchronization and normalization | 12 | 1.1 | Logging: time synchronization |
| m02-l4 | M02 | Log integrity, security and retention | 12 | 1.1 | Logging: integrity and security; Logging: retention |
| m02-l5 | M02 | Windows, Linux and cloud log formats | 13 | 1.1 | Logging: ingestion; OS: file structure / critical files |
| m03-l1 | M03 | Operating system hardening, files and processes | 13 | 1.1 | OS: system hardening; OS: system processes; OS: file structure / critical files |
| m03-l2 | M03 | Virtualization and the hypervisor boundary | 12 | 1.1 | Architecture: virtualization |
| m03-l3 | M03 | Containers and Kubernetes | 12 | 1.1 | Architecture: containerization; Architecture: cloud native |
| m03-l4 | M03 | Cloud native and serverless | 12 | 1.1 | Architecture: cloud native; Network: hybrid cloud |
| m03-l5 | M03 | APIs as an attack surface | 12 | 1.1 | Architecture: APIs |
| m03-l6 | M03 | OT, ICS and SCADA | 12 | 1.1 | Critical infrastructure: OT/ICS/SCADA |
| m04-l1 | M04 | Authentication and authorization methods | 12 | 1.1 | IAM: authentication and authorization methods |
| m04-l2 | M04 | PAM, secrets and just-in-time access | 12 | 1.1 | IAM: PAM; IAM: secrets management |
| m04-l3 | M04 | Zero trust, ZTNA and SASE | 12 | 1.1 | Network: ZTNA / zero trust; Network: SASE |
| m04-l4 | M04 | Encryption techniques for analysts | 13 | 1.1 | Encryption techniques |
| m04-l5 | M04 | Data protection and DLP | 12 | 1.1 | Data protection concepts; Device management: mobile; Device management: endpoint |
| m05-l1 | M05 | Network indicators: rogue devices, scans, beaconing | 12 | 1.2 | Network: rogue devices; enumeration; anomalous activity; unexpected ports |
| m05-l2 | M05 | Host indicators: processes, LOLBins, persistence | 12 | 1.2 | Host: suspicious processes; LOLBins and scripts; resource consumption; unauthorized software |
| m05-l3 | M05 | File system and configuration changes | 12 | 1.2 | Host: file system changes; unauthorized configuration |
| m05-l4 | M05 | Application and cloud anomalies | 12 | 1.2 | Application: service disruption; anomalous activity; Cloud: anomalous activity |
| m05-l5 | M05 | Identity indicators: impossible travel and account compromise | 12 | 1.2 | Identity: account compromise; unauthorized access; impossible travel |
| m05-l6 | M05 | Email and social engineering indicators | 12 | 1.2 | Email: BEC; typosquatting; URL shorteners; Tool: MXToolbox / email analysis |
| m05-l7 | M05 | Data exfiltration patterns | 12 | 1.2 | Host: data exfiltration |
| m06-l1 | M06 | SIEM searching and correlation | 12 | 1.3 | Tool: SIEM; Tool: UEBA |
| m06-l2 | M06 | EDR and XDR telemetry | 12 | 1.3 | Tool: EDR / XDR; Tool: MDM |
| m06-l3 | M06 | Wireshark and tcpdump | 12 | 1.3 | Tool: Wireshark; Tool: tcpdump |
| m06-l4 | M06 | Snort, Suricata and Zeek | 12 | 1.3 | Tool: Snort / Suricata; Tool: Zeek |
| m06-l5 | M06 | Reputation lookups: WHOIS, AbuseIPDB, VirusTotal | 12 | 1.3 | WHOIS/AbuseIPDB/GeoIP; VirusTotal; OTX/MISP/OpenCTI |
| m06-l6 | M06 | Sandboxes, strings and YARA | 12 | 1.3 | Sandboxing; strings; YARA |
| m06-l7 | M06 | Regular expressions for analysts | 12 | 1.3 | Regular expressions; CyberChef / decoding |
| m06-l8 | M06 | Scripting and data formats: Python, PowerShell, JSON | 12 | 1.3 | Scripting; suspicious commands; file formats |
| m07-l1 | M07 | Threat actors and TTPs | 12 | 1.4 | APT; insider threat; TTPs; attribution |
| m07-l2 | M07 | Intelligence sources and confidence | 12 | 1.4 | OSINT; closed-source; confidence; sharing |
| m07-l3 | M07 | IoCs: atomic, behavioral and the Pyramid of Pain | 12 | 1.4 | IoC usage; atomic vs behavioral; Pyramid of Pain |
| m07-l4 | M07 | STRIDE, threat modeling and threat mapping | 12 | 1.4 | STRIDE; threat mapping; heat maps; ATT&CK mapping |
| m07-l5 | M07 | Hypothesis-driven threat hunting | 11 | 1.4 | Threat hunting |
| m07-l6 | M07 | Cyber deception | 12 | 1.4 | Cyber deception |
| m08-l1 | M08 | Playbooks, runbooks and standardization | 12 | 1.5 | Team coordination; playbook/runbook creation |
| m08-l2 | M08 | SOAR, APIs and webhooks | 12 | 1.5 | SOAR; APIs/webhooks/plug-ins; infrastructure as code |
| m08-l3 | M08 | Enrichment, tuning and dashboards | 12 | 1.5 | Data enrichment; rule tuning; dashboards |
| m08-l4 | M08 | AI use cases in the SOC | 11 | 1.6 | AI use cases |
| m08-l5 | M08 | AI risks and governance | 12 | 1.6 | Hallucinations; data exposure; model poisoning; malicious prompts; AI governance |
| m09-l1 | M09 | Asset inventory and discovery | 12 | 2.1 | Asset inventory; mapping / fingerprinting |
| m09-l2 | M09 | Planning scans around operations | 12 | 2.1 | Scheduling / operations / performance; sensitivity / segmentation |
| m09-l3 | M09 | Internal, external, credentialed and agent scans | 12 | 2.1 | Internal vs external; credentialed vs non-credentialed; agent vs agentless |
| m09-l4 | M09 | Passive scanning and fragile systems | 11 | 2.1 | Passive vs active |
| m09-l5 | M09 | Baselines and regulatory scanning | 12 | 2.1 | PCI DSS / CIS / ISO 27000 baselines; regulatory requirements |
| m10-l1 | M10 | Nmap and network scanner output | 12 | 2.2 | Nmap output; Angry IP / Masscan |
| m10-l2 | M10 | Vulnerability scanner reports | 12 | 2.2 | Nessus / Nuclei / OpenVAS; scanner output interpretation |
| m10-l3 | M10 | Web application scanners | 12 | 2.2 | Burp / ZAP / Nikto |
| m10-l4 | M10 | Cloud assessment tools | 11 | 2.2 | ScoutSuite / Prowler / Trivy / Checkov |
| m10-l5 | M10 | Exploitation frameworks and BAS | 12 | 2.2 | Metasploit; Atomic Red Team / Caldera; Maltego / Recon-ng |
| m10-l6 | M10 | Validating findings: true and false results | 11 | 2.2 | Output interpretation; true/false positives; true/false negatives |
| m11-l1 | M11 | CVSS, EPSS and KEV: three signals, one decision | 15 | 2.3 | CVSS, EPSS, KEV, context |
| m11-l2 | M11 | CVSS metrics in depth | 12 | 2.3 | CVSS metrics |
| m11-l3 | M11 | Context: exposure, asset value and isolation | 12 | 2.3 | Context awareness; asset value |
| m11-l4 | M11 | False positives and false negatives | 11 | 2.3 | True/false positives; true/false negatives |
| m11-l5 | M11 | Zero-days and patch availability | 12 | 2.3 | Patch availability; exploitability; attack surface management |
| m11-l6 | M11 | Building a defensible priority list | 12 | 2.3 | Active exploitation / threat intel; EPSS |
| m12-l1 | M12 | Patching and configuration management | 12 | 2.3 | Patching and configuration management |
| m12-l2 | M12 | Exceptions and compensating controls | 12 | 2.3 | Exceptions; compensating controls |
| m12-l3 | M12 | Secure coding and web vulnerabilities | 12 | 2.3 | Secure coding; web vulns (LFI/RFI/injection/XSS) |
| m12-l4 | M12 | Validating remediation | 11 | 2.3 | Validation of remediation |
| m13-l1 | M13 | Control types and functions | 11 | 2.4 | Control types; control functions |
| m13-l2 | M13 | Risk appetite and risk strategies | 12 | 2.4 | Appetite/residual/inherent; risk strategies |
| m13-l3 | M13 | Policies, governance and SLOs | 12 | 2.4 | Policies, governance and SLOs |
| m13-l4 | M13 | SAST, DAST and SAMM | 12 | 2.4 | SAST; DAST; SAMM |
| m13-l5 | M13 | Supply chain: SCA and SBOM | 12 | 2.4 | Supply chain; SCA; SBOM |
| m14-l1 | M14 | The Cyber Kill Chain | 11 | 3.1 | Cyber Kill Chain |
| m14-l2 | M14 | The Diamond Model | 11 | 3.1 | Diamond Model |
| m14-l3 | M14 | MITRE ATT&CK in practice | 12 | 3.1 | MITRE ATT&CK framework |
| m14-l4 | M14 | OSSTMM and OWASP testing guides | 11 | 3.1 | OSSTMM / OWASP testing frameworks |
| m15-l1 | M15 | Preparation | 11 | 3.2 | IR: preparation |
| m15-l2 | M15 | Detection and analysis | 11 | 3.2 | IR: detection; IR: analysis |
| m15-l3 | M15 | Containment strategies | 12 | 3.2 | IR: containment |
| m15-l4 | M15 | Eradication | 12 | 3.2 | IR: eradication |
| m15-l5 | M15 | Recovery | 12 | 3.2 | IR: recovery |
| m15-l6 | M15 | Post-incident activity | 12 | 3.2 | IR: post-incident |
| m16-l1 | M16 | IR plans, playbooks and roles | 12 | 3.3 | IR/communication plans; playbooks; roles |
| m16-l2 | M16 | Exercises: tabletop and simulation | 11 | 3.3 | Tabletop / simulation |
| m16-l3 | M16 | Log collection, correlation and enrichment | 12 | 3.3 | Log collection; correlation; enrichment; alerts and notifications |
| m16-l4 | M16 | Triage and prioritization | 11 | 3.3 | Triage; prioritization |
| m16-l5 | M16 | Timelines, severity and impact | 12 | 3.3 | Timeline; severity and impact |
| m16-l6 | M16 | Escalation | 12 | 3.3 | Escalation |
| m17-l1 | M17 | Chain of custody and legal hold | 11 | 3.3 | Chain of custody; legal hold |
| m17-l2 | M17 | Data integrity and preservation | 11 | 3.3 | Data integrity validation; preservation |
| m17-l3 | M17 | Isolation and release | 11 | 3.3 | Isolating affected targets; release from isolation |
| m17-l4 | M17 | Remediation, restoration and verification | 11 | 3.3 | Remediation and verification; restoration |
| m17-l5 | M17 | Root cause analysis | 11 | 3.3 | Root cause analysis |
| m17-l6 | M17 | Corrective actions | 11 | 3.3 | Corrective action development |
| m17-l7 | M17 | Forensics workflow end to end | 11 | 3.3 | Preservation; chain of custody |
| m18-l1 | M18 | Scan reports and compliance findings | 11 | 4.1 | Vulnerability scan reports; compliance findings |
| m18-l2 | M18 | Risk scorecards and KPIs | 12 | 4.1 | Risk scorecards; metrics/KPIs |
| m18-l3 | M18 | Action plans and escalation | 11 | 4.1 | Action plans: escalation / dependencies |
| m18-l4 | M18 | Remediation inhibitors | 11 | 4.1 | All four inhibitor categories |
| m18-l5 | M18 | Stakeholders and communication | 11 | 4.1 | Stakeholder identification and communication |
| m19-l1 | M19 | Declaring and escalating incidents | 11 | 4.2 | Incident declaration and escalation |
| m19-l2 | M19 | Executive summaries | 11 | 4.2 | Executive summary |
| m19-l3 | M19 | Communication plans: legal, PR, regulators | 11 | 4.2 | Communication plan; OPSEC communication channels |
| m19-l4 | M19 | Post-incident reports and lessons learned | 11 | 4.2 | Post-incident reporting |
| m19-l5 | M19 | Handover and internal threat reports | 11 | 4.2 | Shift/incident handover; internal threat intel report |
| m19-l6 | M19 | SOC metrics that matter | 11 | 4.2 | Alert volume/FP/TP; MTTD/MTTR; phishing click rate |
| m20-l1 | M20 | Reading CySA+ scenario questions | 11 | 4.2 (supplementary) | exam technique |
| m20-l2 | M20 | PBQ strategy and time management | 11 | 4.2 (supplementary) | exam technique |
| m20-l3 | M20 | Cross-domain case review | 11 | 4.1 (supplementary) | integration |
| m20-l4 | M20 | Final review plan | 11 | 4.1 (supplementary) | study planning |

194 of the 194 subobjectives now have at least one built lesson (see `ACADEMY_OBJECTIVES.json`).
