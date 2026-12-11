from n10lib import *

SRC = ["CompTIA Network+ N10-009 exam objectives (3.4)", "RFC 2131 (DHCP), RFC 4862 (SLAAC), RFC 1034/1035 (DNS), RFC 4033 (DNSSEC), RFC 7858 (DoT), RFC 8484 (DoH)", "RFC 5905 (NTPv4), RFC 8915 (NTS), IEEE 1588 (PTP)"]
M = "m14"; O = ["3.4"]

L1 = mk(M, 1, O, "DHCP scopes, leases and options", SRC,
 head("Addresses on demand", ["Five hundred laptops arrive on Monday. Nobody types an IP address into any of them. DHCP hands out addresses, gateways and DNS servers automatically, but only if the scope is set up right."],
      ("DHCP problems cause a large share of 'can't connect' tickets.", ""),
      ["Describe the DORA process", "Configure scopes, exclusions and reservations", "Explain lease time and renewal", "Explain common DHCP options"],
      ("Classic: printer must always get the same address = reservation; scope full = pool exhaustion.", "")) + [
  S("concept", "Conceptual explanation", "DORA", [
    DIAG(SVG("DHCP DORA", 420, 290, [
      ("d", 10, 10, 400, 60, "Discover", "Client broadcasts: is there a DHCP server?"), ("o", 10, 80, 400, 60, "Offer", "Server offers an address and settings", True),
      ("r", 10, 150, 400, 60, "Request", "Client asks to use the offered address", True), ("a", 10, 220, 400, 60, "Acknowledge", "Server confirms; the lease begins")]), {
      "d": "The client has no address yet, so it broadcasts the Discover from 0.0.0.0 to 255.255.255.255 (UDP 68 to 67).",
      "o": "A server picks a free address from the scope and offers it with options such as gateway and DNS servers.",
      "r": "The client requests the offered address (still by broadcast, so other servers know it chose one).",
      "a": "The server acknowledges. The client configures the address for the lease time."}),
    C("must", "Discover, Offer, Request, Acknowledge.", "")], "Tap each step."),
  S("technical", "Technical explanation", "Scope settings", [
    T(["Setting", "Meaning"], ["Scope", "The range of addresses the server can lease for a subnet"], ["Exclusion", "Addresses inside the range the server must never hand out (for example, static servers)"],
      ["Reservation", "A fixed address always given to a specific client MAC"], ["Lease time", "How long a client may keep the address; clients try to renew around halfway through"],
      ["Options", "Extra settings: default gateway (router), DNS servers, domain name and others"]),
    C("tip", "Short leases suit busy guest networks; longer leases suit stable office desktops.", "")], ""),
  S("example", "Real-world example", "The conference that ran out of addresses", [
    DEMO(("Symptom", "Late arrivals at a conference get 169.254 addresses."), ("Check", "The guest scope is a /24 with 8-day leases; every past visitor still holds an address."),
         ("Cause", "Pool exhaustion: leases outlast the visitors."), ("Fix", "Shorten guest leases to a few hours and enlarge the scope.")), C("compare", "Exclusion: never give out. Reservation: always give to this device.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A network printer must always receive the same IP address from DHCP. What should be configured?", ["A DHCP reservation for its MAC address", "A DHCP exclusion for the whole scope", "A shorter lease time on the guest scope", "A second default gateway option"], 0,
        ["Correct. A reservation ties one address to that device.", "An exclusion stops the server handing out those addresses at all.", "Lease time doesn't fix one address to a device.", "Gateway options don't control the client's address."], "Always the same device.",
        [("Which is the correct order of DHCP messages?", ["Discover, Offer, Request, Acknowledge", "Request, Offer, Discover, Acknowledge", "Offer, Discover, Acknowledge, Request", "Discover, Request, Offer, Acknowledge"], 0,
          ["Correct.", "The client can't request before discovering.", "The server can't offer before the client asks.", "The offer comes before the request."])])], ""),
 ] + tail(["'Reservations and exclusions are the same.' One fixes an address to a device, the other blocks addresses.", "'Longer leases are always better.' They can exhaust busy scopes.", "'DHCP only gives an IP address.' Options supply gateway, DNS and more."],
          ("APIPA (169.254.x.x) appears when DHCP fails.", ""), ["DORA: Discover, Offer, Request, Acknowledge.", "Scopes, exclusions, reservations, lease time, options.", "Pool exhaustion causes APIPA addresses."],
          [("Which DHCP setting stops a server from handing out addresses already used by static servers?", ["Exclusion", "Reservation", "Lease time", "Relay"], 0,
            ["Correct.", "A reservation assigns, not blocks.", "Lease time controls duration.", "Relay forwards requests."]),
           ("Which DHCP option tells clients their default gateway?", ["The router option", "The lease time setting", "The TFTP server option", "The NTP server option"], 0,
            ["Correct.", "That's duration.", "That's for boot files.", "That's for time."]),
           ("When does a client usually first try to renew its lease?", ["About halfway through the lease", "Only after the lease expires", "Every time it sends traffic", "Never; leases are permanent"], 0,
            ["Correct.", "It tries well before expiry.", "Far too often.", "Leases expire."]),
           ("Guests keep getting 169.254 addresses at a busy venue. What is the MOST likely cause?", ["The DHCP pool is exhausted", "The DNS server is down", "The NTP server is out of sync", "The SNMP community is wrong"], 0,
            ["Correct.", "DNS failure doesn't change the IP address.", "Time doesn't affect addressing.", "Monitoring doesn't affect addressing."]),
           ("Which transport and ports does DHCP use?", ["UDP 67 and 68", "TCP 67 and 68", "UDP 53 and 123", "TCP 80 and 443"], 0, ["Correct.", "DHCP uses UDP.", "DNS and NTP.", "Web."])]))

