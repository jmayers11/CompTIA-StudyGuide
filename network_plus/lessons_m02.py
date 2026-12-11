from lib import *

SRC = ["CompTIA Network+ N10-009 exam objectives (1.2)", "NIST SP 800-41 Rev. 1, Guidelines on Firewalls and Firewall Policy", "NIST SP 800-94, Guide to Intrusion Detection and Prevention Systems"]

def lesson(n, title, slides, minutes=25):
    return {"id": f"n10-m02-l{n}", "module": "m02", "n": n, "obj": ["1.2"], "title": title, "minutes": minutes, "sources": SRC, "slides": slides}

L1 = lesson(1, "Routers, switches and firewalls", [
  S("intro", "Introduction", "Three boxes in every network closet", [
    P("Open the comms cabinet in almost any office and you'll find the same three things: a router connecting the site to the outside world, one or more switches connecting desks, and a firewall deciding what traffic is allowed. Sometimes they're combined in one box; sometimes they're virtual machines in the cloud."),
    C("real", "Objective 1.2 lists physical AND virtual appliances. A virtual firewall in a cloud VPC does the same job as a physical one.", "Expect questions that don't care whether the device is a box or software.")],
    "Ask the learner which of these three their home router actually contains (usually all three)."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Compare the jobs of routers, switches and firewalls", "Explain stateless versus stateful filtering", "Choose the right appliance for a requirement", "Recognise virtual versions of each appliance"),
    C("exam", "Scenario questions describe a need ('separate two networks', 'block inbound traffic') and ask which appliance meets it.", "Match the verb in the stem to the device's job.")],
    "Keep the focus on what each device decides."),
  S("concept", "Conceptual explanation", "What each one decides", [
    T(["Appliance", "Decides", "Based on", "Layer"],
      ["Switch", "Which local port gets a frame", "Destination MAC address", "2 (3 for a layer 3 switch)"],
      ["Router", "Which network a packet goes to next", "Destination IP and the routing table", "3"],
      ["Firewall", "Whether traffic is allowed at all", "Rules: addresses, ports, protocols, sometimes applications", "3-4, up to 7 for NGFW"]),
    C("must", "Switches connect devices within a network, routers connect networks, firewalls enforce policy between zones.", "Most 'which device' questions reduce to this sentence.")],
    "Point out that many products combine these roles."),
  S("technical", "Technical explanation", "Stateless versus stateful firewalls", [
    DIAG(SVG("Firewall types", 420, 220, [
      ("acl", 10, 10, 400, 60, "Stateless (packet filter / ACL)", "Checks each packet against rules alone"),
      ("sf", 10, 80, 400, 60, "Stateful firewall", "Tracks connections; allows replies automatically", True),
      ("ngfw", 10, 150, 400, 60, "Next-generation firewall (NGFW)", "Adds application awareness and IPS", True)]), {
      "acl": "A stateless filter, such as a router ACL, looks at each packet on its own. To allow web browsing you must write rules for both the outbound request and the inbound replies, often by allowing high ports, which is less secure.",
      "sf": "A stateful firewall keeps a state table of active connections. When an inside client opens a connection, the reply traffic is allowed automatically because it matches a known session.",
      "ngfw": "An NGFW does stateful filtering plus deep inspection: it can identify applications regardless of port, apply user-based rules and include intrusion prevention."}),
    C("compare", "Router ACL: fast and simple, no memory of connections. Stateful firewall: remembers connections, so return traffic needs no extra rule.", "Questions about 'allowing reply traffic automatically' point to stateful inspection.")],
    "Tap each tier; ask which would block an app tunnelling over port 443 (NGFW)."),
  S("example", "Real-world example", "Picking the device for the job", [
    DEMO(("Requirement 1", "Twenty new desks need wired connections in the same office network. A switch adds the ports."),
         ("Requirement 2", "The office must reach a new branch on a different subnet. A router (or layer 3 switch) forwards between the networks."),
         ("Requirement 3", "Only HTTPS from the internet may reach the public web server. A firewall rule allows TCP 443 to that server and denies the rest."),
         ("Requirement 4", "The company runs servers in a cloud VPC. A virtual firewall or cloud security group applies the same policy there.")),
    C("tip", "Read the requirement's verb: connect (switch), route between (router), allow or block (firewall).", "This shortcut works for most appliance questions.")],
    "Ask: which device would you add to separate the guest Wi-Fi from staff traffic? (Firewall or router with ACLs, plus VLANs.)"),
  S("check1", "Knowledge checkpoint", "Checkpoint: choose the appliance", [
    CHK("c1", "An administrator wants web replies to reach internal users without writing separate inbound rules for every response. Which feature provides this?",
        ["Stateless packet filtering on the router", "Stateful inspection on the firewall", "Port mirroring on the core switch", "MAC address learning on the switch"], 1,
        ["Stateless filters need explicit rules for replies.", "Correct. Stateful firewalls track connections and allow matching return traffic.", "Port mirroring copies traffic for monitoring; it doesn't filter.", "MAC learning forwards frames; it doesn't apply security policy."],
        "Which device remembers connections?",
        [("A company needs to connect its HR subnet and its Sales subnet so they can share a printer. Which device is required?",
          ["An unmanaged switch", "A router or layer 3 switch", "A wireless access point", "A network hub"], 1,
          ["An unmanaged switch can't forward between subnets.", "Correct. Traffic between different subnets must be routed.", "An AP adds wireless access, not routing.", "A hub repeats bits on one network."])])],
    "If the learner chose stateless filtering, revisit the diagram."),
  S("misconceptions", "Common misconceptions", "Watch out for these", [
    UL("'A firewall replaces a router.' Many firewalls can route, but their main job is policy enforcement.",
       "'Switches provide security between departments.' VLANs separate traffic, but a router or firewall enforces rules between them.",
       "'Virtual appliances are less capable.' A virtual firewall or router performs the same function in software."),
    C("mistake", "Router ACLs are stateless unless the product says otherwise.", "Don't assume an ACL tracks sessions.")],
    "Ask which one the learner had wrong."),
  S("summary", "Lesson summary", "Key points", [
    UL("Switches connect devices in a network by MAC address; routers connect networks by IP address.", "Firewalls enforce allow/deny policy between zones.",
       "Stateful firewalls track sessions; stateless filters check each packet alone; NGFWs add application awareness and IPS.", "Physical and virtual appliances do the same jobs.")],
    "Recap with the four requirements."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which appliance forwards traffic between different IP subnets?", ["Router", "Unmanaged switch", "Hub", "Media converter"], 0,
          ["Correct. Routers forward packets between networks.", "Unmanaged switches stay within one network.", "Hubs repeat bits.", "Media converters change cable types."]),
       AQ("What does a stateful firewall keep that a stateless filter doesn't?", ["A table of active connections", "A table of MAC addresses", "A list of DHCP leases", "A cache of DNS answers"], 0,
          ["Correct. The state table lets it allow matching return traffic.", "MAC tables belong to switches.", "DHCP leases belong to DHCP servers.", "DNS caches belong to resolvers."]),
       AQ("A firewall blocks a file-sharing app even though it uses TCP 443. Which type of firewall is this MOST likely?", ["Next-generation firewall", "Stateless router ACL", "Basic packet filter", "Layer 2 bridge"], 0,
          ["Correct. NGFWs identify applications regardless of port.", "ACLs only see addresses and ports.", "A basic packet filter can't tell apps apart on the same port.", "Bridges don't apply application policy."]),
       AQ("A cloud workload needs the same traffic rules as an on-site firewall provides. What is the BEST option?", ["A virtual firewall or cloud security group", "An extra unmanaged switch on site", "A wireless controller in the cloud", "A longer DHCP lease time"], 0,
          ["Correct. Virtual appliances enforce policy inside the cloud network.", "An on-site switch can't filter cloud traffic.", "Wireless controllers manage APs.", "Lease time has nothing to do with filtering."]),
       AQ("Which device mainly uses destination MAC addresses to forward traffic?", ["Switch", "Router", "Firewall", "Proxy server"], 0,
          ["Correct. Switches forward frames by MAC address.", "Routers use IP addresses.", "Firewalls apply rules.", "Proxies act at the application layer."]))],
    "Aim for 4 of 5.")
])

