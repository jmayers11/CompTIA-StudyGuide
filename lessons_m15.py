from lib import *

OBJ = "CompTIA CySA+ CS0-004 exam objectives, objective 3.2"
NIST = "NIST SP 800-61 Rev. 2, Computer Security Incident Handling Guide (and Rev. 3, 2025, aligned to CSF 2.0)"

L1 = {"id": "m15-l1", "module": "m15", "n": 1, "obj": ["3.2"], "subs": ["IR: preparation"],
 "title": "Preparation", "minutes": 35,
 "sources": [OBJ, NIST, "CISA Incident Response Playbooks"],
 "slides": [
  S("intro", "Introduction", "The incident starts long before the alert", [
    P("At 03:00 ransomware hits. The team needs the CEO's mobile number, the insurer's hotline, admin credentials for the backup console and a clean laptop. In a prepared organization those are in a binder and a vault. In an unprepared one, people are searching email that the ransomware just encrypted."),
    C("must", "Preparation is everything done before an incident so that response is fast and correct: plans, people, tools, access, logging and practice.", "Most response failures trace back to missing preparation.")],
    "Ask the learner what they would need in the first hour of a ransomware incident."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("List what IR preparation includes", "Describe an incident response team and its contacts", "Describe the IR toolkit (jump kit)", "Explain why logging and baselines are preparation")],
    "Objective 3.2 lists preparation as the first IR phase."),
  S("phases", "Visual diagram", "The IR lifecycle", [
    DIAG(SVG("Incident response lifecycle", 640, 200, [
      ("prep", 10, 60, 110, 75, "Preparation", "Before", True),
      ("det", 135, 60, 110, 75, "Detection", "Notice it"),
      ("ana", 260, 60, 110, 75, "Analysis", "Scope it"),
      ("con", 385, 60, 110, 75, "Containment", "Stop spread"),
      ("rec", 510, 60, 120, 75, "Eradicate, recover", "Then review")],
      "M120 97 L135 97 M245 97 L260 97 M370 97 L385 97 M495 97 L510 97"), {
      "prep": "Plans, team, tools, logging, training and exercises, all in place before anything happens.",
      "det": "Noticing that something may be wrong: alerts, user reports, outside notifications.",
      "ana": "Confirming what happened, how far it spread and how severe it is.",
      "con": "Limiting the damage and stopping spread while preserving evidence.",
      "rec": "Removing the attacker's footholds, restoring operations, then learning lessons. The cycle feeds back into preparation."}),
    C("remember", "CS0-004 lists: preparation, detection, analysis, containment, eradication, recovery and post-incident activity. NIST SP 800-61 Rev. 2 groups them into four phases.", "Know both the CompTIA list and the NIST grouping.")],
    "Tap each phase."),
  S("items", "Technical explanation", "What preparation includes", [
    T(["Area", "Examples"],
      ["Plan and authority", "IR plan approved by leadership; who can declare an incident and authorize shutdowns"],
      ["Team and contacts", "CSIRT members, backups, legal, PR, HR, executives, insurer, IR retainer firm, law enforcement contacts"],
      ["Playbooks", "Ransomware, phishing, account compromise, data breach, insider"],
      ["Tools (jump kit)", "Forensic laptop, write blockers, external drives, imaging and memory capture tools, cables, chain of custody forms"],
      ["Access", "Break-glass admin accounts, EDR and backup console access, vault copies of key credentials"],
      ["Visibility", "Logging, retention, time sync, baselines of normal activity"],
      ["Communication", "Out-of-band channels in case email or chat is compromised"],
      ["Practice", "Tabletop exercises and simulations (Module 16)"]),
    C("tip", "Keep a printed or offline copy of key contacts and the IR plan. Ransomware can make online copies unavailable.", "Plans stored only on the encrypted network don't help.")],
    "Ask which item the learner's organization lacks."),
  S("demo", "Instructor demonstration", "Watch: a preparation review", [
    DEMO(("Plan", "IR plan exists but was last updated 3 years ago; two named contacts have left the company."),
         ("Access", "Only one person can log in to the backup console, and their MFA device is their personal phone."),
         ("Logging", "Domain controller logs are kept for 7 days; investigations often need 30 or more."),
         ("Fix", "Update contacts, add a second backup administrator with a vaulted break-glass account, raise log retention, and schedule a tabletop."),
         ("Measure", "Track preparation items like any other control, with owners and review dates.")),
    C("real", "Single points of failure in people and access are among the most common preparation gaps.", "Incidents happen when key people are away.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: preparation", [
    CHK("c1", "Which activity belongs to the preparation phase?",
        ["Setting up out-of-band communication channels", "Isolating a host with confirmed ransomware", "Restoring a file server from backups", "Holding a lessons-learned meeting"], 0,
        ["Correct. Arranging channels in advance is preparation.", "Isolation is containment.", "Restoration is recovery.", "Lessons learned is post-incident."],
        "Before anything happens.",
        [("Why is log retention part of IR preparation?",
          ["Investigations need history from before detection", "Logs must be deleted before an incident is declared", "Retention determines which tools the CSIRT can buy", "Longer retention prevents attackers from getting in"], 0,
          ["Correct. Attackers are often present long before detection.", "Deleting logs would destroy evidence.", "Tool purchases aren't set by retention.", "Retention aids investigation, not prevention."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Preparation traps", [
    C("mistake", "'Having a plan is enough.' Plans need current contacts, tested access and practice.", "An unexercised plan often fails."),
    C("mistake", "'Our email will be available during the incident.' It may be compromised or encrypted.", "Arrange out-of-band channels."),
    C("mistake", "'Preparation is security's job alone.' Legal, PR, HR and leadership have roles.", "Include them before you need them.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Preparation: plan, authority, team, contacts, playbooks, tools, access, logging, communication, practice", "Jump kit contents", "Out-of-band communications", "Preparation feeds from lessons learned"),
    C("exam", "If a question asks what would have MOST improved a chaotic response, the answer is often a preparation item such as an IR plan, defined roles or a tested playbook.", "Preparation questions often look like hindsight.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Prepare plans, people, tools, access and logging in advance", "Keep offline copies of contacts and plans", "Avoid single points of failure in people and access", "Practise before you need it")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which item belongs in an IR jump kit?", ["A write blocker", "The SIEM licence key", "The CISO's job description", "The latest phishing report"], 0, "Write blockers preserve evidence during imaging."),
       AQ("Why arrange out-of-band communications in advance?", ["Normal channels may be compromised", "Regulators require a separate phone", "It speeds up backup restoration", "It replaces the need for a plan"], 0, "Attackers may be reading email or chat."),
       AQ("Who should approve the IR plan?", ["Senior leadership", "Any SOC analyst", "The IR retainer firm", "The cyber insurer"], 0, "Leadership gives the plan its authority."),
       AQ("Which preparation gap is MOST likely to slow recovery from ransomware?", ["Only one person can access the backups", "Phishing training only happens once a year", "The IR plan lists the CISO's office phone", "EDR alerts go to a shared mailbox at night"], 0, "Single points of failure block recovery."),
       AQ("Which phase comes first in the IR lifecycle?", ["Preparation", "Detection", "Containment", "Analysis"], 0, "Preparation happens before any incident."))],
    "80% passes.")]}

L2 = {"id": "m15-l2", "module": "m15", "n": 2, "obj": ["3.2"], "subs": ["IR: detection", "IR: analysis"],
 "title": "Detection and analysis", "minutes": 40,
 "sources": [OBJ, NIST],
 "slides": [
  S("intro", "Introduction", "Is it real, and how big is it?", [
    P("A user reports that her files have strange extensions. EDR shows one encrypted folder on her laptop. Is this one machine or the whole company? The answer decides whether you isolate one laptop or wake the executive team."),
    C("must", "Detection notices something may be wrong; analysis confirms it, works out what happened and how far it spread, and rates its severity.", "Accurate scoping drives every later decision.")],
    "Ask what the learner would check first."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Name sources of detection", "Distinguish precursors from indicators", "Scope an incident", "Classify impact to set severity")],
    "Objective 3.2 lists detection and analysis."),
  S("sources", "Conceptual explanation", "Where detection comes from", [
    T(["Source", "Example"],
      ["Security tools", "SIEM, EDR, IDS, DLP, email security alerts"],
      ["People", "A user reports a phishing email or odd behaviour"],
      ["Third parties", "A partner, customer, researcher or law enforcement notifies you"],
      ["Threat intelligence", "A new advisory leads to a retrospective hunt that finds activity"],
      ["Operations", "Outages, slow systems or failed backups that turn out to be malicious"]),
    T(["NIST term", "Meaning"], ["Precursor", "A sign an incident may happen in future, such as a vulnerability announcement or threats posted online"], ["Indicator", "A sign an incident may have happened or is happening now, such as an alert or unusual log entry"]),
    C("compare", "Precursors warn of what might come; indicators show what's happening or has happened.", "Precursors give time to prepare; indicators start the response.")],
    "Point out how often third parties detect breaches first."),
  S("scope", "Visual diagram", "Analysis: scoping", [
    DIAG(SVG("Scoping questions", 640, 200, [
      ("what", 10, 50, 145, 85, "What happened?", "Technique, malware"),
      ("where", 170, 50, 145, 85, "Where else?", "Hosts, accounts", True),
      ("when", 330, 50, 145, 85, "Since when?", "First activity"),
      ("impact", 490, 50, 140, 85, "What impact?", "Data, operations")]), {
      "what": "Identify the activity: malware family, technique, entry point. Map to ATT&CK.",
      "where": "Search every system for the same indicators and behaviours: hashes, domains, accounts, tools. Scoping is usually the biggest analysis task.",
      "when": "Find the earliest evidence (often well before detection) to define the investigation window and log searches.",
      "impact": "What data was accessed or taken, which services were affected, and whether the attacker still has access."}),
    T(["Impact category (NIST)", "Question"], ["Functional", "How badly are business functions affected?"], ["Information", "Was data's confidentiality, integrity or availability affected?"], ["Recoverability", "How much time and effort will recovery take, and is it possible?"]),
    C("tip", "Scope before you evict. Removing one foothold while missing others alerts the attacker without removing them.", "Incomplete scoping leads to reinfection.")],
    "Tap each question."),
  S("demo", "Instructor demonstration", "Watch: from report to scope", [
    DEMO(("Report", "User's files renamed with a '.lockd' extension."),
         ("Validate", "EDR confirms a ransomware binary ran from her Temp folder 30 minutes ago."),
         ("Search", "The hash and the binary's command line appear on 4 more hosts; all share a mapped drive to FS-02."),
         ("Timeline", "The earliest related activity: a phishing email opened 3 days ago, then a remote access tool installed."),
         ("Impact", "FS-02 shares partly encrypted; no evidence of exfiltration yet; attacker still has remote access. Severity: high, incident declared.")),
    C("exam", "Analysis is complete enough to act when you know the scope well enough to contain it. You'll keep analyzing during containment.", "Phases overlap in real incidents.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: detection and analysis", [
    CHK("c1", "A vendor publishes a vulnerability in software your company runs, with no sign of exploitation yet. In NIST terms, this is a:",
        ["Precursor", "Indicator", "Incident", "False positive"], 0,
        ["Correct. It suggests a possible future incident.", "Indicators show something may be happening now.", "Nothing has happened yet.", "It's a real vulnerability, not a false alert."],
        "Future or present?",
        [("Ransomware is confirmed on one laptop. What is the MOST important analysis question next?",
          ["Which other systems show the same indicators?", "Which ransomware group wrote the ransom note?", "How much ransom is the attacker demanding?", "Which antivirus vendor detected it first?"], 0,
          ["Correct. Scope decides how wide containment must be.", "Attribution can wait.", "The demand doesn't change containment.", "The vendor doesn't affect scope."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Analysis traps", [
    C("mistake", "'The first host found is patient zero.' It's often just the first one noticed.", "Search for earlier activity."),
    C("mistake", "'Analysis ends before containment.' Analysis continues throughout.", "Phases overlap."),
    C("mistake", "'Severity equals the number of infected hosts.' One compromised domain controller can outweigh 50 laptops.", "Rate by impact, not count.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Detection sources: tools, people, third parties, intelligence, operations", "Precursors vs indicators", "Scoping: what, where, since when, impact", "Impact categories: functional, information, recoverability"),
    C("exam", "Questions about what to do right after confirming an incident often expect scoping (searching for the same indicators elsewhere) before broad eradication.", "Scope, then act.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Detection comes from tools, people, partners and intel", "Precursors warn; indicators show activity", "Scope before evicting", "Rate severity by functional, information and recoverability impact")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which is an indicator rather than a precursor?", ["An EDR alert for credential dumping", "A hacker forum post threatening you", "A vendor advisory for your VPN", "A new exploit kit being advertised"], 0, "It shows activity happening now."),
       AQ("What is the main goal of scoping?", ["Find every affected system and account", "Name the attacker for the press release", "Calculate the incident's CVSS score", "Decide which backup software to use"], 0, "Scope defines containment and eradication."),
       AQ("Which NIST impact category asks how hard recovery will be?", ["Recoverability", "Functional", "Information", "Operational"], 0, "Recoverability covers time and possibility of recovery."),
       AQ("Why look for the earliest evidence of activity?", ["It defines the investigation window", "It identifies the initial access broker", "It sets the incident's severity rating", "It proves the first alert was correct"], 0, "Dwell time determines what to search."),
       AQ("A partner calls to say your mail server is sending them malware. What is this?", ["Detection by a third party", "A precursor from intelligence", "A post-incident review", "Containment by the partner"], 0, "External notification is a detection source."))],
    "80% passes.")]}

L3 = {"id": "m15-l3", "module": "m15", "n": 3, "obj": ["3.2"], "subs": ["IR: containment"],
 "title": "Containment strategies", "minutes": 40,
 "sources": [OBJ, NIST, "CISA #StopRansomware Guide"],
 "slides": [
  S("intro", "Introduction", "Stop the bleeding without losing the evidence", [
    P("Ransomware is spreading through file shares. Pulling the power on every server would stop it, and destroy the memory evidence and maybe the business for a week. Isolating the infected hosts, blocking the shares and disabling the compromised account stops it with far less harm."),
    C("must", "Containment limits damage and spread. Choose the strategy by weighing damage potential, evidence needs, service availability, time and effort.", "Fast but careless containment can cause as much harm as the attack.")],
    "Ask the learner to list three containment options for spreading ransomware."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Distinguish short-term and long-term containment", "Choose containment actions for common incidents", "Weigh evidence, availability and attacker awareness", "Explain segmentation and isolation as containment")],
    "Objective 3.2 lists containment."),
  S("types", "Visual diagram", "Short-term and long-term", [
    DIAG(SVG("Containment stages", 640, 180, [
      ("short", 10, 40, 300, 100, "Short-term containment", "Stop it now", True),
      ("long", 330, 40, 300, 100, "Long-term containment", "Hold safely while fixing")]), {
      "short": "Immediate actions to stop spread: EDR isolation, disabling accounts, blocking domains and IPs, pulling a network cable, shutting a firewall rule. Capture volatile evidence first when it's safe to.",
      "long": "Temporary measures that keep business running while eradication is prepared: moving systems to a quarantine VLAN, extra monitoring, temporary access restrictions, standing up clean replacement systems."})],
    "Tap each stage."),
  S("actions", "Technical explanation", "Containment actions", [
    T(["Situation", "Containment options"],
      ["Compromised endpoint", "EDR network isolation; block its hash organization-wide"],
      ["Compromised account", "Disable or reset; revoke sessions and tokens; remove MFA methods and rules the attacker added"],
      ["Malicious domain or IP", "Block at DNS, proxy and firewall; sinkhole internal DNS"],
      ["Spreading ransomware", "Isolate infected hosts; disable SMB between segments; take file shares offline; protect backups"],
      ["Compromised server needed by the business", "Restrict access tightly, monitor heavily, prepare a clean replacement"],
      ["Data exfiltration in progress", "Block the destination; isolate the source; preserve flow logs"]),
    C("compare", "Immediate containment vs monitoring: sometimes teams watch an attacker briefly to learn their scope, but only with leadership approval and when the risk of further damage is low.", "Delaying containment is a deliberate, risky decision.")],
    "Ask when watching an attacker might be justified."),
  S("factors", "Technical explanation", "Choosing a strategy", [
    T(["Factor (NIST)", "Question"],
      ["Potential damage and theft", "How much harm will happen if we wait?"],
      ["Evidence preservation", "Will this action destroy evidence we need?"],
      ["Service availability", "What business impact does containment cause?"],
      ["Time and resources", "How quickly and with what effort can it be done?"],
      ["Effectiveness", "Will it fully contain, or partially?"],
      ["Duration", "Is this a temporary workaround or a lasting solution?"]),
    C("warn", "Avoid tipping off a capable attacker by containing one host at a time. Where possible, contain all known footholds together.", "Piecemeal action gives attackers time to adapt.")],
    "Point out the link to scoping (Lesson 2)."),
  S("demo", "Instructor demonstration", "Watch: containing ransomware", [
    DEMO(("Scope known", "5 workstations and FS-02 affected; attacker uses a remote access tool and the account svc_backup."),
         ("Short-term", "EDR-isolate the 5 workstations; take FS-02's shares offline; disable svc_backup and revoke its sessions; block the RAT's domains."),
         ("Protect", "Confirm backups are offline or immutable and the backup console's credentials weren't used."),
         ("Preserve", "Memory captured from FS-02 before taking shares offline; EDR telemetry retained."),
         ("Long-term", "Quarantine VLAN for affected systems; clean replacement file server prepared for recovery.")),
    C("tip", "Protect backups early in a ransomware incident; attackers often try to delete or encrypt them.", "Backups are recovery's lifeline.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: containment", [
    CHK("c1", "A laptop is confirmed infected and beaconing. What is the BEST first containment action?",
        ["Isolate it with EDR, keeping it powered on", "Power it off immediately to stop the beacon", "Reimage it right away to remove the malware", "Wait and watch it for a week to learn more"], 0,
        ["Correct. Isolation stops communication and preserves evidence.", "Powering off loses volatile evidence.", "Reimaging is eradication and destroys evidence.", "Waiting a week risks much more damage."],
        "Stop it without destroying evidence.",
        [("Which action contains a compromised cloud account MOST completely?",
          ["Disable it and revoke sessions and tokens", "Reset its password and leave sessions open", "Lower its permissions to read-only access", "Email the user to warn them about phishing"], 0,
          ["Correct. Existing tokens can keep attackers in after a reset.", "Open sessions let the attacker continue.", "Read-only still exposes data.", "A warning doesn't contain anything."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Containment traps", [
    C("mistake", "'Unplug everything.' Mass shutdowns destroy evidence and can cause more business harm than the attack.", "Contain precisely."),
    C("mistake", "'Containment is eradication.' Isolated malware is still present.", "Eradication is a separate step."),
    C("mistake", "'Contain the first host and keep investigating.' Attackers may react before you finish.", "Coordinate containment of known footholds.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Short-term vs long-term containment", "Isolation, account disablement and token revocation, blocking, segmentation", "NIST factors: damage, evidence, availability, time, effectiveness, duration", "Protect backups; coordinate containment"),
    C("exam", "Isolation (not shutdown or reimage) is usually the BEST first containment step for an infected endpoint.", "It balances stopping harm with preserving evidence.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Short-term stops spread; long-term holds safely", "Choose actions by damage, evidence and availability", "Contain known footholds together", "Protect backups early")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which is a long-term containment measure?", ["Moving systems to a quarantine VLAN", "Pulling the host's network cable now", "Blocking the C2 domain at the resolver", "Isolating the host through the EDR"], 0, "Quarantine VLANs hold systems safely while fixes are prepared."),
       AQ("Why capture memory before containment actions when possible?", ["Some actions destroy volatile evidence", "Memory capture also blocks the attacker", "It shows which backups are still clean", "EDR can't isolate hosts until it's done"], 0, "Reboots and some actions lose memory contents."),
       AQ("What is a risk of containing one compromised host at a time?", ["The attacker may notice and adapt", "Containment becomes too expensive", "It always destroys backups", "It violates the NIST framework"], 0, "Piecemeal action can tip off the attacker."),
       AQ("Which factor asks how much harm will occur if action is delayed?", ["Potential damage", "Effectiveness", "Time required", "Resources needed"], 0, "Damage potential weighs the cost of waiting."),
       AQ("Data is being exfiltrated to an external IP. What should be blocked FIRST?", ["The destination IP or domain", "All internal file shares", "Every user's internet access", "The company's email service"], 0, "Blocking the destination stops the transfer with least disruption."))],
    "80% passes.")]}

L4 = {"id": "m15-l4", "module": "m15", "n": 4, "obj": ["3.2"], "subs": ["IR: eradication"],
 "title": "Eradication", "minutes": 35,
 "sources": [OBJ, NIST, "Microsoft guidance: resetting the krbtgt account password", "CISA advisories on eviction from compromised networks"],
 "slides": [
  S("intro", "Introduction", "Get them all out at once", [
    P("A team deletes the malware from five laptops and declares victory. Two days later the attacker is back, using a second backdoor on a web server and a domain admin account they created. Eradication failed because it only removed what the team had already seen."),
    C("must", "Eradication removes every attacker foothold: malware, persistence, accounts, stolen credentials and the vulnerability they used to get in.", "Partial eradication leads to reinfection.")],
    "Ask the learner what footholds an attacker might leave."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("List the footholds eradication must remove", "Choose between cleaning and rebuilding", "Plan credential resets, including krbtgt", "Coordinate eviction")],
    "Objective 3.2 lists eradication."),
  S("footholds", "Visual diagram", "What must be removed", [
    DIAG(SVG("Eradication targets", 640, 200, [
      ("mal", 10, 40, 145, 75, "Malware", "Binaries, scripts"),
      ("pers", 170, 40, 145, 75, "Persistence", "Tasks, services, keys"),
      ("acct", 330, 40, 145, 75, "Accounts", "New or altered", True),
      ("cred", 490, 40, 140, 75, "Credentials", "Stolen secrets"),
      ("vuln", 250, 125, 145, 70, "Entry point", "The vulnerability")]), {
      "mal": "All copies of malware and attacker tools found during scoping, on every affected host.",
      "pers": "Scheduled tasks, services, Run keys, WMI subscriptions, cron jobs, web shells, SSH keys, OAuth apps.",
      "acct": "Accounts the attacker created or modified, and group memberships they added.",
      "cred": "Any password, hash, key or token the attacker could have obtained must be reset or rotated: users, admins, service accounts, API keys.",
      "vuln": "The way in: an unpatched service, a phished password without MFA, an exposed RDP port. Fix it or the attacker returns the same way."})],
    "Tap each target."),
  S("rebuild", "Technical explanation", "Clean or rebuild?", [
    T(["Approach", "When it fits", "Risk"],
      ["Clean (remove artefacts)", "Simple, well-understood malware on low-value systems", "Hidden persistence may remain"],
      ["Rebuild from known-good image", "Servers, domain controllers, anything with admin-level compromise", "Takes time; needs good images and backups"]),
    C("tip", "When an attacker had administrative control of a system, rebuilding is usually safer than cleaning; you can't be sure you found everything.", "Admin-level compromise can hide anything.")],
    "Ask why a rootkit changes this decision."),
  S("creds", "Technical explanation", "Credential resets", [
    UL("Reset passwords for affected users, privileged accounts and service accounts; rotate API keys and certificates that were exposed",
       "Revoke sessions and refresh tokens so stolen tokens stop working",
       "After domain compromise, reset the krbtgt account password twice, with an interval allowing replication, to invalidate forged Kerberos tickets (golden tickets)",
       "Reset local admin passwords, ideally with LAPS",
       "Order matters: remove attacker access first, then reset, so the attacker can't capture new credentials"),
    C("warn", "Resetting credentials while the attacker still has a foothold can just hand them the new passwords.", "Coordinate resets with removal of access.")],
    "Point out the link to Module 4's Kerberos lesson."),
  S("demo", "Instructor demonstration", "Watch: a coordinated eviction", [
    DEMO(("Plan", "Scope lists 7 hosts, 1 web shell, 2 rogue accounts, a remote access tool and a stolen domain admin password."),
         ("Timing", "Eviction scheduled for Saturday 02:00 with all teams online; out-of-band chat used."),
         ("Execute", "At once: isolate hosts, delete the web shell, disable rogue accounts, uninstall the RAT, block its domains."),
         ("Reset", "Domain admin and service passwords reset; krbtgt reset twice over several hours; tokens revoked."),
         ("Fix entry", "Patch the web server flaw used for initial access; rebuild the 2 servers with admin-level compromise.")),
    C("real", "Coordinated eviction denies the attacker time to react and re-establish access.", "Simultaneous action is the key.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: eradication", [
    CHK("c1", "After domain admin compromise, which step helps invalidate forged Kerberos tickets?",
        ["Reset the krbtgt password twice", "Reboot every domain controller", "Delete all users' Kerberos tickets", "Reset only the domain admin password"], 0,
        ["Correct. TGTs are signed with krbtgt's key; resetting twice invalidates forged ones.", "Reboots don't change the signing key.", "Forged tickets can be recreated without changing krbtgt.", "The forged tickets don't depend on the admin's password."],
        "Which account's key signs TGTs?",
        [("A server where the attacker had admin rights for weeks needs remediation. What is the BEST approach?",
          ["Rebuild it from a known-good image", "Delete the malware files found so far", "Run a full antivirus scan and keep it", "Change its hostname and IP address"], 0,
          ["Correct. Admin-level compromise can hide persistence anywhere.", "Unknown persistence may remain.", "Antivirus can miss custom tools.", "Renaming doesn't remove anything."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Eradication traps", [
    C("mistake", "'Deleting the malware is eradication.' Persistence, accounts, credentials and the entry point remain.", "Remove every foothold."),
    C("mistake", "'Reset passwords first.' If the attacker still has access, they capture the new ones.", "Remove access, then reset."),
    C("mistake", "'Cleaning is as good as rebuilding.' Not after admin-level compromise.", "Rebuild when in doubt.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Remove malware, persistence, rogue accounts; reset credentials; fix the entry point", "Clean vs rebuild decisions", "krbtgt reset twice after domain compromise", "Coordinated, simultaneous eviction"),
    C("exam", "If reinfection followed an incident, the likely cause is incomplete scoping or eradication (a missed foothold or unfixed entry point).", "Root-cause questions often point here.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Eradicate every foothold, not just the malware", "Rebuild systems with admin-level compromise", "Reset credentials after removing access; krbtgt twice", "Fix the entry point")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which is NOT an eradication task?", ["Restoring user files from backup", "Removing a scheduled task backdoor", "Disabling an attacker-created account", "Patching the exploited vulnerability"], 0, "Restoring data is recovery."),
       AQ("Why must the initial entry point be fixed during eradication?", ["The attacker could return the same way", "It's required to file an insurance claim", "It shortens the lessons-learned meeting", "It removes the need to reset credentials"], 0, "An open door invites reinfection."),
       AQ("When should credentials be reset relative to removing attacker access?", ["After or at the same time", "Days before access removal", "Only after recovery ends", "Before scoping is finished"], 0, "Resetting while the attacker has access can leak new credentials."),
       AQ("What does revoking refresh tokens achieve?", ["Stolen tokens stop granting access", "Users must re-enroll their MFA device", "Passwords are reset for affected users", "Kerberos golden tickets are invalidated"], 0, "Tokens can outlive password changes. Revocation doesn't force MFA re-enrollment or password resets, and golden tickets need the krbtgt reset."),
       AQ("Why coordinate eviction at a single time?", ["So the attacker can't react between steps", "So fewer staff need to be called in at night", "So the eviction happens outside work hours", "So each team can confirm the previous step"], 0, "Simultaneous action denies time to adapt."))],
    "80% passes.")]}

L5 = {"id": "m15-l5", "module": "m15", "n": 5, "obj": ["3.2"], "subs": ["IR: recovery"],
 "title": "Recovery", "minutes": 35,
 "sources": [OBJ, NIST, "NIST SP 800-184, Guide for Cybersecurity Event Recovery", "CISA #StopRansomware Guide (backup and recovery)"],
 "slides": [
  S("intro", "Introduction", "Back to business, safely", [
    P("The attacker is out. Now the business wants everything back by Monday. Restoring from the most recent backup would be fastest, but that backup was taken after the attacker planted a web shell. Recovery has to be fast and clean."),
    C("must", "Recovery restores systems and data to normal operation from known-clean sources, verifies them, and watches closely for signs the attacker is returning.", "Restoring a compromised backup reinfects the environment.")],
    "Ask the learner how they'd know a backup is clean."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Choose clean restore points", "Plan phased recovery by business priority", "Verify restored systems", "Explain RTO and RPO")],
    "Objective 3.2 lists recovery."),
  S("rto", "Conceptual explanation", "RTO and RPO", [
    T(["Term", "Meaning", "Example"],
      ["RTO (recovery time objective)", "Maximum acceptable time to restore a service", "Payments back within 4 hours"],
      ["RPO (recovery point objective)", "Maximum acceptable data loss, measured in time", "No more than 1 hour of transactions lost"],
      ["MTD (maximum tolerable downtime)", "The point after which the business suffers unacceptable harm", "48 hours for online sales"]),
    C("remember", "RTO is about time to restore; RPO is about how much data you can afford to lose.", "These two are often confused in exam questions.")],
    "Ask the learner for their email system's RTO and RPO."),
  S("steps", "Visual diagram", "Recovery steps", [
    DIAG(SVG("Recovery steps", 640, 200, [
      ("clean", 10, 60, 110, 75, "Clean source", "Verified backup"),
      ("order", 135, 60, 110, 75, "Prioritize", "By business need"),
      ("restore", 260, 60, 110, 75, "Restore", "Rebuild, harden"),
      ("verify", 385, 60, 110, 75, "Verify", "Scan, test", True),
      ("watch", 510, 60, 120, 75, "Monitor", "Heightened")],
      "M120 97 L135 97 M245 97 L260 97 M370 97 L385 97 M495 97 L510 97"), {
      "clean": "Choose a restore point from before the attacker's earliest activity (from the timeline), or restore data onto freshly built systems and scan it. Check backups weren't tampered with.",
      "order": "Restore in dependency and business-priority order: identity and network services first, then critical business applications, then the rest.",
      "restore": "Rebuild from known-good images, apply all patches and hardening before reconnecting, and restore data.",
      "verify": "Scan for vulnerabilities and indicators of compromise, test functions with business owners, and confirm monitoring agents are running.",
      "watch": "Increase monitoring of restored systems and attacker indicators for weeks; attackers often try to return."})],
    "Tap each step."),
  S("demo", "Instructor demonstration", "Watch: restoring a file server", [
    DEMO(("Timeline", "Attacker's earliest activity on FS-02 was 12 days ago."),
         ("Restore point", "Use the 14-day-old immutable backup for system state; newer data restored onto the new server after malware scanning."),
         ("Rebuild", "New server built from the gold image, patched, hardened, EDR installed before joining the network."),
         ("Verify", "Credentialed scan clean; indicator search clean; department heads confirm files open correctly."),
         ("Monitor", "Heightened alerting on FS-02 and the attacker's known indicators for 30 days.")),
    C("tip", "Recovery often trades off RPO against safety: an older, cleaner restore point loses more data but avoids reinfection. Make that decision with the business owner.", "It's a business decision informed by security.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: recovery", [
    CHK("c1", "The newest backup was taken after the attacker planted a web shell. What is the BEST recovery approach?",
        ["Use an earlier clean backup, or rebuild and scan data", "Restore the newest backup to minimize lost data", "Restore the newest backup, then delete the web shell", "Restore the newest backup into a quarantine VLAN"], 0,
        ["Correct. Avoid reintroducing the attacker's foothold.", "That restores the web shell too.", "Other persistence from the same period may be missed.", "Quarantine contains it, but the backup is still compromised and would need cleaning anyway."],
        "Clean before fast.",
        [("A business says it can lose at most 1 hour of transactions. Which metric is this?",
          ["RPO", "RTO", "MTD", "MTTR"], 0,
          ["Correct. RPO measures acceptable data loss.", "RTO measures acceptable restore time.", "MTD is the maximum tolerable downtime.", "MTTR is mean time to repair or respond."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Recovery traps", [
    C("mistake", "'Restore the latest backup.' It may contain the attacker's footholds.", "Use the timeline to choose a clean point."),
    C("mistake", "'Recovered means done.' Attackers often return to restored systems.", "Monitor closely afterwards."),
    C("mistake", "'Reconnect, then patch.' Unpatched systems can be reinfected immediately.", "Harden before reconnecting.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("RTO (time) vs RPO (data loss) vs MTD", "Clean restore points chosen from the incident timeline", "Restore in priority order; harden before reconnecting", "Verify and monitor after recovery"),
    C("exam", "If a question asks what to do before returning a restored system to production, the answer is usually to verify it (scan, test) and ensure monitoring is in place.", "Verification closes recovery.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Restore from clean sources chosen using the timeline", "Prioritize by business need and dependencies", "Patch and harden before reconnecting", "Verify and monitor closely afterwards")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("What does RTO measure?", ["Time allowed to restore a service", "Data that can be lost in an outage", "Time to detect an attacker", "Cost of the recovery effort"], 0, "RTO is about restoration time."),
       AQ("Which services should usually be restored FIRST?", ["Identity and core network services", "The customer-facing web storefront", "The finance team's file shares", "Executives' email and calendars"], 0, "Other systems depend on them; storefronts, file shares and email all need identity and network services working first."),
       AQ("How should a clean restore point be chosen?", ["From before the attacker's earliest activity", "The most recent backup that passed AV scans", "From just before ransomware began encrypting", "The backup the business owner chooses"], 0, "The timeline shows when compromise began."),
       AQ("What should happen before reconnecting a rebuilt server?", ["Patch, harden and install monitoring", "Restore its users' files from backup", "Run a full antivirus scan of the data", "Get the business owner's sign-off"], 0, "Reconnecting unpatched systems invites reinfection. Data restores, scans and sign-off matter too, but the system must be hardened and monitored before it's exposed."),
       AQ("Why increase monitoring after recovery?", ["Attackers often try to return", "It speeds up the restoration", "It replaces the vulnerability scan", "It confirms backups were clean"], 0, "Returning attackers are common."))],
    "80% passes.")]}

L6 = {"id": "m15-l6", "module": "m15", "n": 6, "obj": ["3.2"], "subs": ["IR: post-incident"],
 "title": "Post-incident activity", "minutes": 30,
 "sources": [OBJ, NIST, "Google SRE book: blameless postmortem culture (concept)"],
 "slides": [
  S("intro", "Introduction", "Learn it once, fix it forever", [
    P("Two companies suffer the same phishing-to-ransomware attack. One restores and moves on. The other holds a lessons-learned review, adds MFA to the VPN, writes a detection for the tool used, and fixes the slow backup restores. A year later, only one of them has the same incident again."),
    C("must", "Post-incident activity turns an incident into improvements: a lessons-learned review, a report, action items with owners, and updates to plans, playbooks and detections.", "Without it, the same weaknesses stay open.")],
    "Ask the learner when a lessons-learned meeting should happen."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Run a blameless lessons-learned review", "Produce useful action items", "Describe what to retain after an incident", "Feed improvements back into preparation")],
    "Objective 3.2 lists post-incident activity."),
  S("review", "Visual diagram", "The lessons-learned review", [
    DIAG(SVG("Lessons learned review", 640, 190, [
      ("timeline", 10, 50, 145, 85, "Timeline", "What happened when"),
      ("well", 170, 50, 145, 85, "What worked", "Keep doing"),
      ("gaps", 330, 50, 145, 85, "What didn't", "Gaps and delays", True),
      ("actions", 490, 50, 140, 85, "Actions", "Owners, dates")]), {
      "timeline": "Build an agreed timeline from first attacker activity to closure, including detection and decision times.",
      "well": "Note what helped: a detection that fired, a playbook that worked, a quick decision.",
      "gaps": "Identify what slowed or failed: missing logs, unclear authority, slow restores, alerts ignored. Focus on processes and systems, not blaming people.",
      "actions": "Concrete improvements with owners and due dates, tracked to completion."}),
    C("tip", "Hold the review soon after the incident closes, often within about two weeks, while details are fresh.", "Memories and records fade quickly.")],
    "Tap each part."),
  S("outputs", "Technical explanation", "Outputs and retention", [
    T(["Output", "Purpose"],
      ["Incident report", "Facts, timeline, impact, root cause, actions; executive summary for leadership (Module 19)"],
      ["Action items", "Control, process and training changes with owners"],
      ["Updated playbooks and plans", "Reflect what actually worked"],
      ["New detections", "Cover techniques that weren't detected"],
      ["Metrics", "Time to detect, contain and recover; dwell time"],
      ["Evidence retention", "Keep evidence per policy, legal hold and regulatory requirements"]),
    C("compare", "Blameless reviews look for system and process causes; blame-focused reviews make people hide mistakes, so lessons are lost.", "Psychological safety produces honest reviews.")],
    "Point out that root cause analysis is covered in Module 17."),
  S("demo", "Instructor demonstration", "Watch: turning gaps into actions", [
    DEMO(("Gap 1", "VPN lacked MFA (entry point). Action: enforce MFA on VPN; owner: IAM lead; due in 30 days."),
         ("Gap 2", "No alert on remote access tool installs. Action: new detection and test; owner: detection engineering; due in 14 days."),
         ("Gap 3", "Backup restores took 3 days. Action: quarterly restore tests and a faster restore runbook; owner: infrastructure; due in 60 days."),
         ("Worked", "EDR isolation and out-of-band chat worked well; keep both."),
         ("Track", "Actions entered in the risk register and reviewed monthly until closed.")),
    C("real", "Action items without owners and dates are usually forgotten within weeks.", "Accountability makes lessons stick.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: post-incident", [
    CHK("c1", "Which is the BEST output of a lessons-learned review?",
        ["Action items with owners and dates", "A list of staff who made mistakes", "A detailed timeline of the attack", "Approval to buy a new EDR product"], 0,
        ["Correct. Owned, dated actions produce improvement.", "Blame discourages honest reviews.", "The timeline is an input to the review, not its main output.", "A purchase may or may not address the actual gaps."],
        "What actually drives change?",
        [("Why should lessons-learned reviews be blameless?",
          ["People share honest details when not blamed", "It keeps HR out of the review process", "It shortens the review meeting itself", "It avoids the need for a written report"], 0,
          ["Correct. Honesty reveals the real process and system gaps.", "HR involvement isn't the reason; honest information is.", "Length isn't the point.", "A report is still needed."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Post-incident traps", [
    C("mistake", "'Small incidents don't need reviews.' Small incidents reveal gaps cheaply.", "Scale the review, but do it."),
    C("mistake", "'The report is the goal.' Completed improvements are the goal.", "Track actions to closure."),
    C("mistake", "'Delete the evidence once we're done.' Legal, regulatory or insurance needs may require keeping it.", "Follow retention policy and legal hold.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Lessons-learned review: timeline, what worked, what didn't, actions", "Blameless culture", "Outputs: report, actions, updated playbooks, new detections, metrics", "Evidence retention and legal hold"),
    C("exam", "Post-incident activity feeds preparation; if asked how the IR lifecycle improves over time, the answer is the lessons-learned process.", "The lifecycle is a loop.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Review soon, blamelessly, with a shared timeline", "Turn gaps into owned, dated actions", "Update playbooks and detections", "Retain evidence as required")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("When should a lessons-learned review usually happen?", ["Soon after the incident closes", "Only at the end of the fiscal year", "Before containment begins", "Only if the incident made the news"], 0, "Details are freshest soon after."),
       AQ("Which metric is useful in a post-incident report?", ["Time to detect and contain", "Number of SIEM rules in use", "Total alerts in the quarter", "Number of analysts on shift"], 0, "Response times show where to improve."),
       AQ("What should happen to gaps found in the review?", ["Become owned, dated action items", "Be noted and discussed next year", "Be removed from the final report", "Be assigned to the IR retainer"], 0, "Ownership drives follow-through."),
       AQ("Which post-incident output improves future detection?", ["New detections for missed techniques", "A list of affected employees' names", "The final ransom negotiation notes", "A copy of the cyber insurance policy"], 0, "Detecting what was missed closes the gap."),
       AQ("Why might evidence be kept after the incident closes?", ["Legal, regulatory or insurance needs", "To train new analysts on real cases", "To rebuild systems if recovery fails", "To share it with the threat intel feed"], 0, "Retention follows legal and policy requirements. Training and intel sharing may use sanitized material, and evidence isn't used to rebuild systems."))],
    "80% passes.")]}

LESSONS = [L1, L2, L3, L4, L5, L6]
