"""Fuller explanations for wrong options that previously said only 'No.' or 'Unrelated.'.
Key: question text + '||' + option text. Applied by patch.py; unused keys fail the build."""

R = {}
def r(q, pairs):
    for opt, why in pairs: R[q + "||" + opt] = why

# Module 6
r("What does CIDR replace?", [("The TCP three-way handshake", "That's how TCP opens a connection; CIDR is about address prefixes.")])
r("Why allocate the largest subnets first in VLSM?", [("Because smaller subnets need NAT", "Subnet size has nothing to do with NAT; ordering is about alignment.")])

# Module 7
r("What does NFV replace?", [("IPv4 addressing with IPv6 addressing", "That's an addressing migration; NFV virtualises appliance functions."),
    ("Fiber links with cheaper copper links", "NFV changes where functions run, not the physical media."), ("DNS servers with local hosts files", "Hosts files are a client override; NFV runs firewalls, routers and similar as software.")])
r("Where is a network security group applied?", [("Only to the VPC's internet gateway", "NSGs attach to instances, interfaces or subnets, not only the gateway."),
    ("To the DNS records in a hosted zone", "DNS records aren't filtered; NSGs filter traffic to compute resources.")])
r("What is a VPC?", [("A type of multi-fiber optical connector", "That's MPO; a VPC is a virtual network."), ("A dynamic routing protocol for WAN links", "That would be BGP or OSPF; a VPC is a private cloud network."),
    ("A wireless security standard for guests", "That would be WPA2/WPA3; a VPC is a cloud network construct.")])
r("What does SASE combine?", [("VLANs and the spanning tree protocol", "Those are LAN switching features, not cloud-delivered security."),
    ("DNS and DHCP for branch offices", "Those are addressing services; SASE merges networking (SD-WAN) and security."), ("NAS and SAN storage in the cloud", "Storage isn't part of SASE.")])
r("Which is SSE MOST like?", [("A VXLAN overlay", "VXLAN extends Layer 2 over Layer 3; SSE is cloud-delivered security."), ("A spine-and-leaf fabric", "That's a data-centre topology, not a security service.")])
r("What is the main benefit of storing network configurations in version control?", [("Devices no longer need passwords", "Version control tracks changes; device authentication is still required."),
    ("Routing protocols become unnecessary", "Configs still define routing; version control just tracks them."), ("Cabling faults are detected automatically", "Physical faults need testers and monitoring, not source control.")])
r("What does a dynamic inventory do?", [("Changes VLAN IDs on a schedule each night", "Inventories list devices; they don't change VLANs."),
    ("Replaces DHCP for all network devices", "Addressing is still needed; the inventory just lists what to manage."), ("Encrypts saved configuration files at rest", "That's a secrets or storage control, not an inventory.")])
r("Which describes a playbook?", [("A list of IP address conflicts", "That's a report; a playbook defines tasks to run."), ("A wireless heat map", "That's a survey output, not automation."), ("A log of failed logins", "That's an audit log, not a set of tasks.")])
r("How does automation help with upgrades?", [("Stops vendors from releasing new firmware patches", "Automation controls how you deploy updates, not what vendors release.")])

# Module 8
r("What is a floating static route?", [("A static route that is copied between neighbouring routers", "Static routes aren't shared; that describes dynamic routing."),
    ("A static route configured without any next hop", "A route needs a next hop or exit interface; 'floating' refers to its higher AD.")])
r("Which metric does OSPF use?", [("Packet loss", "OSPF cost is derived from interface bandwidth, not loss.")])
r("What does convergence mean in routing?", [("Two VLANs are merged into one", "That's a Layer 2 design change, not a routing state."), ("Two ISPs share one IP range", "That's an addressing arrangement, not convergence."),
    ("A switch learns all MAC addresses", "That's MAC learning at Layer 2; convergence is routers agreeing on routes.")])
r("Why would an admin set a static route's AD to 250?", [("To hide it from the routing table", "It's hidden only while a better route exists; the purpose is backup."), ("To enable NAT on the link", "AD affects route preference, not NAT.")])
r("What does PAT use to keep sessions apart?", [("MAC addresses", "MACs are local to each link and are rewritten at every hop."), ("VLAN IDs", "VLAN tags don't cross the router to the internet."), ("TTL values", "TTL limits hop count; it doesn't identify sessions.")])
r("Why is NAT widely used with IPv4?", [("To speed up routing lookups", "NAT adds processing; it doesn't speed routing."), ("To replace DNS servers", "NAT translates addresses; DNS translates names."), ("To encrypt internet traffic", "NAT doesn't encrypt; use TLS or a VPN.")])
r("Public 203.0.113.5:8443 forwarded to 10.0.0.20:443 is an example of:", [("Dynamic NAT", "Dynamic NAT maps from a pool for outbound traffic; this is a fixed inbound port mapping."),
    ("Route summarisation", "Summarisation combines prefixes; no ports are involved."), ("VLAN tagging", "Tagging is 802.1Q at Layer 2, not port translation.")])
