from n10lib import *

SRC = ["CompTIA Network+ N10-009 exam objectives (4.2, 4.3)", "IEEE 802.1X overview; vendor documentation on DHCP snooping, DAI and port security (general concepts)", "CISA guidance on network device hardening (overview)"]
M = "m17"; O = ["4.2", "4.3"]
NOTE = "This module covers attacks only at the level needed to recognise and stop them."

L1 = mk(M, 1, O, "Layer 2 attacks: MAC flooding, ARP and VLAN hopping", SRC,
 head("When the switch is the target", ["Switches trust what devices tell them: the source MAC on a frame, the ARP replies on the wire, the tags on a trunk. Layer 2 attacks abuse that trust, and switch features exist to remove it."],
      ("Expect a symptom and a defence: 'a switch starts flooding all traffic' or 'clients' default gateway MAC changed'.", NOTE),
      ["Recognise MAC flooding, ARP spoofing and VLAN hopping", "Match each attack to its switch defence", "Configure a safe native VLAN design"],
      ("Classic pairs: MAC flooding -> port security; ARP spoofing -> dynamic ARP inspection; VLAN hopping -> disable DTP, unused native VLAN.", "")) + [
  S("concept", "Conceptual explanation", "Three abuses of trust", [
    T(["Attack", "What happens", "Symptom"], ["MAC flooding", "Huge numbers of fake source MACs fill the switch's MAC table", "The switch floods frames out every port, so others' traffic becomes visible"],
      ["ARP spoofing / poisoning", "False ARP replies map the gateway's IP to the wrong MAC", "Hosts' ARP tables show the gateway IP with an unexpected MAC; traffic detours"],
      ["VLAN hopping", "Traffic reaches a VLAN it shouldn't, via a negotiated trunk or double tagging", "Unexpected trunk on an access port; cross-VLAN traffic without routing"]),
    C("must", "All three are local attacks: the attacker needs a foothold on the LAN.", "")], ""),
  S("technical", "Technical explanation", "Switch defences", [
    T(["Defence", "Stops"], ["Port security (MAC limits, sticky MACs)", "MAC flooding and unknown devices"], ["DHCP snooping", "Rogue DHCP servers; builds the binding table DAI uses"],
      ["Dynamic ARP inspection (DAI)", "ARP replies that don't match DHCP snooping bindings"], ["Disable DTP; set access ports to access mode", "Switch-spoofing VLAN hopping"],
      ["Native VLAN set to an unused VLAN; tag the native VLAN", "Double-tagging VLAN hopping"]),
    C("tip", "DAI depends on DHCP snooping's binding table; enable snooping first.", "Static-addressed devices need static bindings or ARP ACLs.")], ""),
  S("example", "Real-world example", "Gateway MAC keeps changing", [
    DEMO(("Symptom", "Users on one floor report slow, odd behaviour; arp -a shows the gateway with a MAC belonging to a desktop."), ("Diagnosis", "ARP spoofing from a compromised PC."),
         ("Containment", "The PC's port is shut down and the machine is investigated."), ("Prevention", "DHCP snooping and DAI are enabled on the access VLANs.")), C("compare", "Port security limits who connects; DAI checks what they claim.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Every host's ARP table shows the default gateway's IP mapped to the MAC of an ordinary desktop. Which switch feature would BEST prevent this?", ["Dynamic ARP inspection", "Spanning Tree Protocol", "Link aggregation (LACP)", "Jumbo frames on access ports"], 0,
        ["Correct. DAI drops ARP replies that don't match trusted bindings.", "Prevents loops, not false ARP replies.", "Bundles links for bandwidth.", "Changes frame size only."], "Who validates ARP?",
        [("A switch suddenly floods unicast traffic out all ports, and its MAC table is full of random addresses. What is the BEST control?", ["Port security limiting MACs per port", "A larger MTU on the uplinks", "A higher STP bridge priority", "Disabling IPv6 on the switch"], 0,
          ["Correct. It limits learned MACs per port.", "Unrelated to table exhaustion.", "Affects root bridge election.", "Unrelated."])])], ""),
 ] + tail(["'VLANs make Layer 2 attacks impossible.' Misconfigured trunks enable VLAN hopping.", "'DAI works on its own.' It relies on DHCP snooping bindings or ACLs.", "'Port security is only for MAC limits.' It can also restrict to known MACs."],
          ("Never use VLAN 1 as the native VLAN for user traffic.", ""), ["MAC flooding -> port security.", "ARP spoofing -> DAI (with DHCP snooping).", "VLAN hopping -> no DTP, unused tagged native VLAN."],
          [("Which setting BEST protects against switch-spoofing VLAN hopping on user ports?", ["Set ports to access mode and disable DTP", "Raise the bridge priority on every switch", "Enable jumbo frames on all user ports", "Use a /30 mask on the user VLAN"], 0, ["Correct.", "STP, unrelated.", "Frame size, unrelated.", "Addressing, unrelated."]),
           ("What does DHCP snooping build that DAI relies on?", ["A table of IP-to-MAC-to-port bindings", "A list of permitted DNS servers", "A table of OSPF neighbours", "A list of allowed SSIDs"], 0, ["Correct.", "Not its function.", "Routing.", "Wireless."]),
           ("Which symptom points MOST to ARP spoofing?", ["The gateway IP maps to an unexpected MAC", "A cable tester shows a split pair", "DHCP leases expire every 8 days", "A trunk shows the native VLAN as 99"], 0, ["Correct.", "Physical fault.", "Normal configuration.", "Good practice."]),
           ("Double tagging relies on which misconfiguration?", ["The attacker's access VLAN matches the native VLAN", "STP being disabled on the core", "DNS using TCP instead of UDP", "The trunk link running at 10 Gbps full duplex"], 0, ["Correct.", "Unrelated.", "Unrelated.", "Unrelated."]),
           ("What happens when a switch's MAC table is full?", ["It floods frames for unknown MACs out all ports", "It shuts down every port automatically", "It starts routing between all VLANs", "It changes every port to a trunk"], 0, ["Correct.", "Not default behaviour.", "No.", "No."])], NOTE))

