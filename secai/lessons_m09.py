from sailib import *

SRC = ["CompTIA SecAI+ CY0-001 exam objectives (3.2)", "CISA and FBI public guidance on deepfakes and synthetic media (overview)", "NIST AI 100-4, Reducing Risks Posed by Synthetic Content (overview)"]
M = "m09"; O = ["3.2"]
NOTE = "Objective 3.2 is conceptual awareness. This module explains how AI changes attacks so you can recognise and defend against them; it doesn't teach attack techniques."

L1 = mk(M, 1, O, "Deepfakes and AI-assisted social engineering", SRC,
 head("When seeing and hearing isn't believing", ["AI can now produce convincing voices, faces and writing. Impersonation, misinformation and phishing all become cheaper and more persuasive. Defences shift from 'spot the fake' to 'verify the request'."],
      ("Expect scenarios with deepfake calls or flawless phishing and a question about the BEST control.", NOTE),
      ["Recognise deepfake impersonation, misinformation and disinformation", "Explain how AI changes phishing", "Choose process controls that resist convincing fakes"],
      ("Classic: video call from 'the CFO' requesting a transfer = out-of-band verification.", "")) + [
  S("concept", "Conceptual explanation", "What changes", [
    T(["Threat", "AI effect", "Defence"], ["Impersonation", "Realistic voice and video of executives", "Call-back on known numbers; multi-person approval"],
      ["Phishing", "Fluent, personalised messages without classic errors", "Verify requests; report suspicious pressure; MFA"], ["Misinformation", "False content spread without intent to deceive", "Source checking, trusted channels"],
      ["Disinformation", "False content spread deliberately", "Monitoring, rapid official response, provenance signals"]),
    C("must", "Training staff to 'spot the fake' is weak; training them to verify is strong.", "")], ""),
  S("technical", "Technical explanation", "Process controls", [
    UL("Out-of-band verification for payments, credential resets and data requests.", "Two-person approval for high-value transfers.", "Code words or callback procedures for executives' urgent requests.",
       "Phishing-resistant MFA so stolen passwords alone don't work.", "Content provenance and watermark checks where available, as one signal."),
    C("tip", "Urgency, secrecy and unusual payment details are red flags regardless of how real the voice sounds.", "")], ""),
  S("example", "Real-world example", "The CFO video call", [
    DEMO(("Event", "A clerk joins a video call with 'the CFO' and two 'directors' asking for an urgent transfer."), ("Red flags", "Urgency, secrecy, new beneficiary account."),
         ("Control", "Policy requires call-back to the CFO's known number and a second approver."), ("Outcome", "Call-back reaches the real CFO, who knows nothing about it. Transfer stopped.")), C("compare", "Process beat perception.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A finance clerk gets a convincing video call from 'the CEO' asking for an urgent wire transfer. Which control BEST counters this?", ["Out-of-band call-back verification for payment requests", "Training staff to judge whether video looks natural", "Blocking video-call software on finance PCs", "Lowering the approval limit for emailed requests"], 0,
        ["Correct.", "Fakes can be convincing; perception is unreliable.", "Attackers switch channels.", "Misses voice and video channels."], "Verify, don't judge.",
        [("False information spread deliberately to mislead is:", ["Disinformation", "Misinformation", "Hallucination", "Membership inference"], 0,
          ["Correct.", "Misinformation lacks deliberate intent.", "A model output error.", "A privacy attack on models."])])], ""),
 ] + tail(["'Good training lets staff detect every deepfake.' Verification is more reliable.", "'Typos reveal phishing.' AI removes them.", "'Watermarks prove content is real.' They're one signal, often absent."],
          ("Write verification steps into payment and reset procedures.", ""), ["Impersonation, phishing, mis- and disinformation.", "Verify requests out of band; two-person approval.", "Phishing-resistant MFA."],
          [("Which awareness message fits AI-written phishing BEST?", ["Verify unusual requests and watch for pressure tactics", "Only report emails that contain spelling errors", "Trust any email that uses your name and title", "Stop training because AI phishing can't be detected"], 0,
            ["Correct.", "AI removes spelling cues.", "Personalisation is easy with AI.", "Training still helps when it targets process."]),
           ("Which control limits damage if a deepfake call tricks someone into revealing a password?", ["Phishing-resistant MFA", "A longer password policy", "A larger mailbox quota", "Faster video-call software"], 0,
            ["Correct.", "Still revealed.", "Irrelevant.", "Irrelevant."]),
           ("Two-person approval for large transfers mainly protects against:", ["One person being deceived or coerced", "Payments being processed too slowly", "Mistyped amounts on routine invoices", "Banks rejecting unusual transfers"], 0,
            ["Correct.", "It slightly slows payments; speed isn't what it protects.", "It may catch typos, but its main purpose is stopping deception.", "Bank decisions are outside the approval control."]),
           ("Which is a red flag regardless of how real a caller sounds?", ["Urgency plus a request for secrecy", "A caller using a familiar, friendly greeting", "A call during normal business hours", "A request to schedule a follow-up meeting"], 0,
            ["Correct.", "Easily imitated, not a warning sign.", "Normal timing isn't a red flag on its own.", "A meeting request carries little risk by itself."]),
           ("How should content provenance or watermark checks be used?", ["As one signal alongside verification", "As complete proof content is genuine", "As a replacement for staff training", "Only for internal documents"], 0,
            ["Correct.", "Absence or presence isn't proof.", "Training is still needed.", "External content matters most."])]))