r("Which statement is TRUE?", [("NAT encrypts the traffic it passes between sites", "NAT changes addresses only; traffic stays readable."),
    ("NAT is required for every IPv6 host on a LAN", "IPv6 has enough addresses that NAT is normally unnecessary."), ("NAT replaces the need for routing on the edge", "The edge router still routes; NAT is an extra function.")])
r("What do hosts use as their default gateway in an FHRP design?", [("The switch management IP", "That's for managing the switch, not forwarding user traffic."), ("The DNS server address", "DNS resolves names; it isn't a gateway.")])
r("What is router-on-a-stick?", [("A router that runs without any routing table", "Every router needs a routing table."), ("A wireless bridge mounted on an outdoor pole", "The name refers to a single trunk link, not a physical pole."),
    ("A router that runs only static NAT rules", "NAT isn't involved; it's inter-VLAN routing over one trunk.")])
r("Why do FHRPs improve availability?", [("They double the speed of each uplink", "FHRP provides gateway redundancy, not more bandwidth."), ("They encrypt traffic sent to the gateway", "FHRP has no encryption role.")])

# Module 9
r("Why change the native VLAN away from VLAN 1?", [("To enable jumbo frames", "MTU is a separate setting."), ("To turn off spanning tree", "STP still runs; the change reduces VLAN-hopping risk.")])
r("What does a switch virtual interface provide?", [("A second power supply for the switch", "That's hardware redundancy, not an interface."), ("A fiber transceiver slot", "That's a physical SFP port; an SVI is virtual."),
    ("A wireless SSID broadcast", "SSIDs come from APs; an SVI is a Layer 3 VLAN interface.")])
r("A voice VLAN mainly allows:", [("Desk PCs to bypass the perimeter firewall", "Voice VLANs separate phones; they don't bypass security."), ("Trunk links to carry frames with no tags", "That's the native VLAN; the voice VLAN is tagged.")])
r("What problem does STP prevent?", [("Expired TLS certificates on web servers", "That's PKI management; STP works at Layer 2.")])
r("What does PortFast do?", [("Doubles the speed of a trunk", "PortFast skips listening/learning; it doesn't change speed."), ("Blocks all BPDUs on trunks", "That would be BPDU filter; PortFast is for edge ports."),
    ("Assigns ports to the root bridge", "Root selection is by bridge ID, not PortFast.")])
r("What is a benefit of link aggregation?", [("Automatic IP addressing for every client", "That's DHCP."), ("Encryption of all traffic between switches", "LACP bundles links; it doesn't encrypt."),
    ("Longer copper cable runs beyond 100 m", "Each member link still has the 100 m limit.")])
r("Jumbo frames are MOST often used for:", [("Telephone lines", "Voice uses small packets; jumbo frames suit large storage transfers.")])
r("How does STP treat a working LACP bundle?", [("As many separate looped links", "That's why aggregation helps: STP sees one link."), ("It disables the bundle", "A correctly configured bundle stays active."),
    ("It makes one member the root bridge", "Root bridge is a switch, not a link.")])

# Module 10
r("Which band is MOST affected by microwave ovens?", [("6 GHz", "Microwaves emit around 2.45 GHz, far from 6 GHz."), ("60 GHz", "60 GHz is short-range and far from the microwave frequency.")])
r("What happens to the number of non-overlapping channels as channel width increases?", [("It stays the same", "Wider channels use more spectrum each, so fewer fit."), ("It doubles every time", "The opposite: wider channels mean fewer of them.")])
r("Who decides which Wi-Fi channels may be used in a country?", [("The ISP", "ISPs provide internet service; they don't regulate radio spectrum."), ("The client's OS vendor", "The OS follows the regulatory domain; it doesn't set it.")])
r("A long warehouse aisle needs coverage along its length only. Which antenna fits BEST?", [("No antenna", "Every radio needs an antenna; the choice is its pattern.")])
r("What is the main purpose of client isolation on a guest network?", [("Speed up guest internet access", "Isolation blocks peer traffic; it doesn't add speed."), ("Encrypt guest DNS queries", "That would be DoT/DoH, not isolation."),
    ("Assign guests static IPs", "Guests normally use DHCP; isolation is about peer-to-peer traffic.")])
