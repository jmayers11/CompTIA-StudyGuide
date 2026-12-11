from n10lib import *

SRC = ["CompTIA Network+ N10-009 exam objectives (2.2)", "IEEE 802.1Q (VLAN tagging), IEEE 802.1D/802.1w (spanning tree), IEEE 802.1AX (link aggregation)"]
M = "m09"; O = ["2.2"]

L1 = mk(M, 1, O, "How a switch learns and forwards", SRC,
 head("The switch's notebook", ["A switch starts with an empty table. Within seconds of traffic flowing, it knows which device sits on which port, and stops sending frames everywhere."],
      ("Understanding MAC learning explains flooding, MAC flooding attacks and many 'wrong port' problems.", ""),
      ["Explain how a switch builds its MAC address table", "Describe flooding of unknown unicast and broadcast frames", "Read show mac-address-table output"],
      ("Expect questions on what a switch does with an unknown destination MAC.", "")) + [
  S("concept", "Conceptual explanation", "Learn, forward, flood", [
    UL("Learn: the switch records each frame's SOURCE MAC against the port it arrived on.", "Forward: if the DESTINATION MAC is in the table, the frame goes out that one port.",
       "Flood: if the destination is unknown, or it's a broadcast, the frame goes out every port in the VLAN except the one it came in on.", "Age out: entries expire if a device goes quiet (often after about 5 minutes)."),
    C("must", "Switches learn from source addresses and forward on destination addresses.", "")], ""),
  S("technical", "Technical explanation", "Reading the table", [
    LOG("Vlan  Mac Address       Type     Ports", "  10  0011.2233.4455    DYNAMIC  Gi1/0/5", "  10  0011.2233.66aa    DYNAMIC  Gi1/0/7", "  20  00aa.bbcc.ddee    DYNAMIC  Gi1/0/24"),
    C("tip", "Many MAC addresses on one access port often means an unmanaged switch or hub was plugged in there.", "On an uplink or trunk port, many MACs are normal.")], ""),
  S("example", "Real-world example", "Finding a device", [
    DEMO(("Question", "Which port is the printer with MAC 0011.2233.66aa on?"), ("Look up", "show mac-address-table address 0011.2233.66aa returns Gi1/0/7 in VLAN 10."),
         ("Confirm", "The cable map says Gi1/0/7 runs to room 214, where the printer is."), ("Use", "This is how techs trace devices without walking the building.")), C("compare", "MAC table = layer 2 location; ARP table = IP-to-MAC mapping.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A switch receives a unicast frame for a MAC address that isn't in its table. What does it do?", ["Floods it out all other ports in the VLAN", "Drops it and sends an error to the sender", "Sends it only to the default gateway port", "Holds it until the address is learned"], 0,
        ["Correct. Unknown unicast frames are flooded within the VLAN.", "Switches don't drop unknown unicast; they flood.", "Switches don't route to a gateway; that's a router's job.", "Switches don't queue frames waiting to learn addresses."], "What does a switch do when it doesn't know?",
        [("Which address does a switch record to build its MAC table?", ["The source MAC of each incoming frame", "The destination MAC of each frame", "The source IP of each packet", "The gateway IP of each host"], 0,
          ["Correct. Learning uses source addresses.", "Destination addresses are used for forwarding, not learning.", "Layer 2 switching doesn't use IP addresses.", "Gateways aren't part of MAC learning."])])], ""),
 ] + tail(["'Switches send every frame to every port.' Only unknown and broadcast frames are flooded.", "'The MAC table is permanent.' Dynamic entries age out.", "'Broadcasts stay on one port.' They flood across the VLAN."],
          ("Learning uses the source MAC; forwarding uses the destination MAC.", ""), ["Learn source MACs, forward by destination MAC.", "Flood unknown unicast and broadcasts within the VLAN.", "Entries age out when devices go quiet."],
          [("What is the main purpose of a switch's MAC address table?", ["To forward frames only to the port where the destination lives", "To assign an IP address to the device on each port", "To translate private addresses into public addresses", "To store the routing table used for remote networks"], 0,
            ["Correct.", "That's DHCP.", "That's NAT.", "That's a router's routing table."]),
           ("Where are broadcast frames sent by a switch?", ["Out every port in the same VLAN except the source", "Only to the port with the lowest number", "Only to the router's uplink port", "Nowhere; switches block broadcasts"], 0,
            ["Correct.", "Port number doesn't matter.", "Broadcasts go to all ports in the VLAN.", "Switches forward broadcasts within the VLAN."]),
           ("A technician sees 40 MAC addresses learned on one user's access port. What is the MOST likely reason?", ["An unauthorised switch or hub is connected there", "The user's PC has 40 network cards installed", "The port is configured as a trunk to the core", "DHCP gave the PC 40 different addresses"], 0,
            ["Correct.", "Extremely unlikely.", "Possible on a trunk, but this is a user access port.", "DHCP doesn't create MAC addresses."]),
           ("What happens to a MAC table entry when a device stops sending traffic for a long time?", ["It ages out and is removed", "It is copied to the router", "It is converted to a static entry", "It is broadcast to all switches"], 0,
            ["Correct.", "Routers don't receive MAC tables.", "Entries don't become static automatically.", "Switches don't broadcast their tables."]),
           ("Which command shows which port a MAC address was learned on?", ["show mac-address-table", "show route", "show power", "show config"], 0,
            ["Correct.", "Shows the routing table.", "Shows PoE usage.", "Shows the running configuration."])]))

