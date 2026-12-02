from lib import *

OBJ = "CompTIA CySA+ CS0-004 exam objectives, objective 3.1"

L1 = {"id": "m14-l1", "module": "m14", "n": 1, "obj": ["3.1"], "subs": ["Cyber Kill Chain"],
 "title": "The Cyber Kill Chain", "minutes": 35,
 "sources": [OBJ, "Lockheed Martin, 'Intelligence-Driven Computer Network Defense Informed by Analysis of Adversary Campaigns and Intrusion Kill Chains' (Hutchins, Cloppert, Amin, 2011)", "Lockheed Martin Cyber Kill Chain overview"],
 "slides": [
  S("intro", "Introduction", "Break one link, stop the chain", [
    P("An attacker researches a company, builds a malicious document, emails it, exploits a flaw when it's opened, installs a backdoor, connects it to a command server, and finally steals data. If defenders stop any one of those steps, the attack fails."),
    C("must", "The Cyber Kill Chain splits an intrusion into seven stages. Defenders can detect and disrupt at each one; the earlier, the cheaper.", "It gives a shared language for where an attack was caught or missed.")],
    "Ask the learner which stage defenders usually see first."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Name the seven Kill Chain stages in order", "Map evidence and controls to stages", "Use the courses-of-action idea (detect, deny, disrupt, degrade, deceive, destroy)", "Describe the model's limitations")],
    "Objective 3.1 lists the Cyber Kill Chain."),
  S("stages", "Visual diagram", "Seven stages", [
    DIAG(SVG("Cyber Kill Chain stages", 640, 220, [
      ("recon", 10, 20, 145, 55, "1 Reconnaissance", "Research the target"),
      ("weap", 170, 20, 145, 55, "2 Weaponization", "Build the payload"),
      ("deliv", 330, 20, 145, 55, "3 Delivery", "Email, web, USB"),
      ("expl", 490, 20, 140, 55, "4 Exploitation", "Trigger the flaw"),
      ("inst", 90, 120, 145, 55, "5 Installation", "Persistence"),
      ("c2", 250, 120, 145, 55, "6 Command and control", "Remote channel"),
      ("act", 410, 120, 145, 55, "7 Actions", "On objectives", True)],
      "M155 47 L170 47 M315 47 L330 47 M475 47 L490 47 M560 75 L160 120 M235 147 L250 147 M395 147 L410 147"), {
      "recon": "Gathering information: staff names, email formats, exposed services, technologies. Defenders see little of this; reducing public exposure helps.",
      "weap": "Building the attack tool, such as a malicious document paired with an exploit. Happens on the attacker's side, invisible to defenders, though intelligence about tools helps.",
      "deliv": "Sending the weapon: phishing email, malicious website, USB drop. Email filtering, web filtering and user reporting act here.",
      "expl": "Triggering the vulnerability or tricking the user into running code. Patching, application hardening and exploit protection act here.",
      "inst": "Installing malware and persistence such as services, scheduled tasks or Run keys. EDR and application allow-listing act here.",
      "c2": "Establishing a channel for remote control. Egress filtering, DNS filtering and beacon detection act here.",
      "act": "The goal: data theft, encryption, sabotage. DLP, backups and segmentation limit the damage."})],
    "Tap each stage in order."),
  S("coa", "Technical explanation", "Courses of action", [
    T(["Action", "Example at the Delivery stage", "Example at the C2 stage"],
      ["Detect", "Email gateway alert on a malicious attachment", "Beaconing detection in proxy logs"],
      ["Deny", "Block the sender's domain", "Block the C2 domain at DNS"],
      ["Disrupt", "Strip macros from attachments", "Reset the beaconing connections"],
      ["Degrade", "Rate-limit inbound mail from new domains", "Throttle unknown outbound traffic"],
      ["Deceive", "Seeded honeytoken email addresses", "Sinkhole the C2 domain"],
      ["Destroy", "(Usually law enforcement action)", "(Usually law enforcement takedown)"]),
    C("tip", "Map every incident to the stages: where you detected it, where you could have, and which controls failed. That's a ready-made lessons-learned structure.", "It turns a timeline into improvement actions.")],
    "Point out that 'destroy' is rarely available to private organizations."),
  S("demo", "Instructor demonstration", "Watch: mapping an incident", [
    DEMO(("Recon", "Attacker harvested employee names from a social network (no logs)."),
         ("Delivery", "Phishing email with an Excel attachment passed the email filter (missed)."),
         ("Exploitation and installation", "Macro ran PowerShell and created a scheduled task: EDR alerted on the task (detected at stage 5)."),
         ("C2", "Beacon was already active for 20 minutes; blocked by DNS after detection."),
         ("Improve", "Earlier stages: block macros from the internet (delivery/exploitation); alert on Office spawning PowerShell.")),
    C("real", "Detecting at stage 5 instead of 3 meant 20 minutes of attacker access. Each stage earlier shrinks the damage window.", "The model shows exactly where to invest.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: name the stage", [
    CHK("c1", "An implant connects to an attacker's server every 60 seconds for instructions. Which Kill Chain stage is this?",
        ["Command and control", "Installation", "Delivery", "Actions on objectives"], 0,
        ["Correct. The implant has a remote control channel.", "Installation is setting up the malware and persistence.", "Delivery is how the weapon reached the victim.", "Actions are the attacker's end goals, such as theft."],
        "It's a communication channel.",
        [("Blocking macros in documents from the internet acts MOST directly at which stages?",
          ["Delivery and exploitation", "Reconnaissance and weaponization", "Command and control", "Actions on objectives"], 0,
          ["Correct. It stops the delivered document from executing code.", "Those happen on the attacker's side.", "C2 comes after installation.", "Actions come at the end."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Kill Chain traps", [
    C("mistake", "'Attacks always follow every stage in order.' Real attacks loop, skip and repeat stages.", "Use it as a model, not a script."),
    C("mistake", "'It covers every threat.' It's malware and perimeter focused; insider misuse and some cloud attacks fit poorly.", "ATT&CK gives more detail for those."),
    C("mistake", "'Weaponization can be detected.' It happens on the attacker's systems.", "Intelligence about tools is the only visibility.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Order: Reconnaissance, Weaponization, Delivery, Exploitation, Installation, Command and Control, Actions on Objectives", "Mapping evidence and controls to stages", "Courses of action: detect, deny, disrupt, degrade, deceive, destroy", "Limitations: linear, perimeter and malware focused"),
    C("exam", "Expect a scenario with an event and a question asking which stage it represents. Phishing email = delivery; macro execution = exploitation; scheduled task = installation; beacon = C2.", "These four mappings appear often.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Seven stages from reconnaissance to actions on objectives", "Break any link to stop the attack", "Earlier detection means less damage", "It's a model; real attacks aren't perfectly linear")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which stage comes directly after Delivery?", ["Exploitation", "Installation", "Weaponization", "Command and control"], 0, "Delivery is followed by Exploitation."),
       AQ("A user opens a phishing attachment and its macro runs code. Which stage is the code running?", ["Exploitation", "Delivery", "Reconnaissance", "Actions on objectives"], 0, "Code execution on the target is exploitation."),
       AQ("Which stage can defenders see LEAST?", ["Weaponization", "Delivery", "Installation", "Command and control"], 0, "It happens entirely on the attacker's side."),
       AQ("Sinkholing a C2 domain is which course of action?", ["Deceive", "Detect", "Destroy", "Degrade"], 0, "Redirecting the attacker's traffic to a controlled destination deceives them."),
       AQ("What is a common criticism of the Kill Chain?", ["It's linear and perimeter focused", "It has too many stages to remember", "It only applies to cloud attacks", "It can't map phishing attacks"], 0, "It fits insider and some cloud attacks poorly."))],
    "80% passes.")]}

L2 = {"id": "m14-l2", "module": "m14", "n": 2, "obj": ["3.1"], "subs": ["Diamond Model"],
 "title": "The Diamond Model", "minutes": 35,
 "sources": [OBJ, "Caltagirone, Pendergast and Betz, 'The Diamond Model of Intrusion Analysis' (2013)"],
 "slides": [
  S("intro", "Introduction", "Four corners of every intrusion event", [
    P("An analyst finds a phishing email that delivered a loader. Who sent it? What tool did they use? Which servers did they use? Who was targeted? Answering those four questions, and moving from one answer to the next, is how analysts expand a single event into a picture of a campaign."),
    C("must", "The Diamond Model describes every intrusion event with four connected features: adversary, capability, infrastructure and victim. Knowing one lets you pivot to the others.", "Pivoting is how small findings become broad investigations.")],
    "Ask the learner which corner they usually know first. (Victim or infrastructure.)"),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Describe the four core features", "Pivot between features to find related activity", "Describe meta-features such as timestamp, phase and result", "Compare the Diamond Model with the Kill Chain")],
    "Objective 3.1 lists the Diamond Model."),
  S("diamond", "Visual diagram", "The diamond", [
    DIAG(SVG("Diamond Model", 640, 260, [
      ("adv", 245, 10, 150, 60, "Adversary", "Who"),
      ("cap", 20, 100, 170, 60, "Capability", "Tools, malware, TTPs"),
      ("infra", 450, 100, 170, 60, "Infrastructure", "IPs, domains, servers"),
      ("vic", 245, 190, 150, 60, "Victim", "Target, people, assets", True)],
      "M245 50 L190 100 M395 50 L450 130 M190 150 L245 220 M450 150 L395 220 M190 130 L450 130 M320 70 L320 190"), {
      "adv": "The actor behind the event. Often unknown at first; inferred from the other features over time.",
      "cap": "What the adversary used: malware, exploits, tools and techniques.",
      "infra": "What the adversary used to deliver and control the capability: IP addresses, domains, email accounts, hosting.",
      "vic": "Who or what was targeted: organizations, people, email addresses, systems. The victim is usually the starting point for defenders."}),
    C("remember", "Adversary, capability, infrastructure, victim. Every edge is a relationship you can pivot along.", "The four features are the core exam fact.")],
    "Tap each corner."),
  S("meta", "Technical explanation", "Meta-features and pivoting", [
    T(["Meta-feature", "Meaning"],
      ["Timestamp", "When the event happened"],
      ["Phase", "Where it sits in an attack sequence, often using Kill Chain stages"],
      ["Result", "Success, failure or unknown"],
      ["Direction", "For example infrastructure-to-victim or victim-to-infrastructure"],
      ["Methodology", "General class of activity, such as spear phishing"],
      ["Resources", "What the adversary needed: software, knowledge, money, access"]),
    UL("Pivoting: from the victim's malware sample (capability) to its C2 domain (infrastructure), to other victims contacting that domain, to other capabilities hosted on the same server",
       "Activity threads link events into the sequence of one operation; activity groups cluster threads that look like the same adversary"),
    C("tip", "Each pivot should be recorded with its evidence, because weak links (such as shared hosting IPs) can join unrelated activity.", "Pivoting can mislead without care.")],
    "Ask why a shared cloud IP is a weak pivot."),
  S("demo", "Instructor demonstration", "Watch: pivoting", [
    DEMO(("Start (victim)", "Finance employee received a phishing email; loader ran on her laptop."),
         ("Capability", "Sandbox shows the loader family and its config."),
         ("Infrastructure", "Config contains two C2 domains; passive DNS shows both on the same IP."),
         ("Back to victims", "Proxy logs show two more internal hosts contacted those domains last week; neither had alerted."),
         ("Adversary", "The ISAC's report links the loader and domains to a known financially motivated group, at moderate confidence.")),
    C("real", "Pivoting from one victim to the infrastructure found two more infected hosts that no alert had caught.", "That's the practical payoff of the model.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: features", [
    CHK("c1", "In the Diamond Model, a C2 domain used by malware belongs to which feature?",
        ["Infrastructure", "Capability", "Adversary", "Victim"], 0,
        ["Correct. Domains, IPs and servers are infrastructure.", "Capability is the malware or tool itself.", "The adversary is the actor.", "The victim is the target."],
        "Where does the malware connect to?",
        [("An analyst moves from a malware hash to the domains it contacts, then to other hosts contacting those domains. What is this called?",
          ["Pivoting", "Attribution", "Sandboxing", "Triage"], 0,
          ["Correct. Moving between features to find related activity is pivoting.", "Attribution names the actor; this is linking evidence.", "Sandboxing runs the sample; it's one input.", "Triage is deciding what to handle first."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Diamond traps", [
    C("mistake", "'You must know the adversary to use the model.' The adversary is often the last feature identified.", "Start with what you have."),
    C("mistake", "'The Diamond replaces the Kill Chain.' They complement each other; phase is a Diamond meta-feature.", "Use both."),
    C("mistake", "'Every shared indicator means the same actor.' Shared infrastructure and tools can mislead.", "Weigh pivot strength.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Four features: adversary, capability, infrastructure, victim", "Meta-features: timestamp, phase, result, direction, methodology, resources", "Pivoting between features", "Complements the Kill Chain and ATT&CK"),
    C("exam", "Classify each item in a scenario into one of the four features; most Diamond questions reduce to that.", "Feature classification is the core skill.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Every event has an adversary, capability, infrastructure and victim", "Pivot along the edges to find related activity", "Record pivot evidence; avoid weak links", "Use with the Kill Chain for phase")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which Diamond feature describes the malware used?", ["Capability", "Infrastructure", "Victim", "Adversary"], 0, "Tools and malware are capabilities."),
       AQ("Which meta-feature records whether an event succeeded?", ["Result", "Phase", "Direction", "Methodology"], 0, "Result is success, failure or unknown."),
       AQ("Which feature is usually the defender's starting point?", ["Victim", "Adversary", "Resources", "Methodology"], 0, "Defenders see their own affected systems first."),
       AQ("Why is a shared cloud hosting IP a weak pivot?", ["Many unrelated tenants use it", "It can't be resolved in DNS", "It changes every few seconds", "It hides the victim's identity"], 0, "Shared infrastructure links unrelated activity."),
       AQ("Who published the Diamond Model of Intrusion Analysis?", ["Caltagirone, Pendergast and Betz", "Hutchins, Cloppert and Amin", "The MITRE Corporation", "The OWASP Foundation"], 0, "Hutchins, Cloppert and Amin wrote the Kill Chain paper."))],
    "80% passes.")]}

L3 = {"id": "m14-l3", "module": "m14", "n": 3, "obj": ["3.1"], "subs": ["MITRE ATT&CK framework"],
 "title": "MITRE ATT&CK in practice", "minutes": 40,
 "sources": [OBJ, "MITRE ATT&CK (attack.mitre.org): Enterprise matrix, groups, software, mitigations, data sources", "MITRE ATT&CK Navigator"],
 "slides": [
  S("intro", "Introduction", "A shared dictionary of attacker behaviour", [
    P("One vendor's report says 'credential harvesting'. Another says 'LSASS scraping'. Your detection is called 'Mimikatz rule'. All describe the same thing: T1003.001, OS Credential Dumping: LSASS Memory. ATT&CK gives everyone the same name for the same behaviour."),
    C("must", "MITRE ATT&CK is a knowledge base of adversary tactics and techniques based on real-world observations. It's used to describe attacks, map detections, plan testing and share intelligence.", "It's the most widely used framework in modern SOC work.")],
    "Ask the learner where they've seen T-numbers before."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Describe the structure: tactics, techniques, sub-techniques, groups, software, mitigations", "Name the Enterprise tactics", "Map an incident and detections to ATT&CK", "Compare ATT&CK with the Kill Chain")],
    "Objective 3.1 lists the MITRE ATT&CK framework."),
  S("structure", "Technical explanation", "How ATT&CK is organized", [
    T(["Element", "Example"],
      ["Matrices", "Enterprise (Windows, Linux, macOS, cloud, network, containers), Mobile, ICS"],
      ["Tactic (the goal)", "TA0006 Credential Access"],
      ["Technique (the method)", "T1003 OS Credential Dumping"],
      ["Sub-technique", "T1003.001 LSASS Memory"],
      ["Group", "Named threat groups with techniques they've been observed using (G-numbers)"],
      ["Software", "Malware and tools (S-numbers)"],
      ["Mitigations and detections", "M-numbered mitigations; data sources and detection guidance"]),
    T(["Enterprise tactics (in matrix order)"],
      ["Reconnaissance, Resource Development, Initial Access, Execution, Persistence, Privilege Escalation, Defense Evasion"],
      ["Credential Access, Discovery, Lateral Movement, Collection, Command and Control, Exfiltration, Impact"]),
    C("remember", "Tactics are columns (why); techniques are cells (how). The Enterprise matrix has 14 tactics.", "Structure questions are common.")],
    "Point out that ATT&CK is updated regularly."),
  S("uses", "Visual diagram", "Four ways SOCs use ATT&CK", [
    DIAG(SVG("ATT&CK uses", 640, 190, [
      ("describe", 10, 50, 145, 85, "Describe", "Incidents, reports"),
      ("detect", 170, 50, 145, 85, "Detect", "Coverage mapping", True),
      ("test", 330, 50, 145, 85, "Test", "Red and purple teams"),
      ("intel", 490, 50, 140, 85, "Intel", "Group profiles")]), {
      "describe": "Write incident timelines and reports with technique IDs, so readers know exactly what happened.",
      "detect": "Tag every detection rule with the techniques it covers and visualize coverage in ATT&CK Navigator (Module 7).",
      "test": "Plan red team and BAS exercises technique by technique (Module 10) and record which were detected.",
      "intel": "Look up groups that target your sector and prioritize detections for the techniques they use."})],
    "Tap each use."),
  S("compare", "Technical explanation", "ATT&CK vs Kill Chain vs Diamond", [
    T(["Framework", "Strength", "Best for"],
      ["Cyber Kill Chain", "Simple seven-stage sequence", "Explaining an attack's progression; where to break it"],
      ["Diamond Model", "Relationships between adversary, capability, infrastructure and victim", "Pivoting and campaign analysis"],
      ["MITRE ATT&CK", "Detailed, behaviour-level catalogue from real observations", "Detection engineering, testing, intel sharing"]),
    C("compare", "ATT&CK covers what happens after initial access in far more detail than the Kill Chain, which compresses much of it into 'actions on objectives'.", "Post-compromise behaviour is where most detections live.")],
    "Ask which model fits each SOC task."),
  S("demo", "Instructor demonstration", "Watch: mapping an incident", [
    DEMO(("Initial Access", "Phishing attachment: T1566.001 Spearphishing Attachment."),
         ("Execution", "Macro runs PowerShell: T1059.001 PowerShell."),
         ("Persistence", "Scheduled task: T1053.005 Scheduled Task."),
         ("Credential Access", "LSASS dump with comsvcs.dll: T1003.001 LSASS Memory."),
         ("Lateral Movement and Exfiltration", "RDP to a file server (T1021.001), then rclone to cloud storage (T1567.002 Exfiltration to Cloud Storage).")),
    C("tip", "Mapping the incident shows which techniques were detected and which weren't; the undetected ones become the engineering backlog.", "ATT&CK turns incidents into detection roadmaps.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: ATT&CK structure", [
    CHK("c1", "T1003.001 is an example of a:",
        ["Sub-technique", "Tactic", "Group", "Mitigation"], 0,
        ["Correct. The .001 suffix marks a sub-technique of T1003.", "Tactics use TA-numbers, such as TA0006.", "Groups use G-numbers.", "Mitigations use M-numbers."],
        "Look at the decimal suffix.",
        [("A SOC wants to see which techniques used by groups targeting its sector it can't yet detect. What should it do?",
          ["Overlay group techniques on its detection coverage in Navigator", "Sort its open vulnerabilities by their CVSS base scores", "Run a credentialed scan of all of its internet-facing hosts", "Write a new playbook for every Kill Chain stage at once"], 0,
          ["Correct. Comparing layers in ATT&CK Navigator shows coverage gaps.", "CVSS sorting addresses vulnerabilities, not detection coverage.", "Scans find vulnerabilities, not detection gaps.", "Playbooks help response but don't show detection gaps."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "ATT&CK traps", [
    C("mistake", "'Cover every technique.' Prioritize those used by relevant adversaries and that matter in your environment.", "Complete coverage is neither possible nor necessary."),
    C("mistake", "'ATT&CK is a checklist of vulnerabilities.' It describes adversary behaviour, not software flaws.", "CVEs and techniques are different things."),
    C("mistake", "'One detection equals coverage.' Techniques have many procedures; test variants.", "Validate with BAS.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Structure: matrices, tactics (TA), techniques (T), sub-techniques (T.xxx), groups (G), software (S), mitigations (M)", "The 14 Enterprise tactics", "Uses: describe, detect, test, share intelligence", "How it compares with the Kill Chain and Diamond Model"),
    C("exam", "If a question asks which framework BEST supports mapping detection coverage or describing specific adversary behaviours, the answer is ATT&CK.", "Behaviour-level detail is its distinguishing feature.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Tactics are goals; techniques are methods", "Use technique IDs in reports and detections", "Prioritize techniques used by relevant groups", "Combine with the Kill Chain and Diamond Model")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("How many tactics are in the ATT&CK Enterprise matrix?", ["14", "7", "12", "10"], 0, "Fourteen, from Reconnaissance to Impact."),
       AQ("Which tactic covers stealing passwords and hashes?", ["Credential Access", "Discovery", "Collection", "Privilege Escalation"], 0, "Credential Access covers obtaining credentials."),
       AQ("Which ATT&CK identifier prefix denotes a threat group?", ["G", "T", "S", "M"], 0, "G for groups; S software; M mitigations; T techniques."),
       AQ("Which framework is BEST for detection engineering?", ["MITRE ATT&CK", "Cyber Kill Chain", "Diamond Model", "OSSTMM"], 0, "Its technique-level detail maps to detections."),
       AQ("What tool visualizes ATT&CK coverage layers?", ["ATT&CK Navigator", "MITRE Caldera", "Atomic Red Team", "OpenCTI graph view"], 0, "Navigator builds and overlays layers. Caldera and Atomic Red Team run tests, and OpenCTI stores intelligence."))],
    "80% passes.")]}

L4 = {"id": "m14-l4", "module": "m14", "n": 4, "obj": ["3.1"], "subs": ["OSSTMM / OWASP testing frameworks"],
 "title": "OSSTMM and OWASP testing guides", "minutes": 35,
 "sources": [OBJ, "ISECOM, Open Source Security Testing Methodology Manual (OSSTMM) 3", "OWASP Web Security Testing Guide (WSTG)", "OWASP Application Security Verification Standard (ASVS) and Mobile Application Security (MASVS/MASTG)"],
 "slides": [
  S("intro", "Introduction", "Testing with a method, not a hunch", [
    P("Two penetration testers assess the same application. One tries whatever comes to mind. The other works through a published test catalogue, records each test's result, and reports coverage. Only the second can show the client what was and wasn't tested."),
    C("must", "Testing methodologies such as OSSTMM and the OWASP guides make security testing repeatable, complete and comparable.", "Methodology turns testing into evidence.")],
    "Ask why a client cares about test coverage."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Describe OSSTMM's scope and approach", "Describe the OWASP Web Security Testing Guide", "Describe ASVS and the mobile testing standards", "Choose a framework for a testing goal")],
    "Objective 3.1 lists OSSTMM and OWASP testing frameworks."),
  S("osstmm", "Technical explanation", "OSSTMM", [
    UL("Published by ISECOM; a peer-reviewed methodology for testing operational security",
       "Covers channels beyond IT: human (social engineering), physical, wireless, telecommunications and data networks",
       "Emphasizes measurement: it quantifies the attack surface (OSSTMM's 'rav' metric) and the balance of controls, rather than just listing vulnerabilities",
       "Useful for broad assessments of how well an organization's operations resist attack"),
    C("compare", "OSSTMM tests operational security across people, places and networks; OWASP's guides focus on applications.", "Scope decides which to use.")],
    "Ask the learner for an example of a physical-channel test."),
  S("owasp", "Visual diagram", "OWASP's testing family", [
    DIAG(SVG("OWASP testing resources", 640, 190, [
      ("wstg", 10, 50, 190, 85, "WSTG", "How to test web apps", True),
      ("asvs", 225, 50, 190, 85, "ASVS", "What to verify, by level"),
      ("mas", 440, 50, 190, 85, "MASVS / MASTG", "Mobile apps")]), {
      "wstg": "The Web Security Testing Guide: a catalogue of tests with IDs grouped by area, such as information gathering, authentication, session management, input validation (including SQL injection) and business logic.",
      "asvs": "The Application Security Verification Standard: a list of security requirements with three levels, from basic (Level 1) to high-assurance applications (Level 3). Used as a requirements baseline and acceptance criteria.",
      "mas": "MASVS defines mobile app security requirements; MASTG describes how to test them on Android and iOS."}),
    C("remember", "WSTG = how to test; ASVS = what must be true (requirements by level); MASVS/MASTG = the mobile equivalents.", "Distinguishing them is a likely exam item.")],
    "Tap each resource."),
  S("demo", "Instructor demonstration", "Watch: scoping a test", [
    DEMO(("Request", "A bank asks for a test of its new web portal and its branch security."),
         ("Web portal", "Use ASVS Level 2 as the requirements baseline and WSTG test cases to check them; report results per test ID."),
         ("Branch security", "Use OSSTMM's human and physical channels: tailgating attempts, badge checks, phishing calls, with written authorization."),
         ("Mobile app", "Add MASVS requirements and MASTG tests for the banking app."),
         ("Report", "Coverage tables show which tests passed, failed or weren't in scope.")),
    C("tip", "Agree the methodology and scope in the rules of engagement before testing starts.", "It prevents disputes about what was tested.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: choose the framework", [
    CHK("c1", "A team needs a list of security requirements, by assurance level, to accept a new web application. Which resource fits BEST?",
        ["OWASP ASVS", "OWASP WSTG", "OSSTMM", "MITRE ATT&CK"], 0,
        ["Correct. ASVS defines verification requirements at three levels.", "WSTG describes how to test, not leveled requirements.", "OSSTMM is broader operational security testing.", "ATT&CK describes adversary behaviour."],
        "Requirements by level.",
        [("Which methodology covers physical and human (social engineering) testing channels?",
          ["OSSTMM", "OWASP WSTG", "OWASP ASVS", "CVSS"], 0,
          ["Correct. OSSTMM spans human, physical, wireless, telecom and data networks.", "WSTG focuses on web applications.", "ASVS is application requirements.", "CVSS scores vulnerability severity."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Methodology traps", [
    C("mistake", "'The OWASP Top 10 is a testing methodology.' It's an awareness list of risk categories; WSTG is the testing guide.", "Top 10 and WSTG serve different purposes."),
    C("mistake", "'Following a methodology means no creativity.' Methodologies set coverage; testers still think like attackers.", "Structure and creativity work together."),
    C("mistake", "'OSSTMM is only for networks.' It covers people and physical security too.", "Scope matters.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("OSSTMM: ISECOM, operational security, multiple channels, measurement", "WSTG: web test catalogue with IDs", "ASVS: verification requirements, Levels 1-3", "MASVS and MASTG for mobile apps"),
    C("exam", "Match the framework to the need: broad operational testing (OSSTMM), how to test a web app (WSTG), what an app must meet (ASVS).", "Purpose questions are straightforward with this map.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Methodologies make testing repeatable and measurable", "OSSTMM covers human, physical and network channels", "WSTG says how to test; ASVS says what to verify", "Agree methodology and scope before testing")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which organization publishes OSSTMM?", ["ISECOM", "OWASP", "MITRE", "NIST"], 0, "The Institute for Security and Open Methodologies."),
       AQ("Which OWASP resource is a catalogue of web application tests?", ["Web Security Testing Guide", "Top 10 awareness list", "SAMM maturity model", "CycloneDX standard"], 0, "WSTG describes how to test."),
       AQ("How many verification levels does ASVS define?", ["Three", "Five", "Two", "Seven"], 0, "Levels 1 to 3."),
       AQ("Which OWASP pair covers mobile app requirements and testing?", ["MASVS and MASTG", "ASVS and SAMM", "WSTG and ZAP", "SBOM and VEX"], 0, "MASVS sets requirements; MASTG gives tests."),
       AQ("What distinguishes OSSTMM's approach?", ["It measures operational security", "It catalogues web app test cases", "It sets app requirements by level", "It maps attacker techniques by ID"], 0, "OSSTMM quantifies attack surface and controls across channels. Web test cases are WSTG, leveled requirements are ASVS, and technique IDs are ATT&CK."))],
    "80% passes.")]}

LESSONS = [L1, L2, L3, L4]
