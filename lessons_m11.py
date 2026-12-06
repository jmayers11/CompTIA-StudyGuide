from lib import *

OBJ = "CompTIA CySA+ CS0-004 exam objectives, objective 2.3"

L2 = {"id": "m11-l2", "module": "m11", "n": 2, "obj": ["2.3"], "subs": ["Scoring: CVSS metrics"],
 "title": "CVSS metrics in depth", "minutes": 45,
 "sources": [OBJ, "FIRST CVSS v3.1 Specification", "FIRST CVSS v4.0 Specification (2023)", "NIST National Vulnerability Database (nvd.nist.gov)"],
 "slides": [
  S("intro", "Introduction", "What's inside the number", [
    P("Two findings both score 8.8. One needs a logged-in user to click a link; the other needs an attacker on the same network segment with low privileges. Same number, different stories. The CVSS vector string tells you which story you're dealing with."),
    C("must", "Read the CVSS vector, not just the score. The metrics explain how a vulnerability is exploited and what it affects.", "Vector details often change priority in your environment.")],
    "Recall the CVSS, EPSS and KEV lesson: CVSS measures severity, not likelihood."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Explain each CVSS v3.1 base metric", "Describe temporal and environmental metrics", "Describe what changed in CVSS v4.0", "Use environmental context to adjust a score")],
    "Objective 2.3 lists CVSS metrics."),
  S("base", "Technical explanation", "CVSS v3.1 base metrics", [
    T(["Metric", "Values", "Question it answers"],
      ["Attack Vector (AV)", "Network, Adjacent, Local, Physical", "From where can it be exploited?"],
      ["Attack Complexity (AC)", "Low, High", "Are special conditions outside the attacker's control needed?"],
      ["Privileges Required (PR)", "None, Low, High", "What access does the attacker need first?"],
      ["User Interaction (UI)", "None, Required", "Must a victim do something?"],
      ["Scope (S)", "Unchanged, Changed", "Can it affect components beyond the vulnerable one?"],
      ["Confidentiality, Integrity, Availability (C/I/A)", "High, Low, None", "How bad is the impact on each?"]),
    T(["Score", "Severity"], ["0.0", "None"], ["0.1-3.9", "Low"], ["4.0-6.9", "Medium"], ["7.0-8.9", "High"], ["9.0-10.0", "Critical"]),
    C("remember", "AV:N/AC:L/PR:N/UI:N is the worst exploitability combination: remote, easy, no privileges, no user action.", "Spotting it in a vector string is a fast way to judge urgency.")],
    "Have the learner decode AV:L/AC:H/PR:H/UI:R."),
  S("groups", "Visual diagram", "Base, temporal (threat) and environmental", [
    DIAG(SVG("CVSS metric groups", 640, 190, [
      ("base", 10, 50, 190, 85, "Base", "The flaw itself", True),
      ("temp", 225, 50, 190, 85, "Temporal / Threat", "Exploit maturity now"),
      ("env", 440, 50, 190, 85, "Environmental", "Your context")]), {
      "base": "Intrinsic characteristics that don't change over time or between environments. NVD and vendors usually publish the base score.",
      "temp": "In v3.1, temporal metrics cover exploit code maturity, remediation level and report confidence. In v4.0 this becomes the Threat group, centred on exploit maturity.",
      "env": "Your organization's view: how much confidentiality, integrity and availability matter for this asset, and any modified base metrics that reflect your controls, such as a service reachable only locally."}),
    C("tip", "Environmental scoring is where analysts add value: the same CVE can be critical on a payment server and low on an isolated lab VM.", "Published base scores know nothing about your environment.")],
    "Tap each group."),
  S("v4", "Technical explanation", "What changed in CVSS v4.0", [
    T(["Change", "Detail"],
      ["Attack Requirements (AT)", "New base metric for deployment conditions needed for the attack, separate from Attack Complexity"],
      ["User Interaction", "Now None, Passive or Active"],
      ["Scope removed", "Replaced by separate impact metrics for the vulnerable system (VC/VI/VA) and subsequent systems (SC/SI/SA)"],
      ["Threat metrics", "Replace temporal metrics; focus on Exploit Maturity"],
      ["Supplemental metrics", "Extra context such as Safety, Automatable and Recovery, which don't change the score"],
      ["Naming", "CVSS-B (base), CVSS-BT (base + threat), CVSS-BE, CVSS-BTE"]),
    C("compare", "Many databases still show v3.1 scores, and some show both. Check which version a score uses before comparing findings.", "v3.1 and v4.0 scores for the same flaw can differ.")],
    "Point out that the exam may show either version."),
  S("demo", "Instructor demonstration", "Watch: reading two vectors", [
    DEMO(("Finding A", "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H = 9.8: remote, easy, unauthenticated, full impact."),
         ("Finding B", "CVSS:3.1/AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H = 7.8: needs a local foothold with low privileges."),
         ("Context", "A is on an internal reporting server reachable only from one admin subnet; B is on 2,000 user laptops where phishing gives attackers a local foothold daily."),
         ("Environmental view", "A's modified attack vector is effectively adjacent with high attack requirements; B's local requirement is easy to meet in practice."),
         ("Decision", "B gets fixed broadly and quickly; A is fixed in the next window with network restrictions verified.")),
    C("exam", "Local privilege escalation flaws (AV:L, PR:L) score lower but are what attackers chain after phishing. Don't dismiss them on endpoints.", "Attack chains matter more than single scores.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: read the vector", [
    CHK("c1", "What does UI:R in a CVSS v3.1 vector mean?",
        ["A user must act, such as opening a file", "The attacker needs remote network access", "The attack needs a privileged account first", "The impact reaches other components too"], 0,
        ["Correct. User Interaction: Required.", "That's Attack Vector: Network.", "That's Privileges Required: High.", "That's Scope: Changed."],
        "UI stands for user interaction.",
        [("Which CVSS metric group reflects your organization's own context?",
          ["Environmental", "Base metrics", "Temporal", "Supplemental"], 0,
          ["Correct. Environmental metrics adjust for your security requirements and controls.", "Base describes the flaw itself.", "Temporal describes exploit maturity and fixes over time.", "Supplemental metrics add information without changing the score."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "CVSS traps", [
    C("mistake", "'CVSS is a risk score.' It measures technical severity; risk needs likelihood and business context.", "Combine it with EPSS, KEV and asset value."),
    C("mistake", "'Low AV:L scores can wait everywhere.' On widely phished endpoints, local flaws are easy to reach.", "Think about attack chains."),
    C("mistake", "'All databases show the same version.' Check v3.1 vs v4.0 before comparing.", "Mixed versions mislead comparisons.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Base metrics: AV, AC, PR, UI, S, C/I/A (v3.1); AT and split impacts in v4.0", "Severity bands: Low, Medium, High, Critical", "Temporal (v3.1) / Threat (v4.0) and Environmental groups", "Environmental context changes priority"),
    C("exam", "If you're given a vector string, decode exploitability first (AV, AC, PR, UI), then impact. Questions usually hinge on one metric.", "Methodical decoding avoids traps.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Read the vector, not just the score", "AV:N/AC:L/PR:N/UI:N is the most exploitable pattern", "Environmental metrics fit the score to your context", "CVSS v4.0 adds Attack Requirements and replaces Scope")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which CVSS v3.1 score range is rated High?", ["7.0-8.9", "4.0-6.9", "9.0-10.0", "6.0-7.9"], 0, "High is 7.0-8.9; Critical starts at 9.0."),
       AQ("Which metric combination is MOST easily exploitable?", ["AV:N/AC:L/PR:N/UI:N", "AV:L/AC:H/PR:H/UI:R", "AV:P/AC:L/PR:N/UI:N", "AV:A/AC:H/PR:L/UI:N"], 0, "Remote, low complexity, no privileges, no interaction."),
       AQ("What does Scope: Changed indicate in v3.1?", ["Impact extends beyond the vulnerable component", "The vendor changed the vulnerability's details", "The scanner recalculated the score for this host", "A user must change a setting to become vulnerable"], 0, "Scope change means other components can be affected."),
       AQ("Which new base metric did CVSS v4.0 introduce?", ["Attack Requirements (AT)", "Report Confidence (RC)", "Remediation Level (RL)", "Collateral Damage Potential"], 0, "AT is new in v4.0."),
       AQ("A 9.8 flaw sits on a server reachable only from one admin subnet. Which CVSS group lets you reflect that?", ["Environmental", "Base metrics", "Threat", "Supplemental"], 0, "Modified base metrics in the environmental group capture your context."))],
    "80% passes.")]}

L3 = {"id": "m11-l3", "module": "m11", "n": 3, "obj": ["2.3"],
 "subs": ["Context awareness: internal / external / isolated", "Criteria: asset value / impact"],
 "title": "Context: exposure, asset value and isolation", "minutes": 35,
 "sources": [OBJ, "CISA Stakeholder-Specific Vulnerability Categorization (SSVC) guide", "NIST SP 800-30 Rev. 1, Guide for Conducting Risk Assessments"],
 "slides": [
  S("intro", "Introduction", "Same flaw, three different priorities", [
    P("One vulnerability appears on three hosts: the public payment API, an internal HR application, and an air-gapped lab machine. The scanner rates them identically. The real risk couldn't be more different."),
    C("must", "Exposure (internet-facing, internal, isolated) and asset value (what's at stake if it's compromised) are the two context factors that most change priority.", "Context turns a severity list into a risk list.")],
    "Ask the learner to rank the three hosts before continuing."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Classify assets by exposure", "Judge asset value and business impact", "Combine exposure and value into priority", "Avoid common context mistakes")],
    "Objective 2.3 lists context awareness and asset value."),
  S("exposure", "Visual diagram", "Exposure levels", [
    DIAG(SVG("Exposure levels", 640, 190, [
      ("ext", 10, 50, 190, 85, "External", "Internet-facing", True),
      ("int", 225, 50, 190, 85, "Internal", "Reachable inside"),
      ("iso", 440, 50, 190, 85, "Isolated", "Segmented or air-gapped")]), {
      "ext": "Reachable from the internet: web servers, VPN gateways, email gateways, exposed APIs. Constantly scanned by attackers, so exploitation can come within hours of disclosure.",
      "int": "Reachable from the internal network. Exploitable after initial access, for example from a phished workstation, so still important for limiting lateral movement.",
      "iso": "Strictly segmented or air-gapped systems with no practical network path for attackers. Lower urgency, but not zero: insiders, USB media and misconfigured links can bridge isolation."}),
    C("warn", "Verify isolation before relying on it. 'Isolated' systems often have a forgotten management interface, remote support tool or dual-homed host.", "Assumed isolation is a common prioritization error.")],
    "Tap each level."),
  S("value", "Technical explanation", "Asset value and impact", [
    T(["Factor", "Questions"],
      ["Data", "Does it store or process regulated, personal, financial or secret data?"],
      ["Business function", "Would compromise stop revenue, operations or safety?"],
      ["Privilege", "Is it a domain controller, identity provider, backup server or management system that controls others?"],
      ["Dependencies", "How many other systems rely on it?"],
      ["Regulatory impact", "Would a breach trigger notification or fines?"]),
    C("tip", "Identity and management systems (domain controllers, hypervisor consoles, backup servers, CI/CD) often deserve top value even if they hold little data, because compromising them compromises everything.", "Control-plane assets are force multipliers for attackers.")],
    "Ask why a backup server is high value. (Ransomware targets backups.)"),
  S("matrix", "Practical application", "Combining exposure and value", [
    T(["", "High value", "Medium value", "Low value"],
      ["External", "Fix first (hours to days)", "Fix fast", "Fix soon"],
      ["Internal", "Fix fast", "Standard SLA", "Standard SLA"],
      ["Isolated (verified)", "Standard SLA", "Longer SLA", "Longest SLA"]),
    C("pbq", "Prioritization PBQs often give a few hosts with exposure, value and score. Rank by exploitation evidence first (KEV), then exposure and value, then score.", "That order matches how real teams prioritize.")],
    "Point out that the cells are example policy, not fixed rules."),
  S("demo", "Instructor demonstration", "Watch: ranking with context", [
    DEMO(("Findings", "The same CVE (CVSS 8.1, EPSS low, not in KEV) on: payment API (external, high value), HR app (internal, high value), lab VM (isolated, low value)."),
         ("Exposure", "The payment API is internet-facing and is scanned daily by others."),
         ("Value", "The HR app holds personal data; the lab VM holds nothing sensitive."),
         ("Check isolation", "The lab VM has a second NIC on the user network. It isn't really isolated, so it moves up from the bottom."),
         ("Result", "Payment API first, HR app second, lab VM third, after removing the extra NIC.")),
    C("real", "Checking the 'isolated' claim found a real path. Context decisions need evidence too.", "Trust but verify applies to context.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: context", [
    CHK("c1", "Which asset should MOST likely be patched first for the same high-severity flaw?",
        ["An internet-facing portal with payment data", "An internal print server used by one department", "A verified air-gapped lab machine with test data", "A domain-joined developer laptop on the office LAN"], 0,
        ["Correct. External exposure plus high value make it the top priority.", "Internal and low value.", "Isolated and low value.", "Internal and reachable after phishing, but lower exposure and value than the portal."],
        "Exposure and value together.",
        [("Why might a domain controller rank highly even if it holds little business data?",
          ["Compromising it gives control over other systems", "Domain controllers take longest to patch safely", "They're usually reachable from every VLAN and site", "They run more services than typical member servers"], 0,
          ["Correct. Identity infrastructure controls access to everything else.", "Patch effort doesn't make an asset more valuable.", "Wide reachability affects exposure, not the asset's value.", "Running more services adds attack surface, not business value."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Context traps", [
    C("mistake", "'Internal means safe.' Attackers who phish a user are inside.", "Internal exposure matters for lateral movement."),
    C("mistake", "'Isolated is isolated.' Verify network paths, management interfaces and remote tools.", "Unverified isolation is an assumption."),
    C("mistake", "'Value means data volume.' Control systems can matter more than data stores.", "Think about what an attacker gains.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("External, internal and isolated exposure", "Asset value: data, function, privilege, dependencies, regulation", "Combining exposure and value with exploitation evidence", "Verifying isolation claims"),
    C("exam", "When two findings have similar scores, the BEST tiebreakers are exposure and asset value.", "Context decides close calls.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Internet-facing high-value assets come first", "Internal assets still matter after initial access", "Verify isolation before lowering priority", "Identity and management systems are high value")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which exposure level is attacked MOST quickly after a vulnerability is published?", ["Internet-facing", "Internal only", "Air-gapped", "Partner VPN-only"], 0, "Internet-facing systems are scanned constantly."),
       AQ("A server marked isolated has a second NIC on the user VLAN. What should happen?", ["Treat it as internal and reprioritize", "Keep it at the isolated priority level", "Remove the NIC and keep the priority low", "Raise only its environmental CVSS score"], 0, "It has a real network path."),
       AQ("Which asset is MOST likely high value regardless of the data it stores?", ["The identity provider", "A lobby kiosk", "A test web server", "A meeting room display"], 0, "Identity systems control access to everything."),
       AQ("Which factor is NOT part of asset value?", ["The scanner's plug-in version", "Regulated data on the system", "Business processes that depend on it", "Systems it has privileges over"], 0, "Scanner details don't change what the asset is worth."),
       AQ("Two findings share a CVSS score. What should BEST break the tie?", ["Exposure and asset value", "The order the scanner listed them", "Which owner replies first", "The finding's plugin ID"], 0, "Context decides priority between similar scores."))],
    "80% passes.")]}

L4 = {"id": "m11-l4", "module": "m11", "n": 4, "obj": ["2.3"], "subs": ["Criteria: true/false positives", "Criteria: true/false negatives"],
 "title": "False positives and false negatives", "minutes": 30,
 "sources": [OBJ, "NIST SP 800-40 Rev. 4", "NIST SP 800-115"],
 "slides": [
  S("intro", "Introduction", "Errors have costs in both directions", [
    P("A vulnerability team sends 300 'critical' tickets to the database team. Forty turn out to be false positives. Next quarter, the database team ignores half the tickets, including two real ones. Meanwhile a server nobody scanned with credentials hides a real critical flaw: a false negative nobody sees."),
    C("must", "False positives waste effort and erode trust; false negatives leave real risk unaddressed. A good prioritization process manages both.", "Accuracy is part of prioritization, not separate from it.")],
    "Ask which error is more damaging over time, and why."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Explain how false positives distort priority lists", "Explain how false negatives create hidden risk", "Use accuracy data to improve prioritization", "Choose actions that reduce each error type")],
    "Builds on the validation lesson (Module 10, Lesson 6)."),
  S("cost", "Visual diagram", "The cost of each error", [
    DIAG(SVG("Error costs", 640, 190, [
      ("fp", 10, 40, 300, 110, "False positive", "Wasted work, lost trust"),
      ("fn", 330, 40, 300, 110, "False negative", "Hidden, unfixed risk", True)]), {
      "fp": "Teams spend patch windows on non-issues, owners stop trusting the scanner, and real findings get ignored along with the false ones. Priority lists become noisy.",
      "fn": "A real vulnerability isn't reported, so it's never prioritized or fixed. Causes include unscanned assets, failed credentials, blocked probes and missing plug-ins. Nobody knows the risk exists."}),
    C("compare", "False positives are visible and annoying; false negatives are invisible and dangerous.", "Don't tune away false negatives' warning signs in the effort to cut false positives.")],
    "Tap each side."),
  S("manage", "Technical explanation", "Managing accuracy in the process", [
    T(["Practice", "Reduces"],
      ["Validate high-severity findings before sending tickets", "False positives reaching owners"],
      ["Track false positive rates per plug-in or check", "Repeat false positives from known noisy checks"],
      ["Monitor credentialed scan success rates", "False negatives from failed logons"],
      ["Reconcile scanned hosts against the asset inventory", "False negatives from unscanned assets"],
      ["Keep plug-ins and templates current", "False negatives for new vulnerabilities"],
      ["Use a second source for critical assets (agent plus network scan)", "Both error types"]),
    C("tip", "Report scan coverage (percentage of assets scanned with successful credentials) alongside finding counts.", "Coverage shows how much the findings can be trusted.")],
    "Ask what 'coverage' means for a scan report."),
  S("demo", "Instructor demonstration", "Watch: fixing a trust problem", [
    DEMO(("Problem", "The database team says the scanner is 'always wrong' and has stopped responding."),
         ("Measure", "Review of last quarter: 40 of 300 database criticals were false positives, mostly from one banner-based check."),
         ("Fix FPs", "Switch database hosts to credentialed scans; suppress the noisy check where credentialed checks cover it, with evidence."),
         ("Find FNs", "Credentialed scans now find 12 real criticals the banner check never saw."),
         ("Outcome", "Ticket accuracy rises above 97%; the team resumes patching, and the 12 new findings are fixed.")),
    C("real", "Improving accuracy often reveals more real issues as it removes false ones.", "Better data improves both directions at once.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: accuracy", [
    CHK("c1", "Owners are ignoring tickets because many past findings were false positives. What is the BEST first step?",
        ["Measure and fix the checks causing false positives", "Escalate to the owners' managers for missed SLAs", "Mark all their findings critical to force action", "Pause scans of those systems until trust returns"], 0,
        ["Correct. Restore accuracy and trust with evidence.", "Escalation without fixing accuracy deepens distrust.", "Inflating severity makes the problem worse.", "Stopping scans creates false negatives."],
        "Fix the cause of the distrust.",
        [("Which metric BEST reveals a false negative risk in a scan program?",
          ["Share of assets scanned with working credentials", "Total number of critical findings each quarter", "Average CVSS score across all reported findings", "Number of tickets closed by system owners monthly"], 0,
          ["Correct. Low coverage means unseen vulnerabilities.", "Finding counts don't show what was missed.", "Average scores don't reveal gaps.", "Closures show activity, not coverage."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Accuracy traps", [
    C("mistake", "'Fewer findings means better security.' It may mean worse coverage.", "Check coverage before celebrating."),
    C("mistake", "'Owners can mark findings false positive themselves.' Validation needs evidence and an independent check.", "Self-certified exceptions hide real risk."),
    C("mistake", "'Suppressing a noisy check is always safe.' Make sure another check covers the same issue.", "Suppression can create false negatives.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("False positives: wasted effort and lost trust", "False negatives: hidden risk; causes and detection", "Validate before ticketing; measure accuracy", "Report coverage with findings"),
    C("exam", "When a question asks which is WORSE for security, a false negative usually is, because nobody acts on it.", "Visibility drives action.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("False positives erode trust; false negatives hide risk", "Validate high-severity findings before ticketing", "Track coverage and credential success", "Suppress noisy checks only with alternative coverage")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("What is a key long-term cost of frequent false positives?", ["Owners stop trusting and acting on findings", "Scan windows overrun as false checks pile up", "Real findings get lower CVSS scores over time", "Exception lists grow faster than finding lists"], 0, "Lost trust causes real findings to be ignored."),
       AQ("Which cause leads to false negatives?", ["Failed credentialed logons", "Banner-based version checks", "Duplicate host entries", "Overly broad plug-ins"], 0, "Without logon, local checks don't run."),
       AQ("Why report scan coverage alongside findings?", ["It shows how far the findings can be trusted", "It proves remediation SLAs are being met", "It shows which owners respond most quickly", "It's needed to calculate environmental CVSS"], 0, "Low coverage means unseen issues."),
       AQ("Before suppressing a noisy check, what should be confirmed?", ["Another check covers the same issue", "The system owner agrees to suppress it", "The finding has been open over 90 days", "The check's findings are mostly low risk"], 0, "Otherwise suppression creates blind spots."),
       AQ("Which is generally MORE dangerous?", ["A false negative", "A false positive", "A true negative", "A duplicate finding"], 0, "Missed vulnerabilities receive no remediation."))],
    "80% passes.")]}

L5 = {"id": "m11-l5", "module": "m11", "n": 5, "obj": ["2.3"],
 "subs": ["Criteria: patch / remediation availability", "Criteria: exploitability", "Mitigation: attack surface management"],
 "title": "Zero-days and patch availability", "minutes": 40,
 "sources": [OBJ, "CISA Known Exploited Vulnerabilities catalog and emergency directives (cisa.gov)", "NIST SP 800-40 Rev. 4", "Gartner / industry descriptions of external attack surface management (EASM)"],
 "slides": [
  S("intro", "Introduction", "No patch yet, attackers already in", [
    P("A vendor announces that its VPN appliance has a vulnerability being exploited in the wild. There's no patch yet, only a temporary mitigation and a promise of a fix 'in the coming weeks'. Thousands of organizations have the appliance on the internet."),
    C("must", "When no patch exists, you still have options: vendor mitigations, disabling features, restricting access, virtual patching, extra monitoring and, if needed, taking the system offline.", "'No patch' never means 'no action'.")],
    "Ask what the learner would do in the first hour."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Explain zero-days and n-days", "Weigh exploitability and patch availability in priority", "Choose interim mitigations when no fix exists", "Explain attack surface management")],
    "Objective 2.3 lists patch availability, exploitability and attack surface management."),
  S("terms", "Conceptual explanation", "Zero-day vs n-day", [
    T(["Term", "Meaning"],
      ["Zero-day", "A vulnerability exploited before the vendor has released a fix (defenders have had zero days to patch)"],
      ["N-day", "A known vulnerability with a fix available; still exploited where systems aren't patched"],
      ["Exploitability", "How practical exploitation is: public proof-of-concept, weaponized exploit, active exploitation (KEV), or theoretical only"],
      ["End of life (EOL)", "No more patches will ever come; mitigation or replacement is the only path"]),
    C("remember", "Most breaches use n-days: known flaws with patches available that weren't applied. Zero-days get headlines; n-days get most of the victims.", "Patching known exploited vulnerabilities fast prevents most exploitation.")],
    "Ask why n-days remain so common."),
  S("options", "Visual diagram", "Options when there's no patch", [
    DIAG(SVG("Interim mitigations", 640, 200, [
      ("vendor", 10, 40, 145, 75, "Vendor mitigation", "Config workaround"),
      ("disable", 170, 40, 145, 75, "Disable feature", "Remove the attack path"),
      ("restrict", 330, 40, 145, 75, "Restrict access", "IP allow-lists, VPN", True),
      ("vpatch", 490, 40, 140, 75, "Virtual patch", "WAF or IPS rule"),
      ("monitor", 170, 125, 145, 70, "Monitor and hunt", "Look for exploitation"),
      ("offline", 330, 125, 145, 70, "Take offline", "If risk is unacceptable")]), {
      "vendor": "Apply the vendor's published workaround, such as a configuration change or mitigation file, exactly as documented.",
      "disable": "Turn off the vulnerable component or feature if the business can live without it temporarily.",
      "restrict": "Limit who can reach the vulnerable service: management interfaces only from admin networks, or behind an additional authenticated gateway.",
      "vpatch": "Deploy WAF or IPS signatures that block known exploit patterns. Helpful, but attackers may find variants.",
      "monitor": "Hunt for indicators of past exploitation; zero-days are often exploited before disclosure. Check vendor and CISA indicators.",
      "offline": "If the system can't be protected and the risk is too high, take it offline until a fix is available. This is a business decision with leadership."}),
    C("warn", "For actively exploited edge devices, assume compromise may already have happened. Mitigating without checking for prior exploitation can leave an attacker in place.", "Hunting is part of the response, not an optional extra.")],
    "Tap each option."),
  S("asm", "Technical explanation", "Attack surface management", [
    UL("Attack surface management (ASM) continuously discovers and monitors everything attackers can reach, especially from the internet: domains, subdomains, IPs, cloud services, exposed ports and certificates",
       "External ASM (EASM) tools find forgotten assets, such as a test site on a cloud IP or an old VPN portal, that internal inventories miss",
       "Reducing attack surface is a mitigation in itself: decommission unused services, close ports, put management interfaces behind access controls, remove default pages",
       "When a new zero-day is announced, ASM data answers the first question instantly: do we expose that product to the internet, and where?"),
    C("tip", "The fastest zero-day response starts with knowing exactly which exposed assets run the affected product and version.", "ASM and inventory turn hours of searching into minutes.")],
    "Ask how long it would take the learner's organization to answer 'where do we run product X?'"),
  S("demo", "Instructor demonstration", "Watch: the first 24 hours", [
    DEMO(("Hour 0", "Vendor advisory and CISA KEV entry for an actively exploited VPN zero-day; no patch."),
         ("Hour 1", "ASM and inventory show two exposed appliances. Both get the vendor mitigation; management access is restricted to the admin network."),
         ("Hour 3", "Hunt using published indicators: one appliance shows suspicious files from before disclosure."),
         ("Hour 4", "Incident declared for that appliance: isolate, collect evidence, rotate credentials that passed through it."),
         ("Day 10", "Patch released and applied to both; rescans and the vendor's integrity checker confirm the fix.")),
    C("exam", "For a zero-day with no patch, the BEST immediate answers are vendor mitigations, access restriction and monitoring, not waiting for the patch.", "Questions test that you act before the fix exists.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: no patch available", [
    CHK("c1", "An internet-facing appliance has an actively exploited flaw with no patch. What is the BEST immediate action?",
        ["Apply the vendor mitigation and restrict access", "Wait for the patch, then fast-track its deployment", "Add a WAF signature and keep normal access open", "Run a credentialed scan first to confirm the CVE"], 0,
        ["Correct. Reduce exposure now and watch for exploitation.", "Waiting leaves an exploited flaw exposed in the meantime.", "A virtual patch helps, but attackers may use variants; access should still be restricted.", "Confirmation can come later; the advisory and exposure already justify acting."],
        "Act before the patch exists.",
        [("A file server runs an OS that reached end of life. What does this mean for remediation?",
          ["No more patches will come, so mitigate or replace", "The vendor will still patch critical flaws on request", "The OS can't be scanned for vulnerabilities anymore", "Its findings should be removed from the report"], 0,
          ["Correct. EOL systems need compensating controls or replacement.", "EOL means no routine patches; paid extended support is a separate, limited option.", "EOL systems can still be scanned.", "Findings stay; they need a plan."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Zero-day traps", [
    C("mistake", "'Zero-days are the main threat.' Unpatched known flaws cause far more incidents.", "Fix KEV-listed n-days quickly."),
    C("mistake", "'A WAF rule fixes it.' Virtual patches reduce risk; they don't remove the flaw.", "Apply the real fix when available."),
    C("mistake", "'Once mitigated, we're safe.' Exploitation may have happened before disclosure.", "Hunt for prior compromise.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Zero-day vs n-day; end-of-life systems", "Exploitability levels: theoretical, PoC, weaponized, actively exploited", "Interim mitigations: vendor workaround, disable, restrict, virtual patch, monitor, offline", "Attack surface management and exposure reduction"),
    C("exam", "If an exploited zero-day affects an edge device, expect the BEST answer to combine mitigation with checking for compromise.", "Mitigate and hunt together.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("No patch still means action: mitigate, restrict, monitor", "Most attacks use n-days; patch KEV items fast", "EOL systems need compensating controls or replacement", "ASM tells you where you're exposed, fast")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("What is a zero-day vulnerability?", ["One exploited before a fix is released", "One disclosed on the day it was found", "One with no CVE number assigned yet", "One fixed within a day of disclosure"], 0, "Defenders have had no time to patch."),
       AQ("Which interim mitigation reduces exposure MOST directly?", ["Restricting access to the vulnerable service", "Increasing logging on the vulnerable host", "Hunting for signs of earlier exploitation", "Adding the CVE to the SOC's watch list"], 0, "Fewer people can reach it, so fewer can exploit it. Logging, hunting and watch lists detect exploitation but don't reduce exposure."),
       AQ("What does a virtual patch usually mean?", ["A WAF or IPS rule blocking exploit patterns", "A vendor hotfix applied to a test VM first", "A config workaround from the vendor advisory", "A patch applied to the hypervisor, not guests"], 0, "It blocks exploit traffic without changing the vulnerable code. A vendor configuration workaround is a mitigation, but not a 'virtual patch' in the usual sense."),
       AQ("Which tool category BEST finds forgotten internet-facing assets?", ["External attack surface management", "Internal credentialed vulnerability scans", "A cloud configuration audit with Prowler", "Endpoint detection and response agents"], 0, "EASM continuously discovers external exposure, including assets nobody recorded. Internal scans, cloud audits and EDR only see assets you already know about or manage."),
       AQ("Why hunt for compromise after mitigating an exploited zero-day?", ["It may have been exploited before disclosure", "The vendor mitigation removes earlier evidence", "Hunting confirms that the mitigation worked", "Patches can't be applied to compromised hosts"], 0, "Exploitation often precedes public disclosure."))],
    "80% passes.")]}

L6 = {"id": "m11-l6", "module": "m11", "n": 6, "obj": ["2.3"], "subs": ["Criteria: active exploitation / threat intel", "Scoring: EPSS"],
 "title": "Building a defensible priority list", "minutes": 40,
 "sources": [OBJ, "CISA Stakeholder-Specific Vulnerability Categorization (SSVC) guide", "CISA Known Exploited Vulnerabilities catalog", "FIRST EPSS documentation"],
 "slides": [
  S("intro", "Introduction", "Explain your ranking to the auditor", [
    P("After a breach through a known vulnerability, an auditor asks: why was this finding ranked 412th? 'Because its CVSS was only 7.5' isn't a good answer if it was in the KEV catalog for three months. A defensible priority list uses clear, documented criteria that anyone can check."),
    C("must", "A defensible priority combines exploitation evidence (KEV, threat intelligence), likelihood (EPSS), severity (CVSS), exposure and asset value, and records why each decision was made.", "Documented, consistent criteria hold up to scrutiny.")],
    "Ask what the learner's current prioritization rule is."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Combine KEV, EPSS, CVSS and context into tiers", "Describe CISA's SSVC decision model", "Set remediation SLAs by tier", "Document priority decisions and risk acceptance")],
    "This lesson pulls Module 11 together."),
  S("tiers", "Visual diagram", "A tiered model", [
    DIAG(SVG("Priority tiers", 640, 220, [
      ("t1", 10, 20, 620, 45, "Tier 1: Act now", "In KEV or active exploitation, and exposed or high value", True),
      ("t2", 10, 72, 620, 45, "Tier 2: Fix fast", "High EPSS or public exploit, exposed or high value"),
      ("t3", 10, 124, 620, 45, "Tier 3: Standard SLA", "High/critical CVSS, internal, no exploitation evidence"),
      ("t4", 10, 176, 620, 40, "Tier 4: Scheduled", "Low risk, isolated or low value")]), {
      "t1": "Known exploitation plus exposure or high value. Fix or mitigate within days, or hours for internet-facing systems. KEV entries also come with CISA due dates for US federal agencies, a useful benchmark for others.",
      "t2": "Likely to be exploited soon (high EPSS percentile, public exploit code) on exposed or important assets. Fix within a short SLA.",
      "t3": "Severe but without exploitation evidence, mostly internal. Normal patch cycles.",
      "t4": "Low severity, isolated or low-value systems. Fix in routine maintenance, or accept with documentation."})],
    "Tap each tier. Point out that the exact SLAs are organizational policy."),
  S("ssvc", "Technical explanation", "CISA SSVC", [
    T(["SSVC decision point", "Question"],
      ["Exploitation", "None, public proof of concept, or active exploitation?"],
      ["Automatable", "Can attackers automate exploitation across many targets?"],
      ["Technical impact", "Partial or total control of the affected system?"],
      ["Mission and well-being impact", "How badly would compromise affect the organization's mission and people?"]),
    T(["SSVC outcome", "Meaning"], ["Track", "Monitor; fix in normal timelines"], ["Track*", "Monitor closely"], ["Attend", "Senior attention; fix sooner than standard"], ["Act", "Fix as soon as possible with leadership involvement"]),
    C("compare", "CVSS gives a number; SSVC gives a decision based on exploitation, automation, impact and mission. Many teams use CVSS and EPSS as inputs to an SSVC-style decision.", "Decision models are easier to defend than raw scores.")],
    "Ask how SSVC would treat an automatable, actively exploited flaw on a mission-critical system. (Act.)"),
  S("document", "Technical explanation", "Documenting decisions", [
    UL("Record the inputs for each priority: CVSS, EPSS, KEV status, exposure, asset value, compensating controls",
       "Record the decision and owner: tier, due date, remediation or mitigation plan",
       "Risk acceptance: when a fix isn't feasible, a business owner with authority formally accepts the risk, with a reason, compensating controls and an expiry date",
       "Track SLA compliance and report overdue Tier 1 and Tier 2 items to leadership"),
    C("tip", "Recompute priorities when inputs change: a new KEV entry or an EPSS jump should move a finding up automatically.", "Priority lists go stale as threats change.")],
    "Point out that the risk owner, not the analyst, accepts risk."),
  S("demo", "Instructor demonstration", "Watch: building this week's list", [
    DEMO(("Inputs", "1,200 open findings; data joined with KEV, EPSS, the CMDB (criticality) and ASM (exposure)."),
         ("Tier 1", "6 findings: KEV-listed on internet-facing VPN and web servers. Due in 72 hours; owners paged."),
         ("Tier 2", "41 findings: EPSS above the 95th percentile on external or crown-jewel systems. Due in 14 days."),
         ("Tier 3 and 4", "The rest, on standard 30- and 90-day SLAs; 3 legacy items go to risk acceptance with compensating controls."),
         ("Report", "Leadership sees tier counts, SLA compliance and the three risk acceptances with expiry dates.")),
    C("real", "Six urgent items are achievable; 1,200 'criticals' aren't. Tiering turns an impossible list into a plan.", "Focus is the goal of prioritization.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: tiers", [
    CHK("c1", "Which finding belongs in the top tier?",
        ["KEV-listed flaw on an internet-facing web server", "CVSS 9.8 flaw on an isolated lab VM with no data", "CVSS 5.3 flaw on an internal print server", "Informational finding about a TLS cipher order"], 0,
        ["Correct. Known exploitation plus exposure is the top tier.", "Severity alone doesn't override isolation and low value.", "Moderate severity on a low-value internal host.", "Informational items aren't vulnerabilities to fix urgently."],
        "Exploitation plus exposure.",
        [("A legacy system can't be patched for a year. Who should formally accept the residual risk?",
          ["The business owner with authority over it", "The vulnerability manager who triaged it", "The CISO's deputy on behalf of security", "The system administrator who maintains it"], 0,
          ["Correct. Risk acceptance belongs to an accountable business owner.", "The vulnerability manager recommends and records, but doesn't own the business risk.", "Security advises on risk, but the business owner of the system accepts it.", "Administrators run the system but usually lack authority to accept business risk."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Prioritization traps", [
    C("mistake", "'Sort by CVSS and work down.' It ignores exploitation and context.", "Use tiers with KEV, EPSS and context."),
    C("mistake", "'Risk acceptance is permanent.' Acceptances should expire and be reviewed.", "Conditions change."),
    C("mistake", "'Priorities are set once per quarter.' New exploitation data changes them weekly.", "Recompute as inputs change.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Tiers combining KEV, EPSS, CVSS, exposure and asset value", "SSVC: Track, Track*, Attend, Act", "SLAs by tier and reporting overdue items", "Documented risk acceptance by the business owner, with expiry"),
    C("exam", "Prioritization PBQs reward this order: known exploitation, then likelihood and exposure, then severity, then asset value as a tiebreaker and multiplier.", "A consistent method answers ranking questions reliably.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Tier by exploitation, likelihood, exposure, severity and value", "SSVC turns inputs into decisions", "Set SLAs per tier and report compliance", "Document decisions; risk owners accept residual risk, with expiry dates")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which SSVC outcome calls for the fastest action with leadership involvement?", ["Act", "Attend", "Track*", "Track"], 0, "Act is the highest-urgency outcome."),
       AQ("Which input MOST strongly moves a finding into the top tier?", ["Listing in CISA's KEV catalog", "A CVSS base score above 9.0", "A public proof-of-concept", "An EPSS score of 0.15"], 0, "KEV shows confirmed exploitation. High CVSS, a PoC or a moderate EPSS raise priority but don't show attacks are actually happening."),
       AQ("What should a risk acceptance record include?", ["Reason, controls and an expiry date", "The CVSS score and owner's sign-off", "The scan evidence and the CVE list", "The ticket number and a patch target"], 0, "Acceptances need justification, mitigation and review."),
       AQ("A finding's EPSS jumps to the 99th percentile. What should happen?", ["Recompute its priority tier", "Wait for next quarter's review", "Lower its CVSS score instead", "Close it as no longer relevant"], 0, "Priority should follow new likelihood data."),
       AQ("Why tier findings instead of treating every high-severity item as urgent?", ["It focuses effort where risk is highest", "It reduces how often scans must be run", "It lets low tiers skip patching entirely", "It makes each CVSS score more accurate"], 0, "Tiering turns an impossible list into an achievable plan."))],
    "80% passes.")]}

LESSONS = [L2, L3, L4, L5, L6]