L2 = lesson(2, "IDS, IPS, proxies and load balancers", [
  S("intro", "Introduction", "Watching, blocking, relaying and sharing", [
    P("Beyond the basic three, networks use specialised appliances: an IDS watches traffic and alerts, an IPS sits in the path and blocks, a proxy relays requests on behalf of clients, and a load balancer spreads requests across servers."),
    C("real", "The key question for each is where it sits and what it's allowed to do: watch only, or change and block traffic.", "Placement and action decide most exam answers about these devices.")],
    "Ask which of these the learner has seen in a job or lab."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Compare IDS and IPS by placement and action", "Explain forward and reverse proxies", "Describe how a load balancer improves availability", "Pick the right device for a scenario"),
    C("exam", "Classic pairings: IDS = passive/out of band/alerts; IPS = inline/blocks. Forward proxy = for clients; reverse proxy = in front of servers.", "Memorise these pairs.")],
    ""),
  S("concept", "Conceptual explanation", "Inline or out of band", [
    T(["Device", "Placement", "Action", "Risk if it fails"],
      ["IDS", "Out of band, fed by a tap or SPAN port", "Detects and alerts only", "Traffic keeps flowing; you lose visibility"],
      ["IPS", "Inline, in the traffic path", "Detects and blocks or drops", "Can block legitimate traffic or fail closed"],
      ["Proxy", "Between clients and servers", "Relays, caches and filters requests", "Users may lose web access"],
      ["Load balancer", "In front of a server pool", "Distributes requests, checks server health", "A single load balancer can become a single point of failure"]),
    C("must", "IDS detects; IPS prevents. An IPS must be inline to block.", "If a question says the device 'can drop malicious packets', it's an IPS.")],
    "Highlight the 'risk if it fails' column; it explains why IPS tuning matters."),
  S("technical", "Technical explanation", "Proxies and load balancers", [
    DIAG(SVG("Proxy types", 420, 220, [
      ("fwd", 10, 10, 400, 60, "Forward proxy", "Users -> proxy -> internet"),
      ("rev", 10, 80, 400, 60, "Reverse proxy", "Internet -> proxy -> internal web servers", True),
      ("lb", 10, 150, 400, 60, "Load balancer", "Spreads requests across healthy servers", True)]), {
      "fwd": "A forward proxy acts for internal clients. It can cache content, filter URLs and hide client addresses from external sites.",
      "rev": "A reverse proxy sits in front of servers and receives requests from the internet on their behalf. It can terminate TLS, cache and protect the real servers from direct exposure.",
      "lb": "A load balancer distributes requests using methods such as round robin or least connections, and runs health checks so failed servers stop receiving traffic. Many load balancers also act as reverse proxies."}),
    C("compare", "Forward proxy protects and controls clients; reverse proxy protects and fronts servers.", "Look at who the device is acting for.")],
    "Ask which one a company would put in front of its public website."),
  S("example", "Real-world example", "A busy online shop", [
    DEMO(("Problem", "The shop's single web server slows down at lunchtime and crashed once last week."),
         ("Load balancer", "Three web servers are placed behind a load balancer. Health checks remove a server that stops responding."),
         ("IPS", "An inline IPS in front of the load balancer drops known exploit attempts before they reach the servers."),
         ("Internal staff", "Staff browsing goes through a forward proxy that filters categories and caches common updates.")),
    C("tip", "If a question mentions 'health checks' or 'distribute traffic across servers', think load balancer.", "If it mentions 'cache' and 'users', think forward proxy.")],
    "Ask what new single point of failure the design introduced (the load balancer; fix with a redundant pair)."),
  S("check1", "Knowledge checkpoint", "Checkpoint: pick the device", [
    CHK("c1", "A security team wants to analyse a copy of all traffic on a core link without any risk of interrupting it. Which setup fits BEST?",
        ["An IPS placed inline on the core link", "An IDS fed from a SPAN port or network tap", "A reverse proxy in front of the core switch", "A load balancer between the two core switches"], 1,
        ["An inline IPS can drop or delay traffic if it fails.", "Correct. An IDS on a copy of the traffic can't interrupt the link.", "A reverse proxy fronts servers; it isn't a monitoring tool.", "Load balancers distribute requests to servers."],
        "Which device only watches?",
        [("Which device would a company place in front of its public web servers to terminate TLS and hide the servers' real addresses?",
          ["Forward proxy", "Reverse proxy", "Network IDS", "Unmanaged switch"], 1,
          ["A forward proxy acts for internal clients.", "Correct. A reverse proxy fronts servers for incoming requests.", "An IDS only observes.", "Switches don't terminate TLS."])])],
    ""),
  S("misconceptions", "Common misconceptions", "Watch out for these", [
    UL("'An IDS can block attacks.' It can alert and sometimes trigger other devices, but it doesn't sit inline to drop traffic.",
       "'A proxy and a firewall are the same.' A proxy relays application requests; a firewall allows or denies traffic by rule.",
       "'A load balancer removes all single points of failure.' One load balancer is itself a single point unless it's paired."),
    C("mistake", "Inline placement is what lets an IPS block. Out-of-band devices can't.", "Placement words in the question stem are the clue.")],
    ""),
  S("summary", "Lesson summary", "Key points", [
    UL("IDS: out of band, detects and alerts. IPS: inline, detects and blocks.", "Forward proxy serves clients; reverse proxy fronts servers.",
       "Load balancers distribute requests and use health checks to remove failed servers.")],
    ""),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("What is the main difference between an IDS and an IPS?", ["An IPS is inline and can block traffic", "An IDS encrypts traffic before analysis", "An IPS only works on wireless networks", "An IDS forwards traffic between subnets"], 0,
          ["Correct. IPS sits inline and can drop malicious traffic; IDS only alerts.", "Neither device's role is encryption.", "Both work on wired and wireless traffic.", "Forwarding between subnets is routing."]),
       AQ("Which device removes a failed web server from service by using health checks?", ["Load balancer", "Forward proxy", "Network IDS", "Patch panel"], 0,
          ["Correct. Health checks let a load balancer stop sending traffic to failed servers.", "A forward proxy serves client requests.", "An IDS only observes.", "A patch panel is passive cabling."]),
       AQ("Users' web requests are cached and filtered by category before going to the internet. Which device does this?", ["Forward proxy", "Reverse proxy", "Load balancer", "Layer 2 switch"], 0,
          ["Correct. A forward proxy acts for clients, caching and filtering.", "A reverse proxy acts for servers.", "A load balancer spreads requests across servers.", "Switches don't filter web categories."]),
       AQ("Why might an inline IPS cause an outage that an IDS would not?", ["It can drop legitimate traffic if it misfires or fails", "It needs a dedicated fibre link to each host", "It turns off the switch's spanning tree", "It forces all traffic to use UDP"], 0,
          ["Correct. Being in the path means false positives or failures affect real traffic.", "IPS placement doesn't require links to every host.", "IPS has no effect on spanning tree.", "IPS doesn't change transport protocols."]),
       AQ("Which device receives internet requests on behalf of internal web servers?", ["Reverse proxy", "Forward proxy", "Wireless controller", "Hub"], 0,
          ["Correct. That is the definition of a reverse proxy.", "A forward proxy handles outbound client requests.", "Wireless controllers manage APs.", "Hubs repeat signals."]))],
    "Aim for 4 of 5.")
])