L2 = mk(M, 2, O, "DHCP relay and SLAAC", SRC,
 head("Across subnets and into IPv6", ["The DHCP server sits in the data centre, but clients are on forty different VLANs. Broadcasts don't cross routers, so how do they reach it? And IPv6 hosts can configure themselves without any DHCP server at all."],
      ("Missing relay configuration is a classic cause of a new VLAN getting no addresses.", ""),
      ["Explain DHCP relay (IP helper)", "Describe SLAAC", "Compare SLAAC with DHCPv6"],
      ("Classic: new VLAN, clients get APIPA, DHCP server works for others = missing IP helper.", "")) + [
  S("concept", "Conceptual explanation", "DHCP relay", [
    UL("A DHCP Discover is a broadcast and doesn't cross routers.", "A relay agent (an 'IP helper' on the router or layer 3 switch interface) catches the broadcast and forwards it as unicast to the DHCP server.",
       "The relay adds its interface address so the server knows which scope to use."),
    C("must", "One central DHCP server can serve many VLANs if each VLAN's gateway has a relay configured.", "")], ""),
  S("technical", "Technical explanation", "SLAAC and DHCPv6", [
    T(["Method", "How it works"], ["SLAAC", "The router advertises the prefix; the host builds its own address (prefix + interface ID)"], ["Stateless DHCPv6", "SLAAC for the address plus DHCPv6 for options like DNS"],
      ["Stateful DHCPv6", "A DHCPv6 server assigns addresses and tracks them, like DHCPv4"]),
    C("tip", "SLAAC = no server needed for the address itself; router advertisements drive it.", "")], ""),
  S("example", "Real-world example", "The new VLAN", [
    DEMO(("Change", "VLAN 60 is created with SVI 10.60.0.1 for a new team."), ("Symptom", "New PCs get 169.254 addresses; other VLANs are fine."),
         ("Cause", "The SVI has no IP helper pointing to the DHCP server, and the server has no scope for 10.60.0.0/24."), ("Fix", "Add the helper and the scope; PCs get addresses.")), C("compare", "Relay forwards; it doesn't hand out addresses itself.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Clients on a newly created VLAN get APIPA addresses, while other VLANs get addresses from the same central DHCP server. What is MOST likely missing?", ["A DHCP relay (IP helper) on the new VLAN's gateway", "A larger MTU on the new VLAN's trunk", "An SNMP trap for the new VLAN", "A second default route on the core switch"], 0,
        ["Correct. Without a relay, the broadcast never reaches the server.", "MTU doesn't stop DHCP.", "Monitoring doesn't hand out addresses.", "Routing isn't the issue for broadcasts."], "Broadcasts stop at the router.",
        [("How does an IPv6 host using SLAAC learn its network prefix?", ["From router advertisements", "From a DHCPv4 offer", "From its ARP cache", "From the hosts file"], 0,
          ["Correct.", "DHCPv4 is IPv4 only.", "ARP is IPv4 and doesn't give prefixes.", "Hosts files map names, not prefixes."])])], ""),
 ] + tail(["'DHCP broadcasts cross routers.' They need a relay.", "'SLAAC needs a DHCP server.' It doesn't for the address itself.", "'A relay agent is a DHCP server.' It only forwards."],
          ("Each VLAN's gateway needs the relay, and the server needs a matching scope.", ""), ["DHCP relay/IP helper forwards broadcasts as unicast.", "SLAAC builds IPv6 addresses from router advertisements.", "DHCPv6 can be stateless or stateful."],
          [("What does a DHCP relay agent do?", ["Forwards client broadcasts to a remote DHCP server", "Assigns client addresses from its own local scope", "Encrypts DHCP traffic between client and server", "Converts IPv4 client addresses into IPv6 ones"], 0,
            ["Correct.", "It doesn't host scopes.", "Not its role.", "Not its role."]),
           ("Which is another common name for a DHCP relay setting on a router?", ["IP helper", "Port security", "Spanning tree", "Route summary"], 0, ["Correct.", "Switch security.", "Loop prevention.", "Routing."]),
           ("Which IPv6 method lets hosts assign their own addresses without a server tracking them?", ["SLAAC", "Stateful DHCPv6", "Static NAT", "DHCP relay"], 0, ["Correct.", "Server tracks addresses.", "Translation.", "Forwarding."]),
           ("What does stateless DHCPv6 usually provide?", ["Options such as DNS, with SLAAC for the address", "The IPv6 address only, with no options", "IPv4 addresses to dual-stack hosts", "Default routes to every router"], 0,
            ["Correct.", "Reversed.", "That's DHCPv4.", "Routers use routing protocols."]),
           ("Why don't DHCP Discover messages reach a server on another subnet by default?", ["They are broadcasts, which routers don't forward", "They are encrypted and dropped by firewalls", "They use TCP, which routers block", "They are too large for the MTU"], 0,
            ["Correct.", "Not encrypted.", "DHCP uses UDP.", "Size isn't the issue."])]))

