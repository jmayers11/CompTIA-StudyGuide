from lib import *

SRC = ["CompTIA Network+ N10-009 exam objectives (1.1)", "ISO/IEC 7498-1, the OSI basic reference model", "IEEE 802.3 (Ethernet) and IEEE 802.11 (wireless LAN) overviews"]

L2 = {"id": "n10-m01-l2", "module": "m01", "n": 2, "obj": ["1.1"], "title": "Layers 1 to 3: physical, data link, network", "minutes": 30, "sources": SRC,
 "slides": [
  S("intro", "Introduction", "Three layers do most of the work", [
    P("When a network technician says 'the network is down', they nearly always mean one of the bottom three layers: a cable or radio link, a switch or VLAN problem, or an addressing or routing fault."),
    P("This lesson goes through each of those layers: what it does, what it carries, which devices work there, and what failure looks like."),
    C("real", "Roughly speaking, cables and signals are layer 1, switches and MAC addresses are layer 2, and IP addresses and routers are layer 3.", "If you can place a symptom in one of these three, you have already halved the problem.")],
    "Ask the learner to name one device they've used at each layer."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Describe what the physical, data link and network layers each do", "Name the data unit at each layer: bits, frames, packets", "Explain how a switch uses MAC addresses and a router uses IP addresses", "Recognise typical failures at each of the three layers"),
    C("exam", "Expect questions that describe a device or symptom and ask which layer it belongs to, especially switch vs. router.", "This also sets up switching (2.2) and routing (2.1) later in the course.")],
    "Keep it brisk; detail comes in the routing and switching modules."),
  S("concept", "Conceptual explanation", "Bits, frames and packets", [
    T(["Layer", "Job", "Data unit", "Address used", "Devices"],
      ["1 Physical", "Move signals across a medium", "Bits", "None", "Cables, hubs, repeaters, media converters, transceivers"],
      ["2 Data link", "Deliver frames on one local network", "Frames", "MAC address (48-bit)", "Switches, bridges, wireless APs, NICs"],
      ["3 Network", "Deliver packets between networks", "Packets", "IP address", "Routers, layer 3 switches"]),
    C("must", "MAC addresses get a frame to the next device on the same link; IP addresses get a packet to the final destination across many links.", "MAC addresses change at every router hop; the source and destination IP addresses don't (unless NAT changes them)."),
    C("remember", "A MAC address is 48 bits, usually written as six pairs of hex digits, such as 00-1A-2B-3C-4D-5E.", "The first half identifies the manufacturer (the OUI).")],
    "Draw attention to the 'address used' column; it's the key difference between layers 2 and 3."),
  S("technical", "Technical explanation", "What each device actually looks at", [
    DIAG(SVG("Hub, switch and router", 420, 220, [
      ("hub", 10, 10, 400, 60, "Hub (layer 1)", "Repeats bits out of every port"),
      ("sw", 10, 80, 400, 60, "Switch (layer 2)", "Reads destination MAC, forwards to one port", True),
      ("rt", 10, 150, 400, 60, "Router (layer 3)", "Reads destination IP, picks the next hop", True)]), {
      "hub": "A hub has no idea who is connected. Every bit that arrives on one port goes out every other port, so all devices share one collision domain. Hubs are obsolete but still appear on the exam.",
      "sw": "A switch learns which MAC address lives on which port by reading source MACs, and stores them in its MAC address table. It forwards a frame only to the port where the destination MAC lives, or floods it if unknown.",
      "rt": "A router removes the frame, reads the destination IP address in the packet, looks it up in its routing table, and sends it out the best interface inside a new frame for the next link."}),
    C("compare", "Each switch port is its own collision domain; all ports in a VLAN share one broadcast domain. Routers separate broadcast domains.", "Collision and broadcast domains are a common exam distinction."),
    C("mistake", "A layer 3 switch can route between VLANs, but it is still described as a layer 3 device for that function.", "Don't assume every switch is layer 2 only.")],
    "Tap each row. Ask: which device would stop a broadcast from reaching another network?"),
  S("example", "Real-world example", "Failures at each layer", [
    DEMO(("Layer 1", "A printer drops off the network every afternoon. The cable runs past a lift motor; interference corrupts the signal. Rerouting the cable fixes it."),
         ("Layer 2", "A new PC can't reach anything, but its link light is on. The switch port is in the wrong VLAN, so its frames never reach the right network. Changing the port VLAN fixes it."),
         ("Layer 3", "A branch office can reach local servers but not head office. The branch router has no route to the head-office subnet. Adding the route fixes it."),
         ("The pattern", "Link light off or intermittent: think layer 1. Link up but no local communication: think layer 2. Local works but remote doesn't: think layer 3.")),
    C("tip", "'Local works, remote doesn't' is one of the strongest clues in network troubleshooting. It points at the gateway, routing or layer 3 addressing.", "You'll use this in domain 5 scenarios.")],
    "Ask the learner to classify a fourth example: a duplex mismatch causing slow transfers (layer 1/2 boundary; usually treated as layer 1/2 interface issue)."),
  S("check1", "Knowledge checkpoint", "Checkpoint: which layer is failing?", [
    CHK("c1", "Users on one floor can open files on a server in the same VLAN but cannot reach any website. Other floors browse normally. Which layer is MOST likely at fault for that floor?",
        ["Layer 1, because the floor's cabling is damaged", "Layer 2, because the floor's switch is failing", "Layer 3, because of the floor's gateway or route", "Layer 7, because the web browser is misconfigured"], 2,
        ["Local file access works, so the cabling carries traffic.", "Local file access works, so switching on that floor works.", "Correct. Local works and remote fails, which points at layer 3: the gateway or routing for that floor.", "Every user on the floor is affected, so one browser setting isn't the cause."],
        "Local traffic works. What do you need to reach other networks?",
        [("A workstation's NIC shows no link light after the user moved desks. Which layer should you check first?",
          ["Layer 3, by checking the IP address", "Layer 1, by checking the cable and wall port", "Layer 2, by checking the MAC address table", "Layer 4, by checking the port numbers"], 1,
          ["An IP address can't help without a link.", "Correct. No link light is a physical-layer symptom.", "The switch can't learn a MAC with no link.", "Port numbers don't affect the link light."])])],
    "If the learner picks layer 2, remind them that local file sharing in the same VLAN still works."),
  S("misconceptions", "Common misconceptions", "Watch out for these", [
    UL("'Wireless APs are layer 3 devices.' A basic AP bridges wireless frames onto the wired LAN at layer 2; routing is a separate function.",
       "'A switch stops broadcasts.' It forwards broadcasts to every port in the VLAN; only a router or VLAN boundary contains them.",
       "'MAC addresses travel end to end.' They are rewritten at each router hop."),
    C("mistake", "Hubs and repeaters are layer 1 even though they have ports like a switch.", "If the device doesn't read addresses, it isn't layer 2.")],
    "Ask which of these the learner believed before."),
  S("summary", "Lesson summary", "Key points", [
    UL("Layer 1 moves bits over cables or radio; failures show as no link, errors or interference.",
       "Layer 2 delivers frames on the local network using MAC addresses; switches and APs work here.",
       "Layer 3 delivers packets between networks using IP addresses; routers work here.",
       "'Local works, remote doesn't' points at layer 3.")],
    "Recap with the three-row device diagram."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which address does a switch use to decide which port to forward a frame out of?", ["Destination IP address", "Destination MAC address", "Source port number", "Default gateway address"], 1,
          ["Switches forwarding at layer 2 don't read IP addresses.", "Correct. A switch forwards frames by destination MAC address.", "Port numbers are layer 4.", "The gateway matters for routing, not switching."]),
       AQ("What happens to the source and destination MAC addresses when a packet passes through a router?", ["They stay the same end to end", "They are rewritten for the next link", "They are removed and never replaced", "They are copied into the IP header"], 1,
          ["MAC addresses only have local meaning on one link.", "Correct. The router builds a new frame with new MAC addresses for the next hop.", "Every frame needs MAC addresses on Ethernet.", "IP headers carry IP addresses, not MACs."]),
       AQ("Which device repeats incoming bits out of all other ports without reading any address?", ["Router", "Switch", "Hub", "Firewall"], 2,
          ["Routers read IP addresses.", "Switches read MAC addresses.", "Correct. A hub is a layer 1 device.", "Firewalls inspect traffic against rules."]),
       AQ("Which device separates broadcast domains by default?", ["Router", "Unmanaged switch", "Hub", "Repeater"], 0,
          ["Correct. Routers don't forward broadcasts between networks.", "An unmanaged switch forwards broadcasts to all ports.", "A hub repeats everything.", "A repeater regenerates everything."]),
       AQ("A PC has a link light and can reach printers in its own VLAN, but nothing on other subnets. What should you check FIRST?", ["The cable for damage", "The default gateway setting", "The browser proxy setting", "The NIC's duplex setting"], 1,
          ["Local traffic works, so the cable is fine.", "Correct. Reaching other subnets needs a correct default gateway.", "The proxy only affects web traffic, not all remote subnets.", "Duplex problems slow everything, including local traffic."]))],
    "Aim for 4 of 5.")
 ]}

