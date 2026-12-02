SVG_SIGNALS = '''<svg viewBox="0 0 640 300" class="ac-svg" role="img" aria-label="Three signals feed one priority decision">
<g class="ac-part" data-part="cvss" tabindex="0"><rect x="20" y="20" width="180" height="70" rx="10"/><text x="110" y="50">CVSS</text><text x="110" y="72" class="ac-sm">How bad, if exploited?</text></g>
<g class="ac-part" data-part="epss" tabindex="0"><rect x="20" y="115" width="180" height="70" rx="10"/><text x="110" y="145">EPSS</text><text x="110" y="167" class="ac-sm">How likely, next 30 days?</text></g>
<g class="ac-part" data-part="kev" tabindex="0"><rect x="20" y="210" width="180" height="70" rx="10"/><text x="110" y="240">CISA KEV</text><text x="110" y="262" class="ac-sm">Already exploited?</text></g>
<g class="ac-part" data-part="ctx" tabindex="0"><rect x="250" y="115" width="150" height="70" rx="10"/><text x="325" y="145">Your context</text><text x="325" y="167" class="ac-sm">Exposure, asset value</text></g>
<g class="ac-part" data-part="dec" tabindex="0"><rect x="450" y="100" width="170" height="100" rx="12" class="ac-key"/><text x="535" y="140">Priority</text><text x="535" y="164" class="ac-sm">and deadline</text></g>
<path d="M200 55 L250 140 M200 150 L250 150 M200 245 L250 160 M400 150 L450 150" class="ac-line"/>
</svg>'''

SVG_FLOW = '''<svg viewBox="0 0 640 230" class="ac-svg" role="img" aria-label="Prioritization decision tree">
<g class="ac-part" data-part="q1" tabindex="0"><rect x="10" y="80" width="150" height="70" rx="10"/><text x="85" y="110">In KEV, or</text><text x="85" y="130" class="ac-sm">exploited in the wild?</text></g>
<g class="ac-part" data-part="q2" tabindex="0"><rect x="230" y="20" width="160" height="70" rx="10"/><text x="310" y="50">Reachable by</text><text x="310" y="70" class="ac-sm">an attacker?</text></g>
<g class="ac-part" data-part="q3" tabindex="0"><rect x="230" y="140" width="160" height="70" rx="10"/><text x="310" y="170">High EPSS or</text><text x="310" y="190" class="ac-sm">critical asset?</text></g>
<g class="ac-part" data-part="r1" tabindex="0"><rect x="460" y="10" width="170" height="40" rx="8" class="ac-key"/><text x="545" y="36">Fix now</text></g>
<g class="ac-part" data-part="r2" tabindex="0"><rect x="460" y="95" width="170" height="40" rx="8"/><text x="545" y="121">Next priority tier</text></g>
<g class="ac-part" data-part="r3" tabindex="0"><rect x="460" y="180" width="170" height="40" rx="8"/><text x="545" y="206">Normal SLA</text></g>
<path d="M160 105 L230 55 M160 125 L230 175 M390 45 L460 30 M390 65 L460 110 M390 165 L460 120 M390 185 L460 200" class="ac-line"/>
<text x="185" y="70" class="ac-sm">yes</text><text x="185" y="165" class="ac-sm">no</text><text x="420" y="30" class="ac-sm">yes</text><text x="420" y="95" class="ac-sm">no</text><text x="420" y="150" class="ac-sm">yes</text><text x="420" y="205" class="ac-sm">no</text>
</svg>'''