L2 = mk(M, 2, O, "VLANs, trunks and 802.1Q", SRC,
 head("Many networks on one switch", ["Finance, HR and guests can all plug into the same physical switch but live on separate networks. VLANs make that possible, and trunks carry many VLANs between switches."],
      ("VLAN mistakes are one of the most common causes of 'link is up but nothing works'.", ""),
      ["Explain what a VLAN is", "Compare access and trunk ports", "Describe 802.1Q tagging", "Explain the VLAN database"],
      ("Expect scenarios with a device in the wrong VLAN or a VLAN missing from a trunk.", "")) + [
  S("concept", "Conceptual explanation", "Access vs. trunk", [
    T(["Port type", "Carries", "Tagged?", "Connects to"], ["Access", "One VLAN", "No (untagged)", "End devices: PCs, printers"], ["Trunk", "Many VLANs", "Yes, 802.1Q tags (except native VLAN)", "Other switches, routers, hypervisors, APs"]),
    C("must", "An 802.1Q tag carries a 12-bit VLAN ID: usable VLANs 1-4094.", "Each VLAN is its own broadcast domain.")], ""),
  S("technical", "Technical explanation", "The VLAN database and allowed lists", [
    UL("Switches keep a VLAN database: a VLAN must exist on the switch before ports can use it.", "Trunks can be limited to an allowed VLAN list.",
       "If a VLAN is missing from a trunk's allowed list, devices in that VLAN on the far switch are cut off.", "Inter-VLAN traffic needs a router or layer 3 switch."),
    C("tip", "Same VLAN works on one switch but not across switches? Check the trunk's allowed VLANs.", "")], ""),
  S("example", "Real-world example", "Printers on the second floor", [
    DEMO(("Symptom", "Second-floor printers (VLAN 30) are unreachable; first-floor ones work."), ("Check", "show vlan on the second-floor switch shows VLAN 30 exists and ports are in it."),
         ("Trunk", "The trunk to the core allows VLANs 10, 20 only."), ("Fix", "Add VLAN 30 to the trunk's allowed list; printers come back.")), C("compare", "Access port = one untagged VLAN; trunk = many tagged VLANs.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A new PC has link but can't reach anything; other PCs on the same switch work. The port is in VLAN 99, but the department uses VLAN 20. What is the fix?", ["Change the access port to VLAN 20", "Convert the port into a trunk", "Replace the patch cable", "Reboot the core router"], 0,
        ["Correct. The device is in the wrong VLAN.", "End devices normally use access ports.", "Link is up, so the cable works.", "The issue is local to the port's VLAN."], "Which network is the PC actually on?",
        [("How many bits does the 802.1Q VLAN ID field use?", ["12", "8", "16", "24"], 0, ["Correct, giving 4,096 values (1-4094 usable).", "Too few.", "Not the VLAN ID size.", "That's VXLAN's identifier."])])], ""),
 ] + tail(["'VLANs need separate switches.' One switch can host many VLANs.", "'Devices in different VLANs can talk directly.' They need routing.", "'A trunk carries every VLAN automatically.' Allowed lists can restrict it."],
          ("Each VLAN is a separate broadcast domain.", ""), ["Access ports: one untagged VLAN.", "Trunks: many VLANs with 802.1Q tags.", "VLANs must exist in the database and be allowed on trunks."],
          [("Which port type connects a switch to another switch carrying several VLANs?", ["Trunk port", "Access port", "Console port", "Mirror port"], 0, ["Correct.", "Carries one VLAN.", "Management only.", "Copies traffic."]),
           ("What separates broadcast domains on a single switch?", ["VLANs", "Port speed settings", "MAC address aging", "PoE budgets"], 0, ["Correct.", "Speed doesn't separate broadcasts.", "Aging doesn't separate broadcasts.", "Power doesn't separate broadcasts."]),
           ("Devices in VLAN 10 and VLAN 20 need to communicate. What is required?", ["A router or layer 3 switch", "A longer trunk cable", "A second VLAN database", "An unmanaged hub"], 0, ["Correct.", "Cables don't route.", "Not needed.", "Hubs don't route."]),
           ("Which standard adds VLAN tags to Ethernet frames?", ["802.1Q", "802.3af", "802.11ac", "802.1X"], 0, ["Correct.", "PoE.", "Wi-Fi.", "Port authentication."]),
           ("A VLAN works on its local switch but not across the uplink. What should be checked FIRST?", ["The trunk's allowed VLAN list", "The PCs' DNS settings", "The router's NAT rules", "The AP's channel width"], 0, ["Correct.", "DNS isn't layer 2.", "NAT isn't involved.", "Not wireless."])]))

