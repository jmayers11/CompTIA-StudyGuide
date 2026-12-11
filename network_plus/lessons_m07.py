from n10lib import *

SRC = ["CompTIA Network+ N10-009 exam objectives (1.3, 1.8)", "NIST SP 800-145 (cloud definition), NIST SP 800-207 (zero trust architecture)", "RFC 7348 (VXLAN), RFC 8200 (IPv6), RFC 6146 (NAT64)"]
M = "m07"

L1 = mk(M, 1, ["1.3"], "Cloud service and deployment models", SRC,
 head("Who manages what?", ["A company moves its email to a hosted service, its web app to a managed platform, and keeps a few virtual servers in a cloud provider's data centre. Each of those is a different cloud service model, with a different split of responsibility."],
      ("The service model tells you what you still have to patch and secure.", ""),
      ["Compare IaaS, PaaS and SaaS", "Compare public, private and hybrid clouds", "Explain scalability, elasticity and multitenancy"],
      ("Expect 'which model' questions based on what the customer manages.", "")) + [
  S("concept", "Conceptual explanation", "Service models", [
    T(["Model", "Provider manages", "Customer manages", "Example"], ["IaaS", "Hardware, virtualisation, network", "OS, apps, data", "Virtual machines in a cloud"],
      ["PaaS", "Also the OS and runtime", "Applications and data", "Managed app or database platform"], ["SaaS", "Everything up to the application", "Data and user access", "Hosted email or CRM"]),
    C("must", "The higher the model (IaaS to SaaS), the less the customer manages.", "")], ""),
  S("technical", "Technical explanation", "Deployment and characteristics", [
    UL("Public cloud: shared infrastructure run by a provider.", "Private cloud: dedicated to one organisation, on-site or hosted.", "Hybrid cloud: public and private connected and used together.",
       "Scalability: the ability to grow capacity (often planned).", "Elasticity: automatic growth and shrinking to match demand.", "Multitenancy: many customers share the same infrastructure, isolated from each other."),
    C("compare", "Scalability is the ability to grow; elasticity is growing and shrinking automatically with demand.", "")], ""),
  S("example", "Real-world example", "A retailer's peak season", [
    DEMO(("Normal week", "The web tier runs on 4 VMs in a public IaaS cloud."), ("Black Friday", "Auto-scaling adds VMs as load rises: elasticity."),
         ("After the sale", "Extra VMs are removed automatically, so the retailer stops paying for them."), ("Payroll", "Sensitive payroll stays in a private cloud; the combination is hybrid.")),
    C("tip", "'Automatically adds and removes resources' = elasticity.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A company uses a cloud provider's virtual machines and is responsible for patching the operating systems. Which service model is this?", ["IaaS", "PaaS", "SaaS", "Private SaaS"], 0,
        ["Correct. With IaaS the customer manages the OS.", "With PaaS the provider manages the OS.", "With SaaS the provider manages nearly everything.", "Not a standard model name."], "Who patches the OS?",
        [("Which characteristic describes resources growing and shrinking automatically with demand?", ["Elasticity", "Multitenancy", "Private cloud", "Data locality"], 0,
          ["Correct.", "Multitenancy is shared infrastructure.", "A deployment model.", "Where data is stored."])])], ""),
 ] + tail(["'SaaS means no security responsibility.' Customers still manage data and user access.", "'Private cloud must be on-site.' It can be hosted by a provider but dedicated to one customer.", "'Scalability and elasticity are the same.' Elasticity is automatic and two-way."],
          ("Hybrid means public and private used together, not just two public providers.", ""), ["IaaS, PaaS, SaaS: increasing provider responsibility.", "Public, private, hybrid deployments.", "Elasticity is automatic scaling up and down; multitenancy is shared infrastructure."],
          [("Hosted email that users access through a browser is an example of:", ["SaaS", "IaaS", "PaaS", "On-premises"], 0, ["Correct.", "IaaS gives VMs.", "PaaS gives a platform to build on.", "It's hosted."]),
           ("Which model lets developers deploy code without managing the operating system?", ["PaaS", "IaaS", "Bare metal", "Colocation"], 0, ["Correct.", "IaaS needs OS management.", "You manage everything.", "You manage your own hardware."]),
           ("Which deployment model combines on-premises private cloud and public cloud?", ["Hybrid", "Community", "Public", "Multitenant"], 0, ["Correct.", "Shared by a group of organisations.", "Only provider infrastructure.", "A characteristic, not a model."]),
           ("Many customers sharing the same physical servers, isolated logically, is called:", ["Multitenancy", "Elasticity", "Data locality", "Bare metal"], 0, ["Correct.", "Automatic scaling.", "Where data lives.", "Dedicated hardware."]),
           ("Which statement about SaaS is TRUE?", ["The customer still manages its data and access", "The customer must patch the server OS", "The customer must build the application", "The customer owns the physical servers"], 0,
            ["Correct.", "Provider patches.", "Provider supplies the app.", "Provider owns them."])]))

