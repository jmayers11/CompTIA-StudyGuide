from n10lib import *

SRC = ["CompTIA Network+ N10-009 exam objectives (5.3, 5.4)", "IEEE 802.1Q and 802.1D/w overviews", "IEEE 802.11 overview; vendor WLAN design guides (general concepts)"]
M = "m19"

L1 = mk(M, 1, ["5.3"], "Switching and VLAN problems", SRC,
 head("When Layer 2 misbehaves", ["A user plugs into a new desk and can't reach anything; a whole floor slows to a crawl; a new VLAN works on one switch but not the next. These are classic switching faults."],
      ("Expect symptom-to-cause questions: wrong VLAN, missing VLAN on a trunk, native VLAN mismatch, switching loop.", ""),
      ["Diagnose incorrect VLAN assignment and trunk problems", "Recognise switching loops and broadcast storms", "Use MAC and STP information to troubleshoot"],
      ("Classic: users in VLAN 40 on switch B can't reach VLAN 40 on switch A = VLAN not allowed on the trunk.", "")) + [
  S("concept", "Conceptual explanation", "Common faults", [
    T(["Fault", "Symptom", "Check"], ["Wrong access VLAN", "Host gets an address from the wrong subnet, or none", "show vlan / interface switchport"],
      ["VLAN missing on trunk", "VLAN works on one switch only", "Trunk allowed VLAN list"], ["Native VLAN mismatch", "CDP/LLDP warnings; untagged traffic in the wrong VLAN", "Native VLAN on both trunk ends"],
      ["Switching loop / broadcast storm", "Network-wide slowness, MAC flapping, high CPU, link lights solid", "STP status, MAC table moves"]),
    C("must", "A loop with STP disabled or misconfigured can take down a whole network in seconds.", "")], ""),
  S("technical", "Technical explanation", "STP and MAC clues", [
    UL("MAC flapping: the same MAC is learned on two ports repeatedly, a loop indicator.", "An unexpected root bridge (e.g., a desk switch with a low priority) can force traffic along poor paths.",
       "BPDU guard on access ports err-disables ports that receive BPDUs.", "Check the MAC table to find which port a device really sits on."),
    C("tip", "Set root bridge priorities deliberately on core switches.", "")], ""),
  S("example", "Real-world example", "The loop under the desk", [
    DEMO(("Symptom", "The whole second floor is unusable; switch CPU is at 100%."), ("Clue", "Logs show MAC flapping between Gi1/0/7 and Gi1/0/8."),
         ("Cause", "A user connected both ends of a patch cable to a small unmanaged switch that's also wired to two wall ports."), ("Fix", "Remove the loop; enable BPDU guard and storm control on access ports.")),
    C("compare", "Storm control limits broadcast floods; STP and BPDU guard prevent loops.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "New VLAN 50 works for users on the core switch but not on access switch 3. Other VLANs work on switch 3. What is the MOST likely cause?", ["VLAN 50 is not allowed on the trunk to switch 3", "The default gateway for VLAN 50 is wrong", "The DHCP scope for VLAN 50 is exhausted", "Switch 3 has a bad power supply"], 0,
        ["Correct.", "Would affect core users too.", "Would affect core users too.", "Other VLANs work."], "Only one switch, only one VLAN.",
        [("The same MAC address keeps moving between two ports and the network is slow. What is MOST likely?", ["A switching loop", "A duplex mismatch", "A DNS outage", "An expired certificate"], 0,
          ["Correct.", "Affects one link.", "Names fail, not floods.", "Unrelated."])])], ""),
 ] + tail(["'If the link is up, the VLAN is right.' Check assignment.", "'STP is optional on small networks.' Loops happen anywhere.", "'Native VLAN mismatch only causes warnings.' It leaks traffic between VLANs."],
          ("Check trunk allowed lists when a VLAN works on some switches but not others.", ""), ["Wrong access VLAN, trunk allowed list, native VLAN mismatch.", "Loops: MAC flapping, broadcast storms; fix with STP, BPDU guard, storm control."],
          [("A PC gets an address from the voice subnet. What is MOST likely?", ["The port's access VLAN is set to the voice VLAN", "The PC's NIC driver is outdated and failing", "The DNS server for the floor is down", "The trunk is using LACP bundling"], 0, ["Correct.", "Wouldn't change the subnet.", "Wouldn't change the subnet.", "Unrelated."]),
           ("Which feature limits the impact of a broadcast storm?", ["Storm control", "DHCP relay", "Port mirroring", "NTP authentication"], 0, ["Correct.", "Addressing.", "Monitoring.", "Time."]),
           ("CDP logs report a native VLAN mismatch on a trunk. What is the risk?", ["Untagged traffic lands in the wrong VLAN", "The trunk negotiates down to half speed", "DNS queries become encrypted", "PoE stops on access ports"], 0, ["Correct.", "No.", "No.", "No."]),
           ("A desk switch has become the STP root bridge. What is the BEST fix?", ["Set a lower priority on the core switches", "Disable STP across the whole network", "Replace all access cables on the floor", "Increase the DHCP lease time"], 0, ["Correct.", "Risks loops.", "Unrelated.", "Unrelated."]),
           ("Which command output shows which port a MAC is learned on?", ["The switch's MAC address table", "The DHCP lease database", "The DNS zone file", "The routing table"], 0, ["Correct.", "IP leases.", "Names.", "Layer 3 routes."])]))