L3 = lesson(3, "Storage and wireless appliances", [
  S("intro", "Introduction", "Where the files and the Wi-Fi live", [
    P("Two more appliance families appear in objective 1.2: storage (NAS and SAN) and wireless (access points and controllers). Both are judged by how devices connect to them and what they present."),
    C("real", "A small office might use one NAS box for shared files; a data centre uses a SAN to give servers fast block storage.", "The difference is what the storage looks like to the client.")],
    ""),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Compare NAS and SAN", "Explain file-level versus block-level storage", "Describe the roles of access points and wireless controllers", "Choose storage or wireless appliances for a scenario"),
    C("exam", "Key pairings: NAS = file level over the LAN; SAN = block level on a dedicated network. Lightweight AP = managed by a controller.", "")],
    ""),
  S("concept", "Conceptual explanation", "NAS versus SAN", [
    T(["", "NAS", "SAN"],
      ["What clients see", "Shared folders (files)", "Raw disks/volumes (blocks)"],
      ["Typical protocols", "SMB, NFS over Ethernet", "Fibre Channel, iSCSI"],
      ["Network", "Regular LAN", "Usually a dedicated storage network"],
      ["Typical users", "Users and small offices", "Servers, databases, virtual machine hosts"]),
    C("must", "NAS = file-level access; SAN = block-level access.", "If the server formats the storage itself, it's block storage from a SAN.")],
    ""),
  S("technical", "Technical explanation", "Access points and controllers", [
    DIAG(SVG("Wireless appliances", 420, 220, [
      ("aut", 10, 10, 400, 60, "Autonomous (standalone) AP", "Configured one by one"),
      ("lw", 10, 80, 400, 60, "Lightweight AP", "Gets its configuration from a controller", True),
      ("wlc", 10, 150, 400, 60, "Wireless LAN controller", "Central config, roaming, channel and power", True)]), {
      "aut": "An autonomous AP holds its own configuration. Fine for one or two APs, but changes must be made on every AP separately.",
      "lw": "A lightweight AP is managed by a controller (on-site or cloud). It needs little local configuration.",
      "wlc": "A wireless LAN controller centrally manages many APs: SSIDs, security, firmware, channel and power settings, and smooth roaming."}),
    C("tip", "Many APs + consistent settings + roaming = controller.", "Covered further in Module 10 (2.3).")],
    ""),
  S("example", "Real-world example", "A growing clinic", [
    DEMO(("Files", "Staff need shared folders for documents. A NAS with SMB shares and backups fits."),
         ("Servers", "The clinic's virtual machine hosts need fast shared disks for live migration. An iSCSI SAN fits."),
         ("Wi-Fi", "The clinic grows from 3 to 25 APs; changing SSID settings on each is slow. Lightweight APs with a controller fix this."),
         ("Result", "Each appliance matches the access pattern: files, blocks or centrally managed wireless.")),
    C("remember", "iSCSI carries SCSI block commands over IP, so a SAN can run on Ethernet.", "Don't assume every SAN needs Fibre Channel.")],
    ""),
  S("check1", "Knowledge checkpoint", "Checkpoint: storage and wireless", [
    CHK("c1", "A database server needs a volume it can format with its own file system and that performs like a local disk. Which option fits BEST?",
        ["A NAS share mapped over SMB", "A SAN LUN presented over iSCSI", "A USB drive on the file server", "A cloud file sync folder"], 1,
        ["A NAS share is file level; the server can't format it.", "Correct. A SAN presents block storage the server formats itself.", "A USB drive on another server isn't shared block storage for the database server.", "File sync folders are file level, not block level."],
        "Which option gives block-level access?",
        [("An organisation has 60 APs and wants consistent SSIDs and seamless roaming. What should it deploy?",
          ["More autonomous APs configured one by one", "A wireless LAN controller with lightweight APs", "A NAS appliance on each floor of the site", "A managed hub in each wiring closet"], 1,
          ["Autonomous APs must be configured one by one.", "Correct. A controller centrally manages APs and roaming.", "NAS devices store files.", "Hubs are obsolete layer 1 devices."])])],
    ""),
  S("misconceptions", "Common misconceptions", "Watch out for these", [
    UL("'A SAN is just a big NAS.' They present storage differently: blocks versus files.", "'Every SAN needs Fibre Channel.' iSCSI SANs run over Ethernet.",
       "'A controller sits in the data path for all wireless traffic.' Depending on the design, traffic may be tunnelled to the controller or switched locally at the AP."),
    C("mistake", "NAS appears to clients as a file server; SAN appears to servers as disks.", "")],
    ""),
  S("summary", "Lesson summary", "Key points", [
    UL("NAS: file-level storage over the LAN (SMB, NFS).", "SAN: block-level storage on a storage network (Fibre Channel, iSCSI).",
       "Autonomous APs are managed individually; lightweight APs are managed by a controller.")],
    ""),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which protocols are typically used to access a NAS?", ["SMB and NFS", "Fibre Channel and FCoE", "OSPF and BGP", "SNMP and syslog"], 0,
          ["Correct. NAS provides file shares over SMB and NFS.", "Fibre Channel is a SAN technology.", "Those are routing protocols.", "Those are monitoring protocols."]),
       AQ("What does a SAN present to a server?", ["Block-level storage", "Shared folders", "Web pages", "Wireless SSIDs"], 0,
          ["Correct. A SAN provides block storage the server formats.", "Shared folders are NAS.", "Web pages come from web servers.", "SSIDs come from APs."]),
       AQ("Which protocol allows SAN block storage to run over a standard Ethernet network?", ["iSCSI", "SMB", "LDAP", "SIP"], 0,
          ["Correct. iSCSI carries SCSI commands over IP.", "SMB is file-level.", "LDAP is a directory protocol.", "SIP is for voice signalling."]),
       AQ("What is the main benefit of a wireless LAN controller?", ["Central management of many APs", "Faster internet from the ISP", "Block storage for servers", "Higher PoE wattage per port"], 0,
          ["Correct. It configures and coordinates many APs centrally.", "It can't change the ISP link speed.", "That's a SAN.", "PoE wattage comes from the switch."]),
       AQ("An AP that stores its own configuration and isn't managed by a controller is called:", ["Autonomous", "Lightweight", "Captive", "Mesh-only"], 0,
          ["Correct. Autonomous (standalone) APs are configured individually.", "Lightweight APs depend on a controller.", "Captive portals are a guest login method.", "Mesh describes AP interconnection, not management."]))],
    "Aim for 4 of 5.")
])