L2 = mk(M, 2, ["1.3"], "VPCs, security groups and cloud gateways", SRC,
 head("A network inside the cloud", ["When you build in a public cloud you get a virtual private cloud: your own isolated network with subnets, route tables and gateways. Getting traffic in and out safely depends on a few building blocks."],
      ("Cloud networking uses the same ideas as on-site networking, delivered as software.", ""),
      ["Describe a VPC and its subnets", "Compare internet gateways and NAT gateways", "Explain network security groups and network security lists", "Compare VPN and dedicated connections to the cloud", "Explain NFV"],
      ("Classic question: private subnet servers need updates from the internet but must not accept inbound connections. Answer: NAT gateway.", "")) + [
  S("concept", "Conceptual explanation", "Gateways and filters", [
    T(["Component", "Job"], ["VPC", "Your isolated virtual network in the provider's cloud"], ["Internet gateway", "Lets public subnets send and receive internet traffic"],
      ["NAT gateway", "Lets private subnets start outbound connections without being reachable from the internet"], ["Network security group", "Firewall rules applied to instances or interfaces"],
      ["Network security list", "Firewall rules applied at the subnet level (behaviour varies by provider)"]),
    C("must", "Public subnet: route to an internet gateway. Private subnet: route outbound through a NAT gateway.", "")], ""),
  S("technical", "Technical explanation", "Connecting to the cloud and NFV", [
    UL("Site-to-site VPN: encrypted tunnel over the internet; quick and cheap to set up.", "Direct Connect (or similar dedicated connections): a private circuit to the provider with more consistent performance.",
       "Network functions virtualisation (NFV) runs network functions such as firewalls, routers and load balancers as software instead of dedicated boxes."),
    C("compare", "VPN: over the internet, encrypted, variable performance. Dedicated connection: private, predictable, costs more and takes longer to provision.", "")], ""),
  S("example", "Real-world example", "A three-tier app in a VPC", [
    DEMO(("Web tier", "Public subnet with a route to the internet gateway; security group allows 443 from anywhere."), ("App and DB tiers", "Private subnets; security groups allow only the tier above."),
         ("Updates", "Private servers download patches through a NAT gateway."), ("Head office", "A site-to-site VPN links the office to the VPC; a dedicated connection is planned for later.")),
    C("tip", "If servers must never be reachable from the internet but still need outbound access, choose a NAT gateway.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Database servers in a private cloud subnet need to download patches but must not accept connections from the internet. What should be added?", ["A NAT gateway", "An internet gateway route", "A public IP on each server", "A CDN distribution"], 0,
        ["Correct.", "That makes the subnet public.", "That exposes the servers.", "A CDN serves content."], "Outbound only...",
        [("A company needs a private, consistent-performance link from its data centre to a cloud provider. Which option fits BEST?", ["A dedicated connection such as Direct Connect", "A site-to-site VPN over the internet", "A client-to-site VPN on each laptop", "A public internet gateway only"], 0,
          ["Correct.", "Internet performance varies.", "That's for individual users.", "That's not private."])])], ""),
 ] + tail(["'A NAT gateway lets the internet reach private servers.' It only allows outbound-initiated traffic.", "'Security groups and security lists are identical.' One is attached to instances or interfaces, the other to subnets.", "'NFV needs special hardware.' It runs network functions as software."],
          ("Internet gateway = two-way for public subnets; NAT gateway = outbound only for private subnets.", ""), ["VPC: your isolated cloud network.", "Internet gateway for public subnets, NAT gateway for private outbound.", "Security groups (instances) and security lists (subnets) filter traffic.", "VPN vs. dedicated connection; NFV."],
          [("Which component gives a public subnet two-way internet access?", ["Internet gateway", "NAT gateway", "VPC peering", "Security list"], 0, ["Correct.", "Outbound only.", "Connects VPCs.", "Filters traffic."]),
           ("What does NFV replace?", ["Dedicated network appliances with software", "IPv4 addressing with IPv6 addressing", "Fiber links with cheaper copper links", "DNS servers with local hosts files"], 0, ["Correct.", "Unrelated.", "Unrelated.", "Unrelated."]),
           ("Where is a network security group applied?", ["To instances or their network interfaces", "Only to the VPC's internet gateway", "Only to on-premises access switches", "To the DNS records in a hosted zone"], 0, ["Correct.", "No.", "It's a cloud control.", "No."]),
           ("Which connection to the cloud travels encrypted over the public internet?", ["Site-to-site VPN", "Dedicated private circuit", "Direct cross-connect", "Leased line"], 0, ["Correct.", "Private.", "Private.", "Private."]),
           ("What is a VPC?", ["An isolated virtual network in a public cloud", "A type of multi-fiber optical connector", "A dynamic routing protocol for WAN links", "A wireless security standard for guests"], 0, ["Correct.", "No.", "No.", "No."])]))

