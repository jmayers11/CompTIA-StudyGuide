from lib import *

OBJ = "CompTIA CySA+ CS0-004 exam objectives, objective 2.1"

L1 = {"id": "m09-l1", "module": "m09", "n": 1, "obj": ["2.1"], "subs": ["Asset inventory", "Discovery: mapping / device fingerprinting"],
 "title": "Asset inventory and discovery", "minutes": 40,
 "sources": [OBJ, "CIS Critical Security Controls v8: Control 1 (Inventory of Enterprise Assets)", "Nmap Reference Guide (nmap.org): host discovery, -O, -sV", "NIST SP 800-40 Rev. 4, Guide to Enterprise Patch Management Planning"],
 "slides": [
  S("intro", "Introduction", "You can't scan what you don't know exists", [
    P("A vulnerability team proudly reports 98% of servers patched. Then an attacker breaks in through a forgotten test web server that was never in the inventory, so it was never scanned and never patched. The 98% was of the servers they knew about."),
    C("must", "Vulnerability management starts with an accurate asset inventory. Unknown assets are unscanned, unpatched and unmonitored.", "The first CIS Control is asset inventory for exactly this reason.")],
    "Ask: how would you find assets that nobody recorded?"),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Describe what a useful asset inventory records", "Combine sources to discover unknown assets", "Use Nmap for host discovery and fingerprinting", "Explain why asset criticality drives scanning and prioritization")],
    "Objective 2.1 lists asset inventory, mapping and fingerprinting."),
  S("inventory", "Conceptual explanation", "What the inventory needs", [
    T(["Attribute", "Why it matters"],
      ["Owner", "Who approves scans and fixes"],
      ["Business criticality", "Drives scan frequency and remediation priority"],
      ["Data classification", "Systems with sensitive data need stricter treatment"],
      ["Exposure", "Internet-facing assets are prioritized"],
      ["OS, software and versions", "Matches vulnerabilities to assets"],
      ["Location and network segment", "Decides which scanner can reach it"]),
    C("tip", "Inventories go stale quickly. Feed them automatically from discovery scans, EDR, MDM, DHCP and cloud APIs rather than relying on manual updates.", "Automated sources keep the inventory current.")],
    "Ask which attribute the learner's organization tracks least well."),
  S("sources", "Visual diagram", "Finding everything", [
    DIAG(SVG("Asset discovery sources", 640, 200, [
      ("scan", 10, 40, 145, 75, "Active discovery", "Ping and port sweeps"),
      ("passive", 170, 40, 145, 75, "Passive discovery", "Traffic monitoring"),
      ("agents", 330, 40, 145, 75, "Agents", "EDR, MDM, UEM"),
      ("cloud", 490, 40, 140, 75, "Cloud APIs", "Resource listings"),
      ("infra", 250, 130, 145, 65, "Network data", "DHCP, ARP, switches", True)]), {
      "scan": "Scanning address ranges for live hosts and open ports finds devices that respond. It misses hosts that are off or firewalled.",
      "passive": "Monitoring network traffic reveals devices as they communicate, including fragile ones that shouldn't be actively scanned.",
      "agents": "Endpoint agents report their own hardware and software, including laptops that are rarely on the corporate network.",
      "cloud": "Cloud provider APIs list instances, databases, storage and functions in every account and region, including short-lived resources.",
      "infra": "DHCP leases, ARP tables and switch port data show which devices have connected, even briefly."}),
    C("compare", "Comparing sources finds gaps: a host in DHCP logs but with no EDR agent is unmanaged; a cloud instance missing from the CMDB is shadow IT.", "Differences between sources are findings in their own right.")],
    "Tap each source."),
  S("nmap", "Technical explanation", "Discovery and fingerprinting with Nmap", [
    LOG("nmap -sn 10.20.0.0/24                 # host discovery only (no port scan)",
        "nmap -sS -p 1-1024 10.20.0.15          # SYN scan of the first 1024 ports",
        "nmap -sV -p 22,80,443 10.20.0.15       # identify service versions",
        "nmap -O 10.20.0.15                     # OS fingerprinting",
        "nmap -A 10.20.0.15                     # aggressive: OS, versions, scripts, traceroute"),
    T(["Fingerprinting type", "How"], ["Active", "Send crafted probes and compare responses with known OS and service signatures (nmap -O, -sV)"], ["Passive", "Infer OS and software from normal traffic, such as TTL values, TCP window sizes and banners"]),
    C("cmd", "nmap -sn finds live hosts; -sV identifies service versions; -O guesses the OS. Most exam Nmap questions use these options.", "Knowing what each option does lets you read scan results quickly.")],
    "Point out that -A is noisy and shouldn't be used against fragile systems."),
  S("demo", "Instructor demonstration", "Watch: reconciling the inventory", [
    DEMO(("Compare", "DHCP shows 1,240 devices this month; the CMDB lists 1,105; EDR reports 1,080."),
         ("Gaps", "135 devices are in DHCP but not the CMDB; 25 CMDB assets lack EDR."),
         ("Fingerprint", "nmap -sV -O on the unknown devices finds IP cameras, two printers, a NAS and a Linux server running an outdated web app."),
         ("Assign", "Owners are found for each; the Linux server belongs to a project team that set it up without IT."),
         ("Act", "All are added to the inventory and scan scope; the server is patched and onboarded to EDR.")),
    C("real", "Shadow IT servers and forgotten test systems are common breach entry points because they fall outside every process.", "Discovery closes these gaps.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: discovery", [
    CHK("c1", "Which Nmap command finds live hosts on a subnet without scanning ports?",
        ["nmap -sV 10.20.0.0/24", "nmap -sn 10.20.0.0/24", "nmap -O 10.20.0.0/24", "nmap -p- 10.20.0.0/24"], 1,
        ["-sV probes open ports to identify service versions.", "Correct. -sn does host discovery only.", "-O fingerprints the OS, which needs port probes.", "-p- scans all 65,535 ports."],
        "Which option skips the port scan?",
        [("A host appears in DHCP logs but has no EDR agent and isn't in the CMDB. What does this MOST likely indicate?",
          ["An unmanaged asset that needs an owner", "A stale DHCP lease for a retired device", "An EDR agent that failed its last update", "A guest device that joined the wrong VLAN"], 0,
          ["Correct. Missing from management sources means it's unmanaged and probably unscanned.", "DHCP recorded a device this month, so it isn't simply retired.", "A failed update wouldn't remove the asset from the CMDB.", "Even if misplaced, the device still needs an owner and a decision; 'unmanaged' is the finding."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Inventory traps", [
    C("mistake", "'The CMDB is the source of truth.' It's only as good as the processes feeding it.", "Reconcile it against discovery data."),
    C("mistake", "'A ping sweep finds everything.' Many hosts block ICMP or are offline when scanned.", "Combine several discovery methods."),
    C("mistake", "'Cloud assets are covered by the network scanner.' Cloud resources may not be reachable or may not exist long enough.", "Use cloud APIs and agents.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Asset inventory as the foundation of vulnerability management", "Discovery sources: active scans, passive monitoring, agents, cloud APIs, DHCP/ARP", "Nmap: -sn discovery, -sV versions, -O OS, -A aggressive", "Active vs passive fingerprinting"),
    C("exam", "If a scenario mentions a breach through an unknown or forgotten system, the root-cause fix is improving asset inventory and discovery.", "Inventory gaps cause scanning and patching gaps.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Inventory records owner, criticality, data, exposure, software and location", "Combine discovery sources and reconcile differences", "Nmap -sn, -sV and -O for discovery and fingerprinting", "Unknown assets are unscanned and unpatched")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Why is asset inventory the first step in vulnerability management?", ["Unknown assets can't be scanned or patched", "Scanners need the CMDB to load plug-ins", "CVSS base scores depend on asset data", "Regulators require it before any scan"], 0, "You can't manage what you don't know about."),
       AQ("Which Nmap option identifies service versions on open ports?", ["-sV", "-sn", "-Pn", "-T4"], 0, "-sV probes services for version information."),
       AQ("Which discovery source BEST covers laptops that are rarely on the office network?", ["Endpoint agents", "Internal ping sweeps", "Switch port data", "Office DHCP logs"], 0, "Agents report wherever the device is."),
       AQ("Inferring an OS from TTL values and TCP window sizes in normal traffic is:", ["Passive fingerprinting", "Active fingerprinting", "Credentialed scanning", "Banner grabbing"], 0, "No probes are sent, so it's passive."),
       AQ("Which attribute MOST affects how urgently a host's vulnerabilities are fixed?", ["Business criticality", "Its operating system", "Its number of users", "Its network segment"], 0, "Criticality drives remediation priority. OS, user count and segment add context, but the business impact of compromise matters most."))],
    "80% passes.")]}

L2 = {"id": "m09-l2", "module": "m09", "n": 2, "obj": ["2.1"],
 "subs": ["Planning: scheduling / operations / performance", "Planning: sensitivity levels / segmentation"],
 "title": "Planning scans around operations", "minutes": 35,
 "sources": [OBJ, "NIST SP 800-115, Technical Guide to Information Security Testing and Assessment", "NIST SP 800-40 Rev. 4"],
 "slides": [
  S("intro", "Introduction", "The scan that took down payroll", [
    P("A new analyst launches a full vulnerability scan of the data centre at 10 a.m. on payday. The payroll application's old middleware crashes under the probes, and the network link to a branch saturates. Nothing was wrong with the scanner; the plan was."),
    C("must", "Scans must be planned around business operations: timing, performance impact, sensitivity and network layout.", "Poorly planned scans cause outages and damage trust in the security team.")],
    "Ask: who should have been consulted before that scan?"),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Schedule scans to avoid business disruption", "Limit scan performance impact", "Adjust scanning to asset sensitivity", "Place scanners correctly for segmented networks")],
    "Objective 2.1 lists scheduling, operations, performance, sensitivity levels and segmentation."),
  S("schedule", "Conceptual explanation", "Scheduling and performance", [
    T(["Consideration", "Practice"],
      ["Business hours and peak periods", "Scan production in agreed maintenance windows; avoid month-end, payroll or sales peaks"],
      ["Change management", "Register recurring scans and notify owners; get approval for new scopes"],
      ["Bandwidth", "Throttle scans over WAN links; scan branches from local scanners"],
      ["Host load", "Limit concurrent checks per host; use safe checks; exclude known fragile services"],
      ["SOC awareness", "Tell the SOC so scan traffic isn't mistaken for an attack, and keep detections active for unexpected scanners"]),
    C("tip", "Scan frequency should follow risk: internet-facing and critical systems more often (weekly or continuous), low-risk internal systems less often.", "Uniform schedules waste effort on low-risk assets and under-scan high-risk ones.")],
    "Ask how often the learner would scan internet-facing servers."),
  S("segment", "Visual diagram", "Scanning segmented networks", [
    DIAG(SVG("Scanner placement", 640, 210, [
      ("central", 10, 75, 150, 70, "Central scanner", "Data centre"),
      ("fw", 200, 75, 110, 70, "Firewall", "Blocks probes", True),
      ("dmz", 350, 10, 130, 60, "DMZ", "Local scanner"),
      ("pci", 350, 80, 130, 60, "PCI zone", "Local scanner"),
      ("ot", 350, 150, 130, 55, "OT zone", "Passive sensor"),
      ("mgr", 510, 75, 120, 70, "Console", "Results only")],
      "M160 110 L200 110 M310 100 L350 40 M310 110 L350 110 M310 120 L350 177 M480 40 L510 100 M480 110 L510 110 M480 177 L510 120"), {
      "central": "A scanner in one zone can only see what firewalls between zones allow. Scanning through a firewall gives incomplete, misleading results.",
      "fw": "Firewalls and segmentation block or filter probes, so a remote scan reports ports as closed or filtered and misses vulnerabilities.",
      "dmz": "A scanner or agent inside the DMZ sees the hosts as their neighbours do.",
      "pci": "Sensitive zones such as the cardholder data environment get their own scanner and stricter scheduling.",
      "ot": "Fragile OT zones use passive sensors or carefully configured, approved scans (Lesson 4).",
      "mgr": "Scanners send results to a central console, so only result traffic crosses zone boundaries."}),
    C("warn", "A clean result from a scan that couldn't reach its targets is a false negative, not good news. Check the scan's coverage and host counts.", "Scan coverage is as important as findings.")],
    "Tap each part."),
  S("sens", "Technical explanation", "Sensitivity levels", [
    T(["Asset sensitivity", "Scanning approach"],
      ["High (regulated data, crown jewels)", "Frequent credentialed scans, strict change control, fast remediation SLAs"],
      ["Medium (internal business systems)", "Regular scheduled scans, standard SLAs"],
      ["Low (labs, kiosks)", "Less frequent scans, but still in scope"],
      ["Fragile or safety-critical", "Passive monitoring or vendor-approved scan policies in maintenance windows"]),
    C("compare", "Sensitivity of data and criticality of the system both matter: a low-criticality server holding sensitive data still needs careful scanning.", "Classification and criticality are different attributes.")],
    "Ask the learner to place their email server in the table."),
  S("demo", "Instructor demonstration", "Watch: planning a quarterly scan", [
    DEMO(("Scope", "All servers in the data centre, DMZ and PCI zone; OT excluded and handled passively."),
         ("Owners", "Owners of critical apps confirm windows: Sunday 01:00-05:00 for production; weekdays for test."),
         ("Performance", "Throttle to 10 concurrent hosts per scanner and 3 checks per host; exclude a legacy payroll middleware port pending a vendor-approved policy."),
         ("Placement", "Use the scanner in each zone; central console collects results."),
         ("Communication", "Change ticket raised; SOC informed of scanner IPs and times; detections for other scanning stay active.")),
    C("tip", "Keep a scan calendar that owners can see. Transparency reduces resistance to scanning.", "Owners who are surprised by scans push back.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: planning", [
    CHK("c1", "A scan from the data centre shows no open ports on DMZ servers, which you know run web services. What is the MOST likely reason?",
        ["The DMZ servers are fully patched and secure", "A firewall between zones is blocking the probes", "The scanner's plug-in feed is out of date", "The web services only listen on IPv6 addresses"], 1,
        ["Patching wouldn't close the web ports.", "Correct. Segmentation blocks probes; scan from inside the zone.", "Outdated plug-ins affect vulnerability checks, not basic port detection.", "That's unlikely and wouldn't explain the pattern across servers."],
        "What sits between the zones?",
        [("Which is the BEST time to run an intrusive scan of a production ERP system?",
          ["During an agreed maintenance window", "At month-end close when it's busiest", "Without notice, to test the SOC", "Whenever the scanner is free"], 0,
          ["Correct. Agreed windows limit business impact.", "Peak periods maximize disruption risk.", "Unannounced production scans risk outages and confusion.", "Convenience shouldn't override operational risk."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Planning traps", [
    C("mistake", "'Scans are harmless.' Probes can crash fragile services and saturate links.", "Plan for impact."),
    C("mistake", "'Exclude the SOC's alerts for all scans.' Only the approved scanners should be excluded.", "Attackers scan too."),
    C("mistake", "'One central scanner covers everything.' Segmentation hides hosts from it.", "Place scanners or agents per zone.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Maintenance windows, change management and owner coordination", "Throttling and safe checks to limit performance impact", "Scanner placement in segmented networks; false negatives from blocked probes", "Scan frequency by risk and sensitivity"),
    C("exam", "If a question says a scan disrupted a business application, the BEST answer usually involves scheduling in maintenance windows and adjusting scan intensity, not stopping scanning.", "Scanning is required; the plan needs fixing.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Scan in agreed windows with owner and change approval", "Throttle scans and use safe checks", "Place scanners inside segments; check coverage", "Scan more often where risk and sensitivity are higher")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Why place a scanner inside each network segment?", ["Firewalls between zones block or filter probes", "Scanners can only reach one subnet at a time", "It lets each zone use a different plug-in set", "It removes the need for scan credentials"], 0, "Scanning across firewalls gives incomplete results."),
       AQ("Which step MOST reduces the risk of a scan crashing a legacy application?", ["Using safe checks and throttling", "Scanning only at lunchtime peaks", "Adding more scanner appliances", "Scanning with domain admin rights"], 0, "Lower intensity reduces impact."),
       AQ("Why inform the SOC about scheduled scans?", ["So scan traffic isn't mistaken for an attack", "So the SOC can pause its scan detections", "So the SOC can fix findings during the scan", "So the SOC can approve the change ticket"], 0, "Expected scans shouldn't trigger incident response. Detections for scanning should stay on, since attackers scan too."),
       AQ("Which assets should generally be scanned MOST often?", ["Internet-facing and critical systems", "Internal file servers with backups", "Developer workstations in the lab", "Systems behind the internal firewall"], 0, "Higher exposure and criticality mean more frequent scanning."),
       AQ("A scan shows zero hosts in a segment known to have 40 servers. What should the analyst conclude?", ["The scan had a coverage problem", "The segment has no vulnerabilities", "The servers were decommissioned", "The scanner found only patched hosts"], 0, "Missing hosts mean the scan couldn't see them."))],
    "80% passes.")]}

L3 = {"id": "m09-l3", "module": "m09", "n": 3, "obj": ["2.1"],
 "subs": ["Scan: internal vs external", "Scan: credentialed vs non-credentialed", "Scan: agent vs agentless"],
 "title": "Internal, external, credentialed and agent scans", "minutes": 40,
 "sources": [OBJ, "NIST SP 800-115", "Tenable and Greenbone OpenVAS documentation: authenticated scanning concepts"],
 "slides": [
  S("intro", "Introduction", "Different viewpoints, different findings", [
    P("Two scans of the same web server disagree. The external scan finds one issue: an old TLS version. The internal credentialed scan finds 47: missing OS patches, an outdated Java runtime and weak local settings. Both are correct. They see the server from different viewpoints."),
    C("must", "Scan type decides what you see: external scans show the attacker's internet view; internal and credentialed scans show depth; agents cover devices scanners can't reach.", "Choosing the right mix gives both breadth and depth.")],
    "Ask which scan an internet attacker effectively runs."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Compare internal and external scans", "Compare credentialed and non-credentialed scans", "Compare agent-based and agentless scanning", "Choose a scan type for a given goal")],
    "Objective 2.1 lists these scan types."),
  S("types", "Conceptual explanation", "Three pairs to compare", [
    T(["", "Option A", "Option B"],
      ["Viewpoint", "External: from the internet, shows exposure to outside attackers", "Internal: from inside, shows what an insider or intruder could reach"],
      ["Access", "Non-credentialed: probes from the network, attacker's unauthenticated view", "Credentialed: logs in to read installed software, patches and settings"],
      ["Method", "Agentless: network scanner reaches the host", "Agent-based: software on the host reports findings"]),
    C("remember", "Credentialed scans find more and have fewer false positives, because they read versions directly instead of guessing from banners.", "This is one of the most tested scanning facts.")],
    "Have the learner match each type to a goal."),
  S("cred", "Visual diagram", "Credentialed vs non-credentialed", [
    DIAG(SVG("Credentialed vs non-credentialed", 640, 190, [
      ("non", 10, 40, 300, 110, "Non-credentialed", "Banners, open ports, guesses"),
      ("cred", 330, 40, 300, 110, "Credentialed", "Installed versions, patches, configs", True)]), {
      "non": "Sees only what the network exposes: open ports, banners and responses. It may guess a version from a banner, leading to false positives (backported patches) and false negatives (local software never seen). It shows what an unauthenticated attacker sees.",
      "cred": "Logs in (SSH for Linux, SMB/WMI for Windows) with a dedicated scan account to read package lists, registry, file versions and settings. It finds missing patches and configuration issues accurately. The scan account must be protected, least-privileged where possible, and monitored."}),
    C("warn", "Scan credentials are high-value targets. Store them in a vault, limit where they can log on, and alert on use from anywhere but the scanners.", "A stolen scan account can reach every host.")],
    "Tap each side."),
  S("agent", "Technical explanation", "Agent vs agentless", [
    T(["", "Agent-based", "Agentless (network)"],
      ["Coverage", "Devices anywhere, including remote laptops", "Devices reachable on the network at scan time"],
      ["Network load", "Low; results are small uploads", "Higher; probes cross the network"],
      ["Freshness", "Near-continuous assessment", "Point in time"],
      ["Effort", "Deploy and maintain agents", "No installation"],
      ["Blind spots", "Devices that can't run agents: printers, appliances, OT", "Offline or unreachable hosts; firewalled ports"]),
    C("tip", "Most organizations combine both: agents for laptops and servers, network scans for devices that can't run agents and to see the network view.", "Neither method covers everything alone.")],
    "Ask which method fits a mostly remote workforce."),
  S("demo", "Instructor demonstration", "Watch: choosing scans for a goal", [
    DEMO(("Goal 1", "'What can attackers on the internet see?' External, non-credentialed scan of public IP ranges."),
         ("Goal 2", "'Which servers are missing patches?' Internal credentialed scan, or agents."),
         ("Goal 3", "'Are remote laptops patched?' Agent-based scanning."),
         ("Goal 4", "'Are printers and cameras vulnerable?' Agentless network scan with safe checks."),
         ("Goal 5", "'Do configs meet our baseline?' Credentialed compliance scan (Lesson 5).")),
    C("exam", "Match the scan type to the question being asked; the BEST answer is the type that gives that view.", "Scenario questions are built around goals like these.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: pick the scan", [
    CHK("c1", "A non-credentialed scan reports an Apache vulnerability, but the admin says the patch was backported by the Linux vendor without changing the version banner. Which scan would BEST resolve this?",
        ["A repeat non-credentialed scan using more plug-ins", "A credentialed scan reading installed packages", "An external scan of the server from the internet", "A web application scan of the Apache site"], 1,
        ["It would still rely on the banner.", "Correct. Reading the package version shows whether the fix is installed.", "An external scan sees the same banner.", "A web app scan tests the site's code, not the installed server package version."],
        "How can the scanner see what's actually installed?",
        [("Most staff work remotely and rarely connect to the office network. Which approach BEST keeps their laptops assessed?",
          ["Agent-based scanning", "Weekly internal network scans", "External scans of the office IPs", "Passive monitoring at the office"], 0,
          ["Correct. Agents report wherever the device is.", "Remote laptops won't be on the office network.", "External scans of the office don't see laptops at home.", "Passive office monitoring doesn't see remote devices."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Scan type traps", [
    C("mistake", "'External scans are enough.' They miss everything an attacker could reach after getting in.", "Internal scans show post-compromise exposure."),
    C("mistake", "'Credentialed scans are riskier for the hosts.' They often probe less aggressively because they read data directly.", "The main risk is protecting the credentials."),
    C("mistake", "'Agents replace network scans.' Many devices can't run agents.", "Use both.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("External (attacker's internet view) vs internal (inside view)", "Credentialed: more accurate, fewer false positives; protect the account", "Agent (anywhere, continuous) vs agentless (reachable, point in time)", "Combining types for coverage"),
    C("exam", "When a scenario mentions false positives from banner-based detection, the fix is credentialed scanning.", "This pairing appears often.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("External shows exposure; internal shows reach after entry", "Credentialed scans see installed software and settings", "Agents cover remote and roaming devices", "Combine methods and protect scan credentials")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which scan type BEST shows what an internet attacker can see?", ["External non-credentialed", "Internal credentialed", "Agent-based", "Configuration compliance"], 0, "It mirrors an outside attacker's view."),
       AQ("Why do credentialed scans produce fewer false positives?", ["They read installed versions directly", "They scan fewer ports on each host", "They use more plug-ins than other scans", "They skip checks that need banners"], 0, "Direct reads avoid banner guessing."),
       AQ("What is the main security risk of credentialed scanning?", ["Misuse of the scan account's credentials", "Crashing hosts with authenticated checks", "Missing issues that banners would reveal", "Locking out users during the scan window"], 0, "The account can log on to many systems."),
       AQ("Which devices are typically covered by agentless rather than agent scans?", ["Printers and network appliances", "Remote Windows 11 laptops", "Developers' macOS laptops", "Cloud Linux virtual machines"], 0, "Appliances usually can't run agents."),
       AQ("Which scan gives near-continuous assessment with low network load?", ["Agent-based scanning", "Quarterly external scans", "Manual Nmap sweeps", "Passive DNS lookups"], 0, "Agents report changes continuously."))],
    "80% passes.")]}

L4 = {"id": "m09-l4", "module": "m09", "n": 4, "obj": ["2.1"], "subs": ["Scan: passive vs active"],
 "title": "Passive scanning and fragile systems", "minutes": 35,
 "sources": [OBJ, "NIST SP 800-82 Rev. 3 (OT security: passive monitoring)", "FDA and medical device security guidance (coordinated testing)", "NIST SP 800-115"],
 "slides": [
  S("intro", "Introduction", "Some systems can't take a punch", [
    P("A hospital scans its network and an infusion pump management server reboots mid-shift. In a factory, a scan makes a PLC stop responding until it's power-cycled. Some systems are too fragile, too old or too important for normal active scanning."),
    P("Passive scanning watches traffic instead of sending probes, finding assets and many vulnerabilities without touching the devices."),
    C("must", "Active scanning sends probes and may disrupt fragile systems; passive scanning only listens. Use passive methods, or carefully controlled active scans, for fragile and safety-critical assets.", "Choosing the wrong method can cause real-world harm.")],
    "Ask which devices in the learner's environment might be fragile."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Compare active and passive scanning", "Identify fragile and sensitive systems", "Choose safe assessment methods for them", "Describe the limits of passive scanning")],
    "Objective 2.1 lists passive vs active scanning."),
  S("compare", "Visual diagram", "Active vs passive", [
    DIAG(SVG("Active vs passive scanning", 640, 190, [
      ("active", 10, 40, 300, 110, "Active scanning", "Sends probes, asks questions"),
      ("passive", 330, 40, 300, 110, "Passive scanning", "Listens to existing traffic", True)]), {
      "active": "Sends packets and requests to hosts and analyzes the responses. Thorough and fast, finds closed-door issues, but generates load and can crash fragile services. Examples: Nessus, OpenVAS, Nmap scans.",
      "passive": "Monitors traffic from a SPAN or TAP and identifies hosts, operating systems, services and vulnerable versions from what they already send. No impact on devices, works continuously, but only sees what's communicated: silent services and local software stay invisible."}),
    C("compare", "Passive = safe and continuous but limited to observed traffic. Active = thorough but adds load and risk.", "Expect questions asking which fits a fragile environment.")],
    "Tap each side."),
  S("fragile", "Technical explanation", "Fragile and sensitive systems", [
    T(["System", "Why fragile", "Safer approach"],
      ["OT controllers (PLCs, RTUs)", "Limited CPUs and old network stacks; safety impact", "Passive monitoring; vendor-approved scans in outages"],
      ["Medical devices", "Patient safety; regulated software that can't be changed easily", "Passive monitoring; coordinate with clinical engineering and vendors"],
      ["Legacy servers and middleware", "Unsupported software that fails under unusual input", "Safe checks, throttling, maintenance windows"],
      ["Printers, cameras, IoT", "Weak firmware; may crash or print garbage", "Light discovery scans; exclude intrusive checks"]),
    C("tip", "Test scan policies against a spare or lab copy of the device first when one is available.", "A test crash is far cheaper than a production one.")],
    "Ask what 'safe checks' means in a scanner. (Skips checks likely to crash services.)"),
  S("demo", "Instructor demonstration", "Watch: assessing a plant network", [
    DEMO(("Constraint", "The plant manager forbids active scanning of the control network during production."),
         ("Passive", "A passive sensor on a SPAN port identifies 64 devices, their models and firmware versions from Modbus and EtherNet/IP traffic."),
         ("Match", "Firmware versions are matched to vendor advisories; three PLCs run firmware with a published remote vulnerability."),
         ("Plan", "Compensating controls (segmentation rules, monitoring) now; firmware updates scheduled for the annual shutdown with the vendor."),
         ("Verify", "During the shutdown, a vendor-approved active scan confirms the fix.")),
    C("real", "In OT, vulnerability management is often 'identify passively, mitigate with segmentation, patch at planned outages'.", "Uptime and safety drive the schedule.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: method choice", [
    CHK("c1", "A hospital needs to identify vulnerable software on networked medical devices without affecting patient care. Which approach is BEST?",
        ["A full active scan during the quiet day shift", "Passive monitoring of the devices' traffic", "A credentialed scan using shared admin accounts", "An external scan of the hospital's public IPs"], 1,
        ["Active scans risk disrupting devices during care.", "Correct. Passive monitoring identifies devices and versions without touching them.", "Credentialed access may not be supported and still sends traffic to the devices.", "Medical devices shouldn't be internet-reachable; an external scan won't see them."],
        "Which method doesn't touch the devices?",
        [("What is the MAIN limitation of passive scanning?",
          ["It only sees what devices already send", "It crashes fragile devices more often", "It needs credentials on every target host", "It only works on unencrypted traffic"], 0,
          ["Correct. Silent services and local software stay invisible.", "Passive scanning sends nothing, so it doesn't crash devices.", "No credentials are needed.", "It works on any traffic it can observe."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Method traps", [
    C("mistake", "'Passive scanning finds everything active scanning does.' It misses anything not visible in traffic.", "Use it where active scanning isn't safe, knowing its limits."),
    C("mistake", "'Fragile systems can just be excluded.' Excluded systems still have vulnerabilities.", "Assess them differently, don't ignore them."),
    C("mistake", "'Safe checks make any scan safe.' They reduce risk but don't remove it for very fragile devices.", "Test and coordinate.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Active (probes, thorough, risky) vs passive (listens, safe, limited)", "Fragile systems: OT, medical, legacy, IoT", "Safe checks, throttling, vendor-approved policies, maintenance windows", "Compensating controls when patching must wait"),
    C("exam", "For OT or medical networks, the BEST scanning answer is almost always passive monitoring or a carefully coordinated active scan.", "Safety and availability lead.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Active scans probe; passive scans listen", "Fragile systems need passive or controlled methods", "Test policies and coordinate with owners and vendors", "Mitigate with segmentation until patching is possible")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which scanning method sends no traffic to target devices?", ["Passive scanning", "Credentialed scanning", "Agentless scanning", "Discovery scanning"], 0, "Passive scanning only observes."),
       AQ("Which environment MOST needs passive or tightly controlled scanning?", ["An OT network running a chemical process", "A standard office workstation VLAN", "A developer test environment with VMs", "A guest Wi-Fi network for visitors"], 0, "OT failures can have safety impact."),
       AQ("What does enabling 'safe checks' in a scanner do?", ["Skips checks likely to crash services", "Encrypts the scan traffic end to end", "Runs checks with admin credentials", "Limits scans to internet-facing hosts"], 0, "Safe checks avoid known-disruptive tests."),
       AQ("How can a passive sensor identify a vulnerable device?", ["By matching observed versions to advisories", "By logging in and reading installed patches", "By sending exploit code and watching", "By querying the device's MDM agent"], 0, "Versions seen in traffic are matched to known issues."),
       AQ("A PLC's vulnerability can't be patched until the annual shutdown. What should happen now?", ["Apply compensating controls such as segmentation", "Scan it actively each week to track the risk", "Record the risk and wait for the shutdown", "Ask the vendor for an emergency hotfix now"], 0, "Compensating controls reduce risk until patching. Active scans risk disruption, waiting leaves the risk unmanaged, and emergency fixes still need a safe outage."))],
    "80% passes.")]}

L5 = {"id": "m09-l5", "module": "m09", "n": 5, "obj": ["2.1"],
 "subs": ["Baseline scanning: PCI DSS / CIS / ISO 27000", "Planning: regulatory requirements"],
 "title": "Baselines and regulatory scanning", "minutes": 40,
 "sources": [OBJ, "PCI DSS v4.0, Requirement 11.3 (internal and external vulnerability scans)", "CIS Benchmarks (cisecurity.org)", "ISO/IEC 27001:2022 and 27002:2022 (control 8.8, management of technical vulnerabilities)", "NIST SCAP (Security Content Automation Protocol)"],
 "slides": [
  S("intro", "Introduction", "Patched isn't the same as secure", [
    P("A server has every patch installed, but SMBv1 is enabled, the guest account is active and password complexity is off. A vulnerability scan focused on missing patches may show it as clean. A configuration baseline scan shows it fails 40 checks."),
    P("Regulations and standards also require scanning on specific schedules, with specific evidence."),
    C("must", "Vulnerability scans find known flaws; baseline (compliance) scans check settings against a secure standard. Both are needed, and regulations may set their frequency.", "Misconfiguration is as dangerous as missing patches.")],
    "Ask: which do you think causes more breaches, missing patches or bad settings?"),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Explain configuration baselines such as CIS Benchmarks", "Describe how compliance scans check baselines", "Recall PCI DSS scanning requirements", "Describe how ISO 27001 relates to vulnerability management")],
    "Objective 2.1 lists baseline scanning and regulatory requirements."),
  S("baselines", "Conceptual explanation", "Configuration baselines", [
    T(["Baseline", "From", "Notes"],
      ["CIS Benchmarks", "Center for Internet Security", "Consensus secure settings for OSs, cloud and apps; Level 1 (essential, low impact) and Level 2 (stricter, more impact)"],
      ["DISA STIGs", "US Defense Information Systems Agency", "Detailed requirements for US defence systems"],
      ["Vendor baselines", "Microsoft, cloud providers, others", "Recommended settings for their products"],
      ["Internal baseline", "Your organization", "A tailored version of the above, with approved exceptions"]),
    C("tip", "Credentialed compliance scans (often using SCAP content) compare each host's settings with the baseline and report pass or fail per check.", "Compliance scanning needs credentials to read settings.")],
    "Ask what Level 2 might break. (Stricter settings can affect usability.)"),
  S("pci", "Visual diagram", "PCI DSS scanning requirements", [
    DIAG(SVG("PCI DSS 11.3", 640, 190, [
      ("int", 10, 40, 300, 110, "Internal scans (11.3.1)", "Quarterly and after significant change"),
      ("ext", 330, 40, 300, 110, "External scans (11.3.2)", "Quarterly by an ASV, and after change", True)]), {
      "int": "Internal vulnerability scans at least once every three months, plus after significant changes. High-risk and critical findings must be resolved and rescans performed to confirm. PCI DSS v4.0 also requires authenticated internal scanning (11.3.1.2).",
      "ext": "External scans at least once every three months by a PCI SSC Approved Scanning Vendor (ASV), with rescans until a passing result. External scans are also needed after significant changes, and those can be done by qualified personnel."}),
    C("remember", "PCI DSS: internal and external scans at least quarterly and after significant change; external quarterly scans by an ASV; rescan until passing.", "These are the regulatory scanning facts most likely to appear.")],
    "Tap each requirement."),
  S("iso", "Technical explanation", "ISO 27001 and other requirements", [
    UL("ISO/IEC 27001 defines an information security management system (ISMS) that organizations can be certified against; ISO/IEC 27002 gives guidance on its controls",
       "The 2022 control set includes management of technical vulnerabilities (control 8.8): know your assets, get vulnerability information, assess exposure and act in a timely way",
       "Other regimes may set scanning or patching expectations, such as HIPAA's risk analysis requirement or government frameworks; always confirm the exact requirement and evidence needed",
       "Evidence matters: scan reports, remediation tickets, exception approvals and rescan results show auditors the process works"),
    C("compare", "PCI DSS is prescriptive about scan frequency; ISO 27001 requires a managed process but lets the organization set details based on risk.", "Prescriptive vs risk-based is a useful distinction.")],
    "Point out that compliance is a minimum, not a goal."),
  S("demo", "Instructor demonstration", "Watch: a quarterly PCI cycle", [
    DEMO(("Scope", "All systems in the cardholder data environment and connected systems."),
         ("Scan", "Internal authenticated scan finds two high findings; ASV external scan finds TLS 1.0 enabled on the payment page (fail)."),
         ("Fix", "Patch the two servers; disable TLS 1.0 and 1.1 on the web tier."),
         ("Rescan", "Internal rescan clean; ASV rescan passes."),
         ("Evidence", "Reports, tickets, change records and the passing ASV attestation are filed for the assessor.")),
    C("tip", "Schedule the quarterly scan early in the quarter, so there's time to fix and rescan before the deadline.", "Last-minute scans leave no room for remediation.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: requirements", [
    CHK("c1", "Under PCI DSS v4.0, who must perform the quarterly external vulnerability scans?",
        ["Any member of the internal IT team", "A PCI SSC Approved Scanning Vendor", "The organization's external auditor", "The card brand's security team"], 1,
        ["Internal staff can't perform the quarterly external ASV scans.", "Correct. Quarterly external scans must be done by an ASV.", "Auditors assess compliance; they don't run the ASV scans.", "Card brands don't run merchants' scans."],
        "There's a specific approved role.",
        [("A fully patched server fails 40 checks of its hardening standard. Which scan found this?",
          ["A credentialed compliance scan", "A non-credentialed external port scan", "A passive network traffic scan", "An unauthenticated web application scan"], 0,
          ["Correct. Baseline checks read settings with credentials.", "Port scans don't see local settings.", "Passive scans see traffic, not configuration.", "Web app scans test the application, not the OS baseline."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Compliance traps", [
    C("mistake", "'Compliant means secure.' Requirements are minimums and point-in-time.", "Scan and fix based on risk, not just audit dates."),
    C("mistake", "'Patching covers configuration.' Settings like SMBv1 or weak password policy remain after patching.", "Baseline scans are a separate check."),
    C("mistake", "'Apply CIS Level 2 everywhere.' Stricter settings can break applications.", "Choose levels per system and document exceptions.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("CIS Benchmarks (Level 1, Level 2), STIGs, vendor baselines", "Credentialed compliance scans check settings", "PCI DSS 11.3: quarterly internal and external scans, ASV for external, after significant change, rescan until passing", "ISO 27001 (ISMS) and 27002 control 8.8 on technical vulnerabilities"),
    C("exam", "If a question asks which scan satisfies PCI DSS quarterly external requirements, the answer involves an Approved Scanning Vendor.", "This detail is frequently tested.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Baselines define secure settings; compliance scans check them", "Vulnerability and baseline scans are both needed", "PCI DSS: quarterly internal and ASV external scans, plus after change", "ISO 27001 requires a managed vulnerability process; keep evidence")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("How often does PCI DSS require internal vulnerability scans at minimum?", ["Every three months", "Every twelve months", "Every six months", "Every single month"], 0, "At least quarterly, plus after significant changes."),
       AQ("What is a CIS Benchmark?", ["A consensus secure configuration guide", "A list of actively exploited CVEs", "A scoring system for vulnerabilities", "A framework of security control families"], 0, "CIS Benchmarks are configuration baselines."),
       AQ("Which ISO standard can organizations be certified against for an ISMS?", ["ISO/IEC 27001", "ISO/IEC 27002", "ISO 9001", "ISO/IEC 27035"], 0, "27001 is the certifiable ISMS standard; 27002 is guidance."),
       AQ("Why does a compliance scan usually need credentials?", ["To read local configuration settings", "To bypass the host's firewall rules", "To scan faster across slow WAN links", "To satisfy the ASV's scanning rules"], 0, "Settings are read from inside the host."),
       AQ("An ASV external scan fails. What must happen before the quarter ends?", ["Fix the findings and rescan until passing", "Submit the failed report with a fix plan", "Replace it with an internal authenticated scan", "Ask the ASV to mark the findings as accepted"], 0, "PCI DSS requires passing results, so remediate and rescan."))],
    "80% passes.")]}

LESSONS = [L1, L2, L3, L4, L5]
