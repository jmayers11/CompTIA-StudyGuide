from n10lib import *

SRC = ["CompTIA Network+ N10-009 exam objectives (3.3, 3.5)", "NIST SP 800-34 Rev. 1 (contingency planning) overview", "NIST SP 800-77 Rev. 1 (IPsec VPNs) overview"]
M = "m15"

L1 = mk(M, 1, ["3.5"], "Site-to-site and client VPNs", SRC,
 head("Private links over public networks", ["A branch office and head office need a permanent private link; hundreds of staff work from home. Both use VPNs, but of different kinds."],
      ("Choosing the right VPN type and tunnel mode is a frequent scenario question.", ""),
      ["Compare site-to-site and client-to-site VPNs", "Explain clientless VPNs", "Compare split tunnel and full tunnel"],
      ("Classic: keep internet traffic off the corporate link = split tunnel; inspect all traffic = full tunnel.", "")) + [
  S("concept", "Conceptual explanation", "VPN types", [
    T(["Type", "Connects", "Typical setup"], ["Site-to-site", "Two networks", "Firewalls or routers at each site build a permanent tunnel (often IPSec)"],
      ["Client-to-site", "One user device to a network", "VPN client software on the laptop"], ["Clientless", "A user to specific apps", "Browser-based portal over TLS; no full client installed"]),
    C("must", "Site-to-site links networks; client-to-site links individual users.", "")], ""),
  S("technical", "Technical explanation", "Split vs. full tunnel", [
    T(["Mode", "Traffic through the VPN", "Trade-off"], ["Full tunnel", "Everything, including internet browsing", "Central inspection; more load on the VPN and head-office link"],
      ["Split tunnel", "Only traffic for corporate networks", "Less load; internet traffic bypasses corporate security controls"]),
    C("tip", "Security wants all traffic inspected = full tunnel. Video calls overload the VPN = consider split tunnel.", "")], ""),
  S("example", "Real-world example", "Remote work at scale", [
    DEMO(("Problem", "With full tunnel, the head-office internet link saturates when everyone joins video calls."), ("Option", "Split tunnel sends only internal traffic through the VPN."),
         ("Risk", "Browsing now bypasses the web proxy; the team adds endpoint protection and a cloud security service."), ("Contractors", "Contractors use a clientless portal for one web app only.")), C("compare", "Full tunnel: control. Split tunnel: performance.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Remote users' internet browsing should NOT pass through the corporate VPN, but access to internal servers should. Which setting achieves this?", ["Split tunnel", "Full tunnel", "Site-to-site tunnel", "Out-of-band tunnel"], 0,
        ["Correct. Only corporate destinations use the tunnel.", "Full tunnel sends everything through the VPN.", "Site-to-site links networks, not users.", "Not a VPN mode."], "Only some traffic.",
        [("Contractors need access to one internal web app without installing VPN software. Which option fits?", ["Clientless VPN portal", "Site-to-site IPSec tunnel", "Full-tunnel VPN client", "Console port access"], 0,
          ["Correct.", "Connects networks, not individuals.", "Requires installed software.", "Physical device management."])])], ""),
 ] + tail(["'Split tunnel is always less secure.' It's a trade-off that can be managed.", "'Site-to-site needs client software.' The gateways build the tunnel.", "'Clientless means unencrypted.' It uses TLS in the browser."],
          ("Full tunnel sends all traffic through the VPN.", ""), ["Site-to-site, client-to-site, clientless.", "Full tunnel vs. split tunnel trade-offs."],
          [("Which VPN type permanently connects a branch network to head office?", ["Site-to-site", "Client-to-site", "Clientless", "Split tunnel"], 0, ["Correct.", "One user.", "Browser access.", "A mode, not a type."]),
           ("What is a drawback of full tunnel VPN?", ["More load on the VPN and corporate internet link", "No encryption for any internal traffic", "Users can't reach internal servers at all", "It needs a separate SSID for each user"], 0,
            ["Correct.", "Traffic is encrypted.", "They can.", "Unrelated."]),
           ("Which VPN type usually runs in a web browser?", ["Clientless", "Site-to-site", "Full tunnel client", "GRE tunnel"], 0, ["Correct.", "Gateway to gateway.", "Needs a client.", "Not browser-based."]),
           ("Which tunnel mode lets security tools inspect all of a remote user's web traffic?", ["Full tunnel", "Split tunnel", "Clientless", "Point to point"], 0, ["Correct.", "Internet traffic bypasses.", "App access only.", "Topology."]),
           ("What does a client-to-site VPN connect?", ["An individual device to a network", "Two data centres to each other", "Two VLANs on one switch", "A printer to a print server"], 0, ["Correct.", "Site-to-site.", "Routing.", "Local."])]))

