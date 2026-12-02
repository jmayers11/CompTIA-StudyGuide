from lib import *

SRC_SOC = ["NIST SP 800-61 Rev. 2, Computer Security Incident Handling Guide", "CompTIA CySA+ CS0-004 exam objectives", "MITRE ATT&CK (attack.mitre.org)"]

L1 = {"id": "m01-l1", "module": "m01", "n": 1, "obj": ["1.3"], "supplementary": True,
 "subs": ["Tool: SIEM", "Tool: EDR / XDR"], "title": "The analyst's job and the SOC tiers", "minutes": 30, "sources": SRC_SOC,
 "slides": [
  S("intro", "Introduction", "A security operations center at 2 a.m.", [
    P("A retail company's SOC has three analysts on the night shift. In one hour their SIEM raises 180 alerts. Most are routine: a backup job that failed, a user who mistyped a password. Two matter: a workstation running encoded PowerShell, and a cloud admin signing in from a new country."),
    P("The job of a cybersecurity analyst is to find those two quickly, work out what they mean, and get the right people moving. CySA+ is built around that job."),
    C("real", "Most SOC work isn't hacking or exploit writing. It's reading evidence, deciding what's real, and communicating clearly under time pressure.", "Knowing what the job actually involves tells you which skills to practise.")],
    "Set expectations: CySA+ tests the analyst's judgment, not offensive skills. Ask the learner what they picture a SOC analyst doing all day."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Describe what a SOC does and the main tools it relies on", "Explain the difference between Tier 1, Tier 2 and Tier 3 work", "Name the other roles a SOC works with: threat hunters, incident responders, engineers and managers", "Describe where a CySA+-level analyst fits"),
    C("exam", "Objective 1.3 expects you to use tools such as SIEM and EDR to determine malicious activity. Knowing who uses which tool, and when, makes scenario questions easier to read.", "Scenario stems often say 'a Tier 1 analyst notices...' or 'the SOC escalates...'; the roles set the context.")],
    "Keep this brief; the rest of the course goes deep on each tool."),
  S("prereq", "Prerequisite knowledge", "Building on Security+", [
    UL("Security+ covered what controls exist: firewalls, IDS/IPS, EDR, SIEM", "CySA+ asks how an analyst uses those controls' output to decide what's happening", "You should already know common attacks (phishing, malware, brute force) by name")],
    "If any Security+ terms feel rusty, the Acronyms and Flashcards tabs are a quick refresher."),
  S("concept", "Conceptual explanation", "How work flows through a SOC", [
    P("Think of the SOC as a funnel. Thousands of events come in at the top; a handful of real incidents come out at the bottom. Each tier narrows the funnel."),
    DIAG(SVG("SOC tier funnel", 640, 260, [
      ("t1", 20, 30, 180, 80, "Tier 1", "Triage alerts"),
      ("t2", 230, 30, 180, 80, "Tier 2", "Investigate incidents"),
      ("t3", 440, 30, 180, 80, "Tier 3", "Hunt and deep analysis", True),
      ("eng", 120, 160, 180, 70, "Security engineering", "Tune tools and rules"),
      ("mgr", 340, 160, 180, 70, "SOC manager", "Priorities and reporting")],
      "M200 70 L230 70 M410 70 L440 70 M210 110 L210 160 M430 110 L430 160"), {
      "t1": "Tier 1 analysts watch the alert queue. They check whether an alert is real, enrich it with context, close false positives and escalate anything suspicious. Speed and consistency matter most.",
      "t2": "Tier 2 analysts take escalated alerts and investigate: they scope how far an attack spread, correlate evidence across sources and lead containment for most incidents.",
      "t3": "Tier 3 covers the deepest work: threat hunting for attackers who haven't triggered alerts, malware analysis, forensics and handling major incidents.",
      "eng": "Security engineers build and tune the tools: SIEM rules, EDR policies, log pipelines and automation. Analysts feed them tuning requests.",
      "mgr": "The SOC manager sets priorities, staffing and escalation paths, and reports metrics such as MTTD and MTTR to leadership."}),
    C("must", "Tier 1 decides 'is this real?'; Tier 2 decides 'how big is it?'; Tier 3 looks for what nobody has alerted on yet.", "Many scenario questions turn on which tier should take the next step.")],
    "Tap each box. Point out that the boundaries vary between organizations, but the progression from triage to investigation to hunting is common."),
  S("technical", "Technical explanation", "The SOC toolset at a glance", [
    T(["Tool", "What it gives the analyst", "Covered in"],
      ["SIEM", "Central search and correlation across logs from many sources", "Module 6"],
      ["EDR / XDR", "Process, file and network activity on endpoints; XDR adds email, cloud and network", "Module 6"],
      ["SOAR", "Automated playbooks: enrichment, ticketing, containment steps", "Module 8"],
      ["Threat intelligence platform", "Indicators and context about attackers", "Module 7"],
      ["Vulnerability scanner", "Known weaknesses on assets", "Modules 9-11"],
      ["Ticketing / case management", "The record of what was found and done", "Module 16"]),
    C("compare", "SIEM vs SOAR: a SIEM finds and correlates; a SOAR acts on what was found by running playbooks.", "The two are often confused in scenario answers.")],
    "Don't dig into each tool yet. The goal is a map the learner can hang later lessons on."),
  S("example", "Real-world example", "One alert, three tiers", [
    DEMO(("Tier 1, 02:14", "An EDR alert fires: powershell.exe with an encoded command on a finance laptop. The analyst checks the user, the parent process (outlook.exe) and the destination domain. It isn't a known admin script, so they escalate."),
         ("Tier 2, 02:40", "The investigator finds the same domain contacted by two more hosts, isolates all three with EDR, and opens an incident."),
         ("Tier 3, next day", "A hunter searches 90 days of logs for the attacker's techniques and finds an older, quieter foothold that never triggered an alert."),
         ("Manager, next week", "The SOC manager reports time to detect and time to contain, and asks engineering to add a detection for the missed technique.")),
    C("tip", "When you escalate, include what you checked and why it matters: user, host, parent process, destination and your reasoning.", "Good handoffs save the next tier from repeating your work.")],
    "Step through and ask: what would Tier 1 need to write in the ticket for Tier 2 to act fast?"),
  S("check1", "Knowledge checkpoint", "Checkpoint: who does it?", [
    CHK("c1", "An alert shows a single failed logon for a service account at 3 a.m., and the account then logged on successfully from its usual server. Who should normally handle it, and how?",
        ["Tier 3, by starting a threat hunt across the domain", "Tier 1, by checking context and closing it if it's routine", "The SOC manager, by reporting it to leadership", "Security engineering, by disabling the account"], 1,
        ["A hunt is far too much effort for one routine-looking event.", "Correct. This is classic Tier 1 triage: check context, document and close if it's benign.", "Single routine events aren't leadership reporting items.", "Disabling a service account could break production; engineering doesn't make that call alone."],
        "Think about which tier handles high-volume, first-look work.",
        [("A Tier 1 analyst confirms ransomware notes on two file servers. What should happen NEXT?",
          ["Close the alert, since EDR already blocked one file", "Escalate to Tier 2 or the incident responders immediately", "Start a 90-day threat hunt before telling anyone", "Wait for the morning shift to review it"], 1,
          ["Partial blocking doesn't mean the incident is over.", "Correct. Confirmed malicious activity on servers needs immediate escalation.", "Hunting comes later; containment can't wait.", "Waiting lets the ransomware spread."])])],
    "Try the first question, then the variant: it moves from routine triage to a clear escalation."),
  S("practice", "Practical application", "Reading a Tier 1 queue", [
    LOG("ALERT 7741  Medium  Failed logons x5 then success   user: j.chen   src: 10.1.4.22 (her laptop)",
        "ALERT 7742  High    Encoded PowerShell from winword.exe   host: FIN-LT-09",
        "ALERT 7743  Low     Antivirus definitions out of date   host: KIOSK-03",
        "ALERT 7744  High    Sign-in from new country, MFA approved   user: admin.cloud"),
    P("A sensible order: 7742 first (malicious-looking execution from an Office app), then 7744 (privileged account, new location, MFA approved, which may mean MFA fatigue), then 7741 (likely a mistyped password, but confirm), and 7743 last (hygiene, not an attack)."),
    C("pbq", "PBQs sometimes give you a queue like this and ask you to order or classify alerts. Look at asset value, privilege and how malicious the behavior looks, not just the severity label.", "The labels come from tool defaults, which don't know your environment.")],
    "Ask the learner to justify each position before reading the paragraph."),
  S("misconceptions", "Common misconceptions", "Myths about SOC work", [
    C("mistake", "'Tier 1 is just clicking close.' Tier 1 decisions set the speed of the whole response; a missed escalation can cost days.", "Triage quality is one of the biggest factors in detection time."),
    C("mistake", "'Higher tiers fix everything.' Tier 2 and 3 depend on clear, accurate tickets from Tier 1.", "Poor handoffs are a common root cause in post-incident reviews."),
    C("mistake", "'The tool's severity is the priority.' Severity labels are generic; your context decides priority.", "This theme comes back in vulnerability and incident prioritization.")],
    "Ask which myth the learner held before this lesson."),
  S("exam", "Important examination concepts", "Reading role cues in a scenario", [
    UL("'Triage', 'first look', 'queue' usually point to Tier 1 actions: validate, enrich, close or escalate", "'Scope', 'correlate', 'contain' point to investigation", "'Proactive', 'no alert', 'hypothesis' point to threat hunting", "'Tune', 'false positives', 'rule' point to engineering work"),
    C("exam", "Answer from the role the question gives you. If the stem says you're Tier 1, the BEST answer is usually to validate and escalate, not to run the whole investigation yourself.", "Choosing an action outside the role is a common way to pick a 'good but wrong' answer.")],
    "This is a habit, not a rule; some questions intentionally put you in a lead role."),
  S("scenario", "Scenario-based exercise", "Order the response", [
    ORD("o1", "An EDR alert shows suspicious encoded PowerShell on one laptop. Arrange the steps in the order a SOC would normally take them.",
        ["Tier 1 validates the alert and gathers context", "Tier 1 escalates with notes on what was checked", "Tier 2 scopes other affected hosts and contains them", "Tier 3 hunts for related activity that never alerted", "Engineering adds a detection for the technique that was missed"],
        [0, 1, 2, 3, 4], "The funnel moves from validation, to escalation with good notes, to scoping and containment, to proactive hunting, and finally to improving detections so the gap doesn't repeat.",
        "Start with the person who sees the alert first.")],
    "Partial credit is shown per position."),
  S("summary", "Lesson summary", "Summary", [
    UL("A SOC turns a flood of events into a few real incidents", "Tier 1 triages, Tier 2 investigates and contains, Tier 3 hunts and does deep analysis", "Engineers build and tune the tools; managers set priorities and report metrics", "Good tickets and handoffs make every tier faster"),
    C("remember", "Validate, enrich, decide, document, escalate: that's the core loop of analyst work.", "You'll use this loop in almost every lab and investigation.")],
    "Suggest downloading the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which activity is MOST typical of Tier 1 SOC work?", ["Reverse engineering a new malware sample in a sandbox", "Validating and enriching alerts from the queue", "Writing and testing new SIEM correlation rules", "Leading the response to a major breach investigation"], 1, "Tier 1 handles the first look at alerts: validate, enrich, close or escalate."),
       AQ("A hunter searches logs for attacker behavior even though no alert has fired. Which tier or role is this?", ["Tier 1 triage", "Security engineering", "Tier 3 threat hunting", "The SOC manager"], 2, "Proactive searching without an alert is threat hunting, usually Tier 3 work."),
       AQ("What is the MAIN difference between a SIEM and a SOAR?", ["A SIEM correlates and alerts; a SOAR runs playbooks to act", "A SOAR stores logs; a SIEM scans for vulnerabilities", "A SIEM works only in the cloud; a SOAR only on-premises", "They're different names for the same product"], 0, "SIEMs find and correlate; SOAR platforms automate the response steps."),
       AQ("A Tier 1 analyst escalates an alert. What should the ticket MOST importantly include?", ["Only the alert ID, so Tier 2 can investigate without bias", "What was checked, what was found and why it's escalated", "The analyst's best guess at the attacker's identity and motive", "A copy of the SIEM rule logic that triggered the alert"], 1, "Context and reasoning let the next tier act without repeating the work."),
       AQ("After an incident, a detection gap is found. Who would normally build the new detection?", ["The SOC manager, who sets detection priorities", "Security engineering, with input from analysts", "Tier 1, while triaging the next similar alert", "The incident commander, before closing the case"], 1, "Engineers build and tune detections; analysts identify what's missing."))],
    "80% passes. Review the concept slide for any misses.")]}