L3 = mk(M, 3, ["1.8"], "SDN and SD-WAN", SRC,
 head("Networks you program", ["Traditionally every router and switch was configured box by box. Software-defined networking moves the decision-making to a central controller, and SD-WAN applies the same idea to branch connections."],
      ("SD-WAN is now the usual way to connect branch offices over several internet links.", ""),
      ["Explain the control and data planes", "Describe SDN and its controller", "List SD-WAN features: application aware, zero-touch provisioning, transport agnostic, central policy"],
      ("The four SD-WAN features are listed in the objective; learn each one.", "")) + [
  S("concept", "Conceptual explanation", "Planes", [
    T(["Plane", "Job"], ["Control plane", "Decides where traffic should go (routing decisions, policies)"], ["Data plane", "Actually forwards the traffic"], ["Management plane", "How admins configure and monitor devices"]),
    C("must", "SDN separates the control plane (central controller) from the data plane (the switches).", "")], ""),
  S("technical", "Technical explanation", "SD-WAN features", [
    T(["Feature", "Meaning"], ["Application aware", "Recognises applications and steers each over the best link"], ["Zero-touch provisioning", "New branch devices configure themselves from the controller when plugged in"],
      ["Transport agnostic", "Uses any mix of links: broadband, MPLS, cellular"], ["Central policy management", "One policy defined centrally, pushed to every site"]),
    C("tip", "New branch, no IT staff on site, device configures itself = zero-touch provisioning.", "")], ""),
  S("example", "Real-world example", "Fifty branches", [
    DEMO(("Before", "Each branch has an MPLS circuit; changes need an engineer per site."), ("SD-WAN", "Each branch gets broadband plus 5G, managed by one controller."),
         ("Policy", "Video calls use the lowest-latency link; backups use the cheapest."), ("New site", "An SD-WAN box is shipped, plugged in, and pulls its config automatically.")),
    C("compare", "Traditional WAN: per-device config, mostly one transport. SD-WAN: central policy, many transports.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A branch router is shipped to a store with no IT staff; when plugged in, it downloads its configuration from a central controller. Which SD-WAN feature is this?", ["Zero-touch provisioning", "Transport agnostic", "Application aware", "Spanning tree"], 0,
        ["Correct.", "That's about mixing link types.", "That's about steering by application.", "That's a switching protocol."], "No touch needed on site.",
        [("Which plane makes forwarding decisions centrally in SDN?", ["Control plane", "Data plane", "Physical plane", "Session plane"], 0, ["Correct.", "Forwards traffic.", "Not an SDN plane.", "Not an SDN plane."])])], ""),
 ] + tail(["'SDN removes switches.' Switches still forward traffic; the controller tells them how.", "'SD-WAN requires MPLS.' It's transport agnostic.", "'Central control means a single point of failure is unavoidable.' Controllers are usually clustered."],
          ("Data plane forwards; control plane decides.", ""), ["SDN separates control and data planes.", "SD-WAN: application aware, zero-touch provisioning, transport agnostic, central policy."],
          [("Which SD-WAN feature allows using broadband, MPLS and cellular together?", ["Transport agnostic", "Zero-touch provisioning", "Port security", "Link aggregation"], 0, ["Correct.", "Self-configuration.", "Switch feature.", "Bonding ports."]),
           ("Which plane actually moves packets?", ["Data plane", "Control plane", "Management plane", "Policy plane"], 0, ["Correct.", "Decides.", "Admin access.", "Not standard."]),
           ("SD-WAN sending video over the lowest-latency link is an example of:", ["Application awareness", "Zero-touch provisioning", "Multitenancy", "VLAN tagging"], 0, ["Correct.", "Config at install.", "Cloud concept.", "Switching."]),
           ("What is a main benefit of central policy management in SD-WAN?", ["One policy is applied consistently to every site", "Each branch can ignore head-office rules", "It removes the need for any WAN links", "It replaces IP addressing with MAC addressing"], 0,
            ["Correct.", "The opposite.", "Links are still needed.", "Nonsense."]),
           ("In SDN, what tells switches how to forward traffic?", ["A central controller", "Each switch's own spanning tree", "The DHCP server", "The DNS resolver"], 0, ["Correct.", "STP prevents loops only.", "DHCP gives addresses.", "DNS resolves names."])]))