L3 = mk(M, 3, O, "DNS records and zones", SRC,
 head("The internet's phone book", ["Users type names, computers need addresses, and mail servers need to know where to deliver email. DNS records hold all of that, organised into zones."],
      ("Record types are among the most tested facts in Network+.", ""),
      ["Identify A, AAAA, CNAME, MX, TXT, NS and PTR records", "Compare forward and reverse zones", "Explain authoritative, primary and secondary servers"],
      ("Classic: email delivery = MX; IP to name = PTR in a reverse zone.", "")) + [
  S("concept", "Conceptual explanation", "Record types", [
    T(["Record", "Maps or holds"], ["A", "Name to IPv4 address"], ["AAAA", "Name to IPv6 address"], ["CNAME", "Alias name to another name"], ["MX", "Mail servers for a domain"],
      ["TXT", "Text data, such as SPF and domain verification"], ["NS", "The name servers for a zone"], ["PTR", "IP address to name (reverse lookup)"]),
    C("must", "PTR records live in reverse zones; A/AAAA records in forward zones.", "")], ""),
  S("technical", "Technical explanation", "Zones and servers", [
    T(["Term", "Meaning"], ["Forward zone", "Names to addresses"], ["Reverse zone", "Addresses to names (for example x.x.x.in-addr.arpa)"], ["Authoritative server", "Holds the zone's original data and answers for it"],
      ["Non-authoritative answer", "A cached answer from a resolver that isn't the source"], ["Primary server", "Holds the writable copy of the zone"], ["Secondary server", "Holds a read-only copy received by zone transfer"]),
    C("tip", "nslookup says 'Non-authoritative answer' when your resolver gave you a cached reply. That's normal.", "")], ""),
  S("example", "Real-world example", "Moving email providers", [
    DEMO(("Plan", "The company moves mail to a hosted provider."), ("MX", "MX records change to the provider's mail servers."),
         ("TXT", "A TXT record adds the provider to the domain's SPF policy."), ("Alias", "webmail.example.com becomes a CNAME to the provider's webmail name.")), C("compare", "MX tells senders where to deliver; CNAME is just an alias.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which DNS record tells other mail servers where to deliver email for a domain?", ["MX", "PTR", "CNAME", "AAAA"], 0,
        ["Correct.", "PTR maps IP to name.", "CNAME creates aliases.", "AAAA maps names to IPv6."], "Mail exchange.",
        [("A security tool needs to find the hostname for 10.1.2.3. Which record type is queried?", ["PTR", "A", "MX", "NS"], 0,
          ["Correct. A reverse lookup uses PTR.", "A maps name to IPv4.", "MX is for mail.", "NS lists name servers."])])], ""),
 ] + tail(["'A CNAME can point to an IP address.' It points to another name.", "'Non-authoritative means wrong.' It means cached.", "'Secondary servers can be edited directly.' They receive copies from the primary."],
          ("AAAA is IPv6; A is IPv4.", ""), ["A, AAAA, CNAME, MX, TXT, NS, PTR.", "Forward vs. reverse zones.", "Authoritative, primary and secondary servers."],
          [("Which record maps a hostname to an IPv6 address?", ["AAAA", "A", "PTR", "TXT"], 0, ["Correct.", "IPv4.", "Reverse.", "Text."]),
           ("Which record lists the name servers responsible for a zone?", ["NS", "MX", "CNAME", "PTR"], 0, ["Correct.", "Mail.", "Alias.", "Reverse."]),
           ("Which record is commonly used for SPF email policies and domain verification?", ["TXT", "MX", "A", "NS"], 0, ["Correct.", "Mail routing, not policy text.", "Address.", "Name servers."]),
           ("How does a secondary DNS server get its zone data?", ["By zone transfer from the primary", "By DHCP from the router", "By SNMP polling of clients", "By manual edits on the secondary"], 0,
            ["Correct.", "DHCP doesn't provide zones.", "SNMP doesn't provide zones.", "Secondaries are read-only."]),
           ("What does a 'non-authoritative answer' in nslookup mean?", ["The answer came from a resolver's cache", "The record does not exist anywhere", "The zone has been deleted", "The query used TCP instead of UDP"], 0,
            ["Correct.", "It exists; it's just cached.", "Not implied.", "Unrelated."])]))

