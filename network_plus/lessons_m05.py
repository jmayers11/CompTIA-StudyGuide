from n10lib import *

SRC = ["CompTIA Network+ N10-009 exam objectives (1.6)", "Vendor-neutral campus and data-centre design references (hierarchical and spine-leaf models)"]
M = "m05"; O = ["1.6"]

L1 = mk(M, 1, O, "Classic topologies", SRC,
 head("How devices are wired together", ["Draw lines between the devices in any network and a shape appears: a star around a switch, a ring of fiber, or a mesh of WAN links. That shape decides what happens when one link or device fails."],
      ("Topology questions are really resilience questions: what breaks if this fails?", ""),
      ["Describe star/hub-and-spoke, mesh, point-to-point and hybrid topologies", "Explain the failure impact of each", "Choose a topology for a requirement"],
      ("Expect scenarios like 'every site must keep working if any single link fails' (mesh) or 'all branches connect through head office' (hub and spoke).", "")) + [
  S("concept", "Conceptual explanation", "Four shapes", [
    DIAG(SVG("Topologies", 420, 290, [
      ("star", 10, 10, 400, 60, "Star / hub and spoke", "Everything connects to a central point", True), ("mesh", 10, 80, 400, 60, "Mesh", "Many or all nodes connect to each other", True),
      ("p2p", 10, 150, 400, 60, "Point to point", "One link between two endpoints"), ("hyb", 10, 220, 400, 60, "Hybrid", "A mix, such as stars joined by a mesh core")]), {
      "star": "LAN switches form stars: each PC connects to the switch. In WANs, hub and spoke means branches connect only to head office. The centre is a single point of failure.",
      "mesh": "A full mesh connects every node to every other; a partial mesh connects some. Very resilient but costly; links grow quickly (n(n-1)/2 for a full mesh).",
      "p2p": "A dedicated link between two sites or devices, such as a leased line or a wireless bridge between buildings.",
      "hyb": "Real networks combine topologies, such as star-wired floors joined to a meshed core."}),
    C("must", "Full mesh links = n(n-1)/2. Five sites need 10 links.", "A quick formula that appears in questions.")], "Tap each shape."),
  S("technical", "Technical explanation", "Trade-offs", [
    T(["Topology", "Resilience", "Cost/complexity", "Typical use"], ["Star / hub and spoke", "Centre is a single point of failure", "Low", "LANs; branches to HQ"],
      ["Full mesh", "Very high", "High", "Core links, critical WAN"], ["Partial mesh", "High where it matters", "Medium", "Most enterprise WANs"], ["Point to point", "Single link", "Low", "Building-to-building links"]),
    C("tip", "If the requirement says 'no single point of failure', a star with one centre doesn't meet it.", "")], ""),
  S("example", "Real-world example", "Five offices", [
    DEMO(("Hub and spoke", "All four branches connect to HQ. If HQ's router fails, branches can't reach each other."), ("Full mesh", "Every office links to every other: 10 links, high cost."),
         ("Partial mesh", "HQ and the two biggest branches mesh; small branches connect to two of them."), ("Choice", "Partial mesh balances resilience and cost.")), C("compare", "Hub and spoke is simple; mesh is resilient.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "How many links does a full mesh of six sites require?", ["15", "6", "12", "30"], 0,
        ["Correct. 6 x 5 / 2 = 15.", "That's one link per site, not a full mesh.", "That's 6 x 2.", "That counts each link twice (6 x 5)."], "Use n(n-1)/2.",
        [("All branches connect only to head office, so branch-to-branch traffic passes through HQ. Which topology is this?", ["Hub and spoke", "Full mesh", "Bus", "Point to point"], 0,
          ["Correct.", "Full mesh links every site directly.", "Bus is a legacy shared cable.", "Point to point is a single link."])])], ""),
 ] + tail(["'Star means no single point of failure.' The centre is one.", "'Mesh is always best.' It costs more links and management.", "'Hybrid is a separate technology.' It just combines shapes."],
          ("Full mesh link count is n(n-1)/2, not n x (n-1).", ""), ["Star/hub and spoke: simple, central failure point.", "Mesh: resilient, costly; n(n-1)/2 links.", "Point to point: one link.", "Hybrid: a mix."],
          [("Which topology has a single point of failure at its centre?", ["Star", "Full mesh", "Partial mesh", "Ring with dual paths"], 0, ["Correct.", "Full mesh has many paths.", "Partial mesh adds redundancy.", "Dual rings add redundancy."]),
           ("A wireless bridge connects exactly two buildings. Which topology is this?", ["Point to point", "Hub and spoke", "Full mesh", "Hybrid"], 0, ["Correct.", "There's no central hub.", "Only two endpoints.", "It's one simple link."]),
           ("How many links does a full mesh of four sites need?", ["6", "4", "8", "12"], 0, ["Correct. 4 x 3 / 2.", "That's one per site.", "That's 4 x 2.", "That's 4 x 3."]),
           ("Which topology offers the most redundancy?", ["Full mesh", "Star", "Hub and spoke", "Point to point"], 0, ["Correct.", "Star relies on the centre.", "Spokes rely on the hub.", "One link only."]),
           ("A network uses star-wired floors connected by a meshed core. What is this called?", ["Hybrid", "Bus", "Point to point", "Ad hoc"], 0, ["Correct.", "Bus is a shared cable.", "Point to point is one link.", "Ad hoc is a wireless mode."])]))

