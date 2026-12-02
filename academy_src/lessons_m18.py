from lib import *

OBJ = "CompTIA CySA+ CS0-004 exam objectives, objective 4.1"

L1 = {"id": "m18-l1", "module": "m18", "n": 1, "obj": ["4.1"], "subs": ["Vulnerability scan reports", "Compliance findings"],
 "title": "Scan reports and compliance findings", "minutes": 35,
 "sources": [OBJ, "NIST SP 800-40 Rev. 4", "PCI DSS v4.0 Requirement 11.3 (scan reporting)", "CIS Benchmarks reporting concepts"],
 "slides": [
  S("intro", "Introduction", "A report is written for a reader", [
    P("The vulnerability team sends the server owners a 900-page PDF exported straight from the scanner. Nothing gets fixed. Next quarter they send each owner one page: their top five fixes, why each matters, and the deadline. Most get done."),
    C("must", "Vulnerability and compliance reports must be shaped for their audience: system owners need specific fixes, managers need trends and risk, auditors need evidence against requirements.", "Raw scanner output rarely drives action.")],
    "Ask the learner who reads vulnerability reports in their organization."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Structure a vulnerability report for different audiences", "Describe what a compliance finding contains", "Distinguish vulnerability findings from compliance findings", "Present evidence that supports audits")],
    "Objective 4.1 lists vulnerability scan reports and compliance findings."),
  S("audiences", "Technical explanation", "Report types by audience", [
    T(["Audience", "Needs", "Format"],
      ["System owners and admins", "Exactly what to fix, on which hosts, by when", "Grouped by fix, with host lists and deadlines"],
      ["Managers", "Progress, SLA compliance, overdue risks", "Trend charts, SLA tables, top risks"],
      ["Executives", "Overall risk and direction", "One-page summary, scorecard"],
      ["Auditors and assessors", "Evidence against specific requirements", "Scan reports, rescan proof, exception records"]),
    C("tip", "Group findings by remediation action and owner; owners act on 'apply update X to these 40 servers', not on 4,000 separate findings.", "Grouping makes reports actionable.")],
    "Ask which audience gets raw scanner output. (Usually none.)"),
  S("compliance", "Visual diagram", "Compliance findings", [
    DIAG(SVG("Compliance finding elements", 640, 190, [
      ("req", 10, 50, 145, 85, "Requirement", "Which control"),
      ("obs", 170, 50, 145, 85, "Observation", "What was found"),
      ("gap", 330, 50, 145, 85, "Gap and risk", "Why it matters", True),
      ("plan", 490, 50, 140, 85, "Remediation", "Owner, date")]), {
      "req": "The specific requirement or control tested, such as PCI DSS 11.3.1 or a CIS Benchmark item.",
      "obs": "What the assessor observed, with evidence: 'Internal scans for Q2 not performed for 14 CDE hosts.'",
      "gap": "How the observation falls short and the risk it creates.",
      "plan": "Agreed remediation with an owner and due date, or a documented compensating control or exception."}),
    C("compare", "A vulnerability finding says 'this host has flaw X'. A compliance finding says 'this control doesn't meet requirement Y'. One missing scan schedule can create a compliance finding without any vulnerability being found.", "Different questions, different reports.")],
    "Tap each element."),
  S("demo", "Instructor demonstration", "Watch: rewriting a report", [
    DEMO(("Before", "A 900-page export with 4,214 findings sorted by plugin ID."),
         ("Group", "Findings grouped into 37 remediation actions, each with an owner and host list."),
         ("Prioritize", "Tier 1 and Tier 2 actions first, with deadlines from the remediation standard."),
         ("Managers", "A one-page trend: open criticals down 30% this quarter; 4 overdue Tier 1 items named."),
         ("Auditors", "Quarterly scan reports, rescan evidence and the exception register filed by requirement.")),
    C("real", "The same data supports every audience; only the shape changes.", "Write once, present several ways.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: reports", [
    CHK("c1", "Which report format BEST helps server owners act?",
        ["Findings grouped by fix, with hosts and due dates", "Every finding sorted by severity, then by host name", "A one-page chart of overall risk trends by quarter", "The scanner's full PDF export with remediation notes"], 0,
        ["Correct. Owners act on specific fixes and deadlines.", "Severity order still scatters one fix across thousands of rows.", "Trends suit managers, not hands-on work.", "Full exports bury the actions in detail."],
        "What does someone doing the work need?",
        [("An auditor finds the quarterly internal scan wasn't performed for some in-scope hosts. What kind of finding is this?",
          ["A compliance finding", "A vulnerability finding", "A false positive", "A risk acceptance"], 0,
          ["Correct. A control didn't meet a requirement.", "No specific flaw was found on a host.", "It's a real gap.", "Nothing was formally accepted."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Reporting traps", [
    C("mistake", "'Send everyone the full report.' Each audience needs a different view.", "Tailor reports."),
    C("mistake", "'No vulnerabilities means compliant.' Missing processes create compliance findings too.", "Compliance tests controls, not just results."),
    C("mistake", "'Severity order is enough.' Owners need grouping by fix.", "Make reports actionable.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Tailor reports for owners, managers, executives and auditors", "Group by remediation action and owner", "Compliance finding: requirement, observation, gap, remediation", "Vulnerability vs compliance findings"),
    C("exam", "If a question asks how to improve remediation from scan reports, the BEST answer usually involves grouping by fix and owner with deadlines.", "Actionability is the theme.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Shape reports for their readers", "Group findings by fix and owner", "Compliance findings tie observations to requirements", "Keep evidence for auditors")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which audience MOST needs trend charts and SLA compliance?", ["Managers", "System admins", "Auditors", "Developers"], 0, "Managers track progress and deadlines."),
       AQ("What does a compliance finding reference?", ["A specific requirement or control", "A specific CVE and CVSS score", "The scanner's plugin feed version", "The attacker's known techniques"], 0, "It ties an observation to a requirement."),
       AQ("Why group findings by remediation action?", ["One fix can close many findings", "Scanners require grouped exports", "It hides low-severity findings", "Auditors only accept grouped data"], 0, "Owners act on fixes, not finding counts."),
       AQ("Which evidence BEST supports an auditor's review of quarterly scanning?", ["Scan reports and rescan results", "A list of the scanner's plugins", "The team's on-call schedule", "Screenshots of the scan console"], 0, "Reports and rescans show the process ran and issues were fixed."),
       AQ("Which is a vulnerability finding rather than a compliance finding?", ["A host is missing a critical patch", "Scans weren't run in the last quarter", "No exception register is maintained", "The scan policy was never approved"], 0, "It's a specific flaw on a host."))],
    "80% passes.")]}

L2 = {"id": "m18-l2", "module": "m18", "n": 2, "obj": ["4.1"], "subs": ["Risk scorecards", "Metrics/KPIs: trends / top risks / SLA"],
 "title": "Risk scorecards and KPIs", "minutes": 35,
 "sources": [OBJ, "NIST SP 800-55, Measurement Guide for Information Security", "CIS Controls measurement guidance"],
 "slides": [
  S("intro", "Introduction", "What leadership actually needs to see", [
    P("The board asks: are we getting safer? A chart showing 4,000 open findings doesn't answer it. A scorecard showing critical exposure halved, 96% of Tier 1 fixes within SLA, and the three biggest remaining risks with owners does."),
    C("must", "Scorecards and KPIs turn vulnerability data into a few measures that show risk, trend and accountability.", "Good metrics change decisions; vanity metrics don't.")],
    "Ask the learner what one number they'd show a board."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Design a risk scorecard", "Choose KPIs for trends, top risks and SLA compliance", "Avoid misleading metrics", "Present metrics to different audiences")],
    "Objective 4.1 lists risk scorecards and metrics/KPIs."),
  S("kpis", "Technical explanation", "Useful vulnerability KPIs", [
    T(["KPI", "What it shows"],
      ["SLA compliance by tier", "Share of findings fixed within the agreed timeframe"],
      ["Mean time to remediate (by tier)", "How quickly risk is removed"],
      ["Open Tier 1/KEV findings on exposed assets", "Current serious exposure"],
      ["Trend of risk-weighted exposure", "Whether risk is going up or down over time"],
      ["Scan coverage", "Share of assets scanned with successful credentials"],
      ["Recurring findings", "Fixes that didn't stick"],
      ["Exceptions open and overdue", "Accepted risk and its management"]),
    C("compare", "Leading indicators (coverage, patch cycle time) predict future risk; lagging indicators (incidents, overdue criticals) show past results.", "A balanced scorecard has both.")],
    "Ask which KPI would expose a scanning gap. (Coverage.)"),
  S("card", "Visual diagram", "A one-page scorecard", [
    DIAG(SVG("Risk scorecard", 640, 210, [
      ("exp", 10, 20, 300, 80, "Exposure", "KEV items on exposed assets: 3 (down from 11)", True),
      ("sla", 330, 20, 300, 80, "SLA compliance", "Tier 1: 96%, Tier 2: 88%"),
      ("cov", 10, 115, 300, 80, "Coverage", "92% of assets scanned with credentials"),
      ("top", 330, 115, 300, 80, "Top risks", "3 named, with owners and dates")]), {
      "exp": "The most important number: known-exploited vulnerabilities on internet-facing or critical assets, with its trend.",
      "sla": "Whether remediation commitments are being met, by tier; misses are explained.",
      "cov": "How much of the environment the numbers actually represent. Low coverage makes everything else less trustworthy.",
      "top": "The few biggest residual risks in plain language, each with an owner, plan and date."}),
    C("tip", "Use traffic-light status with clear thresholds (for example green at 95% or more SLA compliance) and always show the trend.", "Thresholds and trends make the scorecard readable at a glance.")],
    "Tap each panel."),
  S("traps", "Technical explanation", "Metrics that mislead", [
    T(["Misleading metric", "Problem", "Better"],
      ["Total open findings", "Dominated by low-risk items; rises when coverage improves", "Risk-weighted exposure"],
      ["Tickets closed", "Rewards closing, not fixing", "Verified fixes"],
      ["Average CVSS", "Says nothing about exploitation or context", "KEV and Tier 1 counts"],
      ["Patches deployed", "Activity, not outcome", "Exposure removed"]),
    C("warn", "Improving scan coverage often raises finding counts at first. Explain this to leadership so better visibility isn't mistaken for worse security.", "Context prevents bad conclusions.")],
    "Ask why total findings can rise as security improves."),
  S("demo", "Instructor demonstration", "Watch: building the quarterly scorecard", [
    DEMO(("Exposure", "KEV-listed findings on exposed assets: 11 last quarter, 3 now; all 3 have plans due within 7 days."),
         ("SLA", "Tier 1 at 96% (green); Tier 2 at 88% (amber): delayed by a vendor patch for the ERP system."),
         ("Coverage", "92% credentialed coverage, up from 78%; total findings rose 15% as a result, explained in a note."),
         ("Top risks", "Legacy imaging system (exception, segmented), ERP patch delay, unmanaged IoT cameras."),
         ("Ask", "Leadership asked to approve budget for IoT segmentation.")),
    C("real", "A good scorecard ends with a decision or request, not just numbers.", "Metrics exist to drive action.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: metrics", [
    CHK("c1", "Which KPI BEST shows whether remediation commitments are being met?",
        ["SLA compliance by risk tier", "Total number of open findings", "Average CVSS of all findings", "Number of scans run this month"], 0,
        ["Correct. It measures fixes within agreed timeframes.", "Totals don't reflect commitments.", "Average scores don't show timeliness.", "Scan counts are activity."],
        "Commitments are time-based.",
        [("Finding counts rose 15% after credentialed scanning expanded. How should this be presented?",
          ["As better visibility, with context", "As a sign security has worsened", "By hiding the new findings for now", "By returning to the old scan scope"], 0,
          ["Correct. More coverage reveals more; explain it.", "That misreads the cause.", "Hiding data undermines trust.", "Reducing coverage creates blind spots."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Scorecard traps", [
    C("mistake", "'More metrics are better.' A few meaningful ones beat dozens.", "Focus on decisions."),
    C("mistake", "'Show executives the technical detail.' Show risk, trend and asks.", "Detail belongs in appendices."),
    C("mistake", "'Metrics speak for themselves.' Context explains changes.", "Add short explanations.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Scorecards: exposure, SLA compliance, coverage, top risks", "KPIs: trends, mean time to remediate, recurring findings, exceptions", "Leading vs lagging indicators", "Avoid vanity metrics; add context"),
    C("exam", "For executive audiences, the BEST metrics show risk trend and top risks, not raw finding counts.", "Audience determines the metric.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Show exposure, SLA compliance, coverage and top risks", "Prefer risk-weighted and outcome metrics", "Explain changes with context", "End with a decision or request")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which is a leading indicator?", ["Scan coverage percentage", "Number of past breaches", "Overdue critical findings", "Last year's audit result"], 0, "Coverage predicts how well future risk is seen."),
       AQ("Why is 'tickets closed' a weak metric?", ["It rewards closing, not fixing", "It ignores how severe each item was", "It can't be broken down by team", "It counts reopened tickets twice"], 0, "Closed doesn't mean verified."),
       AQ("Which number BEST represents current serious exposure?", ["KEV findings on exposed assets", "Total findings across all hosts", "Average CVSS across the estate", "Patches deployed this quarter"], 0, "Exploited flaws on exposed assets matter most."),
       AQ("What should accompany a traffic-light status?", ["Clear thresholds and the trend", "The raw count behind each colour", "The owner of each metric shown", "A note on the data's source tool"], 0, "Thresholds and trends give meaning."),
       AQ("What should a good executive scorecard end with?", ["A decision or request", "The next quarter's targets", "A summary of all KPIs", "Thanks to each team lead"], 0, "Metrics should drive action."))],
    "80% passes.")]}

L3 = {"id": "m18-l3", "module": "m18", "n": 3, "obj": ["4.1"], "subs": ["Action plans: escalation / dependencies"],
 "title": "Action plans and escalation", "minutes": 30,
 "sources": [OBJ, "NIST SP 800-40 Rev. 4", "US federal Plan of Action and Milestones (POA&M) practice, as an example of action planning"],
 "slides": [
  S("intro", "Introduction", "A finding without a plan is a wish", [
    P("A critical finding on the ERP server is 45 days overdue. The server team says they're waiting for the application team, who are waiting for the vendor, who is waiting for a test window. Nobody owns the whole chain, and nobody has escalated."),
    C("must", "Action plans turn findings into scheduled work with owners, milestones and dependencies, and define when to escalate when things stall.", "Dependencies are where remediation silently stops.")],
    "Ask the learner how they'd unblock the ERP finding."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Build an action plan with owners, milestones and dependencies", "Identify dependencies that block remediation", "Define escalation triggers for overdue items", "Track plans to completion")],
    "Objective 4.1 lists action plans, escalation and dependencies."),
  S("plan", "Visual diagram", "Elements of an action plan", [
    DIAG(SVG("Action plan elements", 640, 190, [
      ("task", 10, 50, 145, 85, "Task", "What to do"),
      ("owner", 170, 50, 145, 85, "Owner", "Who's accountable"),
      ("deps", 330, 50, 145, 85, "Dependencies", "What it waits on", True),
      ("miles", 490, 50, 140, 85, "Milestones", "Dates, checkpoints")]), {
      "task": "The remediation or mitigation, such as 'Upgrade ERP middleware to version 9.2 on 4 servers'.",
      "owner": "A single accountable owner, even when several teams contribute.",
      "deps": "What must happen first: vendor patch, test environment, change window, budget, another team's work. Each dependency gets its own owner and date.",
      "miles": "Intermediate dates such as test complete, change approved, production deployed, verified. Missed milestones trigger escalation."}),
    C("compare", "A plan of action and milestones (POA&M) is a formal version used in some regulated and government environments to track weaknesses to closure.", "The idea is the same in any organization.")],
    "Tap each element."),
  S("escalation", "Technical explanation", "Escalating stalled remediation", [
    T(["Trigger", "Escalate to"],
      ["Milestone missed", "The owner's manager"],
      ["SLA breached for Tier 1 or Tier 2", "Security leadership and the business owner"],
      ["Dependency blocked by another team or vendor", "The manager of the blocking team; vendor management"],
      ["Risk can't be fixed in a reasonable time", "Exception process and risk owner (Module 12)"],
      ["New exploitation of an open item", "Immediate escalation; re-prioritize"]),
    C("tip", "Escalation should be routine and factual: 'Item X, Tier 1, 10 days overdue, blocked by Y, need decision Z.' It's not a complaint.", "Neutral escalation gets faster decisions.")],
    "Ask the learner to write an escalation sentence for the ERP case."),
  S("demo", "Instructor demonstration", "Watch: unblocking the ERP finding", [
    DEMO(("Map", "Dependencies: vendor patch (available), test environment (busy until next month), change window (monthly)."),
         ("Owner", "ERP application owner assigned overall accountability."),
         ("Escalate", "Tier 1 item 45 days overdue escalated to the IT director with a request for priority use of the test environment."),
         ("Interim", "Compensating control: restrict access to the ERP admin interface to the admin VLAN until patched."),
         ("Result", "Test done in 5 days; patched in the next change window; verified by rescan.")),
    C("real", "Escalation resolved a scheduling conflict that no individual team could solve.", "Escalation exists for cross-team blockers.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: action plans", [
    CHK("c1", "A Tier 1 fix is blocked because another team controls the only test environment. What is the BEST next step?",
        ["Escalate to that team's manager with the facts", "Wait until the test environment becomes free", "Patch production now and test it afterwards", "Request a formal exception for the finding"], 0,
        ["Correct. Cross-team blockers need management decisions.", "Waiting lets the SLA breach grow.", "Skipping testing risks outages.", "An exception is for when a fix isn't feasible; this one is blocked only by scheduling."],
        "Who can resolve a resource conflict?",
        [("Why should each dependency in an action plan have its own owner and date?",
          ["So blocked steps are visible and accountable", "So the plan shows more progress each week", "So the vendor can sign off the overall plan", "So SLA clocks pause while dependencies wait"], 0,
          ["Correct. Unowned dependencies stall silently.", "Showing progress isn't the purpose.", "Vendors own their parts, not the plan.", "SLA clocks keep running; dependencies don't pause risk."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Action plan traps", [
    C("mistake", "'The remediation team owns everything.' Owners across teams and vendors must be named.", "Shared work still needs one accountable owner."),
    C("mistake", "'Escalation is a last resort.' It's a planned step when triggers are hit.", "Define triggers in advance."),
    C("mistake", "'Waiting is neutral.' Risk stays open while you wait.", "Use interim mitigations.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Action plans: task, owner, dependencies, milestones", "POA&M as a formal tracking method", "Escalation triggers: missed milestones, SLA breaches, blocked dependencies", "Interim mitigations while waiting"),
    C("exam", "If remediation is stalled by a dependency, the BEST answer usually combines escalation with an interim compensating control.", "Act on both the delay and the risk.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Plans need owners, dependencies and milestones", "Name owners for every dependency", "Escalate factually when triggers are hit", "Reduce risk while waiting")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("What does POA&M stand for?", ["Plan of action and milestones", "Policy of audit and monitoring", "Patch, observe and mitigate", "Process of analysis and metrics"], 0, "A formal weakness-tracking plan."),
       AQ("Which is a dependency in a remediation plan?", ["A vendor patch not yet released", "The finding's assigned risk tier", "The system owner's sign-off date", "The rescan scheduled after the fix"], 0, "The fix waits on it."),
       AQ("Which event should trigger escalation?", ["A missed milestone", "A change approval", "A vendor update", "A rescheduled test"], 0, "Missed dates show the plan is slipping."),
       AQ("What should be done while a fix waits on a dependency?", ["Apply interim compensating controls", "Mark the finding as risk accepted", "Pause the SLA clock for the item", "Reassign the item to the vendor"], 0, "Reduce risk during the wait."),
       AQ("What makes an escalation effective?", ["Facts, impact and a clear ask", "Copying senior leaders on it", "A full history of the delays", "Marking the email high priority"], 0, "Decision-makers need facts and a request."))],
    "80% passes.")]}

L4 = {"id": "m18-l4", "module": "m18", "n": 4, "obj": ["4.1"],
 "subs": ["Inhibitors: contractual / governance", "Inhibitors: business process interruption / degrading functionality", "Inhibitors: legacy / proprietary systems", "Inhibitors: patch availability"],
 "title": "Remediation inhibitors", "minutes": 35,
 "sources": [OBJ, "NIST SP 800-40 Rev. 4 (patching challenges)", "NIST SP 800-82 Rev. 3 (OT patching constraints)"],
 "slides": [
  S("intro", "Introduction", "Why the fix doesn't happen", [
    P("A list of overdue findings has a story behind each one: the hosting contract forbids customer patching, the factory can't stop the line, the lab software only runs on an old OS, the vendor hasn't released a fix. These are remediation inhibitors."),
    C("must", "Inhibitors are real constraints that delay or prevent fixes. Name the inhibitor, then choose a response: work around it, mitigate the risk, escalate, or formally accept.", "Understanding the cause of delay leads to the right action.")],
    "Ask the learner for one inhibitor they've seen."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Identify contractual and governance inhibitors", "Identify business process and functionality inhibitors", "Handle legacy, proprietary and patch-availability inhibitors", "Choose responses for each")],
    "Objective 4.1 lists these inhibitors."),
  S("types", "Visual diagram", "Inhibitors", [
    DIAG(SVG("Remediation inhibitors", 640, 200, [
      ("contract", 10, 40, 145, 85, "Contractual / governance", "SLAs, approvals"),
      ("biz", 170, 40, 145, 85, "Business interruption", "Can't stop operations"),
      ("legacy", 330, 40, 145, 85, "Legacy / proprietary", "Unsupported or closed", True),
      ("patch", 490, 40, 140, 85, "Patch availability", "No fix exists")]), {
      "contract": "Contracts or governance rules limit changes: a managed service provider owns patching, warranties void if the customer changes software, change freezes, slow change board approval.",
      "biz": "Fixing would interrupt critical operations or degrade functionality: 24/7 production lines, hospital systems, peak trading periods, patches known to break features.",
      "legacy": "Old or proprietary systems the vendor no longer supports, or that only the vendor may modify, such as medical devices and industrial controllers.",
      "patch": "The vendor hasn't released a fix, or the product is end of life."})],
    "Tap each inhibitor."),
  S("responses", "Technical explanation", "Responses to each inhibitor", [
    T(["Inhibitor", "Possible responses"],
      ["Contract with a provider", "Invoke contract security clauses; escalate through vendor management; negotiate SLAs at renewal"],
      ["Governance (change freezes, slow approvals)", "Emergency change process for Tier 1 items; pre-approved standard changes for routine patches"],
      ["Business interruption", "Plan around maintenance windows; use redundancy for rolling patches; schedule during planned shutdowns"],
      ["Degraded functionality", "Test and work with the vendor; apply partial fixes or configuration mitigations"],
      ["Legacy / proprietary", "Segmentation, allow-listing, monitoring; plan replacement; vendor-approved updates only"],
      ["No patch available", "Vendor workarounds, virtual patching, access restriction, monitoring (Module 11)"]),
    C("tip", "Record the inhibitor in the finding's record; it explains delays in metrics and drives the right escalation.", "Unexplained overdue items look like negligence.")],
    "Ask which inhibitor is hardest to remove permanently. (Legacy.)"),
  S("demo", "Instructor demonstration", "Watch: handling four overdue items", [
    DEMO(("Contract", "Hosted CRM unpatched: the provider patches quarterly. Escalated via vendor management; provider agrees to an emergency patch for the KEV item."),
         ("Business", "Factory HMI can't reboot until the planned shutdown in 6 weeks: segmentation and monitoring until then."),
         ("Legacy", "Lab analyzer on an unsupported OS: exception with compensating controls; replacement budgeted next year."),
         ("No patch", "Network appliance flaw with no fix: vendor workaround applied, management access restricted."),
         ("Report", "Each item's inhibitor shown on the scorecard with its interim control and target date.")),
    C("real", "Every inhibitor got a response; none was simply left waiting.", "Inhibitors explain delay; they don't excuse inaction.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: name the inhibitor", [
    CHK("c1", "A managed service provider's contract says only the provider can patch the servers it hosts. Which inhibitor is this?",
        ["Contractual", "Patch availability", "Legacy system", "Degraded functionality"], 0,
        ["Correct. The contract limits who can make changes.", "A patch may well exist.", "The servers may be modern.", "Nothing says the patch breaks features."],
        "Who is allowed to patch?",
        [("A patch for a production line controller can only be applied during an annual shutdown. What is the BEST interim response?",
          ["Segment and monitor the controller until then", "Apply the patch during a quiet production shift", "Record the finding as accepted until shutdown", "Ask the vendor to patch it remotely tonight"], 0,
          ["Correct. Reduce risk until the planned window.", "Patching during production may be unsafe even on quiet shifts.", "Acceptance without controls leaves risk unmanaged.", "Remote vendor patching still interrupts production and adds access risk."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Inhibitor traps", [
    C("mistake", "'An inhibitor means we can't do anything.' Mitigate, escalate or accept formally.", "Always record a response."),
    C("mistake", "'Legacy systems can't be protected.' Segmentation and allow-listing help a lot.", "Compensating controls work."),
    C("mistake", "'Contracts can't be changed.' Renewals and security clauses are leverage.", "Involve vendor management.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Contractual and governance inhibitors", "Business process interruption and degrading functionality", "Legacy and proprietary systems", "Patch availability"),
    C("exam", "Expect a scenario describing a delayed fix; first name the inhibitor, then pick the response that reduces risk within that constraint.", "Constraint-aware answers score best.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Name the inhibitor behind each delay", "Contract and governance: escalate and use emergency change", "Business and legacy: windows, segmentation, replacement plans", "No patch: workarounds and restrictions")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("A patch breaks a key feature of an application. Which inhibitor is this?", ["Degrading functionality", "Patch availability", "Legacy or proprietary", "Business interruption"], 0, "The fix degrades how the app works."),
       AQ("A change freeze blocks a Tier 1 fix. What is the BEST response?", ["Use the emergency change process", "Wait until the change freeze ends", "Request a risk exception instead", "Apply only a WAF rule for now"], 0, "Emergency change exists for urgent fixes."),
       AQ("Which response fits a proprietary medical device the vendor alone can update?", ["Segment it and request a vendor update", "Install the OS vendor's patch directly", "Replace it with a newer model at once", "Scan it actively to track the flaw"], 0, "Respect vendor control while reducing exposure."),
       AQ("Why record the inhibitor on each overdue finding?", ["It explains delays and guides escalation", "It pauses the finding's SLA clock", "It's needed to calculate the risk tier", "It satisfies the auditor's evidence need"], 0, "Context drives the right action."),
       AQ("Which is a governance inhibitor?", ["Slow change advisory board approvals", "A vendor that hasn't released a patch", "A system that's end of life", "A patch that degrades performance"], 0, "Approval processes are governance."))],
    "80% passes.")]}

L5 = {"id": "m18-l5", "module": "m18", "n": 5, "obj": ["4.1"], "subs": ["Stakeholder identification and communication"],
 "title": "Stakeholders and communication", "minutes": 30,
 "sources": [OBJ, "NIST SP 800-40 Rev. 4 (roles and responsibilities)", "Project management stakeholder analysis concepts (power/interest grid)"],
 "slides": [
  S("intro", "Introduction", "The right message to the right people", [
    P("A critical vulnerability in the payroll system needs a weekend outage. The vulnerability team tells IT. Nobody tells payroll, HR or the finance director. On Monday, payroll can't run and the security team is blamed for an outage that should have been planned together."),
    C("must", "Identify who owns, depends on, or decides about each system, and communicate with them in terms they care about: risk, impact, timing and what you need from them.", "Remediation succeeds through people, not just patches.")],
    "Ask the learner who would need to know about a payroll outage."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Identify stakeholders for vulnerability remediation", "Tailor messages to each stakeholder", "Choose communication timing and channels", "Handle disagreement constructively")],
    "Objective 4.1 lists stakeholder identification and communication."),
  S("who", "Visual diagram", "Who the stakeholders are", [
    DIAG(SVG("Stakeholders", 640, 210, [
      ("owner", 10, 20, 145, 75, "System owner", "Accountable for risk", True),
      ("tech", 170, 20, 145, 75, "Technical teams", "Do the work"),
      ("users", 330, 20, 145, 75, "Business users", "Affected by changes"),
      ("lead", 490, 20, 140, 75, "Leadership", "Decide and fund"),
      ("vendor", 170, 115, 145, 75, "Vendors", "Patches, support"),
      ("comp", 330, 115, 145, 75, "Compliance and audit", "Evidence, deadlines")]), {
      "owner": "Accountable for the system's risk; approves timing, exceptions and risk acceptance.",
      "tech": "System administrators, application teams and network teams who implement fixes.",
      "users": "People whose work is affected by outages or changes; they need advance notice.",
      "lead": "Executives and managers who set priorities, approve budgets and resolve conflicts.",
      "vendor": "Suppliers who provide patches, workarounds or must perform changes themselves.",
      "comp": "Compliance, audit and risk teams who track deadlines and need evidence."})],
    "Tap each stakeholder."),
  S("message", "Technical explanation", "Tailoring the message", [
    T(["Stakeholder", "Cares about", "Message example"],
      ["System owner", "Risk to their service, timing", "'This flaw is being exploited; we need a 2-hour window this week.'"],
      ["Technical team", "Exactly what and how", "'Apply version 9.2 to these 4 servers; rollback plan attached.'"],
      ["Business users", "When and how long", "'Payroll unavailable Saturday 02:00-04:00.'"],
      ["Leadership", "Business risk, cost, decisions", "'Delay increases breach risk on payroll data; approve the weekend outage.'"],
      ["Auditors", "Evidence and dates", "'Fixed on Nov 30; rescan attached.'"]),
    C("tip", "Lead with impact and the ask, then give detail. Busy stakeholders read the first two lines.", "Front-load what matters.")],
    "Have the learner rewrite one message for a different audience."),
  S("demo", "Instructor demonstration", "Watch: planning the payroll fix", [
    DEMO(("Identify", "Payroll owner (finance director), HR operations, application team, infrastructure, vendor support, users."),
         ("Owner", "Finance director told: actively exploited flaw, exposure on payroll data, 2-hour window needed; approves Saturday."),
         ("Teams", "Application and infrastructure teams get the change plan and rollback steps; vendor on standby."),
         ("Users", "HR operations notified 5 days ahead; reminder on Friday."),
         ("Close", "Owner and compliance get the verification evidence after the rescan.")),
    C("real", "Involving the owner early turned a potential conflict into a planned change.", "Early communication avoids blame.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: stakeholders", [
    CHK("c1", "Who should approve the timing of an outage to fix a business system?",
        ["The system's business owner", "The vulnerability manager", "The change advisory board", "The IT operations lead"], 0,
        ["Correct. The owner balances risk and business impact.", "The vulnerability manager recommends; they don't own the service.", "The CAB reviews the change, but the owner agrees the business timing.", "IT operations schedules work but doesn't own the business impact."],
        "Who is accountable for the service?",
        [("Which message BEST suits an executive?",
          ["Business risk, impact and the decision needed", "A detailed list of affected hosts and versions", "The technical root cause of the vulnerability", "The full remediation plan with each milestone"], 0,
          ["Correct. Executives decide based on risk and impact.", "Host detail belongs with technical teams.", "Root cause detail matters to engineers more than executives.", "The full plan is for managers and teams; executives need the decision."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Communication traps", [
    C("mistake", "'Telling IT is enough.' Business owners and users are affected too.", "Map all stakeholders."),
    C("mistake", "'One message for everyone.' Each audience needs different detail.", "Tailor messages."),
    C("mistake", "'Pushing harder wins disagreements.' Present risk clearly and use escalation paths.", "Facts and process, not pressure.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Stakeholders: owners, technical teams, users, leadership, vendors, compliance", "Tailor messages by audience", "Lead with impact and the ask", "Owners approve timing and accept risk"),
    C("exam", "If a question asks who must be consulted before a business-impacting fix, the system or business owner is usually the answer.", "Ownership drives approval.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Identify everyone who owns, does, depends on or decides", "Tailor detail to each audience", "Front-load impact and the request", "Close the loop with evidence")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which stakeholder needs exact steps and a rollback plan?", ["The technical team", "The executive sponsor", "The business users", "The external auditor"], 0, "Implementers need the how."),
       AQ("What should business users receive before a planned outage?", ["Advance notice of timing and duration", "An explanation of the vulnerability", "Instructions for testing afterwards", "A request to approve the change"], 0, "Users need to plan around it."),
       AQ("Who usually accepts residual risk when a fix is delayed?", ["The business owner", "The scanning analyst", "The vendor's support desk", "The help desk team"], 0, "Owners are accountable for risk."),
       AQ("Why lead messages with impact and the request?", ["Busy readers may stop after two lines", "It makes the message sound more urgent", "It's the format auditors expect to see", "It keeps technical detail out entirely"], 0, "Front-loading ensures the key point lands."),
       AQ("Which stakeholder needs verification evidence after the fix?", ["Compliance and audit", "Business users", "The vendor's sales rep", "The attacker"], 0, "They track deadlines and need proof."))],
    "80% passes.")]}

LESSONS = [L1, L2, L3, L4, L5]