L4 = mk(M, 4, ["1.8"], "VXLAN, zero trust and SASE", SRC,
 head("Stretching networks and trusting nothing", ["Data centres need to stretch layer 2 networks across sites, and security teams no longer trust a device just because it's on the internal network. VXLAN, zero trust and SASE address both."],
      ("These are modern design concepts; the exam asks what each one is for.", ""),
      ["Explain VXLAN and data centre interconnect", "Describe zero trust principles", "Compare SASE and SSE"],
      ("Key phrases: VXLAN = layer 2 over layer 3; zero trust = never trust, always verify; SASE = networking + security as a cloud service.", "")) + [
  S("concept", "Conceptual explanation", "VXLAN", [
    UL("VXLAN wraps layer 2 Ethernet frames inside UDP packets (port 4789) so they can cross a layer 3 network.", "A 24-bit VXLAN network identifier allows about 16 million segments, far more than the 4,094 usable VLANs.",
       "Data centre interconnect (DCI): VXLAN can stretch a layer 2 segment between data centres, for example to move VMs without changing their IPs."),
    C("must", "VXLAN = layer 2 encapsulation over a layer 3 network.", "")], ""),
  S("technical", "Technical explanation", "Zero trust, SASE and SSE", [
    T(["Concept", "Core idea"], ["Zero trust architecture", "Never trust by location; verify every request with policy-based authentication, authorization and least privilege"],
      ["SASE", "Secure access service edge: SD-WAN plus cloud security services (such as secure web gateway, CASB, ZTNA, firewall as a service) delivered together"], ["SSE", "Security service edge: the security services of SASE without the SD-WAN part"]),
    C("compare", "SASE = network + security; SSE = security only.", "")], ""),
  S("example", "Real-world example", "Remote staff and two data centres", [
    DEMO(("VMs", "A VM moves between data centres and keeps its IP because VXLAN stretches its segment."), ("Remote users", "Staff connect through a SASE provider: identity, device health and policy are checked for every app."),
         ("Least privilege", "A finance user reaches only the finance app, not the whole network."), ("Result", "No flat 'trusted inside' network remains.")), C("tip", "'Verify every access request regardless of location' = zero trust.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which technology carries layer 2 frames across a routed layer 3 network to connect two data centres?", ["VXLAN", "802.1X", "HSRP", "SNMPv3"], 0,
        ["Correct.", "Port access control.", "Gateway redundancy.", "Monitoring."], "Layer 2 over layer 3.",
        [("Which approach checks identity and device posture for every request instead of trusting the internal network?", ["Zero trust", "Hub and spoke", "Collapsed core", "Port mirroring"], 0,
          ["Correct.", "A topology.", "A design.", "Monitoring."])])], ""),
 ] + tail(["'Zero trust is one product.' It's an architecture and set of principles.", "'VXLAN replaces IP routing.' It runs over IP routing.", "'SASE and SSE are the same.' SSE excludes SD-WAN."],
          ("VXLAN uses UDP 4789 and a 24-bit identifier.", ""), ["VXLAN: layer 2 over layer 3; DCI.", "Zero trust: policy-based authentication, authorization, least privilege.", "SASE = SD-WAN + security services; SSE = security services only."],
          [("Roughly how many segments does VXLAN's 24-bit identifier allow?", ["About 16 million", "4,094", "65,535", "About 1 million"], 0, ["Correct.", "That's VLANs.", "Not the VNI size.", "Too low."]),
           ("Which principle is central to zero trust?", ["Least privilege access", "Trusting internal IP ranges", "Flat network design", "Shared admin accounts"], 0, ["Correct.", "Opposite.", "Opposite.", "Opposite."]),
           ("What does SASE combine?", ["SD-WAN and cloud security services", "VLANs and the spanning tree protocol", "DNS and DHCP for branch offices", "NAS and SAN storage in the cloud"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Which is SSE MOST like?", ["SASE without the SD-WAN component", "SD-WAN without security services", "A VXLAN overlay", "A spine-and-leaf fabric"], 0, ["Correct.", "Reversed.", "Unrelated.", "Unrelated."]),
           ("Which transport does VXLAN use?", ["UDP", "TCP", "ICMP", "GRE only"], 0, ["Correct. UDP 4789.", "Not TCP.", "Not ICMP.", "Not GRE."])]))

L5 = mk(M, 5, ["1.8"], "Infrastructure as code and source control", SRC,
 head("Configuring networks like software", ["Instead of logging into 200 switches to change a setting, network teams now write the desired configuration as code, store it in a repository and let automation apply it."],
      ("Infrastructure as code (IaC) makes changes repeatable and reviewable.", ""),
      ["Explain IaC and automation (playbooks, templates, reusable tasks)", "Describe configuration drift and compliance checking", "Explain dynamic inventories and automated upgrades", "Describe version control concepts: central repository, branching, conflicts"],
      ("Expect questions on what drift is and why version control helps.", "")) + [
  S("concept", "Conceptual explanation", "Automation building blocks", [
    T(["Term", "Meaning"], ["Playbook / template", "Reusable description of tasks or configuration"], ["Configuration drift", "Devices changing away from the approved configuration over time"],
      ["Compliance check", "Automatically comparing devices against the approved state"], ["Dynamic inventory", "Device list built automatically from a source of truth or cloud API"], ["Automated upgrades", "Firmware or software rolled out by automation in controlled batches"]),
    C("must", "Drift happens when people make manual changes outside the automated process.", "")], ""),
  S("technical", "Technical explanation", "Source control", [
    UL("Version control (such as Git) records every change, who made it and why.", "A central repository holds the approved code.", "Branching lets someone work on a change without affecting the main version.",
       "Conflict identification flags when two people change the same lines, so they're resolved before merging."),
    C("tip", "Need to roll back a bad network change quickly? Version control keeps the previous known-good version.", "")], ""),
  S("example", "Real-world example", "A VLAN change on 120 switches", [
    DEMO(("Branch", "An engineer creates a branch and edits the template to add VLAN 40."), ("Review", "A colleague reviews the change; a conflict with another pending edit is caught and resolved."),
         ("Apply", "Automation pushes the change to all switches from the dynamic inventory."), ("Drift", "A weekly compliance run finds two switches someone changed by hand and resets them.")),
    C("compare", "Manual: slow, inconsistent, hard to audit. IaC: repeatable, reviewed, auditable.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A weekly report shows several routers no longer match the approved configuration because of manual edits. What is this called?", ["Configuration drift", "Route summarisation", "Split horizon", "Jitter"], 0,
        ["Correct.", "Routing concept.", "Routing loop prevention.", "Latency variation."], "They drifted from the baseline.",
        [("Which version control feature lets an engineer work on a change without affecting the main configuration?", ["Branching", "Port mirroring", "Link aggregation", "Multicast"], 0, ["Correct.", "Monitoring.", "Bonding.", "Traffic type."])])], ""),
 ] + tail(["'Automation removes the need for change control.' Changes still need review and approval.", "'Drift only happens by mistake.' It also happens through emergency manual fixes.", "'Version control is only for developers.' Network configs benefit too."],
          ("A dynamic inventory is built automatically; a static one is a hand-maintained list.", ""), ["IaC: playbooks and templates applied by automation.", "Drift and compliance checks.", "Version control: repository, branching, conflicts, rollback."],
          [("What is the main benefit of storing network configurations in version control?", ["Every change is tracked and can be rolled back", "Devices no longer need passwords", "Routing protocols become unnecessary", "Cabling faults are detected automatically"], 0, ["Correct.", "No.", "No.", "No."]),
           ("What does a dynamic inventory do?", ["Builds the device list automatically from a source", "Changes VLAN IDs on a schedule each night", "Replaces DHCP for all network devices", "Encrypts saved configuration files at rest"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Which describes a playbook?", ["A reusable set of automation tasks", "A list of IP address conflicts", "A wireless heat map", "A log of failed logins"], 0, ["Correct.", "No.", "No.", "No."]),
           ("What does conflict identification in source control catch?", ["Two edits to the same lines before merging", "Two devices with the same IP address", "Two VLANs with the same name", "Two APs on the same channel"], 0, ["Correct.", "That's an IP conflict.", "Not source control.", "Not source control."]),
           ("How does automation help with upgrades?", ["Rolls firmware out consistently in controlled batches", "Removes the need to test upgrades before rollout", "Makes every device reboot at the same moment", "Stops vendors from releasing new firmware patches"], 0, ["Correct.", "Testing still matters.", "Bad idea.", "No."])]))

L6 = mk(M, 6, ["1.8"], "IPv6 and transition methods", SRC,
 head("Beyond 4.3 billion addresses", ["IPv4 has about 4.3 billion addresses and they ran out years ago. NAT stretched them, but IPv6's 128-bit addresses solve the shortage properly. Most networks now run both."],
      ("You don't need to be an IPv6 expert for Network+, but you must read addresses and know the transition methods.", ""),
      ["Read and shorten IPv6 addresses", "Recognise key IPv6 address types", "Explain dual stack, tunnelling and NAT64"],
      ("Expect address-shortening questions and 'which transition method' scenarios.", "")) + [
  S("concept", "Conceptual explanation", "Reading IPv6", [
    UL("128 bits, written as eight groups of four hex digits: 2001:0db8:0000:0000:0000:ff00:0042:8329.", "Drop leading zeros in each group: 2001:db8:0:0:0:ff00:42:8329.",
       "Replace one run of all-zero groups with :: (only once): 2001:db8::ff00:42:8329.", "IPv6 has no broadcast; it uses multicast instead."),
    C("must", ":: can appear only once in an address.", "Using it twice would make the address ambiguous.")], ""),
  S("technical", "Technical explanation", "Address types and transition", [
    T(["Type", "Prefix", "Use"], ["Global unicast", "2000::/3", "Internet-routable"], ["Link-local", "fe80::/10", "Same link only; every interface has one"], ["Unique local", "fc00::/7", "Private use, like RFC 1918"], ["Loopback", "::1", "The host itself"]),
    T(["Method", "How it works"], ["Dual stack", "Devices run IPv4 and IPv6 at the same time"], ["Tunnelling", "IPv6 packets carried inside IPv4 across IPv4-only networks"], ["NAT64", "Translates between IPv6-only clients and IPv4 servers"]),
    C("tip", "IPv6-only clients must reach an IPv4-only service: NAT64 (usually with DNS64).", "")], ""),
  S("example", "Real-world example", "A mixed network", [
    DEMO(("Campus", "All hosts run dual stack and prefer IPv6 where available."), ("Old WAN", "An IPv4-only WAN carries IPv6 between sites in a tunnel."),
         ("Mobile app", "An IPv6-only mobile network reaches an old IPv4 API via NAT64."), ("Address", "fe80:: addresses appear on every interface; they're link-local and not routed.")), C("compare", "Dual stack runs both; tunnelling hides one inside the other; NAT64 translates.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "What is the correct short form of 2001:0db8:0000:0000:0000:0000:0000:0001?", ["2001:db8::1", "2001:db8:0:1", "2001::db8::1", "2001:db8::0001::"], 0,
        ["Correct.", "Drops too many groups without ::.", ":: can be used only once.", ":: used twice."], "Drop leading zeros, then collapse one zero run.",
        [("Which IPv6 address type always begins with fe80?", ["Link-local", "Global unicast", "Unique local", "Multicast"], 0, ["Correct.", "Starts with 2 or 3.", "Starts with fc or fd.", "Starts with ff."])])], ""),
 ] + tail(["'IPv6 uses broadcast like IPv4.' It uses multicast.", "':: can replace several separate zero runs.' Only one.", "'Dual stack means translating between versions.' It runs both side by side."],
          ("Link-local fe80:: addresses are not routed.", ""), ["IPv6 is 128 bits in hex; shorten with leading-zero removal and one ::.", "Global 2000::/3, link-local fe80::/10, unique local fc00::/7, loopback ::1.", "Dual stack, tunnelling, NAT64."],
          [("How many bits are in an IPv6 address?", ["128", "64", "32", "256"], 0, ["Correct.", "Half.", "IPv4.", "Too many."]),
           ("Which transition method runs IPv4 and IPv6 at the same time on a host?", ["Dual stack", "NAT64", "Tunnelling", "APIPA"], 0, ["Correct.", "Translates.", "Encapsulates.", "IPv4 link-local."]),
           ("What is the IPv6 loopback address?", ["::1", "fe80::1", "127.0.0.1", "ff02::1"], 0, ["Correct.", "Link-local.", "IPv4.", "All-nodes multicast."]),
           ("Which IPv6 range is for private use, similar to RFC 1918?", ["fc00::/7", "2000::/3", "fe80::/10", "ff00::/8"], 0, ["Correct.", "Global.", "Link-local.", "Multicast."]),
           ("IPv6-only clients need to reach an IPv4-only server. Which method fits?", ["NAT64", "Dual stack on the clients only", "VLAN hopping", "Spanning tree"], 0, ["Correct.", "The clients are IPv6-only.", "An attack.", "Switching."])], "Module 7 complete."))

LESSONS = [L1, L2, L3, L4, L5, L6]
