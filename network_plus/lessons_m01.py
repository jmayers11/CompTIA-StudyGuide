from lib import *

SRC = ["CompTIA Network+ N10-009 exam objectives (1.1)", "ISO/IEC 7498-1, the OSI basic reference model", "RFC 1122, Requirements for Internet Hosts"]

L1 = {"id": "n10-m01-l1", "module": "m01", "n": 1, "obj": ["1.1"], "title": "Why layered models matter", "minutes": 25, "sources": SRC,
 "slides": [
  S("intro", "Introduction", "A help desk ticket at 8:05 a.m.", [
    P("A user says 'the internet is down'. Their colleague at the next desk can browse fine. The user's laptop shows a Wi-Fi icon, but web pages time out."),
    P("A good network technician doesn't guess. They ask a series of questions in a fixed order: is there a physical or radio link? Does the device have an address? Can it reach the gateway? Can it resolve names? Does the application work? That order comes straight from a layered model."),
    C("real", "Most network troubleshooting is about narrowing the problem to one layer, then fixing it there.", "Layers turn a vague complaint into a short checklist.")],
    "Ask the learner how they would start with this ticket before showing the answer."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Explain why networks are described in layers", "Name the seven OSI layers in order", "Match common devices and protocols to the layer they mainly work at", "Use the layers to choose a troubleshooting direction"),
    C("exam", "Objective 1.1 expects you to explain concepts related to the OSI model. Expect scenario questions that give a symptom or a device and ask for the layer.", "Many troubleshooting questions in domain 5 also assume you think in layers.")],
    "Keep this short; the next two lessons go through the layers in detail."),
  S("concept", "Conceptual explanation", "Seven layers, one conversation", [
    P("The OSI model splits network communication into seven layers. Each layer does one job and relies on the layer below it. When you send data, it moves down the stack on your device (7 to 1), across the wire, and up the stack on the other device (1 to 7)."),
    DIAG(SVG("OSI layers", 420, 300, [
      ("l7", 10, 6, 400, 38, "7 Application", "HTTP, DNS, SMTP"),
      ("l6", 10, 47, 400, 38, "6 Presentation", "Encoding, encryption"),
      ("l5", 10, 88, 400, 38, "5 Session", "Setting up conversations"),
      ("l4", 10, 129, 400, 38, "4 Transport", "TCP, UDP, ports", True),
      ("l3", 10, 170, 400, 38, "3 Network", "IP addressing, routers", True),
      ("l2", 10, 211, 400, 38, "2 Data link", "MAC addresses, switches", True),
      ("l1", 10, 252, 400, 38, "1 Physical", "Cables, signals, radio", True)]), {
      "l7": "Application: the protocols programs use, such as HTTP, DNS and SMTP. Users see problems here as 'the app doesn't work'.",
      "l6": "Presentation: how data is formatted, encoded or encrypted so both sides understand it.",
      "l5": "Session: starting, maintaining and ending a conversation between two applications.",
      "l4": "Transport: TCP or UDP, port numbers, and (for TCP) reliable, ordered delivery.",
      "l3": "Network: logical IP addressing and routing between networks. Routers live here.",
      "l2": "Data link: MAC addresses and frames on one local network. Switches and bridges live here.",
      "l1": "Physical: the bits on the medium: copper, fiber or radio. Cables, connectors, hubs and signal strength."}),
    C("remember", "A common memory aid, top to bottom: All People Seem To Need Data Processing.", "Use whichever phrase sticks; what matters is the order.")],
    "Tap each layer. Emphasise that layers 1 to 4 are where most hands-on network work happens."),
  S("technical", "Technical explanation", "Where devices and protocols sit", [
    T(["Layer", "Unit of data", "Typical devices", "Examples"],
      ["7 Application", "Data", "Proxy, load balancer (L7)", "HTTP, DNS, SMTP, SSH"],
      ["4 Transport", "Segment (TCP) / datagram (UDP)", "Firewall with port rules", "TCP, UDP"],
      ["3 Network", "Packet", "Router, layer 3 switch", "IPv4, IPv6, ICMP"],
      ["2 Data link", "Frame", "Switch, bridge, wireless AP", "Ethernet, 802.11, ARP"],
      ["1 Physical", "Bits", "Hub, repeater, media converter", "Cables, connectors, signals"]),
    C("compare", "A switch forwards frames by MAC address (layer 2); a router forwards packets by IP address (layer 3).", "This is one of the most tested distinctions in the whole exam."),
    C("mistake", "ARP is often placed at layer 3 because it deals with IP addresses, but it resolves them to MAC addresses on the local link, so it's usually treated as a layer 2 function.", "If an option says ARP works at the transport layer, it's wrong.")],
    "Point out that real protocols don't always fit one layer neatly; the exam uses the common conventions in this table."),
  S("example", "Real-world example", "Walking the 8:05 a.m. ticket up the stack", [
    DEMO(("Layer 1", "The Wi-Fi icon shows a connection with a strong signal. Physical link looks fine."),
         ("Layer 2", "The laptop is associated to the correct SSID. The AP shows its MAC address. Data link looks fine."),
         ("Layer 3", "ipconfig shows 169.254.23.7. That's an APIPA address: the laptop never got a DHCP lease, so it can't reach the gateway."),
         ("Fix and verify", "The technician finds the laptop on the guest SSID, whose DHCP scope is full. Moving it to the staff SSID gives it a valid address, and browsing works.")),
    C("tip", "Bottom-up works well when the symptom is 'nothing works'. Top-down works well when only one application fails.", "Choosing a direction saves time; both are part of objective 5.1.")],
    "Ask: which single clue pointed at layer 3? (The 169.254 address.)"),
  S("check1", "Knowledge checkpoint", "Checkpoint: which layer?", [
    CHK("c1", "A user's web browser opens every site except one internal portal, which returns 'HTTP 500 Internal Server Error'. At which layer should troubleshooting start?",
        ["Layer 1, by testing the user's patch cable", "Layer 3, by checking the user's IP address", "Layer 7, by looking at the web application", "Layer 2, by checking the switch port's VLAN"], 2,
        ["Other sites load, so the cable is working.", "Other sites load, so addressing and routing work.", "Correct. An HTTP 500 is an application error from the server, so start at layer 7.", "Other sites load, so the local link and VLAN are fine."],
        "Everything except one application works. Which layer does that point to?",
        [("A new workstation shows no link light on its network card, and the cable has just been plugged into the wall jack. Where should you start?",
          ["Layer 7, by reinstalling the browser", "Layer 1, by checking the cable and jack", "Layer 4, by checking firewall port rules", "Layer 3, by renewing the DHCP lease"], 1,
          ["The browser can't matter without a link.", "Correct. No link light is a physical-layer symptom.", "Port rules don't affect the link light.", "There's no link to renew a lease over."])])],
    "If the learner picks layer 3, point out that other sites load, so routing must work."),
  S("misconceptions", "Common misconceptions", "Watch out for these", [
    UL("'The OSI model is how the internet actually works.' It's a reference model; real protocols follow the TCP/IP suite, which groups layers differently.",
       "'Firewalls only work at layer 3.' Many firewalls filter on ports (layer 4) and application data (layer 7).",
       "'Wireless is layer 2 only.' Radio signal strength and interference are layer 1 issues."),
    C("mistake", "Don't confuse the layer number order. Layer 1 is the bottom (physical), layer 7 is the top (application).", "Reversing the order is a common slip under time pressure.")],
    "Have the learner say which misconception they held before this lesson."),
  S("summary", "Lesson summary", "Key points", [
    UL("The OSI model has seven layers: physical, data link, network, transport, session, presentation, application.",
       "Switches work mainly at layer 2 with MAC addresses; routers at layer 3 with IP addresses.",
       "TCP and UDP and their port numbers belong to layer 4.",
       "Troubleshooting by layer turns a vague complaint into a short, ordered checklist.")],
    "Recap with the 8:05 a.m. ticket: the APIPA address pointed at layer 3."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which device forwards traffic between two different IP networks?", ["Switch", "Router", "Hub", "Repeater"], 1,
          ["A switch forwards frames within one local network.", "Correct. Routers forward packets between IP networks at layer 3.", "A hub repeats bits to every port at layer 1.", "A repeater regenerates signals at layer 1."]),
       AQ("A technician finds a crushed cable behind a desk. Which OSI layer does this affect?", ["Layer 1 Physical", "Layer 2 Data link", "Layer 3 Network", "Layer 4 Transport"], 0,
          ["Correct. Damaged cabling is a physical-layer problem.", "Frames depend on the cable, but the fault is physical.", "IP addressing is unaffected by the cable itself.", "Ports and TCP are not the cause here."]),
       AQ("Which layer is responsible for port numbers and choosing between TCP and UDP?", ["Network", "Session", "Transport", "Data link"], 2,
          ["The network layer handles IP addressing and routing.", "The session layer manages conversations, not ports.", "Correct. Transport handles TCP/UDP and port numbers.", "Data link handles frames and MAC addresses."]),
       AQ("A laptop shows a 169.254.x.x address and can't reach anything off its subnet. Which layer is the MOST likely problem?", ["Layer 7", "Layer 3", "Layer 4", "Layer 6"], 1,
          ["Applications can't help without a valid address.", "Correct. An APIPA address means DHCP failed, so layer 3 addressing is the issue.", "Ports aren't the cause when addressing has failed.", "Encoding and encryption aren't involved."]),
       AQ("Which unit of data is associated with the data link layer?", ["Packet", "Segment", "Frame", "Bit"], 2,
          ["Packets belong to layer 3.", "Segments belong to layer 4 (TCP).", "Correct. Layer 2 works with frames.", "Bits belong to layer 1."]))],
    "Aim for at least 4 of 5 before moving on.")
 ]}

LESSONS = [L1]