L2 = mk(M, 2, ["3.5"], "Management access: SSH, console, API and jump hosts", SRC,
 head("How admins reach devices", ["Network devices can be managed from a command line over SSH, a web GUI, an API or a physical console cable. Where those connections come from matters as much as how they're made."],
      ("Expect questions on the secure method and on jump hosts.", ""),
      ["Compare SSH, GUI, API and console management", "Explain the purpose of a jump box", "Choose a management method for a scenario"],
      ("Classic: all admin sessions must come from one hardened, audited host = jump box.", "")) + [
  S("concept", "Conceptual explanation", "Connection methods", [
    T(["Method", "Use"], ["SSH", "Encrypted command line over the network"], ["GUI", "Web or app interface; easier for some tasks"], ["API", "Automation and integration (scripts, controllers, IaC)"],
      ["Console", "Direct serial/USB connection to the device; works even with no network config"]),
    C("must", "Console access works when the network is down or the device has no IP configuration.", "")], ""),
  S("technical", "Technical explanation", "Jump hosts", [
    UL("A jump box (jump host) is a hardened system admins connect to first, then reach devices from there.", "Device management interfaces only accept connections from the jump box.",
       "Sessions are logged and protected with MFA.", "This shrinks the attack surface and creates an audit trail."),
    C("tip", "If only one IP may manage switches, that IP is usually the jump box.", "")], ""),
  S("example", "Real-world example", "Locking down management", [
    DEMO(("Before", "Any IT laptop could SSH to any switch."), ("After", "ACLs allow SSH only from the jump host; admins log in with MFA."),
         ("Automation", "The automation server uses the vendor API with its own restricted account."), ("Recovery", "A console cable and console server remain for emergencies.")), C("compare", "SSH for daily admin; API for automation; console for recovery.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A new switch has no IP address configured yet. How can an admin configure it?", ["Through the console port", "Over SSH from the jump host", "Through the vendor's API", "Through the web GUI"], 0,
        ["Correct.", "SSH needs an IP address first.", "The API also needs network access.", "The GUI needs network access too."], "No network yet.",
        [("All administrative sessions must come from one hardened, logged system. What is this system called?", ["A jump box", "A honeypot", "A proxy server", "A DHCP relay"], 0,
          ["Correct.", "A decoy.", "Relays web traffic.", "Forwards DHCP."])])], ""),
 ] + tail(["'GUI access is always insecure.' Over HTTPS with MFA it can be fine.", "'Console access is obsolete.' It's essential for recovery.", "'APIs are only for developers.' Network automation depends on them."],
          ("SSH replaces Telnet for command-line management.", ""), ["SSH, GUI, API, console.", "Jump boxes centralise, harden and audit admin access."],
          [("Which method is best suited to automating changes across many devices?", ["API", "Console cable", "Telnet", "Physical keypad"], 0, ["Correct.", "One device at a time.", "Insecure.", "Not standard."]),
           ("Why restrict management access to a jump host?", ["To reduce attack surface and audit sessions", "To speed up routing between the VLANs", "To remove the need for admin passwords", "To enable PoE on the management ports"], 0,
            ["Correct.", "Unrelated.", "Credentials and MFA still apply.", "Unrelated."]),
           ("Which protocol provides encrypted command-line management?", ["SSH", "Telnet", "TFTP", "SNMPv2c"], 0, ["Correct.", "Cleartext.", "File transfer.", "Monitoring, cleartext community."]),
           ("Which access method still works if a device's network configuration is broken?", ["Console", "SSH", "API", "GUI over HTTPS"], 0, ["Correct.", "Needs network.", "Needs network.", "Needs network."]),
           ("What should protect logins to a jump box?", ["Multifactor authentication", "A shared admin password", "No authentication", "Telnet access"], 0, ["Correct.", "Weak.", "Unsafe.", "Insecure."])]))

