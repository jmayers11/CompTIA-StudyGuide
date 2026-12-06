from lib import *

OBJ = "CompTIA CySA+ CS0-004 exam objectives, objective 2.4"

L1 = {"id": "m13-l1", "module": "m13", "n": 1, "obj": ["2.4"],
 "subs": ["Control types: administrative / technical / physical", "Control functions: preventative / detective / responsive / corrective"],
 "title": "Control types and functions", "minutes": 35,
 "sources": [OBJ, "NIST SP 800-53 Rev. 5, Security and Privacy Controls", "NIST Cybersecurity Framework 2.0 (functions)"],
 "slides": [
  S("intro", "Introduction", "Two ways to describe every control", [
    P("A badge reader on the server room door, a policy requiring background checks, and an EDR agent all reduce risk, but in different ways. Security teams describe each control by its type (what it is) and its function (what it does)."),
    C("must", "Type answers 'what kind of control?' (administrative, technical, physical). Function answers 'when does it act?' (prevent, detect, respond, correct).", "Exam questions often ask you to classify a control on one of these axes.")],
    "Ask the learner to classify the badge reader both ways."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Classify controls as administrative, technical or physical", "Classify controls as preventive, detective, responsive or corrective", "Explain why one control can serve several functions", "Choose controls to fill gaps")],
    "Objective 2.4 lists control types and functions."),
  S("types", "Conceptual explanation", "Control types", [
    T(["Type", "Also called", "Examples"],
      ["Administrative", "Managerial", "Policies, procedures, security awareness training, background checks, risk assessments"],
      ["Technical", "Logical", "Firewalls, MFA, encryption, EDR, access control lists, DLP"],
      ["Physical", "", "Locks, fences, guards, badge readers, cameras, mantraps"]),
    C("remember", "If people follow it, it's administrative; if a system enforces it, it's technical; if you can touch it, it's physical.", "A quick way to classify under exam pressure.")],
    "Some frameworks also list 'operational' controls carried out by people day to day."),
  S("functions", "Visual diagram", "Control functions", [
    DIAG(SVG("Control functions over time", 640, 190, [
      ("prev", 10, 50, 145, 85, "Preventive", "Stop it happening", True),
      ("det", 170, 50, 145, 85, "Detective", "Notice it happened"),
      ("resp", 330, 50, 145, 85, "Responsive", "Contain it now"),
      ("corr", 490, 50, 140, 85, "Corrective", "Restore and fix")],
      "M155 92 L170 92 M315 92 L330 92 M475 92 L490 92"), {
      "prev": "Acts before an incident: MFA, firewalls, patching, application allow-listing, door locks.",
      "det": "Identifies an incident in progress or after it: IDS, SIEM alerts, log reviews, cameras, file integrity monitoring.",
      "resp": "Acts during an incident to limit damage: EDR host isolation, account disablement, blocking an IP, an incident response team.",
      "corr": "Repairs and restores after an incident: restoring from backup, reimaging, applying a patch to remove the weakness."}),
    C("compare", "Deterrent controls (warning signs, visible cameras) discourage attempts, and compensating controls substitute for a missing control. One control can have several functions: a visible camera is both deterrent and detective.", "Expect 'which function BEST describes' questions.")],
    "Tap each function."),
  S("demo", "Instructor demonstration", "Watch: mapping controls to a gap", [
    DEMO(("Scenario", "After a ransomware incident, the review finds attackers got in with a stolen VPN password and weren't noticed for 4 days."),
         ("Preventive gap", "No MFA on the VPN: add MFA (technical, preventive)."),
         ("Detective gap", "No alerting on VPN logons from new countries: add a SIEM rule (technical, detective)."),
         ("Responsive gap", "No playbook for compromised remote access: write one (administrative, responsive)."),
         ("Corrective", "Backups worked, but restores were slow: test restores quarterly (administrative and technical, corrective).")),
    C("tip", "Map each lesson-learned finding to a control type and function; gaps across functions show where defence in depth is thin.", "Balanced coverage prevents single points of failure.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: classify it", [
    CHK("c1", "A SIEM rule alerts when an admin account logs on outside business hours. What type and function is it?",
        ["Technical and detective", "Administrative and preventive", "Physical and detective", "Technical and corrective"], 0,
        ["Correct. A system enforces it, and it identifies activity rather than stopping it.", "It's system-enforced, and it doesn't prevent the logon.", "It isn't a physical control.", "It doesn't restore or repair anything."],
        "Does it stop the logon or notice it?",
        [("Restoring a server from a clean backup after ransomware is which function?",
          ["Corrective", "Detective", "Preventive", "Deterrent"], 0,
          ["Correct. It restores normal operation after the incident.", "It doesn't identify the incident.", "It acts after the event, not before.", "It doesn't discourage attackers."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Control traps", [
    C("mistake", "'Policies are weak controls.' Administrative controls drive everything else, such as who gets access and how incidents are handled.", "Technical controls without policy are inconsistent."),
    C("mistake", "'Each control has exactly one function.' Many serve several.", "Choose the BEST fit when asked."),
    C("mistake", "'Patching is preventive only.' Patching after exploitation also corrects the weakness.", "Context decides the function.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Types: administrative (managerial), technical (logical), physical", "Functions: preventive, detective, responsive, corrective; also deterrent and compensating", "One control, several functions", "Balance controls across functions"),
    C("exam", "Read the scenario for timing: before (preventive), during discovery (detective), during containment (responsive), after (corrective).", "Timing usually reveals the function.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Type: who or what enforces the control", "Function: when it acts relative to an incident", "Controls can serve several functions", "Map gaps across all functions")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Security awareness training is which control type?", ["Administrative", "Technical", "Physical", "Corrective"], 0, "It's a people-and-process control."),
       AQ("EDR isolating a compromised host is BEST described as:", ["Responsive", "Preventive", "Deterrent", "Physical"], 0, "It contains an incident in progress."),
       AQ("Which is a physical preventive control?", ["A locked server room door", "A camera recording the hall", "A visitor sign-in policy", "A badge access log review"], 0, "Locks prevent entry; cameras and log reviews detect."),
       AQ("A visible camera that discourages theft and records it serves which functions?", ["Deterrent and detective", "Preventive and corrective", "Responsive and corrective", "Technical and administrative"], 0, "It discourages and records."),
       AQ("MFA on the VPN is which type and function?", ["Technical and preventive", "Administrative and detective", "Physical and preventive", "Technical and corrective"], 0, "A system-enforced control that stops unauthorized logons."))],
    "80% passes.")]}

L2 = {"id": "m13-l2", "module": "m13", "n": 2, "obj": ["2.4"],
 "subs": ["Risk: appetite / residual / inherent", "Risk strategies: accept / transfer / avoid / mitigate"],
 "title": "Risk appetite and risk strategies", "minutes": 40,
 "sources": [OBJ, "NIST SP 800-30 Rev. 1, Guide for Conducting Risk Assessments", "NIST SP 800-39, Managing Information Security Risk", "ISO 31000:2018 Risk management (terminology)"],
 "slides": [
  S("intro", "Introduction", "You can't remove all risk", [
    P("A company could eliminate the risk of its e-commerce site being hacked by shutting the site down. It won't, because the site makes money. Instead it decides how much risk it's willing to carry, reduces some, insures some, and formally accepts the rest."),
    C("must", "Risk management isn't about zero risk. It's about keeping risk within the organization's appetite by choosing, for each risk, to mitigate, transfer, avoid or accept it.", "Analysts' recommendations make sense only in this frame.")],
    "Ask the learner what risk their organization would never accept."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Distinguish inherent and residual risk", "Explain risk appetite and tolerance", "Apply the four risk strategies", "Calculate simple quantitative risk (SLE, ALE)")],
    "Objective 2.4 lists risk appetite, residual and inherent risk, and risk strategies."),
  S("terms", "Visual diagram", "Inherent, residual, appetite", [
    DIAG(SVG("Risk levels", 640, 200, [
      ("inh", 10, 50, 190, 90, "Inherent risk", "Before controls"),
      ("ctrl", 225, 50, 190, 90, "Controls", "Reduce likelihood or impact"),
      ("res", 440, 50, 190, 90, "Residual risk", "What remains", True)],
      "M200 95 L225 95 M415 95 L440 95"), {
      "inh": "The level of risk with no controls in place: the raw likelihood and impact of a threat exploiting a vulnerability.",
      "ctrl": "Controls lower the likelihood, the impact, or both.",
      "res": "Risk that remains after controls. If residual risk is within the risk appetite, it can be accepted; if not, more treatment is needed."}),
    T(["Term", "Meaning"], ["Risk appetite", "How much risk the organization is willing to pursue or retain to meet its goals; set by leadership"], ["Risk tolerance", "The acceptable variation around that appetite for a specific objective"], ["Risk register", "A record of risks, owners, ratings, treatments and status"]),
    C("remember", "Inherent risk minus the effect of controls equals residual risk. Residual risk is compared against appetite.", "These three terms often appear together.")],
    "Tap each stage."),
  S("strategies", "Technical explanation", "The four strategies", [
    T(["Strategy", "Meaning", "Example"],
      ["Mitigate (reduce)", "Apply controls to lower likelihood or impact", "Patch, add MFA, segment the network"],
      ["Transfer (share)", "Shift financial impact to another party", "Cyber insurance; contracts with service providers"],
      ["Avoid", "Stop the activity that creates the risk", "Retire a legacy system; don't launch a risky feature"],
      ["Accept", "Knowingly retain the risk, usually when it's within appetite or treatment costs too much", "Documented acceptance by the risk owner, with review date"]),
    C("warn", "Transferring risk moves financial consequences, not responsibility. After a breach, the organization still owns its customers' trust and legal obligations.", "Insurance doesn't transfer accountability.")],
    "Ask the learner for one example of avoidance at work."),
  S("quant", "Technical explanation", "Quantitative risk", [
    T(["Term", "Formula", "Example"],
      ["Asset value (AV)", "Value of the asset", "$200,000 customer database"],
      ["Exposure factor (EF)", "Share of value lost in one event", "40%"],
      ["Single loss expectancy (SLE)", "AV x EF", "$200,000 x 0.4 = $80,000"],
      ["Annualized rate of occurrence (ARO)", "Expected events per year", "0.5 (once every two years)"],
      ["Annualized loss expectancy (ALE)", "SLE x ARO", "$80,000 x 0.5 = $40,000 per year"]),
    C("tip", "If a control costs less per year than the reduction in ALE it delivers, it's usually worth buying.", "ALE comparisons justify security spending.")],
    "Work through the example aloud."),
  S("demo", "Instructor demonstration", "Watch: treating four risks", [
    DEMO(("Risk 1", "Unpatched internet-facing VPN: high likelihood and impact. Mitigate now (patch, MFA)."),
         ("Risk 2", "Ransomware recovery costs: buy cyber insurance (transfer) as well as keeping backups (mitigate)."),
         ("Risk 3", "An old FTP service used by one partner: replace it with SFTP and retire FTP (avoid)."),
         ("Risk 4", "Minor information disclosure on an internal wiki page: low impact, within appetite. Accept with documentation."),
         ("Register", "Each risk recorded with owner, strategy, residual rating and review date.")),
    C("real", "Most real risks get a mix of strategies, such as mitigation plus insurance.", "Strategies aren't exclusive.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: pick the strategy", [
    CHK("c1", "A company buys cyber insurance to cover ransomware recovery costs. Which strategy is this?",
        ["Transfer", "Avoid", "Accept", "Mitigate"], 0,
        ["Correct. Financial impact is shifted to the insurer.", "The activity continues, so it isn't avoidance.", "They're not simply retaining the risk.", "Insurance doesn't reduce likelihood or impact itself."],
        "Who pays when it happens?",
        [("An asset is worth $500,000 and one incident would destroy 20% of its value. What is the SLE?",
          ["$100,000", "$50,000", "$500,000", "$20,000"], 0,
          ["Correct. SLE = 500,000 x 0.2.", "That would be a 10% exposure factor.", "That would be 100% exposure.", "That confuses the percentage with the result."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Risk traps", [
    C("mistake", "'Accepting risk means ignoring it.' Acceptance is a documented decision with an owner and review date.", "Undocumented acceptance is just neglect."),
    C("mistake", "'Insurance solves the problem.' It pays some costs; it doesn't prevent incidents or remove responsibility.", "Combine transfer with mitigation."),
    C("mistake", "'Security sets risk appetite.' Leadership and the board set it; security advises.", "Appetite is a business decision.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Inherent vs residual risk; appetite and tolerance", "Mitigate, transfer, avoid, accept", "SLE = AV x EF; ALE = SLE x ARO", "Risk register and risk owners"),
    C("exam", "Retiring a system or stopping an activity is avoidance; buying insurance is transfer; adding controls is mitigation; documenting and living with it is acceptance.", "These mappings are classic exam items.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Controls turn inherent risk into residual risk", "Compare residual risk with appetite", "Choose mitigate, transfer, avoid or accept, often in combination", "Use SLE and ALE to compare costs")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("What is residual risk?", ["Risk remaining after controls", "Risk before any controls", "Risk the insurer accepts", "Risk from third parties only"], 0, "Residual risk is what's left after treatment."),
       AQ("Shutting down a legacy service to remove its risk is which strategy?", ["Avoid", "Transfer", "Accept", "Mitigate"], 0, "Stopping the activity avoids the risk."),
       AQ("SLE is $60,000 and ARO is 0.25. What is the ALE?", ["$15,000", "$240,000", "$60,250", "$6,000"], 0, "ALE = 60,000 x 0.25."),
       AQ("Who typically sets an organization's risk appetite?", ["Senior leadership or the board", "The CISO acting on their own", "The internal audit function", "Each business system's owner"], 0, "Appetite is a leadership decision. The CISO advises, audit checks adherence, and owners act within the appetite set for them."),
       AQ("Which statement about risk transfer is accurate?", ["It shifts financial impact, not accountability", "It removes the risk from the organization", "It lowers the likelihood of an incident", "It makes the insurer liable to customers"], 0, "The organization remains responsible."))],
    "80% passes.")]}

L3 = {"id": "m13-l3", "module": "m13", "n": 3, "obj": ["2.4"], "subs": ["Policies, governance and SLOs"],
 "title": "Policies, governance and SLOs", "minutes": 35,
 "sources": [OBJ, "NIST Cybersecurity Framework 2.0 (Govern function)", "NIST SP 800-100, Information Security Handbook: A Guide for Managers", "Google SRE book: SLIs, SLOs and SLAs (terminology)"],
 "slides": [
  S("intro", "Introduction", "Who decides, and how do we know it's working?", [
    P("The vulnerability team says critical findings should be fixed in 15 days. The server team says 60. Nobody can settle it, because there's no policy and no agreed target. Governance gives the authority; policies and service level objectives give the rules and the measures."),
    C("must", "Governance sets who decides; policies set the rules; standards and procedures say how; SLOs set measurable targets for things like remediation time.", "Without them, every remediation becomes a negotiation.")],
    "Ask who approves security policy in the learner's organization."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Distinguish policies, standards, procedures and guidelines", "Describe governance roles", "Distinguish SLAs, SLOs and SLIs", "Write a measurable remediation SLO")],
    "Objective 2.4 lists policies, governance and SLOs."),
  S("docs", "Visual diagram", "The document hierarchy", [
    DIAG(SVG("Policy hierarchy", 640, 210, [
      ("pol", 160, 10, 320, 45, "Policy", "What and why; mandatory", True),
      ("std", 120, 62, 400, 45, "Standard", "Specific mandatory requirements"),
      ("proc", 80, 114, 480, 45, "Procedure", "Step-by-step how-to"),
      ("guide", 40, 166, 560, 40, "Guideline", "Recommended, not mandatory")]), {
      "pol": "High-level statement of intent approved by leadership, such as 'Vulnerabilities shall be remediated according to risk.'",
      "std": "Specific mandatory requirements that support the policy, such as 'Critical internet-facing vulnerabilities must be remediated within 7 days.'",
      "proc": "The steps to meet the standard, such as how to request an emergency patch window and verify the fix.",
      "guide": "Recommended practice that allows judgement, such as tips for testing patches on legacy applications."})],
    "Tap each level."),
  S("gov", "Technical explanation", "Governance roles", [
    T(["Role", "Responsibility"],
      ["Board / executive leadership", "Sets risk appetite and approves policy; oversees security"],
      ["CISO", "Leads the security program; advises on risk; reports to leadership"],
      ["Security steering committee", "Cross-business decisions, priorities and exceptions"],
      ["Data and system owners", "Accountable for their assets' risk; approve access and exceptions"],
      ["Custodians / administrators", "Operate and maintain systems according to policy"]),
    C("compare", "Owners are accountable; custodians do the work. A server admin patches (custodian), but the business owner accepts the risk if patching is delayed.", "Accountability questions often hinge on this.")],
    "Ask who the learner's data owner would be for HR records."),
  S("slo", "Technical explanation", "SLA, SLO and SLI", [
    T(["Term", "Meaning", "Example"],
      ["SLI (indicator)", "What you measure", "Days from detection to verified fix for critical findings"],
      ["SLO (objective)", "The internal target for the indicator", "95% of critical findings fixed within 15 days"],
      ["SLA (agreement)", "A formal commitment, often contractual, with consequences", "MSP must notify us of critical incidents within 1 hour or pay service credits"]),
    C("tip", "Good remediation SLOs are tiered by risk (Module 11) and measured on verified fixes, not ticket closures.", "Measuring closures rewards closing tickets, not fixing problems.")],
    "Point out that SLOs drive dashboards and escalation."),
  S("demo", "Instructor demonstration", "Watch: settling the dispute", [
    DEMO(("Policy", "Leadership approves: 'Vulnerabilities shall be remediated within timeframes based on risk tier.'"),
         ("Standard", "Tier 1: 7 days; Tier 2: 15 days; Tier 3: 30 days; Tier 4: 90 days. Exceptions via the exception process."),
         ("SLO", "Target: 95% of each tier within its timeframe, measured monthly from detection to verified fix."),
         ("Measure", "Last month: Tier 1 at 100%, Tier 2 at 88% (below target)."),
         ("Act", "The steering committee reviews Tier 2 delays; the server team gets an extra maintenance window.")),
    C("real", "Once timeframes are policy, missed SLOs become a governance conversation, not a personal argument.", "Governance depersonalizes enforcement.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: documents and targets", [
    CHK("c1", "'Critical vulnerabilities on internet-facing systems must be fixed within 7 days.' What kind of document is this?",
        ["A standard", "A guideline", "A procedure", "A policy"], 0,
        ["Correct. It's a specific, mandatory requirement supporting a policy.", "Guidelines are recommendations, not mandatory.", "Procedures give step-by-step instructions.", "Policies are higher-level statements of intent."],
        "Specific and mandatory.",
        [("'95% of Tier 2 findings remediated within 15 days' is an example of:",
          ["An SLO", "An SLI", "An SLA", "A KPI dashboard"], 0,
          ["Correct. It's a target for a measured indicator.", "The SLI is the measurement itself, such as days to fix.", "An SLA is a formal agreement, often with penalties.", "A dashboard displays metrics; it isn't the target."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Governance traps", [
    C("mistake", "'Policies tell you how to do things.' Policies state what and why; procedures give the how.", "Mixing levels makes policies hard to maintain."),
    C("mistake", "'SLO and SLA are the same.' SLAs are commitments to others, often with penalties; SLOs are internal targets.", "The distinction matters in vendor contracts."),
    C("mistake", "'Administrators own the risk on their systems.' Business owners are accountable.", "Custodians operate; owners decide.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Policy, standard, procedure, guideline", "Governance roles: leadership, CISO, committee, owners, custodians", "SLI, SLO, SLA", "Tiered, measurable remediation timeframes"),
    C("exam", "If remediation timeframes are disputed, the BEST answer usually points to policy and documented SLOs approved through governance.", "Authority comes from governance, not from the analyst.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Policies say what; standards set requirements; procedures say how; guidelines advise", "Owners are accountable, custodians operate", "SLIs measure, SLOs target, SLAs commit", "Measure verified fixes, not closed tickets")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which document gives step-by-step instructions?", ["A procedure", "A policy", "A guideline", "A standard"], 0, "Procedures describe how to do a task."),
       AQ("Who is accountable for accepting risk on a business application?", ["Its business owner", "Its system administrator", "The SOC Tier 2 lead", "The scanner's vendor"], 0, "Owners are accountable; custodians operate."),
       AQ("Which is an SLI for vulnerability management?", ["Days from detection to verified fix", "A target of 95% fixed in 15 days", "A contract clause with service credits", "The policy on remediation timelines"], 0, "SLIs are the measurements."),
       AQ("Which document is recommended rather than mandatory?", ["A guideline", "A standard", "A policy", "A procedure"], 0, "Guidelines allow judgement."),
       AQ("Why measure remediation on verified fixes rather than ticket closures?", ["Closures can happen without a real fix", "Verified fixes are easier to count", "Tickets can't be exported to dashboards", "SLAs forbid counting ticket closures"], 0, "Verification shows the risk was actually removed."))],
    "80% passes.")]}

L4 = {"id": "m13-l4", "module": "m13", "n": 4, "obj": ["2.4"], "subs": ["AppSec: SAST", "AppSec: DAST", "AppSec: SAMM"],
 "title": "SAST, DAST and SAMM", "minutes": 40,
 "sources": [OBJ, "OWASP Software Assurance Maturity Model (SAMM) v2 (owaspsamm.org)", "OWASP DevSecOps Guideline", "NIST SP 800-218, Secure Software Development Framework (SSDF)"],
 "slides": [
  S("intro", "Introduction", "Find flaws before attackers do", [
    P("A development team ships every week. Waiting for an annual penetration test means flaws live in production for months. Instead, a static scanner reviews code on every pull request, a dynamic scanner tests the staging site nightly, and the team uses a maturity model to plan improvements."),
    C("must", "SAST examines code without running it; DAST tests the running application from the outside; SAMM measures and improves the whole secure development program.", "Each finds different problems at different stages.")],
    "Ask where in the pipeline the learner would put each."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Compare SAST and DAST strengths and limits", "Place each in the development lifecycle", "Describe OWASP SAMM's structure", "Choose the right testing approach for a goal")],
    "Objective 2.4 lists SAST, DAST and SAMM."),
  S("compare", "Visual diagram", "SAST vs DAST", [
    DIAG(SVG("SAST vs DAST", 640, 190, [
      ("sast", 10, 40, 300, 110, "SAST (static)", "Reads source or binaries", True),
      ("dast", 330, 40, 300, 110, "DAST (dynamic)", "Attacks the running app")]), {
      "sast": "White-box analysis of source code, bytecode or binaries without running them. Finds issues early (in the IDE or pull request) and points to the exact line, such as unsanitized input reaching a SQL query. Weaknesses: false positives, no runtime or configuration context. Examples: Semgrep, CodeQL, SonarQube.",
      "dast": "Black-box testing of a deployed application by sending requests and analyzing responses. Finds runtime and configuration problems, such as missing headers or exploitable injection, regardless of language. Weaknesses: later in the lifecycle, needs a running environment, doesn't show the code line. Examples: ZAP, Burp Suite."}),
    C("compare", "SAST: early, inside-out, line-level, more false positives. DAST: later, outside-in, real behaviour, misses unreached code. IAST instruments the running app to combine some benefits of both.", "Expect a 'which testing method' question.")],
    "Tap each side."),
  S("pipeline", "Technical explanation", "Where they fit", [
    T(["Stage", "Testing"],
      ["Coding (IDE)", "SAST plugins give instant feedback"],
      ["Pull request / build", "SAST and SCA (Lesson 5) gate merges on serious findings"],
      ["Test / staging", "DAST scans the deployed app; authenticated scans cover logged-in areas"],
      ["Before major releases", "Manual testing and penetration tests for logic flaws"],
      ["Production", "Monitoring, WAF, bug bounty, periodic DAST with care"]),
    C("tip", "Gate builds only on high-confidence, high-severity findings at first. Blocking on every SAST warning frustrates developers and leads to bypasses.", "Adoption depends on a low-noise start.")],
    "Ask why DAST isn't run in the IDE."),
  S("samm", "Technical explanation", "OWASP SAMM", [
    T(["Business function", "Practices (3 each)"],
      ["Governance", "Strategy and metrics; policy and compliance; education and guidance"],
      ["Design", "Threat assessment; security requirements; security architecture"],
      ["Implementation", "Secure build; secure deployment; defect management"],
      ["Verification", "Architecture assessment; requirements-driven testing; security testing"],
      ["Operations", "Incident management; environment management; operational management"]),
    C("remember", "SAMM v2: 5 business functions, 15 security practices, each scored across maturity levels 1 to 3. It measures the secure software program, not a single application.", "SAMM is a maturity model, not a scanner.")],
    "Point out that NIST's SSDF (SP 800-218) is a related framework."),
  S("demo", "Instructor demonstration", "Watch: complementary findings", [
    DEMO(("SAST", "Flags a SQL query built with string concatenation in OrderController line 88; the developer fixes it before merge."),
         ("SAST noise", "Also flags 40 'possible path traversal' warnings in test code; suppressed for test folders after review."),
         ("DAST", "Nightly ZAP scan of staging finds missing HSTS and an admin page reachable without authentication: configuration and routing issues SAST couldn't see."),
         ("Fix", "Headers added in the web server config; route protection added and covered by a test."),
         ("SAMM", "The annual SAMM assessment shows Verification at level 1; the team plans requirements-driven security testing to reach level 2.")),
    C("real", "SAST and DAST found completely different problems. Neither alone was enough.", "Layered testing catches more.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: choose the method", [
    CHK("c1", "A team wants developers to see insecure code patterns before code is merged, with the exact file and line. Which approach fits BEST?",
        ["SAST in the pull request pipeline", "DAST against the production site", "A yearly external penetration test", "A SAMM maturity self-assessment"], 0,
        ["Correct. SAST analyzes code early and points to lines.", "DAST runs later and doesn't show code lines.", "Annual tests are too late and too infrequent for this goal.", "SAMM assesses program maturity, not code."],
        "Early and line-level.",
        [("Which issue is DAST MOST likely to find that SAST might miss?",
          ["Missing security headers in the server config", "An unsafe string concatenation on line 88", "A hard-coded API key in a source file", "An unused import of a cryptographic library"], 0,
          ["Correct. Server configuration is visible in responses, not source code.", "That's a source-code pattern SAST detects.", "Secrets in code are found by SAST and secret scanners.", "Unused imports are code quality issues found statically."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "AppSec traps", [
    C("mistake", "'SAST finds everything in the code.' It produces false positives and misses logic and configuration flaws.", "Triage SAST results and add DAST."),
    C("mistake", "'DAST covers the whole app.' It only tests what it can reach and log in to.", "Configure crawling and authentication."),
    C("mistake", "'SAMM is a tool you run.' It's a framework for assessing and improving the program.", "It guides what to do next.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("SAST: static, white-box, early, line-level, false positives", "DAST: dynamic, black-box, running app, configuration and runtime issues", "Pipeline placement: IDE, PR, staging, release", "SAMM v2: 5 functions, 15 practices, 3 maturity levels"),
    C("exam", "If a question says 'without executing the code', it's SAST; 'against the running application', it's DAST; 'measure the maturity of our secure development program', it's SAMM.", "Key phrases identify each.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("SAST reads code early; DAST tests running apps", "Use both at different stages", "Start pipeline gates with low noise", "SAMM measures and improves the program")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which method analyzes code without running it?", ["SAST", "DAST", "IAST", "Fuzzing"], 0, "Static analysis reads code."),
       AQ("Which is a common weakness of SAST?", ["False positives without runtime context", "It needs a deployed application to run", "It can't analyze compiled languages", "It only works on production systems"], 0, "SAST lacks runtime context and can over-report."),
       AQ("How many business functions does OWASP SAMM v2 define?", ["Five", "Three", "Fifteen", "Ten"], 0, "Governance, Design, Implementation, Verification, Operations."),
       AQ("Where is DAST usually run?", ["Against a deployed test or staging app", "Inside the developer's code editor", "On the source code repository directly", "On compiled binaries before linking"], 0, "DAST needs a running application."),
       AQ("Which framework helps plan improvements to a secure development program?", ["OWASP SAMM", "OWASP ZAP", "CVSS v4.0", "MITRE ATT&CK"], 0, "SAMM is a maturity model for software assurance."))],
    "80% passes.")]}

L5 = {"id": "m13-l5", "module": "m13", "n": 5, "obj": ["2.4"], "subs": ["Third-party: supply chain", "Third-party: SCA", "Third-party: SBOM"],
 "title": "Supply chain: SCA and SBOM", "minutes": 40,
 "sources": [OBJ, "CISA SBOM resources and NTIA minimum elements for an SBOM (2021)", "SPDX specification (ISO/IEC 5962:2021); OWASP CycloneDX specification", "CISA advisories on SolarWinds (2020), Log4Shell CVE-2021-44228 and XZ Utils CVE-2024-3094"],
 "slides": [
  S("intro", "Introduction", "You run code you didn't write", [
    P("In December 2021, Log4Shell (CVE-2021-44228) hit a logging library buried inside thousands of products. Organizations spent weeks just finding out where they used it. Those with a software bill of materials (SBOM) answered in hours."),
    C("must", "Most modern software is assembled from third-party and open-source components. Supply chain security means knowing what's inside (SBOM), checking it for known flaws (SCA), and managing the vendors you depend on.", "Attackers increasingly target suppliers to reach many victims at once.")],
    "Ask the learner how long it would take them to find every use of one library."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Describe software supply chain risks with real examples", "Explain software composition analysis", "Explain what an SBOM contains and its formats", "Describe vendor risk management practices")],
    "Objective 2.4 lists supply chain, SCA and SBOM."),
  S("risks", "Conceptual explanation", "Supply chain attacks and risks", [
    T(["Example", "What happened", "Lesson"],
      ["SolarWinds (2020)", "Attackers compromised the vendor's build system and inserted a backdoor into signed updates", "Trusted, signed updates can be malicious; monitor vendor software behaviour"],
      ["Log4Shell (2021)", "A critical flaw in a widely embedded open-source library", "You need to know which products contain which components"],
      ["XZ Utils (2024)", "A long-running effort by a contributor planted a backdoor in a compression library (CVE-2024-3094), caught before wide release", "Open-source maintainer trust can be abused"],
      ["Compromised packages", "Malicious or typosquatted packages published to npm or PyPI", "Vet dependencies and pin versions"]),
    C("remember", "Supply chain risk includes vulnerable components, malicious components and compromised vendors.", "Each needs different controls.")],
    "Ask which example is hardest to defend against. (SolarWinds-style build compromise.)"),
  S("sca", "Technical explanation", "Software composition analysis", [
    UL("SCA tools identify the open-source and third-party components in an application, including transitive dependencies (dependencies of dependencies)",
       "They match components against vulnerability databases and flag known CVEs, often with fixed versions",
       "They also check licences that may conflict with company policy",
       "Examples: OWASP Dependency-Check, GitHub Dependabot, Snyk, Trivy",
       "Run in the pipeline to block known-vulnerable components and continuously to catch new CVEs in existing software"),
    LOG("trivy fs --scanners vuln ./app",
        "pkg: org.apache.logging.log4j:log4j-core  installed: 2.14.1  fixed: 2.17.1  severity: CRITICAL  (CVE-2021-44228)"),
    C("compare", "SAST checks the code your team wrote; SCA checks the components you imported.", "Both are needed for full application coverage.")],
    "Point out that transitive dependencies are where most surprises hide."),
  S("sbom", "Visual diagram", "What an SBOM gives you", [
    DIAG(SVG("SBOM contents and use", 640, 200, [
      ("comp", 10, 50, 190, 90, "Components", "Name, version, supplier"),
      ("rel", 225, 50, 190, 90, "Relationships", "What depends on what"),
      ("use", 440, 50, 190, 90, "Fast answers", "'Are we affected?'", True)]), {
      "comp": "A list of components with name, version, supplier and unique identifiers (such as package URLs). The NTIA minimum elements also include author and timestamp.",
      "rel": "How components relate: which library is inside which package, including transitive dependencies.",
      "use": "When a new CVE appears, search your SBOMs to find affected products in minutes. VEX (Vulnerability Exploitability eXchange) statements from vendors say whether a listed component is actually exploitable in their product."}),
    T(["Format", "From"], ["SPDX", "Linux Foundation; published as ISO/IEC 5962:2021"], ["CycloneDX", "OWASP"]),
    C("tip", "Ask vendors for SBOMs for software you buy, and generate your own for software you build.", "SBOMs are only useful if you have them before the next Log4Shell.")],
    "Tap each part."),
  S("vendor", "Technical explanation", "Vendor risk management", [
    T(["Practice", "Purpose"],
      ["Due diligence before purchase", "Security questionnaires, SOC 2 Type II or ISO 27001 reports, penetration test summaries"],
      ["Contract terms", "Breach notification timelines, right to audit, security requirements, SBOM delivery"],
      ["Tiering vendors", "More scrutiny for vendors with data access or network connections"],
      ["Ongoing monitoring", "Reassess periodically; watch for breaches and advisories"],
      ["Limiting access", "Least privilege and monitored, time-limited access for vendor support"]),
    C("warn", "Vendor remote access tools and accounts are a common entry point. Limit, monitor and disable them when not in use.", "Many incidents start through a trusted supplier's access.")],
    "Ask what a SOC 2 Type II report shows. (Controls operating effectively over a period.)"),
  S("demo", "Instructor demonstration", "Watch: responding to a component CVE", [
    DEMO(("Alert", "A critical CVE is announced in a popular image-processing library."),
         ("Search SBOMs", "The SBOM repository shows the library in 3 internal apps and 2 vendor products."),
         ("Internal apps", "SCA confirms versions; developers update the dependency and redeploy within a day."),
         ("Vendors", "One vendor's VEX statement says the vulnerable function isn't used; the other has no SBOM and takes a week to reply."),
         ("Improve", "Procurement adds SBOM and VEX delivery requirements to the second vendor's renewal contract.")),
    C("real", "SBOMs turned a weeks-long hunt into a same-day response for the software that had them.", "The value of an SBOM shows up during the next crisis.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: supply chain", [
    CHK("c1", "Which tool category identifies vulnerable open-source libraries, including transitive dependencies, in an application?",
        ["Software composition analysis", "Static application security testing", "Dynamic application security testing", "Breach and attack simulation"], 0,
        ["Correct. SCA inventories components and matches them to known vulnerabilities.", "SAST analyzes your own code's logic, not component versions.", "DAST tests running behaviour, not component inventory.", "BAS tests detections."],
        "It's about imported components.",
        [("Which statement BEST describes the purpose of an SBOM?",
          ["An inventory of components in a piece of software", "A signed certificate proving software is safe", "A list of all vulnerabilities in a product", "A contract defining a vendor's security duties"], 0,
          ["Correct. It lists what's inside, so you can check for affected components.", "SBOMs don't certify safety.", "It lists components; vulnerabilities are matched separately (and VEX adds exploitability).", "Contracts are separate documents."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Supply chain traps", [
    C("mistake", "'Signed updates are always safe.' SolarWinds' malicious updates were signed.", "Monitor behaviour, not just signatures."),
    C("mistake", "'An SBOM tells you you're vulnerable.' It tells you what's present; vulnerability and exploitability need SCA and VEX.", "SBOM is inventory, not assessment."),
    C("mistake", "'Vendor security is the vendor's problem.' Their compromise becomes your incident.", "Manage vendor risk actively.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Supply chain examples: SolarWinds, Log4Shell, XZ Utils, malicious packages", "SCA: components, transitive dependencies, CVEs, licences", "SBOM: SPDX and CycloneDX; VEX for exploitability", "Vendor risk: due diligence, contracts, tiering, monitoring, limited access"),
    C("exam", "If a scenario asks how to quickly determine whether products contain a newly vulnerable library, the BEST answer is an SBOM (with SCA to confirm versions).", "This is the main SBOM use case.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Most software is built from third-party components", "SCA finds known-vulnerable components", "SBOMs (SPDX, CycloneDX) inventory them; VEX adds exploitability", "Manage vendors with due diligence, contracts and monitoring")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which SBOM format is maintained by OWASP?", ["CycloneDX", "SPDX", "STIX", "SARIF"], 0, "CycloneDX is OWASP's; SPDX is from the Linux Foundation."),
       AQ("What made the SolarWinds incident a supply chain attack?", ["Malicious code shipped in signed vendor updates", "A phishing email sent to SolarWinds customers", "A misconfigured public cloud storage bucket", "Weak passwords on customers' admin accounts"], 0, "The vendor's build process was compromised."),
       AQ("What does a VEX statement add to an SBOM?", ["Whether a listed vulnerability is exploitable", "The licence terms for each listed component", "A digital signature over the SBOM file", "The developer who wrote each component"], 0, "VEX communicates exploitability status."),
       AQ("Which contract term BEST supports supply chain security?", ["Required SBOM delivery and breach notification", "A 99.9% uptime SLA with service credits", "Annual vendor self-attestation of security", "Free upgrades to every new major version"], 0, "These give visibility and timely warning. Uptime SLAs cover availability, self-attestation is weak evidence, and free upgrades don't guarantee secure components."),
       AQ("What are transitive dependencies?", ["Dependencies of your direct dependencies", "Libraries declared in your manifest file", "Components replaced during each update", "Packages installed only in test builds"], 0, "They're pulled in indirectly and often overlooked."))],
    "80% passes.")]}

LESSONS = [L1, L2, L3, L4, L5]
