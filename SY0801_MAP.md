# Security+ SY0-801 map

Date: December 23, 2026. Source: CompTIA Security+ SY0-801 (V8) exam objectives, document version 2.0. No app content was changed.

**How to read it:** a topic is *covered* when at least 3 of our 1,720 Security+ questions test it (in the question, the right answer or the reason), *thin* with 1 or 2, and *missing* with none. Matching is by keyword, so counts are a guide. CompTIA says its lists are examples, so other topics can appear on the exam.

## Result

| | Topics | Share |
|---|---|---|
| Covered | 286 | 73% |
| Thin | 35 | 9% |
| Missing | 70 | 18% |

## By objective

| Objective | Covered | Missing | Thin |
|---|---|---|---|
| 1.1 Explain security concepts and controls | 8 of 8 | none | none |
| 1.2 Change management (scenario) | 13 of 15 | Fail forward | SOPs |
| 1.3 Cryptographic solutions | 16 of 17 | none | Self-signed and third-party certificates |
| 2.1 Characteristics of threats and vulnerabilities | 5 of 7 | Vulnerability life cycle | CWE |
| 2.2 Threat actors and motivations | 9 of 11 | Terrorist | General curiosity |
| 2.3 Threat vectors and sources | 18 of 24 | RCS, Instant messaging and collaboration tools, Fake CAPTCHA | QR codes, Embedded macros, RTF and PDF attachments |
| 2.4 Vulnerabilities and attack surfaces | 17 of 21 | Large language models | Malicious update, Hardcoded secrets, Unsafe exception handling |
| 2.5 Indicators of malicious activity (scenario) | 30 of 33 | User enumeration | Forced entry, Quishing |
| 2.6 AI threats and vulnerabilities | 0 of 13 | Model manipulation, Poisoning, Prompt injection, Explainability, Hallucinations, Jailbreaking an AI, Evasion, Privacy in AI, Ethical considerations, AI session hijacking, AI code execution | Data loss through AI, Bias |
| 3.1 Architecture models | 13 of 16 | Power and compute, Ease of recovery | Scalability |
| 3.2 Managing the architecture (scenario) | 10 of 13 | End-to-end encrypted messaging, SSE, gMSA | none |
| 3.3 Protecting data | 10 of 15 | Structured and unstructured, Data transposition, Data operator and subprocessor | Deidentification, Child or minor data |
| 3.4 Resilience and recovery | 11 of 14 | Autoscaling | Surge protector and RPS, Restoration testing |
| 4.1 Mitigating controls (scenario) | 18 of 23 | Canary account, WIPS, Captive portal, BIMI | Secrets scanning |
| 4.2 Asset management | 4 of 4 | none | none |
| 4.3 Vulnerability management (scenario) | 5 of 9 | IPAM | CSPM, Penetration test report, Responsible disclosure |
| 4.4 Alerting and monitoring | 11 of 12 | Network management systems | none |
| 4.5 Identity and access management (scenario) | 16 of 20 | Emergency access accounts, Backup codes | Identity proofing, Compromised credential monitoring |
| 4.6 Automation and orchestration (scenario) | 9 of 12 | Agentic AI, AI chatbots and predictive analysis, AI-augmented baselines | none |
| 4.7 Incident response | 11 of 15 | External advisory, Negotiation, Law enforcement, Post-incident report | none |
| 4.8 Data sources for investigations (scenario) | 8 of 12 | IPFIX, Memory dump, Log parsing | Physical access logs |
| 5.1 Governance, risk and compliance artifacts | 6 of 12 | Advisories, RFCs, Runbooks, Vulnerability disclosure policy | Clean desk, Privacy policy |
| 5.2 Risk management | 7 of 9 | none | Asset and risk identification, Residual risk |
| 5.3 Third-party risk | 10 of 15 | RFP, RFI, RFQ, Expression of interest, SLO, Staffing, geography, ROI limits | Conflict of interest |
| 5.4 Compliance | 6 of 12 | AML/CTF, Anti-bribery, Opt-in and opt-out, Data correction, Processing restriction, Legal orders | none |
| 5.5 Audits and assessments | 10 of 18 | Sampling, MITRE ATT&CK, Cyber Kill Chain, Diamond Model, Audit charter, Functional testing, Behavioral testing | Assertion |
| 5.6 Security awareness (scenario) | 5 of 11 | LMS and self-service portals, One-to-one and one-to-many, Behavior risk scoring | Onboarding training, Situational awareness, Operational security |

## Not named in SY0-801

About 70 current questions have answers on topics the new objectives no longer name: blockchain, key stretching, steganography, fences, bollards and motion sensors, RTOS and embedded systems, wireless surveys and WPA3 setup, RADIUS and TACACS+, SASE and SD-WAN, VM escape, COPE and CYOD, EAP types and classic ciphers. Keep them for SY0-701. Review each one before using it for SY0-801.

## Exam weights

| Domain | SY0-701 | SY0-801 | Questions we have now |
|---|---|---|---|
| 1 General Security Concepts | 12% | 16% | 240 |
| 2 Threats, Vulnerabilities, and Attacks | 22% | 24% | 358 |
| 3 Security Architecture | 18% | 19% | 318 |
| 4 Security Operations | 28% | 27% | 477 |
| 5 Security Program Management and Oversight | 20% | 14% | 327 |

Counts use the SY0-701 domains. Some questions will move; for example, mitigation techniques are now in 4.1.

## Plan

1. Write about 280 questions: 3 for each missing topic and 2 for each thin one, with more for 2.6 (AI).
2. Tag every Security+ question with its SY0-801 objective, or as SY0-701 only.
3. Write about 8 PBQs, starting with the scenario objectives.
4. Build 5 practice exams with the new weights, kept separate from the 18 SY0-701 exams.
5. Add an exam version choice in Security+. New users start on SY0-801; existing users stay on SY0-701 until they switch. History stays with its version.
6. Update acronyms and notes.
7. Retire SY0-701 after its English exam closes on June 11, 2027.

Rerun the count: `node tools/sy0801/map.js`