L2 = mk(M, 2, O, "Three-tier, collapsed core and spine-and-leaf", SRC,
 head("Designing for size", ["A campus with thousands of users and a data centre full of virtual machines need different designs. Campuses usually use a hierarchical model; modern data centres use spine-and-leaf."],
      ("These designs keep networks predictable as they grow.", ""),
      ["Describe the core, distribution and access layers", "Explain when to use a collapsed core", "Describe spine-and-leaf and why data centres use it"],
      ("Expect questions on which layer users plug into (access) and why spine-and-leaf suits east-west traffic.", "")) + [
  S("concept", "Conceptual explanation", "The three-tier hierarchical model", [
    T(["Layer", "Job", "Typical devices"], ["Core", "Fast, reliable transport between distribution blocks", "High-speed layer 3 switches/routers"],
      ["Distribution", "Policy, routing between VLANs, aggregation of access switches", "Layer 3 switches"], ["Access", "Where end devices connect; PoE, port security, VLANs", "Access switches, APs"]),
    C("must", "Users and endpoints connect at the access layer.", "The core should do fast forwarding with minimal policy.")], ""),
  S("technical", "Technical explanation", "Collapsed core and spine-and-leaf", [
    DIAG(SVG("Data-centre designs", 420, 220, [
      ("cc", 10, 10, 400, 60, "Collapsed core", "Core and distribution combined in one layer"), ("spine", 10, 80, 400, 60, "Spine switches", "Every leaf connects to every spine", True),
      ("leaf", 10, 150, 400, 60, "Leaf switches", "Servers connect here; any leaf to any leaf in two hops", True)]), {
      "cc": "Smaller sites merge core and distribution into one pair of switches. Cheaper and simpler; the trade-off is less separation as the network grows.",
      "spine": "Spines are the backbone. Leaves never connect to each other, and spines never connect to each other.",
      "leaf": "Servers attach to leaves. Any server reaches any other through leaf, spine, leaf: a predictable, equal path that suits heavy server-to-server traffic."}),
    C("compare", "Three-tier suits north-south campus traffic; spine-and-leaf suits east-west data-centre traffic.", "")], ""),
  S("example", "Real-world example", "Two designs, two buildings", [
    DEMO(("Campus HQ", "Access switches on each floor, distribution switches per building, a redundant core."), ("Small branch", "A collapsed core pair does both core and distribution jobs."),
         ("Data centre", "Spine-and-leaf: adding servers means adding a leaf; adding capacity means adding a spine."), ("Result", "Each site uses the design that fits its traffic and size.")), C("tip", "Scale out a spine-leaf fabric by adding spines (bandwidth) or leaves (ports).", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "In which layer of the three-tier model do employee laptops and IP phones connect?", ["Access", "Core", "Distribution", "Spine"], 0,
        ["Correct.", "The core moves traffic between blocks.", "Distribution aggregates access switches.", "Spine belongs to spine-and-leaf."], "Where are the edge ports?",
        [("A data centre needs predictable latency between any two servers as it grows. Which design fits BEST?", ["Spine and leaf", "Hub and spoke", "Collapsed core", "Single flat switch"], 0,
          ["Correct. Any leaf to any leaf is always two hops via a spine.", "Hub and spoke centralises everything.", "Collapsed core suits small sites.", "A flat design doesn't scale."])])], ""),
 ] + tail(["'Leaves connect to each other.' They connect only to spines.", "'Collapsed core removes the access layer.' It merges core and distribution only.", "'The core should apply lots of policy.' The core should forward fast; policy belongs at distribution."],
          ("Spine-and-leaf is a data-centre design, not a campus one.", ""), ["Three-tier: core, distribution, access.", "Collapsed core merges core and distribution.", "Spine-and-leaf: every leaf to every spine; suits east-west traffic."],
          [("Which layer of the hierarchical model aggregates access switches and applies policy?", ["Distribution", "Core", "Access", "Leaf"], 0, ["Correct.", "Core forwards fast.", "Access is the edge.", "Leaf is spine-leaf."]),
           ("In a spine-and-leaf design, what connects to every spine switch?", ["Every leaf switch", "Every server", "Every other spine", "The internet router only"], 0, ["Correct.", "Servers connect to leaves.", "Spines don't interconnect.", "Not the defining feature."]),
           ("Which design merges the core and distribution layers?", ["Collapsed core", "Spine and leaf", "Full mesh", "Hub and spoke"], 0, ["Correct.", "Spine-leaf is different.", "Mesh is a topology.", "Hub and spoke is a WAN topology."]),
           ("Why is spine-and-leaf popular for virtualised data centres?", ["It suits heavy east-west traffic", "It removes the need for any routing", "It needs only one switch per rack row", "It only supports north-south traffic"], 0,
            ["Correct.", "Spine-leaf fabrics usually route.", "It uses many switches.", "It's built for east-west."]),
           ("Which layer should do fast forwarding with minimal policy?", ["Core", "Access", "Distribution", "Leaf"], 0, ["Correct.", "Access enforces edge features.", "Distribution applies policy.", "Leaf is a spine-leaf term."])]))