L4 = mk(M, 4, O, "DNS resolution, security and DoH/DoT", SRC,
 head("How a name becomes an address", ["When you type a name, your PC checks its hosts file and cache, then asks a recursive resolver, which may walk the DNS hierarchy to find the answer. Each step is a place things can go wrong or be attacked."],
      ("DNS security features answer different problems: tampering versus eavesdropping.", ""),
      ["Describe recursive resolution and the hosts file", "Explain DNSSEC", "Compare DNS over HTTPS and DNS over TLS"],
      ("Classic: integrity/authenticity of records = DNSSEC; privacy of queries = DoH/DoT.", "")) + [
  S("concept", "Conceptual explanation", "Resolution order", [
    UL("Client checks its local hosts file and DNS cache.", "Client asks its configured recursive resolver.", "The resolver queries root, top-level domain and authoritative servers as needed, then caches the answer.",
       "The answer returns to the client, which caches it for the record's TTL."),
    C("must", "A hosts-file entry can override DNS on that machine.", "Useful for testing; dangerous if tampered with.")], ""),
  S("technical", "Technical explanation", "Securing DNS", [
    T(["Feature", "Protects", "How"], ["DNSSEC", "Integrity and authenticity of records", "Digital signatures validated by resolvers"], ["DNS over TLS (DoT)", "Privacy of queries", "Encrypts DNS in TLS, usually TCP 853"],
      ["DNS over HTTPS (DoH)", "Privacy of queries", "Encrypts DNS inside HTTPS on 443"]),
    C("compare", "DNSSEC signs answers but doesn't encrypt them. DoH/DoT encrypt queries but don't prove records are genuine.", "")], ""),
  S("example", "Real-world example", "One user can't reach the intranet", [
    DEMO(("Symptom", "Only one PC resolves intranet.example.local to an old address."), ("Check", "nslookup returns the correct address from the DNS server."),
         ("Cause", "The PC's hosts file still has an old static entry."), ("Fix", "Remove the entry and flush the DNS cache.")), C("tip", "One machine wrong, DNS server right = check the hosts file and local cache.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "An organisation wants resolvers to verify that DNS answers haven't been forged. Which technology provides this?", ["DNSSEC", "DNS over HTTPS", "A larger hosts file", "A shorter DNS TTL"], 0,
        ["Correct. Signatures prove authenticity and integrity.", "DoH encrypts but doesn't validate record origin.", "Hosts files bypass DNS entirely.", "TTL controls caching only."], "Signatures.",
        [("Which option encrypts DNS queries inside regular HTTPS traffic on port 443?", ["DoH", "DoT", "DNSSEC", "LDAPS"], 0, ["Correct.", "DoT uses port 853.", "Signs, doesn't encrypt.", "Directory protocol."])])], ""),
 ] + tail(["'DNSSEC encrypts DNS.' It signs records.", "'DoH proves records are genuine.' It only protects privacy in transit.", "'The hosts file is ignored once DNS is configured.' It's usually checked first."],
          ("Flush the local cache after fixing DNS problems on a client.", ""), ["Client: hosts file and cache, then recursive resolver.", "DNSSEC: integrity and authenticity.", "DoH (443) and DoT (853): encrypted queries."],
          [("Which port does DNS over TLS normally use?", ["853", "443", "53", "389"], 0, ["Correct.", "DoH.", "Plain DNS.", "LDAP."]),
           ("What does a recursive resolver do?", ["Finds the answer on the client's behalf and caches it", "Holds the only writable copy of a zone", "Assigns IP addresses to clients on request", "Signs every record in the zone with a key"], 0,
            ["Correct.", "That's an authoritative primary.", "That's DHCP.", "That's DNSSEC signing at the zone."]),
           ("Only one workstation resolves a name to the wrong IP. What should be checked FIRST?", ["Its hosts file and DNS cache", "The company's MX records", "The DHCP scope options", "The core switch's spanning tree"], 0,
            ["Correct.", "Mail routing is unrelated.", "Other PCs work with the same scope.", "Unrelated."]),
           ("Which statement about DNSSEC is TRUE?", ["It validates records but does not encrypt them", "It encrypts queries using TLS on 853", "It replaces the need for DNS servers", "It only works with IPv6 addresses"], 0,
            ["Correct.", "That's DoT.", "False.", "False."]),
           ("Why might a company control DoH use on its network?", ["It can bypass internal DNS filtering and logging", "It makes DHCP leases expire much faster", "It breaks every IPv4 connection on the LAN", "It disables Wi-Fi encryption on the access points"], 0,
            ["Correct.", "Unrelated.", "Not true.", "Not true."])]))

