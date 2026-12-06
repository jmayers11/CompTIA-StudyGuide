from lib import *

OBJ = "CompTIA CySA+ CS0-004 exam objectives, objective 1.4"

L1 = {"id": "m07-l1", "module": "m07", "n": 1, "obj": ["1.4"],
 "subs": ["Threat actors: APT", "Threat actors: insider threat", "TTPs", "Attribution"],
 "title": "Threat actors and TTPs", "minutes": 40,
 "sources": [OBJ, "MITRE ATT&CK: Groups and Enterprise matrix (attack.mitre.org)", "CISA Insider Threat Mitigation Guide", "NIST SP 800-150, Guide to Cyber Threat Information Sharing"],
 "slides": [
  S("intro", "Introduction", "Know who you're up against", [
    P("A hospital and a defence contractor both see phishing emails on the same day. For the hospital, the likely sender is a ransomware affiliate after a quick payment. For the contractor, it may be a state-sponsored group that will wait months, quietly collecting design files. The emails look similar; the threat, and the right response, differ."),
    P("Understanding threat actors and their tactics, techniques and procedures (TTPs) helps analysts predict what comes next and prioritize defences."),
    C("must", "Defenders get more value from knowing an actor's TTPs than from knowing its name. TTPs tell you what to detect.", "Names change; behaviour is harder for attackers to change.")],
    "Ask: which actor type worries your organization most, and why?"),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Compare threat actor types by motive and capability", "Describe APTs and insider threats", "Explain tactics, techniques and procedures", "Explain why attribution is hard and how much it matters to defenders")],
    "Objective 1.4 lists threat actors, TTPs and attribution."),
  S("actors", "Conceptual explanation", "Threat actor types", [
    T(["Actor", "Motive", "Typical capability"],
      ["Nation-state / APT", "Espionage, disruption, strategic advantage", "High; patient, well-funded, custom tools and zero-days"],
      ["Organized crime", "Money: ransomware, fraud, data theft for sale", "Medium to high; ransomware-as-a-service affiliates"],
      ["Hacktivist", "Political or social causes", "Low to medium; DDoS, defacement, leaks"],
      ["Insider", "Money, grievance, coercion, or accident", "Has legitimate access already"],
      ["Unskilled attacker", "Curiosity, reputation", "Low; public tools and exploits"]),
    C("compare", "APT means advanced, persistent threat: a capable actor that keeps long-term, stealthy access to a target. Persistence and stealth, not just skill, define it.", "Exam questions often use 'long dwell time' and 'stealth' as APT clues.")],
    "Ask which actor type is most likely to use ransomware."),
  S("insider", "Technical explanation", "Insider threats", [
    T(["Type", "Example", "Indicators"],
      ["Malicious", "An engineer copies source code before joining a competitor", "Unusual downloads, access outside role, activity before resignation"],
      ["Negligent", "An employee emails a customer list to a personal address to work at home", "DLP alerts, policy violations without intent to harm"],
      ["Compromised", "An employee's account is taken over by an outside attacker", "Behaviour changes that don't match the person"]),
    C("tip", "Insider investigations involve HR and legal from the start, and should follow the organization's procedure, not an analyst's improvisation.", "Privacy, employment law and evidence handling all matter.")],
    "Point out that UEBA (Module 6) is a key insider-detection tool."),
  S("ttps", "Visual diagram", "Tactics, techniques and procedures", [
    DIAG(SVG("TTP levels", 640, 200, [
      ("tac", 10, 50, 190, 90, "Tactic", "The why: goal"),
      ("tech", 225, 50, 190, 90, "Technique", "The how: method", True),
      ("proc", 440, 50, 190, 90, "Procedure", "The exact way")],
      "M200 95 L225 95 M415 95 L440 95"), {
      "tac": "The adversary's goal at a stage of the attack, such as Credential Access or Lateral Movement. ATT&CK tactics are the columns of the matrix.",
      "tech": "How the goal is achieved, such as OS Credential Dumping (T1003). Sub-techniques add detail, such as LSASS Memory (T1003.001).",
      "proc": "The specific implementation a group uses, such as running a renamed procdump against lsass with particular arguments. Procedures are the most detailed and most variable level."}),
    C("remember", "Tactic = why, technique = how, procedure = the specific way a particular actor does it.", "This distinction appears in ATT&CK questions.")],
    "Tap each level."),
  S("attribution", "Technical explanation", "Attribution", [
    UL("Attribution links activity to a specific actor using TTPs, infrastructure, malware code, language artefacts, timing and targeting",
       "It's hard: actors share tools, buy infrastructure, and sometimes plant false flags to mislead",
       "Intelligence reports give attribution with a confidence level (low, moderate, high), not certainty",
       "For most SOCs, the practical question is 'which TTPs should we detect?', not 'who exactly is it?'; formal attribution is usually left to governments and specialist firms"),
    C("mistake", "Attributing an attack because the IP is in a particular country is weak: attackers route through infrastructure worldwide.", "Single-indicator attribution is a classic error.")],
    "Ask why an attacker might plant false flags."),
  S("demo", "Instructor demonstration", "Watch: using actor knowledge", [
    DEMO(("Intel", "A sector ISAC reports a group targeting engineering firms with phishing, then using scheduled tasks for persistence and rclone for exfiltration."),
         ("Map", "The SOC maps these to ATT&CK: T1566 Phishing, T1053 Scheduled Task, T1567 Exfiltration Over Web Service."),
         ("Check coverage", "Detections exist for phishing and scheduled tasks; nothing detects rclone or large uploads to cloud storage."),
         ("Act", "Engineering writes a detection for rclone execution and unusual upload volume, then tests it."),
         ("Result", "The organization is better defended against this group regardless of whether it's ever named in an incident.")),
    C("real", "Turning actor reports into detection improvements is one of the most valuable things a threat intelligence function does.", "Intelligence that doesn't change defences has little value.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: actors and TTPs", [
    CHK("c1", "An intrusion went undetected for 14 months, with quiet theft of design documents and custom malware. Which actor type is MOST likely?",
        ["A politically motivated hacktivist group", "An advanced persistent threat", "An unskilled attacker using public tools", "A ransomware-as-a-service affiliate"], 1,
        ["Hacktivists usually seek publicity, not quiet long-term theft.", "Correct. Long dwell time, stealth and custom tools for espionage fit an APT.", "Unskilled attackers rarely sustain stealthy access with custom tools.", "Ransomware affiliates usually monetize within days or weeks."],
        "Long, quiet and targeted.",
        [("In ATT&CK, 'Lateral Movement' is an example of a:", ["Tactic", "Technique", "Procedure", "Sub-technique"], 0,
          ["Correct. It describes the adversary's goal at that stage.", "Techniques are methods, such as Remote Services.", "Procedures are specific implementations by an actor.", "Sub-techniques refine techniques."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Threat actor myths", [
    C("mistake", "'Only big companies face APTs.' Suppliers and small firms are targeted as stepping stones.", "Supply chain access is a common APT route."),
    C("mistake", "'Insider threats are always malicious.' Many are negligent or compromised accounts.", "Response differs by type."),
    C("mistake", "'We must know who attacked us before responding.' Response is driven by evidence and TTPs.", "Attribution can come later, or never.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Actor types: nation-state/APT, organized crime, hacktivist, insider, unskilled", "Insider types: malicious, negligent, compromised", "Tactic vs technique vs procedure", "Attribution is uncertain and secondary for most defenders"),
    C("exam", "Clues for APT: long dwell time, stealth, custom tools, espionage goals. Clues for organized crime: ransomware, extortion, fast monetization.", "Motive clues usually identify the actor type.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Actors differ in motive, capability and patience", "Insiders can be malicious, negligent or compromised", "TTPs: why, how and the specific way", "Use actor intelligence to improve detections")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which is the BEST description of an APT?", ["A capable actor keeping stealthy long-term access", "Any attacker who uses a zero-day exploit once", "An unpatched server with a known vulnerability", "A ransomware group posting on leak sites"], 0, "Persistence and stealth define an APT."),
       AQ("An employee emails customer data to a personal account to work from home. What type of insider is this?", ["Malicious", "Negligent", "Compromised", "Nation-state"], 1, "There's no intent to harm, but policy was broken."),
       AQ("Which level of TTP is the MOST specific?", ["Tactic", "Technique", "Procedure", "Matrix"], 2, "Procedures describe an actor's exact implementation."),
       AQ("Why is attribution based on source IP location weak?", ["Attackers route through infrastructure anywhere", "GeoIP can only resolve addresses to a continent", "Attack traffic doesn't carry a source IP address", "Hosting providers refuse all GeoIP database lookups"], 0, "Proxies, VPNs and compromised hosts hide the true origin."),
       AQ("Which actor is MOST motivated by direct financial gain?", ["Hacktivist group", "Organized crime", "Nation-state APT", "Disgruntled insider"], 1, "Organized crime seeks money through ransomware, fraud and data sales."))],
    "80% passes.")]}

L2 = {"id": "m07-l2", "module": "m07", "n": 2, "obj": ["1.4"],
 "subs": ["Collection: OSINT", "Collection: closed-source intelligence", "Confidence: timeliness / relevance / accuracy", "Threat intelligence sharing"],
 "title": "Intelligence sources and confidence", "minutes": 40,
 "sources": [OBJ, "FIRST Traffic Light Protocol (TLP) 2.0", "OASIS STIX 2.1 and TAXII 2.1 specifications", "NIST SP 800-150, Guide to Cyber Threat Information Sharing", "CISA: Information Sharing and Analysis Centers"],
 "slides": [
  S("intro", "Introduction", "Not all intelligence is equal", [
    P("A SOC subscribes to five threat feeds and receives 300,000 indicators a day. Blocking them all would break the business; ignoring them would waste the money. The analyst's job is to judge which intelligence is timely, relevant and accurate enough to act on."),
    C("must", "Intelligence is only useful if it's timely, relevant to your organization and accurate. Judge every source on all three.", "Low-quality intelligence creates noise and blocks legitimate traffic.")],
    "Ask which of the three qualities is hardest to judge."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Compare open-source, closed-source and internal intelligence", "Judge intelligence by timeliness, relevance and accuracy", "Describe sharing communities, STIX and TAXII", "Apply the Traffic Light Protocol")],
    "Objective 1.4 lists collection methods, confidence levels and sharing."),
  S("sources", "Conceptual explanation", "Where intelligence comes from", [
    T(["Source", "Examples", "Strengths and limits"],
      ["OSINT (open source)", "Vendor blogs, CISA advisories, researcher posts, public feeds, social media", "Free and broad; quality varies; attackers see it too"],
      ["Closed source", "Commercial feeds, ISAC member-only reports, government briefings", "Curated, often earlier; costs money or membership; sharing restrictions"],
      ["Internal", "Your own incidents, alerts, hunts and logs", "Most relevant to you; limited to what you've seen"]),
    C("tip", "Your own incident data is often the highest-value intelligence: it's about attackers who already targeted you.", "Internal intelligence is easy to overlook.")],
    "Ask which ISAC fits the learner's sector."),
  S("quality", "Visual diagram", "Judging confidence", [
    DIAG(SVG("Intelligence quality", 640, 190, [
      ("time", 10, 50, 190, 85, "Timeliness", "Is it current?"),
      ("rel", 225, 50, 190, 85, "Relevance", "Does it apply to us?", True),
      ("acc", 440, 50, 190, 85, "Accuracy", "Is it correct?")]), {
      "time": "Indicators age quickly: attacker IPs and domains may be reused by legitimate parties within days. Old intelligence can cause false positives.",
      "rel": "Does it concern our sector, technologies, geography or adversaries? A threat to a software we don't run is low priority for us.",
      "acc": "Is the source reliable, and has the information been confirmed? Reports should state their confidence level; corroboration from independent sources increases it."}),
    C("compare", "Confidence levels in reports (low, moderate, high) describe how sure the analyst is. Treat low-confidence intelligence as a lead to investigate, not a reason to block.", "Matching action to confidence avoids business disruption.")],
    "Tap each quality."),
  S("sharing", "Technical explanation", "Sharing intelligence", [
    T(["Item", "What it is"],
      ["ISAC / ISAO", "Sector or community sharing groups, such as FS-ISAC (finance) or H-ISAC (health)"],
      ["STIX 2.1", "A standard language (JSON) for describing threat intelligence: indicators, malware, actors, relationships"],
      ["TAXII 2.1", "A standard protocol for exchanging STIX data over HTTPS"],
      ["TLP 2.0", "Labels saying how widely information may be shared"]),
    T(["TLP label", "May be shared with"], ["TLP:RED", "Named recipients only"], ["TLP:AMBER+STRICT", "Recipient's own organization only"], ["TLP:AMBER", "Recipient's organization and its clients, on a need-to-know basis"], ["TLP:GREEN", "The wider community, but not publicly"], ["TLP:CLEAR", "Anyone; no restrictions"]),
    C("remember", "STIX is the language; TAXII is the transport. TLP labels control redistribution.", "These pairings are common exam items.")],
    "Point out that TLP:CLEAR replaced TLP:WHITE in version 2.0."),
  S("demo", "Instructor demonstration", "Watch: triaging a feed", [
    DEMO(("Input", "A commercial feed adds 4,000 IPs tagged 'botnet' today, and an ISAC shares a TLP:AMBER report on a campaign against regional banks with 12 domains."),
         ("Relevance", "The SOC works for a regional bank, so the ISAC report is highly relevant; the generic botnet list less so."),
         ("Timeliness and accuracy", "The ISAC domains were seen in attacks this week and confirmed by two members; many feed IPs are months old cloud addresses."),
         ("Action", "Block and hunt for the 12 domains immediately; use the 4,000 IPs only as low-confidence enrichment in the SIEM."),
         ("Sharing", "Findings go back to the ISAC under TLP:AMBER, not posted publicly.")),
    C("tip", "Use high-confidence, relevant indicators for blocking; use lower-confidence indicators for alert enrichment and hunting.", "Tiering intelligence by confidence reduces false blocks.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: sources and sharing", [
    CHK("c1", "A report is labelled TLP:AMBER. Who may receive it?",
        ["Anyone, including posting on public websites", "The recipient's organization and clients who need it", "Only the individual people named as recipients", "Members of the wider community, but not publicly"], 1,
        ["That's TLP:CLEAR.", "Correct. AMBER allows need-to-know sharing within the organization and its clients.", "That's TLP:RED.", "That's TLP:GREEN."],
        "AMBER is the middle level.",
        [("What is TAXII used for?", ["Exchanging STIX intelligence over HTTPS", "Describing malware behaviour in YAML", "Scoring vulnerabilities by severity", "Labelling how widely data may be shared"], 0,
          ["Correct. TAXII is the transport protocol for STIX.", "STIX (JSON) describes intelligence; YAML is used by Sigma.", "That's CVSS.", "That's TLP."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Intelligence traps", [
    C("mistake", "'More feeds mean better security.' Unfiltered feeds add noise and false positives.", "Quality and relevance beat volume."),
    C("mistake", "'Indicators stay valid.' Infrastructure is recycled; IPs especially go stale quickly.", "Expire indicators on a schedule."),
    C("mistake", "'OSINT is low quality.' Government advisories and reputable researchers publish excellent open intelligence.", "Judge the source, not the price.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("OSINT vs closed-source vs internal intelligence", "Timeliness, relevance, accuracy and confidence levels", "ISACs, STIX (language), TAXII (transport)", "TLP 2.0: RED, AMBER+STRICT, AMBER, GREEN, CLEAR"),
    C("exam", "If an indicator list is old and generic, the BEST use is enrichment or hunting rather than automatic blocking.", "Confidence should drive the action.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Sources: open, closed, internal", "Judge by timeliness, relevance, accuracy", "Share via ISACs using STIX and TAXII", "Respect TLP labels")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which source is MOST relevant to a specific organization?", ["Its own incident and alert data", "A large global IP reputation feed", "A vendor's annual threat report", "A national CERT's weekly bulletin"], 0, "Internal data is about attackers already targeting you."),
       AQ("Which standard describes threat intelligence objects and relationships?", ["STIX", "TAXII", "TLP", "CVSS"], 0, "STIX is the description language."),
       AQ("Which TLP label allows sharing with anyone?", ["TLP:GREEN", "TLP:CLEAR", "TLP:AMBER", "TLP:RED"], 1, "TLP:CLEAR has no restrictions."),
       AQ("An indicator list is eight months old. Which quality is MOST in doubt?", ["Relevance", "Timeliness", "Format", "Licensing"], 1, "Old indicators may no longer be malicious."),
       AQ("Which group shares intelligence among organizations in one industry?", ["An ISAC", "A CERT/CC note", "A TAXII server", "A CVE numbering authority"], 0, "ISACs are sector sharing communities."))],
    "80% passes.")]}

L3 = {"id": "m07-l3", "module": "m07", "n": 3, "obj": ["1.4"],
 "subs": ["IoC collection / analysis / usage", "IoC types: atomic vs behavioral", "Pyramid of Pain"],
 "title": "IoCs: atomic, behavioral and the Pyramid of Pain", "minutes": 40,
 "sources": [OBJ, "David J. Bianco, 'The Pyramid of Pain' (2013)", "Lockheed Martin, 'Intelligence-Driven Computer Network Defense' (indicator types)", "MITRE ATT&CK"],
 "slides": [
  S("intro", "Introduction", "Block the hash, and they recompile", [
    P("A SOC blocks a malware hash. The next day, the same attacker returns with a slightly modified file and a new hash. Blocking the IP works for a week until they rent a new server. But when the SOC writes a detection for how the attacker steals credentials, the attacker has to change their whole method."),
    C("must", "Indicators that are easy for attackers to change give short-lived protection; detections based on behaviour cost attackers much more to evade.", "That's the core idea of the Pyramid of Pain.")],
    "Ask: how long does it take an attacker to change a file hash? (Seconds.)"),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Distinguish atomic, computed and behavioral indicators", "Explain the Pyramid of Pain", "Describe the IoC lifecycle from collection to retirement", "Compare indicators of compromise with indicators of attack")],
    "Objective 1.4 lists IoC types, usage and the Pyramid of Pain."),
  S("types", "Conceptual explanation", "Types of indicators", [
    T(["Type", "Examples", "Notes"],
      ["Atomic", "IP addresses, domains, email addresses, URLs", "Can't be broken down further; easy to share and block; easy to change"],
      ["Computed", "File hashes, regular expressions, statistical values", "Derived from data; exact but fragile"],
      ["Behavioral", "'Office app spawns PowerShell that downloads from a new domain'", "Describes patterns of activity; harder to evade"]),
    C("compare", "IoC vs IoA: an indicator of compromise shows something bad already happened (a known-bad hash on disk); an indicator of attack shows an attack in progress (credential dumping behaviour now).", "IoAs support earlier detection.")],
    "Ask the learner to classify 'a scheduled task created by an Office process'."),
  S("pyramid", "Visual diagram", "The Pyramid of Pain", [
    DIAG(SVG("Pyramid of Pain", 640, 270, [
      ("ttp", 245, 10, 150, 38, "TTPs", "Tough"),
      ("tools", 210, 52, 220, 38, "Tools", "Challenging"),
      ("art", 175, 94, 290, 38, "Network/host artefacts", "Annoying", True),
      ("dom", 140, 136, 360, 38, "Domain names", "Simple"),
      ("ip", 105, 178, 430, 38, "IP addresses", "Easy"),
      ("hash", 70, 220, 500, 38, "Hash values", "Trivial")]), {
      "ttp": "Detecting tactics, techniques and procedures forces attackers to learn new ways of operating. This causes the most pain.",
      "tools": "Detecting the tools themselves (behaviour or code features, such as YARA rules for a framework) forces attackers to find or build new tools.",
      "art": "Artefacts such as distinctive user agents, URI patterns, registry keys or named pipes. Changing them takes some effort and reconfiguration.",
      "dom": "Domains cost a little money and time to replace, but are cheap enough that attackers use many.",
      "ip": "Attackers can switch IPs quickly through cloud hosting, proxies or compromised machines.",
      "hash": "Changing one byte changes the hash. Hash-based blocking only stops that exact file."}),
    C("remember", "Bottom to top: hash, IP, domain, artefacts, tools, TTPs. Higher levels cause attackers more pain.", "A favourite exam diagram.")],
    "Tap each level from the bottom up."),
  S("lifecycle", "Technical explanation", "The IoC lifecycle", [
    T(["Stage", "What happens"],
      ["Collect", "From feeds, reports, sandboxes, incidents and hunts"],
      ["Validate", "Check accuracy; remove false positives such as shared CDN IPs or public DNS servers"],
      ["Enrich", "Add context: actor, campaign, first and last seen, confidence"],
      ["Deploy", "Block (high confidence) or alert and hunt (lower confidence) in SIEM, EDR, firewall and proxy"],
      ["Review and expire", "Retire stale indicators; track which ones produced true hits"]),
    C("mistake", "Blocking indicators such as 8.8.8.8 or a major CDN's IPs because they appeared in a report can cause an outage.", "Validation before deployment prevents self-inflicted incidents.")],
    "Ask why expiry dates matter for IPs."),
  S("demo", "Instructor demonstration", "Watch: climbing the pyramid", [
    DEMO(("Start", "An incident yields a hash, two IPs, a domain and a scheduled task named 'GoogleUpdateTaskMachineCore1'."),
         ("Low levels", "Block the hash, IPs and domain: quick wins, but short-lived."),
         ("Artefacts", "Detect the fake task name pattern and the malware's distinctive URI '/gate.php?id='."),
         ("Tools", "Write a YARA rule for the loader's unpacking code."),
         ("TTPs", "Detect any scheduled task created by an Office application, and any process opening lsass.exe for memory reads, whatever the tool.")),
    C("tip", "After every incident, ask: which detection would still work if the attacker changed every hash, IP and domain?", "That question drives durable defences.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: pain levels", [
    CHK("c1", "Which detection causes an attacker the MOST pain to evade?",
        ["Blocking the malware dropper's SHA-256 hash value", "Blocking the attacker's current C2 IP addresses", "Detecting lsass credential dumping by any tool", "Blocking every phishing domain used in the campaign"], 2,
        ["Changing a hash takes seconds.", "New IPs are cheap and quick.", "Correct. Detecting the technique forces a change of method.", "New domains are cheap."],
        "Which one targets behaviour rather than an artefact?",
        [("Which is an atomic indicator?", ["A domain name", "A YARA rule", "A process-chain pattern", "A beaconing statistic"], 0,
          ["Correct. A domain can't be broken into smaller meaningful indicators.", "YARA rules are computed or behavioral patterns.", "Process chains are behavioral.", "Statistics are computed."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "IoC traps", [
    C("mistake", "'More indicators mean more protection.' Stale and unvalidated indicators add noise and risk.", "Curate, don't hoard."),
    C("mistake", "'Hash blocking stops a malware family.' It stops one exact file.", "Families need tool or behaviour detections."),
    C("mistake", "'IoCs are only for blocking.' They're equally useful for hunting backwards in logs.", "Retroactive searches reveal earlier compromise.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Atomic, computed and behavioral indicators", "IoC vs IoA", "Pyramid of Pain order and meaning", "IoC lifecycle: collect, validate, enrich, deploy, expire"),
    C("exam", "If asked which defensive investment is MOST durable, choose detections at the top of the pyramid (TTPs, tools) over hashes and IPs.", "Durability is what the pyramid measures.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Atomic and computed indicators are easy to share and easy to evade", "Behavioral indicators and TTP detections last longer", "Pyramid: hash, IP, domain, artefacts, tools, TTPs", "Validate, enrich and expire indicators")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which level is at the bottom of the Pyramid of Pain?", ["Hash values", "IP addresses", "Domain names", "Tools"], 0, "Hashes are trivial for attackers to change."),
       AQ("Which is an indicator of attack rather than a classic IoC?", ["A process reading lsass memory right now", "A known-bad hash found on a server's disk", "A C2 domain from last month's intel report", "An IP address listed on a public blocklist"], 0, "IoAs describe attack behaviour in progress."),
       AQ("Why validate indicators before blocking them?", ["To avoid blocking shared or legitimate services", "To convert them into STIX before they're loaded", "To make sure they're labelled TLP:CLEAR first", "To check they're older than the feed's 90 days"], 0, "Some indicators, like CDN IPs, are shared with legitimate services."),
       AQ("A file hash is an example of which indicator type?", ["Computed", "Atomic", "Behavioral", "Strategic"], 0, "Hashes are computed from the file."),
       AQ("Which detection is MOST durable against a capable attacker?", ["Detecting a technique regardless of tool", "Blocking all of this week's C2 domains", "Blocking every known hash for the dropper", "Alerting on the malware's known user agent"], 0, "Technique-level detections survive tool and infrastructure changes."))],
    "80% passes.")]}

L4 = {"id": "m07-l4", "module": "m07", "n": 4, "obj": ["1.4"],
 "subs": ["Threat modeling: STRIDE", "Threat mapping", "Heat maps", "MITRE ATT&CK (TTP mapping)"],
 "title": "STRIDE, threat modeling and threat mapping", "minutes": 40,
 "sources": [OBJ, "Microsoft: The STRIDE threat model", "Adam Shostack, Threat Modeling: Designing for Security (four-question framework)", "MITRE ATT&CK Navigator documentation"],
 "slides": [
  S("intro", "Introduction", "Thinking like an attacker, on purpose", [
    P("Before a company launches a new customer portal, the security team sits with the developers and asks: what could go wrong? Someone could impersonate a customer, change an order total, deny placing an order, read other customers' data, flood the login page, or turn a normal account into an admin."),
    P("That structured brainstorm is threat modeling. Threat mapping and heat maps then show which threats your defences actually cover."),
    C("must", "Threat modeling finds threats before attackers do; threat mapping shows where your detections and controls have gaps.", "Both turn vague worry into a prioritized list of work.")],
    "Ask which of the six portal threats the learner would fix first."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Apply the STRIDE categories to a system", "Describe a basic threat modeling process", "Map threats and detections to MITRE ATT&CK", "Read a coverage heat map")],
    "Objective 1.4 lists STRIDE, threat mapping, heat maps and ATT&CK mapping."),
  S("stride", "Visual diagram", "STRIDE", [
    DIAG(SVG("STRIDE categories", 640, 210, [
      ("s", 10, 20, 195, 75, "Spoofing", "Violates authenticity"),
      ("t", 222, 20, 195, 75, "Tampering", "Violates integrity"),
      ("r", 435, 20, 195, 75, "Repudiation", "Violates non-repudiation"),
      ("i", 10, 115, 195, 75, "Information disclosure", "Violates confidentiality"),
      ("d", 222, 115, 195, 75, "Denial of service", "Violates availability", True),
      ("e", 435, 115, 195, 75, "Elevation of privilege", "Violates authorization")]), {
      "s": "Pretending to be someone or something else: stolen credentials, forged tokens, spoofed email. Countered by strong authentication.",
      "t": "Changing data or code without permission: altering an order total, modifying a config file. Countered by integrity controls such as hashing, signing and access control.",
      "r": "Denying an action with no way to prove otherwise: 'I never placed that order'. Countered by logging, audit trails and digital signatures.",
      "i": "Exposing data to people who shouldn't see it: BOLA flaws, verbose errors, public buckets. Countered by encryption and authorization.",
      "d": "Making a service unavailable: flooding a login page, exhausting resources. Countered by rate limiting, scaling and resilience.",
      "e": "Gaining rights you shouldn't have: a normal user reaching admin functions. Countered by authorization checks and least privilege."}),
    C("remember", "Each STRIDE letter is the opposite of a security property: authenticity, integrity, non-repudiation, confidentiality, availability, authorization.", "Matching threat to property is the usual exam angle.")],
    "Tap each category."),
  S("process", "Technical explanation", "A simple threat modeling process", [
    T(["Question", "Activity"],
      ["What are we working on?", "Draw a data flow diagram: users, processes, data stores, trust boundaries"],
      ["What can go wrong?", "Walk each element and boundary through STRIDE"],
      ["What are we going to do about it?", "Mitigate, accept, transfer or avoid each threat; assign owners"],
      ["Did we do a good job?", "Review, test and update when the system changes"]),
    C("tip", "Trust boundaries, where data crosses from less trusted to more trusted zones (internet to web server, web server to database), are where most threats concentrate.", "Start your STRIDE walk at the boundaries.")],
    "Point out that other methods exist, such as PASTA and attack trees."),
  S("mapping", "Technical explanation", "Threat mapping and heat maps", [
    UL("Threat mapping links threats (often ATT&CK techniques used by relevant actors) to your assets, data sources, detections and controls",
       "MITRE ATT&CK Navigator lets you build layers: one for techniques used by threat groups that target you, one for techniques you can detect",
       "Overlaying layers as a heat map shows coloured cells: well covered, partly covered, not covered",
       "Gaps where relevant actors' techniques meet no detection are priorities for engineering work"),
    T(["Heat map colour (example)", "Meaning"], ["Green", "Tested detection exists"], ["Yellow", "Partial: logs exist but no tuned rule, or untested"], ["Red", "Used by relevant actors, not covered"], ["Grey", "Not relevant to our environment"]),
    C("mistake", "A heat map full of green can be misleading if detections were never tested. Coverage should mean 'tested and working', not 'a rule exists'.", "Purple-team testing keeps heat maps honest.")],
    "Ask the learner how they'd confirm a green cell is real."),
  S("demo", "Instructor demonstration", "Watch: STRIDE on a login API", [
    DEMO(("System", "Mobile app > API gateway > login service > user database; a trust boundary between internet and gateway."),
         ("S and E", "Spoofing via credential stuffing; elevation via a role field accepted in the sign-up request."),
         ("T and R", "Tampering with JWT claims; repudiation if the API doesn't log who changed account settings."),
         ("I and D", "Information disclosure through detailed error messages; denial of service through unthrottled login attempts."),
         ("Plan", "MFA and rate limiting, server-side role assignment, signed and validated tokens, audit logging, generic errors. Each gets an owner and a test.")),
    C("real", "A one-hour STRIDE session at design time often prevents vulnerabilities that would take weeks to fix after release.", "Threat modeling is cheapest early.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: classify the threat", [
    CHK("c1", "A user changes the price field in a shopping cart request from 499.00 to 4.99 and the order goes through. Which STRIDE category is this?",
        ["Spoofing", "Tampering", "Repudiation", "Elevation of privilege"], 1,
        ["The user didn't pretend to be someone else.", "Correct. Data was modified without authorization.", "Nobody denied an action.", "The user didn't gain higher rights; they changed data."],
        "What happened to the data?",
        [("A customer claims they never authorized a transfer, and the system has no logs proving they did. Which STRIDE category does the missing control address?",
          ["Repudiation", "Information disclosure", "Denial of service", "Spoofing"], 0,
          ["Correct. Audit trails and signatures provide non-repudiation.", "No data was exposed.", "Availability wasn't affected.", "The issue is proving the action, not impersonation."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Modeling traps", [
    C("mistake", "'Threat modeling is a one-time document.' Systems change; models must be updated.", "Out-of-date models miss new attack surface."),
    C("mistake", "'ATT&CK coverage means detecting every technique.' Prioritize techniques used by relevant actors.", "Not every cell matters equally."),
    C("mistake", "'STRIDE is only for developers.' Analysts use it to reason about what attacks a system invites.", "It's a shared language for risk.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("STRIDE letters and the property each violates", "Threat modeling steps and trust boundaries", "Threat mapping to ATT&CK; Navigator layers", "Heat maps showing detection coverage gaps"),
    C("exam", "If a question asks how to identify detection gaps against a specific threat group, the answer is mapping the group's ATT&CK techniques against your detections (a coverage heat map).", "This is the standard threat-mapping use case.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("STRIDE: spoofing, tampering, repudiation, information disclosure, DoS, elevation", "Model at trust boundaries; assign mitigations and owners", "Map relevant actor techniques to your detections in ATT&CK", "Heat maps show tested coverage and gaps")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which security property does spoofing violate?", ["Integrity", "Authenticity", "Availability", "Confidentiality"], 1, "Spoofing undermines the authenticity of an identity."),
       AQ("Which STRIDE category describes a normal user reaching admin functions?", ["Spoofing identity", "Tampering with data", "Elevation of privilege", "Information disclosure"], 2, "Gaining unauthorized rights is elevation of privilege."),
       AQ("What does an ATT&CK coverage heat map show?", ["Which techniques we can detect", "Which CVEs are unpatched", "Which users have MFA", "Which logs are retained longest"], 0, "Coverage heat maps colour techniques by detection status."),
       AQ("Where should a STRIDE review usually focus first?", ["On trust boundaries", "On the largest database", "On the newest code files", "On the user interface"], 0, "Data crossing trust boundaries carries most threats."),
       AQ("Which control MOST directly addresses repudiation?", ["Audit logging with integrity protection", "Rate limiting on the login API endpoint", "Encrypting stored data with AES-256", "Strict server-side input validation"], 0, "Trustworthy logs prove who did what."))],
    "80% passes.")]}

L5 = {"id": "m07-l5", "module": "m07", "n": 5, "obj": ["1.4"], "subs": ["Threat hunting"],
 "title": "Hypothesis-driven threat hunting", "minutes": 40,
 "sources": [OBJ, "SANS Institute threat hunting papers (hypothesis-driven hunting)", "MITRE ATT&CK", "Sqrrl / Splunk 'Hunting Maturity Model' (summary)"],
 "slides": [
  S("intro", "Introduction", "Looking for what didn't alert", [
    P("Every detection rule was written for an attack someone already imagined. Threat hunting assumes some attackers got past those rules. A hunter starts with an idea such as 'an attacker who got in would create scheduled tasks on servers to persist', then searches the data to prove or disprove it."),
    C("must", "Threat hunting is proactive, human-led searching for threats that existing detections missed, usually starting from a hypothesis.", "It finds dwell-time attackers and detection gaps.")],
    "Ask: what's the difference between hunting and responding to alerts?"),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Write a testable hunting hypothesis", "Describe the hunting loop from hypothesis to new detection", "Use stacking and baselining to find outliers", "Explain the value of a hunt that finds nothing malicious")],
    "Objective 1.4 lists threat hunting."),
  S("loop", "Visual diagram", "The hunting loop", [
    DIAG(SVG("Threat hunting loop", 640, 200, [
      ("hyp", 10, 60, 140, 80, "Hypothesis", "What might be true?", True),
      ("data", 170, 60, 140, 80, "Collect", "Which data shows it?"),
      ("analyze", 330, 60, 140, 80, "Analyze", "Stack, baseline, pivot"),
      ("out", 490, 60, 140, 80, "Outcome", "Incident or detection")],
      "M150 100 L170 100 M310 100 L330 100 M470 100 L490 100"), {
      "hyp": "A specific, testable statement based on intelligence, ATT&CK techniques or environment knowledge: 'Attackers are using WMI to run commands remotely on our servers.'",
      "data": "Identify the data that would show it (process creation with command lines, WMI events, network logs) and confirm you actually collect it.",
      "analyze": "Search, then reduce: stack results to find rare values, compare with baselines, pivot on anything odd.",
      "out": "Either evidence of compromise (start incident response) or no evidence. Either way, document, close visibility gaps and turn useful queries into detections."}),
    C("tip", "Good hypotheses are narrow and testable. 'We might be hacked' isn't a hypothesis; 'An attacker is using rclone to exfiltrate from file servers' is.", "Narrow hypotheses produce answerable queries.")],
    "Tap each stage."),
  S("techniques", "Technical explanation", "Hunting techniques", [
    T(["Technique", "Example"],
      ["Stacking (least frequency of occurrence)", "Count every scheduled task name across 2,000 servers; inspect those on only one or two"],
      ["Baselining", "Compare this week's outbound bytes per server with the last 30 days"],
      ["Pivoting", "From one odd process hash to all hosts that ran it, then to their network connections"],
      ["Intelligence-driven sweep", "Search 90 days of logs for indicators from a new advisory"],
      ["Clustering and grouping", "Group service accounts by logon type and host count to spot one behaving differently"]),
    LOG("index=wineventlog EventCode=4698 earliest=-30d | stats count dc(host) as hosts by TaskName | where hosts < 3 | sort hosts"),
    C("remember", "Attackers are usually rare: stacking finds the unusual few among thousands of normal values.", "Least-frequency analysis is the hunter's workhorse.")],
    "Explain why rare values deserve attention."),
  S("demo", "Instructor demonstration", "Watch: a hunt from start to finish", [
    DEMO(("Hypothesis", "Based on an ISAC report: 'An attacker is using renamed remote access tools on our servers.'"),
         ("Data", "EDR process events with original file names and signer, for 30 days, all servers."),
         ("Analyze", "Stack processes where the original file name differs from the on-disk name: 3 hits; two are approved IT tools, one is ScreenConnect renamed to 'svchost64.exe' on one server."),
         ("Outcome", "Escalated as an incident. The query becomes a scheduled detection for renamed remote access tools."),
         ("Lessons", "Two servers lacked EDR; the gap is reported and fixed.")),
    C("real", "Even hunts that find nothing improve security: they validate visibility, find logging gaps and often produce new detections.", "Measure hunts by what they improve, not only by incidents found.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: hunting", [
    CHK("c1", "Which is the BEST threat hunting hypothesis?",
        ["Malware may be hiding somewhere on our network", "An attacker uses WMI for remote execution on servers", "We should review every log we kept from last year", "Our perimeter firewall rules may have gaps attackers use"], 1,
        ["Too vague to test.", "Correct. It's specific and points to the data needed.", "That's a task, not a testable hypothesis.", "That's a configuration review, not a hunt."],
        "Which can be proved or disproved with data?",
        [("A hunt finds no evidence of compromise. What is the BEST next step?",
          ["Document results, fix gaps and add useful detections", "Close the hunt and discard the queries, since it found nothing", "Record the hypothesis as disproven so it's never revisited", "Re-run the same hunt by hand every day for a month"], 0,
          ["Correct. Hunts that find nothing still improve visibility and detections.", "The queries may become valuable detections.", "Conditions change; the hypothesis may be revisited.", "Automate useful queries rather than repeating them manually."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Hunting myths", [
    C("mistake", "'Hunting means reviewing alerts.' Hunting looks for what didn't alert.", "Alert triage is reactive; hunting is proactive."),
    C("mistake", "'A hunt that finds nothing was wasted.' It validates visibility and produces detections.", "Document and reuse."),
    C("mistake", "'You need perfect data to hunt.' Start with what you have and record gaps as findings.", "Gaps are themselves results.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Hunting is proactive and assumes breach", "Hypothesis, data, analysis, outcome", "Stacking, baselining, pivoting, intel sweeps", "Outputs: incidents, new detections, closed visibility gaps"),
    C("exam", "If asked what should happen to a successful hunting query, the answer is usually to turn it into an automated detection.", "That's how hunting improves the SOC over time.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Start from a narrow, testable hypothesis", "Confirm the data exists, then stack, baseline and pivot", "Escalate findings; automate good queries", "Record and fix visibility gaps")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("What is the key assumption behind threat hunting?", ["Some attackers evaded existing detections", "Every real attack eventually triggers an alert", "Most compromises start from insider activity", "Perimeter controls stop external attackers"], 0, "Hunting assumes breach and searches for missed activity."),
       AQ("What does stacking (least frequency of occurrence) look for?", ["Rare values among many normal ones", "The most common processes", "Duplicate log entries to delete", "Alerts with the highest severity"], 0, "Attackers are usually the rare outliers."),
       AQ("Which data source would BEST test 'attackers use encoded PowerShell on workstations'?", ["Process creation events with command lines", "Proxy logs of the workstations' web traffic", "Windows logon events (4624) from the hosts", "DNS query logs from the internal resolvers"], 0, "Command lines show encoded PowerShell. Proxy, logon and DNS logs might show side effects, but not the encoded command itself."),
       AQ("Which is a valuable outcome of a hunt that finds no compromise?", ["A new detection or closed visibility gap", "Proof that the network is fully secure", "Evidence that the hypothesis was wrong", "A shorter list of systems to monitor"], 0, "Hunts improve detection even without finding attackers."),
       AQ("Hunting that searches old logs for indicators in a new advisory is called:", ["An intel-driven sweep", "A baselining exercise", "A purple-team exercise", "A stacking analysis"], 0, "It's driven by new intelligence."))],
    "80% passes.")]}

L6 = {"id": "m07-l6", "module": "m07", "n": 6, "obj": ["1.4"], "subs": ["Cyber deception"],
 "title": "Cyber deception", "minutes": 35,
 "sources": [OBJ, "MITRE Engage (engage.mitre.org)", "NIST SP 800-53 Rev. 5, SC-26 Decoys and SC-35 External Malicious Code Identification", "Thinkst Canary documentation: canary tokens (concepts)"],
 "slides": [
  S("intro", "Introduction", "A trap nobody should touch", [
    P("A file share contains a spreadsheet called 'Passwords_2026.xlsx'. No legitimate user needs it, and it's monitored. One night, an account opens it. That single event is almost certainly an attacker browsing for credentials, and it alerts the SOC with virtually no false positives."),
    C("must", "Deception places decoys that have no legitimate use, so any interaction with them is a high-confidence alert.", "Deception produces some of the cleanest signals a SOC can get.")],
    "Ask: why are false positives so rare with decoys?"),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Describe honeypots, honeynets, honeyfiles and honeytokens", "Compare low- and high-interaction honeypots", "Choose where deception adds the most value", "Describe risks and operational considerations")],
    "Objective 1.4 lists cyber deception."),
  S("types", "Visual diagram", "Types of decoys", [
    DIAG(SVG("Deception types", 640, 190, [
      ("pot", 10, 50, 145, 85, "Honeypot", "Fake system"),
      ("net", 170, 50, 145, 85, "Honeynet", "Fake network"),
      ("file", 330, 50, 145, 85, "Honeyfile", "Bait document"),
      ("token", 490, 50, 140, 85, "Honeytoken", "Fake credential", True)]), {
      "pot": "A decoy system, such as a fake file server or database, that looks valuable. Any connection to it is suspicious.",
      "net": "A network of honeypots that simulates a realistic environment, useful for studying attacker behaviour in more depth.",
      "file": "A document with an enticing name that alerts when opened, for example by calling a unique URL or being monitored by file auditing.",
      "token": "A fake but realistic credential or key: a decoy admin account, fake AWS access keys in a config file, or a fake database connection string. Any use of it signals an intruder."}),
    C("tip", "Honeytokens placed where attackers look (scripts, config files, password managers' exports, LSASS-friendly decoy logons) catch credential harvesting early.", "Attackers routinely search for exactly these.")],
    "Tap each type."),
  S("interaction", "Technical explanation", "Low vs high interaction", [
    T(["", "Low interaction", "High interaction"],
      ["What it emulates", "A few services or banners", "Real operating systems and applications"],
      ["Risk", "Low: little for an attacker to exploit", "Higher: could be used as a pivot if not isolated"],
      ["Intelligence gained", "Mostly 'someone connected'", "Detailed attacker tools and techniques"],
      ["Effort", "Easy to deploy and maintain", "Needs isolation, monitoring and maintenance"]),
    C("warn", "High-interaction honeypots must be isolated and closely monitored so attackers can't use them to reach real systems or attack others.", "A compromised decoy can become a liability.")],
    "Ask which type suits a small SOC. (Low interaction plus honeytokens.)"),
  S("placement", "Technical explanation", "Where deception works best", [
    UL("Inside the network, not on the internet: internal decoys alert on lateral movement and reconnaissance, while internet honeypots see constant background noise",
       "Near crown jewels: fake database servers or shares next to real ones",
       "In attacker workflows: decoy credentials in memory, fake admin accounts in Active Directory (with alerts on any logon or Kerberos ticket request), fake cloud keys in code repositories",
       "Make decoys believable: realistic names, data and activity, consistent with the environment"),
    C("remember", "Any authentication attempt to a decoy account, or any access to a decoy share, should go straight to high-priority alerting.", "Legitimate users have no reason to touch them.")],
    "Point out that legal review may be needed for some deception uses."),
  S("demo", "Instructor demonstration", "Watch: a honeytoken fires", [
    DEMO(("Setup", "A decoy account 'svc_backup_admin' exists in AD with an SPN and a long random password; any Kerberos service ticket request for it alerts."),
         ("Alert", "At 02:17, event 4769 shows a service ticket requested for svc_backup_admin's SPN from WS-311."),
         ("Meaning", "No system uses this account. A ticket request suggests Kerberoasting from WS-311."),
         ("Act", "Isolate WS-311 and investigate; the attacker's tooling is found in the user's temp folder."),
         ("Value", "The attacker was caught at the reconnaissance stage, before cracking any real service account.")),
    C("real", "Decoy service accounts with SPNs are an effective Kerberoasting tripwire.", "It links deception to the Kerberos attacks covered in Module 4.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: deception", [
    CHK("c1", "Fake AWS access keys are placed in an internal code repository and monitored. What is this?",
        ["A honeytoken", "A honeynet", "A sandbox", "A canary deployment"], 0,
        ["Correct. A fake credential that alerts when used is a honeytoken.", "A honeynet is a network of decoy systems.", "A sandbox runs untrusted code in isolation.", "A canary deployment is a gradual software release, despite the similar name."],
        "It's a credential, not a system.",
        [("Why do decoys produce very few false positives?",
          ["Legitimate users have no reason to touch them", "They're tuned by machine learning to the environment", "They only alert on known malware signatures", "They're placed outside the firewall, away from users"], 0,
          ["Correct. Any interaction is unexpected, so it's suspicious.", "Decoys don't need learning; the lack of legitimate use is what makes them precise.", "Decoys alert on any interaction, not just known signatures.", "Internal placement is usually best; external decoys see constant noise."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Deception myths", [
    C("mistake", "'Honeypots belong on the internet.' Internet honeypots mostly collect noise; internal decoys detect real intrusions.", "Placement decides value."),
    C("mistake", "'Deception replaces other controls.' It's an extra detection layer.", "Defense in depth still applies."),
    C("mistake", "'Set it and forget it.' Stale, unrealistic decoys are ignored by attackers.", "Keep decoys believable and monitored.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Honeypot, honeynet, honeyfile, honeytoken", "Low vs high interaction trade-offs", "High-fidelity alerts from decoy interaction", "Isolation and monitoring of decoys"),
    C("exam", "If a question asks for a high-fidelity way to detect lateral movement or credential theft early, deception (decoy accounts, honeytokens, internal honeypots) is a strong answer.", "Low false positives is the key advantage.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Decoys have no legitimate use, so any touch is suspicious", "Honeypots, honeynets, honeyfiles, honeytokens", "Place decoys internally and in attacker workflows", "Isolate high-interaction honeypots")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("What is a honeyfile?", ["A bait document that alerts when opened", "A fake credential stored in a config file", "A decoy server that emulates file sharing", "A file that sandboxes attachments on open"], 0, "Honeyfiles detect access to bait documents."),
       AQ("Which is the MAIN risk of a high-interaction honeypot?", ["Attackers could use it to pivot", "It produces many false positives", "It reveals little about attackers", "It can only emulate a few banners"], 0, "Real systems can be compromised and misused if not isolated."),
       AQ("Where does a decoy file server usually add the MOST detection value?", ["On the internal network near real servers", "On the public internet with no filtering", "On an air-gapped lab network", "On each user's personal phone"], 0, "Internal decoys catch lateral movement."),
       AQ("A decoy AD account receives a Kerberos service ticket request. What does this MOST likely indicate?", ["Kerberoasting reconnaissance", "A golden ticket being forged", "A password spraying attack", "Pass-the-hash to a server"], 0, "No legitimate process uses the decoy account."),
       AQ("What is the key benefit of deception?", ["High-confidence alerts, few false positives", "Blocking attackers before they reach real systems", "Complete coverage of all ATT&CK techniques", "Replacing EDR on servers that can't run it"], 0, "Interaction with decoys is inherently suspicious."))],
    "80% passes.")]}

LESSONS = [L1, L2, L3, L4, L5, L6]