L4 = lesson(4, "CDN, VPN, QoS and TTL", [
  S("intro", "Introduction", "Four functions every tech should recognise", [
    P("Objective 1.2 ends with one application and three functions: a content delivery network, virtual private networks, quality of service and time to live. Each solves a different problem: distance, privacy, priority and loops."),
    C("real", "These four show up constantly in real tickets: slow video, remote access, choppy calls and traceroute output.", "")],
    ""),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Explain how a CDN improves performance", "Describe what a VPN provides", "Explain how QoS prioritises traffic", "Explain what TTL does and how traceroute uses it"),
    C("exam", "Each of these maps to a symptom: far-away users (CDN), untrusted networks (VPN), call quality (QoS), routing loops and hop counts (TTL).", "")],
    ""),
  S("concept", "Conceptual explanation", "Problem and solution pairs", [
    T(["Function", "Problem it solves", "How"],
      ["CDN", "Slow content for distant users; origin server overload", "Caches content on edge servers close to users"],
      ["VPN", "Private data crossing untrusted networks", "Encrypted tunnel between endpoints or sites"],
      ["QoS", "Voice and video suffer when links are busy", "Classifies and prioritises traffic; queues the rest"],
      ["TTL", "Packets looping forever", "Hop counter decremented by each router; dropped at zero"]),
    C("must", "QoS doesn't create bandwidth; it decides who goes first when bandwidth runs out.", "")],
    ""),
  S("technical", "Technical explanation", "TTL and traceroute; DNS TTL", [
    UL("Each router decrements the IP TTL by one. When it reaches zero, the router drops the packet and sends an ICMP 'time exceeded' message back.",
       "traceroute (tracert on Windows) sends probes with TTL 1, 2, 3 and so on; each 'time exceeded' reply reveals the next hop.",
       "DNS records also have a TTL, but it's different: it tells resolvers how long to cache an answer.",
       "QoS often uses DSCP markings in the IP header so devices along the path know which traffic is voice or video."),
    C("compare", "IP TTL limits hops; DNS TTL limits cache time. Same name, different meaning.", "Read the context of the question carefully.")],
    ""),
  S("example", "Real-world example", "A company with remote staff and VoIP", [
    DEMO(("Calls break up", "During afternoon backups, VoIP calls get choppy. QoS marks voice traffic and gives it priority over backup traffic."),
         ("Remote staff", "Home workers need access to internal apps. A client-to-site VPN encrypts their traffic across the internet."),
         ("Global customers", "Customers abroad find the product videos slow. The company serves videos through a CDN with edge caches near them."),
         ("Route problem", "A traceroute to a partner shows the same two routers repeating until timeouts. That's a routing loop; TTL expiry stops the packets looping forever.")),
    C("tip", "Choppy voice when the link is busy = QoS. Slow for distant users only = CDN.", "")],
    ""),
  S("check1", "Knowledge checkpoint", "Checkpoint: match the function", [
    CHK("c1", "Video calls become choppy only when large file transfers run on the same WAN link. What should the administrator implement?",
        ["A content delivery network", "Quality of service", "A site-to-site VPN", "A shorter DNS TTL"], 1,
        ["A CDN helps distant users fetch content, not call quality on your WAN.", "Correct. QoS prioritises real-time traffic when the link is congested.", "A VPN encrypts traffic; it doesn't prioritise it.", "DNS TTL controls caching of name lookups."],
        "Which function decides what goes first?",
        [("Why does traceroute show each router along a path?",
          ["It reads each router's MAC address table", "It sends probes with increasing TTL values", "It queries each router's DHCP server", "It downloads each router's configuration"], 1,
          ["Traceroute can't read remote MAC tables.", "Correct. Each router that drops a probe at TTL 0 replies with ICMP time exceeded.", "DHCP has nothing to do with path discovery.", "Traceroute doesn't access device configurations."])])],
    ""),
  S("misconceptions", "Common misconceptions", "Watch out for these", [
    UL("'QoS makes the link faster.' It only reorders traffic when there's contention.", "'A VPN makes you anonymous.' It encrypts traffic between endpoints; the VPN provider or company still sees it.",
       "'TTL is measured in seconds.' IP TTL is effectively a hop count."),
    C("mistake", "Don't mix up IP TTL and DNS TTL.", "")],
    ""),
  S("summary", "Lesson summary", "Key points", [
    UL("CDN: edge caches near users.", "VPN: encrypted tunnel over untrusted networks.", "QoS: prioritise sensitive traffic during congestion.",
       "TTL: hop limit that stops loops; traceroute uses it to map paths.")],
    "Module 2 complete."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("What does a CDN do to improve performance for distant users?", ["Caches content on servers closer to them", "Encrypts their traffic end to end", "Gives their traffic QoS priority", "Increases their TTL values"], 0,
          ["Correct. Edge caches reduce distance and load on the origin.", "Encryption is a VPN function.", "QoS is about priority on congested links.", "TTL doesn't affect content location."]),
       AQ("What happens when a packet's TTL reaches zero at a router?", ["It is dropped and an ICMP message is returned", "It is forwarded to the router's default gateway", "It is cached by the router for later delivery", "It is converted into a broadcast on the LAN"], 0,
          ["Correct. The router discards it and sends ICMP time exceeded.", "It isn't forwarded anywhere.", "Routers don't cache expired packets.", "TTL expiry never creates broadcasts."]),
       AQ("Which function protects data travelling between two offices over the internet?", ["Site-to-site VPN", "Content delivery network", "Quality of service", "Spanning tree"], 0,
          ["Correct. A site-to-site VPN encrypts traffic between the offices.", "A CDN caches content.", "QoS prioritises traffic.", "Spanning tree prevents switching loops."]),
       AQ("Which statement about QoS is TRUE?", ["It prioritises traffic when links are congested", "It doubles the available bandwidth", "It encrypts voice traffic automatically", "It only works on wireless networks"], 0,
          ["Correct. QoS manages priority, not capacity.", "QoS can't add bandwidth.", "QoS doesn't encrypt.", "QoS applies to wired and wireless networks."]),
       AQ("A DNS record's TTL controls:", ["How long resolvers cache the answer", "How many routers a query can cross", "How long a DHCP lease lasts", "How long a VPN tunnel stays up"], 0,
          ["Correct. DNS TTL is a cache lifetime.", "That's IP TTL.", "Lease time is a DHCP setting.", "VPN timers are separate."]))],
    "Aim for 4 of 5.")
])

LESSONS = [L1, L2, L3, L4]