L2 = mk(M, 2, ["5.3"], "Addressing and routing problems", SRC,
 head("Right link, wrong numbers", ["The cable is fine and the VLAN is right, but the host still can't reach the server. Now look at Layer 3: addresses, masks, gateways and routes."],
      ("Expect ipconfig output with one wrong value.", ""),
      ["Diagnose wrong masks, gateways, duplicate IPs and DHCP exhaustion", "Recognise APIPA", "Diagnose missing routes, asymmetric routing and routing loops"],
      ("Classic: 169.254.x.x address = no DHCP response; can reach local hosts but not remote = gateway issue.", "")) + [
  S("concept", "Conceptual explanation", "Host addressing faults", [
    T(["Symptom", "Likely cause"], ["169.254.x.x (APIPA) address", "DHCP server unreachable or scope exhausted"], ["Local hosts reachable, remote not", "Wrong or missing default gateway"],
      ["Some local hosts reachable, others not", "Incorrect subnet mask"], ["Intermittent connectivity, 'address conflict' warnings", "Duplicate IP address"], ["New devices get no address; old ones work", "DHCP scope exhaustion"]),
    C("must", "Exhausted scope: shorten lease times, enlarge the scope or reclaim addresses.", "")], ""),
  S("technical", "Technical explanation", "Routing faults", [
    UL("Missing route: the router has no path, so traffic is dropped (or sent to a wrong default route).", "Routing loop: traceroute shows the same hops repeating until TTL expires.",
       "Asymmetric routing: replies take a different path; stateful firewalls may drop them.", "Wrong default route on an edge router: internal works, internet fails."),
    C("tip", "Traceroute's last responding hop shows where the path breaks.", "")], ""),
  S("example", "Real-world example", "The wrong mask", [
    LOG(["IPv4 Address . . . : 10.10.20.55", "Subnet Mask . . . . : 255.255.255.0", "Default Gateway . . : 10.10.21.1", "(network design: 10.10.20.0/23, gateway 10.10.21.1)"]),
    C("compare", "With /24, the host thinks 10.10.21.1 is on another network and can't reach it. Correct the mask to 255.255.254.0.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "New laptops in a busy training room get 169.254.x.x addresses, while existing PCs keep working. What is the MOST likely cause?", ["The DHCP scope has no free addresses", "The DNS server has crashed", "The default gateway is misconfigured", "The switch uplink is down"], 0,
        ["Correct. Existing leases still work; new clients can't get one.", "Wouldn't stop addressing.", "Wouldn't cause APIPA.", "Existing PCs would fail too."], "Only new devices fail.",
        [("traceroute shows hops 4 and 5 repeating until the trace ends. What is this?", ["A routing loop", "An APIPA address", "A duplex mismatch", "A DNS timeout"], 0,
          ["Correct.", "Host addressing.", "Layer 1/2.", "Name resolution."])])], ""),
 ] + tail(["'APIPA means the NIC is broken.' It means no DHCP answer.", "'Duplicate IPs always show a clear error.' Symptoms can be intermittent.", "'Asymmetric routing never matters.' Stateful firewalls can drop it."],
          ("Check mask and gateway together: the gateway must be inside the host's subnet.", ""), ["APIPA, wrong mask, wrong gateway, duplicates, scope exhaustion.", "Missing routes, loops, asymmetric routing."],
          [("A host can ping local devices but not anything remote. What should be checked FIRST?", ["The default gateway setting", "The host's MAC address", "The cable category", "The Wi-Fi channel"], 0, ["Correct.", "Unlikely.", "Local works.", "Local works."]),
           ("Which symptom suggests a duplicate IP address?", ["Intermittent connectivity and conflict warnings", "A 169.254.x.x address on every host", "Increasing CRC errors on the access port", "Giants counted on the uplink interface"], 0, ["Correct.", "DHCP issue.", "Layer 1.", "MTU."]),
           ("Replies from a server take a different path and a stateful firewall drops them. This is:", ["Asymmetric routing", "A broadcast storm", "VLAN hopping", "DHCP starvation by design"], 0, ["Correct.", "Layer 2.", "Security issue.", "No."]),
           ("Internal sites work but no internet sites load from any host. What is MOST likely?", ["A missing or wrong default route on the edge router", "Each host has a duplicate IP address", "The access switch has a switching loop", "Every NIC is set to half duplex manually"], 0, ["Correct.", "Unlikely on all.", "Internal would fail.", "Unlikely."]),
           ("Which fix helps a DHCP scope that runs out during busy periods?", ["Shorten the lease time or enlarge the scope", "Lengthen the lease time to 30 days", "Disable DHCP and use APIPA", "Move DNS to a new server"], 0, ["Correct.", "Worsens it.", "No.", "Unrelated."])]))