L5 = mk(M, 5, O, "NTP, PTP and NTS", SRC,
 head("Everyone agrees what time it is", ["Logs from three firewalls are an hour apart; Kerberos logins fail; certificates look 'not yet valid'. All of these trace back to clocks that disagree."],
      ("Time services are small but critical for security and troubleshooting.", ""),
      ["Explain NTP and stratum levels", "Compare NTP and PTP", "Explain what NTS adds"],
      ("Classic: secure time = NTS; very high precision (sub-microsecond) = PTP.", "")) + [
  S("concept", "Conceptual explanation", "NTP", [
    UL("NTP synchronises clocks over UDP 123.", "Stratum 0 is the reference clock (GPS, atomic); stratum 1 servers connect to it directly; each hop down adds one.",
       "Most networks point devices at two or more internal NTP servers, which sync to trusted external sources."),
    C("must", "Lower stratum = closer to the reference clock.", "")], ""),
  S("technical", "Technical explanation", "PTP and NTS", [
    T(["Protocol", "Precision", "Use"], ["NTP", "Milliseconds over typical networks", "General servers, network devices, logs"], ["PTP (IEEE 1588)", "Sub-microsecond with hardware timestamping", "Finance, telecom, industrial control, broadcasting"],
      ["NTS", "Same as NTP", "Adds cryptographic authentication to NTP"]),
    C("compare", "PTP is about precision; NTS is about trusting the time source.", "")], ""),
  S("example", "Real-world example", "Logs that don't line up", [
    DEMO(("Problem", "During an investigation, firewall and server logs disagree by 40 minutes."), ("Cause", "The firewall was never configured with NTP; its clock drifted."),
         ("Fix", "Point every device at the internal NTP servers; enable NTS where supported."), ("Result", "Logs correlate correctly in the SIEM.")), C("tip", "Kerberos authentication fails when clocks drift too far apart (often 5 minutes).", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A trading firm needs clocks synchronised to within a microsecond across its servers. Which protocol fits BEST?", ["PTP", "NTP", "NTS", "SNMP"], 0,
        ["Correct. PTP with hardware timestamping gives sub-microsecond accuracy.", "NTP is usually accurate to milliseconds.", "NTS secures NTP; it doesn't improve precision.", "SNMP is for monitoring."], "Precision.",
        [("Which addition to NTP lets clients verify they're talking to a genuine time server?", ["NTS", "PTP", "SLAAC", "DNSSEC"], 0,
          ["Correct.", "PTP is about precision.", "IPv6 addressing.", "Secures DNS, not time."])])], ""),
 ] + tail(["'Time only matters for logs.' Authentication and certificates depend on it.", "'Stratum 1 is less accurate than stratum 3.' Lower stratum is closer to the source.", "'NTS makes time more precise.' It makes it trustworthy."],
          ("NTP uses UDP 123.", ""), ["NTP: UDP 123, stratum levels.", "PTP: high precision with hardware timestamps.", "NTS: authenticated NTP."],
          [("Which port does NTP use?", ["UDP 123", "TCP 123", "UDP 161", "UDP 514"], 0, ["Correct.", "NTP uses UDP.", "SNMP.", "Syslog."]),
           ("A stratum 1 NTP server is:", ["Directly connected to a reference clock", "Three hops from the reference clock", "Unsynchronised and unreliable", "A client that never serves time"], 0,
            ["Correct.", "That would be stratum 3 or 4.", "Not implied.", "Servers serve time."]),
           ("Which problem can clock drift cause in a Windows domain?", ["Kerberos logins failing", "VLAN tags being removed", "PoE budgets being exceeded", "Spanning tree loops forming"], 0, ["Correct.", "Unrelated.", "Unrelated.", "Unrelated."]),
           ("What does PTP rely on for its high precision?", ["Hardware timestamping", "Longer DHCP leases", "DNS caching", "Larger MTU sizes"], 0, ["Correct.", "Unrelated.", "Unrelated.", "Unrelated."]),
           ("Why point devices at internal NTP servers rather than many internet sources each?", ["Consistent time and less external dependency", "It makes DNS answers authoritative", "It removes the need for routing", "It doubles available bandwidth"], 0,
            ["Correct.", "Unrelated.", "Unrelated.", "Unrelated."])], "Module 14 complete."))

LESSONS = [L1, L2, L3, L4, L5]