L2 = mk(M, 2, O, "AI-assisted reconnaissance and obfuscation", SRC,
 head("Attackers move faster", ["AI helps attackers gather and correlate public information, adapt lures, and change malicious code so signatures miss it. Defenders respond by reducing exposure and detecting behaviour rather than appearance."],
      ("Expect: name the AI-enabled activity, then pick a defence.", NOTE),
      ["Recognise AI-assisted reconnaissance and data correlation", "Recognise AI-assisted obfuscation", "Choose defences that reduce exposure and detect behaviour"],
      ("Classic: malware that changes structure each time but behaves the same = rely on behaviour-based detection.", "")) + [
  S("concept", "Conceptual explanation", "What AI speeds up", [
    T(["Activity", "Defensive response"], ["Reconnaissance and automated data correlation", "Reduce public exposure; monitor for impersonation and leaked data"], ["Obfuscation of code and content", "Behaviour and anomaly detection; sandboxing"],
      ["Adversarial networks generating evasive samples", "Adversarial testing of your own detectors"], ["Automated attack generation (conceptual)", "Patch quickly, harden, monitor; assume faster exploitation"]),
    C("must", "You can't out-filter infinite variations; detect what code does.", "")], ""),
  S("technical", "Technical explanation", "Reducing your footprint", [
    UL("Review what staff pages, job ads and repositories reveal about systems.", "Remove secrets and internal hostnames from public code.", "Monitor for lookalike domains and fake profiles of executives.",
       "Shorten patch windows; AI can shorten the time to weaponise flaws."),
    C("tip", "Run your own open-source intelligence review before attackers do.", "")], ""),
  S("example", "Real-world example", "Shape-shifting samples", [
    DEMO(("Evidence", "This month's malicious attachments all have different hashes and code layouts."), ("Signature result", "Blocklists catch almost none."),
         ("Behaviour result", "EDR flags the same sequence: document spawns a script, script contacts a new domain."), ("Action", "Tune behaviour rules; block script launch from office apps.")), C("compare", "Same behaviour, different appearance.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Malware samples change their code structure on every infection while behaving the same. Which approach copes BEST?", ["Behaviour-based detection, not static signatures alone", "Adding each new hash to the blocklist by hand", "Blocking all executables with valid signatures", "Relying on file name patterns only"], 0,
        ["Correct.", "Can't keep up with endless variants.", "Would break legitimate software.", "Trivially changed."], "What stays the same?",
        [("Attackers used AI to combine employee profiles, breach data and org charts to choose targets. Which activity is this?", ["Automated reconnaissance and data correlation", "Model inversion against an internal model", "Guardrail testing by the red team", "Federated learning across data sources"], 0,
          ["Correct.", "Targets a model's training data.", "An authorised internal test.", "A training approach."])])], ""),
 ] + tail(["'Signatures still catch AI-obfuscated malware.' Behaviour detection is needed.", "'Public info is harmless.' Correlated, it enables targeting.", "'AI attacks need new defences entirely.' Fundamentals still work."],
          ("Review your organisation's public footprint each quarter.", ""), ["Recon and correlation; obfuscation; adversarial generation.", "Reduce exposure; detect behaviour; patch fast.", "Test your detectors adversarially."],
          [("Which reduces what AI-assisted reconnaissance can find?", ["Removing internal details from public sources", "Increasing the size of the company website", "Publishing more staff contact details", "Turning off email filtering"], 0,
            ["Correct.", "Size isn't the issue; content is.", "Increases what attackers can correlate.", "Weakens defence against the phishing that follows."]),
           ("Why shorten patch windows as AI tools spread?", ["Attackers can weaponise flaws more quickly", "Patches become larger every month", "AI tools require the latest patches", "Shorter windows remove the need to test"], 0,
            ["Correct.", "Patch size isn't why windows matter.", "AI tools don't dictate patch levels.", "Testing still matters."]),
           ("Monitoring for lookalike domains helps against:", ["Impersonation and phishing campaigns", "Expired TLS certificates on your site", "DNS outages at your hosting provider", "Typos in internal email addresses"], 0,
            ["Correct.", "Certificate expiry is tracked by certificate monitoring.", "Outages need availability monitoring, not domain watching.", "Internal typos aren't what lookalike monitoring finds."]),
           ("Testing your own detectors with adversarially generated samples helps:", ["Find blind spots before attackers do", "Reduce the detectors' licence costs", "Remove the need for analyst review", "Speed up the detectors' daily updates"], 0,
            ["Correct.", "Testing doesn't change licensing.", "Analysts still review alerts.", "Update speed is a vendor process."]),
           ("Which detection is MOST resilient to obfuscated code?", ["Behaviour and anomaly detection", "Exact file hash matching", "Static string signatures", "File name and path blocklists"], 0,
            ["Correct.", "Every variant has a new hash.", "Obfuscation changes strings.", "Trivially changed by attackers."])], NOTE))