L3 = {"id": "n10-m01-l3", "module": "m01", "n": 3, "obj": ["1.1"], "title": "Layers 4 to 7: transport up to application", "minutes": 25, "sources": SRC,
 "slides": [
  S("intro", "Introduction", "When the network is fine but the app isn't", [
    P("A sales team can ping the CRM server and other apps work, but the CRM page never loads. The network is clearly up. The problem is somewhere in the upper layers: a blocked port, a broken session, a certificate problem or the application itself."),
    C("real", "Layers 4 to 7 are where firewalls, load balancers, proxies and applications make decisions.", "Network technicians still need to know these layers to hand problems to the right team.")],
    "Ask what 'ping works but the app doesn't' rules out."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Explain the role of the transport, session, presentation and application layers", "Compare TCP and UDP at a high level", "Place common protocols and functions at the right upper layer", "Use upper-layer clues to direct troubleshooting"),
    C("exam", "Questions often ask which layer handles encryption, sessions or ports, or which layer an application-aware device inspects.", "Layer 7 firewalls and load balancers are named in objective 1.2.")],
    "TCP and UDP are covered in depth in Module 3."),
  S("concept", "Conceptual explanation", "Four upper layers", [
    T(["Layer", "Job", "Examples"],
      ["4 Transport", "End-to-end delivery between programs, using port numbers; reliable (TCP) or best-effort (UDP)", "TCP, UDP"],
      ["5 Session", "Open, keep and close conversations between applications", "Session setup and teardown, RPC"],
      ["6 Presentation", "Format, encode, compress and encrypt data so both sides understand it", "TLS encryption, character encoding, JPEG"],
      ["7 Application", "Network services that programs use directly", "HTTP, DNS, SMTP, FTP, SSH, SNMP"]),
    C("must", "Port numbers live at layer 4. They identify which program on a host should receive the data.", "A firewall rule that blocks TCP 443 is working at layer 4."),
    C("compare", "TCP sets up a connection and guarantees ordered delivery; UDP just sends, with less overhead.", "Voice, video and DNS queries often use UDP; web and file transfers use TCP.")],
    "Point out that layers 5 and 6 are rarely the focus of hands-on troubleshooting but do appear in definition questions."),
  S("technical", "Technical explanation", "Devices that work in the upper layers", [
    UL("A stateful firewall tracks TCP and UDP sessions and filters on ports (layer 4).",
       "A next-generation or layer 7 firewall can identify applications regardless of port.",
       "A layer 7 load balancer can route requests by URL path or host header; a layer 4 load balancer routes by IP and port only.",
       "A proxy server acts on behalf of clients at the application layer, for example caching or filtering web requests."),
    C("tip", "If a symptom is limited to one application while others work, start at layer 7 and work down: application, certificate/encryption, then port rules.", "This is the top-down approach from the troubleshooting methodology.")],
    "Ask: why would a layer 7 load balancer need to decrypt HTTPS? (To read the URL and headers.)"),
  S("example", "Real-world example", "The CRM page that never loads", [
    DEMO(("Ping works", "The server answers ping, so layers 1 to 3 are fine between the users and the server."),
         ("Port test", "A connection test to TCP 443 times out. Another app on the same server uses TCP 8443 and works."),
         ("Firewall log", "The new firewall policy allows 8443 but has no rule for 443 to this server. That's a layer 4 block."),
         ("Fix and verify", "The firewall team adds the rule; the CRM loads. The technician documents the change and the cause.")),
    C("remember", "Ping uses ICMP and has no port, so a successful ping says nothing about whether a TCP port is open.", "Use a port test (for example Test-NetConnection or nc) to check layer 4.")],
    "Ask the learner what tool they'd use to test a TCP port from a workstation."),
  S("check1", "Knowledge checkpoint", "Checkpoint: upper layers", [
    CHK("c1", "Users reach a web server by ping, but HTTPS pages time out. Other HTTPS sites work. Which is the MOST likely cause?",
        ["A damaged patch cable at the server", "A firewall blocking TCP 443 to the server", "A wrong default gateway on the users' PCs", "A duplicate MAC address on the users' switch"], 1,
        ["Ping works, so the cable carries traffic.", "Correct. Ping proves layers 1-3 work; a blocked port at layer 4 explains the timeout.", "Other HTTPS sites work, so the gateway is fine.", "A duplicate MAC would break more than one service."],
        "Ping works. What does ping NOT test?",
        [("Which OSI layer is responsible for encrypting and decrypting data so both sides can read it?",
          ["Session", "Presentation", "Transport", "Network"], 1,
          ["The session layer manages conversations.", "Correct. Encryption and encoding are presentation-layer functions in the OSI model.", "Transport handles ports and delivery.", "Network handles addressing and routing."])])],
    "Stress that ping success narrows the problem upward."),
  S("misconceptions", "Common misconceptions", "Watch out for these", [
    UL("'If ping works, the network is fine for everything.' Ping proves layers 1 to 3 only.",
       "'UDP is unreliable, so it's bad.' UDP is chosen deliberately when speed matters more than retransmission.",
       "'All firewalls are layer 3.' Most modern firewalls filter at layer 4 and many at layer 7."),
    C("mistake", "Port numbers are not part of the IP address; they're in the TCP or UDP header at layer 4.", "Questions sometimes offer 'layer 3' for ports to catch this.")],
    "Ask which of these the learner believed."),
  S("summary", "Lesson summary", "Key points", [
    UL("Layer 4 handles TCP/UDP and port numbers.", "Layer 5 manages sessions; layer 6 formats and encrypts; layer 7 provides application protocols.",
       "Layer 7 devices can inspect URLs and applications; layer 4 devices see only IPs and ports.", "Ping success points troubleshooting upward to layers 4 to 7.")],
    "Recap with the CRM example."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("At which OSI layer do TCP and UDP operate?", ["Layer 3", "Layer 4", "Layer 5", "Layer 7"], 1,
          ["Layer 3 is IP addressing and routing.", "Correct. TCP and UDP are transport-layer protocols.", "Layer 5 manages sessions.", "Layer 7 is application protocols."]),
       AQ("A load balancer sends /images requests to one server pool and /api requests to another. At which layer is it making that decision?", ["Layer 7", "Layer 4", "Layer 3", "Layer 2"], 0,
          ["Correct. Routing by URL path requires reading application data.", "Layer 4 balancing sees only IPs and ports.", "Layer 3 sees only IP addresses.", "Layer 2 sees only MAC addresses."]),
       AQ("Which protocol is an application-layer protocol?", ["UDP", "ICMP", "DNS", "ARP"], 2,
          ["UDP is a transport protocol.", "ICMP is usually placed at the network layer.", "Correct. DNS is a layer 7 application protocol.", "ARP works between layers 2 and 3."]),
       AQ("Why might a video call use UDP instead of TCP?", ["UDP encrypts traffic by default", "UDP avoids retransmission delays", "UDP guarantees packet ordering", "UDP needs no IP address at all"], 1,
          ["UDP itself doesn't encrypt.", "Correct. Late, retransmitted audio is worse than a small loss, so UDP's low overhead suits real-time media.", "UDP doesn't guarantee order.", "UDP still runs over IP."]),
       AQ("Which OSI layer is responsible for setting up and ending conversations between two applications?", ["Session", "Presentation", "Data link", "Physical"], 0,
          ["Correct. The session layer manages dialogs between applications.", "Presentation formats and encrypts data.", "Data link handles frames on the local network.", "Physical moves bits."]))],
    "Aim for 4 of 5.")
 ]}

