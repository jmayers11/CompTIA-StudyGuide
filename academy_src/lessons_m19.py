from lib import *

OBJ = "CompTIA CySA+ CS0-004 exam objectives, objective 4.2"
NIST = "NIST SP 800-61 Rev. 2 (and Rev. 3, 2025)"

L1 = {"id": "m19-l1", "module": "m19", "n": 1, "obj": ["4.2"], "subs": ["Incident declaration and escalation"],
 "title": "Declaring and escalating incidents", "minutes": 30,
 "sources": [OBJ, NIST, "GDPR Article 33 (72-hour supervisory authority notification), as an example", "US SEC Form 8-K Item 1.05 (material cybersecurity incidents), as an example"],
 "slides": [
  S("intro", "Introduction", "The moment it becomes an incident", [
    P("For two hours, analysts treat suspicious activity as 'an investigation'. Nobody declares an incident, so the plan isn't activated, legal isn't involved and leadership doesn't know. When it's finally declared, the team realizes a regulatory clock may have started hours earlier."),
    C("must", "Declaring an incident activates the IR plan: roles, communications, legal involvement and decision authority. Clear criteria and authority for declaration prevent delay.", "Many obligations run from when the organization became aware.")],
    "Ask the learner who can declare an incident in their organization."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Apply declaration criteria", "Explain what declaration triggers", "Escalate a declared incident to the right audiences", "Recognize time-sensitive reporting obligations")],
    "Objective 4.2 lists incident declaration and escalation."),
  S("criteria", "Visual diagram", "From event to declared incident", [
    DIAG(SVG("Declaration flow", 640, 190, [
      ("event", 10, 50, 145, 85, "Event or alert", "Something seen"),
      ("validate", 170, 50, 145, 85, "Validated", "Real and harmful?"),
      ("criteria", 330, 50, 145, 85, "Meets criteria", "Per the IR plan", True),
      ("declare", 490, 50, 140, 85, "Declared", "Plan activated")]), {
      "event": "Alerts, reports and observations start as events; most are not incidents.",
      "validate": "Analysis confirms actual or likely harm to confidentiality, integrity or availability, or a policy violation.",
      "criteria": "The IR plan defines criteria, such as confirmed compromise, regulated data involved, or a set severity level, and who may declare.",
      "declare": "Declaration activates roles (incident commander, scribe), communication plans, legal involvement and severity-based escalation."}),
    C("tip", "Declare early when criteria are met; an incident can be downgraded later. Declaring late can't be undone.", "Late declaration costs time and obligations.")],
    "Tap each stage."),
  S("triggers", "Technical explanation", "What declaration triggers", [
    T(["Trigger", "Why"],
      ["Incident commander and roles assigned", "Clear leadership and record-keeping"],
      ["Severity set and escalations sent", "Right people involved at the right level"],
      ["Legal counsel engaged", "Privilege, notification obligations, evidence preservation"],
      ["Communication plan activated", "Controlled internal and external messaging"],
      ["Insurer and IR retainer notified (if applicable)", "Policies often require prompt notice and approved vendors"]),
    T(["Example obligation", "Timing (examples; confirm with legal)"], ["GDPR personal data breach to supervisory authority", "Within 72 hours of becoming aware, where required"], ["US public company material cyber incident (SEC 8-K Item 1.05)", "Within four business days after determining materiality"], ["Contractual notice to customers or partners", "As the contract states, often days or hours"]),
    C("warn", "Analysts don't decide regulatory notification, but they must escalate quickly so legal can decide in time.", "Deadlines are measured in hours or days.")],
    "Point out that obligations vary by jurisdiction and sector."),
  S("demo", "Instructor demonstration", "Watch: a timely declaration", [
    DEMO(("09:10", "Analyst confirms an attacker accessed the customer database."),
         ("09:15", "Criteria met (confirmed compromise, personal data): SOC lead declares SEV1 and becomes IC."),
         ("09:20", "Legal, privacy, CISO and the executive sponsor paged; scribe assigned; out-of-band bridge opened."),
         ("10:00", "Legal starts assessing notification duties; insurer notified per policy."),
         ("Record", "Awareness and declaration times recorded precisely; they matter for deadlines.")),
    C("real", "Five minutes from confirmation to declaration gave legal the maximum time to meet obligations.", "Speed of declaration is a measurable outcome.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: declaration", [
    CHK("c1", "An analyst confirms personal data was accessed by an attacker. What should happen NEXT?",
        ["Declare per the plan and escalate to legal", "Keep investigating until scope is complete", "Notify the regulator directly right away", "Wait for the morning shift to decide"], 0,
        ["Correct. Criteria are met; legal needs time for obligations.", "Investigation continues, but declaration shouldn't wait.", "Regulatory notification is decided by legal and leadership.", "Delay risks missed deadlines."],
        "Criteria met: activate the plan.",
        [("Why record the exact time the organization became aware of a breach?",
          ["Notification deadlines can run from that time", "It sets the start of the incident's timeline", "It shows when the attacker first got access", "It decides which severity level applies"], 0,
          ["Correct. Many obligations count from awareness.", "The timeline starts at first attacker activity, which is usually earlier.", "Awareness is when you knew, not when they got in.", "Severity comes from impact, not from when you found out."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Declaration traps", [
    C("mistake", "'Declare only when certain.' Plans use criteria such as 'likely', not certainty.", "Early declaration can be downgraded."),
    C("mistake", "'Declaration is just a label.' It activates roles, legal and communications.", "It changes how the organization operates."),
    C("mistake", "'Analysts notify regulators.' Legal and leadership decide external notification.", "Escalate; don't notify on your own.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Declaration criteria and authority in the IR plan", "Declaration activates roles, severity, legal and communications", "Time-sensitive obligations run from awareness", "Escalate; legal decides notification"),
    C("exam", "If personal or regulated data may be involved, the BEST answer usually includes declaring the incident and involving legal promptly.", "Obligations make this time-critical.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Declare when criteria are met, not when certain", "Declaration activates the plan and roles", "Record awareness times precisely", "Escalate so legal can meet deadlines")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("What does declaring an incident activate?", ["The IR plan, roles and communications", "Automatic notification of regulators", "Isolation of every affected system", "A request for the IR retainer's team"], 0, "Declaration starts the planned response."),
       AQ("Who decides whether to notify regulators?", ["Legal and leadership", "The incident commander", "The IR retainer firm", "The privacy officer"], 0, "External notification is a legal and leadership decision. The IC escalates, the privacy officer advises, and the retainer supports the investigation."),
       AQ("Why declare early when criteria are met?", ["It can be downgraded later if needed", "Regulators require it within one hour", "It closes the investigation faster", "It prevents the attacker from acting"], 0, "Late declaration can't be undone."),
       AQ("Under GDPR, how quickly must a reportable breach usually be notified to the supervisory authority?", ["Within 72 hours of awareness", "Within 30 days of awareness", "Within one week of containment", "Within one year of the breach"], 0, "Article 33 sets 72 hours where notification is required."),
       AQ("Which party may need prompt notice under a cyber insurance policy?", ["The insurer", "The scanner vendor", "The ISP", "The domain registrar"], 0, "Policies often require prompt notification."))],
    "80% passes.")]}

L2 = {"id": "m19-l2", "module": "m19", "n": 2, "obj": ["4.2"], "subs": ["Executive summary"],
 "title": "Executive summaries", "minutes": 30,
 "sources": [OBJ, NIST, "Plain-language writing guidance (plainlanguage.gov)"],
 "slides": [
  S("intro", "Introduction", "One page, read in two minutes", [
    P("The CEO has five minutes before a board call and asks for an update on the incident. A 12-page technical report full of hashes and event IDs won't help. A one-page summary that says what happened, what it means for the business, what's being done and what decision is needed will."),
    C("must", "An executive summary gives leaders the bottom line first: what happened, business impact, current status, actions, decisions needed and when they'll hear next, in plain language.", "Executives decide; they need clarity, not detail.")],
    "Ask the learner what the CEO most needs to know."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Structure an executive summary", "Translate technical facts into business impact", "Separate facts from estimates", "State decisions needed clearly")],
    "Objective 4.2 lists the executive summary."),
  S("structure", "Visual diagram", "Structure", [
    DIAG(SVG("Executive summary structure", 640, 220, [
      ("bluf", 10, 15, 620, 40, "Bottom line up front", "One or two sentences", True),
      ("what", 10, 62, 300, 45, "What happened", "Plain language"),
      ("impact", 330, 62, 300, 45, "Business impact", "Customers, operations, money"),
      ("status", 10, 114, 300, 45, "Status and actions", "Contained? Next steps"),
      ("ask", 330, 114, 300, 45, "Decisions needed", "Clear asks"),
      ("next", 10, 166, 620, 45, "Next update", "When and how", "")]), {
      "bluf": "The most important message first, such as 'Customer data for about 3,200 accounts was accessed; the attack is contained; we recommend notifying customers.'",
      "what": "A short, jargon-free description: how they got in, what they did, when.",
      "impact": "Effects on customers, operations, finances, legal and reputation, with confidence levels for estimates.",
      "status": "Contained or not, what's been done, what's next and when.",
      "ask": "Specific decisions or resources needed from leadership, with deadlines.",
      "next": "When the next update will come and through which channel."})],
    "Tap each section."),
  S("translate", "Technical explanation", "From technical to business", [
    T(["Technical", "Executive version"],
      ["Mimikatz dumped LSASS on DC01; krbtgt reset twice", "Attackers stole administrator passwords; we've reset them and locked them out"],
      ["T1567.002 exfiltration of 40 GB via rclone", "About 40 GB of HR files were copied to an outside storage service"],
      ["SEV1 declared 09:15 UTC", "We activated our incident response plan at 09:15"],
      ["MTTC 3.5 hours", "We stopped the attacker's access within about 3.5 hours of detection"]),
    C("tip", "Label estimates honestly: 'We believe about 3,200 records, and will confirm by Friday.' Revised numbers are normal; surprises are not.", "Credibility depends on honesty about uncertainty.")],
    "Have the learner translate one more line."),
  S("demo", "Instructor demonstration", "Watch: writing the summary", [
    DEMO(("BLUF", "'An attacker accessed HR records for about 3,200 employees. The attack is contained. We recommend notifying employees by Thursday.'"),
         ("What", "'A phishing email gave the attacker a staff member's password; they used it to reach the HR file server.'"),
         ("Impact", "'Names, addresses and bank details likely exposed. No customer data involved. HR systems back online.'"),
         ("Ask", "'Approve employee notification and credit monitoring by Wednesday; legal recommends both.'"),
         ("Next", "'Next update Wednesday 09:00 by phone bridge.'")),
    C("warn", "Avoid speculating about attribution or blame in executive summaries; stick to evidence and stated confidence.", "Summaries are often forwarded widely and may become evidence.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: executive summaries", [
    CHK("c1", "What should come FIRST in an executive summary?",
        ["The bottom line: what happened and its impact", "A short timeline of the key attack stages", "The current containment status by system", "The decisions leadership must make today"], 0,
        ["Correct. Leaders need the key message immediately.", "A timeline helps, but after the bottom line.", "Status matters, but the bottom line comes first.", "Decisions are essential, but they follow the bottom line that explains why."],
        "Bottom line up front.",
        [("How should uncertain numbers be presented to executives?",
          ["As estimates with confidence and a confirmation date", "As exact figures to avoid confusing executives", "Left out until they're fully confirmed by forensics", "As the worst case so nobody is surprised later"], 0,
          ["Correct. Honest estimates keep trust.", "False precision damages credibility when revised.", "Omitting them leaves leaders without key information.", "Overstating causes poor decisions too."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Summary traps", [
    C("mistake", "'More detail shows more work.' Executives need less, clearer information.", "Put detail in appendices."),
    C("mistake", "'Use technical terms to sound credible.' Jargon hides meaning.", "Plain language builds trust."),
    C("mistake", "'Leave out the ask.' Summaries exist to support decisions.", "State what you need.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Bottom line up front", "What happened, business impact, status, actions, decisions, next update", "Plain language; estimates with confidence", "No jargon, speculation or blame"),
    C("exam", "If asked which element BEST fits an executive summary, choose business impact or decisions needed over technical artefacts such as IoCs or event IDs.", "Audience fit is the test.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Lead with the bottom line", "Translate technical facts into business impact", "Label estimates and confidence", "End with decisions needed and the next update")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("What does BLUF mean?", ["Bottom line up front", "Brief list of unresolved findings", "Business-level update format", "Basic log of user files"], 0, "Lead with the key message."),
       AQ("Which belongs in an executive summary?", ["Decisions needed from leadership", "The ATT&CK techniques observed", "The list of affected host names", "The containment runbooks used"], 0, "Executives need asks, not artefacts."),
       AQ("How long should an executive summary usually be?", ["About one page", "About ten pages", "As long as the full report", "A single sentence only"], 0, "Short enough to read in minutes."),
       AQ("Why avoid speculation about attribution in summaries?", ["They're forwarded widely and may become evidence", "Executives rarely need to know who attacked", "Attribution takes too long for an executive", "Naming an actor can alarm the board members"], 0, "Stick to evidence and stated confidence."),
       AQ("Which phrase BEST translates 'lateral movement via RDP' for executives?", ["The attacker moved to other computers remotely", "The attacker used T1021.001 Remote Services", "Event ID 4624 type 10 logons were observed", "RDP sessions on port 3389 were established"], 0, "Plain language explains what it means."))],
    "80% passes.")]}

L3 = {"id": "m19-l3", "module": "m19", "n": 3, "obj": ["4.2"],
 "subs": ["Communication plan: legal / PR / regulators / law enforcement / customers", "Operational security awareness: communication channels"],
 "title": "Communication plans: legal, PR, regulators", "minutes": 35,
 "sources": [OBJ, NIST, "FBI Internet Crime Complaint Center (IC3) and CISA incident reporting guidance"],
 "slides": [
  S("intro", "Introduction", "Who hears what, from whom, and how", [
    P("During a breach, an engineer posts on a public forum asking for help with 'our ransomware problem'. A manager emails the whole company about the compromise, unaware the attacker is reading email. A customer learns about the breach from a journalist. Each is a communication failure."),
    C("must", "Incident communication is controlled: designated people speak to each audience, through secure channels, at the right time, with legal review.", "Uncontrolled communication creates legal, reputational and operational damage.")],
    "Ask the learner which of the three failures is most damaging."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Identify incident communication audiences and owners", "Explain the roles of legal, PR, regulators and law enforcement", "Use operational security in communications", "Choose secure communication channels")],
    "Objective 4.2 lists the communication plan and operational security awareness."),
  S("audiences", "Visual diagram", "Audiences and owners", [
    DIAG(SVG("Communication audiences", 640, 220, [
      ("legal", 245, 10, 150, 55, "Legal counsel", "Reviews and advises", True),
      ("pr", 10, 100, 145, 55, "PR / communications", "Public statements"),
      ("reg", 170, 100, 145, 55, "Regulators", "Required notices"),
      ("le", 330, 100, 145, 55, "Law enforcement", "Criminal matters"),
      ("cust", 490, 100, 140, 55, "Customers, partners", "Notices, support"),
      ("staff", 245, 170, 150, 45, "Employees", "Need-to-know updates")],
      "M320 65 L80 100 M320 65 L240 100 M320 65 L400 100 M320 65 L560 100 M320 155 L320 170"), {
      "legal": "Coordinates and reviews external communication, advises on notification duties and helps protect privileged investigation materials.",
      "pr": "Prepares and delivers public statements and media responses with legal; prevents conflicting messages.",
      "reg": "Notified as required by law or regulation, through designated contacts and within deadlines.",
      "le": "Engaged when leadership and legal decide, for example for extortion, fraud or nation-state activity (for example the FBI in the US).",
      "cust": "Notified as contracts and laws require, with clear guidance on what they should do.",
      "staff": "Told what they need to know and do, such as 'don't discuss externally' or 'reset your password', without unnecessary detail."})],
    "Tap each audience."),
  S("opsec", "Technical explanation", "Operational security in communications", [
    T(["Practice", "Why"],
      ["Assume the attacker can read email and chat", "Compromised accounts or mail servers may expose response plans"],
      ["Use out-of-band channels", "Separate phone bridges, secure messaging or a separate tenant set up in advance"],
      ["Need-to-know distribution", "Limits leaks and attacker awareness"],
      ["Incident code names", "Avoid obvious subject lines such as 'Ransomware breach'"],
      ["No public forum posts or social media", "Can tip off attackers and create legal exposure"],
      ["Verify identities on calls", "Attackers may impersonate executives or responders"]),
    C("warn", "Don't coordinate the response on systems the attacker may control, such as compromised email or the corporate chat tenant during an identity compromise.", "The attacker may be in the meeting.")],
    "Ask what out-of-band channel the learner's organization has."),
  S("demo", "Instructor demonstration", "Watch: controlled communication", [
    DEMO(("Channel", "Email tenant compromise suspected; the team switches to a pre-arranged secure messaging group and phone bridge."),
         ("Staff", "Employees get a short notice via text and intranet banner: 'Don't use email for sensitive topics; IT will contact you by phone.'"),
         ("Legal and PR", "Legal reviews a holding statement; PR answers one media inquiry with it."),
         ("Regulators", "Legal decides notification is required and submits within the deadline."),
         ("Law enforcement", "Leadership approves contacting the FBI about the extortion demand; legal manages the contact.")),
    C("real", "Moving to out-of-band channels early stopped the attacker from reading the response plan.", "OPSEC decisions are made in the first hour.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: communications", [
    CHK("c1", "The attacker may have access to corporate email. How should the response team coordinate?",
        ["Through pre-arranged out-of-band channels", "Through email, with clearly marked subjects", "Through the main corporate chat channel", "Through a public forum for expert advice"], 0,
        ["Correct. Assume the attacker can read normal channels.", "Marked subjects make it easier for the attacker to find.", "Chat may be compromised too.", "Public posts tip off attackers and create exposure."],
        "Assume the attacker is listening.",
        [("Who should deliver public statements about an incident?",
          ["Designated PR staff, with legal review", "Any engineer who knows the details", "The SOC analyst who found it first", "The affected system's administrator"], 0,
          ["Correct. Designated spokespeople prevent conflicting messages.", "Unauthorized statements create risk.", "Analysts shouldn't speak publicly.", "Admins aren't spokespeople."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Communication traps", [
    C("mistake", "'Transparency means telling everyone everything now.' Communicate accurately, through the right channels, at the right time.", "Premature detail can be wrong and harmful."),
    C("mistake", "'Law enforcement will take over the response.' They investigate crimes; the organization still runs its response.", "Coordinate, don't hand off."),
    C("mistake", "'Our normal chat is fine.' It may be compromised in identity attacks.", "Prepare alternatives.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Audiences: legal, PR, regulators, law enforcement, customers, employees", "Designated spokespeople and legal review", "Out-of-band channels; assume compromise of normal channels", "Need-to-know, code names, no public posts"),
    C("exam", "If email may be compromised, the BEST answer for coordination is an out-of-band channel prepared in advance.", "A classic operational security question.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Each audience has an owner and a channel", "Legal reviews external communication", "Use out-of-band channels and need-to-know", "Never discuss incidents publicly")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Who usually reviews external incident communications?", ["Legal counsel", "The SOC analyst", "The IT help desk", "The scanner vendor"], 0, "Legal reviews for accuracy and liability."),
       AQ("Why use incident code names?", ["To avoid obvious references attackers can find", "To keep incident names consistent in reports", "To separate incidents in the ticketing system", "To meet the communication plan's naming rule"], 0, "Code names reduce exposure in communications."),
       AQ("When is law enforcement typically engaged?", ["When leadership and legal decide", "Automatically for every incident", "Only after the incident is closed", "Whenever an analyst chooses to"], 0, "It's a leadership and legal decision."),
       AQ("What should employees usually be told?", ["What they need to know and do", "Every technical detail found", "The attacker's suspected identity", "Nothing until the incident closes"], 0, "Need-to-know guidance."),
       AQ("Which channel is SAFEST if identity systems are compromised?", ["A pre-arranged separate messaging group", "The main chat tenant, in a private channel", "Corporate email with message encryption", "A new channel in the existing chat tenant"], 0, "It's independent of the compromised identity system."))],
    "80% passes.")]}

L4 = {"id": "m19-l4", "module": "m19", "n": 4, "obj": ["4.2"], "subs": ["Post-incident reporting: after action / lessons learned / RCA"],
 "title": "Post-incident reports and lessons learned", "minutes": 30,
 "sources": [OBJ, NIST, "Module 15 and Module 17 lessons on post-incident activity and RCA"],
 "slides": [
  S("intro", "Introduction", "The record that outlives the incident", [
    P("A year after an incident, the auditor, the insurer and a new CISO all ask the same question: what happened and what did you change? The post-incident report answers it. Without one, the organization relies on fading memory."),
    C("must", "Post-incident reports (after-action reports) document what happened, the impact, the root causes, what worked and what didn't, and the corrective actions with owners.", "They're the permanent record and the basis for improvement.")],
    "Ask the learner who reads post-incident reports."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Structure a post-incident report", "Present root cause and lessons learned clearly", "Write for multiple audiences", "Track corrective actions from the report")],
    "Objective 4.2 lists post-incident reporting: after action, lessons learned and RCA."),
  S("structure", "Technical explanation", "Report structure", [
    T(["Section", "Contents"],
      ["Executive summary", "One page for leadership (Lesson 2)"],
      ["Incident overview", "Type, severity, dates, systems and data affected"],
      ["Timeline", "Key events from first attacker activity to closure, in UTC"],
      ["Impact", "Operational, data, financial, regulatory, reputational"],
      ["Response actions", "Detection, containment, eradication, recovery steps"],
      ["Root cause analysis", "Root causes and contributing factors (Module 17)"],
      ["Lessons learned", "What worked, what didn't"],
      ["Corrective actions", "Owner, due date, status"],
      ["Appendices", "Indicators, evidence references, technical detail"]),
    C("tip", "Keep technical detail in appendices so the main report stays readable for non-technical audiences.", "One report can serve several readers.")],
    "Ask which section the insurer will read first. (Timeline and impact.)"),
  S("audiences", "Visual diagram", "Who uses the report", [
    DIAG(SVG("Report audiences", 640, 190, [
      ("exec", 10, 50, 145, 85, "Leadership", "Risk, decisions"),
      ("tech", 170, 50, 145, 85, "Technical teams", "Fixes, detections"),
      ("audit", 330, 50, 145, 85, "Auditors, insurers", "Evidence, timing", True),
      ("legal", 490, 50, 140, 85, "Legal", "Facts, obligations")]), {
      "exec": "Executive summary, impact and corrective actions needing support.",
      "tech": "Timeline, root causes, indicators and technical appendices for engineering and detection improvements.",
      "audit": "Timeline, actions taken, evidence handling and corrective action status.",
      "legal": "Accurate facts, notification decisions and evidence references; legal may control distribution."})],
    "Tap each audience."),
  S("demo", "Instructor demonstration", "Watch: report highlights", [
    DEMO(("Overview", "SEV1 ransomware, Nov 20-27; 214 hosts affected; no customer data exfiltrated (confirmed by forensics)."),
         ("Root causes", "VPN without MFA; no admin tiering. Contributing: overnight alerts not routed; slow restores."),
         ("Worked", "EDR isolation within 20 minutes of the first alert; out-of-band communication."),
         ("Didn't", "Backups took 3 days to restore; one stale contact in the IR plan."),
         ("Actions", "Six corrective actions with owners and dates; tracked monthly by the steering committee.")),
    C("warn", "Legal may restrict who receives the full report or how it's labelled. Follow their guidance on distribution.", "Reports can be discoverable in litigation.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: reports", [
    CHK("c1", "Where should detailed indicators of compromise usually go in a post-incident report?",
        ["In a technical appendix", "In the executive summary", "In the opening paragraph", "Nowhere; they're secret"], 0,
        ["Correct. Appendices keep detail available without overwhelming readers.", "Executives don't need IoCs.", "The opening should state the bottom line.", "Detection teams need them."],
        "Detail is useful, but not up front.",
        [("Which section BEST shows what the organization will change?",
          ["Corrective actions with owners and dates", "The incident timeline from start to end", "The list of affected hosts and accounts", "The executive summary's opening line"], 0,
          ["Correct. Actions record the planned changes.", "Timelines show what happened.", "Host lists show scope.", "The BLUF summarizes the incident."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Reporting traps", [
    C("mistake", "'The report closes the incident.' Corrective actions still need completing.", "Track actions after the report."),
    C("mistake", "'Write one version for everyone.' Use sections and appendices for different readers.", "Structure serves audiences."),
    C("mistake", "'Share the full report widely.' Legal may limit distribution.", "Follow legal guidance.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Sections: summary, overview, timeline, impact, response, RCA, lessons, actions, appendices", "Audiences: leadership, technical, auditors and insurers, legal", "Technical detail in appendices", "Distribution controlled with legal"),
    C("exam", "Post-incident reporting questions often ask what the report should include; root cause and corrective actions are almost always part of the BEST answer.", "Improvement is the report's purpose.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Document what happened, impact, causes, lessons and actions", "Structure for several audiences", "Put technical detail in appendices", "Track actions to completion")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("What is another name for a post-incident report?", ["After-action report", "Vulnerability report", "Risk register", "Change request"], 0, "After-action reports document incidents after the fact."),
       AQ("Which section explains why the incident happened?", ["Root cause analysis", "Executive summary", "Appendix of IoCs", "Distribution list"], 0, "RCA identifies causes."),
       AQ("Who may control distribution of the full report?", ["Legal counsel", "The SOC analyst", "The attacker", "The scanner vendor"], 0, "Reports may be discoverable."),
       AQ("Why include what worked well?", ["To keep effective practices", "To balance the report's tone", "To show the team worked hard", "To satisfy the insurer's form"], 0, "Good practices should be reinforced."),
       AQ("What should happen after the report is issued?", ["Track corrective actions to completion", "Share it with every affected employee", "Present it at the next board meeting", "Archive it in the evidence repository"], 0, "Actions deliver the improvements."))],
    "80% passes.")]}

L5 = {"id": "m19-l5", "module": "m19", "n": 5, "obj": ["4.2"], "subs": ["Shift / incident handover", "Internal threat intelligence report"],
 "title": "Handover and internal threat reports", "minutes": 30,
 "sources": [OBJ, NIST, "FIRST Traffic Light Protocol 2.0", "NIST SP 800-150 (threat information sharing)"],
 "slides": [
  S("intro", "Introduction", "Nothing should be lost at 07:00", [
    P("The night shift contained an infected host at 04:30 and was waiting for the user's manager to call back. The day shift starts at 07:00 with no note about it. The callback never happens, and the host is reconnected by IT at 10:00, still infected."),
    C("must", "Handovers transfer open work, context and pending actions between shifts or teams. Internal threat intelligence reports share what you've learned about threats targeting your organization.", "Lost context causes repeated work and dangerous gaps.")],
    "Ask the learner what a handover note must contain."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Write a complete shift or incident handover", "Hand over incidents between teams", "Write an internal threat intelligence report", "Label and distribute intelligence appropriately")],
    "Objective 4.2 lists shift and incident handover, and internal threat intelligence reports."),
  S("handover", "Visual diagram", "A good handover", [
    DIAG(SVG("Handover contents", 640, 200, [
      ("open", 10, 40, 145, 75, "Open incidents", "Status, owner"),
      ("pending", 170, 40, 145, 75, "Pending actions", "Waiting on whom", True),
      ("watch", 330, 40, 145, 75, "Watch items", "Things to monitor"),
      ("changes", 490, 40, 140, 75, "Changes", "Blocks, isolations"),
      ("contacts", 250, 125, 145, 70, "Contacts", "Who's engaged")]), {
      "open": "Each open incident with severity, current status and the owner going forward.",
      "pending": "Actions waiting on someone, with names and times: 'Waiting for the manager's callback about host FIN-LT-09'.",
      "watch": "Things to watch: an IP that may return, a noisy rule being tuned, a user to monitor.",
      "changes": "Temporary changes made: isolated hosts, blocked IPs, disabled accounts, so nobody reverses them by mistake.",
      "contacts": "Who has been engaged (IR lead, vendor, legal) and how to reach them."}),
    C("tip", "Do a live handover for SEV1 and SEV2 incidents (call or face to face), not just a written note.", "Questions get answered while the context is fresh.")],
    "Tap each element."),
  S("intel", "Technical explanation", "Internal threat intelligence reports", [
    T(["Section", "Contents"],
      ["Summary", "What threat, why it matters to us"],
      ["Observed activity", "What we saw in our environment: campaigns, techniques, targets"],
      ["TTPs", "Mapped to ATT&CK"],
      ["Indicators", "IoCs with confidence and expiry"],
      ["Assessment", "Likely actor or motive, with confidence level"],
      ["Recommendations", "Detections to add, controls to change, awareness messages"],
      ["Handling", "TLP label and distribution"]),
    C("compare", "External intel reports describe threats in the world; internal reports describe what's targeting you, based on your own data. Internal reports are often the most relevant intelligence you have.", "Your own incidents are high-value intelligence.")],
    "Ask what TLP label an internal report about a live incident should carry. (Usually AMBER or RED.)"),
  S("demo", "Instructor demonstration", "Watch: a shift handover", [
    DEMO(("Open", "INC-2291 SEV2: FIN-LT-09 isolated at 04:30 (malware loader); owner now Day Tier 2 (P. Shah)."),
         ("Pending", "User's manager to confirm whether the user opened an invoice email; call expected by 09:00."),
         ("Changes", "Do not release FIN-LT-09 from isolation; domain invoice-cdn[.]com blocked at DNS."),
         ("Watch", "Same sender domain targeted 6 other finance users; monitor for clicks."),
         ("Handover", "Live call at 07:00 between night and day leads; note posted in the shift log.")),
    C("warn", "Always list temporary blocks and isolations in handovers. Unknown changes get reversed by well-meaning colleagues.", "Reversed containment is a common failure.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: handovers and reports", [
    CHK("c1", "Which item is MOST important to include in a shift handover?",
        ["Pending actions and who they're waiting on", "The total number of alerts closed overnight", "A summary of the SIEM's system health", "The analyst's notes on resolved tickets"], 0,
        ["Correct. Pending actions are what get lost.", "Counts don't transfer work.", "System health is useful but secondary.", "Resolved tickets need no action."],
        "What could fall through the cracks?",
        [("An internal threat intelligence report should MOST importantly include:",
          ["Observed TTPs and recommended actions", "The full timeline of every related event", "A list of all IoCs from external feeds", "The CVSS scores of exploited flaws"], 0,
          ["Correct. Intelligence should drive action.", "Detailed timelines belong in the incident report.", "External IoCs aren't specific to what targeted you.", "CVSS scores describe flaws, not the threat's behaviour."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Handover traps", [
    C("mistake", "'The ticket system is the handover.' Tickets rarely capture pending context and watch items.", "Use a structured handover."),
    C("mistake", "'Internal reports are only for big incidents.' Repeated small campaigns reveal patterns too.", "Report trends regularly."),
    C("mistake", "'Share internal intel widely.' It may reveal weaknesses.", "Label with TLP and limit distribution.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Handover: open incidents, pending actions, watch items, temporary changes, contacts", "Live handover for high severity", "Internal threat intel report: activity, TTPs, IoCs, assessment, recommendations, TLP", "Internal intel is highly relevant"),
    C("exam", "If a scenario shows work lost between shifts, the BEST fix is a structured handover process.", "Process fixes process gaps.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Hand over open work, pending actions, changes and contacts", "Talk through high-severity handovers", "Internal threat reports turn your incidents into intelligence", "Label and limit distribution")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Why list temporary blocks and isolations in a handover?", ["So nobody reverses them by mistake", "So they're removed at the shift's end", "So auditors can count them later", "So the SIEM can learn from them"], 0, "Unknown changes get undone."),
       AQ("How should SEV1 incidents be handed over?", ["Live, with a written note too", "By email only, after the shift", "In the next weekly team meeting", "Through the ticket queue only"], 0, "Live handovers transfer context."),
       AQ("What makes internal threat intelligence especially valuable?", ["It's based on threats targeting you", "It's always free of charge to collect", "It needs no analysis to be useful", "It can be shared publicly at once"], 0, "It's directly relevant."),
       AQ("Which label controls how an internal intel report may be shared?", ["TLP", "CVSS", "SLA", "RPO"], 0, "The Traffic Light Protocol sets distribution."),
       AQ("Which section of an internal intel report drives defensive change?", ["Recommendations", "Distribution list", "Document history", "Glossary"], 0, "Recommendations turn intel into action."))],
    "80% passes.")]}

L6 = {"id": "m19-l6", "module": "m19", "n": 6, "obj": ["4.2"],
 "subs": ["Metrics: alert volume / FP rate / TP rate", "Metrics: MTTD / MTTR / mean time to close / remediate", "Metrics: phishing click rate"],
 "title": "SOC metrics that matter", "minutes": 35,
 "sources": [OBJ, "SANS SOC Survey (metrics themes)", "NIST SP 800-55 (measurement)"],
 "slides": [
  S("intro", "Introduction", "Measure what improves security", [
    P("A SOC proudly reports it closed 12,000 alerts last month. Leadership asks: did we catch attackers faster? Are we wasting time on false alarms? Are employees getting better at spotting phishing? The alert count answers none of those."),
    C("must", "Good SOC metrics measure detection quality (true and false positive rates), speed (MTTD, MTTR, time to close and remediate) and human risk (phishing click and report rates).", "Metrics should show whether the SOC is getting better, not just busier.")],
    "Ask the learner what metric their SOC reports most."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Calculate and interpret false and true positive rates", "Define MTTD, MTTR, mean time to close and mean time to remediate", "Interpret phishing click and report rates", "Avoid metrics that drive bad behaviour")],
    "Objective 4.2 lists these metrics."),
  S("quality", "Technical explanation", "Detection quality", [
    T(["Metric", "Calculation (common)", "Tells you"],
      ["Alert volume", "Alerts per day or week, by rule and source", "Workload; noisy rules"],
      ["False positive rate", "False positives / all triaged alerts", "How much analyst time is wasted"],
      ["True positive rate (precision)", "True positives / all triaged alerts", "How often alerts are worth acting on"],
      ["Per-rule FP rate", "Same, for each detection rule", "Which rules to tune first"]),
    C("tip", "Track false positive rate per rule. A few noisy rules usually cause most of the waste.", "Per-rule data points tuning at the right place.")],
    "Work an example: 1,000 alerts, 940 false positives: 94% FP rate."),
  S("speed", "Visual diagram", "Speed metrics", [
    DIAG(SVG("Time metrics on the incident timeline", 640, 200, [
      ("start", 10, 60, 110, 75, "Compromise", "Attack starts"),
      ("detect", 140, 60, 110, 75, "Detection", "MTTD ends", True),
      ("respond", 270, 60, 110, 75, "Response", "MTTR"),
      ("close", 400, 60, 110, 75, "Close", "Mean time to close"),
      ("fix", 530, 60, 100, 75, "Remediate", "Root fix done")],
      "M120 97 L140 97 M250 97 L270 97 M380 97 L400 97 M510 97 L530 97"), {
      "start": "The attacker's first activity, often found later by the investigation.",
      "detect": "Mean time to detect (MTTD): average time from compromise (or first malicious activity) to detection.",
      "respond": "Mean time to respond (MTTR): average time from detection to containment or response action. MTTR is sometimes used for 'recover' or 'repair', so always define it.",
      "close": "Mean time to close: average time from opening a case to closing it.",
      "fix": "Mean time to remediate: average time to fix the underlying weakness (for vulnerabilities, from detection to verified fix)."}),
    C("warn", "MTTR means different things in different organizations (respond, recover, repair, remediate). Define each metric in the report.", "Undefined metrics lead to wrong comparisons.")],
    "Tap each point."),
  S("phish", "Technical explanation", "Phishing metrics", [
    T(["Metric", "Meaning", "Good direction"],
      ["Click rate", "Share of recipients who clicked a simulated phishing link", "Down"],
      ["Credential submission rate", "Share who entered credentials on the simulated page", "Down"],
      ["Report rate", "Share who reported the simulation to security", "Up"],
      ["Time to first report", "How quickly the first user reported a real or simulated phish", "Down"]),
    C("compare", "Report rate is often more useful than click rate: one fast report lets the SOC purge a real campaign before most people see it.", "Reporting turns users into sensors.")],
    "Ask why punishing clickers can lower report rates."),
  S("demo", "Instructor demonstration", "Watch: a monthly SOC report", [
    DEMO(("Quality", "8,400 alerts; FP rate 71% (down from 82%); two rules cause half the false positives and are queued for tuning."),
         ("Speed", "MTTD for confirmed incidents: 6 hours (median); MTTR to containment: 35 minutes."),
         ("Remediation", "Mean time to remediate root causes: 21 days; one action overdue."),
         ("People", "Phishing simulation: click rate 9% (down from 14%), report rate 41% (up from 25%)."),
         ("Ask", "Approve detection engineering time to tune the two noisy rules.")),
    C("tip", "Medians are often more informative than means for times, because one long incident can distort the average.", "Choose the statistic that reflects typical performance.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: metrics", [
    CHK("c1", "Of 500 triaged alerts, 400 were false positives. What is the false positive rate?",
        ["80%", "20%", "40%", "125%"], 0,
        ["Correct. 400 / 500 = 0.8.", "That's the true positive share (100 / 500).", "That would be 200 false positives.", "Rates can't exceed 100% here."],
        "False positives divided by all triaged alerts.",
        [("Which phishing metric BEST shows users acting as an early warning system?",
          ["Report rate", "Click rate", "Emails sent", "Training hours"], 0,
          ["Correct. Reports let the SOC respond quickly.", "Click rate shows risk, not reporting.", "Volume sent isn't a behaviour metric.", "Hours measure effort, not outcome."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Metric traps", [
    C("mistake", "'More alerts closed means a better SOC.' It may mean noise and rushed triage.", "Measure quality and speed."),
    C("mistake", "'Lower MTTD always means improvement.' Better hunting can find old compromises, raising MTTD temporarily.", "Explain changes in context."),
    C("mistake", "'Punish users who click.' It discourages reporting.", "Reward reporting; coach clickers.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Alert volume, FP rate, TP rate (per rule)", "MTTD, MTTR (define it), mean time to close, mean time to remediate", "Phishing click, credential submission and report rates", "Avoid vanity and perverse metrics"),
    C("exam", "Expect simple calculations (FP rate) and definition matching (MTTD vs MTTR). Read which interval each metric measures.", "Interval definitions are the common trap.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Measure detection quality, speed and human risk", "Define every time metric precisely", "Track FP rate per rule to target tuning", "Reward phishing reports")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("What does MTTD measure?", ["Time from compromise to detection", "Time from detection to containment", "Time from opening to closing a case", "Time from finding to verified fix"], 0, "Mean time to detect."),
       AQ("Which metric BEST identifies rules to tune?", ["False positive rate per rule", "Total alert volume per day", "Mean time to close all cases", "Phishing simulation click rate"], 0, "It pinpoints noisy rules."),
       AQ("Why define MTTR in reports?", ["It can mean respond, recover or repair", "It's measured differently by each tool", "Auditors require definitions for each", "It overlaps with mean time to close"], 0, "Definitions vary between organizations."),
       AQ("A phishing report rate rising from 25% to 41% shows:", ["Users are reporting more", "Fewer users are clicking", "Training hours went up", "The filter blocked more"], 0, "More reports mean better human detection."),
       AQ("Why use medians for incident times?", ["One long incident can skew the mean", "Medians are easier to compare yearly", "Means hide how many incidents occurred", "Medians include the outliers as well"], 0, "Medians resist outliers."))],
    "80% passes.")]}

LESSONS = [L1, L2, L3, L4, L5, L6]
