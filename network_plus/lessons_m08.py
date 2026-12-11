from n10lib import *

SRC = ["CompTIA Network+ N10-009 exam objectives (2.1)", "RFC 2328 (OSPFv2), RFC 4271 (BGP-4), RFC 7868 (EIGRP), RFC 5798 (VRRP), RFC 3022 (NAT)"]
M = "m08"; O = ["2.1"]

L1 = mk(M, 1, O, "Static routes and the routing table", SRC,
 head("How a router decides", ["Every router keeps a routing table: a list of networks it knows and where to send traffic for each. If a destination isn't in the table and there's no default route, the packet is dropped."],
      ("Most 'can't reach remote network' tickets end at a missing or wrong route.", ""),
      ["Read a routing table entry", "Configure the idea of a static route and default route", "Compare static and dynamic routing"],
      ("Know that 0.0.0.0/0 is the default route and that connected routes appear automatically.", "")) + [
  S("concept", "Conceptual explanation", "Routing table entries", [
    T(["Destination", "Next hop / interface", "Source"], ["10.1.1.0/24", "Gi0/0 (directly connected)", "Connected"], ["10.2.0.0/16", "via 10.1.1.2", "Static"], ["0.0.0.0/0", "via 203.0.113.1", "Static default route"]),
    C("must", "0.0.0.0/0 matches everything: it's the route of last resort.", "")], ""),
  S("technical", "Technical explanation", "Static vs. dynamic", [
    T(["", "Static", "Dynamic"], ["Configured by", "An administrator, by hand", "Routing protocols learn routes automatically"], ["Adapts to failures", "No (unless floating static backup)", "Yes, recalculates"],
      ["Overhead", "None on the network", "Protocol traffic and CPU"], ["Best for", "Small networks, stub sites, default routes", "Larger or changing networks"]),
    C("tip", "A floating static route has a higher administrative distance so it's used only if the primary route disappears.", "")], ""),
  S("example", "Real-world example", "A branch that can't reach HQ", [
    DEMO(("Symptom", "Branch users reach local servers but not 10.50.0.0/16 at HQ."), ("Check", "show route on the branch router: no entry for 10.50.0.0/16 and no default route."),
         ("Fix", "Add a static route 10.50.0.0/16 via the WAN next hop (or a default route to HQ)."), ("Verify", "traceroute to an HQ server now shows the WAN hop.")), C("compare", "Local works, remote fails: check the routing table.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which routing table entry is used when no more specific route matches?", ["0.0.0.0/0", "127.0.0.0/8", "169.254.0.0/16", "255.255.255.255/32"], 0,
        ["Correct. The default route.", "Loopback range.", "Link-local range.", "Limited broadcast."], "The route of last resort.",
        [("A small branch with one WAN link needs to reach everything else through HQ. What is the simplest routing choice?", ["A static default route to HQ", "Full BGP with every ISP", "OSPF across the internet", "No routes at all"], 0,
          ["Correct.", "Overkill for a stub site.", "Not across the internet.", "Then nothing remote works."])])], ""),
 ] + tail(["'Connected networks need static routes.' They appear automatically when an interface is up.", "'Static routes adapt to failures.' They don't, unless a backup route exists.", "'The default route is 255.255.255.255.' It's 0.0.0.0/0."],
          ("A route to a network only works if the return path exists too.", ""), ["Routing tables list destination, next hop and source.", "Default route 0.0.0.0/0.", "Static: simple, manual; dynamic: automatic, adapts."],
          [("What happens to a packet with no matching route and no default route?", ["It is dropped", "It is broadcast to all ports", "It is sent back to the sender", "It is forwarded to DNS"], 0, ["Correct.", "Routers don't do that.", "Not automatically.", "DNS isn't a router."]),
           ("Which routes appear automatically when an interface comes up with an IP?", ["Connected routes", "Static routes", "BGP routes", "Default routes"], 0, ["Correct.", "Configured by hand.", "Learned from peers.", "Configured or learned."]),
           ("What is a floating static route?", ["A backup static route with a higher administrative distance", "A static route that is copied between neighbouring routers", "A route learned from OSPF and then redistributed", "A static route configured without any next hop"], 0, ["Correct.", "No.", "That's dynamic.", "No."]),
           ("Which is an advantage of static routing?", ["No routing protocol overhead", "Automatic failover on link loss", "Easier to scale to hundreds of routers", "Learns new networks automatically"], 0, ["Correct.", "That's dynamic.", "Dynamic scales better.", "That's dynamic."]),
           ("Users at a branch can reach local servers but not HQ. Which command output should be checked FIRST on the branch router?", ["The routing table", "The MAC address table", "The DHCP lease list", "The wireless client list"], 0, ["Correct.", "Layer 2 only.", "Addressing works locally.", "Wireless isn't the issue."])]))