L2 = {"id": "m01-l2", "module": "m01", "n": 2, "obj": ["1.3"], "supplementary": True,
 "subs": ["Tool: SIEM"], "title": "Alert to incident: the life of a ticket", "minutes": 35, "sources": SRC_SOC,
 "slides": [
  S("intro", "Introduction", "Not every alert is an incident", [
    P("NIST defines an event as any observable occurrence, such as a logon or a file being opened. An alert is an event a tool has flagged as worth a look. An incident is an event that actually or imminently threatens confidentiality, integrity or availability, or breaks security policy."),
    P("Most of an analyst's day is spent moving items from 'alert' to a decision: close it, keep watching it, or declare an incident."),
    C("must", "Event, alert and incident are different things. Calling every alert an incident wastes the response team's time; calling an incident 'just an alert' delays containment.", "Getting the terms right is the first step in choosing the right action.")],
    "Write the three words on a whiteboard and have the learner give an example of each."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Distinguish events, alerts and incidents", "Classify an alert as true positive, false positive, benign true positive or false negative", "Describe the stages a ticket moves through", "Write a clear ticket note")],
    "These four outcomes come back in every module."),
  S("concept", "Conceptual explanation", "The four outcomes of a detection", [
    T(["", "Activity is malicious", "Activity is not malicious"],
      ["Tool alerted", "True positive: real threat, correctly caught", "False positive: alert on something harmless"],
      ["Tool stayed quiet", "False negative: real threat missed", "True negative: correctly quiet"]),
    P("A fifth label is common in SOCs: the benign true positive. The rule fired correctly on the behavior it looks for, but the behavior was authorized, such as an admin's approved PowerShell script or a scheduled penetration test."),
    C("compare", "False positive vs benign true positive: a false positive means the rule matched something it shouldn't have; a benign true positive means it matched exactly what it should, but the activity was allowed.", "The fix differs: tune the rule for a false positive; document or allow-list the approved activity for a benign true positive.")],
    "Spend time on the matrix. Ask: which cell is most dangerous? (False negative, because nobody looks.)"),
  S("flow", "Visual diagram", "The life of a ticket", [
    DIAG(SVG("Ticket lifecycle", 640, 200, [
      ("new", 10, 60, 110, 70, "New", "Alert arrives"),
      ("triage", 140, 60, 110, 70, "Triage", "Validate, enrich"),
      ("decide", 270, 60, 110, 70, "Decide", "TP, FP, BTP"),
      ("esc", 400, 10, 110, 70, "Escalate", "Incident opened", True),
      ("close", 400, 120, 110, 70, "Close", "With reason"),
      ("review", 530, 60, 100, 70, "Review", "Tune, learn")],
      "M120 95 L140 95 M250 95 L270 95 M380 85 L400 45 M380 105 L400 155 M510 45 L530 85 M510 155 L530 105"), {
      "new": "The alert lands in the queue with whatever the tool knows: rule name, host, user, time and severity.",
      "triage": "Validate that the data is real and enrich it: who is the user, what is the asset, is the destination known-bad, is there related activity?",
      "decide": "Classify it: true positive, false positive or benign true positive. Record the evidence that supports the call.",
      "esc": "A true positive that needs response becomes an incident and goes to the next tier or the incident team.",
      "close": "False positives and benign activity are closed with a reason, so others can trust the decision later.",
      "review": "Closed tickets feed tuning: repeated false positives become rule changes, and missed detections become new rules."})],
    "Tap each stage. The review stage is what makes the SOC better over time."),
  S("demo", "Instructor demonstration", "Watch: triaging one alert", [
    DEMO(("Alert", "SIEM rule 'Multiple failed logons' fires for user m.lopez: 12 failures in 4 minutes from 10.2.8.15, then a success."),
         ("Enrich the source", "10.2.8.15 is m.lopez's own laptop according to DHCP and the asset inventory."),
         ("Check the user", "The help desk reset her password at 08:55; the failures start at 08:58. Her phone's mail app was still using the old password."),
         ("Decide", "Benign true positive: the rule worked as designed, and the cause is understood."),
         ("Document and close", "Note: 'Failures from user's own laptop after a password reset at 08:55 (ticket HD-4410). Success at 09:02 from the same host. No other sources. Closed as benign.'")),
    C("tip", "Write the closing note for a stranger reading it six months from now. Include the evidence, not just the conclusion.", "Auditors and incident responders often revisit closed alerts.")],
    "Pause at each step and ask what the learner would check next."),
  S("check1", "Knowledge checkpoint", "Checkpoint: classify it", [
    CHK("c1", "A rule alerts on 'PsExec used to run a command on a server'. Investigation shows the IT team ran it during an approved, documented change window. How should it be classified?",
        ["False positive", "Benign true positive", "False negative", "True positive incident"], 1,
        ["The rule matched exactly the behavior it was written for, so it isn't a false positive.", "Correct. The detection was accurate, but the activity was authorized.", "A false negative is a missed detection; this one fired.", "Authorized change-window activity isn't an incident."],
        "Ask whether the rule matched what it was written to catch.",
        [("A malware sample runs on a host and no alert fires. Two weeks later a hunter finds it. What was the original detection outcome?",
          ["True negative", "False positive", "Benign true positive", "False negative"], 3,
          ["True negative means correctly quiet about harmless activity.", "A false positive is an alert on harmless activity.", "Benign true positive needs an alert on authorized activity.", "Correct. Malicious activity that didn't alert is a false negative."])])],
    "Try both versions."),
  S("practice", "Practical application", "A good ticket vs a weak one", [
    T(["Weak note", "Strong note"],
      ["'Looks fine, closing.'", "'Login from 203.0.113.50 matches the user's approved VPN egress. Same device ID as last 30 days. MFA by hardware key. Closed as benign.'"],
      ["'Escalating, weird PowerShell.'", "'powershell.exe -enc launched by winword.exe on FIN-LT-09 at 02:14; decodes to a download from update-cdn-svc[.]com (registered 3 days ago). User opened an invoice attachment at 02:13. Escalating to Tier 2.'"]),
    C("pbq", "Some PBQs ask you to pick the BEST ticket summary or fill in fields. Look for evidence, time, asset, user and a clear decision.", "Specific, evidence-based notes are what the 'best' option usually looks like.")],
    "Have the learner rewrite one weak note of their own."),
  S("misconceptions", "Common misconceptions", "Traps in triage", [
    C("mistake", "'False positive' for everything that turned out fine. If the rule did its job on authorized activity, it's a benign true positive.", "Mislabeling leads to the wrong fix: you might weaken a good rule."),
    C("mistake", "'No alert means no attack.' False negatives are invisible until someone hunts or an outside party reports them.", "This is why threat hunting and detection reviews exist."),
    C("mistake", "Closing without a reason. Undocumented closures can't be audited or learned from.", "Ticket quality is a recurring reporting and audit theme.")],
    "Ask the learner to recall a time an alert turned out fine, and how they'd label it now."),
  S("exam", "Important examination concepts", "What scenarios test here", [
    UL("Telling false positives from benign true positives", "Recognizing that false negatives are the most dangerous outcome", "Choosing 'validate and enrich' before 'contain' when evidence is thin", "Choosing 'escalate' once evidence shows real malicious activity"),
    C("exam", "Objective 2.3 lists true/false positives and negatives as prioritization criteria, and 3.3 covers triage; the same four outcomes apply to scan findings and alerts alike.", "The vocabulary is shared across domains, so learning it once pays off several times.")],
    "Keep it short."),
  S("scenario", "Scenario-based exercise", "Your turn: order the triage steps", [
    ORD("o1", "Arrange these triage steps for a new 'impossible travel' alert in a sensible order.",
        ["Read the alert details: user, locations, times", "Check whether a known VPN or proxy explains the second location", "Look for related activity: MFA prompts, mailbox rules, new devices", "Decide and classify the alert", "Document the evidence and close or escalate"],
        [0, 1, 2, 3, 4], "Start with the facts in the alert, rule out the common benign explanation (VPN egress), look for corroborating malicious signs, then decide and document.",
        "The benign explanation is checked before hunting for related activity.")],
    "Ask why checking the VPN early saves time."),
  S("summary", "Lesson summary", "Summary", [
    UL("Event: anything observable. Alert: an event a tool flagged. Incident: a real or imminent threat or a policy violation", "Outcomes: true positive, false positive, benign true positive, false negative, true negative", "Ticket stages: new, triage, decide, escalate or close, review", "Strong notes include the evidence, the time, the asset, the user and the decision")],
    "Download the summary for later."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("A detection rule fires on a vulnerability scanner's approved weekly scan. What is this?", ["False negative", "Benign true positive", "True positive incident", "True negative"], 1, "The rule matched real scanning, but the scan was authorized."),
       AQ("Which detection outcome is generally the MOST dangerous?", ["False positive", "True negative", "False negative", "Benign true positive"], 2, "Missed malicious activity gets no response at all."),
       AQ("Under NIST's definitions, which is an incident?", ["A user logs on successfully", "A firewall blocks a port scan from the internet", "An attacker encrypts files on a file server", "An antivirus definition update completes"], 2, "Encrypting files threatens availability and integrity; the others are events."),
       AQ("A rule keeps alerting on a harmless backup job because it matches its file names. What is the BEST long-term fix?", ["Disable the rule until the backup software is replaced", "Tune the rule with a narrow, documented exclusion", "Lower the rule's severity so the alerts sort last", "Have analysts close these alerts as false positives"], 1, "A narrow, documented exclusion keeps the rule useful and removes the noise."),
       AQ("Which ticket note is MOST useful?", ["'Benign: user error after a password change. Closed per the standard triage procedure.'", "'Twelve failed logons then a success for m.lopez. Possible brute force; monitoring it.'", "'Failures from user's own laptop after a reset at 08:55 (HD-4410); closed as benign.'", "'Matches the known pattern of mobile mail apps retrying old passwords; closed as benign.'"], 2, "Specific evidence and a reason make the decision auditable."))],
    "80% passes.")]}