r("Which control keeps guests out of internal servers?", [("A higher transmit power on the guest APs", "Power changes coverage, not access rights."), ("Band steering of guests onto 5 GHz only", "Band choice doesn't restrict where traffic can go.")])
r("A captive portal is BEST described as:", [("A type of directional antenna", "Antennas shape RF; a portal is a web page."), ("An 802.1Q trunking method", "Trunking tags VLANs; a portal gates access."), ("A wireless encryption cipher", "Portals don't encrypt the air link.")])
r("Why map a guest SSID to its own VLAN?", [("To increase Wi-Fi range", "VLANs are logical; range depends on RF."), ("To enable WPA3 automatically", "Security mode is set on the SSID, not by the VLAN.")])

# Module 11
r("What usually connects IDFs back to the MDF?", [("Bluetooth links", "Bluetooth is short-range personal networking, not building backbone cabling.")])
r("In hot aisle/cold aisle design, where should equipment intakes face?", [("Any direction", "Mixed directions recirculate hot exhaust into intakes.")])
r("Why should network racks be lockable?", [("To improve the cooling airflow", "Locks control access; airflow depends on layout and blanking panels."),
    ("To increase PoE power budgets", "PoE budget comes from the switch's power supplies."), ("To reduce electromagnetic interference", "EMI is reduced by cable routing and shielding, not locks.")])
r("What happens to UPS runtime as more equipment is added?", [("It increases", "More load drains the batteries faster."), ("It stays the same", "Runtime depends on load; more load means less time."), ("It doubles", "Adding load shortens runtime.")])
r("Which device protects against short outages?", [("Patch panel", "A patch panel terminates cables; it has no power role."), ("Media converter", "It changes media types (copper to fiber), not power."),
    ("Wireless controller", "It manages APs; it doesn't supply backup power.")])
r("Why leave headroom when planning circuit load?", [("To make PoE deliver power to devices faster", "PoE delivery isn't sped up by circuit headroom."),
    ("To lower network latency across the switch", "Electrical load doesn't change forwarding latency."), ("To reduce attenuation on long copper runs", "Attenuation depends on the cable, not the power circuit.")])
r("A rack's PDU is rated for 208 V. What must be true?", [("Voltage only matters for fiber", "All powered equipment must match the supply voltage.")])
r("Which risk increases when humidity is very low?", [("Water leaks", "Leaks come from plumbing or HVAC, not dry air; low humidity raises static risk.")])
r("What is the main risk of high humidity in an equipment room?", [("Faster CPU speeds", "Humidity doesn't change CPU speed; it causes condensation."), ("Shorter cable runs", "Cable length limits aren't affected by humidity.")])
r("Why monitor temperature in network closets?", [("To improve Wi-Fi signal strength on the floor", "Temperature monitoring protects equipment; it doesn't change RF."),
    ("To shorten DHCP lease times for the closet", "Lease times are a DHCP setting, unrelated to temperature."), ("To make spanning tree converge more quickly", "STP timing isn't affected by room temperature.")])
r("What may happen to a switch that gets too hot?", [("It routes packets faster to save time", "Heat degrades hardware; it never improves performance."),
    ("It assigns new VLANs to its ports", "VLANs only change by configuration."), ("It turns on jumbo frames automatically", "MTU only changes by configuration.")])

# Module 12
r("What does IPAM stand for?", [("Internet protocol access monitor", "Not the expansion; IPAM manages address space."), ("Integrated port aggregation method", "Port aggregation is LACP, not IPAM."),
    ("Internal patch and maintenance", "Not the expansion; IPAM tracks subnets and addresses.")])
r("Which record helps avoid running unsupported hardware?", [("Wireless heat map of the building", "Heat maps show coverage, not support status."),
    ("Logical diagram of VLANs and routing", "Diagrams show design, not warranty or support dates."), ("Syslog archive from the last month", "Logs show events, not life-cycle dates.")])
r("What does an SLA typically include?", [("VLAN assignments for users", "That's internal design documentation."), ("Rack unit positions", "That's a rack diagram."), ("Wi-Fi channel plans", "That's wireless design documentation.")])
r("Why track software licensing?", [("To speed up routing between sites", "Licensing is about compliance and cost, not performance."),
    ("To reduce faults on copper cabling", "Cabling faults are physical; licensing doesn't affect them."), ("To enable PoE on the access switches", "PoE is a hardware feature; tracking licences doesn't turn it on.")])
