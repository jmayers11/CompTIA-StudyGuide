from lib import *

EX = "CompTIA CySA+ V4 exam details (comptia.org): up to 85 questions, 165 minutes, passing score 750 on a 100-900 scale"
OBJ = "CompTIA CySA+ CS0-004 exam objectives (all domains)"

L1 = {"id": "m20-l1", "module": "m20", "n": 1, "obj": ["4.2"], "supplementary": True, "subs": [],
 "title": "Reading CySA+ scenario questions", "minutes": 30, "sources": [EX, OBJ],
 "slides": [
  S("intro", "Introduction", "Same knowledge, better reading", [
    P("Module 1 introduced how scenario questions are built. Now that you've covered every objective, this lesson applies that method domain by domain, with the cues that most often decide the answer."),
    C("must", "Most wrong answers on scenario questions come from misreading the role, the qualifier or the key detail, not from missing knowledge.", "Reading discipline converts knowledge into points.")],
    "Remind the learner of the role, situation, key detail, qualifier, options structure."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Recognize the decisive cues in each domain's scenarios", "Apply the IR order to FIRST and NEXT questions", "Use prioritization order for ranking questions", "Spot 'true but not best' distractors")],
    "Supplementary exam technique lesson."),
  S("cues", "Technical explanation", "Cues by domain", [
    T(["Domain", "Cues that usually decide the answer"],
      ["Security operations", "Parent-child processes, command lines, timing patterns, 'normal for this user?'"],
      ["Vulnerability management", "KEV or active exploitation, exposure (internet-facing), asset value, credentialed or not"],
      ["Incident response", "Which phase you're in; evidence before destruction; contain before eradicate"],
      ["Reporting and communication", "Audience (executive vs technical), legal involvement, out-of-band needs"]),
    C("exam", "Underline the one detail that would change the answer if it were different. That's the key detail.", "It's what the question writer built the item around.")],
    "Have the learner pick a past question and find its key detail."),
  S("order", "Visual diagram", "Order questions", [
    DIAG(SVG("Common order sequences", 640, 210, [
      ("ir", 10, 20, 620, 45, "IR: prepare > detect > analyze > contain > eradicate > recover > review", "", True),
      ("ev", 10, 75, 620, 45, "Evidence: volatile first (memory) > disk > logs > archives; hash; custody", ""),
      ("vm", 10, 130, 620, 45, "Vulnerabilities: KEV/exploited > exposure and value > EPSS > CVSS", ""),
      ("tri", 10, 180, 620, 28, "Alerts: validate > enrich > decide > document > escalate", "")]), {
      "ir": "FIRST/NEXT questions in incidents usually test this order. Containment before eradication; eradication before recovery.",
      "ev": "Preserve volatile evidence before actions that destroy it, such as rebooting or reimaging.",
      "vm": "Ranking questions reward known exploitation first, then context, then likelihood and severity.",
      "tri": "Tier 1 questions follow the triage loop; don't jump to eradication from a single alert."})],
    "Tap each sequence."),
  S("distract", "Technical explanation", "'True but not best' distractors", [
    T(["Distractor pattern", "Example", "Why it's wrong"],
      ["Right action, wrong time", "Reimage the host (when asked what to do FIRST)", "Destroys evidence; containment comes first"],
      ["Right idea, wrong scope", "Disable all accounts in the domain", "Too drastic for the evidence"],
      ["Compensating control offered as the fix", "Add a WAF rule for SQL injection", "The fix is parameterized queries"],
      ["Wrong audience", "Send IoCs to the CEO", "Executives need impact and decisions"],
      ["Outside your role", "Tier 1 notifies the regulator", "Escalate; legal decides"]),
    C("tip", "For each option, ask: too early, too late, too drastic, wrong problem, wrong audience, or outside my role?", "Naming the flaw makes elimination fast.")],
    "Ask the learner which pattern catches them most."),
  S("demo", "Instructor demonstration", "Watch: working a question", [
    DEMO(("Question", "'As the SOC analyst, you confirm a KEV-listed flaw is being exploited on an internet-facing VPN with no patch yet. What should you do FIRST?'"),
         ("Role and qualifier", "SOC analyst; FIRST."),
         ("Key detail", "Actively exploited, internet-facing, no patch."),
         ("Eliminate", "'Wait for the patch' (too late); 'Rebuild the VPN appliance' (too drastic, too early); 'Email the CEO' (wrong audience)."),
         ("Answer", "'Apply the vendor mitigation and restrict access, and escalate' fits role, timing and detail.")),
    C("remember", "When options combine actions, check that every part is right; one wrong part makes the whole option wrong.", "Compound options hide traps.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: method", [
    CHK("c1", "A question asks what to do FIRST after confirming ransomware on one server. Which option type is MOST likely the trap?",
        ["Restore from backup immediately", "Isolate the server from the network", "Capture memory if it's safe to", "Escalate to the incident lead"], 0,
        ["Correct. Restoration is recovery, which comes after containment and eradication.", "Isolation is a sound first step.", "Preserving volatile evidence early is appropriate.", "Escalation is expected."],
        "Which belongs to a later phase?",
        [("An executive asks what the incident means for the business. Which answer fits the audience?",
          ["Impact, status and decisions needed", "Hashes and IPs from the incident", "The SIEM queries used in analysis", "ATT&CK technique IDs observed"], 0,
          ["Correct. Executives need business terms.", "Technical indicators are for technical teams.", "Queries are for analysts.", "Technique IDs are for detection teams."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Exam-reading traps", [
    C("mistake", "'The most comprehensive answer is best.' Over-scoped answers are often distractors.", "Match the scope to the evidence."),
    C("mistake", "'Pick what I'd do at my job.' Answer within the scenario's facts and role.", "Real-world shortcuts may not fit the question."),
    C("mistake", "'Change answers when unsure.' Change only when you find a specific reason.", "First instincts based on clear reasoning are often right.")],
    "Quick review."),
  S("exam", "Important examination concepts", "Exam facts", [
    T(["Item", "CS0-004"], ["Questions", "Up to 85 (multiple choice and performance-based)"], ["Time", "165 minutes"], ["Passing score", "750 on a 100-900 scale"]),
    C("exam", "Practice scores in this app are estimates for study, not predictions of your official result.", "Use them to find weak areas.")],
    "Published figures from CompTIA's exam page."),
  S("summary", "Lesson summary", "Summary", [
    UL("Find role, qualifier and key detail", "Apply standard order sequences", "Name each distractor's flaw", "Check every part of compound options")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("A WAF rule offered as the fix for SQL injection is an example of:", ["A compensating control as the fix", "The correct root-cause remediation", "An action outside the analyst's role", "Right action at the wrong time"], 0, "The root fix is parameterized queries."),
       AQ("Which order is correct for incident phases?", ["Contain, then eradicate, then recover", "Recover, then contain, then eradicate", "Eradicate, then contain, then recover", "Contain, then recover, then eradicate"], 0, "Contain, eradicate, then recover."),
       AQ("What should you do with a compound option where one part is wrong?", ["Treat the whole option as wrong", "Choose it if most parts are right", "Prefer it because it's thorough", "Ignore the wrong part"], 0, "Every part must be correct."),
       AQ("Which cue MOST often decides vulnerability ranking questions?", ["Known exploitation and exposure", "The highest CVSS base score", "The asset owner's department", "How long it's been open"], 0, "Exploitation and exposure dominate."),
       AQ("Tier 1 is asked to notify a regulator about a breach. Which distractor pattern is this?", ["Outside your role", "Too drastic for the evidence", "Wrong order of phases", "Compensating control as the fix"], 0, "Escalate; legal decides notification."))],
    "80% passes.")]}

L2 = {"id": "m20-l2", "module": "m20", "n": 2, "obj": ["4.2"], "supplementary": True, "subs": [],
 "title": "PBQ strategy and time management", "minutes": 30, "sources": [EX, OBJ],
 "slides": [
  S("intro", "Introduction", "Don't let one question eat twenty minutes", [
    P("Performance-based questions (PBQs) ask you to do something: classify log lines, order steps, configure a rule, pick findings to fix. They're worth practising, and they can consume time if you let them."),
    C("must", "Plan your time before the exam: average under 2 minutes per question, with extra for PBQs. Flag and return rather than stall.", "Running out of time loses easy points at the end.")],
    "Ask the learner how they handled PBQs on Security+."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Plan time across PBQs and multiple choice", "Approach common CySA+ PBQ types", "Use flagging and review effectively", "Practise under realistic conditions")],
    "Supplementary exam technique lesson."),
  S("time", "Visual diagram", "A time plan", [
    DIAG(SVG("Time plan for 165 minutes", 640, 190, [
      ("first", 10, 50, 190, 85, "First pass", "Answer, flag doubtful", True),
      ("pbq", 225, 50, 190, 85, "PBQs", "Time-box each"),
      ("review", 440, 50, 190, 85, "Review", "Flagged items")]), {
      "first": "Move steadily through the exam. Answer what you can; flag anything taking more than about 2-3 minutes and move on.",
      "pbq": "Give each PBQ a time box, for example 6-8 minutes. Do the parts you're sure of first; partial credit may be possible.",
      "review": "Reserve 15-20 minutes for flagged items. Change answers only with a specific reason."}),
    C("tip", "Some candidates do PBQs first, others skip them and return. Try both in this app's Exam-day rehearsal and keep the approach that works for you.", "Personal strategy beats generic advice.")],
    "Tap each phase."),
  S("types", "Technical explanation", "PBQ types to expect", [
    T(["PBQ type", "Approach"],
      ["Classify log lines or alerts", "Read every line; mark obvious benign first; look for the line that doesn't fit its user or host"],
      ["Order steps (IR, evidence)", "Apply the standard sequences from Lesson 1"],
      ["Prioritize vulnerabilities", "KEV and exposure first, then value, EPSS and CVSS"],
      ["Choose controls or configurations", "Match each control to the specific threat; avoid over-scoping"],
      ["Interpret tool output", "Find the decisive field: port state, evidence line, status code"]),
    C("pbq", "Read the instructions and every tab or exhibit before you start dragging or selecting. Many errors come from missing part of the task.", "Complete reading prevents rework.")],
    "Point to the Messy PBQs and Drills features in the app for practice."),
  S("demo", "Instructor demonstration", "Watch: a time-boxed PBQ", [
    DEMO(("Read (1 min)", "Task: classify 10 proxy log lines as benign or malicious and pick the host to isolate."),
         ("Easy first (2 min)", "Six lines are normal SaaS traffic; mark benign."),
         ("Analyze (3 min)", "Remaining four: one host beacons every 60 seconds to a 3-day-old domain; mark malicious."),
         ("Decide (1 min)", "Choose that host for isolation."),
         ("Check (1 min)", "Re-read the task; confirm every line is classified; move on at 8 minutes.")),
    C("remember", "Leaving a PBQ partly done is better than spending 20 minutes on it and rushing ten multiple-choice questions.", "Points are points wherever they come from.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: time", [
    CHK("c1", "You've spent 9 minutes on a PBQ and are stuck on one part. What's the BEST move?",
        ["Complete what you can, flag it and move on", "Keep working until you solve every part", "Leave the whole PBQ blank and continue", "Restart the PBQ from the beginning"], 0,
        ["Correct. Secure partial credit and protect your time.", "Overrunning risks the rest of the exam.", "A blank earns nothing.", "Restarting wastes time."],
        "Protect the rest of the exam.",
        [("About how much time per question do you have on average?",
          ["Just under 2 minutes", "About 4 minutes", "About 1 minute", "About 3 minutes"], 0,
          ["Correct. 165 / 85 is about 1.9 minutes.", "That would need about 340 minutes.", "That would leave too much unused time.", "That would need over 250 minutes."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Timing traps", [
    C("mistake", "'PBQs must be finished perfectly.' Partial credit may be possible.", "Do what you can, then move on."),
    C("mistake", "'Review means re-answering everything.' Review flagged items only.", "Re-reading everything wastes time."),
    C("mistake", "'Practice untimed.' Timing is a skill.", "Use timed rehearsals.")],
    "Quick review."),
  S("exam", "Important examination concepts", "Practice in this app", [
    UL("Exam-day rehearsal: timed full-length practice with PBQs", "Messy PBQs: realistic, cluttered exhibits", "Gauntlet exams: the hardest question sets", "Readiness dashboard: weak objectives to revisit"),
    C("exam", "Practice results are study estimates, not predictions of your official score.", "Use them to direct study.")],
    "Point the learner to each feature."),
  S("summary", "Lesson summary", "Summary", [
    UL("Plan time; average under 2 minutes per question", "Time-box PBQs; secure partial credit", "Flag and review only flagged items", "Rehearse under timed conditions")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("What should you do first on any PBQ?", ["Read the task and every exhibit", "Start with the parts you know", "Note the time you started it", "Flag it in case you run short"], 0, "Missing part of the task causes errors."),
       AQ("Why reserve time at the end?", ["To review flagged questions", "To re-answer every question", "To restart difficult PBQs", "To read the exam rules again"], 0, "Flagged items get a second look."),
       AQ("What's the BEST approach to a log classification PBQ?", ["Mark obvious benign lines first", "Classify lines in reverse order", "Mark every line as malicious", "Skip lines you don't recognize"], 0, "Clearing the obvious narrows the field."),
       AQ("When should you change an answer during review?", ["When you find a specific reason", "Whenever you feel unsure about it", "Always, on second thoughts", "Never under any circumstances"], 0, "Change with reason, not anxiety."),
       AQ("Which app feature BEST simulates exam timing?", ["Exam-day rehearsal", "Gauntlet exams", "Messy PBQs set", "Quick quizzes"], 0, "It runs timed, full-length practice under exam conditions. Gauntlet exams and Messy PBQs build difficulty, and quizzes are short."))],
    "80% passes.")]}

L3 = {"id": "m20-l3", "module": "m20", "n": 3, "obj": ["4.1"], "supplementary": True, "subs": [],
 "title": "Cross-domain case review", "minutes": 40, "sources": [OBJ, "All Academy modules (1-19)"],
 "slides": [
  S("intro", "Introduction", "One incident, all four domains", [
    P("Real incidents don't respect exam domains. One phishing email leads to log analysis (security operations), an unpatched VPN finding (vulnerability management), containment and forensics (incident response) and an executive summary and regulator decision (reporting). This lesson walks one case through all four."),
    C("must", "CS0-004 scenarios often combine domains. Practise switching between analyst, vulnerability manager, responder and communicator roles.", "Cross-domain thinking is what the exam rewards.")],
    "Ask the learner which domain they feel weakest in."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Trace one incident across all four domains", "Pick the right action for each role", "Connect findings to vulnerabilities and reports", "Identify your weakest domain for review")],
    "Supplementary integration lesson."),
  S("case", "Visual diagram", "The case", [
    DIAG(SVG("Case across domains", 640, 220, [
      ("ops", 10, 20, 300, 85, "Security operations", "Spot the activity", True),
      ("vm", 330, 20, 300, 85, "Vulnerability management", "Find the weakness"),
      ("ir", 10, 120, 300, 85, "Incident response", "Contain and investigate"),
      ("rep", 330, 120, 300, 85, "Reporting", "Communicate and improve")]), {
      "ops": "VPN logons from a hosting provider IP at 02:00 for a finance user; EDR shows rclone on a file server. Modules 5 and 6.",
      "vm": "The VPN appliance has a KEV-listed flaw and no MFA; the file server is missing patches. Modules 9 to 12.",
      "ir": "Declare SEV1, isolate the file server, preserve memory, disable the account, scope, eradicate, recover. Modules 15 to 17.",
      "rep": "Executive summary, legal on notification, post-incident report, metrics, corrective actions. Modules 18 and 19."})],
    "Tap each domain."),
  S("walk", "Instructor demonstration", "Walk through the case", [
    DEMO(("Detect", "UEBA flags the finance user's 02:00 VPN logon; correlation with EDR shows rclone uploads from FS-02."),
         ("Respond", "Declare; isolate FS-02 with EDR; capture memory; disable the account and revoke sessions; block the destination."),
         ("Investigate", "Timeline shows initial access through the VPN flaw 9 days earlier; 30 GB of HR data uploaded."),
         ("Remediate", "Patch the VPN (Tier 1), enforce MFA, rebuild FS-02, reset credentials, verify with rescans and hunts."),
         ("Report", "Executive summary with the notification recommendation; post-incident report; scorecard shows the VPN finding had been overdue 40 days.")),
    C("real", "The overdue VPN finding links vulnerability management directly to the incident, a common pattern in real breaches.", "Domains are connected.")],
    "Pause at each step and ask which module covered it."),
  S("roles", "Technical explanation", "Right action for each role", [
    T(["Role in the question", "Usually BEST action"],
      ["Tier 1 analyst", "Validate, enrich, escalate with evidence"],
      ["Incident responder", "Contain while preserving evidence; scope before eradication"],
      ["Vulnerability manager", "Prioritize by exploitation and exposure; drive remediation; escalate inhibitors"],
      ["Forensic analyst", "Preserve volatile data, hash, keep custody"],
      ["Reporting lead", "Tailor to audience; involve legal for external communication"]),
    C("exam", "When a question names your role, choose the action that role would own.", "Role-appropriate answers are usually best.")],
    "Ask the learner to pick the role they'd most like to practise."),
  S("check1", "Knowledge checkpoint", "Checkpoint: cross-domain", [
    CHK("c1", "In the case, which finding BEST explains how the attacker got in?",
        ["The KEV-listed VPN flaw without MFA", "The rclone uploads from the file server", "The 02:00 VPN logon from a hosting IP", "The missing patches on the file server"], 0,
        ["Correct. The timeline traced initial access to the VPN flaw.", "Rclone was exfiltration, later in the attack.", "The logon was the attacker using access, not the entry weakness itself.", "Missing patches on FS-02 weren't the initial entry point."],
        "Initial access, not later activity.",
        [("Who should decide whether to notify regulators about the HR data?",
          ["Legal and leadership", "The Tier 1 analyst", "The VPN vendor", "The file server admin"], 0,
          ["Correct. External notification is a legal and leadership decision.", "Analysts escalate.", "Vendors don't decide your obligations.", "Admins operate systems."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Integration traps", [
    C("mistake", "'Each domain is separate on the exam.' Scenarios often span domains.", "Practise switching roles."),
    C("mistake", "'Fixing the symptom ends the case.' Vulnerability and process root causes need fixing.", "Close the loop."),
    C("mistake", "'Reporting is an afterthought.' It drives decisions and obligations.", "Treat it as part of the response.")],
    "Quick review."),
  S("exam", "Important examination concepts", "Self-check", [
    UL("Security operations: could you spot this activity in logs and EDR?", "Vulnerability management: would you have prioritized the VPN flaw?", "Incident response: do you know the order of actions?", "Reporting: could you write the executive summary?"),
    C("exam", "Use the readiness dashboard to find the objectives you're weakest in, and revisit those modules.", "Targeted review is the most efficient.")],
    "Ask the learner to answer the four questions honestly."),
  S("summary", "Lesson summary", "Summary", [
    UL("Real incidents span all four domains", "Choose actions that fit your role in the scenario", "Link incidents back to vulnerabilities and processes", "Review weak domains with the readiness dashboard")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Rclone uploads from a file server belong to which attack stage?", ["Exfiltration", "Initial access", "Reconnaissance", "Weaponization"], 0, "Data was being sent out."),
       AQ("Which module area covers prioritizing the KEV-listed VPN flaw?", ["Vulnerability management", "Security operations", "Incident response", "Reporting and comms"], 0, "Prioritization is vulnerability management."),
       AQ("Before eradicating, what should the responders complete?", ["Scoping of all affected systems", "A full memory capture of FS-02", "The executive summary for leaders", "Rebuilding the VPN appliance first"], 0, "Scope before evicting."),
       AQ("Why include the overdue VPN finding in the post-incident report?", ["It links the incident to a process gap", "It shows the scanner had found the flaw", "It supports the cyber insurance claim", "It explains the incident's severity level"], 0, "It's a root cause to fix."),
       AQ("A question puts you in the role of forensic analyst. What is usually your FIRST concern?", ["Preserving volatile evidence", "Writing the executive summary", "Prioritizing open findings", "Tuning SIEM rules"], 0, "Forensics starts with preservation."))],
    "80% passes.")]}

L4 = {"id": "m20-l4", "module": "m20", "n": 4, "obj": ["4.1"], "supplementary": True, "subs": [],
 "title": "Final review plan", "minutes": 25, "sources": [EX, OBJ],
 "slides": [
  S("intro", "Introduction", "The last few weeks", [
    P("You've covered every objective. The last weeks before the exam are about consolidation: finding weak spots, practising under exam conditions, and arriving rested. More new material at this stage usually helps less than targeted review."),
    C("must", "A final review plan uses data (your weak objectives), realistic practice (timed exams and PBQs) and spaced review (flashcards and notes).", "Targeted, measured practice beats rereading everything.")],
    "Ask the learner when they plan to schedule the exam."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Build a final review schedule", "Use readiness data to target weak objectives", "Plan timed practice and rest", "Prepare for exam day logistics")],
    "Supplementary planning lesson."),
  S("plan", "Visual diagram", "A four-week plan (example)", [
    DIAG(SVG("Four-week review", 640, 210, [
      ("w1", 10, 30, 145, 90, "Week 1", "Diagnose weak areas", True),
      ("w2", 170, 30, 145, 90, "Week 2", "Targeted lessons and drills"),
      ("w3", 330, 30, 145, 90, "Week 3", "Timed exams and PBQs"),
      ("w4", 490, 30, 140, 90, "Week 4", "Light review, rest")]), {
      "w1": "Take a full practice exam; check the readiness dashboard by objective; list your five weakest objectives.",
      "w2": "Revisit the Academy lessons for those objectives, do their checkpoints and assessments, and practise matching drills and investigations.",
      "w3": "Take two or three timed exams including Gauntlet sets and Messy PBQs; review every wrong answer and your trap report.",
      "w4": "Short daily reviews of flashcards, callouts and acronyms; no new topics; sleep and logistics."})],
    "Tap each week."),
  S("habits", "Technical explanation", "Review habits that work", [
    T(["Habit", "Why"],
      ["Review every wrong answer", "Most improvement comes from understanding mistakes"],
      ["Use the trap report", "Shows the patterns that catch you, such as wrong order or over-scoping"],
      ["Spaced flashcards daily", "Strengthens recall of ports, IDs and terms"],
      ["Explain answers aloud", "Exposes gaps that rereading hides"],
      ["Mix domains in practice", "Matches the real exam's mixing"]),
    C("tip", "The app's callout library (MUST KNOW, EXAM FOCUS, COMMON MISTAKE) makes a compact final-week review.", "It collects the highest-value points from every lesson.")],
    "Point to the callout library and trap report features."),
  S("day", "Technical explanation", "Exam day", [
    UL("Confirm the appointment, ID requirements and testing rules in advance, whether online or at a test centre",
       "For online testing, check the system requirements and workspace rules beforehand",
       "Sleep well; avoid cramming new material the night before",
       "Use your time plan (Lesson 2); flag and move on; review flagged items",
       "Read every question for role, qualifier and key detail (Lesson 1)"),
    C("remember", "Practice scores are estimates to guide study, not predictions of your official result.", "Decide readiness by consistent performance and fewer weak areas.")],
    "Ask the learner what logistics they still need to check."),
  S("demo", "Instructor demonstration", "Watch: building a plan from data", [
    DEMO(("Diagnose", "Readiness dashboard: weakest objectives 1.4 (threat intel), 2.2 (tool output) and 3.3 (IR techniques)."),
         ("Week 2", "Revisit Modules 7, 10, 16 and 17; redo their assessments until above 80%; complete two investigations."),
         ("Week 3", "Two timed exams and the Messy PBQ set; trap report shows 'wrong order' errors, so review Module 15."),
         ("Week 4", "Daily 20-minute flashcards and callouts; exam logistics checked; rest the day before."),
         ("Measure", "Track weak objectives week to week; aim for consistent performance across all domains.")),
    C("tip", "If one domain stays weak, give it extra time rather than reviewing everything evenly.", "Uneven gaps need uneven effort.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: planning", [
    CHK("c1", "In the final week before the exam, which activity is MOST useful?",
        ["Short daily reviews of key points", "Starting a brand-new study guide", "Taking four full exams in a day", "Rereading every lesson from the start"], 0,
        ["Correct. Light, spaced review consolidates knowledge.", "New material late adds confusion.", "Exhausting practice reduces performance.", "Rereading everything is inefficient."],
        "Consolidate, don't cram.",
        [("Which data BEST tells you what to study next?",
          ["Your weakest objectives in the readiness data", "The order of chapters in your study guide", "The domains with the highest exam weight", "Your score on the most recent practice exam"], 0,
          ["Correct. Target measured weak spots.", "Book order isn't tailored to you.", "Weights matter, but your own gaps matter more for the time you have.", "One overall score doesn't show which objectives are weak."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Review traps", [
    C("mistake", "'More hours always help.' Fatigue lowers retention and performance.", "Rest is part of the plan."),
    C("mistake", "'High practice scores mean I'll pass.' They're estimates; look for consistency across domains.", "Use them to find gaps."),
    C("mistake", "'Review only what I got wrong once.' Patterns matter more than single misses.", "Use the trap report.")],
    "Quick review."),
  S("exam", "Important examination concepts", "Checklist", [
    UL("Weak objectives identified and reviewed", "Several timed full-length practice exams completed", "Wrong answers and trap patterns reviewed", "Logistics confirmed; rest planned"),
    C("exam", "Go into the exam with a time plan and a reading method, not just knowledge.", "Method under pressure matters.")],
    "Final encouragement."),
  S("summary", "Lesson summary", "Summary", [
    UL("Diagnose, target, practise under time, then rest", "Review every wrong answer and your trap patterns", "Use callouts and flashcards in the last week", "Check logistics early")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("What should Week 1 of a final review plan focus on?", ["Diagnosing weak areas", "Resting before the exam", "Learning brand-new topics", "Booking a second exam"], 0, "Find out where to spend time."),
       AQ("Which app feature shows the mistake patterns that catch you?", ["The trap report", "The acronym trainer", "The notes page", "The boot screen"], 0, "It categorizes your errors."),
       AQ("What's the BEST use of the night before the exam?", ["Light review and sleep", "Learning a new topic", "Two full timed exams", "Rereading every module"], 0, "Rest improves performance."),
       AQ("How should practice scores in the app be treated?", ["As study estimates, not predictions", "As a close match to the real score", "As proof of readiness above 80%", "As a measure of exam difficulty"], 0, "They guide study."),
       AQ("Why mix domains during practice?", ["The exam mixes them too", "It makes practice shorter", "Domains are equally weighted", "Mixing raises practice scores"], 0, "It matches the exam experience."))],
    "80% passes.")]}

LESSONS = [L1, L2, L3, L4]
