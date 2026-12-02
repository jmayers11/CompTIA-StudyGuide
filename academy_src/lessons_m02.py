from lib import *

OBJ = "CompTIA CySA+ CS0-004 exam objectives, objective 1.1"

L1 = {"id": "m02-l1", "module": "m02", "n": 1, "obj": ["1.1"], "subs": ["Logging: ingestion"],
 "title": "Log sources and ingestion", "minutes": 40,
 "sources": [OBJ, "NIST SP 800-92, Guide to Computer Security Log Management", "Microsoft Learn: Windows Event Forwarding", "RFC 5424 (Syslog) and RFC 5425 (Syslog over TLS)"],
 "slides": [
  S("intro", "Introduction", "You can't analyze what you never collected", [
    P("During an incident review, a team discovers the attacker logged on to a file server for three days. Nobody noticed, because the file server's logs were never sent to the SIEM. The server had been added after the logging project ended."),
    P("Ingestion is the plumbing that moves logs from where they're created to where analysts can search them. When it fails, detection fails quietly."),
    C("must", "A SIEM only knows about the sources that are actually feeding it. Coverage gaps are invisible unless someone checks for them.", "Missing sources are among the most common reasons incidents go undetected.")],
    "Ask: how would you know if a server stopped sending logs?"),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("List the main log sources a SOC collects", "Compare agent-based and agentless collection", "Explain parsing and normalization", "Spot ingestion problems such as silent sources and dropped events")],
    "Objective 1.1 lists log ingestion under system and network architecture."),
  S("concept", "Conceptual explanation", "The log pipeline", [
    DIAG(SVG("Log ingestion pipeline", 640, 200, [
      ("src", 10, 60, 110, 80, "Sources", "Hosts, devices, cloud"),
      ("collect", 135, 60, 115, 80, "Collect", "Agent, syslog, API"),
      ("transport", 265, 60, 115, 80, "Transport", "TLS, buffer"),
      ("parse", 395, 60, 115, 80, "Parse", "Fields, schema", True),
      ("store", 525, 60, 105, 80, "Store", "Index, search")],
      "M120 100 L135 100 M250 100 L265 100 M380 100 L395 100 M510 100 L525 100"), {
      "src": "Anything that writes events: domain controllers, servers, endpoints, firewalls, proxies, DNS, email gateways, cloud control planes and SaaS apps.",
      "collect": "An agent on the host reads local logs; or the source pushes them (syslog, Windows Event Forwarding); or a collector pulls them from an API (most cloud and SaaS services).",
      "transport": "Logs travel to the collector or SIEM, ideally encrypted (for example syslog over TLS on TCP 6514) and buffered so an outage doesn't lose data.",
      "parse": "Raw text is split into named fields (user, src_ip, action) and mapped to a common schema, so the same query works across vendors. This is normalization.",
      "store": "Parsed events are indexed for search, correlation and retention. Storage tiers and retention periods are covered in Lesson 4."})],
    "Tap each stage. Ask where a failure would be least visible. (Parsing: data arrives but fields are wrong.)"),
  S("sources", "Technical explanation", "What to collect", [
    T(["Source", "What it tells you", "Typical collection"],
      ["Domain controllers", "Logons, Kerberos tickets, account and group changes", "Agent or Windows Event Forwarding"],
      ["Endpoints (EDR, Sysmon)", "Processes, command lines, network connections", "EDR console or agent"],
      ["Firewalls, proxies", "Allowed and blocked connections, URLs", "Syslog"],
      ["DNS servers", "Which hosts looked up which domains", "Agent, syslog or query logging"],
      ["Email gateway", "Senders, attachments, URL clicks", "API or syslog"],
      ["Cloud control plane", "API calls such as new users, keys, policy changes", "API pull or export to storage"],
      ["SaaS / identity provider", "Sign-ins, MFA, app consents", "API pull"]),
    C("tip", "Prioritize sources by the questions they answer during an incident: who logged on, what ran, where it connected, what changed.", "Collecting everything is expensive; collecting the right things is what matters.")],
    "Ask which three sources the learner would onboard first in a small company."),
  S("compare", "Visual diagram", "Agent vs agentless collection", [
    T(["", "Agent-based", "Agentless"],
      ["How", "Software on the host reads and forwards logs", "Host pushes (syslog, WEF) or collector pulls (API, WMI)"],
      ["Strengths", "Rich data, local buffering, filtering at source", "Nothing to install; works on appliances and SaaS"],
      ["Weaknesses", "Deployment and update effort; uses host resources", "Less detail; often UDP or polling gaps"],
      ["Examples", "Splunk Universal Forwarder, Elastic Agent, Winlogbeat", "rsyslog forwarding, Windows Event Forwarding, CloudTrail to S3"]),
    C("compare", "Windows Event Forwarding is agentless: it uses the built-in WinRM service, and events land in the collector's ForwardedEvents log.", "It's a common way to centralize Windows logs without third-party agents.")],
    "Point out that most SOCs mix both approaches."),
  S("demo", "Instructor demonstration", "Watch: forwarding Linux logs", [
    DEMO(("Check the service", "systemctl status rsyslog confirms the local syslog daemon is running."),
         ("Add a forwarding rule", "In /etc/rsyslog.d/50-siem.conf add: *.* @@siem.corp.local:514  (two @ signs mean TCP; one @ means UDP)."),
         ("Restart and test", "systemctl restart rsyslog, then logger -p auth.warning 'ingest test 42' writes a test event."),
         ("Confirm arrival", "Search the SIEM for 'ingest test 42'. If it isn't there, check firewalls, DNS and the collector's listening port."),
         ("Harden it", "Switch to TLS (RFC 5425, usually TCP 6514) and enable a disk-assisted queue so events survive a network outage.")),
    C("cmd", "logger sends a test message into syslog. It's the quickest way to prove a forwarding path works end to end.", "Testing with a known message saves guesswork when troubleshooting ingestion.")],
    "If the learner has a Linux VM, they can try this safely."),
  S("check1", "Knowledge checkpoint", "Checkpoint: pick the method", [
    CHK("c1", "A SOC needs sign-in logs from a cloud identity provider that offers no syslog output and doesn't allow agents. Which collection method fits BEST?",
        ["Install an agent on the provider's servers", "Pull the logs from the provider's API on a schedule", "Ask users to email their sign-in history", "Mirror the provider's network traffic to a sensor"], 1,
        ["You don't control SaaS servers, so you can't install agents on them.", "Correct. API pulls are the normal way to ingest SaaS and cloud logs.", "Manual reporting isn't reliable or complete.", "You can't capture traffic inside a provider's network."],
        "Think about what a SaaS provider actually lets you access.",
        [("Firewall logs are sent with syslog over UDP. During busy periods, some events are missing in the SIEM. What is the MOST likely cause?",
          ["UDP doesn't guarantee delivery, so packets can drop", "The firewall encrypts its logs during peak periods", "The SIEM only indexes events sent in JSON format", "Syslog can't carry firewall traffic event fields"], 0,
          ["Correct. UDP has no acknowledgment or retransmission; switch to TCP or TLS with buffering.", "Firewalls don't switch encryption on under load, and it wouldn't cause random gaps.", "A format problem would affect all events, not just busy periods.", "Syslog is the usual transport for firewall logs."])])],
    "Both questions are common ingestion decisions."),
  S("practice", "Practical application", "Normalization in action", [
    LOG("Firewall A:  2026-11-30 14:02:11 deny src=10.1.4.22 dst=198.51.100.9 dport=4444",
        "Firewall B:  Nov 30 14:02:11 fw2 action:blocked from 10.1.4.22 to 198.51.100.9:4444",
        "Normalized:  {time: 2026-11-30T14:02:11Z, action: block, src_ip: 10.1.4.22, dst_ip: 198.51.100.9, dst_port: 4444}"),
    P("Two vendors describe the same event differently. After normalization, one query (action=block AND dst_port=4444) finds both. Common schemas include the Elastic Common Schema and the Open Cybersecurity Schema Framework (OCSF)."),
    C("mistake", "A parser that fails silently leaves events in the SIEM with empty fields. Searches on those fields then miss them.", "Check parsing health, not just event counts.")],
    "Ask the learner what would happen to a correlation rule if src_ip failed to parse."),
  S("misconceptions", "Common misconceptions", "Ingestion myths", [
    C("mistake", "'If events arrive, ingestion is fine.' Wrong time zones, failed parsing and truncated messages can all break analysis.", "Quality matters as much as volume."),
    C("mistake", "'A quiet source is a safe source.' A server that stops sending logs may have failed, been reconfigured, or had logging turned off by an attacker.", "Alert on sources that go silent."),
    C("mistake", "'Collect everything.' Unfiltered debug logs can drown important events and raise licensing costs.", "Choose sources and levels deliberately (Lesson 2).")],
    "Ask which myth seems most dangerous."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Choosing a collection method for a given source (agent, syslog, API)", "Recognizing ingestion gaps as the reason an attack went unseen", "Knowing that normalization lets one query work across vendors", "Preferring reliable, encrypted transport for logs"),
    C("exam", "If a scenario says an attack wasn't detected and the logs 'were never forwarded' or 'the source wasn't onboarded', the fix is ingestion coverage, not a new detection rule.", "Matching the fix to the actual failure is what the BEST answer requires.")],
    "Keep it short."),
  S("scenario", "Scenario-based exercise", "Order the onboarding steps", [
    ORD("o1", "A new web server must be added to the SIEM. Arrange the onboarding steps in a sensible order.",
        ["Decide which logs the server must provide and at what level", "Configure the agent or syslog forwarding on the server", "Send a test event and confirm it arrives", "Verify the fields parse into the right schema", "Add the server to source-health monitoring"],
        [0, 1, 2, 3, 4], "Decide what you need, configure collection, prove delivery, prove parsing, then monitor so you notice if it stops.",
        "Start with requirements; end with ongoing monitoring.")],
    "Ask why monitoring belongs at the end."),
  S("summary", "Lesson summary", "Summary", [
    UL("Pipeline: sources, collection, transport, parsing, storage", "Agents give rich data; agentless suits appliances and SaaS", "Normalization maps vendor formats to a common schema", "Watch for silent sources, dropped UDP events and parsing failures")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("What does normalization do in a SIEM?", ["Encrypts log files at rest in the SIEM", "Maps vendor formats to common field names", "Removes duplicate events from the index", "Compresses older logs for cheaper storage"], 1, "Normalization gives events consistent fields so queries work across sources."),
       AQ("Which rsyslog forwarding line sends all events over TCP?", ["*.* @siem:514", "*.* @@siem:514", "*.* tcp://siem:514", "*.* >siem:514"], 1, "Two @ signs mean TCP; a single @ means UDP."),
       AQ("Which method is MOST appropriate for collecting SaaS audit logs?", ["A host agent on the vendor's servers", "Packet capture at the SaaS provider", "Scheduled API pulls by a collector", "Manual CSV exports once a year"], 2, "SaaS providers expose logs through APIs."),
       AQ("A domain controller stopped sending logs two days ago and no one noticed. Which control would have caught it?", ["A longer retention period for DC logs", "Monitoring that alerts on silent sources", "A higher severity on DC logon alerts", "A correlation rule for failed DC logons"], 1, "Monitoring for silent sources detects ingestion failures."),
       AQ("Which transport gives syslog both reliable delivery and encryption?", ["Syslog over UDP 514 with a larger buffer", "Syslog over TCP 514 without TLS", "HTTP uploads to the SIEM's web port", "Syslog over TLS, usually TCP 6514"], 3, "RFC 5425 defines syslog over TLS; TCP adds reliable delivery."))],
    "80% passes.")]}