r("Before assigning a static IP to a new server, what should a tech check?", [("The provider's SLA uptime target", "The SLA covers service levels, not which addresses are free.")])
r("A router has passed its vendor's end-of-support date. What is the MAIN risk?", [("Its IP address will change", "Support status doesn't change configuration; security patches stop.")])
r("What does EOL usually mean?", [("The device is physically broken", "EOL is a vendor life-cycle stage, not a hardware fault."), ("The device has a new OS", "EOL means sales stop, not an OS change.")])
r("Why schedule firmware updates in a maintenance window?", [("They require internet downtime worldwide", "Updates affect your devices only."), ("They only work at night", "Updates work any time; windows limit user impact."),
    ("They change all IP addresses", "Firmware updates keep the configuration, including addresses.")])
r("Which document must be updated after decommissioning?", [("The vendor's price list", "That's the vendor's document, not yours."), ("The ISP's SLA", "The ISP contract isn't affected by retiring one device."),
    ("The Wi-Fi password", "Passwords change for security reasons, not because an asset was retired.")])
r("What should be prepared BEFORE implementing a network change?", [("A new VLAN for every user", "Per-user VLANs aren't a change prerequisite; a rollback plan is.")])
r("Who typically approves significant changes?", [("Any end user", "Users request changes; the CAB approves them."), ("The ISP", "The ISP doesn't govern your internal changes."), ("The DHCP server", "A server can't approve change requests.")])
r("Why are changes scheduled in maintenance windows?", [("To make changes permanent", "Timing doesn't affect permanence."), ("To avoid documentation", "Changes still need documenting."), ("To skip testing", "Changes still need testing.")])
r("Which configuration is restored if a change fails?", [("A wireless survey", "A survey is RF data, not a device configuration."), ("The SLA", "The SLA is a contract, not a configuration.")])
r("How is unauthorised change detected?", [("Checking the cable map for changed patching", "Patching changes are physical; config drift needs a config comparison."),
    ("Reading the provider's SLA for alerts", "SLAs don't report your config changes."), ("Counting the used rack units each week", "Rack space doesn't reveal configuration changes.")])
r("A tech changes a switch config without a ticket and causes an outage. Which process was skipped?", [("IP address management", "IPAM tracks addresses, not change approval."),
    ("Asset tagging", "Tagging identifies hardware, not changes."), ("Heat mapping", "Heat maps are wireless surveys.")])

# Module 13
r("What is a network tap?", [("A firmware update applied to switches", "That's a patch, not a tap."), ("A small form-factor fiber connector", "That would be LC or similar."), ("A DNS record that points to a host", "That's an A or CNAME record.")])
r("Why must packet captures be protected?", [("They slow down DNS lookups", "Stored captures don't affect DNS."), ("They change the VLAN IDs", "Captures are passive copies; they change nothing."),
    ("They disable SNMP polling", "Captures don't interfere with SNMP.")])
r("What is a risk of using a SPAN port on a busy switch?", [("It blocks all user traffic on the switch", "SPAN copies traffic; it doesn't block it."),
    ("It changes the native VLAN on trunks", "SPAN doesn't change trunk settings."), ("It disables spanning tree on every port", "SPAN doesn't affect STP.")])
r("Why set alerts based on a baseline instead of a fixed number?", [("Fixed numbers are illegal", "Fixed thresholds are allowed, just often less accurate."), ("Baselines encrypt alerts", "Baselines describe normal behaviour; they don't encrypt.")])
r("What does a baseline provide?", [("A list of VLAN names", "That's documentation."), ("A cable test result", "That's a certification report."), ("A firewall policy", "That's a rule set, not a measure of normal.")])
r("Why is NTP important for log analysis?", [("It speeds up uploads to the collector", "NTP sets clocks; it doesn't affect transfer speed."),
    ("It encrypts every log message in transit", "Encryption needs TLS; NTP only syncs time."), ("It shortens how long logs are retained", "Retention is a storage policy.")])
r("What does API integration let a monitoring system do?", [("Replace every router in the network", "APIs exchange data; they don't replace hardware."),
    ("Assign VLANs to all Wi-Fi clients", "That's a WLAN or NAC function."), ("Increase the PoE wattage per port", "PoE limits are set by hardware and standards.")])
r("Anomaly alerting fires when:", [("A device is added to inventory", "That's an inventory change, not a metric deviation."), ("The SLA is renewed", "That's a contract event.")])
r("Ad hoc discovery is:", [("A type of SNMP trap", "Traps are device-initiated alerts, not discovery runs."), ("A wireless standard", "Ad hoc here means on demand, not an 802.11 mode.")])
r("A rogue AP is found during a nightly scan. Which solution found it?", [("Performance monitoring", "That tracks utilisation and errors, not new devices."),
    ("SLA reporting", "That reports service levels."), ("Change approval", "That's a process, not a scan.")])