L3 = mk(M, 3, ["5.4"], "Congestion, latency, loss and jitter", SRC,
 head("Slow is a symptom, not a cause", ["'The network is slow' can mean low bandwidth, high latency, packet loss or jitter. Each has different causes and fixes."],
      ("Expect symptoms tied to voice/video quality or throughput.", ""),
      ["Distinguish bandwidth, throughput, latency, loss and jitter", "Recognise congestion and bottlenecks", "Choose QoS and capacity fixes"],
      ("Classic: choppy VoIP with variable delay = jitter; fix with QoS.", "")) + [
  S("concept", "Conceptual explanation", "Performance terms", [
    T(["Term", "Meaning", "Typical symptom"], ["Bandwidth", "Maximum capacity of a link", "Ceiling on transfers"], ["Throughput", "Actual data rate achieved", "Lower than expected transfers"],
      ["Latency", "Delay end to end", "Laggy apps, slow page start"], ["Packet loss", "Packets that never arrive", "Retransmissions, broken calls"], ["Jitter", "Variation in latency", "Choppy voice and video"]),
    C("must", "VoIP targets: roughly under 150 ms one-way latency, under 30 ms jitter, under 1% loss.", "")], ""),
  S("technical", "Technical explanation", "Causes and fixes", [
    T(["Cause", "Fix"], ["Congestion on a link", "More bandwidth, QoS, traffic shaping"], ["Bottleneck (one slow link in the path)", "Upgrade that segment"], ["Oversubscribed uplinks", "Link aggregation, faster uplinks"],
      ["Bufferbloat / queueing", "QoS, proper queue management"], ["Wireless contention", "Better channel plan, more APs"]),
    C("tip", "QoS doesn't create bandwidth; it decides who goes first.", "")], ""),
  S("example", "Real-world example", "Choppy calls at 2 p.m.", [
    DEMO(("Symptom", "Calls break up every afternoon."), ("Data", "WAN utilisation hits 98% when backups to the cloud start; jitter rises to 80 ms."),
         ("Fix", "Mark voice as EF with QoS priority and shape the backup traffic; move backups to after hours."), ("Verify", "Jitter drops below 20 ms during the next afternoon.")), C("compare", "Measure before and after.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Voice calls sound choppy while web browsing seems fine. Monitoring shows delay varying between 20 ms and 140 ms. What is the problem?", ["Jitter", "Low bandwidth", "A duplicate IP", "An APIPA address"], 0,
        ["Correct. Variation in delay.", "Would slow browsing too.", "Would cause drops for one host.", "No address problems shown."], "Variation.",
        [("A 1 Gbps LAN reaches a 100 Mbps WAN link. Transfers to the branch never exceed 100 Mbps. This is:", ["A bottleneck", "Jitter", "A routing loop", "A broadcast storm"], 0,
          ["Correct.", "Delay variation.", "Packets would loop.", "Layer 2 flood."])])], ""),
 ] + tail(["'Bandwidth and throughput are the same.' Throughput is what you get.", "'QoS adds bandwidth.' It prioritises.", "'Latency and jitter are the same.' Jitter is the variation."],
          ("Baseline normal performance so you can recognise abnormal.", ""), ["Bandwidth, throughput, latency, loss, jitter.", "Congestion and bottlenecks; QoS, shaping, upgrades."],
          [("What is throughput?", ["The actual data rate achieved", "The maximum capacity of a link", "Delay between two hosts", "Variation in delay"], 0, ["Correct.", "Bandwidth.", "Latency.", "Jitter."]),
           ("Which fix BEST protects voice quality on a congested link?", ["QoS prioritising voice traffic", "Disabling DHCP on the voice VLAN", "Increasing the DNS TTL", "Using a longer patch cable"], 0, ["Correct.", "Unrelated.", "Unrelated.", "Unrelated."]),
           ("Many retransmissions in a packet capture indicate:", ["Packet loss", "Low latency", "Correct QoS", "An APIPA address"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Forty 1 Gbps access ports share one 1 Gbps uplink. The uplink is:", ["Oversubscribed", "Asymmetric", "Err-disabled", "Native"], 0, ["Correct.", "Routing term.", "Port state.", "VLAN term."]),
           ("Which statement about QoS is TRUE?", ["It prioritises traffic but adds no bandwidth", "It doubles the speed of every link", "It replaces the need for monitoring", "It only works on wireless networks"], 0, ["Correct.", "No.", "No.", "No."])]))

L4 = mk(M, 4, ["5.4"], "Wireless performance problems", SRC,
 head("When Wi-Fi is the bottleneck", ["Wireless problems are about radio: signal strength, interference, overlapping channels and how clients move between APs."],
      ("Expect RSSI/SNR figures and a question about the cause.", ""),
      ["Interpret RSSI and SNR", "Recognise interference, channel overlap and coverage gaps", "Diagnose roaming and client association issues"],
      ("Classic: 2.4 GHz APs on channels 1, 3 and 6 = overlapping channels; use 1, 6, 11.", "")) + [
  S("concept", "Conceptual explanation", "Signal numbers", [
    T(["Metric", "Good", "Poor"], ["RSSI (signal)", "-67 dBm or better for voice/video", "-80 dBm or worse"], ["Noise floor", "-90 dBm or lower", "Higher (closer to 0)"], ["SNR", "25 dB or more", "Under 15 dB"]),
    C("must", "dBm is negative: -60 is stronger than -75.", "")], ""),
  S("technical", "Technical explanation", "Common wireless faults", [
    T(["Fault", "Symptom", "Fix"], ["Co-channel / adjacent-channel interference", "Slow speeds, retries", "Non-overlapping channels (1/6/11), lower power"], ["Non-Wi-Fi interference", "Drops near microwaves or cordless devices", "Move to 5/6 GHz, remove source"],
      ["Coverage gaps / weak signal", "Drops in some areas", "Site survey, add or move APs"], ["Sticky clients / poor roaming", "Client clings to a far AP", "Adjust power, enable 802.11k/v/r"],
      ["Wrong passphrase or security mismatch", "Can't associate", "Check settings"], ["Too many clients per AP", "Slow under load", "More APs, band steering"]),
    C("tip", "Turning AP power to maximum often makes roaming worse.", "")], ""),
  S("example", "Real-world example", "The break room drop", [
    DEMO(("Symptom", "Laptops lose Wi-Fi in the break room around lunchtime."), ("Survey", "Spectrum analyzer shows heavy 2.4 GHz noise when the microwaves run."),
         ("Fix", "Steer clients to 5 GHz and add a 5 GHz-capable AP nearby."), ("Verify", "SNR in the break room stays above 25 dB at lunchtime.")), C("compare", "Wi-Fi analyzers show networks; spectrum analyzers show all RF.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A client reports RSSI -82 dBm and SNR 9 dB at a far desk. What is the BEST fix?", ["Add or relocate an AP to improve coverage", "Change the SSID to a shorter name", "Increase the DHCP lease duration", "Enable jumbo frames on the WLAN"], 0,
        ["Correct. Signal and SNR are poor.", "Name doesn't affect signal.", "Unrelated.", "Unrelated."], "Weak signal.",
        [("Three 2.4 GHz APs in one area use channels 1, 4 and 8. What is the problem?", ["Overlapping channels cause interference", "The SSIDs are too long to broadcast", "The APs need PoE++ to transmit", "The DHCP scope is too small"], 0,
          ["Correct. Use 1, 6 and 11.", "No.", "No.", "No."])])], ""),
 ] + tail(["'Maximum AP power is best.' It worsens roaming and co-channel interference.", "'-80 dBm is stronger than -60.' It's weaker.", "'All interference is Wi-Fi.' Microwaves and other devices too."],
          ("Use a site survey before adding APs at random.", ""), ["RSSI, noise, SNR.", "Interference, overlap, coverage, roaming, capacity."],
          [("Which is the strongest signal?", ["-55 dBm", "-70 dBm", "-85 dBm", "-90 dBm"], 0, ["Correct.", "Weaker.", "Weaker.", "Weaker."]),
           ("Which tool shows non-Wi-Fi interference sources?", ["A spectrum analyzer", "A cable certifier", "A toner probe", "A loopback plug"], 0, ["Correct.", "Copper.", "Copper.", "Ports."]),
           ("A laptop stays connected to a distant AP despite a closer one. This is:", ["A sticky client roaming problem", "A duplex mismatch on the AP", "DNS poisoning on the WLAN", "A routing loop in the core"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Which 2.4 GHz channels don't overlap in most regions?", ["1, 6 and 11", "1, 2 and 3", "2, 7 and 12", "3, 6 and 9"], 0, ["Correct.", "Overlap.", "Not the standard plan.", "Overlap."]),
           ("Clients can't connect after an AP was changed to WPA3-only. What is MOST likely?", ["Older clients don't support WPA3", "The AP's PoE budget is too high", "The channel width is too narrow", "The DNS server is unreachable"], 0, ["Correct. Use transition mode or upgrade.", "No.", "Would still connect.", "Association is before DNS."])], "Module 19 complete."))

LESSONS = [L1, L2, L3, L4]