L3 = mk(M, 3, ["3.5"], "In-band vs. out-of-band management", SRC,
 head("When the network you manage is the one that's broken", ["A bad change takes the core switch offline. SSH to it also goes through that switch, so the admins have locked themselves out. Out-of-band management prevents that."],
      ("OOB management is a resilience design, not just a convenience.", ""),
      ["Compare in-band and out-of-band management", "Describe OOB options such as console servers and separate management networks", "Choose OOB for a scenario"],
      ("Classic: manage devices even when the production network is down = out-of-band.", "")) + [
  S("concept", "Conceptual explanation", "Two paths", [
    T(["", "In-band", "Out-of-band (OOB)"], ["Path", "Same network as user traffic", "Separate path: management network, console server, cellular modem"],
      ["Cost", "Low", "Higher"], ["Works during outages", "No", "Yes"]),
    C("must", "OOB uses a path independent of the production network.", "")], ""),
  S("technical", "Technical explanation", "OOB options", [
    UL("A console server connects to many devices' console ports and is reachable over a separate network or cellular link.", "A dedicated management network or VLAN on separate switches.",
       "Remote power control (switched PDUs) to power-cycle hung devices.", "OOB access must still be secured: MFA, logging, restricted sources."),
    C("tip", "Remote site with no on-site IT = OOB console server with a cellular backup.", "")], ""),
  S("example", "Real-world example", "The lockout", [
    DEMO(("Mistake", "An ACL change blocks SSH to the core switch."), ("In-band", "No way back in over the production network."),
         ("OOB", "The admin connects through the console server's cellular link to the switch console."), ("Recovery", "The previous config is restored in minutes, with no site visit.")), C("compare", "In-band is fine day to day; OOB is your way back in.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A company wants to manage remote routers even when their WAN links are down. What should be deployed?", ["Out-of-band console server with a cellular link", "SSH over the production WAN link", "A web GUI reachable from the internet", "Longer DHCP leases at the remote site"], 0,
        ["Correct. It doesn't depend on the failed WAN.", "Depends on the failed WAN.", "Also depends on the network and adds exposure.", "Unrelated."], "Independent path.",
        [("Which describes in-band management?", ["Management traffic shares the production network", "Management uses a separate cellular link", "Management only uses console cables", "Management needs no authentication"], 0,
          ["Correct.", "That's OOB.", "That's OOB.", "Never acceptable."])])], ""),
 ] + tail(["'OOB is only for big data centres.' Remote sites benefit most.", "'OOB doesn't need security.' It's a powerful back door if unprotected.", "'In-band is wrong.' It's normal day to day; OOB is the backup."],
          ("Secure OOB with MFA and logging.", ""), ["In-band: shares production network.", "OOB: separate path, works during outages.", "Console servers, management networks, remote power control."],
          [("Which device gives remote access to many devices' console ports?", ["Console server", "Patch panel", "Media converter", "Load balancer"], 0, ["Correct.", "Passive.", "Changes media.", "Distributes traffic."]),
           ("Main advantage of OOB management?", ["It works when the production network fails", "It is always cheaper than in-band", "It removes the need for passwords", "It speeds up user traffic"], 0, ["Correct.", "Usually more expensive.", "No.", "No."]),
           ("Which can help recover a hung remote device without a site visit?", ["A switched PDU for remote power cycling", "A longer patch cable to the device", "A new SSID broadcast at the site", "A DNS CNAME record for the device"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Why must OOB connections be secured?", ["They give powerful access that bypasses normal paths", "They carry all of the users' web traffic", "They replace the site's perimeter firewall", "They are always exposed to the public internet"], 0, ["Correct.", "No.", "No.", "Not necessarily."]),
           ("SSH to switches over the user VLAN is an example of:", ["In-band management", "Out-of-band management", "Clientless VPN", "Disaster recovery"], 0, ["Correct.", "Separate path.", "Remote app access.", "Recovery planning."])]))

L4 = mk(M, 4, ["3.3"], "DR metrics and sites", SRC,
 head("Planning for the worst day", ["A flood takes out the main data centre. How much data can the business afford to lose, how fast must services return, and where will they run? Disaster recovery answers those questions in advance."],
      ("RPO/RTO and site types are among the most tested operations facts.", ""),
      ["Define RPO, RTO, MTTR and MTBF", "Compare cold, warm and hot sites", "Match a DR design to requirements"],
      ("Classic: 'no more than 15 minutes of data loss' = RPO; 'back online within 4 hours' = RTO.", "")) + [
  S("concept", "Conceptual explanation", "Metrics", [
    T(["Metric", "Meaning"], ["RPO (recovery point objective)", "Maximum acceptable data loss, measured in time"], ["RTO (recovery time objective)", "Maximum acceptable time to restore service"],
      ["MTTR (mean time to repair)", "Average time to fix a failed component"], ["MTBF (mean time between failures)", "Average time a component runs before failing"]),
    C("must", "RPO = how much data (time) you can lose; RTO = how long you can be down.", "")], ""),
  S("technical", "Technical explanation", "Recovery sites", [
    T(["Site", "Ready?", "Recovery speed", "Cost"], ["Cold", "Space, power and connectivity only", "Days to weeks", "Lowest"], ["Warm", "Some hardware and connectivity; data restored from backups", "Hours to days", "Medium"],
      ["Hot", "Fully equipped, data replicated, ready to take over", "Minutes to hours", "Highest"]),
    C("tip", "Very short RTO = hot site. Tight budget and long RTO = cold site.", "")], ""),
  S("example", "Real-world example", "Matching the requirement", [
    DEMO(("Online store", "RPO 5 minutes, RTO 30 minutes: continuous replication to a hot site."), ("HR system", "RPO 24 hours, RTO 2 days: nightly backups and a warm site."),
         ("Archive", "RPO 1 week, RTO 2 weeks: cold site acceptable."), ("Lesson", "Each system gets the design its business impact justifies.")), C("compare", "Higher MTBF = more reliable; lower MTTR = faster repairs.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "The business says it can lose no more than 15 minutes of transactions. Which metric is this?", ["RPO", "RTO", "MTBF", "MTTR"], 0,
        ["Correct. It's about how much data can be lost.", "RTO is about downtime.", "MTBF is about reliability.", "MTTR is about repair time."], "Data loss = point.",
        [("Which DR site is fully equipped with replicated data and can take over within minutes?", ["Hot site", "Warm site", "Cold site", "Test lab"], 0,
          ["Correct.", "Needs restores.", "Needs equipment.", "Not a DR site."])])], ""),
 ] + tail(["'RPO and RTO are the same.' One is data loss, the other downtime.", "'A cold site has backups ready to run.' It has space and power only.", "'Higher MTTR is better.' Lower MTTR means faster repairs."],
          ("Higher MTBF and lower MTTR are both good.", ""), ["RPO data loss; RTO downtime; MTTR repair time; MTBF reliability.", "Cold, warm, hot sites by readiness and cost."],
          [("Which metric describes how long service may be down?", ["RTO", "RPO", "MTBF", "SLA"], 0, ["Correct.", "Data loss.", "Reliability.", "Agreement, not this metric."]),
           ("Which site is the cheapest but slowest to bring online?", ["Cold site", "Hot site", "Warm site", "Active-active site"], 0, ["Correct.", "Fastest.", "Middle.", "Already running."]),
           ("A component's MTBF is 50,000 hours. What does this describe?", ["Average time between failures", "Average time to repair it", "Maximum data loss allowed", "Maximum downtime allowed"], 0, ["Correct.", "MTTR.", "RPO.", "RTO."]),
           ("Which DR site needs data restored from backups before use?", ["Warm site", "Hot site", "Production site", "Active-active site"], 0, ["Correct.", "Already replicated.", "Not DR.", "Already running."]),
           ("Lower MTTR means:", ["Failures are repaired faster", "Failures happen more often", "More data can be lost", "The SLA is longer"], 0, ["Correct.", "That's lower MTBF.", "That's RPO.", "Unrelated."])]))

L5 = mk(M, 5, ["3.3"], "High availability and DR testing", SRC,
 head("Staying up and proving it", ["Redundant systems only help if they actually fail over. High-availability designs keep services running, and testing proves the plan works before a real disaster."],
      ("Expect: active-active vs. active-passive, and tabletop vs. validation tests.", ""),
      ["Compare active-active and active-passive", "Describe tabletop exercises", "Describe validation (failover) tests"],
      ("Classic: discussion-based walkthrough = tabletop; actually failing over = validation test.", "")) + [
  S("concept", "Conceptual explanation", "HA approaches", [
    T(["Approach", "How", "Trade-off"], ["Active-active", "All nodes carry traffic; survivors absorb load if one fails", "Uses all capacity; each node must handle extra load during failure"],
      ["Active-passive", "Standby waits and takes over on failure", "Simpler; standby capacity sits idle"]),
    C("must", "Active-active shares load; active-passive keeps a standby.", "")], ""),
  S("technical", "Technical explanation", "Testing", [
    T(["Test", "What happens"], ["Tabletop exercise", "Team talks through a scenario step by step; finds gaps in roles and procedures"], ["Validation test", "Actually fails over or restores systems to prove the plan works"]),
    C("tip", "Untested backups are only a hope. Validation tests prove recovery and timing (RTO).", "")], ""),
  S("example", "Real-world example", "The firewall pair", [
    DEMO(("Design", "Two firewalls in active-passive with state synchronisation."), ("Tabletop", "The team walks through 'primary firewall fails at 2 p.m.' and finds nobody knows who approves the switchover."),
         ("Validation", "In a maintenance window they power off the primary; the standby takes over in 3 seconds."), ("Result", "Procedures updated; RTO confirmed.")), C("compare", "Tabletop: discuss. Validation: do.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Managers walk through a ransomware scenario in a meeting room to review roles and decisions, without touching any systems. What is this?", ["A tabletop exercise", "A validation failover test", "An active-active cluster", "A cold site activation"], 0,
        ["Correct.", "That involves actually failing over systems.", "An HA design, not a test.", "An actual recovery step."], "Discussion only.",
        [("Two load balancers both handle traffic, and either can carry everything if the other fails. Which design is this?", ["Active-active", "Active-passive", "Cold standby", "Single point of failure"], 0,
          ["Correct.", "One would sit idle.", "Not running.", "The opposite."])])], ""),
 ] + tail(["'Active-passive wastes nothing.' The standby capacity is idle.", "'Tabletop exercises prove systems work.' They test plans and people, not systems.", "'If failover was configured, it will work.' Only testing proves it."],
          ("Test backups by restoring them.", ""), ["Active-active vs. active-passive.", "Tabletop exercises test plans; validation tests prove recovery."],
          [("Which HA design leaves a standby system idle until failure?", ["Active-passive", "Active-active", "Spine and leaf", "Hub and spoke"], 0, ["Correct.", "Both work.", "Topology.", "Topology."]),
           ("What does a validation test do?", ["Actually performs failover or restore", "Reviews the plan in discussion only", "Updates the SLA document", "Counts rack units"], 0, ["Correct.", "That's tabletop.", "No.", "No."]),
           ("Why run tabletop exercises?", ["To find gaps in roles and procedures", "To replace backup testing", "To measure fiber attenuation", "To assign VLANs"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Which is a risk of active-active if not sized properly?", ["Remaining nodes may be overloaded after a failure", "The idle standby node never starts up", "Scheduled backups stop running entirely", "DNS stops resolving names for clients"], 0, ["Correct.", "No standby in active-active.", "Unrelated.", "Unrelated."]),
           ("What proves a backup can actually be used?", ["A successful restore test", "A backup log saying 'complete'", "The size of the backup file", "The age of the backup tapes"], 0, ["Correct.", "Not proof.", "Not proof.", "Not proof."])], "Module 15 complete."))

LESSONS = [L1, L2, L3, L4, L5]