# Module 14
r("What does a 'non-authoritative answer' in nslookup mean?", [("The query used TCP instead of UDP", "Transport isn't what the label describes; it means the answer was cached.")])
r("Only one workstation resolves a name to the wrong IP. What should be checked FIRST?", [("The core switch's spanning tree", "STP would affect many hosts and wouldn't change DNS answers.")])
r("Why might a company control DoH use on its network?", [("It makes DHCP leases expire much faster", "DoH affects DNS, not DHCP leases.")])
r("Which problem can clock drift cause in a Windows domain?", [("VLAN tags being removed", "Time has no effect on VLAN tagging."), ("PoE budgets being exceeded", "Power budgets don't depend on time."), ("Spanning tree loops forming", "STP isn't time-synchronised.")])
r("What does PTP rely on for its high precision?", [("Longer DHCP leases", "Leases are addressing, not timing."), ("DNS caching", "DNS isn't involved in time sync."), ("Larger MTU sizes", "Frame size doesn't affect timing precision.")])
r("Why point devices at internal NTP servers rather than many internet sources each?", [("It makes DNS answers authoritative", "NTP has no effect on DNS."),
    ("It removes the need for routing", "Devices still route to reach the NTP servers."), ("It doubles available bandwidth", "NTP traffic is tiny; bandwidth isn't the reason.")])

# Module 15
r("What is a drawback of full tunnel VPN?", [("It needs a separate SSID for each user", "VPNs aren't tied to SSIDs.")])
r("Why restrict management access to a jump host?", [("To speed up routing between the VLANs", "A jump host controls admin access, not routing speed."), ("To enable PoE on the management ports", "PoE is unrelated to admin access paths.")])
r("A company wants to manage remote routers even when their WAN links are down. What should be deployed?", [("Longer DHCP leases at the remote site", "Lease length doesn't give access when the WAN is down.")])
r("Main advantage of OOB management?", [("It removes the need for passwords", "OOB still requires strong authentication."), ("It speeds up user traffic", "OOB carries management only.")])
r("Which can help recover a hung remote device without a site visit?", [("A longer patch cable to the device", "Cable length can't restart a hung device."),
    ("A new SSID broadcast at the site", "A new wireless network doesn't reach a hung device."), ("A DNS CNAME record for the device", "A name alias doesn't restart anything.")])
r("Why must OOB connections be secured?", [("They carry all of the users' web traffic", "OOB carries management traffic only."), ("They replace the site's perimeter firewall", "OOB is an access path, not a firewall.")])
r("Lower MTTR means:", [("The SLA is longer", "MTTR measures repair time, not contract length.")])
r("What does a validation test do?", [("Updates the SLA document", "Testing proves recovery works; it doesn't edit contracts."), ("Counts rack units", "Rack space isn't part of DR testing.")])
r("Why run tabletop exercises?", [("To replace backup testing", "Tabletops discuss plans; restores still need real tests."), ("To measure fiber attenuation", "That needs a light meter or OTDR."), ("To assign VLANs", "VLAN design isn't a DR exercise.")])
r("Which is a risk of active-active if not sized properly?", [("Scheduled backups stop running entirely", "Backups aren't affected by load-sharing design."), ("DNS stops resolving names for clients", "DNS isn't affected by node capacity.")])

# Module 16
r("Which statement about risk is TRUE?", [("It is the same as a vulnerability", "A vulnerability is a weakness; risk weighs how likely and harmful its use would be."), ("It only applies to servers", "Risk applies to any asset, including network devices and people.")])
r("Restricting access to a vulnerable device mainly reduces:", [("The CVE number", "A CVE is an identifier; it doesn't change."), ("The device's MTBF", "MTBF is a hardware reliability figure.")])
r("What does a certificate authority do?", [("Encrypts every disk in the company", "That's full-disk encryption, not a CA's job."), ("Assigns IP addresses", "That's DHCP."), ("Blocks malicious websites", "That's URL filtering.")])
r("What is PKI?", [("A wireless encryption and security protocol", "That's WPA2/WPA3; PKI manages certificates."), ("A routing protocol", "PKI has no role in routing."), ("A type of fiber cable", "PKI is a trust system, not media.")])
r("Encrypted backups protect data:", [("In transit only", "Backups sit on storage, so this is data at rest."), ("In use", "Data in use is in memory being processed."), ("On the wire only", "That's data in transit.")])
r("What does least privilege mean?", [("Passwords never expire", "That's a password policy setting, not access scope.")])
r("Why are IoT devices often placed in their own segment?", [("They need jumbo frames that office VLANs can't carry", "IoT devices rarely need jumbo frames; the reason is weak security."),
    ("They can't use DHCP at all", "Most IoT devices use DHCP normally."), ("They only support IPv6", "Many IoT devices are IPv4-only.")])
