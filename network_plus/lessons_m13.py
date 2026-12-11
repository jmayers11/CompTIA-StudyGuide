from n10lib import *

SRC = ["CompTIA Network+ N10-009 exam objectives (3.2)", "RFC 3411-3418 (SNMPv3 architecture), RFC 7011 (IPFIX), RFC 5424 (syslog)"]
M = "m13"; O = ["3.2"]

L1 = mk(M, 1, O, "SNMP: MIBs, traps and versions", SRC,
 head("Asking devices how they are", ["A monitoring server polls 300 switches every minute for CPU, interface traffic and errors, and the switches shout when a link goes down. That's SNMP."],
      ("SNMP is the backbone of most network monitoring.", ""),
      ["Explain SNMP managers, agents, MIBs and OIDs", "Compare polling and traps", "Compare SNMPv2c and SNMPv3 security"],
      ("Classic: secure monitoring = SNMPv3 with authentication and encryption; v2c community strings are sent in clear text.", "")) + [
  S("concept", "Conceptual explanation", "Pieces of SNMP", [
    T(["Piece", "Role"], ["Manager", "The monitoring system that polls and receives traps"], ["Agent", "Software on the device that answers queries"], ["MIB", "The database describing what can be monitored"],
      ["OID", "The numeric identifier of one value in the MIB"], ["Trap", "An unsolicited alert from agent to manager (UDP 162)"]),
    C("must", "Polling: manager asks (UDP 161). Traps: agent tells (UDP 162).", "")], ""),
  S("technical", "Technical explanation", "Versions and security", [
    T(["Version", "Authentication", "Encryption"], ["v2c", "Community string, sent in clear text", "None"], ["v3", "Per-user authentication", "Yes (optional privacy settings)"]),
    C("tip", "Never leave default community strings like 'public' or 'private' in place.", "A read-write community string in clear text is a serious risk.")], ""),
  S("example", "Real-world example", "Securing monitoring", [
    DEMO(("Audit", "Switches answer SNMPv2c with community 'public'."), ("Risk", "Anyone sniffing the network can read the string and query devices."),
         ("Change", "Move to SNMPv3 users with authentication and encryption; disable v2c."), ("Traps", "Configure traps for link down and high temperature to the monitoring server.")), C("compare", "v2c: simple, insecure. v3: authenticated and encrypted.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "An auditor requires network monitoring traffic to be authenticated and encrypted. Which should be used?", ["SNMPv3", "SNMPv2c with a long community", "Syslog over UDP 514", "ICMP echo monitoring"], 0,
        ["Correct.", "Community strings are still sent in clear text.", "Plain syslog isn't encrypted or authenticated.", "Ping only checks reachability and isn't authenticated."], "Which version adds security?",
        [("A switch sends an unsolicited message to the manager when a port goes down. What is this?", ["An SNMP trap", "An SNMP get request", "A DHCP offer", "A DNS query"], 0,
          ["Correct.", "Gets come from the manager.", "DHCP is addressing.", "DNS is names."])])], ""),
 ] + tail(["'SNMPv2c community strings are encrypted.' They're clear text.", "'Traps replace polling.' Most systems use both.", "'A MIB is a device.' It's a description of monitorable values."],
          ("Polling on 161, traps on 162.", ""), ["Manager, agent, MIB, OID, trap.", "Poll on UDP 161; traps to UDP 162.", "Use SNMPv3 for authentication and encryption."],
          [("What identifies a single value in a MIB?", ["An OID", "A VLAN ID", "A BSSID", "A port number"], 0, ["Correct.", "Switching.", "Wireless.", "Transport."]),
           ("Which port does the manager use to poll agents?", ["UDP 161", "UDP 162", "UDP 514", "TCP 443"], 0, ["Correct.", "Traps.", "Syslog.", "HTTPS."]),
           ("What is the main weakness of SNMPv2c?", ["Community strings travel in clear text", "It can't monitor interface counters", "It only works on wireless controllers", "It needs a RADIUS server to run"], 0,
            ["Correct.", "It can.", "It works on many devices.", "It doesn't."]),
           ("What does the SNMP agent do?", ["Answers queries and sends traps from the device", "Assigns IP addresses to managed devices", "Stores the company's backup configs", "Encrypts VPN tunnels between sites"], 0,
            ["Correct.", "That's DHCP.", "Not its job.", "Not its job."]),
           ("Which change MOST improves SNMP security?", ["Moving to SNMPv3 and disabling v2c", "Changing the trap port to 8080", "Polling devices more often", "Allowing read-write from any host"], 0, ["Correct.", "Obscurity only.", "No security gain.", "Worse."])]))