L3 = {"id": "m01-l3", "module": "m01", "n": 3, "obj": ["1.3"],
 "subs": ["File formats: JSON/XML/YAML/EVTX", "Pattern recognition: regular expressions"], "title": "Reading evidence: logs, telemetry and context", "minutes": 40,
 "sources": ["Microsoft Learn: Windows security auditing events (4624, 4625, 4688)", "RFC 5424, The Syslog Protocol", "Microsoft Sysinternals Sysmon documentation", "CompTIA CySA+ CS0-004 exam objectives, objective 1.3"],
 "slides": [
  S("intro", "Introduction", "Evidence is only useful if you can read it", [
    P("An analyst's raw material is evidence: log lines, endpoint telemetry, packet captures and the context around them. Two analysts can look at the same line and reach different conclusions, because one of them knows what each field means."),
    P("This lesson teaches a repeatable way to read any log line, whatever its format."),
    C("must", "Every log record answers the same questions: when, where, who, what, and with what result. Find those five fields first.", "It works for Windows events, syslog, JSON cloud logs and firewall logs alike.")],
    "Ask the learner to name three log sources they've seen before."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Pull the when, where, who, what and result out of a log record", "Recognize Windows Event Log, syslog and JSON formats", "Explain the difference between logs and endpoint telemetry", "Add context to a log line to judge whether it's suspicious")],
    "These skills are the base for SIEM, EDR and forensics lessons."),
  S("concept", "Conceptual explanation", "The five questions of a log line", [
    DIAG(SVG("Anatomy of a log record", 640, 190, [
      ("when", 10, 60, 115, 70, "When", "Timestamp, zone"),
      ("where", 135, 60, 115, 70, "Where", "Host, IP, app"),
      ("who", 260, 60, 115, 70, "Who", "User, process"),
      ("what", 385, 60, 115, 70, "What", "Action, object"),
      ("result", 510, 60, 120, 70, "Result", "Success, failure", True)]), {
      "when": "The timestamp, ideally in UTC with a time zone. Without reliable time you can't build a timeline or correlate sources (Module 2, Lesson 3).",
      "where": "The system that produced the record and any network addresses: hostname, source and destination IP, application or cloud service.",
      "who": "The identity behind the action: a user account, a service account, or a process ID and image path.",
      "what": "The action and its target: logon, file read, process start, API call, firewall rule match.",
      "result": "Whether it worked: success or failure, allowed or blocked, and often an error or status code."})],
    "Have the learner tap each field, then find all five in the next slide's examples."),
  S("formats", "Technical explanation", "Three common formats", [
    LOG("<86>1 2026-11-30T14:02:11Z web01 sshd 2231 - - Failed password for invalid user admin from 198.51.100.23 port 51144 ssh2",
        "EventID 4625  2026-11-30 14:03:05 UTC  DC01  Account: svc_backup  Logon Type: 3  Source: 10.1.4.22  Status: 0xC000006A",
        '{"time":"2026-11-30T14:04:40Z","user":"admin.cloud","op":"ConsoleLogin","src":"203.0.113.9","mfa":true,"result":"Success"}'),
    T(["Format", "Where you see it", "Reading tips"],
      ["Syslog (RFC 5424 / 3164)", "Linux, network devices, appliances", "<PRI> encodes facility and severity; the message part varies by application"],
      ["Windows Event Log (.evtx)", "Windows hosts, domain controllers", "The Event ID tells you the event type; fields like Logon Type and Status explain it"],
      ["JSON", "Cloud services, SaaS, EDR exports", "Key-value pairs; nested objects; easy to parse and query"]),
    C("remember", "Windows Event IDs worth knowing now: 4624 successful logon, 4625 failed logon, 4688 process created, 4720 account created, 1102 audit log cleared. Status 0xC000006A means a bad password for a valid account.", "These IDs appear constantly in SOC work and in scenario questions.")],
    "Read each line aloud field by field. Point out that the same story (failed logons) looks different in each format."),
  S("telemetry", "Visual diagram", "Logs vs telemetry", [
    T(["", "Logs", "Endpoint telemetry (EDR, Sysmon)"],
      ["What", "Records an application or OS chooses to write", "Continuous recording of process, file, registry and network activity"],
      ["Strength", "Authentication, configuration and application events", "Parent-child process chains and command lines"],
      ["Gap", "Often lacks process detail", "Usually lacks business context, such as who approved a change"]),
    C("compare", "A 4688 event can record that a process started; Sysmon Event 1 and EDR add the hash, the parent process and the full command line, which is often what proves an attack.", "Choosing the data source that actually answers the question is a frequent exam skill.")],
    "Ask: which source would show that Word launched PowerShell?"),
  S("demo", "Instructor demonstration", "Watch: adding context", [
    DEMO(("The line", "EventID 4624, Logon Type 10 (RemoteInteractive, RDP), account j.ruiz, source 203.0.113.77, host FIN-SRV-02, 03:12 UTC."),
         ("Who is j.ruiz?", "HR says j.ruiz is an accounts clerk who works 08:00-17:00 local time and has never had RDP access to finance servers."),
         ("Where is 203.0.113.77?", "It isn't the company VPN range; reputation lookups show it's a hosting provider."),
         ("Anything related?", "Ten minutes earlier there were 40 failed logons for j.ruiz from the same IP."),
         ("Conclusion", "A brute-forced or guessed password used for RDP from outside. True positive; escalate and disable the account.")),
    C("tip", "A single log line rarely proves anything. Context about the user, the asset and the source is what turns data into a decision.", "This is why enrichment is a core SOC skill.")],
    "Reveal one step at a time."),
  S("check1", "Knowledge checkpoint", "Checkpoint: which field matters?", [
    CHK("c1", "You need to know whether a failed logon was a wrong password or a non-existent account. Which field in a Windows 4625 event tells you?",
        ["The Logon Type field", "The Status / Sub Status code", "The Workstation Name field", "The Authentication Package"], 1,
        ["Logon Type tells you how the logon was attempted, such as network or interactive.", "Correct. The status codes give the reason, such as 0xC000006A (bad password) or 0xC0000064 (no such user).", "The workstation name tells you where it came from, not why it failed.", "The authentication package (NTLM or Kerberos) shows how the logon was attempted, not why it failed."],
        "Look for the field that explains why something failed.",
        [("Which Windows Logon Type indicates a Remote Desktop logon?", ["Type 2", "Type 3", "Type 5", "Type 10"], 3,
          ["Type 2 is an interactive logon at the console.", "Type 3 is a network logon, such as accessing a file share.", "Type 5 is a service logon.", "Correct. Type 10 is RemoteInteractive, used by RDP."])])],
    "Both versions use fields from the formats slide."),
  S("practice", "Practical application", "Spot the suspicious line", [
    LOG("08:01 4624 Type 2  user: a.patel   host: HR-LT-04   (her own laptop)",
        "08:15 4624 Type 3  user: svc_backup host: FS-01 from BACKUP01",
        "02:47 4688  powershell.exe -nop -w hidden -enc SQBFAFgA...  parent: winword.exe  host: FIN-LT-09",
        "09:30 4624 Type 10 user: it.admin  host: APP-02 from JUMP-01 (approved jump host)"),
    P("The 02:47 line stands out: an encoded, hidden PowerShell command started by Word on a finance laptop in the middle of the night. The others are normal for their users and hosts."),
    C("cmd", "Decoding Base64 PowerShell: in PowerShell, [Text.Encoding]::Unicode.GetString([Convert]::FromBase64String('<string>')). The -enc parameter expects UTF-16LE text, so a plain base64 -d shows null bytes between characters.", "Decoding the command is often the fastest way to confirm what it does.")],
    "Have the learner decode a short example in the Commands & Queries tab if they want hands-on practice."),
  S("misconceptions", "Common misconceptions", "Reading traps", [
    C("mistake", "Trusting local time. Logs from different systems may use different time zones; convert to UTC before comparing.", "Time zone mistakes break timelines and correlation."),
    C("mistake", "Reading the Event ID alone. 4624 is any successful logon; the Logon Type and source decide whether it's suspicious.", "Most events are only meaningful with their fields."),
    C("mistake", "Assuming one source tells the whole story. Combine authentication logs, endpoint telemetry and network data.", "Attackers often look normal in any single source.")],
    "Ask which trap they'd most likely fall into under time pressure."),
  S("exam", "Important examination concepts", "What objective 1.3 expects", [
    UL("Recognize common data formats: JSON, XML, YAML, Windows EVTX, syslog", "Pick the data source that answers the question", "Use patterns such as regular expressions to find indicators in large logs", "Interpret suspicious commands, such as encoded PowerShell"),
    C("exam", "Expect exhibits: a few log lines followed by a question about what happened. Find the five fields, then the line that doesn't fit its user or host.", "It's a reliable method for any log exhibit.")],
    "Keep it short."),
  S("scenario", "Scenario-based exercise", "Your turn: pick the best source", [
    CHK("c2", "An analyst must prove which process opened a connection to a suspicious IP from a laptop. Which data source is BEST?",
        ["Firewall logs", "EDR or Sysmon network connection events", "DHCP logs", "The Windows Security log's 4624 events"], 1,
        ["Firewall logs show the connection, but not which process made it.", "Correct. EDR and Sysmon Event 3 record the process image and ID behind each connection.", "DHCP shows which host had which IP, not processes.", "4624 records logons, not network connections by process."],
        "Which source records both the process and the network connection?")],
    "This links to Module 6 on EDR."),
  S("summary", "Lesson summary", "Summary", [
    UL("Every record answers when, where, who, what and result", "Formats: syslog, Windows Event Log, JSON; the fields matter more than the format", "Telemetry adds process detail that logs often lack", "Context about users, assets and sources turns a line into a decision")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which Windows Event ID records a failed logon?", ["4624", "4688", "4625", "1102"], 2, "4625 is a failed logon; 4624 is a success, 4688 a process start and 1102 a cleared log."),
       AQ("What does Status 0xC000006A in a 4625 event indicate?", ["The user name doesn't exist in the domain", "The password was wrong for a valid account", "The account is locked out after repeated failures", "The account isn't allowed this logon type"], 1, "0xC000006A is a bad password; 0xC0000064 is an unknown user name."),
       AQ("Which source would BEST show that winword.exe started powershell.exe?", ["Firewall logs filtered by the laptop's IP", "DNS query logs from the internal resolver", "EDR or Sysmon process creation events", "Proxy logs showing the user's web traffic"], 2, "Process creation telemetry records the parent-child chain."),
       AQ("Why should analysts convert timestamps to UTC before correlating?", ["UTC timestamps can't be altered by attackers", "Sources may use different time zones, breaking the order", "Most SIEMs reject events stamped in local time", "UTC is required for log hashing to succeed"], 1, "Mixed time zones put events in the wrong order."),
       AQ("A JSON cloud log shows a successful console login. What should the analyst check NEXT to judge it?", ["The JSON schema version the provider used", "Context: the user's usual locations, devices and MFA", "Whether the event was parsed into the right fields", "The provider's service status page for that time"], 1, "Context decides whether a technically normal event is suspicious."))],
    "80% passes.")]}