LESSON = {
 "id": "m11-l1", "module": "m11", "obj": ["2.3"],
 "subs": ["Scoring: CVSS metrics", "Scoring: EPSS", "Criteria: active exploitation / threat intel", "Criteria: exploitability", "Criteria: asset value / impact", "Context awareness: internal / external / isolated"],
 "title": "CVSS, EPSS and KEV: three signals, one decision", "minutes": 35,
 "sources": ["FIRST CVSS v3.1 and v4.0 specifications (first.org/cvss)", "FIRST EPSS model documentation (first.org/epss)", "CISA Known Exploited Vulnerabilities Catalog and BOD 22-01 (cisa.gov)", "CompTIA CySA+ CS0-004 exam objectives, objective 2.3"],
 "slides": [
  {"id": "intro", "kind": "Introduction", "title": "Monday morning: 4,200 findings, one team",
   "blocks": [
    {"t": "p", "x": "Your scanner finished overnight and reported 4,200 findings across 900 hosts. 310 are rated Critical or High. Your infrastructure team can safely patch about 40 systems this week."},
    {"t": "p", "x": "You can't fix everything, so the real skill is deciding what goes first and being able to explain why. That decision is what this lesson is about."},
    {"t": "callout", "k": "real", "x": "In most organizations the vulnerability backlog is always larger than patching capacity. Analysts who can rank findings well save their teams weeks of wasted effort.", "why": "It frames prioritization as an everyday job skill, not just an exam topic."}],
   "notes": "Start with the pain: too many findings, too little time. Ask the learner how they would choose today, before teaching any scoring system. Most people say 'fix the 10.0s first', which is the misconception this lesson corrects."},
  {"id": "objectives", "kind": "Learning objectives", "title": "By the end of this lesson you can",
   "blocks": [
    {"t": "ul", "x": ["Explain what CVSS, EPSS and the CISA KEV catalog each measure, and what they don't", "Read a CVSS v3.1 vector and say why it scored the way it did", "Combine severity, likelihood, exploitation evidence and your own context into a priority", "Defend a priority decision to an asset owner or manager", "Spot the common traps in CySA+ prioritization scenarios"]},
    {"t": "callout", "k": "exam", "x": "Objective 2.3, Given a scenario, prioritize vulnerabilities, lists CVSS, EPSS, exploitability, active exploitation, asset value and context awareness as prioritization factors.", "why": "These are the factors CS0-004 names in objective 2.3, so scenario questions are built around weighing them against each other."}],
   "notes": "Point out that the objectives are action verbs: explain, read, combine, defend. Recognition alone won't be enough for scenario questions."},
  {"id": "prereq", "kind": "Prerequisite knowledge", "title": "What you should already know from Security+",
   "blocks": [
    {"t": "ul", "x": ["A vulnerability is a weakness; a threat is something that could exploit it; risk combines likelihood and impact", "The CIA triad: confidentiality, integrity and availability", "CVE identifiers name specific public vulnerabilities, such as CVE-2021-44228", "Patching, configuration changes and compensating controls are all ways to reduce risk"]},
    {"t": "callout", "k": "remember", "x": "Risk = likelihood x impact. Keep this in mind: CVSS mostly describes impact and ease of exploitation, EPSS describes likelihood, and KEV is evidence that the likelihood has already become reality.", "why": "Every later slide maps back to this one formula."}],
   "notes": "If the learner is shaky on risk = likelihood x impact, pause here and review it. The whole lesson builds on separating those two ideas."},
  {"id": "concept", "kind": "Conceptual explanation", "title": "Three different questions",
   "blocks": [
    {"t": "p", "x": "Each signal answers a different question. Problems start when people treat one of them as the whole answer."},
    {"t": "svg", "svg": SVG_SIGNALS, "parts": {
      "cvss": "CVSS (Common Vulnerability Scoring System, maintained by FIRST) scores technical severity from 0.0 to 10.0: how easy the flaw is to exploit and how bad the impact would be. It does not tell you whether anyone is exploiting it.",
      "epss": "EPSS (Exploit Prediction Scoring System, also from FIRST) estimates the probability, from 0 to 1, that the CVE will see exploitation activity in the next 30 days. It's a data-driven forecast, updated daily.",
      "kev": "The CISA Known Exploited Vulnerabilities (KEV) catalog lists CVEs with reliable evidence of exploitation in the wild and a clear remediation action. Inclusion is a fact about the past, not a prediction.",
      "ctx": "Only you know your context: whether the asset is internet-facing, internal or isolated, what data it holds, how critical it is to the business, and which compensating controls already protect it.",
      "dec": "The decision combines all four. A useful rule: exploitation evidence first, then likelihood and reachability, then severity, all adjusted by business context."}},
    {"t": "callout", "k": "must", "x": "CVSS measures severity, not risk. EPSS measures likelihood. KEV is evidence of exploitation. Your context decides how much each one matters.", "why": "Mixing these up is the single most common reason analysts mis-prioritize."}],
   "notes": "Have the learner tap each box on the diagram. Ask them to say each question out loud: how bad, how likely, already happening, and does it matter here."},
  {"id": "technical", "kind": "Technical explanation", "title": "Inside each score",
   "blocks": [
    {"t": "table", "head": ["", "CVSS v3.1 base", "EPSS", "CISA KEV"], "rows": [
      ["Owner", "FIRST", "FIRST", "CISA"],
      ["Output", "0.0-10.0 score plus a vector string", "Probability 0-1 plus a percentile", "Yes/no listing with a due date for US federal agencies"],
      ["Answers", "How severe is the flaw?", "How likely is exploitation activity in the next 30 days?", "Has it been exploited in the wild?"],
      ["Changes over time?", "Base score rarely changes", "Yes, recalculated daily", "Entries are added as evidence appears"],
      ["Blind spot", "Ignores whether attackers care", "Doesn't know your environment", "Absence doesn't prove safety"]]},
    {"t": "p", "x": "CVSS v3.1 severity bands: None 0.0, Low 0.1-3.9, Medium 4.0-6.9, High 7.0-8.9, Critical 9.0-10.0. CVSS v4.0 (2023) adds Threat and Supplemental metric groups, but v3.1 vectors are still the most common in scanner output."},
    {"t": "callout", "k": "compare", "x": "EPSS percentile vs probability: an EPSS of 0.08 sounds low, but it can still sit in the top few percent of all CVEs. Probability tells you the chance; percentile tells you how it ranks against everything else.", "why": "Exam scenarios may give either number; reading a small decimal as 'safe' is a trap."}],
   "notes": "Emphasize that BOD 22-01 deadlines legally bind US federal civilian agencies, but most private organizations use KEV voluntarily as a strong priority signal."},
  {"id": "vector", "kind": "Visual diagram", "title": "Reading a CVSS v3.1 vector",
   "blocks": [
    {"t": "log", "lines": ["CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H   = 9.8 Critical"]},
    {"t": "table", "head": ["Metric", "Value here", "Meaning"], "rows": [
      ["AV Attack Vector", "N (Network)", "Exploitable remotely across networks; Adjacent, Local and Physical score lower"],
      ["AC Attack Complexity", "L (Low)", "No special conditions needed"],
      ["PR Privileges Required", "N (None)", "No account needed; Low or High lowers the score"],
      ["UI User Interaction", "N (None)", "No victim action needed; Required lowers the score"],
      ["S Scope", "U (Unchanged)", "Impact stays within the vulnerable component; Changed means it crosses a boundary, such as guest to host"],
      ["C / I / A", "H / H / H", "Total loss of confidentiality, integrity and availability"]]},
    {"t": "callout", "k": "pbq", "x": "Practice translating vectors both ways: from a vector to a sentence ('remote, no login, no clicks, full compromise') and from a description back to the likely metric values.", "why": "Scenario and PBQ items often describe a flaw in words and expect you to reason about its metrics."},
    {"t": "callout", "k": "mistake", "x": "Environmental metrics don't change the base score. They produce a separate environmental score for your organization.", "why": "Students often say 'we lowered the CVSS score', when what they did was calculate an environmental score."}],
   "notes": "Walk through the vector left to right. Then change one value at a time: PR:N to PR:H, AV:N to AV:L. Ask whether the score would go up or down and why."},
  {"id": "example", "kind": "Real-world example", "title": "When the lower score was the real emergency",
   "blocks": [
    {"t": "p", "x": "A realistic pattern: an organization spends a sprint patching a CVSS 9.8 flaw in an internal reporting tool reachable only from the admin VLAN. Meanwhile a CVSS 7.5 flaw in its internet-facing VPN appliance, already listed in KEV, goes unpatched, and that VPN becomes the initial access point for ransomware."},
    {"t": "p", "x": "Edge devices such as VPN gateways and firewalls have repeatedly appeared in KEV because attackers favor them: they face the internet, they're hard to monitor, and they often sit in front of everything else."},
    {"t": "callout", "k": "tip", "x": "When KEV adds an entry for a product you run, check your asset inventory the same day. Speed matters most for internet-facing systems.", "why": "Exploitation of edge devices often begins within days of public disclosure."}],
   "notes": "This is a composite scenario, not one specific breach. Make the point that severity alone pointed the team at the wrong system."},
  {"id": "demo", "kind": "Instructor demonstration", "title": "Watch: ranking four findings",
   "blocks": [
    {"t": "demo", "steps": [
      {"title": "The findings", "x": "A: CVSS 9.8, EPSS 0.02, not in KEV, isolated lab VM with no data. B: CVSS 7.5, EPSS 0.94, in KEV, internet-facing VPN. C: CVSS 8.8, EPSS 0.40, not in KEV, internal HR database reachable from the user VLAN. D: CVSS 5.3, EPSS 0.01, not in KEV, internal wiki behind SSO."},
      {"title": "Step 1: exploitation evidence", "x": "B is in KEV and faces the internet. It goes first, regardless of being 'only' 7.5."},
      {"title": "Step 2: likelihood and reachability", "x": "C has a meaningful EPSS, is reachable from user workstations, and holds sensitive data. It goes second."},
      {"title": "Step 3: severity in context", "x": "A scores 9.8, but the VM is isolated and empty. It drops to a normal or extended timeline with the isolation documented."},
      {"title": "Step 4: the rest", "x": "D is medium severity, low likelihood and protected by SSO. Normal SLA. Final order: B, C, A, D, with a short reason for each."}]},
    {"t": "callout", "k": "remember", "x": "Write the reason next to every priority. 'In KEV, internet-facing' is a decision an auditor or manager can accept; 'it felt urgent' isn't.", "why": "Documented reasoning turns a judgment call into a defensible process."}],
   "notes": "Use Next step to reveal each stage. Pause after the findings and ask the learner to rank them before revealing the steps."},
  {"id": "check1", "kind": "Knowledge checkpoint", "title": "Checkpoint: which signal answers it?",
   "blocks": [
    {"t": "check", "id": "c1", "q": "A manager asks: 'Is anyone actually attacking this flaw right now?' Which source answers that most directly?", "opts": ["The CVSS base score", "The CISA KEV catalog", "The EPSS percentile", "The CVSS environmental score"], "ans": 1,
     "why": ["CVSS measures severity, not whether attacks are happening.", "Correct. KEV lists CVEs with reliable evidence of exploitation in the wild.", "EPSS forecasts the chance of exploitation activity; it's a prediction, not evidence.", "Environmental scoring adjusts severity for your environment; it says nothing about attacker activity."],
     "hint": "One of these is a record of what has already happened; the others are calculations.",
     "variants": [
      {"q": "Your CISO asks which flaws are most likely to be exploited soon, including ones nobody has exploited yet. Which source is BEST suited?", "opts": ["The CISA KEV catalog", "The CVSS base score", "EPSS", "The vendor's severity label"], "ans": 2,
       "why": ["KEV only lists flaws already exploited, so it can't rank ones that haven't been.", "CVSS is severity, not likelihood.", "Correct. EPSS estimates the probability of exploitation activity in the next 30 days, for flaws with or without a history.", "Vendor labels describe severity in the vendor's own terms."]}]}],
   "notes": "Let the learner try first. Use the hint only if they hesitate. After a correct answer, try the variant: it flips the question from evidence to prediction."},
  {"id": "practice", "kind": "Practical application", "title": "Apply it: one finding, three numbers",
   "blocks": [
    {"t": "log", "lines": ["Plugin 1923  Apache Struts RCE  CVE-20XX-YYYY", "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H  9.8", "EPSS 0.71 (99th percentile)   KEV: listed", "Host: shop-web-02  role: public storefront  data: customer accounts"]},
    {"t": "p", "x": "Every signal points the same way: critical severity, high likelihood, confirmed exploitation and an internet-facing host with customer data. This is a fix-now finding, and if a patch can't be applied immediately you'd isolate it or put a compensating control, such as a WAF rule, in front of it while the change goes through."},
    {"t": "callout", "k": "warn", "x": "Don't run a public proof-of-concept exploit against production to 'confirm' a KEV finding. Validate with credentialed checks or the vendor's guidance instead.", "why": "Exploit code can crash services or cause the very damage you're trying to prevent."}],
   "notes": "The CVE number is a placeholder on purpose; the lesson is about the pattern, not one product."},
  {"id": "misconceptions", "kind": "Common misconceptions", "title": "Traps that catch good analysts",
   "blocks": [
    {"t": "callout", "k": "mistake", "x": "'Fix the highest CVSS first.' Severity without likelihood and context sends teams after flaws nobody can reach.", "why": "It's the default instinct, and CySA+ scenarios are written to punish it."},
    {"t": "callout", "k": "mistake", "x": "'It's not in KEV, so it's not exploited.' KEV only lists exploitation with reliable public evidence. Absence isn't proof.", "why": "Treating 'not listed' as 'safe' leaves high-EPSS or zero-day flaws unaddressed."},
    {"t": "callout", "k": "mistake", "x": "'Isolated means ignore.' Isolation lowers urgency, but the flaw stays open. Document the control and keep a remediation date.", "why": "Isolation can change later, and undocumented acceptances become permanent by accident."},
    {"t": "callout", "k": "mistake", "x": "'EPSS 0.05 is low.' Check the percentile; most CVEs have very low probabilities, so a few percent can still be near the top.", "why": "Misreading small probabilities hides genuinely risky flaws."}],
   "notes": "Ask the learner which of these they would have fallen for before this lesson. That self-assessment helps the correction stick."},
  {"id": "exam", "kind": "Important examination concepts", "title": "What objective 2.3 expects you to weigh",
   "blocks": [
    {"t": "ul", "x": ["Exploitability and weaponization: is there working exploit code?", "Active exploitation and threat intelligence, including KEV and vendor or ISAC reports", "Asset value and business impact", "Context awareness: internal, external or isolated", "Patch or remediation availability, and compensating controls when there isn't one", "True and false positives and negatives: validate before you spend the effort"]},
    {"t": "callout", "k": "exam", "x": "When a scenario gives you CVSS, exposure and exploitation details together, the question is usually testing whether you weigh exploitation and exposure above raw severity.", "why": "This reflects how objective 2.3 frames prioritization; it isn't a claim about any specific exam question."}],
   "notes": "Keep this slide short. It's a checklist to run through when reading a scenario stem."},
  {"id": "scenario", "kind": "Scenario-based exercise", "title": "Your turn: rank these four",
   "blocks": [
    {"t": "order", "id": "o1", "prompt": "Arrange the findings from FIRST to LAST to remediate.",
     "items": ["CVSS 6.5, in KEV, internet-facing SSO portal", "CVSS 8.1, EPSS 0.88, payroll database reachable from the user VLAN", "CVSS 9.8, EPSS 0.01, offline test VM with no data or network route", "CVSS 7.2 (PR:H), admin console behind VPN and phishing-resistant MFA"],
     "ans": [0, 1, 3, 2],
     "why": "The KEV-listed, internet-facing portal is first: exploitation is confirmed and it's reachable. The payroll database is next: high likelihood, sensitive data, reachable from user workstations. The admin console needs high privileges and sits behind strong controls, so it follows on a normal timeline. The 9.8 on an isolated, empty VM is last, with the isolation documented and a remediation date kept.",
     "hint": "Start with the one that has evidence of exploitation and faces the internet."}],
   "notes": "Encourage the learner to say the reason for each position before checking. Partial credit is shown per position."},
  {"id": "summary", "kind": "Lesson summary", "title": "Summary",
   "blocks": [
    {"t": "ul", "x": ["CVSS: how severe the flaw is (0-10). Base scores ignore attacker interest and your environment.", "EPSS: probability of exploitation activity in the next 30 days (0-1), with a percentile ranking.", "KEV: CISA's catalog of CVEs with evidence of exploitation in the wild.", "Context: exposure (internet-facing, internal, isolated), asset value and compensating controls.", "Order of reasoning: exploitation evidence, likelihood and reachability, severity, then business context. Write the reason down."]},
    {"t": "callout", "k": "remember", "x": "Severity is what could happen. Likelihood is whether it will. Context is whether it matters here.", "why": "A one-line version you can recall during the exam."}],
   "notes": "Have the learner download the summary for later review."},
  {"id": "assess", "kind": "Knowledge assessment", "title": "Lesson assessment",
   "blocks": [
    {"t": "assess", "items": [
     {"q": "A finding has CVSS 9.8 but sits on a lab VM with no network connection and no data. What is the BEST handling?", "opts": ["Patch it ahead of all other findings, since 9.8 outranks any context", "Lower its priority, document the isolation, and keep a remediation date", "Close it as a false positive, since production can't reach the VM", "Escalate it to the CISO as an emergency change because it's critical"], "ans": 1, "why": "Isolation lowers urgency but doesn't remove the flaw, so document it and keep a date. It isn't a false positive; the flaw is real."},
     {"q": "Which statement about EPSS is accurate?", "opts": ["It replaces CVSS base scores with a vendor-assigned severity rating", "It estimates the probability of exploitation activity in the next 30 days", "It lists vulnerabilities that CISA has confirmed are exploited in the wild", "It's calculated by each organization from its own asset values"], "ans": 1, "why": "EPSS is FIRST's daily probability estimate. KEV is the list of exploited flaws, and EPSS doesn't know your environment."},
     {"q": "Two findings: CVSS 7.5 in KEV on an internet-facing VPN, and CVSS 9.1 with EPSS 0.003 on an internal server behind a WAF. Which should be fixed FIRST?", "opts": ["The 9.1 finding, because a higher base score means higher real risk", "The VPN finding, because exploitation is confirmed and it faces the internet", "Both at the same time, because CVSS rates both as high or critical", "Neither until the next maintenance window, to avoid unplanned downtime"], "ans": 1, "why": "Confirmed exploitation plus internet exposure outweighs a higher base score with low likelihood behind controls."},
     {"q": "What does the CVSS metric PR:H indicate?", "opts": ["The attacker needs high privileges, which lowers the score", "The flaw has a high impact on the privacy of stored data", "The attacker needs physical, hands-on access to the device", "The vendor has rated the fix as a high-priority release"], "ans": 0, "why": "Privileges Required: High means the attacker already needs significant access, which lowers exploitability and the score."},
     {"q": "A scanner flags a CVE that is not in KEV and has an EPSS of 0.06, which is in the 94th percentile. What is the BEST interpretation?", "opts": ["Defer it for now, since CISA hasn't added it to the KEV catalog", "It outranks most CVEs, so weigh it with exposure and asset value", "Treat it as a likely false positive until it appears in KEV", "Rank it low, since a 6% probability is below a 10% cut-off"], "ans": 1, "why": "Not being in KEV isn't proof of safety, and a 94th-percentile EPSS is relatively high. Combine it with context."}]}],
   "notes": "80% or higher marks the lesson as passed. Missed items are explained, and the learner can retake the assessment."}
 ]
}