L3 = mk(M, 3, O, "Native and voice VLANs, SVIs", SRC,
 head("Special VLAN roles", ["Some VLAN settings trip people up: the native VLAN that travels untagged on a trunk, the voice VLAN that lets a phone and PC share one port, and the switch virtual interface that gives a VLAN an IP address."],
      ("Native VLAN mismatches and missing SVIs are common real-world faults.", ""),
      ["Explain the native VLAN and mismatch problems", "Describe how a voice VLAN works", "Explain what an SVI is for"],
      ("Expect: 'phone and PC on one port' = voice VLAN; 'inter-VLAN routing on a layer 3 switch' = SVI.", "")) + [
  S("concept", "Conceptual explanation", "Three roles", [
    T(["Feature", "What it does"], ["Native VLAN", "The one VLAN carried untagged on an 802.1Q trunk (VLAN 1 by default)"], ["Voice VLAN", "Lets an IP phone tag its voice traffic into a separate VLAN while the PC behind it stays in the data VLAN"],
      ["SVI", "A virtual layer 3 interface for a VLAN, used for management or as the VLAN's default gateway on a layer 3 switch"]),
    C("must", "Both ends of a trunk must use the same native VLAN.", "A mismatch leaks traffic between VLANs and causes errors.")], ""),
  S("technical", "Technical explanation", "Good practice", [
    UL("Change the native VLAN from VLAN 1 to an unused VLAN to reduce VLAN-hopping risk.", "Voice VLANs let QoS treat voice traffic separately.",
       "An SVI such as 'interface vlan 20' with 10.0.20.1 becomes the gateway for VLAN 20 hosts.", "An SVI is only up when the VLAN exists and at least one port in that VLAN is up (on most platforms)."),
    C("tip", "Inter-VLAN routing on a layer 3 switch = SVIs plus IP routing enabled.", "")], ""),
  S("example", "Real-world example", "The phone and the laptop", [
    DEMO(("Setup", "Desk port Gi1/0/12: access VLAN 20 (data), voice VLAN 50."), ("Phone", "The phone tags its packets with VLAN 50; the switch prioritises them."),
         ("Laptop", "The laptop plugs into the phone's PC port; its untagged frames land in VLAN 20."), ("Gateway", "SVIs for VLAN 20 and 50 on the distribution switch route between them.")), C("compare", "Voice VLAN separates traffic on one cable; SVIs give each VLAN a gateway.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "An IP phone and a PC must share one switch port, with voice and data kept on separate VLANs. What should be configured?", ["A voice VLAN on the access port", "Two native VLANs on the trunk", "A separate SVI on the phone", "Link aggregation on the port"], 0,
        ["Correct.", "A trunk has only one native VLAN, and this is an access port.", "Phones don't host SVIs; switches do.", "Aggregation bundles links; it doesn't separate VLANs."], "Phone tags voice; PC stays untagged.",
        [("What carries traffic untagged on an 802.1Q trunk?", ["The native VLAN", "The voice VLAN", "Every VLAN above 1000", "The management SVI"], 0,
          ["Correct.", "Voice VLAN traffic is tagged.", "VLAN number doesn't make it untagged.", "An SVI is a layer 3 interface, not a trunk setting."])])], ""),
 ] + tail(["'The native VLAN is the most secure VLAN.' Leaving it as VLAN 1 is a known risk.", "'A voice VLAN needs a second cable.' Phone and PC share one port.", "'An SVI is a physical port.' It's virtual."],
          ("Native VLAN must match on both ends of a trunk.", ""), ["Native VLAN: untagged on trunks; match both ends; avoid VLAN 1.", "Voice VLAN: phone + PC on one port.", "SVI: layer 3 interface for a VLAN."],
          [("What is a common symptom of a native VLAN mismatch?", ["Traffic leaks between VLANs and the switch logs errors", "PoE devices lose power on every access port", "Wireless clients receive 169.254 addresses", "Fiber uplinks show no light received at all"], 0,
            ["Correct.", "PoE isn't affected.", "Not this cause.", "Physical layer issue, unrelated."]),
           ("Why change the native VLAN away from VLAN 1?", ["To reduce VLAN-hopping risk", "To increase trunk bandwidth", "To enable jumbo frames", "To turn off spanning tree"], 0, ["Correct.", "No effect on bandwidth.", "Unrelated.", "Unrelated."]),
           ("What does a switch virtual interface provide?", ["A layer 3 interface for a VLAN", "A second power supply for the switch", "A fiber transceiver slot", "A wireless SSID broadcast"], 0, ["Correct.", "No.", "No.", "No."]),
           ("A voice VLAN mainly allows:", ["Voice traffic to be separated and prioritised", "IP phones to work without any power source", "Desk PCs to bypass the perimeter firewall", "Trunk links to carry frames with no tags"], 0, ["Correct.", "Phones still need PoE or a power adapter.", "No.", "No."]),
           ("Which configuration makes a layer 3 switch the gateway for VLAN 30 hosts?", ["An SVI for VLAN 30 with an IP address", "VLAN 30 set as the native VLAN", "A voice VLAN on every port", "Port mirroring for VLAN 30"], 0, ["Correct.", "Native VLAN is a trunk setting.", "Not related.", "Mirroring copies traffic."])]))