L2 = {"id": "m02-l2", "module": "m02", "n": 2, "obj": ["1.1"], "subs": ["Logging: configuration"],
 "title": "Logging configuration and verbosity", "minutes": 40,
 "sources": [OBJ, "Microsoft Learn: Advanced security audit policy settings", "Microsoft Learn: Command line process auditing", "Linux audit (auditd) documentation: auditctl, ausearch"],
 "slides": [
  S("intro", "Introduction", "Too little, too much, or just right", [
    P("An analyst investigating ransomware finds 4688 'process created' events, but the command line field is empty. The setting that records it was never switched on. Elsewhere, a web server writes debug logs so fast that the disk fills and logging stops."),
    P("Logging configuration decides which events get written and how much detail they carry. Both too little and too much cause problems."),
    C("must", "Default logging on most systems isn't enough for security investigations. Important events often have to be turned on deliberately.", "Many incident reports note that key evidence was never recorded.")],
    "Ask: what's the cost of logging too little? Too much?"),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Explain log levels and the trade-off between noise and gaps", "Name important Windows audit settings, including command line auditing and PowerShell logging", "Describe how auditd watches files on Linux", "Choose sensible verbosity for a security need")],
    "This builds on Lesson 1's pipeline."),
  S("levels", "Conceptual explanation", "Log levels and the noise-gap trade-off", [
    DIAG(SVG("Verbosity trade-off", 640, 190, [
      ("low", 10, 50, 190, 90, "Too little", "Gaps in evidence"),
      ("right", 225, 50, 190, 90, "Targeted", "Security-relevant events", True),
      ("high", 440, 50, 190, 90, "Too much", "Noise, cost, disk")],
      "M200 95 L225 95 M415 95 L440 95"), {
      "low": "Only errors are logged, or important audit categories are off. Investigators can't tell who did what. Attackers benefit most from this setting.",
      "right": "Security-relevant events are on at enough detail: logons, privilege use, process creation with command lines, account changes and critical file access.",
      "high": "Debug or trace logging everywhere. Important events get buried, storage and SIEM licensing costs rise, and disks can fill until logging stops."}),
    T(["Common level", "Use"], ["ERROR / WARN", "Problems and potential problems"], ["INFO", "Normal significant events; a typical production default"], ["DEBUG / TRACE", "Very detailed; for troubleshooting, usually temporary"]),
    C("tip", "Turn debug logging on for a short, defined window when troubleshooting, then turn it back off.", "Leaving debug on can expose sensitive data in logs as well as creating noise.")],
    "Tap each box. Point out that debug logs sometimes include passwords or tokens."),
  S("windows", "Technical explanation", "Windows audit settings that matter", [
    T(["Setting", "Produces", "Why it matters"],
      ["Audit Logon (Logon/Logoff)", "4624, 4625", "Who signed in, from where, and failures"],
      ["Audit Process Creation (Detailed Tracking)", "4688", "Which programs ran"],
      ["Include command line in process creation events", "Command line field in 4688", "Shows exactly what was run, such as encoded PowerShell"],
      ["Audit User Account Management", "4720, 4722, 4738", "New, enabled and changed accounts"],
      ["Audit Security Group Management", "4728, 4732, 4756", "Members added to privileged groups"],
      ["PowerShell Script Block Logging", "4104 (PowerShell Operational log)", "The script content PowerShell ran, after decoding"]),
    C("remember", "4688 events don't include the command line unless the 'Include command line in process creation events' policy is enabled.", "This setting is a classic gap found during investigations.")],
    "Mention that Advanced Audit Policy settings are configured by Group Policy for consistency."),
  S("linux", "Technical explanation", "Linux: auditd and service logging", [
    LOG("# Watch writes and attribute changes to /etc/passwd, tagged for searching",
        "auditctl -w /etc/passwd -p wa -k passwd_changes",
        "# Make it permanent: add the same rule to /etc/audit/rules.d/security.rules",
        "# Search for events with that tag",
        "ausearch -k passwd_changes -i"),
    P("auditd is the Linux audit framework. Rules can watch files (-w with permissions r, w, x, a) or system calls. SSH logging detail is set in sshd_config with LogLevel; VERBOSE records key fingerprints used for logons."),
    C("cmd", "auditctl -w <file> -p wa -k <tag> watches a file for writes (w) and attribute changes (a); ausearch -k <tag> finds the events.", "File watches on critical files such as /etc/passwd, /etc/shadow and /etc/sudoers are common hardening steps.")],
    "Point out that rules added with auditctl alone are lost at reboot."),
  S("demo", "Instructor demonstration", "Watch: closing a logging gap", [
    DEMO(("The gap", "An investigation finds 4688 events with blank command lines and no PowerShell script content."),
         ("Policy 1", "In Group Policy enable Audit Process Creation (Success) under Advanced Audit Policy > Detailed Tracking."),
         ("Policy 2", "Enable Administrative Templates > System > Audit Process Creation > 'Include command line in process creation events'."),
         ("Policy 3", "Enable Windows Components > Windows PowerShell > 'Turn on PowerShell Script Block Logging'."),
         ("Verify", "On a test host run gpupdate /force, run a harmless command, and confirm 4688 shows the command line and 4104 shows the script block.")),
    C("warn", "Command lines and script blocks can contain secrets typed by admins. Protect access to these logs.", "Better logging can create new sensitive data that needs access control.")],
    "Emphasize testing on one host before rolling out."),
  S("check1", "Knowledge checkpoint", "Checkpoint: find the missing setting", [
    CHK("c1", "4688 events appear in the SIEM, but analysts can't see what arguments were passed to powershell.exe. What should be enabled?",
        ["The Audit Logon subcategory under Logon/Logoff", "The 'Include command line in process creation events' policy", "Debug-level logging for the Security log on each host", "The Audit Process Termination subcategory"], 1,
        ["Logon auditing records sign-ins, not process arguments.", "Correct. That policy adds the command line to 4688.", "The Security log has no debug level; the command line field needs its own policy.", "Process termination (4689) records when processes end, not their arguments."],
        "The event exists; one field is empty. Which setting fills it?",
        [("A Linux administrator wants to know whenever /etc/sudoers is modified. Which command sets that up?",
          ["ausearch -k sudoers -i --start today", "auditctl -w /etc/sudoers -p wa -k sudoers_watch", "chattr +i /etc/sudoers to lock the file", "journalctl -f _COMM=sudo to follow sudo use"], 1,
          ["ausearch searches existing audit events; it doesn't create a watch.", "Correct. This watches the file for writes and attribute changes.", "chattr +i makes the file immutable; it blocks changes but doesn't log attempts.", "journalctl shows sudo being used, not changes to the sudoers file itself."])])],
    "Both versions practise matching a gap to its setting."),
  S("practice", "Practical application", "Choose the level", [
    T(["Situation", "Sensible choice"],
      ["Production web app, normal operations", "INFO, plus security events such as authentication failures"],
      ["Troubleshooting a failing integration", "DEBUG on that component for a set window, then revert"],
      ["Domain controllers", "Detailed audit of logons, Kerberos, account and group changes"],
      ["Endpoints in a high-risk department", "Process creation with command lines, PowerShell logging, EDR telemetry"]),
    C("pbq", "A PBQ may ask which settings to enable to detect a described attack. Map each attack step to the event it would produce, then pick the settings that create those events.", "Working back from the evidence you need avoids picking settings at random.")],
    "Ask the learner to justify one row."),
  S("misconceptions", "Common misconceptions", "Configuration traps", [
    C("mistake", "'Auditing is on by default.' Many important subcategories, and the command line field, are off by default.", "Assume nothing; verify the effective policy."),
    C("mistake", "'More verbose is always safer.' Excess logging hides signals and can crash services when disks fill.", "Targeted logging beats maximum logging."),
    C("mistake", "'auditctl rules are permanent.' They're lost on reboot unless saved in /etc/audit/rules.d.", "Temporary rules create gaps after maintenance.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Picking the logging change that would have captured missing evidence", "Knowing the trade-off between verbosity, noise and cost", "Recognizing 4688 command line auditing and PowerShell 4104 logging", "Recognizing auditd file watches"),
    C("exam", "When a scenario says 'the analyst could not determine what was executed', look for an answer that enables process command line or script logging.", "The question is about configuration, so the fix is a logging setting.")],
    "Keep it short."),
  S("scenario", "Scenario-based exercise", "Your turn: map evidence to settings", [
    CHK("c2", "After a breach, investigators couldn't tell which user added an account to Domain Admins. Which audit setting would have captured it?",
        ["Audit Security Group Management", "Audit Sensitive Privilege Use", "Audit Process Creation events", "Audit Special Logon events"], 0,
        ["Correct. Group membership changes such as 4728 and 4732 come from this subcategory.", "Privilege use records when rights are exercised, not who changed group membership.", "Process creation shows programs, not directory changes.", "Special Logon (4672) records privileged logons, not membership changes."],
        "Which subcategory covers changes to group membership?")],
    "Links to Module 3 on identity."),
  S("summary", "Lesson summary", "Summary", [
    UL("Too little logging creates gaps; too much creates noise, cost and outages", "Windows: enable process creation with command lines, PowerShell script block logging, account and group auditing", "Linux: use auditd watches saved in rules.d; set service log levels deliberately", "Use debug logging briefly and protect logs that may contain secrets")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which Event ID records PowerShell script block content?", ["4688", "4624", "4104", "1102"], 2, "4104 in the PowerShell Operational log holds script block text."),
       AQ("What is the MAIN risk of leaving debug logging on in production?", ["It disables encryption for log transport", "Noise, cost and possible exposure of secrets", "It stops the service's time synchronization", "It overwrites the host's audit policy settings"], 1, "Debug logs are noisy, costly and may record secrets."),
       AQ("Which auditctl permission flags watch for writes and attribute changes?", ["-p rx", "-p wa", "-p x", "-p r"], 1, "w is write and a is attribute change."),
       AQ("Where should auditd rules be stored so they survive a reboot?", ["/tmp/audit.rules", "/etc/audit/rules.d/", "/var/log/audit/", "/home/root/.auditrc"], 1, "Rules in /etc/audit/rules.d are loaded at boot."),
       AQ("Analysts see 4688 events with empty command lines. What is the BEST fix?", ["Enable command line inclusion for 4688 events", "Raise the severity of process creation alerts", "Extend SIEM retention for process events", "Enable Audit Process Termination on all hosts"], 0, "The policy adds command lines to 4688 events."))],
    "80% passes.")]}