L2 = mk(M, 2, O, "DNS attacks, rogue devices and evil twins", SRC,
 head("Fake answers, fake servers, fake networks", ["Users trust the network to give them the right address, the right DNS answer and the right Wi-Fi. Each of those can be faked by an unauthorised device."],
      ("Rogue device scenarios are common: hosts get the wrong gateway, or users connect to a lookalike SSID.", NOTE),
      ["Recognise DNS poisoning and spoofing", "Recognise rogue DHCP servers and rogue APs", "Explain evil twins and their defences"],
      ("Classic: clients get a wrong gateway from an unknown DHCP server -> rogue DHCP -> DHCP snooping.", "")) + [
  S("concept", "Conceptual explanation", "Faking network services", [
    T(["Threat", "What it is", "Defence"], ["DNS poisoning / spoofing", "False DNS records cached or injected so names resolve to the wrong IP", "DNSSEC, secure resolvers, patching, DNS over TLS/HTTPS"],
      ["Rogue DHCP", "An unauthorised DHCP server hands out wrong gateway or DNS settings", "DHCP snooping (trusted ports only)"], ["Rogue AP", "An unauthorised access point plugged into the wired network", "Wireless intrusion detection, 802.1X/NAC on switch ports"],
      ["Evil twin", "A malicious AP copying a real SSID to lure clients", "WPA3/802.1X with server certificate validation, WIDS, user training"]),
    C("must", "A rogue AP bypasses perimeter controls; an evil twin targets users directly.", "")], ""),
  S("technical", "Technical explanation", "Spotting them", [
    UL("Rogue DHCP: ipconfig shows an unfamiliar DHCP server address and gateway.", "DNS poisoning: nslookup from one resolver gives a different answer than an authoritative server.",
       "Rogue AP: a wireless survey finds an SSID or BSSID not in the inventory, often on a wired port's MAC.", "Evil twin: same SSID, different BSSID and often a stronger signal; 802.1X clients see an unexpected certificate."),
    C("tip", "Compare BSSIDs, not SSIDs, when hunting evil twins.", "")], ""),
  S("example", "Real-world example", "The home router under a desk", [
    DEMO(("Symptom", "Some users get 192.168.0.x addresses and can't reach internal apps."), ("Check", "ipconfig /all shows DHCP Server 192.168.0.1, not the corporate server."),
         ("Cause", "A staff member plugged in a home router to get extra ports."), ("Fix", "Remove it and enable DHCP snooping so only uplinks are trusted for DHCP offers.")), C("compare", "Rogue DHCP is often accidental, but the defence is the same.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Several PCs received a gateway of 192.168.1.1 from an unknown server, and the company network uses 10.20.0.0/16. What is the BEST preventive control?", ["DHCP snooping", "Port mirroring", "Link aggregation", "A longer lease time"], 0,
        ["Correct. Only trusted ports can send DHCP offers.", "Copies traffic for analysis.", "Bundles links.", "Rogue server still answers."], "Who may offer leases?",
        [("Users see two networks named CorpWiFi; one has a different BSSID and stronger signal in the lobby. What is MOST likely?", ["An evil twin access point", "Normal band steering", "A channel bonding error", "A DHCP scope that is full"], 0,
          ["Correct.", "Band steering uses the real infrastructure BSSIDs.", "Not a second network.", "Unrelated to SSIDs."])])], ""),
 ] + tail(["'Same SSID means same network.' Evil twins copy SSIDs.", "'Rogue APs are always malicious.' Many are well-meaning employees, still a risk.", "'DNSSEC encrypts DNS.' It signs records; DoT/DoH encrypt."],
          ("DNSSEC provides integrity and authenticity, not confidentiality.", ""), ["DNS poisoning -> DNSSEC and secure resolvers.", "Rogue DHCP -> DHCP snooping.", "Rogue AP/evil twin -> WIDS, 802.1X, certificate validation."],
          [("What does DNSSEC provide?", ["Signed DNS records that can be validated", "Encryption of all DNS queries", "Faster recursive lookups through caching", "Automatic DHCP reservations"], 0, ["Correct.", "That's DoT/DoH.", "Not its purpose.", "Unrelated."]),
           ("An AP not in inventory is found plugged into a conference room jack. This is a:", ["Rogue access point", "Evil twin access point", "Wireless controller", "Mesh repeater"], 0, ["Correct.", "Evil twins imitate SSIDs to lure users.", "Authorised.", "Authorised."]),
           ("Which check BEST distinguishes an evil twin from a real AP?", ["Compare the BSSID with the inventory", "Compare the SSID with the inventory", "Check the client's IPv6 address", "Check the switch's VTP domain"], 0, ["Correct.", "SSIDs are copied.", "Unrelated.", "Unrelated."]),
           ("How does 802.1X with server certificate validation help against evil twins?", ["Clients refuse a server they can't verify", "It hides the SSID from attackers", "It disables the 2.4 GHz band", "It shortens the DHCP lease"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Names resolve to the wrong IP only when using one internal resolver. What is MOST likely?", ["That resolver's cache was poisoned", "The client's NIC duplex is wrong", "The default gateway is down", "The switch port is err-disabled"], 0, ["Correct.", "Would affect all traffic.", "Nothing would work.", "No connectivity at all."])], NOTE))

L3 = mk(M, 3, O, "DoS, on-path, social engineering and malware", SRC,
 head("The broad threat picture", ["Not every attack targets a protocol. Some exhaust resources, some sit between two parties, and many target people."],
      ("Expect scenarios describing symptoms; name the attack and pick the defence.", NOTE),
      ["Recognise DoS and DDoS", "Describe on-path attacks", "Identify phishing, tailgating, shoulder surfing and dumpster diving", "Recognise malware effects on a network"],
      ("Classic: many sources overwhelming one service = DDoS; someone follows staff through a secure door = tailgating.", "")) + [
  S("concept", "Conceptual explanation", "Attack categories", [
    T(["Attack", "Description", "Defences"], ["DoS / DDoS", "Overwhelm a service from one / many sources", "Upstream scrubbing, rate limiting, CDN, redundancy"],
      ["On-path (formerly man-in-the-middle)", "Attacker relays or alters traffic between two parties", "Encryption with authentication (TLS, VPN), DAI, certificate checks"],
      ["Malware", "Malicious software: worms, ransomware, trojans", "Patching, endpoint protection, segmentation, backups"]),
    C("must", "DDoS hits availability; on-path attacks hit confidentiality and integrity.", "")], ""),
  S("technical", "Technical explanation", "Social engineering", [
    T(["Technique", "What it looks like", "Defence"], ["Phishing", "Fake emails or messages leading to credential theft or malware", "Training, email filtering, MFA"],
      ["Tailgating / piggybacking", "Following an authorised person through a secured door", "Mantraps (access control vestibules), guards, badge rules"], ["Shoulder surfing", "Watching someone type a password or PIN", "Privacy screens, awareness"],
      ["Dumpster diving", "Searching discarded paper or devices for information", "Shredding, secure disposal"]),
    C("tip", "Social engineering defences are mostly policy, training and physical controls.", "")], ""),
  S("example", "Real-world example", "Ransomware and segmentation", [
    DEMO(("Event", "A user opens a phishing attachment; ransomware starts encrypting shares."), ("Spread", "It tries to reach other subnets over SMB."),
         ("Containment", "ACLs between VLANs block SMB from user VLANs to servers except the file server; the infected PC is isolated."), ("Recovery", "Files are restored from offline backups.")), C("compare", "Phishing is the entry; segmentation and backups limit the damage.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A website becomes unreachable as traffic from thousands of IP addresses worldwide saturates the ISP link. What is this?", ["A distributed denial-of-service attack", "An on-path attack against TLS", "A rogue DHCP server on the LAN", "A VLAN hopping attempt from a user port"], 0,
        ["Correct.", "Would intercept, not overwhelm.", "Local addressing problem.", "Local Layer 2 issue."], "Many sources.",
        [("Someone without a badge walks in behind an employee through a secure door. This is:", ["Tailgating", "Shoulder surfing", "Dumpster diving", "Phishing"], 0,
          ["Correct.", "Watching input.", "Searching rubbish.", "Fake messages."])])], ""),
 ] + tail(["'A firewall stops DDoS.' Large floods saturate the link before it; upstream help is needed.", "'On-path only happens on Wi-Fi.' ARP spoofing works on wired LANs too.", "'Social engineering is not a network topic.' It's on the exam."],
          ("An access control vestibule (mantrap) stops tailgating.", ""), ["DoS/DDoS, on-path, malware.", "Phishing, tailgating, shoulder surfing, dumpster diving."],
          [("Which control BEST stops tailgating?", ["An access control vestibule", "A stronger password policy", "A privacy screen on monitors", "Port security on switches"], 0, ["Correct.", "Logical, not physical.", "Shoulder surfing.", "Network access."]),
           ("Which control BEST reduces the impact of on-path attacks?", ["Encryption with authentication, such as TLS", "A shorter DHCP lease time for clients", "A larger MAC address table on switches", "Disabling ICMP on routers"], 0, ["Correct.", "No.", "No.", "No."]),
           ("A large volumetric DDoS is BEST mitigated by:", ["An upstream scrubbing or DDoS protection service", "Adding a second internal DNS server", "Enabling STP PortFast on access ports", "Raising the server's local disk quota"], 0, ["Correct.", "Doesn't relieve the link.", "Unrelated.", "Unrelated."]),
           ("Shredding paper and wiping old drives defends against:", ["Dumpster diving", "Shoulder surfing", "Evil twin attacks", "VLAN hopping"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Which network control limits ransomware spreading between departments?", ["Segmentation with ACLs between VLANs", "A higher Wi-Fi transmit power", "A single flat /16 network", "Disabling NTP on servers"], 0, ["Correct.", "No.", "Helps spread.", "No."])], NOTE))

L4 = mk(M, 4, O, "Device hardening and NAC", SRC,
 head("Locking down the network itself", ["Network devices ship with defaults designed to be easy, not safe. Hardening removes that ease from attackers; network access control decides which endpoints may connect at all."],
      ("Expect best-practice picks: change defaults, disable unused ports, use secure management protocols.", ""),
      ["Apply device hardening steps", "Explain NAC, 802.1X and MAC filtering", "Choose key management and secure management protocols"],
      ("Classic: unused switch ports -> shut down and place in an unused VLAN.", "")) + [
  S("concept", "Conceptual explanation", "Hardening checklist", [
    UL("Change default passwords and accounts; use unique, strong credentials.", "Disable unused switch ports and assign them to a parking VLAN.", "Disable unneeded services (Telnet, HTTP management, unused protocols).",
       "Use SSH, HTTPS and SNMPv3 for management.", "Keep firmware patched.", "Manage keys and certificates: rotate, protect private keys, revoke when compromised."),
    C("must", "Telnet sends credentials in clear text; replace it with SSH.", "")], ""),
  S("technical", "Technical explanation", "Network access control", [
    T(["Method", "How it works", "Limitation"], ["802.1X", "Supplicant authenticates to an authenticator (switch/AP) checked by a RADIUS server", "Needs supplicant support; use MAB for printers and similar"],
      ["MAC filtering", "Allow only listed MACs", "MACs are easily spoofed; weak alone"], ["Posture assessment (NAC)", "Checks patch level, antivirus and so on before full access", "Needs agents or integration"]),
    C("tip", "Combine 802.1X with a quarantine VLAN for devices that fail posture checks.", "")], ""),
  S("example", "Real-world example", "Hardening a new switch", [
    LOG(["! illustrative hardening outline", "no ip http server", "ip http secure-server", "line vty 0 15", " transport input ssh", "interface range gi1/0/40-48", " switchport access vlan 999", " shutdown", "snmp-server group NETOPS v3 priv"]),
    C("compare", "Generic outline; exact syntax depends on the vendor.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "An audit finds switches managed with Telnet and default admin credentials. What is the BEST remediation?", ["Change the credentials and allow only SSH", "Move Telnet to a non-standard port", "Enable jumbo frames on management", "Allow Telnet only during the day"], 0,
        ["Correct.", "Still clear text.", "Unrelated.", "Still clear text."], "Encrypt management.",
        [("Why is MAC filtering weak on its own?", ["MAC addresses can be spoofed easily", "MAC addresses change on every reboot", "It works only on fiber connections", "It blocks all DHCP traffic"], 0,
          ["Correct.", "Normally stable.", "No.", "No."])])], ""),
 ] + tail(["'Disabling unused ports is overkill.' It's a basic hardening step.", "'MAC filtering is strong security.' Easily spoofed.", "'SNMPv2c is fine with a long community string.' It's clear text; use SNMPv3."],
          ("Put shut-down ports in an unused VLAN so an accidental 'no shutdown' doesn't land on production.", ""), ["Change defaults, disable unused ports and services, patch, use secure management.", "NAC: 802.1X, MAC filtering (weak), posture checks."],
          [("In 802.1X, which component is the switch or AP?", ["The authenticator", "The supplicant", "The authentication server", "The certificate authority"], 0, ["Correct.", "The client.", "RADIUS.", "Issues certificates."]),
           ("Which SNMP version supports encryption and authentication?", ["SNMPv3", "SNMPv1", "SNMPv2c", "SNMPv2 with community 'private'"], 0, ["Correct.", "No.", "No.", "Still clear text."]),
           ("A laptop fails the antivirus posture check. What should NAC typically do?", ["Place it in a quarantine/remediation VLAN", "Grant it full access but log it", "Disable the switch port permanently", "Give it a static public IP"], 0, ["Correct.", "Defeats NAC.", "Too harsh; remediation is normal.", "No."]),
           ("Which is a key management best practice?", ["Rotate keys and revoke compromised ones", "Share private keys among admins", "Store keys in public file shares", "Never expire any certificate"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Printers without 802.1X support can often use:", ["MAC authentication bypass (MAB)", "Telnet-based authentication", "SNMPv1 community strings", "A shared admin password"], 0, ["Correct.", "Insecure.", "Not authentication.", "Not NAC."])]))

L5 = mk(M, 5, O, "ACLs, filtering and zones", SRC,
 head("Deciding what traffic may pass", ["Once the network is segmented, rules decide what crosses between segments: ACLs on routers, firewall policies, URL and content filters, and zones such as the screened subnet."],
      ("ACL questions test rule order and the implicit deny.", ""),
      ["Read and order ACL rules", "Explain URL and content filtering", "Describe trusted, untrusted and screened subnet zones"],
      ("Classic: public web server -> screened subnet (DMZ); rules processed top-down with implicit deny at the end.", "")) + [
  S("concept", "Conceptual explanation", "ACL logic", [
    UL("Rules are checked top-down; the first match wins.", "An implicit deny drops anything not permitted.", "Put specific rules above general ones.", "Apply ACLs as close as sensible to the source (extended) or the destination (standard), depending on type."),
    C("must", "A broad 'permit any' above a specific deny makes the deny useless.", "")], ""),
  S("technical", "Technical explanation", "Filtering and zones", [
    T(["Item", "Purpose"], ["URL filtering", "Block or allow websites by category or address"], ["Content filtering", "Inspect content for malware, file types or data leaks"],
      ["Trusted zone", "Internal network"], ["Untrusted zone", "Internet"], ["Screened subnet (DMZ)", "Hosts public services; isolated from internal network"]),
    C("tip", "Internet -> screened subnet allowed for the service; screened subnet -> internal only what is needed.", "")], ""),
  S("example", "Real-world example", "Ordering rules", [
    LOG(["10 permit tcp any host 203.0.113.10 eq 443", "20 deny   tcp any host 203.0.113.10 eq 22", "30 permit tcp 10.0.5.0/24 host 203.0.113.10 eq 22", "(implicit deny all)"]),
    C("compare", "Rule 30 never matches: rule 20 already denies all SSH. Move 30 above 20 to let admins in.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "In the ACL above, admins on 10.0.5.0/24 can't SSH to the server. What is the fix?", ["Move the admin permit rule above the SSH deny", "Add a permit any any at the very end", "Change the deny rule to UDP port 22", "Remove the HTTPS permit rule entirely"], 0,
        ["Correct. First match wins.", "Too broad, and rule 20 still matches first.", "SSH uses TCP; breaks the intent.", "Breaks the web service."], "Order matters.",
        [("Where should a public web server be placed?", ["In a screened subnet", "On the internal user VLAN", "On the guest Wi-Fi network", "On the management VLAN"], 0,
          ["Correct.", "Exposes internal hosts.", "Wrong trust level.", "Exposes management."])])], ""),
 ] + tail(["'ACLs process all rules and pick the best.' First match wins.", "'No deny rule means allow.' The implicit deny blocks it.", "'A DMZ is fully trusted.' It is semi-trusted and isolated."],
          ("Always check for an earlier, broader rule when a specific rule doesn't work.", ""), ["Top-down, first match, implicit deny.", "URL and content filtering.", "Trusted, untrusted and screened subnet zones."],
          [("What happens to traffic that matches no ACL rule?", ["It is denied by the implicit deny", "It is permitted by default", "It is sent to the DMZ automatically", "It is logged and then permitted"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Blocking gambling websites by category is:", ["URL filtering", "Port security", "DHCP snooping", "NAT overload"], 0, ["Correct.", "Switch feature.", "Switch feature.", "Address translation."]),
           ("Which zone is normally the internet?", ["Untrusted", "Trusted", "Screened subnet", "Management"], 0, ["Correct.", "Internal.", "Public services.", "Admin."]),
           ("Why place specific rules above general ones?", ["The first matching rule is applied", "Routers read ACLs bottom-up", "General rules are ignored", "It reduces CPU temperature"], 0, ["Correct.", "Top-down.", "No.", "No."]),
           ("Traffic from the screened subnet to the internal network should be:", ["Limited to only what is required", "Fully allowed in both directions", "Allowed for any TCP port", "Routed through the guest VLAN"], 0, ["Correct.", "Defeats isolation.", "Too broad.", "No."])], "Module 17 complete."))

LESSONS = [L1, L2, L3, L4, L5]