r("What enforces rules between segments?", [("Cable colours", "Colours help identification; they enforce nothing."), ("SSIDs", "An SSID names a WLAN; filtering needs ACLs or firewall rules.")])
r("Which control BEST records who entered a network closet?", [("A longer Wi-Fi password", "That's a logical control; it can't record physical entry.")])
r("What is a honeynet?", [("A secure Wi-Fi network", "A honeynet is a set of decoys, not production Wi-Fi."), ("A type of VPN", "VPNs protect traffic; a honeynet lures attackers."), ("A backup site", "That's DR, not deception.")])
r("Why are honeypot alerts high-confidence?", [("They block all malware automatically", "Honeypots detect; they don't block."), ("They encrypt traffic", "Encryption isn't their purpose."), ("They replace firewalls", "They add detection alongside firewalls.")])
r("What should a honeypot be isolated from?", [("Its own logs", "Logging is how the honeypot provides value."), ("The security team", "The team must see its alerts.")])
r("Cameras in a data centre mainly:", [("Encrypt traffic leaving the server racks", "Cameras are physical controls; encryption is done by TLS, IPSec and similar."), ("Assign IP addresses", "That's DHCP."), ("Filter URLs", "That's a web filter or proxy.")])

# Module 17
r("A switch suddenly floods unicast traffic out all ports, and its MAC table is full of random addresses. What is the BEST control?", [("Disabling IPv6 on the switch", "The table is filled with fake MACs at Layer 2; IPv6 isn't involved.")])
r("Double tagging relies on which misconfiguration?", [("STP being disabled on the core", "STP prevents loops; double tagging abuses the native VLAN."),
    ("DNS using TCP instead of UDP", "DNS transport has nothing to do with VLAN tags."), ("The trunk link running at 10 Gbps full duplex", "Link speed doesn't create tagging weaknesses.")])
r("What happens when a switch's MAC table is full?", [("It starts routing between all VLANs", "A switch never starts inter-VLAN routing on its own."), ("It changes every port to a trunk", "Port modes only change by configuration or DTP.")])
r("What does DNSSEC provide?", [("Automatic DHCP reservations", "Reservations are a DHCP feature.")])
r("Which check BEST distinguishes an evil twin from a real AP?", [("Check the client's IPv6 address", "Addresses come after association and don't identify the AP."), ("Check the switch's VTP domain", "VTP manages VLAN databases, not wireless.")])
r("How does 802.1X with server certificate validation help against evil twins?", [("It hides the SSID from attackers", "802.1X doesn't hide SSIDs, and hidden SSIDs are easily found."),
    ("It disables the 2.4 GHz band", "Bands are an AP setting, not part of 802.1X."), ("It shortens the DHCP lease", "Leases are unrelated to authentication.")])
r("Which control BEST reduces the impact of on-path attacks?", [("A shorter DHCP lease time for clients", "Lease length doesn't protect traffic contents."),
    ("A larger MAC address table on switches", "Table size doesn't stop interception."), ("Disabling ICMP on routers", "Blocking ping doesn't protect sessions from interception.")])
r("A large volumetric DDoS is BEST mitigated by:", [("Enabling STP PortFast on access ports", "PortFast speeds edge port start-up; it can't absorb floods."), ("Raising the server's local disk quota", "Disk space doesn't help a saturated link.")])
r("Shredding paper and wiping old drives defends against:", [("Shoulder surfing", "That's watching screens or keypads; privacy screens help."), ("Evil twin attacks", "Those are wireless; certificate validation helps."), ("VLAN hopping", "That's a switch configuration issue.")])
r("Which network control limits ransomware spreading between departments?", [("A higher Wi-Fi transmit power", "More range can expose more devices, not fewer."), ("Disabling NTP on servers", "Time sync has no effect on malware spread and breaks logging.")])
r("An audit finds switches managed with Telnet and default admin credentials. What is the BEST remediation?", [("Enable jumbo frames on management", "Frame size doesn't fix clear-text logins or default passwords.")])
r("Why is MAC filtering weak on its own?", [("It works only on fiber connections", "MAC filtering works on any Ethernet or Wi-Fi link."), ("It blocks all DHCP traffic", "Allowed MACs still get DHCP normally.")])
r("Which SNMP version supports encryption and authentication?", [("SNMPv1", "Uses clear-text community strings."), ("SNMPv2c", "Also uses clear-text community strings.")])
r("A laptop fails the antivirus posture check. What should NAC typically do?", [("Give it a static public IP", "That would expose it further; NAC restricts access.")])
r("Which is a key management best practice?", [("Share private keys among admins", "Private keys should stay private to one owner."), ("Store keys in public file shares", "Keys need protected storage such as an HSM or vault."),
    ("Never expire any certificate", "Expiry limits damage if a key is exposed.")])