L4 = {"id": "m01-l4", "module": "m01", "n": 4, "obj": ["1.1"], "supplementary": True, "subs": [],
 "title": "How CySA+ scenario questions are built", "minutes": 25,
 "sources": ["CompTIA CySA+ V4 exam details (comptia.org): up to 85 questions, 165 minutes, 750 on a 100-900 scale", "CompTIA CySA+ CS0-004 exam objectives"],
 "slides": [
  S("intro", "Introduction", "Knowing the material isn't the whole battle", [
    P("CySA+ questions rarely ask for a definition. They describe a situation and ask what you'd do or conclude. Several answers can be technically true; only one is the best fit for the situation described."),
    P("This lesson shows how those questions are put together so you can read them the way the writer intended."),
    C("real", "The exam's own description says it validates detecting, analyzing and responding to threats, so expect scenarios rather than recall.", "Practising recall alone tends to leave a gap on scenario questions.")],
    "Ask the learner how their Security+ exam felt: recall or scenarios?"),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Break a scenario question into its parts", "Use qualifiers such as BEST, FIRST and MOST likely correctly", "Eliminate answers that are true but don't fit", "Approach performance-based questions with a plan")],
    "This lesson is about method. Later modules supply the content."),
  S("anatomy", "Conceptual explanation", "Anatomy of a scenario question", [
    DIAG(SVG("Parts of a scenario question", 640, 200, [
      ("role", 10, 20, 145, 70, "Your role", "Who you are"),
      ("situation", 165, 20, 145, 70, "Situation", "What's happening"),
      ("detail", 320, 20, 145, 70, "Key detail", "The deciding fact"),
      ("qual", 475, 20, 155, 70, "Qualifier", "BEST, FIRST, MOST", True),
      ("opts", 165, 120, 300, 70, "Options", "One best answer, three plausible ones")],
      "M310 90 L315 120"), {
      "role": "'You are a Tier 1 analyst' or 'As the vulnerability manager' sets which actions are yours to take.",
      "situation": "The background: an alert, a scan result, an incident in progress.",
      "detail": "Usually one fact decides the answer: 'internet-facing', 'in KEV', 'the CISO is unreachable', 'logs are retained 14 days'. Underline it.",
      "qual": "BEST means the most appropriate of several valid options; FIRST means the correct next step in a sequence; MOST likely means the most probable explanation of the evidence.",
      "opts": "Wrong options are usually real actions that are too early, too late, too drastic or aimed at the wrong problem."})],
    "Tap each part. Then show the same question with a different qualifier and how the answer changes."),
  S("qualifiers", "Technical explanation", "What each qualifier asks for", [
    T(["Qualifier", "What it asks", "Common trap"],
      ["FIRST / NEXT", "The correct step at this point in the process", "Picking a good step that belongs later, like eradicating before containing"],
      ["BEST", "The most effective, appropriate option in context", "Picking a true statement that doesn't address the problem"],
      ["MOST likely", "The explanation that best fits the evidence", "Picking a possible but less likely cause"],
      ["Select TWO", "Two options that are both needed", "Picking two that overlap and leave a gap"]),
    C("exam", "FIRST questions are about order: preserve before you reimage, contain before you eradicate, validate before you escalate.", "Sequencing errors are one of the most common ways to miss scenario questions.")],
    "Ask the learner to recall an IR order from Security+: preparation, detection, containment..."),
  S("demo", "Instructor demonstration", "Watch: working one question", [
    DEMO(("The question", "'A SOC analyst sees ransomware encrypting files on one workstation. What should the analyst do FIRST?' Options: reimage the workstation; isolate it from the network; notify all staff; restore from backup."),
         ("Role and qualifier", "You're the SOC analyst, and FIRST asks for the immediate next step."),
         ("Key detail", "Encryption is happening now on one workstation, so spread is the danger."),
         ("Eliminate", "Reimage and restore are recovery steps that come later and destroy evidence; notifying all staff isn't the immediate technical priority."),
         ("Answer", "Isolate the workstation. It stops the spread and preserves evidence.")),
    C("remember", "Ask of each wrong option: too early, too late, too drastic, or the wrong problem?", "Those four labels explain most distractors.")],
    "Have the learner choose before revealing the elimination step."),
  S("check1", "Knowledge checkpoint", "Checkpoint: find the key detail", [
    CHK("c1", "'A scan shows a CVSS 9.8 flaw on an isolated lab server and a CVSS 7.2 flaw on the internet-facing payment API listed in CISA KEV. Which should be fixed FIRST?' Which detail decides this question?",
        ["The lab server is a test system with no real users", "The API is internet-facing and its flaw is in KEV", "The 9.8 score is much higher than the 7.2 score", "Both flaws were found in the same weekly scan"], 1,
        ["It's relevant, but the exposure and KEV status of the API are what decide the order.", "Correct. Exposure plus known exploitation outweighs the higher score on an isolated system.", "The score difference is the trap; it's what the question wants you to look past.", "When the flaws were found doesn't change their risk."],
        "Which fact changes the risk the most?")],
    "Links back to the Module 11 sample lesson."),
  S("pbq", "Practical application", "A plan for performance-based questions", [
    UL("Read the whole task and every tab before changing anything", "Note exactly what's asked: classify, order, configure, select lines", "Do the parts you're sure of first; partial credit may be possible", "Watch the clock: if a PBQ runs long, flag it, move on and come back"),
    C("pbq", "PBQs often appear at the start of the exam. Many candidates skip them, answer the multiple choice, then return; the app's Exam-day rehearsal lets you practise either approach.", "Time management on PBQs is a common reason candidates run short of time.")],
    "Mention the Exam-day rehearsal and Messy PBQs quick starts in Exam Mode."),
  S("misconceptions", "Common misconceptions", "Test-taking traps", [
    C("mistake", "'Pick the most technical answer.' The best answer fits the role and situation, even if it's simple.", "Over-engineered answers are a common distractor."),
    C("mistake", "'True means correct.' Several options are usually true statements; only one answers the question asked.", "Read the question again before choosing."),
    C("mistake", "Leaving questions blank. A guess can't cost you more than a blank, so answer everything.", "Unanswered questions get no credit.")],
    "Ask the learner which trap cost them points on Security+."),
  S("exam", "Important examination concepts", "Exam format facts", [
    T(["Item", "CS0-004"], ["Questions", "Up to 85, multiple choice and performance-based"], ["Time", "165 minutes"], ["Passing score", "750 on a scale of 100-900"]),
    C("exam", "With up to 85 questions in 165 minutes you have under 2 minutes per question on average, and PBQs take longer.", "Pacing is part of preparation, not something to discover on exam day.")],
    "These are the published figures from CompTIA's exam page."),
  S("scenario", "Scenario-based exercise", "Your turn: label the distractors", [
    ORD("o1", "For 'An attacker has domain admin. What should the team do FIRST?', order these options from the BEST first step to the least appropriate first step.",
        ["Quietly scope compromised accounts and hosts", "Reset all domain admin passwords now", "Reimage every server in the domain", "Post a warning to all staff on the intranet"],
        [0, 1, 2, 3], "Scoping first lets you evict the attacker everywhere at once. Resetting passwords immediately is a real step but tips off the attacker early. Reimaging everything is drastic and destroys evidence. A public staff warning doesn't address the attacker at all.",
        "Which option gathers information without alerting the attacker?")],
    "Discuss why 'reset passwords now' is tempting."),
  S("summary", "Lesson summary", "Summary", [
    UL("Parts of a question: role, situation, key detail, qualifier, options", "FIRST is about order; BEST is about fit; MOST likely is about evidence", "Label distractors: too early, too late, too drastic, wrong problem", "Plan for PBQs and pace yourself: up to 85 questions in 165 minutes")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("A question asks what to do FIRST after confirming malware on a laptop. Which option type is MOST often wrong for FIRST?", ["Isolating the laptop from the network", "A recovery step such as reimaging it", "Capturing memory before shutting down", "Escalating to Tier 2 with your notes"], 1, "Recovery steps come after containment and evidence collection."),
       AQ("What does a BEST qualifier ask for?", ["The option that resolves the issue fastest", "The most appropriate option for the situation", "The option with the lowest cost and effort", "Any option that's a technically true statement"], 1, "BEST means the most appropriate of several valid options in context."),
       AQ("What is the average time per question if you use the full 165 minutes for 85 questions?", ["About 1 minute", "About 1.9 minutes", "About 3 minutes", "About 4 minutes"], 1, "165 / 85 is roughly 1.9 minutes, and PBQs take longer than that."),
       AQ("Which is the BEST approach to an unfamiliar PBQ that's taking too long?", ["Keep working until it's finished", "Leave it blank permanently", "Flag it, move on and return later", "Restart the exam"], 2, "Flagging protects your time for the questions you can answer."),
       AQ("Several answers are technically true. What should you do?", ["Pick the option with the most technical detail", "Re-read the stem and pick the one that fits its key detail", "Pick the option that would be most thorough overall", "Pick the option that's most often true in practice"], 1, "Only the option that fits the key detail and qualifier is best."))],
    "80% passes.")]}

LESSONS = [L1, L2, L3, L4]