L4 = mk(M, 4, O, "Spanning tree", SRC,
 head("Redundant links without loops", ["Two links between switches give resilience, but at layer 2 they create a loop. Broadcasts circle forever, MAC tables flap and the network melts down in seconds. Spanning Tree Protocol (STP) blocks the extra paths until they're needed."],
      ("STP is why redundant switch links don't destroy networks.", ""),
      ["Explain why layer 2 loops are dangerous", "Describe root bridge election and port roles", "Name STP port states", "Explain RSTP, PortFast and BPDU guard"],
      ("Classic: lowest bridge ID becomes root; ports block to prevent loops.", "")) + [
  S("concept", "Conceptual explanation", "How STP builds a tree", [
    UL("Switches exchange BPDUs and elect a root bridge: the lowest bridge ID (priority, then MAC address).", "Each non-root switch picks a root port: its best path towards the root.",
       "Each segment gets one designated port; remaining ports become blocking (alternate) ports.", "If an active link fails, a blocked port can move to forwarding."),
    C("must", "Lowest bridge ID wins the root election. Set priority deliberately so the core switch is root.", "")], ""),
  S("technical", "Technical explanation", "States and enhancements", [
    T(["802.1D state", "Forwards data?", "Learns MACs?"], ["Blocking", "No", "No"], ["Listening", "No", "No"], ["Learning", "No", "Yes"], ["Forwarding", "Yes", "Yes"], ["Disabled", "No", "No"]),
    UL("RSTP (802.1w) converges much faster than classic STP.", "PortFast lets access ports skip straight to forwarding for end devices.", "BPDU guard shuts an access port down if it receives a BPDU, stopping a rogue switch from joining."),
    C("tip", "Loop + broadcast storm + flapping MAC addresses = check STP.", "")], ""),
  S("example", "Real-world example", "The meeting-room loop", [
    DEMO(("Event", "Someone plugs both ends of a patch cable into a small desk switch connected to the network."), ("Storm", "With STP disabled on that switch, broadcasts loop; the floor slows to a crawl."),
         ("Protection", "BPDU guard on the wall port detects the BPDU and puts the port into err-disabled."), ("Result", "Only that port goes down; the rest of the network stays up.")), C("compare", "STP blocks loops; BPDU guard stops unexpected switches on edge ports.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which switch becomes the STP root bridge?", ["The switch with the lowest bridge ID", "The switch with the most ports", "The switch with the newest firmware", "The switch with the highest MAC address"], 0,
        ["Correct. Priority first, then MAC as a tiebreaker.", "Port count doesn't matter.", "Firmware doesn't matter.", "Lowest, not highest."], "Lowest wins.",
        [("Which feature disables an access port if another switch is plugged into it?", ["BPDU guard", "PortFast", "Port mirroring", "Link aggregation"], 0,
          ["Correct.", "PortFast speeds up edge ports; it doesn't protect them alone.", "Mirroring copies traffic.", "Aggregation bundles links."])])], ""),
 ] + tail(["'Blocked ports are broken.' They're intentionally standing by.", "'STP balances traffic over all links.' Classic STP blocks redundant links.", "'PortFast should be used on trunks.' It's for edge ports to end devices."],
          ("Lowest bridge ID = root; don't leave election to chance.", ""), ["STP prevents layer 2 loops by blocking redundant paths.", "Root bridge: lowest bridge ID.", "RSTP is faster; PortFast and BPDU guard protect edge ports."],
          [("What problem does STP prevent?", ["Layer 2 switching loops and broadcast storms", "Duplicate IP address conflicts on a subnet", "Co-channel interference between nearby APs", "Expired TLS certificates on web servers"], 0,
            ["Correct.", "That's a layer 3 issue.", "Wireless issue.", "Unrelated."]),
           ("In which classic STP state does a port learn MAC addresses but not forward data?", ["Learning", "Blocking", "Listening", "Forwarding"], 0, ["Correct.", "No learning.", "No learning.", "It forwards too."]),
           ("Which version of STP converges fastest?", ["RSTP (802.1w)", "Classic STP (802.1D)", "Disabled STP", "VTP"], 0, ["Correct.", "Slower.", "No protection.", "VTP shares VLANs, not STP."]),
           ("What does PortFast do?", ["Moves an edge port straight to forwarding", "Doubles the speed of a trunk", "Blocks all BPDUs on trunks", "Assigns ports to the root bridge"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Users report a very slow network, and switch logs show MAC addresses flapping between ports. What is MOST likely?", ["A switching loop", "A DNS outage", "An expired DHCP scope", "A weak Wi-Fi signal"], 0, ["Correct.", "Wouldn't cause flapping.", "Wouldn't cause flapping.", "Wouldn't cause flapping."])]))

L5 = mk(M, 5, O, "Link aggregation, speed, duplex and MTU", SRC,
 head("Getting the most from a link", ["Two switches need more than one link's bandwidth between them; a server's transfers crawl because of a duplex mismatch; storage traffic needs bigger frames. These are interface settings every tech must get right."],
      ("Interface settings cause many 'slow but working' tickets.", ""),
      ["Explain link aggregation and LACP", "Describe speed and duplex mismatches", "Explain MTU and jumbo frames"],
      ("Classic: duplex mismatch = slow transfers, late collisions and CRC errors.", "")) + [
  S("concept", "Conceptual explanation", "Link aggregation", [
    UL("Link aggregation bundles several physical links into one logical link for more bandwidth and redundancy.", "LACP (IEEE 802.1AX, formerly 802.3ad) negotiates the bundle automatically.",
       "STP treats the bundle as one link, so no ports are blocked.", "All member links should share the same speed, duplex and VLAN settings."),
    C("must", "Aggregation adds bandwidth across many flows; a single flow usually still uses one member link.", "")], ""),
  S("technical", "Technical explanation", "Speed, duplex and MTU", [
    T(["Setting", "Normal", "Problem"], ["Speed", "Auto-negotiated (or fixed on both ends)", "Mismatch: link may not come up"], ["Duplex", "Full duplex on both ends", "Mismatch: slow, late collisions, CRC errors"],
      ["MTU", "1500 bytes on Ethernet", "Mismatch: large packets dropped or fragmented"], ["Jumbo frames", "About 9000 bytes", "Must be enabled end to end, often for storage networks"]),
    C("tip", "Set both ends the same: both auto, or both fixed to the same values.", "")], ""),
  S("example", "Real-world example", "The slow backup server", [
    DEMO(("Symptom", "Backups crawl; ping works fine."), ("Counters", "show interface shows rising late collisions and CRC errors."),
         ("Cause", "The server NIC is fixed at 1000/full; the switch port is left on auto and falls back to half duplex."), ("Fix", "Set both to auto (or both to 1000/full); errors stop and speed recovers.")), C("compare", "Duplex mismatch = errors; MTU mismatch = large packets fail while small ones work.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Small pings succeed across a storage link, but large transfers fail after jumbo frames were enabled on the servers only. What is the cause?", ["The switches' MTU doesn't match the servers'", "The duplex setting is half on both ends", "Spanning tree has blocked the link", "The VLAN is missing from the trunk"], 0,
        ["Correct. Jumbo frames must be enabled end to end.", "Duplex issues affect all sizes.", "A blocked link would fail for all traffic.", "Missing VLANs break all traffic."], "Small works, large fails.",
        [("Which protocol negotiates link aggregation bundles?", ["LACP", "LLDP", "STP", "VRRP"], 0, ["Correct.", "Discovers neighbours.", "Prevents loops.", "Gateway redundancy."])])], ""),
 ] + tail(["'Aggregation makes one file transfer faster.' A single flow usually uses one member link.", "'Hard-coding speed and duplex on one side is safest.' Mismatches follow if the other side is on auto.", "'Bigger MTU is always better.' It must match along the path."],
          ("Duplex mismatch shows late collisions and CRC errors.", ""), ["Link aggregation with LACP adds bandwidth and redundancy.", "Match speed and duplex on both ends.", "Standard MTU 1500; jumbo frames ~9000 end to end."],
          [("What is the standard Ethernet MTU?", ["1500 bytes", "9000 bytes", "576 bytes", "65,535 bytes"], 0, ["Correct.", "That's jumbo.", "Old minimum for some IPv4 hosts.", "Maximum IP packet size."]),
           ("Which symptom is MOST typical of a duplex mismatch?", ["Late collisions and slow transfers", "No link light at all", "169.254 addresses on clients", "DNS names failing to resolve"], 0, ["Correct.", "That's physical.", "That's DHCP.", "That's DNS."]),
           ("What is a benefit of link aggregation?", ["More bandwidth and redundancy between switches", "Automatic IP addressing for every client", "Encryption of all traffic between switches", "Longer copper cable runs beyond 100 m"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Jumbo frames are MOST often used for:", ["Storage and data-centre traffic", "Guest Wi-Fi networks", "Telephone lines", "Internet browsing from branches"], 0, ["Correct.", "Rarely.", "No.", "Internet paths use 1500."]),
           ("How does STP treat a working LACP bundle?", ["As one logical link", "As many separate looped links", "It disables the bundle", "It makes one member the root bridge"], 0, ["Correct.", "No.", "No.", "No."])]), )

LESSONS = [L1, L2, L3, L4, L5]