r("What happens to traffic that matches no ACL rule?", [("It is permitted by default", "ACLs end with an implicit deny."), ("It is sent to the DMZ automatically", "ACLs permit or deny; they don't redirect to zones."),
    ("It is logged and then permitted", "Unmatched traffic is dropped, not permitted.")])
r("Why place specific rules above general ones?", [("General rules are ignored", "They're checked; they just match too much if placed first."), ("It reduces CPU temperature", "Rule order is about correct matching, not heat.")])
r("Traffic from the screened subnet to the internal network should be:", [("Routed through the guest VLAN", "Guest networks are untrusted; this adds risk, not control.")])

# Module 18
r("What does a high NEXT failure indicate?", [("The DHCP scope is exhausted", "NEXT is a copper cable test; DHCP is a Layer 3 service.")])
r("Excessive untwisting at the jack mainly increases:", [("Latency", "Untwisting affects signal quality, not delay."), ("Jitter at Layer 7", "Jitter is delay variation; this is a Layer 1 crosstalk issue."), ("DHCP lease time", "Lease time is a server setting.")])
r("Rising output discards during busy hours MOST likely indicate:", [("A duplicate MAC address", "That causes MAC flapping, not buffer drops."), ("A bad DNS record", "DNS doesn't affect interface buffers.")])
r("An LACP member port shows 'suspended'. What should be checked?", [("The DNS suffix search list on all clients", "Client DNS settings don't affect link bundling."),
    ("The DHCP option 3 value in the scope", "Option 3 is the gateway; it doesn't affect LACP."), ("The Wi-Fi channel width on the APs", "Wireless settings don't affect a wired bundle.")])
r("Late collisions on a full-duplex network usually indicate:", [("DNS poisoning", "That changes name answers, not collision counters.")])
r("Runts are frames that are:", [("Tagged with VLAN 1", "Tagging doesn't make a frame a runt; size does."), ("Sent to broadcast addresses", "Broadcasts are normal-sized frames.")])
r("Twenty-four devices draw 20 W each on a switch with a 400 W PoE budget. What happens?", [("The switch converts to 802.3bt", "The PoE standard is fixed by hardware."), ("Devices fall back to Wi-Fi", "Wired devices can't switch to Wi-Fi on their own.")])
r("Received optical power is far below the optic's range. What should be checked FIRST?", [("The DHCP lease duration", "Light levels are physical; DHCP is Layer 3."),
    ("The VLAN trunk allowed list", "VLAN settings don't change received light."), ("The NTP server setting", "Time sync doesn't affect optics.")])
r("BiDi transceivers on a single strand must be:", [("Running half duplex", "BiDi runs full duplex using two wavelengths.")])
r("A switch shows 'unsupported transceiver' for a new optic. What is MOST likely?", [("The PoE budget on the switch is exhausted", "Optics don't draw PoE."), ("The port is in the wrong VLAN", "VLAN settings don't trigger transceiver errors.")])

# Module 19
r("The same MAC address keeps moving between two ports and the network is slow. What is MOST likely?", [("An expired certificate", "Certificates affect TLS sessions, not MAC learning.")])
r("A PC gets an address from the voice subnet. What is MOST likely?", [("The trunk is using LACP bundling", "Bundling doesn't change which VLAN an access port uses.")])
r("CDP logs report a native VLAN mismatch on a trunk. What is the risk?", [("The trunk negotiates down to half speed", "Native VLAN settings don't affect speed or duplex."),
    ("DNS queries become encrypted", "VLAN mismatches don't add encryption."), ("PoE stops on access ports", "PoE is unaffected by trunk VLAN settings.")])
r("A desk switch has become the STP root bridge. What is the BEST fix?", [("Replace all access cables on the floor", "Cables don't decide root election; bridge priority does."), ("Increase the DHCP lease time", "DHCP doesn't affect STP.")])
r("Replies from a server take a different path and a stateful firewall drops them. This is:", [("DHCP starvation by design", "Starvation exhausts leases; this is about return paths.")])
r("Which fix helps a DHCP scope that runs out during busy periods?", [("Disable DHCP and use APIPA", "APIPA addresses can't reach other subnets."), ("Move DNS to a new server", "DNS doesn't hand out addresses.")])
r("Which fix BEST protects voice quality on a congested link?", [("Disabling DHCP on the voice VLAN", "Phones still need addresses; this doesn't reduce congestion."),
    ("Increasing the DNS TTL", "DNS caching doesn't change link priority."), ("Using a longer patch cable", "Cable length doesn't relieve congestion.")])