L2 = mk(M, 2, O, "Flow data, packet capture and port mirroring", SRC,
 head("Who talked to whom, and what they said", ["SNMP tells you a link is busy. Flow data tells you which hosts and applications are using it. A packet capture shows exactly what was in the conversation."],
      ("Choosing the right level of detail is a common exam theme.", ""),
      ["Compare flow data and packet capture", "Explain port mirroring and taps", "Choose a method for a monitoring need"],
      ("Classic: 'which hosts use the most bandwidth' = flow data; 'see the contents' = packet capture.", "")) + [
  S("concept", "Conceptual explanation", "Levels of detail", [
    T(["Method", "Shows", "Storage"], ["SNMP counters", "How much traffic on each interface", "Tiny"], ["Flow data (NetFlow, IPFIX, sFlow)", "Who talked to whom, ports, bytes, times (metadata)", "Small"],
      ["Packet capture", "Full packets, including contents", "Large"]),
    C("must", "Flow data is metadata about conversations; packet capture is the conversations themselves.", "")], ""),
  S("technical", "Technical explanation", "Getting a copy of traffic", [
    UL("Port mirroring (SPAN) copies traffic from chosen ports or VLANs to a monitoring port.", "A network tap is a hardware device inline on a cable that copies traffic passively.",
       "Mirroring can drop packets if the monitor port is oversubscribed; taps copy everything on that link.", "Captures should be filtered and stored securely because they can contain sensitive data."),
    C("tip", "Need to feed an IDS or analyser without changing the network path = SPAN port or tap.", "")], ""),
  S("example", "Real-world example", "The saturated WAN link", [
    DEMO(("SNMP", "The WAN interface sits at 95% every afternoon."), ("Flow data", "Shows one host sending 40 GB to a cloud storage service."),
         ("Capture", "A short capture via a SPAN port confirms a backup job misconfigured to run during business hours."), ("Fix", "Reschedule the backup; utilisation drops.")), C("compare", "SNMP: how busy. Flow: who. Capture: what exactly.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A manager wants to know which internal hosts use the most internet bandwidth, without storing packet contents. What should be used?", ["Flow data such as NetFlow or IPFIX", "Full packet capture on the firewall", "SNMP interface counters only", "A wireless heat map"], 0,
        ["Correct.", "Stores contents; heavier than needed.", "Shows totals, not which hosts.", "Wireless coverage only."], "Metadata, not contents.",
        [("Which switch feature copies traffic from one port to another for analysis?", ["Port mirroring (SPAN)", "Port security", "Link aggregation", "PortFast"], 0, ["Correct.", "Limits MACs.", "Bundles links.", "STP edge feature."])])], ""),
 ] + tail(["'Flow data shows packet contents.' It shows metadata.", "'Port mirroring never misses packets.' It can drop under load.", "'Captures are harmless to store.' They may contain passwords and personal data."],
          ("Taps copy passively in-line; SPAN copies via the switch.", ""), ["SNMP: volume. Flow: who and what ports. Capture: full contents.", "SPAN and taps provide copies for analysis."],
          [("Which records metadata such as source, destination, ports and byte counts?", ["Flow data", "Packet capture", "Heat map", "Rack diagram"], 0, ["Correct.", "Full contents.", "Wireless.", "Physical."]),
           ("What is a network tap?", ["A device that passively copies a link's traffic", "A firmware update applied to switches", "A small form-factor fiber connector", "A DNS record that points to a host"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Why must packet captures be protected?", ["They can contain sensitive data", "They slow down DNS lookups", "They change the VLAN IDs", "They disable SNMP polling"], 0, ["Correct.", "No.", "No.", "No."]),
           ("What is a risk of using a SPAN port on a busy switch?", ["The monitor port may drop copied packets", "It blocks all user traffic on the switch", "It changes the native VLAN on trunks", "It disables spanning tree on every port"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Which method uses the LEAST storage?", ["SNMP interface counters", "Full packet capture", "Flow records for every conversation", "Video recordings of the rack"], 0, ["Correct.", "Most storage.", "More than counters.", "Irrelevant."])]))

L3 = mk(M, 3, O, "Baselines, logs and SIEM", SRC,
 head("Knowing what normal looks like", ["Is 70% CPU on the core switch a problem? Only if it's normally 20%. Baselines define normal, and logs collected centrally show what happened when things change."],
      ("Baselines and log aggregation turn raw data into useful alerts.", ""),
      ["Explain baseline metrics and anomaly alerting", "Describe a syslog collector", "Explain what a SIEM adds", "Describe API integration"],
      ("Classic: alert when metrics deviate from the baseline; central log collection = syslog collector or SIEM.", "")) + [
  S("concept", "Conceptual explanation", "Baselines", [
    UL("Collect normal values over time: utilisation, CPU, memory, errors, latency.", "Set alerts for significant deviations (anomaly alerting) rather than fixed guesses.", "Re-baseline after major changes."),
    C("must", "A baseline is what's normal for YOUR network at that time of day or week.", "")], ""),
  S("technical", "Technical explanation", "Logs and SIEM", [
    T(["Tool", "Does"], ["Syslog collector", "Receives and stores log messages from many devices (UDP/TCP 514)"], ["SIEM", "Collects logs, correlates events across sources, alerts and supports investigations"],
      ["API integration", "Lets monitoring tools pull data from, or push actions to, devices, cloud platforms and ticketing systems"]),
    C("tip", "Correlating logs from many devices to spot an attack = SIEM.", "Accurate time (NTP) is essential for correlation.")], ""),
  S("example", "Real-world example", "The Monday spike", [
    DEMO(("Baseline", "Core switch CPU is normally 15-25%."), ("Alert", "It jumps to 80%; anomaly alerting fires."),
         ("Logs", "The SIEM shows a spanning tree topology change and many MAC moves in the same minute."), ("Cause", "A loop from a new desk switch; BPDU guard is enabled on that port.")), C("compare", "Baseline tells you something changed; logs tell you why.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which system correlates events from firewalls, servers and switches to detect suspicious patterns?", ["SIEM", "Syslog collector only", "DHCP server", "Patch panel"], 0,
        ["Correct.", "Stores logs but doesn't correlate much.", "Addressing.", "Cabling."], "Correlation.",
        [("Why set alerts based on a baseline instead of a fixed number?", ["Normal varies by network and time", "Baselines remove the need for logs", "Fixed numbers are illegal", "Baselines encrypt alerts"], 0,
          ["Correct.", "Logs still matter.", "No.", "No."])])], ""),
 ] + tail(["'One baseline lasts forever.' Re-baseline after changes.", "'A syslog collector is a SIEM.' A SIEM adds correlation and analysis.", "'Timestamps don't matter.' Correlation needs synchronised clocks."],
          ("Use NTP so logs line up.", ""), ["Baselines define normal; alert on deviation.", "Syslog collector stores logs; SIEM correlates.", "APIs integrate monitoring with other systems."],
          [("Which port does syslog commonly use?", ["514", "161", "123", "389"], 0, ["Correct.", "SNMP.", "NTP.", "LDAP."]),
           ("What does a baseline provide?", ["A measure of normal behaviour", "A list of VLAN names", "A cable test result", "A firewall policy"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Why is NTP important for log analysis?", ["Events from different devices line up correctly", "It speeds up uploads to the collector", "It encrypts every log message in transit", "It shortens how long logs are retained"], 0, ["Correct.", "No.", "No.", "No."]),
           ("What does API integration let a monitoring system do?", ["Exchange data and actions with other systems", "Replace every router in the network", "Assign VLANs to all Wi-Fi clients", "Increase the PoE wattage per port"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Anomaly alerting fires when:", ["Metrics deviate from the baseline", "Any log message arrives", "A device is added to inventory", "The SLA is renewed"], 0, ["Correct.", "Too noisy.", "No.", "No."])]))

L4 = mk(M, 4, O, "Monitoring solutions and discovery", SRC,
 head("Watching the whole network", ["Monitoring isn't one tool. Teams combine discovery, traffic analysis, performance, availability and configuration monitoring to see problems early."],
      ("The objective lists five solution types; know what each watches.", ""),
      ["Compare ad hoc and scheduled network discovery", "Describe traffic, performance, availability and configuration monitoring", "Choose a solution for a scenario"],
      ("Classic: unauthorised config change detection = configuration monitoring; up/down alerts = availability monitoring.", "")) + [
  S("concept", "Conceptual explanation", "Five solutions", [
    T(["Solution", "Watches"], ["Network discovery (ad hoc or scheduled)", "What devices exist; finds new or unknown ones"], ["Traffic analysis", "Who uses bandwidth and how"], ["Performance monitoring", "Latency, utilisation, errors, CPU"],
      ["Availability monitoring", "Whether devices and services are up"], ["Configuration monitoring", "Changes to device configurations"]),
    C("must", "Scheduled discovery runs regularly; ad hoc discovery runs on demand.", "")], ""),
  S("technical", "Technical explanation", "Putting it together", [
    UL("Scheduled discovery catches rogue or forgotten devices.", "Availability checks (ping, port checks, synthetic transactions) alert when a service stops.",
       "Performance monitoring spots slow degradation before users complain.", "Configuration monitoring compares against the golden config and alerts on change."),
    C("tip", "Device appears on the network that isn't in inventory = discovery found it; investigate.", "")], ""),
  S("example", "Real-world example", "A monitoring dashboard", [
    DEMO(("Discovery", "Nightly scan finds an unknown wireless AP in the warehouse."), ("Availability", "The web server's HTTPS check fails at 03:10; on-call is paged."),
         ("Performance", "Latency to the branch has crept up 30% over a month."), ("Configuration", "An ACL changed on a core switch without a ticket; an alert is raised.")), C("compare", "Each solution answers a different question.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "The team wants an alert whenever a router's configuration changes outside an approved change. Which solution fits?", ["Configuration monitoring", "Traffic analysis", "Availability monitoring", "Wireless survey"], 0,
        ["Correct.", "Bandwidth use.", "Up/down status.", "Coverage."], "Config changes.",
        [("A scan that runs every night to find new devices is:", ["Scheduled discovery", "Ad hoc discovery", "Packet capture", "Port mirroring"], 0, ["Correct.", "On demand.", "Traffic contents.", "Traffic copy."])])], ""),
 ] + tail(["'Ping monitoring covers everything.' A server can answer ping while its service is down.", "'Discovery is a one-time task.' Schedule it to catch new devices.", "'Performance and availability are the same.' Up isn't the same as fast."],
          ("Availability = up/down; performance = how well.", ""), ["Discovery (ad hoc/scheduled), traffic, performance, availability, configuration monitoring.", "Use service checks, not just ping."],
          [("Which solution detects a device that answers ping but whose web service has stopped?", ["Availability monitoring with service checks", "Ping-only reachability tests every minute", "Scheduled network discovery each night", "An updated rack diagram for the server"], 0,
            ["Correct.", "Ping would still succeed.", "Discovery finds devices, not service state.", "Documentation only."]),
           ("Which solution shows gradually rising latency?", ["Performance monitoring", "Configuration monitoring", "Asset inventory", "Change management"], 0, ["Correct.", "Config changes.", "Records.", "Process."]),
           ("Ad hoc discovery is:", ["Run on demand", "Run every night automatically", "A type of SNMP trap", "A wireless standard"], 0, ["Correct.", "Scheduled.", "No.", "No."]),
           ("Which solution would reveal which application consumes the most bandwidth?", ["Traffic analysis", "Availability monitoring", "Configuration monitoring", "Heat mapping"], 0, ["Correct.", "Up/down.", "Changes.", "Wireless."]),
           ("A rogue AP is found during a nightly scan. Which solution found it?", ["Scheduled network discovery", "Performance monitoring", "SLA reporting", "Change approval"], 0, ["Correct.", "No.", "No.", "No."])], "Module 13 complete."))

LESSONS = [L1, L2, L3, L4]