L4 = {"id": "n10-m01-l4", "module": "m01", "n": 4, "obj": ["1.1"], "title": "Encapsulation and walking the stack", "minutes": 25, "sources": SRC,
 "slides": [
  S("intro", "Introduction", "Envelopes inside envelopes", [
    P("When you open a web page, your browser's request is wrapped several times before it leaves your PC: a TCP header, then an IP header, then an Ethernet frame header and trailer. The receiver unwraps it in reverse. This wrapping is called encapsulation."),
    C("real", "Packet captures show encapsulation directly: Wireshark lists the Ethernet, IP and TCP headers one above the other.", "Once you see it in a capture, the OSI model stops being abstract.")],
    "Ask the learner whether they've opened a packet capture before."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Describe encapsulation and de-encapsulation", "Name the protocol data unit (PDU) at layers 1 to 4", "Explain what changes and what stays the same as data crosses routers", "Choose bottom-up, top-down or divide-and-conquer troubleshooting"),
    C("exam", "PDU names (segment, packet, frame, bits) are classic definition questions. The troubleshooting approaches also appear in objective 5.1.", "Learn the PDU names in order.")],
    "This lesson ties Module 1 together."),
  S("concept", "Conceptual explanation", "Encapsulation step by step", [
    DIAG(SVG("Encapsulation", 420, 230, [
      ("data", 10, 10, 400, 46, "Application data", "The HTTP request itself"),
      ("seg", 10, 65, 400, 46, "Segment = TCP header + data", "Layer 4 adds ports", True),
      ("pkt", 10, 120, 400, 46, "Packet = IP header + segment", "Layer 3 adds IP addresses", True),
      ("frm", 10, 175, 400, 46, "Frame = Ethernet header + packet + FCS", "Layer 2 adds MACs and a checksum", True)]), {
      "data": "The application creates the data, for example GET /index.html.",
      "seg": "TCP adds source and destination ports, sequence numbers and flags. The result is a segment (with UDP it's called a datagram).",
      "pkt": "IP adds source and destination IP addresses and a TTL. The result is a packet.",
      "frm": "Ethernet adds source and destination MAC addresses, a type field and a frame check sequence (FCS) for error detection. The frame is then sent as bits at layer 1."}),
    C("remember", "Top down: data, segment, packet, frame, bits.", "Receivers reverse the process: de-encapsulation.")],
    "Tap each layer of the envelope."),
  S("technical", "Technical explanation", "Crossing a router", [
    T(["Field", "Changes at each router?", "Why"],
      ["Source/destination MAC", "Yes", "MAC addresses only identify devices on the current link"],
      ["Source/destination IP", "No (unless NAT)", "They identify the original sender and final receiver"],
      ["TTL", "Yes, minus 1", "Stops packets looping forever; a packet is dropped at 0"],
      ["TCP/UDP ports", "No (unless PAT)", "They identify the programs at each end"],
      ["Frame check sequence", "Yes, recalculated", "Each new frame gets its own checksum"]),
    C("must", "TTL decreases by one at every router. traceroute uses this to discover each hop.", "TTL is also listed under objective 1.2 functions."),
    C("compare", "An FCS error (CRC error) is detected at layer 2 and usually points to a layer 1 cause such as a bad cable.", "You'll see CRC counters again in Module 18.")],
    "Ask why the destination MAC changes but the destination IP doesn't."),
  S("example", "Real-world example", "Choosing a troubleshooting direction", [
    DEMO(("Bottom-up", "Use when nothing works at all: check link lights and cables, then addressing, then upward."),
         ("Top-down", "Use when one application fails but others work: check the application and its port first, then downward."),
         ("Divide and conquer", "Start in the middle (for example, ping the gateway). If it works, go up; if not, go down. This saves time on complex problems."),
         ("Applied", "A user can't load one SaaS app but other sites work. Top-down: the app's status page shows an outage. Problem found in one step.")),
    C("tip", "Pick the direction from the symptom, and say which one you chose in your notes.", "Documenting your approach is part of the methodology.")],
    "Ask which approach the 8:05 a.m. ticket from lesson 1 used (bottom-up)."),
  S("check1", "Knowledge checkpoint", "Checkpoint: encapsulation", [
    CHK("c1", "A packet travels from a PC through two routers to a web server. Which value is the SAME in the frame arriving at the server as in the frame leaving the PC, assuming no NAT?",
        ["The destination MAC address", "The destination IP address", "The time-to-live value", "The frame check sequence"], 1,
        ["Destination MAC changes at each hop.", "Correct. Without NAT, the destination IP stays the same end to end.", "TTL is reduced by one at each router.", "Every new frame gets a new FCS."],
        "Which address identifies the final destination, not just the next hop?",
        [("What is the PDU called at the network layer?", ["Frame", "Segment", "Packet", "Bit"], 2,
          ["Frames are layer 2.", "Segments are layer 4.", "Correct. Layer 3 PDUs are packets.", "Bits are layer 1."])])],
    "If the learner chose TTL, revisit the crossing-a-router table."),
  S("misconceptions", "Common misconceptions", "Watch out for these", [
    UL("'Encapsulation means encryption.' It means wrapping data in headers; encryption is separate.",
       "'The frame travels unchanged to the destination.' Each router builds a new frame.",
       "'Divide and conquer means guessing.' It means starting in the middle of the stack and testing to decide which half to search."),
    C("mistake", "A segment is TCP's PDU; UDP's is often called a datagram.", "Both are layer 4.")],
    "Ask which one surprised the learner."),
  S("summary", "Lesson summary", "Key points", [
    UL("Encapsulation adds headers going down the stack: data, segment, packet, frame, bits.",
       "Routers replace the frame (new MACs, new FCS) and reduce TTL; IP addresses stay the same without NAT.",
       "Choose bottom-up, top-down or divide-and-conquer based on the symptom.")],
    "Module 1 complete: the learner now has a layer map for every later module."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("What is the correct order of PDUs from layer 4 down to layer 1?", ["Segment, packet, frame, bits", "Packet, segment, frame, bits", "Frame, packet, segment, bits", "Segment, frame, packet, bits"], 0,
          ["Correct. Transport segment, network packet, data link frame, physical bits.", "Packets are layer 3, below segments.", "This is reversed between layers 2 and 4.", "Frames are layer 2, below packets."]),
       AQ("Why does a router reduce the TTL value of each packet it forwards?", ["To stop packets looping forever", "To speed up the next routing lookup", "To encrypt the packet for the next hop", "To tell the switch which port to use"], 0,
          ["Correct. A packet is discarded when TTL reaches zero, preventing endless loops.", "TTL has no effect on lookup speed.", "TTL has nothing to do with encryption.", "Switches use MAC addresses, not TTL."]),
       AQ("Which field does Ethernet use to detect corrupted frames?", ["Frame check sequence", "Time to live", "Sequence number", "Port number"], 0,
          ["Correct. The FCS (a CRC) detects frame corruption.", "TTL is in the IP header.", "Sequence numbers are in the TCP header.", "Port numbers are in the TCP or UDP header."]),
       AQ("Only one cloud application fails for a user; email and other sites work. Which troubleshooting approach fits BEST?", ["Bottom-up", "Top-down", "Replace hardware first", "Reboot the core switch"], 1,
          ["Starting at cables wastes time when most traffic works.", "Correct. A single failing app points to the upper layers first.", "There's no sign of a hardware fault.", "That would disrupt everyone for no reason."]),
       AQ("A technician pings the default gateway first, then decides whether to look up or down the stack. Which approach is this?", ["Divide and conquer", "Bottom-up", "Top-down", "Trial and error"], 0,
          ["Correct. Starting in the middle and choosing a direction is divide and conquer.", "Bottom-up starts at layer 1.", "Top-down starts at layer 7.", "This is a structured approach, not guessing."]))],
    "Aim for 4 of 5.")
 ]}

LESSONS = [L2, L3, L4]