L3 = mk(M, 3, O, "Defending against AI-enabled attacks", SRC,
 head("Same fundamentals, faster tempo", ["AI makes attacks cheaper, faster and more convincing, but most still need the same things: a user to trust something, a credential, an unpatched flaw or an exposed service. Strong fundamentals plus AI-aware processes cover most of it."],
      ("Expect broad 'BEST defence' questions across AI-enabled threats.", NOTE),
      ["Map AI-enabled threats to existing controls", "Use AI defensively to keep pace", "Plan for AI-enabled DDoS, honeypot evasion and automated attacks at a high level"],
      ("Classic: AI-generated phishing at scale = phishing-resistant MFA + verification + reporting.", "")) + [
  S("concept", "Conceptual explanation", "Mapping threats to controls", [
    T(["AI-enabled threat", "Controls that still work"], ["Convincing phishing and deepfakes", "Verification procedures, phishing-resistant MFA, reporting culture"], ["Faster exploit development", "Asset inventory, fast patching, segmentation"],
      ["Evasive malware", "EDR behaviour rules, application control, sandboxing"], ["Automated DDoS", "Upstream DDoS protection, rate limiting, autoscaling"], ["Recon against decoys", "Vary and monitor honeypots; don't rely on them alone"]),
    C("must", "AI raises the bar on speed; it doesn't remove the value of fundamentals.", "")], ""),
  S("technical", "Technical explanation", "Using AI defensively", [
    UL("Triage and enrichment to keep up with alert volume.", "Anomaly detection for behaviour that signatures miss.", "Summaries that speed up incident communication.",
       "Keep humans accountable and validate AI outputs."),
    C("tip", "Measure whether AI tools reduce time-to-detect and time-to-respond, not just alert counts.", "")], ""),
  S("example", "Real-world example", "Quarterly review", [
    DEMO(("Review", "Which AI-enabled threats rose this quarter?"), ("Finding", "Deepfake voice attempts on the help desk."),
         ("Control", "Help desk now verifies identity through a callback to a registered number before resets."), ("Measure", "Zero successful resets via voice impersonation next quarter.")), C("compare", "A process change beat a technology race.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Help-desk staff report realistic voice calls asking for password resets. Which control is MOST effective?", ["Callback to a registered number before any reset", "Training staff to recognise synthetic voices", "Recording calls for later review only", "Allowing resets only during business hours"], 0,
        ["Correct.", "Unreliable as fakes improve.", "Doesn't stop the reset.", "Attackers call during hours too."], "Verify identity independently.",
        [("Which metric BEST shows if a defensive AI tool is helping?", ["Reduced time to detect and respond", "Total number of alerts the tool generates", "Size of the AI model the tool uses", "Number of dashboards the team creates"], 0,
          ["Correct.", "Volume alone isn't value.", "Size isn't outcome.", "Output, not outcome."])])], ""),
 ] + tail(["'AI attacks make old controls useless.' Most still work.", "'Defensive AI replaces analysts.' It supports them.", "'Honeypots catch all automated recon.' Vary them and use other signals."],
          ("Revisit verification procedures whenever a new impersonation method appears.", ""), ["Map AI threats to fundamentals.", "Use AI to keep pace, validated by people.", "Measure outcomes."],
          [("Which control BEST reduces impact of AI-generated phishing at scale?", ["Phishing-resistant MFA", "Longer password expiry periods", "Blocking all external email", "Spelling-error mail filters"], 0,
            ["Correct. Stolen passwords alone stop working.", "Expiry doesn't stop a phished password being used.", "Not practical for most organisations.", "AI-written phishing has few errors."]),
           ("AI-assisted exploit development shortens the time to attack. The BEST response is:", ["Accurate asset inventory and fast patching", "Hiding version numbers only", "Ignoring low-severity findings forever", "Waiting for vendor confirmation of exploits"], 0,
            ["Correct.", "Helps a little; not enough alone.", "Low-severity flaws can be chained or escalate.", "Exploits may appear before confirmation."]),
           ("Which helps against automated, AI-coordinated DDoS?", ["Upstream DDoS protection and rate limits", "A stricter password complexity policy", "Disabling ICMP on internal servers only", "Moving the website to a new domain name"], 0,
            ["Correct.", "Passwords don't affect traffic floods.", "Internal ICMP changes don't absorb external floods.", "Attackers can target the new name too."]),
           ("How should defensive AI outputs be treated?", ["Validated, with people accountable for actions", "Trusted automatically because the AI is faster", "Ignored, because attackers use AI as well", "Published externally for full transparency"], 0,
            ["Correct.", "Speed doesn't make output correct.", "Defensive AI still adds value when validated.", "Internal security outputs shouldn't be published."]),
           ("Why vary and monitor honeypots?", ["Automated recon may learn to recognise static decoys", "Honeypots need frequent hardware upgrades", "Static honeypots are illegal", "Varying them speeds up production"], 0,
            ["Correct.", "Hardware isn't the issue.", "Honeypots are lawful when properly run.", "Honeypots don't affect production speed."])], "Module 9 complete."))

LESSONS = [L1, L2, L3]