L2 = mk(M, 2, O, "Dynamic routing: OSPF, EIGRP and BGP", SRC,
 head("Letting routers talk", ["In a network with dozens of routers, static routes become unmanageable. Dynamic routing protocols let routers share what they know and recalculate when links fail."],
      ("Network+ asks you to compare protocols, not configure them.", ""),
      ["Compare link-state, advanced distance-vector and path-vector protocols", "Describe OSPF, EIGRP and BGP", "Choose a protocol for a scenario"],
      ("Classic: interior (OSPF, EIGRP) vs. exterior (BGP) and protocol types.", "")) + [
  S("concept", "Conceptual explanation", "Three protocols", [
    T(["Protocol", "Type", "Where", "Metric"], ["OSPF", "Link state (open standard)", "Inside an organisation (interior)", "Cost, based on bandwidth"],
      ["EIGRP", "Advanced distance vector (Cisco origin, now published)", "Inside an organisation", "Composite: bandwidth and delay by default"], ["BGP", "Path vector", "Between organisations / ISPs (exterior), large enterprises", "Path attributes, such as AS path"]),
    C("must", "BGP routes between autonomous systems; it's the routing protocol of the internet.", "")], ""),
  S("technical", "Technical explanation", "How they learn", [
    UL("Link-state (OSPF): each router builds a full map of the area and calculates the shortest paths itself.", "Distance vector: routers share their routes with neighbours; EIGRP adds fast convergence features.",
       "Path vector (BGP): routes carry the list of autonomous systems they pass through, which prevents loops and supports policy.", "Convergence: the time for all routers to agree after a change. Faster is better."),
    C("tip", "Multi-vendor enterprise interior network: OSPF. Connecting to multiple ISPs: BGP.", "")], ""),
  S("example", "Real-world example", "A growing company", [
    DEMO(("Inside", "Twenty routers across three sites run OSPF; a failed link is routed around in seconds."), ("Internet", "The company gets two ISPs and its own public range; it runs BGP with both."),
         ("Policy", "BGP prefers ISP A for outbound traffic and uses ISP B as backup."), ("Result", "Interior and exterior routing each use the right tool.")), C("compare", "IGP (OSPF, EIGRP) inside; EGP (BGP) between.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A company connects to two ISPs and wants to advertise its own public prefix to both. Which protocol is required?", ["BGP", "OSPF", "EIGRP", "RIP"], 0,
        ["Correct.", "OSPF is interior.", "EIGRP is interior.", "RIP is interior."], "Routing between autonomous systems.",
        [("Which protocol is link-state and an open standard?", ["OSPF", "EIGRP", "BGP", "Static routing"], 0, ["Correct.", "Advanced distance vector.", "Path vector.", "Not a protocol."])])], ""),
 ] + tail(["'BGP is only for ISPs.' Large enterprises use it too.", "'OSPF metric is hop count.' It's cost based on bandwidth.", "'Dynamic routing needs no planning.' Areas, summarisation and authentication still need design."],
          ("EIGRP originated at Cisco; OSPF is the open standard interior protocol.", ""), ["OSPF: link state, cost metric, interior.", "EIGRP: advanced distance vector, interior.", "BGP: path vector, between autonomous systems."],
          [("Which protocol type does BGP use?", ["Path vector", "Link state", "Distance vector", "Hybrid broadcast"], 0, ["Correct.", "OSPF.", "Older protocols like RIP.", "Not a type."]),
           ("Which metric does OSPF use?", ["Cost based on bandwidth", "Hop count only", "AS path length", "Packet loss"], 0, ["Correct.", "That's RIP.", "That's BGP.", "No."]),
           ("Which is an interior gateway protocol?", ["OSPF", "BGP", "NAT", "VRRP"], 0, ["Correct.", "Exterior.", "Translation.", "Redundancy."]),
           ("What does convergence mean in routing?", ["All routers agree on routes after a change", "Two VLANs are merged into one", "Two ISPs share one IP range", "A switch learns all MAC addresses"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Which protocol is most associated with routing between autonomous systems on the internet?", ["BGP", "OSPF", "EIGRP", "STP"], 0, ["Correct.", "Interior.", "Interior.", "Switching."])]))

L3 = mk(M, 3, O, "Route selection: prefix, AD and metric", SRC,
 head("When several routes match", ["A router may learn the same network from a static route, OSPF and BGP, with different prefix lengths. It follows a strict order to choose."],
      ("This order explains many 'why did traffic go that way?' puzzles.", ""),
      ["Apply longest prefix match", "Use administrative distance to compare sources", "Use metric to compare routes from the same protocol"],
      ("Know the order: prefix length, then AD, then metric. Know common AD values.", "")) + [
  S("concept", "Conceptual explanation", "The order", [
    UL("1. Longest prefix match: the most specific route wins (a /24 beats a /16).", "2. Administrative distance (AD): if prefixes are equal, the most trusted source wins (lower is better).", "3. Metric: if the source is the same protocol, the lowest metric wins."),
    T(["Source", "Typical default AD"], ["Connected", "0"], ["Static", "1"], ["eBGP", "20"], ["EIGRP (internal)", "90"], ["OSPF", "110"], ["RIP", "120"], ["iBGP", "200"]),
    C("must", "Lower AD = more trusted.", "")], "AD values shown are common defaults (Cisco); the order is what matters most."),
  S("technical", "Technical explanation", "Worked example", [
    T(["Route", "Prefix", "Source", "AD"], ["10.1.0.0/16", "/16", "Static", "1"], ["10.1.5.0/24", "/24", "OSPF", "110"], ["0.0.0.0/0", "/0", "Static", "1"]),
    P("A packet to 10.1.5.9 uses the OSPF /24 route: it's the longest match, even though the static route has a lower AD."),
    C("mistake", "AD only breaks ties between routes with the SAME prefix length.", "")], ""),
  S("example", "Real-world example", "The backup link that wasn't used", [
    DEMO(("Design", "Primary route via OSPF; backup static route to the same /24 via a 4G router."), ("Problem", "Traffic always goes over 4G."),
         ("Cause", "The static route has AD 1, beating OSPF's 110, so it's always preferred."), ("Fix", "Make it a floating static route with AD above 110 (for example 250).")), C("tip", "Floating static = static route with deliberately high AD.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A router has 172.16.0.0/16 via OSPF and 172.16.4.0/24 via RIP. Which route is used for 172.16.4.20?", ["The RIP /24 route", "The OSPF /16 route", "Both, load-balanced equally", "Neither; the packet is dropped"], 0,
        ["Correct. Longest prefix wins before AD is considered.", "Less specific.", "Different prefixes aren't balanced.", "There's a matching route."], "Check prefix length first.",
        [("Two routes to 10.0.0.0/24 exist: static (AD 1) and OSPF (AD 110). Which is installed?", ["The static route", "The OSPF route", "Whichever was learned first", "Both with equal priority"], 0,
          ["Correct. Same prefix, lower AD wins.", "Higher AD.", "Order learned doesn't decide.", "Different AD values."])])], ""),
 ] + tail(["'Lowest AD always wins.' Only between routes with the same prefix.", "'Metric compares OSPF with EIGRP.' Metrics only compare routes from the same protocol.", "'Static routes are always used.' A more specific dynamic route wins."],
          ("Order: prefix length, AD, metric.", ""), ["Longest prefix match first.", "Then lowest administrative distance.", "Then lowest metric within one protocol."],
          [("Which is checked FIRST in route selection?", ["Longest prefix match", "Administrative distance", "Metric", "Interface speed"], 0, ["Correct.", "Second.", "Third.", "Not directly."]),
           ("What is the default AD of a directly connected route?", ["0", "1", "90", "110"], 0, ["Correct.", "Static.", "EIGRP.", "OSPF."]),
           ("Which has the LOWER default administrative distance?", ["EIGRP internal (90)", "OSPF (110)", "RIP (120)", "iBGP (200)"], 0, ["Correct.", "Higher.", "Higher.", "Higher."]),
           ("Two OSPF routes to the same /24 have costs 20 and 40. Which is used?", ["Cost 20", "Cost 40", "Both always", "Neither"], 0, ["Correct.", "Higher cost.", "Only if equal.", "A route exists."]),
           ("Why would an admin set a static route's AD to 250?", ["To make it a backup to dynamic routes", "To make it preferred over connected routes", "To hide it from the routing table", "To enable NAT on the link"], 0, ["Correct.", "Impossible.", "No.", "Unrelated."])]))

L4 = mk(M, 4, O, "NAT and PAT", SRC,
 head("Many private hosts, few public addresses", ["An office of 300 people browses the internet from a single public IP address. Network address translation makes that possible."],
      ("NAT is everywhere: home routers, firewalls and cloud gateways.", ""),
      ["Explain why NAT exists", "Compare static NAT, dynamic NAT and PAT", "Choose the NAT type for a scenario"],
      ("Classic: many inside hosts share one public IP = PAT; one public IP mapped to one server = static NAT.", "")) + [
  S("concept", "Conceptual explanation", "Types", [
    T(["Type", "Mapping", "Use"], ["Static NAT", "One private to one public, permanent", "Publishing an internal server"], ["Dynamic NAT", "Private to a pool of public addresses, first come first served", "Less common today"],
      ["PAT (NAT overload)", "Many private to one public, using unique source ports", "Normal internet access for users"]),
    C("must", "PAT distinguishes sessions by port number, so thousands of hosts can share one public IP.", "")], ""),
  S("technical", "Technical explanation", "A PAT translation table", [
    T(["Inside local", "Inside global"], ["10.0.0.11:50001", "203.0.113.5:40001"], ["10.0.0.12:50001", "203.0.113.5:40002"], ["10.0.0.13:51234", "203.0.113.5:40003"]),
    C("tip", "Port forwarding is a static PAT rule: public IP:port maps to an inside server's IP:port.", "")], ""),
  S("example", "Real-world example", "An office and its web server", [
    DEMO(("Users", "300 users share 203.0.113.5 with PAT."), ("Server", "The public web server needs a fixed address: static NAT maps 203.0.113.10 to 10.0.10.5."),
         ("Firewall", "A rule allows TCP 443 to 203.0.113.10 only."), ("Result", "Users browse out; customers reach the web server in.")), C("compare", "Outbound sharing = PAT; inbound to a server = static NAT or port forwarding.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "An office of 200 users must browse the internet using one public IP address. Which method is used?", ["PAT", "Static NAT", "Dynamic NAT with a 200-address pool", "NAT64"], 0,
        ["Correct.", "One-to-one.", "Needs many public IPs.", "IPv6-to-IPv4 translation."], "Many-to-one.",
        [("An internal mail server must always be reachable at the same public IP. Which NAT type fits?", ["Static NAT", "PAT", "APIPA", "Dynamic NAT"], 0, ["Correct.", "Shares an IP for outbound.", "Not NAT.", "Address may change."])])], ""),
 ] + tail(["'NAT is a security feature.' It hides internal addresses but isn't a firewall.", "'PAT needs one public IP per user.' Ports make sharing possible.", "'Static NAT changes over time.' It's a permanent one-to-one mapping."],
          ("PAT is also called NAT overload.", ""), ["NAT conserves public IPv4 addresses.", "Static NAT 1:1; dynamic NAT from a pool; PAT many:1 with ports.", "Port forwarding publishes services."],
          [("What does PAT use to keep sessions apart?", ["Port numbers", "MAC addresses", "VLAN IDs", "TTL values"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Which NAT type is a permanent one-to-one mapping?", ["Static NAT", "PAT", "Dynamic NAT", "NAT64"], 0, ["Correct.", "Many to one.", "From a pool.", "IPv6 to IPv4."]),
           ("Why is NAT widely used with IPv4?", ["To conserve scarce public addresses", "To speed up routing lookups", "To replace DNS servers", "To encrypt internet traffic"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Public 203.0.113.5:8443 forwarded to 10.0.0.20:443 is an example of:", ["Port forwarding", "Dynamic NAT", "Route summarisation", "VLAN tagging"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Which statement is TRUE?", ["NAT hides internal addresses but is not a firewall", "NAT encrypts the traffic it passes between sites", "NAT is required for every IPv6 host on a LAN", "NAT replaces the need for routing on the edge"], 0, ["Correct.", "No.", "No.", "No."])]))

L5 = mk(M, 5, O, "FHRP, virtual IPs and subinterfaces", SRC,
 head("Keeping the gateway up", ["Every PC has one default gateway. If that router fails, the whole subnet is cut off, even if a second router is sitting right next to it. First hop redundancy protocols fix this."],
      ("FHRP and subinterfaces both appear in design and troubleshooting questions.", ""),
      ["Explain FHRP and the virtual IP", "Name common FHRPs (HSRP, VRRP)", "Explain subinterfaces and router-on-a-stick"],
      ("Classic: two routers share a virtual gateway address = FHRP.", "")) + [
  S("concept", "Conceptual explanation", "Virtual gateway", [
    UL("Two (or more) routers share a virtual IP (VIP) and virtual MAC.", "Hosts use the VIP as their default gateway.", "One router is active; if it fails, a standby router takes over the VIP within seconds.",
       "Examples: HSRP (Cisco) and VRRP (open standard)."),
    C("must", "Hosts never need reconfiguring because the gateway address doesn't change.", "")], ""),
  S("technical", "Technical explanation", "Subinterfaces", [
    UL("A subinterface is a logical interface on one physical port, such as Gi0/0.10 and Gi0/0.20.", "With 802.1Q, each subinterface handles one VLAN.",
       "Router-on-a-stick: one trunk link to the switch, one subinterface per VLAN, routing between VLANs."),
    C("compare", "Router-on-a-stick is simple but all inter-VLAN traffic shares one link; a layer 3 switch routes between VLANs internally and faster.", "")], ""),
  S("example", "Real-world example", "A redundant branch", [
    DEMO(("Setup", "R1 and R2 run VRRP; VIP 10.0.10.1 is the gateway for VLAN 10."), ("Failure", "R1 loses power."), ("Failover", "R2 becomes active for 10.0.10.1 within seconds; users barely notice."),
         ("VLANs", "R2 also has subinterfaces Gi0/0.10 and Gi0/0.20 on a trunk to route between the two VLANs.")), C("tip", "If clients use a router's real IP instead of the VIP, failover won't help them.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Two routers must provide a single default gateway address so hosts keep working if one router fails. What should be configured?", ["An FHRP such as VRRP", "Static NAT on both routers", "Spanning tree on the routers", "A second DHCP scope"], 0,
        ["Correct.", "Translation, not redundancy.", "Switching loop prevention.", "Doesn't make a gateway redundant."], "Shared virtual gateway.",
        [("One router port on a trunk routes between VLAN 10 and VLAN 20 using logical interfaces. What are these called?", ["Subinterfaces", "Loopbacks", "Virtual IPs", "Port channels"], 0,
          ["Correct.", "Loopbacks are internal.", "VIPs are FHRP addresses.", "Port channels bundle links."])])], ""),
 ] + tail(["'FHRP load-balances by default.' Basic HSRP/VRRP have one active router per group.", "'Hosts need two gateways configured.' They use one virtual IP.", "'Subinterfaces need extra cables.' They share one physical link."],
          ("Clients must point at the VIP, not a physical router address.", ""), ["FHRP (HSRP, VRRP) shares a virtual gateway IP.", "Failover keeps hosts working without changes.", "Subinterfaces + 802.1Q = router-on-a-stick."],
          [("Which is an open-standard FHRP?", ["VRRP", "HSRP", "OSPF", "LACP"], 0, ["Correct.", "Cisco.", "Routing.", "Link aggregation."]),
           ("What do hosts use as their default gateway in an FHRP design?", ["The virtual IP address", "The active router's real IP", "The switch management IP", "The DNS server address"], 0, ["Correct.", "Then failover wouldn't help.", "No.", "No."]),
           ("What is router-on-a-stick?", ["One trunk link with a subinterface per VLAN", "A router that runs without any routing table", "A wireless bridge mounted on an outdoor pole", "A router that runs only static NAT rules"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Which tag lets a subinterface identify its VLAN?", ["802.1Q", "802.11", "802.3af", "802.1X"], 0, ["Correct.", "Wi-Fi.", "PoE.", "Port authentication."]),
           ("Why do FHRPs improve availability?", ["The gateway survives a single router failure", "They double the speed of each uplink", "They prevent broadcast storms on access ports", "They encrypt traffic sent to the gateway"], 0, ["Correct.", "No.", "That's STP.", "No."])], "Module 8 complete."))

LESSONS = [L1, L2, L3, L4, L5]