L3 = mk(M, 3, O, "Traffic flows: north-south and east-west", SRC,
 head("Which way is the traffic going?", ["Ten years ago most traffic went from users out to the internet. Today, in data centres, most traffic is between servers: an app server talking to a database, or microservices calling each other."],
      ("Traffic direction changes where you put firewalls and monitoring.", ""),
      ["Define north-south and east-west traffic", "Explain why east-west traffic has grown", "Place security and monitoring for each flow"],
      ("Expect definition questions and design questions about inspecting traffic between servers.", "")) + [
  S("concept", "Conceptual explanation", "Two directions", [
    T(["Flow", "Meaning", "Examples"], ["North-south", "In and out of the data centre or network", "Users to the internet, internet clients to a web server"],
      ["East-west", "Within the data centre, between servers or VMs", "App server to database, VM to VM, microservices"]),
    C("must", "North-south crosses the perimeter; east-west stays inside.", "")], ""),
  S("technical", "Technical explanation", "Securing each direction", [
    UL("Perimeter firewalls inspect north-south traffic.", "East-west traffic may never cross the perimeter firewall, so attackers who get inside can move laterally unseen.",
       "Internal segmentation, microsegmentation and host firewalls control east-west traffic.", "Spine-and-leaf designs are optimised for high east-west volumes."),
    C("tip", "If a question asks how to stop lateral movement between servers, the answer is internal segmentation, not a bigger perimeter firewall.", "")], ""),
  S("example", "Real-world example", "A compromised web server", [
    DEMO(("Breach", "An attacker compromises a public web server."), ("Lateral move", "From there, they try to reach the database server directly."),
         ("Without segmentation", "East-west traffic is unfiltered; the attempt succeeds."), ("With segmentation", "Only the app server may reach the database on its port; the web server's attempt is blocked and logged.")),
    C("compare", "North-south controls stop outsiders; east-west controls limit the damage once someone is inside.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Traffic from an application server to a database server in the same data centre is an example of:", ["East-west traffic", "North-south traffic", "Broadcast traffic", "Anycast traffic"], 0,
        ["Correct.", "North-south crosses the perimeter.", "Broadcast reaches all local hosts.", "Anycast goes to the nearest of many."], "Does it leave the data centre?",
        [("Which control BEST limits lateral movement between servers?", ["Internal segmentation between server groups", "A faster internet connection for the site", "A larger perimeter firewall at the edge", "Longer DHCP lease times for the servers"], 0,
          ["Correct.", "Bandwidth doesn't restrict access.", "Perimeter firewalls may never see east-west traffic.", "DHCP leases don't control access."])])], ""),
 ] + tail(["'All traffic passes the perimeter firewall.' East-west often doesn't.", "'East-west means wireless.' It means server-to-server inside the data centre.", "'North-south is only outbound.' It covers both in and out."],
          ("Microsegmentation is a common answer for east-west control.", ""), ["North-south: in and out of the network.", "East-west: between servers inside.", "Control east-west with segmentation and microsegmentation."],
          [("A user browsing a public website from the office generates which flow?", ["North-south", "East-west", "Multicast", "Anycast"], 0, ["Correct.", "It leaves the network.", "Not a flow direction.", "Not a flow direction."]),
           ("Why has east-west traffic grown in data centres?", ["Virtualisation and microservices talk server to server", "More users browse public websites than before", "Wireless access replaced most wired access ports", "IPv6 removed broadcasts from every data centre"], 0, ["Correct.", "That's north-south.", "Not the reason.", "Not the reason."]),
           ("Which design is optimised for heavy east-west traffic?", ["Spine and leaf", "Hub and spoke", "Point to point", "Star with one switch"], 0, ["Correct.", "Centralises paths.", "Single link.", "Doesn't scale."]),
           ("Which control is MOST effective against east-west lateral movement?", ["Microsegmentation", "Perimeter NAT", "CDN caching", "Port forwarding"], 0, ["Correct.", "NAT is at the edge.", "CDN is for content.", "Port forwarding opens access."]),
           ("Traffic between two VMs on different hosts in one data centre is:", ["East-west", "North-south", "Out-of-band", "Broadcast"], 0, ["Correct.", "It stays inside.", "Out-of-band is management.", "Not broadcast."])], "Module 5 complete."))

LESSONS = [L1, L2, L3]