r("Many retransmissions in a packet capture indicate:", [("Low latency", "Retransmissions mean data was lost, not that delay is low."), ("Correct QoS", "Working QoS reduces drops for priority traffic."),
    ("An APIPA address", "A host with APIPA couldn't hold these sessions at all.")])
r("Which statement about QoS is TRUE?", [("It doubles the speed of every link", "QoS orders traffic; link speed is unchanged."), ("It replaces the need for monitoring", "You still need monitoring to confirm QoS works."),
    ("It only works on wireless networks", "QoS works on wired and wireless networks.")])
r("A client reports RSSI -82 dBm and SNR 9 dB at a far desk. What is the BEST fix?", [("Increase the DHCP lease duration", "The problem is radio signal, not addressing."), ("Enable jumbo frames on the WLAN", "Frame size doesn't fix weak signal.")])
r("Three 2.4 GHz APs in one area use channels 1, 4 and 8. What is the problem?", [("The SSIDs are too long to broadcast", "SSID length doesn't cause interference."),
    ("The APs need PoE++ to transmit", "Power supply doesn't explain channel overlap."), ("The DHCP scope is too small", "Addressing doesn't explain RF interference.")])
r("A laptop stays connected to a distant AP despite a closer one. This is:", [("A duplex mismatch on the AP", "Duplex is a wired link setting."), ("DNS poisoning on the WLAN", "DNS doesn't decide which AP a client uses."),
    ("A routing loop in the core", "Routing doesn't affect AP association.")])
r("Clients can't connect after an AP was changed to WPA3-only. What is MOST likely?", [("The AP's PoE budget is too high", "More available power wouldn't block clients.")])

# Module 20
r("What does pinging 127.0.0.1 test?", [("The default gateway", "Loopback never leaves the host."), ("The DNS server", "No name lookup is involved."), ("The internet connection", "Loopback traffic stays inside the host.")])
r("How does traceroute discover each hop?", [("By querying DNS for each router", "DNS only names hops; discovery uses TTL expiry."), ("By reading the switch's MAC table", "Traceroute works at Layer 3."),
    ("By sending DHCP requests", "DHCP assigns addresses; it doesn't map paths.")])
r("A trace repeats the same two hops until it ends. This indicates:", [("A DNS timeout", "DNS failures show missing names, not repeating hops."), ("A duplex mismatch", "That causes errors on one link, not repeating hops."),
    ("A full DHCP scope", "Addressing wouldn't make a path repeat.")])
r("arp -a shows the gateway IP with a MAC that changed today to a desktop's MAC. What should be suspected?", [("A full DHCP scope", "That stops new leases; it doesn't change the gateway's MAC."), ("A DNS outage", "DNS doesn't affect ARP mappings.")])
r("A host uses DHCP and has the wrong address after a VLAN change. What is a quick fix?", [("Disable IPv6 on the NIC", "The stale lease is IPv4; IPv6 settings don't fix it.")])
r("What does NXDOMAIN mean?", [("The record is DNSSEC-signed", "Signing is shown with other flags; NXDOMAIN means no such name.")])
r("A server's IP changed an hour ago; some clients still use the old IP. What is MOST likely?", [("A routing loop forming in the core", "A loop would break traffic, not return the old IP."),
    ("A wrong VLAN allowed on the trunk", "VLANs don't change DNS answers.")])
r("What overrides DNS on a single client?", [("The switch's ARP table", "ARP maps IPs to MACs; it doesn't resolve names."), ("The router's NAT table", "NAT translates addresses, not names.")])
r("What does an Nmap result of 'filtered' usually mean?", [("The port uses UDP only", "Nmap reports UDP separately; filtered means no answer got through.")])
r("Repeated SYNs with no SYN-ACK in a capture indicate:", [("DNS resolution succeeded for the host", "The capture shows TCP failing; DNS isn't shown."), ("A duplex mismatch on the PC", "That causes errors, not a complete lack of replies.")])
r("Why use a SPAN port or tap for captures?", [("To power connected devices with PoE", "SPAN and taps copy traffic; they don't supply power."),
    ("To increase the uplink's bandwidth", "Mirroring adds load; it doesn't add bandwidth."), ("To assign IP addresses to hosts", "That's DHCP.")])
r("What should an admin have before scanning a network segment?", [("A static public IP address", "Not required for internal scans; authorisation is."), ("A Wi-Fi analyzer license", "Scanning wired hosts doesn't need a wireless tool."),
    ("A copy of the DNS zone file", "Useful context, but authorisation comes first.")])

REASONS = R
