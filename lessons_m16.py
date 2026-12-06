from lib import *

OBJ = "CompTIA CySA+ CS0-004 exam objectives, objective 3.3"
NIST = "NIST SP 800-61 Rev. 2, Computer Security Incident Handling Guide (and Rev. 3, 2025)"

L1 = {"id": "m16-l1", "module": "m16", "n": 1, "obj": ["3.3"],
 "subs": ["Developing plans: IR plan / communication plan", "Creating playbooks", "Defining roles"],
 "title": "IR plans, playbooks and roles", "minutes": 40,
 "sources": [OBJ, NIST, "CISA Incident Response Playbooks", "FEMA Incident Command System (role concepts)"],
 "slides": [
  S("intro", "Introduction", "Who's in charge at 3 a.m.?", [
    P("During a breach, the SOC lead, the IT director and the CFO each give different instructions. Nobody knows who can authorize taking the website offline or who should talk to the press. The technical work is sound; the incident still goes badly because roles and authority were never written down."),
    C("must", "An IR plan sets authority, scope, severity levels and roles; a communication plan sets who says what to whom; playbooks set the steps for each incident type.", "Clear roles prevent conflicting decisions under pressure.")],
    "Ask who can authorize a production shutdown in the learner's organization."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Describe what an IR plan contains", "Describe a communication plan", "Build a playbook for an incident type", "Define incident roles such as incident commander and scribe")],
    "Objective 3.3 lists plans, playbooks and roles."),
  S("plan", "Technical explanation", "Inside the IR plan", [
    T(["Section", "Contents"],
      ["Purpose, scope and authority", "What's covered; who can declare incidents and authorize actions"],
      ["Definitions and severity levels", "What counts as an incident; SEV levels with examples"],
      ["Roles and contacts", "Team members, backups, external parties"],
      ["Process", "Phases from preparation to post-incident; links to playbooks"],
      ["Communication", "Internal and external notification rules (or a separate communication plan)"],
      ["Reporting obligations", "Regulatory and contractual deadlines"],
      ["Metrics and review", "How the plan is measured and updated"]),
    C("tip", "Keep the plan short and decision-focused; put technical steps in playbooks and runbooks.", "A 200-page plan won't be read during an incident.")],
    "Ask which section the learner thinks is most often missing."),
  S("roles", "Visual diagram", "Incident roles", [
    DIAG(SVG("Incident roles", 640, 220, [
      ("ic", 245, 10, 150, 60, "Incident commander", "Leads, decides", True),
      ("tech", 10, 110, 145, 60, "Technical lead", "Investigation"),
      ("comms", 170, 110, 145, 60, "Comms lead", "Updates, messages"),
      ("scribe", 330, 110, 145, 60, "Scribe", "Timeline, decisions"),
      ("liaison", 490, 110, 140, 60, "Liaisons", "Legal, HR, business"),
      ("exec", 245, 180, 150, 35, "Executive sponsor", "")],
      "M320 70 L80 110 M320 70 L240 110 M320 70 L400 110 M320 70 L560 110 M320 170 L320 180"), {
      "ic": "Coordinates the response, sets priorities and makes or escalates decisions. Usually not doing hands-on technical work, so they can see the whole picture.",
      "tech": "Leads investigation, containment and eradication work and reports findings to the commander.",
      "comms": "Prepares internal updates and, with legal and PR, external statements. Ensures consistent messaging.",
      "scribe": "Records the timeline, actions and decisions with times. Essential for legal defensibility and the lessons-learned review.",
      "liaison": "Legal counsel, HR, privacy, business owners and vendors, brought in as the incident requires.",
      "exec": "Senior leader who approves major business decisions, such as shutting down services or engaging law enforcement."}),
    C("remember", "Incident commander leads; technical lead investigates; comms lead communicates; scribe records.", "Role questions usually test these four.")],
    "Tap each role."),
  S("comms", "Technical explanation", "Communication plans and playbooks", [
    T(["Communication plan element", "Example"],
      ["Audiences", "Executives, staff, customers, regulators, law enforcement, partners, media"],
      ["Who speaks", "Only designated spokespeople talk externally"],
      ["Timing", "Update cadence internally; legal deadlines for regulators and customers"],
      ["Channels", "Out-of-band options if email or chat is compromised"],
      ["Templates", "Pre-approved holding statements and notification letters"]),
    T(["Playbook element", "Example (phishing)"], ["Trigger", "User report or email security alert"], ["Steps", "Analyze headers, find recipients, purge, check clicks, reset affected accounts"], ["Decision points", "Credentials entered? Escalate to account compromise playbook"], ["Roles", "Tier 1 triage; Tier 2 containment; IC for widespread campaigns"]),
    C("warn", "Uncoordinated statements to customers or the press can create legal problems. Route external communication through legal and the designated spokesperson.", "Words during incidents can become evidence.")],
    "Ask why a holding statement is useful."),
  S("demo", "Instructor demonstration", "Watch: roles in action", [
    DEMO(("Declare", "The SOC lead declares a SEV1 ransomware incident and becomes incident commander per the plan."),
         ("Assign", "Technical lead: senior IR analyst. Scribe: a Tier 2 analyst. Comms lead: IT communications manager. Legal and HR liaisons paged."),
         ("Decide", "The technical lead recommends taking file servers offline; the IC escalates to the executive sponsor, who approves within 10 minutes."),
         ("Communicate", "Comms lead sends staff a pre-approved message through the out-of-band channel; no external statements without legal."),
         ("Record", "The scribe logs every decision with its time, used later for the report and insurer.")),
    C("real", "Pre-assigned roles turned a 2-hour argument into a 10-minute decision.", "Authority defined in advance speeds response.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: roles and plans", [
    CHK("c1", "During an incident, who should keep a timed record of actions and decisions?",
        ["The scribe", "The technical lead", "The comms lead", "The executive sponsor"], 0,
        ["Correct. The scribe documents the timeline and decisions.", "The technical lead is busy investigating.", "The comms lead handles messaging.", "The sponsor approves major decisions."],
        "Someone dedicated to recording.",
        [("Which document should define who may declare an incident and approve shutting down production systems?",
          ["The incident response plan", "The phishing playbook", "The host isolation runbook", "The SIEM tuning guide"], 0,
          ["Correct. The IR plan sets authority.", "Playbooks give steps for one incident type.", "Runbooks give technical task steps.", "Tuning guides cover detections."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Planning traps", [
    C("mistake", "'The most senior technical person should lead.' The incident commander coordinates; deep technical work needs its own lead.", "One person can't do both well."),
    C("mistake", "'Anyone can update customers.' External communication goes through designated people and legal.", "Inconsistent messages cause harm."),
    C("mistake", "'One generic playbook is enough.' Different incident types need different decisions.", "Write playbooks per scenario.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("IR plan: scope, authority, severity, roles, process, reporting", "Communication plan: audiences, spokespeople, timing, channels, templates", "Playbooks per incident type with decision points", "Roles: incident commander, technical lead, comms lead, scribe, liaisons"),
    C("exam", "If a scenario shows conflicting instructions during an incident, the BEST answer is a defined IR plan with an incident commander and clear authority.", "Role clarity is the fix.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("The IR plan defines authority, severity and roles", "The communication plan controls who says what", "Playbooks give scenario steps and decisions", "IC leads, tech lead investigates, comms lead communicates, scribe records")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Who coordinates the overall response?", ["The incident commander", "The technical lead", "The CISO's deputy", "The SOC shift lead"], 0, "The IC leads and decides. The CISO or shift lead may be the IC in some plans, but the role, not the job title, is what coordinates."),
       AQ("Which belongs in a communication plan?", ["Designated spokespeople", "Host isolation runbook steps", "Severity level definitions", "Evidence handling procedures"], 0, "It defines who speaks externally."),
       AQ("Why keep the IR plan short and decision-focused?", ["It must be usable under pressure", "Auditors prefer shorter plan documents", "Details change too often to keep current", "Legal review is faster for short plans"], 0, "Details belong in playbooks and runbooks."),
       AQ("A phishing playbook says: 'If credentials were entered, use the account compromise playbook.' What is this?", ["A decision point", "A trigger", "A role definition", "A metric"], 0, "It branches the response based on findings."),
       AQ("Who usually approves major business decisions such as a production shutdown?", ["An executive sponsor", "The technical lead", "The incident's scribe", "The IT operations lead"], 0, "Senior leaders own business-impacting decisions."))],
    "80% passes.")]}

L2 = {"id": "m16-l2", "module": "m16", "n": 2, "obj": ["3.3"], "subs": ["Training: tabletop / simulation"],
 "title": "Exercises: tabletop and simulation", "minutes": 30,
 "sources": [OBJ, "NIST SP 800-84, Guide to Test, Training, and Exercise Programs for IT Plans and Capabilities", "CISA Tabletop Exercise Packages (CTEPs)"],
 "slides": [
  S("intro", "Introduction", "Practise before it's real", [
    P("In a tabletop exercise, the team works through a scenario: 'It's Friday at 18:00 and the help desk reports locked files on three servers.' Within 20 minutes they discover nobody knows how to reach the cyber insurer and the backup restore plan assumes a server that was retired last year. Finding that in a conference room is far cheaper than finding it during a real attack."),
    C("must", "Exercises test plans, people and tools before a real incident. Tabletops are discussion-based; simulations and functional exercises involve hands-on actions.", "Exercises reveal gaps safely.")],
    "Ask the learner when they last took part in an exercise."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Compare tabletop, functional and full-scale exercises", "Design a scenario with injects", "Choose participants", "Capture results in an after-action report")],
    "Objective 3.3 lists training through tabletop and simulation."),
  S("types", "Visual diagram", "Types of exercise", [
    DIAG(SVG("Exercise types", 640, 190, [
      ("table", 10, 50, 190, 85, "Tabletop", "Discuss a scenario", True),
      ("func", 225, 50, 190, 85, "Functional / simulation", "Do the steps in test"),
      ("full", 440, 50, 190, 85, "Full-scale", "Realistic, many teams")]), {
      "table": "Participants talk through a scenario and how they'd respond. Low cost and low risk; good for testing decisions, roles and communication, including with executives.",
      "func": "Teams perform actual tasks in a controlled environment: run playbooks, use tools, restore backups, send real (internal) notifications. Tests technical capability.",
      "full": "A realistic, large exercise across teams and sometimes outside partners, close to a real incident. Most expensive and disruptive, most revealing."}),
    C("compare", "Purple-team exercises combine attackers (red) and defenders (blue) working together to test and improve detections, a technical form of simulation.", "They link exercises to detection engineering.")],
    "Tap each type."),
  S("design", "Technical explanation", "Designing a tabletop", [
    T(["Element", "Example"],
      ["Objectives", "Test ransomware decision-making and communication"],
      ["Scenario", "Ransomware on file servers on a Friday evening"],
      ["Injects", "New facts at intervals: 'The attacker emails a ransom demand', 'A journalist calls', 'Backups appear encrypted'"],
      ["Participants", "IR team, IT, legal, communications, an executive"],
      ["Facilitator", "Runs the scenario and keeps it moving"],
      ["Observers / note-takers", "Record gaps and decisions"],
      ["After-action report", "Findings, gaps, action items with owners"]),
    C("tip", "Use injects that force decisions under uncertainty, such as whether to pay, shut down or notify. That's where plans usually break.", "Decision points reveal the most.")],
    "Ask the learner to write one inject."),
  S("demo", "Instructor demonstration", "Watch: running a tabletop", [
    DEMO(("Start", "Facilitator: 'Help desk reports files ending in .lockd on three servers.'"),
         ("Inject 1", "'EDR shows the same binary on 40 workstations.' The team agrees to declare SEV1; the IC role is clear."),
         ("Inject 2", "'Backups for two servers are also encrypted.' Nobody knows if offline copies exist: gap recorded."),
         ("Inject 3", "'A reporter asks for comment.' Comms lead uses the holding statement; legal confirms."),
         ("Report", "Three action items: verify offline backups, add insurer contacts to the plan, rehearse restore of the ERP database.")),
    C("real", "Most tabletops find gaps in contacts, authority and backups rather than in technical tools.", "Process gaps are the common finding.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: exercises", [
    CHK("c1", "Leadership wants to test decision-making for a ransomware event with minimal cost and no risk to systems. Which exercise fits BEST?",
        ["A tabletop exercise", "A full-scale exercise", "A live penetration test", "A production restore drill"], 0,
        ["Correct. Discussion-based, low cost, no system impact.", "Full-scale exercises are costly and disruptive.", "A pen test tests defences, not decision-making.", "Production drills carry operational risk."],
        "Discussion, not action.",
        [("What is an inject in an exercise?",
          ["A new piece of scenario information", "A test payload sent to an endpoint", "A question the facilitator scores", "A planned break between exercise phases"], 0,
          ["Correct. Injects introduce developments the team must respond to.", "That's closer to BAS testing.", "Injects aren't scored questions; they move the scenario forward.", "Injects add information; they aren't pauses."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Exercise traps", [
    C("mistake", "'Tabletops are only for executives.' Technical teams benefit too.", "Mixed participation finds handoff gaps."),
    C("mistake", "'Passing the exercise is the goal.' Finding gaps is the goal.", "An exercise with no findings probably wasn't hard enough."),
    C("mistake", "'One exercise a year is enough.' Staff, systems and threats change.", "Run exercises regularly and after major changes.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Tabletop (discussion), functional/simulation (hands-on in test), full-scale (realistic, broad)", "Scenarios, injects, facilitator, observers", "After-action reports with action items", "Purple-team exercises for detections"),
    C("exam", "If a question asks for the LEAST disruptive way to validate an IR plan with stakeholders, the answer is a tabletop exercise.", "Disruption level is the usual differentiator.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Tabletops discuss; simulations do; full-scale exercises do it widely", "Injects force decisions", "Include technical and business participants", "Turn findings into owned actions")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which exercise type involves performing real tasks in a test environment?", ["Functional / simulation", "Tabletop discussion", "Plan walkthrough", "Seminar workshop"], 0, "Hands-on tasks without production risk."),
       AQ("Who runs the scenario during a tabletop?", ["The facilitator", "The IC on duty", "The red team", "The CISO"], 0, "The facilitator guides the exercise."),
       AQ("What is the main output of an exercise?", ["An after-action report with actions", "A signed attestation for auditors", "A grade for each participant's role", "An updated SIEM correlation rule"], 0, "Findings and actions drive improvement."),
       AQ("Which exercise brings red and blue teams together to improve detections?", ["Purple team", "Tabletop", "Full-scale", "Red team only"], 0, "Purple teaming is collaborative testing."),
       AQ("Why include executives in tabletop exercises?", ["They make key business decisions", "They approve the exercise budget", "They grade the technical teams", "They sign off the IR playbooks"], 0, "Business decisions are often the slowest part."))],
    "80% passes.")]}

L3 = {"id": "m16-l3", "module": "m16", "n": 3, "obj": ["3.3"],
 "subs": ["Log collection", "Log correlation", "Log augmentation and enrichment", "Alerts and notifications"],
 "title": "Log collection, correlation and enrichment", "minutes": 40,
 "sources": [OBJ, NIST, "NIST SP 800-92, Guide to Computer Security Log Management"],
 "slides": [
  S("intro", "Introduction", "Gathering the evidence trail", [
    P("An incident is declared. The firewall keeps only 7 days of logs locally, the VPN appliance overwrites its logs every 48 hours, and cloud sign-in logs are kept for 30 days. The first hour of response includes making sure none of that evidence disappears."),
    C("must", "During incidents, collect and preserve relevant logs quickly, correlate them across sources by user, host, IP and time, enrich them with context, and route alerts to the right people.", "Logs that roll over can't be recovered.")],
    "Ask which logs in the learner's environment are kept for the shortest time."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Collect and preserve logs at the start of an incident", "Correlate events across sources", "Enrich events with context", "Set up alerts and notifications that reach the right people")],
    "Objective 3.3 lists log collection, correlation, enrichment, alerts and notifications."),
  S("collect", "Technical explanation", "Collecting logs during an incident", [
    T(["Action", "Why"],
      ["Identify relevant sources from the scope", "Endpoints, servers, identity, firewall, proxy, DNS, VPN, cloud, email"],
      ["Export or extend retention immediately", "Short local retention will overwrite evidence"],
      ["Copy to a protected location and hash", "Integrity and chain of custody"],
      ["Note time zones and clock offsets", "Needed for correlation"],
      ["Record what was collected, by whom, when", "Defensible evidence handling"]),
    C("tip", "On a cloud provider, export audit logs to your own storage at the start of an incident, because console views may only show limited history.", "Provider retention defaults can be short.")],
    "Point out that log preservation is part of evidence preservation (Module 17)."),
  S("correlate", "Visual diagram", "Correlation across sources", [
    DIAG(SVG("Correlating one story", 640, 200, [
      ("vpn", 10, 50, 145, 85, "VPN log", "user j.lee 01:58"),
      ("ad", 170, 50, 145, 85, "DC 4624", "j.lee to FS-02 02:03"),
      ("edr", 330, 50, 145, 85, "EDR", "7z.exe on FS-02 02:10", True),
      ("fw", 490, 50, 140, 85, "Firewall", "FS-02 out 40 GB 02:20")],
      "M155 92 L170 92 M315 92 L330 92 M475 92 L490 92"), {
      "vpn": "The VPN log shows j.lee connecting from an unusual country at 01:58 UTC.",
      "ad": "Domain controller event 4624 shows j.lee logging on to file server FS-02 five minutes later.",
      "edr": "EDR on FS-02 shows 7-Zip compressing HR folders.",
      "fw": "The firewall shows FS-02 sending 40 GB to an external IP. Joined by user, host and time, four separate events become one exfiltration story."}),
    C("remember", "Correlation keys: user, host, IP address and time. Accurate time sync is a precondition.", "Without common keys, events stay disconnected.")],
    "Tap each event in order."),
  S("enrich", "Technical explanation", "Enrichment and notifications", [
    T(["Enrichment", "Adds"],
      ["Asset data", "Owner, criticality, location"],
      ["Identity data", "Role, department, manager, employment status"],
      ["Threat intelligence", "Known-bad IPs, domains, hashes"],
      ["GeoIP / ASN", "Location and network owner of IPs"],
      ["Vulnerability data", "Is the target vulnerable to what was attempted?"]),
    T(["Notification practice", "Why"], ["Route by severity", "SEV1 pages on-call; low severity goes to the queue"], ["Escalation if unacknowledged", "Pages roll to a backup after a set time"], ["Include context in the alert", "Responders can act without searching"], ["Avoid alert storms", "Group related alerts into one incident"]),
    C("tip", "An alert that says 'critical server, departing employee, 40 GB to new external IP' gets acted on in minutes.", "Enrichment changes response speed.")],
    "Ask what the learner's on-call notification looks like."),
  S("demo", "Instructor demonstration", "Watch: preserving and correlating", [
    DEMO(("Preserve", "Export VPN logs (48-hour local retention) and firewall logs (7 days) to the evidence share; hash both."),
         ("Extend", "Raise SIEM retention for the affected sources to 1 year for the incident."),
         ("Correlate", "SIEM search joins VPN, DC, EDR and firewall events on user j.lee and host FS-02 in UTC."),
         ("Enrich", "HR data shows j.lee is on leave; GeoIP shows the VPN source is a hosting provider abroad."),
         ("Notify", "SEV1 page to the IR on-call; incident channel opened with the enriched summary.")),
    C("warn", "Check that collection didn't miss sources outside the SIEM, such as appliance logs, cloud audit logs and SaaS admin logs.", "Gaps in collection become gaps in the timeline.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: logs in IR", [
    CHK("c1", "At the start of an incident, a VPN appliance keeps only 48 hours of logs locally. What should be done FIRST?",
        ["Export and preserve the logs now", "Wait until the scope is fully known", "Reboot the appliance to clear errors", "Raise the VPN's alert thresholds"], 0,
        ["Correct. Preserve evidence before it rolls over.", "The logs may be gone by then.", "Rebooting can lose data.", "Thresholds don't preserve evidence."],
        "Evidence with a short shelf life.",
        [("Which fields are MOST useful for joining events from different log sources?",
          ["User, host, IP address and time", "Log file size and file name", "The log's line length and format", "Vendor name and product version"], 0,
          ["Correct. Shared identifiers and time link events.", "File details don't link events.", "Formats differ between sources.", "Vendor details don't identify activity."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Log handling traps", [
    C("mistake", "'Everything is in the SIEM.' Many sources aren't forwarded or are forwarded partially.", "Check appliances, cloud and SaaS logs directly."),
    C("mistake", "'Correlation works across time zones automatically.' Mixed zones and clock drift break it.", "Normalize to UTC."),
    C("mistake", "'More alerts mean better coverage.' Alert storms hide the important ones.", "Group and enrich alerts.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Preserve short-retention logs first", "Correlate by user, host, IP and time", "Enrich with asset, identity, intel, geo and vulnerability data", "Severity-based notification and escalation"),
    C("exam", "If evidence might roll over, preserving it is usually the FIRST answer in log-related IR questions.", "Lost evidence can't be recovered.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Collect and preserve logs early; hash them", "Correlate in UTC by common keys", "Enrich for faster decisions", "Route notifications by severity with escalation")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Why hash exported logs during an incident?", ["To prove they haven't been altered", "To compress them for faster transfer", "To encrypt them for confidentiality", "To convert them into a SIEM format"], 0, "Hashes support integrity and chain of custody."),
       AQ("What is a precondition for reliable correlation?", ["Synchronized time across sources", "One vendor for every log source", "Encrypted transport for all logs", "Identical log formats everywhere"], 0, "Correlation depends on accurate timestamps."),
       AQ("Which enrichment helps MOST in judging an insider's activity?", ["HR data on the user's status", "The firewall's firmware version", "The SIEM's licence tier", "The building's floor plan"], 0, "Employment context matters for insider cases."),
       AQ("What should happen if a SEV1 page isn't acknowledged?", ["It escalates to a backup responder", "It repeats to the same responder", "It's logged for the shift review", "It's reassigned to the SOC queue"], 0, "Escalation ensures someone responds."),
       AQ("Why export cloud audit logs at the start of an incident?", ["Provider retention may be short", "Console searches are too slow", "Attackers can't delete exports", "It's required to file a claim"], 0, "Default retention can be limited."))],
    "80% passes.")]}

L4 = {"id": "m16-l4", "module": "m16", "n": 4, "obj": ["3.3"], "subs": ["Triage", "Prioritization (incidents)"],
 "title": "Triage and prioritization", "minutes": 30,
 "sources": [OBJ, NIST],
 "slides": [
  S("intro", "Introduction", "Three incidents, one team", [
    P("At 10:00 the SOC is handling a phishing campaign. At 10:15 a user reports a lost laptop. At 10:20 EDR shows credential dumping on a domain controller. There are four analysts. Which comes first?"),
    C("must", "Incident triage validates and categorizes each incident; prioritization ranks them by impact and urgency so the most damaging threats get resources first.", "Wrong ordering wastes the most important minutes.")],
    "Ask the learner to rank the three incidents."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Triage incidents: validate, categorize, assign severity", "Prioritize using impact and urgency", "Re-prioritize as new facts arrive", "Allocate resources across concurrent incidents")],
    "Objective 3.3 lists triage and incident prioritization."),
  S("triage", "Visual diagram", "Incident triage", [
    DIAG(SVG("Incident triage steps", 640, 190, [
      ("valid", 10, 50, 145, 85, "Validate", "Is it real?"),
      ("cat", 170, 50, 145, 85, "Categorize", "What type?"),
      ("sev", 330, 50, 145, 85, "Severity", "How bad?", True),
      ("assign", 490, 50, 140, 85, "Assign", "Who, which playbook")]), {
      "valid": "Confirm the incident with evidence; rule out false positives and benign explanations.",
      "cat": "Classify: malware, account compromise, data breach, denial of service, insider, lost device. The category picks the playbook.",
      "sev": "Rate severity using impact (functional, information, recoverability) and urgency (is it spreading, is data leaving now?).",
      "assign": "Assign an owner, open a case, start the matching playbook, and notify per severity."})],
    "Tap each step."),
  S("matrix", "Technical explanation", "Impact and urgency", [
    T(["", "High urgency", "Low urgency"],
      ["High impact", "Priority 1: all hands", "Priority 2: work quickly"],
      ["Low impact", "Priority 2-3: contain quickly", "Priority 4: queue"]),
    T(["Factor", "Raises priority"],
      ["Privileged systems or accounts", "Domain controllers, identity providers, admins"],
      ["Active spread or exfiltration", "Ransomware moving; data leaving now"],
      ["Sensitive data", "Regulated, personal or financial data involved"],
      ["Business-critical services", "Revenue or safety systems affected"],
      ["External exposure", "Internet-facing systems compromised"]),
    C("remember", "Credential dumping on a domain controller outranks a contained phishing campaign and an encrypted lost laptop, because it threatens the whole domain.", "Privilege and spread dominate priority.")],
    "Apply the matrix to the opening scenario."),
  S("demo", "Instructor demonstration", "Watch: ranking the morning", [
    DEMO(("Domain controller", "Credential dumping confirmed: high impact, high urgency. Priority 1: two analysts plus the IR lead."),
         ("Phishing", "Campaign known, purge already underway, two clicks with no credentials entered: Priority 2, one analyst."),
         ("Lost laptop", "Full-disk encryption confirmed via MDM; remote wipe issued: Priority 4, one analyst documents."),
         ("Re-prioritize", "At 10:40 the phishing analyst finds one user entered credentials, and the account accessed payroll: raised to Priority 1."),
         ("Rebalance", "A fourth analyst joins the account compromise; the lost-laptop ticket waits.")),
    C("tip", "Revisit priorities whenever new evidence arrives; a 'low' incident can become critical in one finding.", "Priority isn't fixed at triage.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: prioritize", [
    CHK("c1", "Which incident should normally get the HIGHEST priority?",
        ["Credential dumping on a domain controller", "A lost laptop with full-disk encryption", "Phishing that reached 300 user mailboxes", "Malware quarantined on two workstations"], 0,
        ["Correct. It threatens every account in the domain.", "Encryption greatly reduces the risk.", "Important, but delivery alone is lower impact than domain-level credential theft.", "Quarantined malware is already contained."],
        "Privilege and potential spread.",
        [("A low-priority phishing case turns out to involve a user who entered credentials and accessed payroll. What should happen?",
          ["Re-prioritize it upward and add resources", "Keep its original priority for consistency", "Close it, since the email was purged", "Move it to next week's review queue"], 0,
          ["Correct. New impact evidence raises priority.", "Priorities should follow the evidence.", "Account compromise remains.", "Delay increases harm."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Prioritization traps", [
    C("mistake", "'First come, first served.' Order by impact and urgency, not arrival time.", "Queues need triage."),
    C("mistake", "'More affected hosts means higher priority.' One domain controller can outweigh many laptops.", "Weigh privilege and data."),
    C("mistake", "'Once set, priority stays.' New facts change it.", "Re-triage continuously.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Triage: validate, categorize, assess severity, assign", "Prioritize by impact and urgency", "Privilege, spread, sensitive data, critical services, exposure raise priority", "Re-prioritize as evidence changes"),
    C("exam", "Incident ranking questions reward choosing the incident with the greatest potential impact on privileged systems or sensitive data, especially if it's active now.", "Impact plus urgency decides.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Validate and categorize before acting", "Rank by impact and urgency", "Privileged and spreading incidents first", "Re-triage when new facts arrive")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("What does categorizing an incident determine?", ["Which playbook applies", "The attacker's identity", "The CVSS score", "The backup schedule"], 0, "Category maps to the response playbook."),
       AQ("Which combination gives the highest priority?", ["High impact and high urgency", "Low impact and high urgency", "High impact and low urgency", "Medium impact, medium urgency"], 0, "Both factors high means act now."),
       AQ("Data is leaving the network right now. Which factor does this raise?", ["Urgency", "Recoverability", "Category", "Scope"], 0, "Active exfiltration is urgent."),
       AQ("Why validate before prioritizing?", ["To avoid spending resources on false alarms", "To decide which playbook will be used", "To meet the regulator's reporting deadline", "To set the incident's final severity level"], 0, "Validation confirms the incident is real first. Playbook choice and severity follow from categorizing a confirmed incident."),
       AQ("Two analysts are free. Which incident should they join?", ["Ransomware spreading on servers", "A phishing campaign being purged", "A contained malware detection", "A lost but encrypted laptop"], 0, "Active, high-impact incidents get resources first."))],
    "80% passes.")]}

L5 = {"id": "m16-l5", "module": "m16", "n": 5, "obj": ["3.3"], "subs": ["Establishing a timeline", "Determining severity and impact"],
 "title": "Timelines, severity and impact", "minutes": 40,
 "sources": [OBJ, NIST, "SANS digital forensics resources: timeline analysis and super timelines (Plaso/log2timeline)"],
 "slides": [
  S("intro", "Introduction", "What happened, in order", [
    P("Executives ask three questions: when did it start, what did they get, and how bad is it? The answers come from a timeline built from logs, endpoint artefacts and network data, and from a clear severity rating based on impact."),
    C("must", "A timeline orders every relevant event in UTC from first attacker activity to closure; severity and impact ratings translate that timeline into business terms.", "Both drive decisions, notifications and reports.")],
    "Ask what sources the learner would use for a timeline."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Build an incident timeline from multiple sources", "Use endpoint artefacts in timelines", "Assign severity using a defined scale", "Describe business and regulatory impact")],
    "Objective 3.3 lists timelines and severity and impact."),
  S("timeline", "Technical explanation", "Building the timeline", [
    T(["Source", "What it adds"],
      ["Authentication logs", "Who logged on, where, when"],
      ["EDR and Sysmon", "Process execution, file and network activity"],
      ["File system timestamps (NTFS MFT)", "File creation, modification and access times"],
      ["Windows artefacts (Prefetch, Amcache, ShimCache, registry)", "Evidence that programs ran"],
      ["Network logs (firewall, proxy, DNS, NetFlow)", "Connections and data volumes"],
      ["Email and cloud audit logs", "Phishing delivery, mailbox rules, API calls"]),
    LOG("log2timeline.py --storage-file case42.plaso /evidence/FS-02.E01",
        "psort.py -o l2tcsv -w case42_timeline.csv case42.plaso \"date > '2026-11-20'\""),
    C("cmd", "Plaso (log2timeline and psort) builds 'super timelines' that merge many artefact types into one sorted list.", "Super timelines reveal sequences no single source shows.")],
    "Point out that timestamps can be forged (timestomping), so corroborate across sources."),
  S("sev", "Visual diagram", "Severity scale example", [
    DIAG(SVG("Severity levels", 640, 220, [
      ("s1", 10, 15, 620, 45, "SEV1: Critical", "Widespread impact, critical systems, data breach likely", True),
      ("s2", 10, 67, 620, 45, "SEV2: High", "Significant impact on important systems or sensitive data"),
      ("s3", 10, 119, 620, 45, "SEV3: Medium", "Limited impact, contained to few systems"),
      ("s4", 10, 171, 620, 45, "SEV4: Low", "Minimal impact, routine handling")]), {
      "s1": "Examples: ransomware across servers, domain compromise, confirmed theft of regulated data. Executive involvement and 24/7 response.",
      "s2": "Examples: compromised admin account, malware on a critical server without spread. Rapid response, management informed.",
      "s3": "Examples: a few infected workstations contained by EDR, a phished user with no sensitive access.",
      "s4": "Examples: blocked attacks, policy violations with no impact, lost encrypted device."}),
    T(["Impact dimension", "Questions"], ["Business operations", "Which services were down, for how long?"], ["Data", "What data, how many records, whose?"], ["Financial", "Recovery costs, lost revenue, fines?"], ["Regulatory and legal", "Notification duties and deadlines?"], ["Reputational", "Customer and partner trust?"]),
    C("remember", "Severity levels should be defined in the IR plan with examples, so different people rate the same incident the same way.", "Consistency drives the right escalation.")],
    "Tap each level."),
  S("demo", "Instructor demonstration", "Watch: assembling a timeline", [
    DEMO(("Nov 20 08:41", "Phishing email delivered to j.lee (email gateway log)."),
         ("Nov 20 08:44", "Macro runs PowerShell; loader dropped (EDR, Prefetch)."),
         ("Nov 22 02:03", "Attacker uses j.lee's account to log on to FS-02 (DC 4624)."),
         ("Nov 22 02:10-02:58", "7-Zip archives HR folders; 40 GB uploaded (EDR, firewall)."),
         ("Severity", "Personal data of 3,200 employees exfiltrated: SEV1; legal and privacy engaged for notification decisions.")),
    C("tip", "Keep 'facts' and 'assessments' separate in the timeline: what the evidence shows vs what you infer.", "Reports and legal reviews need the distinction.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: timelines and severity", [
    CHK("c1", "Which Windows artefact BEST helps show that a program executed on a host?",
        ["Prefetch files", "The hosts file", "The desktop wallpaper", "The printer queue"], 0,
        ["Correct. Prefetch records programs that ran and when.", "The hosts file maps names to IPs.", "Wallpaper isn't execution evidence.", "Print queues don't show execution."],
        "Look for execution artefacts.",
        [("Why should severity levels be defined in the IR plan with examples?",
          ["So different people rate incidents consistently", "So regulators accept the organization's ratings", "So the SIEM can assign severity automatically", "So incident reports can skip the impact section"], 0,
          ["Correct. Shared definitions produce consistent ratings and escalation.", "Regulators have their own criteria; internal definitions are for consistency.", "Automation can help, but definitions are for people's consistent judgement.", "Impact still needs describing in reports."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Timeline traps", [
    C("mistake", "'Start the timeline at detection.' Attackers are usually present earlier.", "Work backwards to the first activity."),
    C("mistake", "'File timestamps are reliable.' They can be altered.", "Corroborate with logs and other artefacts."),
    C("mistake", "'Severity is technical only.' Data, legal and business impact drive it.", "Include business dimensions.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Timeline sources: logs, EDR, MFT, Prefetch and other artefacts, network, cloud", "UTC and corroboration; super timelines with Plaso", "Defined severity levels with examples", "Impact: operations, data, financial, regulatory, reputational"),
    C("exam", "If a question asks how to determine when an attack began, the answer is building a timeline from multiple sources and working back from detection.", "Initial access is often well before the first alert.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Build timelines in UTC from many sources", "Corroborate timestamps", "Rate severity against defined levels", "Describe impact in business terms")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("What does a super timeline combine?", ["Many artefact and log types in one order", "Every log from the SIEM for the period", "All EDR telemetry from affected hosts", "Each analyst's notes merged by time"], 0, "It merges multiple sources chronologically."),
       AQ("Which time standard should timelines use?", ["UTC", "Each host's local time", "The analyst's time zone", "The SIEM vendor's time zone"], 0, "UTC avoids zone confusion."),
       AQ("Which impact dimension covers notification deadlines?", ["Regulatory and legal", "Business operations", "Reputational impact", "Financial impact"], 0, "Laws and contracts set notification duties."),
       AQ("Why separate facts from assessments in a timeline?", ["Reports and legal reviews need the distinction", "Assessments are only shared with leadership", "Facts must be stored separately as evidence", "Insurers require two separate timelines"], 0, "Readers must know what's proven vs inferred."),
       AQ("A timeline shows the attacker's first activity 3 weeks before detection. What does this tell you?", ["The dwell time and investigation window", "The incident's final severity level", "That the first alert was a false negative", "That backups from that period are clean"], 0, "It defines how far back to search."))],
    "80% passes.")]}

L6 = {"id": "m16-l6", "module": "m16", "n": 6, "obj": ["3.3"], "subs": ["Escalation"],
 "title": "Escalation", "minutes": 30,
 "sources": [OBJ, NIST, "CISA: reporting incidents to CISA and law enforcement (FBI IC3)"],
 "slides": [
  S("intro", "Introduction", "Knowing when to call for help", [
    P("A Tier 2 analyst has been working an account compromise alone for four hours. It now involves the payroll system and possibly employee bank details. Every hour without legal, HR and leadership involved increases the risk of missed notification deadlines and bad decisions."),
    C("must", "Escalation moves an incident to people with more expertise or authority, based on defined triggers. Late escalation is one of the most common response failures.", "Some decisions and obligations can't wait.")],
    "Ask the learner what would make them escalate immediately."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Distinguish functional and hierarchical escalation", "Use escalation triggers and an escalation matrix", "Identify when to involve legal, executives, law enforcement or outside responders", "Escalate with the right information")],
    "Objective 3.3 lists escalation."),
  S("types", "Visual diagram", "Two directions of escalation", [
    DIAG(SVG("Escalation types", 640, 180, [
      ("func", 10, 40, 300, 100, "Functional escalation", "To more expertise", True),
      ("hier", 330, 40, 300, 100, "Hierarchical escalation", "To more authority")]), {
      "func": "Passing work to people with specialist skills: Tier 1 to Tier 2, the SOC to forensics, the internal team to an outside IR retainer.",
      "hier": "Raising the incident to people with decision-making authority: the incident commander, CISO, executives, legal counsel."}),
    T(["Common trigger", "Escalate to"],
      ["Severity reaches SEV1 or SEV2", "Incident commander, CISO, executives"],
      ["Personal or regulated data may be involved", "Legal and privacy"],
      ["Employee wrongdoing suspected", "HR and legal"],
      ["Extortion, serious crime or nation-state indicators", "Legal; law enforcement as decided by leadership"],
      ["Scope exceeds internal capacity", "External IR retainer"],
      ["Time limit reached without progress", "Next tier or lead"]),
    C("remember", "Functional = expertise; hierarchical = authority.", "A common exam distinction.")],
    "Tap each type."),
  S("matrix", "Technical explanation", "Escalation matrix and good handoffs", [
    UL("An escalation matrix lists who to contact for which trigger, how (phone, page, out-of-band), backups, and expected response times",
       "Escalate with a short summary: what happened, evidence, scope so far, actions taken, what you need",
       "Record escalation times and responses in the case; they matter for regulatory timelines",
       "Don't wait for certainty: escalate on reasonable suspicion when triggers like regulated data are involved"),
    C("warn", "Notification clocks (for example regulatory deadlines measured in hours or days) can start when the organization becomes aware of a breach. Late escalation can cause missed deadlines.", "Legal needs to know early.")],
    "Ask what a good escalation message includes."),
  S("demo", "Instructor demonstration", "Watch: escalating an account compromise", [
    DEMO(("Trigger", "Compromised account accessed payroll records with bank details: possible personal data breach."),
         ("Hierarchical", "Analyst pages the IR lead (incident commander) per the matrix; IC raises severity to SEV2."),
         ("Legal and privacy", "IC notifies legal and the privacy officer, who start assessing notification obligations."),
         ("Functional", "Forensics team engaged to determine exactly which records were viewed or exported."),
         ("Record", "All escalation times logged in the case for the report and any regulator inquiry.")),
    C("tip", "Escalation isn't failure. Escalating early and being wrong is far cheaper than escalating late.", "Culture should reward early escalation.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: escalation", [
    CHK("c1", "A Tier 1 analyst hands an incident to the malware analysis team because it needs reverse engineering. What type of escalation is this?",
        ["Functional", "Hierarchical", "Regulatory", "Lateral"], 0,
        ["Correct. It moves the work to greater expertise.", "Hierarchical escalation is to greater authority.", "Regulatory reporting is a separate obligation.", "'Lateral' isn't one of the two standard types."],
        "Expertise or authority?",
        [("An investigation finds that customer credit card data may have been accessed. Who should be involved promptly?",
          ["Legal and privacy, via the incident commander", "Only the original analyst, until fully confirmed", "The marketing team, to prepare a campaign", "The card brands, directly by the analyst"], 0,
          ["Correct. Possible regulated data triggers legal involvement through the plan.", "Waiting for certainty risks missed obligations.", "Marketing isn't the right first contact.", "External notification decisions go through legal and leadership."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Escalation traps", [
    C("mistake", "'Escalate only when certain.' Many triggers require escalation on suspicion.", "Legal deadlines don't wait for certainty."),
    C("mistake", "'Analysts should contact law enforcement or regulators themselves.' External reporting decisions go through legal and leadership.", "Follow the plan."),
    C("mistake", "'Escalation means losing ownership.' Analysts often keep working with added support.", "It adds help and authority.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Functional (expertise) vs hierarchical (authority) escalation", "Triggers: severity, regulated data, insider, extortion, capacity, time", "Escalation matrix with contacts, backups and response times", "Document escalation times"),
    C("exam", "When regulated or personal data may be involved, the BEST next step usually includes escalating to legal through the incident commander.", "Legal obligations make this time-sensitive.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Functional escalation adds expertise; hierarchical adds authority", "Use defined triggers and a matrix", "Escalate early on suspicion for data and legal issues", "Record escalations for timelines and reports")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Raising an incident to the CISO for a decision is which type of escalation?", ["Hierarchical", "Functional", "Technical", "Operational"], 0, "It moves to greater authority."),
       AQ("What does an escalation matrix define?", ["Who to contact for which trigger", "Which logs to forward to the SIEM", "How to score CVSS environmental metrics", "Which hosts to scan each quarter"], 0, "Contacts, triggers and response times."),
       AQ("Which trigger should involve HR?", ["Suspected employee wrongdoing", "A compromised contractor account", "A phishing email to the HR team", "Malware on an HR department laptop"], 0, "Insider cases need HR and legal. A contractor account, a phish to HR or malware on an HR laptop are handled by the SOC unless employee conduct is involved."),
       AQ("Why record escalation times in the case?", ["They matter for regulatory timelines", "They prove the analyst followed policy", "They're needed to close the ticket", "They set the incident's final severity"], 0, "Awareness times can start legal clocks."),
       AQ("An incident's scope exceeds what the internal team can handle. Who is a typical escalation?", ["An external IR retainer firm", "The scanner's vendor support", "The office building manager", "The company's ISP help desk"], 0, "Retainers provide extra IR capacity."))],
    "80% passes.")]}

LESSONS = [L1, L2, L3, L4, L5, L6]