L3 = {"id": "m02-l3", "module": "m02", "n": 3, "obj": ["1.1"], "subs": ["Logging: time synchronization"],
 "title": "Time synchronization and normalization", "minutes": 35,
 "sources": [OBJ, "RFC 5905, Network Time Protocol Version 4", "Microsoft Learn: How the Windows Time service works", "Microsoft Learn: Maximum tolerance for computer clock synchronization (Kerberos policy)"],
 "slides": [
  S("intro", "Introduction", "When the timeline doesn't make sense", [
    P("An analyst builds a timeline: the firewall shows a download at 14:05, but the endpoint shows the malware running at 14:01, four minutes before it arrived. The endpoint's clock was wrong."),
    P("Correlation depends on time. If clocks drift or time zones are mixed, events appear in the wrong order and correlation rules miss matches."),
    C("must", "Synchronize every system to a trusted time source and store timestamps in UTC.", "Accurate, consistent time is a precondition for timelines, correlation and legal evidence.")],
    "Ask: what else breaks when clocks are wrong? (Authentication, certificates, scheduled jobs.)"),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Explain how NTP and its stratum hierarchy work", "Describe the Windows domain time hierarchy", "Explain why Kerberos fails when clocks drift", "Normalize timestamps from mixed sources")],
    "Objective 1.1 lists time synchronization under logging."),
  S("ntp", "Conceptual explanation", "The NTP hierarchy", [
    DIAG(SVG("NTP stratum hierarchy", 640, 230, [
      ("s0", 245, 10, 150, 55, "Stratum 0", "Atomic clock, GPS"),
      ("s1", 245, 85, 150, 55, "Stratum 1", "Directly attached server", True),
      ("s2", 110, 160, 150, 55, "Stratum 2", "Syncs from stratum 1"),
      ("s3", 380, 160, 150, 55, "Stratum 3", "Your servers and clients")],
      "M320 65 L320 85 M300 140 L185 160 M340 140 L455 160 M260 187 L380 187"), {
      "s0": "Reference clocks such as GPS receivers and atomic clocks. They aren't on the network themselves.",
      "s1": "Servers directly connected to a stratum 0 clock. They're the most accurate network time sources.",
      "s2": "Servers that sync from stratum 1. Many organizations run internal time servers at this level.",
      "s3": "Each hop adds one to the stratum. Clients typically sync from internal servers. Stratum 16 means unsynchronized."}),
    C("remember", "NTP uses UDP port 123. A lower stratum number means closer to the reference clock.", "Port and stratum facts are common recall items.")],
    "Tap each level."),
  S("windows", "Technical explanation", "Windows and Kerberos", [
    UL("Domain members sync time from a domain controller; DCs sync up the hierarchy", "The PDC emulator in the forest root domain is the authoritative time source; configure it to use a reliable external NTP source", "Kerberos rejects tickets when clocks differ by more than the allowed skew, 5 minutes by default"),
    LOG("w32tm /query /status        # current source, stratum and last sync",
        "w32tm /resync               # force a resync",
        "timedatectl                 # Linux: shows whether NTP sync is active",
        "chronyc tracking            # Linux (chrony): offset from the time source"),
    C("cmd", "w32tm /query /status on Windows and chronyc tracking on Linux show where a system gets its time and how far off it is.", "Checking sync status is a first step when timelines or Kerberos logons look wrong.")],
    "Mention that VMs can drift after being paused or restored from snapshot."),
  S("normalize", "Visual diagram", "Normalizing mixed timestamps", [
    T(["Source", "Raw timestamp", "Normalized (UTC)"],
      ["Firewall (UTC)", "2026-11-30 19:05:00", "2026-11-30T19:05:00Z"],
      ["Windows host (EST, UTC-5)", "11/30/2026 2:05:30 PM", "2026-11-30T19:05:30Z"],
      ["Linux syslog (no zone, host set to UTC+1)", "Nov 30 20:06:10", "2026-11-30T19:06:10Z"]),
    P("After conversion the order is clear: firewall at 19:05:00, Windows 30 seconds later, Linux 70 seconds after that. Before conversion they appear hours apart."),
    C("mistake", "Older syslog (RFC 3164) timestamps have no year and no time zone. The collector has to assume them, and a wrong assumption shifts every event.", "Prefer RFC 5424 or ISO 8601 timestamps with an explicit offset.")],
    "Have the learner convert one timestamp themselves."),
  S("demo", "Instructor demonstration", "Watch: fixing a Kerberos failure", [
    DEMO(("Symptom", "Users on one branch server get logon failures; the DC logs Kerberos pre-authentication failures (4771) for that server."),
         ("Check time", "w32tm /query /status on the server shows its source is 'Local CMOS Clock' and it's 9 minutes ahead."),
         ("Cause", "The server was restored from a snapshot and lost its domain time configuration."),
         ("Fix", "w32tm /config /syncfromflags:domhier /update, then w32tm /resync. The offset drops to milliseconds."),
         ("Prevent", "Add an alert for systems whose time source is the local clock or whose offset exceeds a threshold.")),
    C("tip", "If authentication suddenly fails for one system, check its clock before you suspect an attack.", "Clock skew is a common, harmless cause of Kerberos errors.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: time problems", [
    CHK("c1", "Kerberos logons fail on one server whose clock is 8 minutes ahead of the domain controllers. Why?",
        ["Kerberos rejects tickets beyond the allowed skew, 5 minutes by default", "NTP on UDP 123 is blocked, so tickets can't be encrypted", "The server's stratum is too low for Kerberos to trust its clock", "Kerberos needs every host set to the same local time zone"], 0,
        ["Correct. Tickets outside the skew tolerance are rejected.", "Blocked NTP can explain the drift, but tickets fail because of the skew, not encryption.", "A low stratum number means more accurate time, not less trusted time.", "Kerberos compares UTC internally; local time zones don't matter."],
        "What limit does Kerberos put on clock differences?",
        [("Which choice gives the MOST reliable timeline across systems in different time zones?",
          ["Keep each system's local time and convert by hand", "Store timestamps in UTC with synchronized clocks", "Use only the SIEM's ingestion time", "Round all timestamps to the nearest hour"], 1,
          ["Manual conversion is error-prone, especially with daylight saving changes.", "Correct. Synchronized clocks plus UTC remove both drift and zone confusion.", "Ingestion time can lag event time by minutes or hours.", "Rounding destroys the ordering you need."])])],
    "Try both."),
  S("practice", "Practical application", "Event time vs ingestion time", [
    T(["Field", "Meaning", "Use"],
      ["Event time", "When the source says the event happened", "Building the timeline"],
      ["Ingestion time", "When the SIEM received it", "Spotting delays and pipeline problems"]),
    P("A large gap between the two can mean a backlog in the pipeline, a source that buffered events during an outage, or a source with a wrong clock."),
    C("pbq", "In timeline PBQs, sort by event time after normalizing to UTC. Watch for one source that's consistently offset; it usually has a clock problem.", "A consistent offset is the signature of clock drift, not attacker activity.")],
    "Ask the learner what a negative gap (event after ingestion) would mean."),
  S("misconceptions", "Common misconceptions", "Time traps", [
    C("mistake", "'Each server keeps good time by itself.' Hardware clocks drift, and VMs drift more after pauses and restores.", "Every system needs a configured time source."),
    C("mistake", "'Local time is fine if everyone is in one office.' Daylight saving changes still create duplicated or missing hours.", "UTC avoids daylight saving problems entirely."),
    C("warn", "An attacker who can change system time can make logs misleading. Restrict who can change time and monitor for changes (Windows Event ID 4616).", "Time tampering is an anti-forensics technique.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("A timeline that doesn't make sense usually points to time synchronization", "NTP is UDP 123; lower stratum is more accurate", "Kerberos fails when clock skew exceeds the tolerance, 5 minutes by default", "Store and compare timestamps in UTC"),
    C("exam", "If events from different sources 'do not line up' or 'appear out of order', the BEST answer is usually to configure NTP and normalize to UTC.", "The objectives list time synchronization specifically under logging.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Sync all systems to a trusted NTP hierarchy; NTP uses UDP 123", "In Windows domains, time flows from the forest root PDC emulator", "Kerberos fails beyond the allowed skew, 5 minutes by default", "Normalize to UTC and compare event time with ingestion time")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which port and protocol does NTP use?", ["TCP 123", "UDP 123", "UDP 161", "TCP 514"], 1, "NTP runs on UDP port 123."),
       AQ("What does a stratum value of 16 indicate?", ["The most accurate server", "A GPS reference clock", "An unsynchronized clock", "A domain controller"], 2, "Stratum 16 means unsynchronized."),
       AQ("Which system is the authoritative time source in a Windows forest by default?", ["Whichever member server has a GPS clock", "The forest root domain's PDC emulator", "The domain controller holding the RID master role", "The DHCP server that hands out NTP options"], 1, "The PDC emulator in the forest root domain sits at the top of the domain hierarchy."),
       AQ("Endpoint logs show malware running before the firewall saw the download. What is the MOST likely explanation?", ["The firewall's events are delayed by SIEM ingestion", "The endpoint's clock is wrong or its zone wasn't normalized", "The EDR agent sends its events in hourly batches", "The firewall's NTP stratum is higher than the endpoint's"], 1, "Impossible ordering usually means a clock or time zone problem."),
       AQ("Which Windows Event ID records a change to the system time?", ["4616", "4624", "4688", "4720"], 0, "4616 records that the system time was changed."))],
    "80% passes.")]}

L4 = {"id": "m02-l4", "module": "m02", "n": 4, "obj": ["1.1"], "subs": ["Logging: integrity and security", "Logging: retention"],
 "title": "Log integrity, security and retention", "minutes": 40,
 "sources": [OBJ, "NIST SP 800-92, Guide to Computer Security Log Management", "PCI DSS v4.0, Requirement 10.5.1", "AWS documentation: CloudTrail log file integrity validation; S3 Object Lock"],
 "slides": [
  S("intro", "Introduction", "Attackers clean up after themselves", [
    P("After gaining admin rights, an attacker runs wevtutil cl Security to clear the Windows Security log. On a host whose logs exist only locally, that evidence is gone. On a host that forwards logs in real time, the SIEM still holds every event, plus Event ID 1102 recording that the log was cleared."),
    P("Log integrity means logs can't be changed or deleted without detection. Retention means they're kept long enough to be useful."),
    C("must", "Send logs off the host quickly, protect them from changes, and keep them for as long as investigations and regulations require.", "Logs are evidence only if they're complete and trustworthy.")],
    "Ask: why does forwarding in real time help integrity?"),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Describe controls that protect log integrity", "Recognize signs of log tampering", "Explain retention requirements and storage tiers", "Explain how legal hold changes retention")],
    "Objective 1.1 lists log integrity, security and retention."),
  S("controls", "Conceptual explanation", "Layers of log protection", [
    DIAG(SVG("Log protection layers", 640, 210, [
      ("fwd", 10, 30, 145, 70, "Forward fast", "Off the host"),
      ("tls", 170, 30, 145, 70, "Encrypt", "TLS in transit"),
      ("acl", 330, 30, 145, 70, "Restrict", "Least privilege"),
      ("worm", 490, 30, 140, 70, "Immutable", "WORM storage", True),
      ("hash", 170, 125, 145, 70, "Hash and sign", "Detect changes"),
      ("mon", 330, 125, 145, 70, "Monitor", "Clears, gaps")],
      "M155 65 L170 65 M315 65 L330 65 M475 65 L490 65"), {
      "fwd": "Forward events to a central system as soon as they're written, so clearing local logs doesn't destroy the evidence.",
      "tls": "Encrypt logs in transit (for example syslog over TLS) so they can't be read or altered on the network.",
      "acl": "Separate duties: system admins shouldn't be able to delete logs about their own actions on the central log store.",
      "worm": "Write-once, read-many storage, such as S3 Object Lock in compliance mode, prevents deletion or changes until retention expires, even by administrators.",
      "hash": "Hashes and digital signatures prove logs haven't changed. AWS CloudTrail log file integrity validation uses SHA-256 hashes and signed digest files.",
      "mon": "Alert on log clearing (Windows 1102 for the Security log, 104 for other event logs), audit policy changes (4719), stopped services and sources that go silent."})],
    "Tap each layer."),
  S("tamper", "Technical explanation", "Signs of tampering", [
    T(["Sign", "Where you see it"],
      ["Event 1102 'The audit log was cleared'", "Windows Security log"],
      ["Event 104 'The System log file was cleared'", "Windows System log"],
      ["Event 4719 'System audit policy was changed'", "Windows Security log"],
      ["Gaps: no events for a busy server for hours", "SIEM source-health views"],
      ["Truncated or empty files in /var/log; history files emptied or linked to /dev/null", "Linux hosts"],
      ["auditd stopped, or rules removed", "Linux audit log"]),
    C("remember", "1102 means the Security log was cleared, and it records which account did it.", "This Event ID appears often in anti-forensics scenarios.")],
    "Point out that the absence of logs can be evidence."),
  S("retention", "Visual diagram", "Retention and storage tiers", [
    T(["Tier", "Typical use", "Trade-off"],
      ["Hot", "Recent data, fast search in the SIEM", "Fastest and most expensive"],
      ["Warm", "Older data, slower search", "Cheaper, still searchable"],
      ["Cold / archive", "Long-term compliance copies", "Cheapest; slow to restore"]),
    P("Retention periods come from regulations, contracts and the organization's own policy. For example, PCI DSS v4.0 requirement 10.5.1 calls for at least 12 months of audit log history, with at least the most recent three months immediately available for analysis."),
    C("compare", "Retention policy vs legal hold: retention says when data may be deleted; a legal hold suspends deletion for data relevant to litigation or an investigation, whatever the normal schedule says.", "Deleting data under legal hold can carry serious legal consequences.")],
    "Ask what 'immediately available' means in tier terms. (Hot or warm.)"),
  S("demo", "Instructor demonstration", "Watch: investigating a cleared log", [
    DEMO(("Alert", "The SIEM raises 'Security log cleared' (1102) on APP-03 at 03:22. Account: svc_deploy."),
         ("Check the change record", "No maintenance is scheduled, and svc_deploy is a deployment service account that should never clear logs."),
         ("Look before the gap", "The SIEM still holds events forwarded before 03:22: a 4624 Type 3 logon by svc_deploy from an unfamiliar host, then 4720 creating a new account."),
         ("Decide", "True positive: likely anti-forensics after account creation. Escalate, disable svc_deploy and the new account, and preserve the host."),
         ("Lesson", "Because logs were forwarded in real time, clearing the local log didn't remove the evidence.")),
    C("warn", "Treat an unexpected log clear as a likely sign of compromise until proven otherwise.", "Legitimate log clearing is rare and should be documented.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: protect the logs", [
    CHK("c1", "An auditor requires that no one, including administrators, can delete firewall logs for one year. Which control meets this BEST?",
        ["Restrict the log folder with NTFS file permissions", "Store logs in WORM storage with a one-year retention lock", "Encrypt the logs with a key held by the security team", "Hash each log file daily and store the hashes separately"], 1,
        ["Administrators can change file permissions, so this doesn't stop them.", "Correct. WORM storage with a retention lock prevents deletion until the period ends.", "Encryption protects confidentiality; an administrator could still delete the files.", "Hashing detects changes but doesn't stop anyone deleting the logs."],
        "Which control holds even against administrators?",
        [("Which Windows Event ID indicates the Security log was cleared?", ["4625", "4688", "1102", "4616"], 2,
          ["4625 is a failed logon.", "4688 is a new process.", "Correct. 1102 records that the audit log was cleared.", "4616 records a system time change."])])],
    "Try both."),
  S("practice", "Practical application", "Retention decisions", [
    T(["Situation", "Decision"],
      ["Card-processing environment", "Keep at least 12 months of audit logs, 3 months immediately searchable (PCI DSS v4.0, 10.5.1)"],
      ["Litigation notice received", "Place a legal hold on the relevant logs; pause scheduled deletion"],
      ["SIEM hot storage is full", "Move older data to warm or cold tiers rather than deleting it early"],
      ["Debug logs with personal data", "Keep only as long as needed and restrict access"]),
    C("pbq", "In policy PBQs, check each retention choice against the stated requirement and against any legal hold mentioned in the scenario.", "Legal hold overrides normal deletion schedules.")],
    "Ask the learner to explain row 2 in their own words."),
  S("misconceptions", "Common misconceptions", "Integrity and retention traps", [
    C("mistake", "'Admins can be trusted with their own logs.' Separation of duties means the people being audited shouldn't control the audit trail.", "Insiders and attackers with admin rights are exactly who you need logs about."),
    C("mistake", "'Retention means keeping everything forever.' Over-retention adds cost and privacy risk; keep what's required and justified.", "Retention policies set both minimums and maximums."),
    C("mistake", "'Encrypted logs are tamper-proof.' Encryption protects confidentiality; hashing, signing and WORM protect integrity.", "Different controls address different properties.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Choosing WORM or immutable storage when deletion must be prevented", "Recognizing 1102, 104 and 4719 as tampering signs", "Knowing that hashing and signing verify integrity", "Knowing that legal hold overrides retention schedules"),
    C("exam", "If a question asks how to ensure logs can be trusted as evidence, look for central forwarding, hashing or signing, and immutable storage, not just encryption.", "Integrity is the property being tested.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Forward logs off-host quickly and encrypt them in transit", "Restrict access; use WORM storage and hashing to prevent and detect changes", "Watch for 1102, 104, 4719 and silent sources", "Retention follows regulation and policy; legal hold pauses deletion")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which control BEST detects whether archived logs were altered?", ["Encrypting them with AES-256 before archiving", "Comparing them to stored hashes or signed digests", "Moving them to WORM storage after 30 days", "Restricting archive access to the security team"], 1, "Hashes and signatures reveal changes."),
       AQ("What does a legal hold do?", ["Encrypts the data so only legal counsel can read it", "Suspends normal deletion for the relevant data", "Moves the data to hot storage for faster search", "Shortens retention so the data can't be subpoenaed"], 1, "Legal holds preserve data regardless of normal retention schedules."),
       AQ("Under PCI DSS v4.0 requirement 10.5.1, how long must audit log history be retained?", ["90 days, all of it immediately available", "6 months, with 1 month immediately available", "At least 12 months, 3 immediately available", "7 years, with 1 year immediately available"], 2, "At least 12 months, with the most recent three months immediately available."),
       AQ("An attacker clears local logs on a host. What MOST reduces the impact?", ["Real-time forwarding to a central log store", "A larger maximum size for the local log files", "Setting the Security log to archive when full", "Enabling Audit Policy Change on the host"], 0, "Forwarded copies survive local clearing."),
       AQ("Which Event ID records a change to the audit policy?", ["4624", "4719", "4104", "4728"], 1, "4719 records that system audit policy was changed."))],
    "80% passes.")]}

L5 = {"id": "m02-l5", "module": "m02", "n": 5, "obj": ["1.1"], "subs": ["Logging: ingestion", "OS: file structure / critical files"],
 "title": "Windows, Linux and cloud log formats", "minutes": 45,
 "sources": [OBJ, "Microsoft Learn: wevtutil and Get-WinEvent", "RFC 5424 and RFC 3164 (syslog)", "AWS CloudTrail User Guide", "Microsoft Learn: Azure Monitor activity log", "Google Cloud: Cloud Audit Logs overview"],
 "slides": [
  S("intro", "Introduction", "Where the logs live", [
    P("During an incident you may not have a SIEM search for every system. You might be on a Linux server over SSH, reviewing a Windows host's exported .evtx files, or pulling cloud audit records from a console. Knowing where each platform keeps its logs, and how to query them, saves time."),
    C("must", "Know the default log locations and the main query tool for Windows, Linux and the major cloud platforms.", "Investigations often start before logs are in a central tool.")],
    "Ask which platform the learner is least comfortable with."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Find and query Windows event logs", "Find authentication and system logs on Debian- and Red Hat-based Linux", "Read syslog priority and severity", "Describe what cloud audit logs record by default and what has to be enabled")],
    "This lesson ties together the module."),
  S("windows", "Technical explanation", "Windows event logs", [
    UL("Location: %SystemRoot%\\System32\\winevt\\Logs\\ as .evtx files (Security.evtx, System.evtx, Application.evtx)", "Other useful logs: Microsoft-Windows-Sysmon/Operational, Microsoft-Windows-PowerShell/Operational, Windows PowerShell"),
    LOG("Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4625} -MaxEvents 20",
        "wevtutil qe Security /q:\"*[System[(EventID=4625)]]\" /c:20 /f:text",
        "wevtutil epl Security C:\\cases\\APP-03_Security.evtx      # export for analysis"),
    C("cmd", "Get-WinEvent with -FilterHashtable filters by log name and Event ID quickly; wevtutil epl exports a log file for offline analysis.", "Filtering and exporting are the two most common hands-on tasks with Windows logs.")],
    "If the learner has Windows, try the Get-WinEvent line on their own machine."),
  S("linux", "Technical explanation", "Linux logs", [
    T(["Purpose", "Debian / Ubuntu", "RHEL / CentOS / Fedora"],
      ["Authentication (SSH, sudo)", "/var/log/auth.log", "/var/log/secure"],
      ["General system messages", "/var/log/syslog", "/var/log/messages"],
      ["Audit framework", "/var/log/audit/audit.log", "/var/log/audit/audit.log"],
      ["Logon history (binary)", "/var/log/wtmp (last), /var/log/btmp (lastb)", "Same"]),
    LOG("journalctl -u ssh --since \"2026-11-30 13:00\"     # systemd journal for one unit",
        "grep 'Failed password' /var/log/auth.log | awk '{print $(NF-3)}' | sort | uniq -c | sort -rn",
        "last -a | head                                      # recent logons from wtmp"),
    C("remember", "auth.log on Debian and Ubuntu; secure on Red Hat family systems.", "Questions often name the distribution to see if you know the right file.")],
    "Point out that the grep pipeline counts failed logons per source IP."),
  S("syslog", "Visual diagram", "Reading syslog priority", [
    DIAG(SVG("Syslog PRI value", 640, 170, [
      ("pri", 10, 40, 180, 80, "<PRI>", "facility x 8 + severity", True),
      ("fac", 230, 40, 180, 80, "Facility", "Source type, e.g. auth"),
      ("sev", 450, 40, 180, 80, "Severity", "0 Emergency to 7 Debug")],
      "M190 80 L230 80 M410 80 L450 80"), {
      "pri": "The number in angle brackets at the start of a syslog message. Divide by 8: the quotient is the facility and the remainder is the severity. <86> is facility 10 (authpriv), severity 6 (informational).",
      "fac": "Which kind of program sent the message: 0 kernel, 3 daemon, 4 auth, 10 authpriv, 16-23 local0-local7 (often used by network devices).",
      "sev": "0 Emergency, 1 Alert, 2 Critical, 3 Error, 4 Warning, 5 Notice, 6 Informational, 7 Debug. Lower numbers are more severe."}),
    C("compare", "RFC 3164 (BSD syslog) timestamps have no year or time zone; RFC 5424 adds a full ISO 8601 timestamp, structured data and a version number.", "Format differences affect parsing and time normalization.")],
    "Have the learner decode <34>. (Facility 4 auth, severity 2 critical.)"),
  S("cloud", "Technical explanation", "Cloud audit logs", [
    T(["Platform", "Control-plane log", "Watch out for"],
      ["AWS", "CloudTrail management events; Event history shows the last 90 days", "Data events (such as S3 object reads, Lambda invocations) aren't logged unless you configure a trail for them; create a trail to keep logs longer"],
      ["Microsoft Azure", "Activity log (subscription-level operations); Entra ID sign-in and audit logs", "Default retention is limited; export to a Log Analytics workspace or storage for longer retention"],
      ["Google Cloud", "Cloud Audit Logs: Admin Activity logs are always on", "Data Access logs are mostly off by default and must be enabled"]),
    C("exam", "If a cloud scenario asks why an analyst can't see who downloaded objects from a storage bucket, the likely answer is that data-level logging was never enabled.", "Control-plane and data-plane logging are separate settings on every major platform.")],
    "Emphasize the control plane vs data plane distinction."),
  S("demo", "Instructor demonstration", "Watch: tracing an SSH brute force", [
    DEMO(("Count failures", "grep 'Failed password' /var/log/auth.log | awk '{print $(NF-3)}' | sort | uniq -c | sort -rn shows 4,812 failures from 198.51.100.23."),
         ("Look for success", "grep 'Accepted' /var/log/auth.log | grep 198.51.100.23 returns one line: Accepted password for deploy from 198.51.100.23."),
         ("Check what followed", "journalctl _COMM=sudo --since '2026-11-30 02:00' shows deploy running sudo to add a cron job."),
         ("Confirm in history", "last -a | grep deploy shows the session time and source."),
         ("Decide", "True positive: a successful brute force. Escalate, lock the account, block the IP and preserve the host.")),
    C("tip", "A long run of failures followed by one success from the same source is the classic brute-force pattern.", "Finding the success is what turns noise into an incident.")],
    "Ask what the learner would check next on the host."),
  S("check1", "Knowledge checkpoint", "Checkpoint: where would you look?", [
    CHK("c1", "On a Red Hat Enterprise Linux server, where would you look FIRST for failed SSH logons?",
        ["/var/log/auth.log", "/var/log/secure", "/etc/ssh/sshd_config", "/var/log/wtmp"], 1,
        ["auth.log is the Debian and Ubuntu location.", "Correct. Red Hat family systems write authentication events to /var/log/secure.", "sshd_config is configuration, not a log.", "wtmp records successful logons; failed ones go to btmp."],
        "The distribution matters here.",
        [("A syslog message starts with <11>. What is its severity?", ["2 Critical", "3 Error", "4 Warning", "6 Informational"], 1,
          ["11 mod 8 is 3, not 2.", "Correct. 11 = 1 x 8 + 3: facility 1 (user), severity 3 (Error).", "That would need a remainder of 4.", "That would need a remainder of 6."])])],
    "Try both."),
  S("practice", "Practical application", "Match the question to the log", [
    T(["Question", "Best place to look"],
      ["Who ran sudo on an Ubuntu server?", "/var/log/auth.log or journalctl _COMM=sudo"],
      ["Which processes started on a Windows host?", "Security log 4688, or Sysmon Event ID 1"],
      ["Who created an access key in AWS?", "CloudTrail management event CreateAccessKey"],
      ["Who changed a resource group in Azure?", "Azure Activity log"],
      ["Who read objects in a GCS bucket?", "Cloud Audit Data Access logs, if enabled"]),
    C("pbq", "Log-location PBQs often give a question and a list of sources. Match the platform and the type of activity, control plane or data plane.", "A systematic match is faster than guessing.")],
    "Ask the learner to add one row of their own."),
  S("misconceptions", "Common misconceptions", "Format traps", [
    C("mistake", "'All Linux systems use auth.log.' Red Hat family systems use /var/log/secure.", "Distribution-specific paths are easy marks to lose."),
    C("mistake", "'CloudTrail records everything by default.' Management events are recorded; data events must be enabled.", "This gap often explains missing evidence in cloud incidents."),
    C("mistake", "'Higher syslog severity numbers are worse.' 0 is the most severe; 7 is debug.", "The scale runs the opposite way to what many people expect.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Default Linux log paths by distribution", "Windows .evtx location and query tools", "Syslog severity 0-7 and PRI decoding", "Cloud control-plane vs data-plane logging"),
    C("exam", "Objective 1.1 includes operating system concepts such as file structure and critical file locations; log paths fit naturally into those questions.", "Knowing paths lets you answer 'where would the analyst look' items quickly.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Windows: .evtx files in System32\\winevt\\Logs; query with Get-WinEvent or wevtutil", "Linux: auth.log and syslog (Debian) vs secure and messages (Red Hat); journalctl for systemd", "Syslog PRI = facility x 8 + severity; 0 is most severe", "Cloud: control-plane logs are on by default; data-level logs usually need enabling")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Where are Windows event log files stored by default?", ["%SystemRoot%\\Logs\\EventLog", "%SystemRoot%\\System32\\winevt\\Logs", "%ProgramData%\\Microsoft\\Windows\\Logs", "%SystemRoot%\\System32\\LogFiles"], 1, "The .evtx files live in System32\\winevt\\Logs."),
       AQ("Which syslog severity value is the MOST severe?", ["7", "4", "0", "3"], 2, "0 is Emergency; 7 is Debug."),
       AQ("An Ubuntu analyst needs SSH authentication events. Which file is MOST relevant?", ["/var/log/secure", "/var/log/auth.log", "/var/log/kern.log", "/etc/passwd"], 1, "Debian and Ubuntu write authentication events to auth.log."),
       AQ("An AWS investigation can't find who downloaded objects from an S3 bucket. What is the MOST likely reason?", ["CloudTrail can't record S3 activity at all", "S3 data events weren't enabled in a trail", "Event history only keeps 30 days of events", "The bucket's default encryption hid the reads"], 1, "Object-level S3 activity is a data event that must be configured."),
       AQ("Which command exports the Windows Security log to a file?", ["wevtutil epl Security C:\\cases\\sec.evtx", "wevtutil cl Security /bu:C:\\cases\\sec.evtx", "Get-WinEvent -LogName Security -Export", "wevtutil qe Security > C:\\cases\\sec.evtx"], 0, "wevtutil epl exports the log. cl /bu saves a backup but also clears the live log; qe writes query output as text or XML, not an .evtx file; Get-WinEvent has no -Export parameter."))],
    "80% passes.")]}

LESSONS = [L1, L2, L3, L4, L5]
