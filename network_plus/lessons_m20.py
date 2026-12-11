from n10lib import *

SRC = ["CompTIA Network+ N10-009 exam objectives (5.5)", "Microsoft and Linux man-page documentation for ping, tracert/traceroute, ipconfig, ip, arp, netstat/ss, nslookup, dig", "tcpdump and Nmap official documentation (overview)"]
M = "m20"; O = ["5.5"]

L1 = mk(M, 1, O, "ping, traceroute and the path", SRC,
 head("Is it reachable, and where does it stop?", ["ping answers 'can I reach it?' and traceroute answers 'where does the path break?'. Together they're the first tools for most connectivity problems."],
      ("Expect output and a question about where the fault is.", ""),
      ["Interpret ping results", "Interpret traceroute/tracert output", "Know the limits of ICMP-based tests"],
      ("Classic: traceroute stops at hop 3 = problem at or after hop 3's next hop (or ICMP filtered).", "")) + [
  S("concept", "Conceptual explanation", "ping", [
    UL("Sends ICMP echo requests; replies show reachability and round-trip time.", "'Request timed out': no reply (host down, filtered, or path broken).", "'Destination host unreachable' from a router: no route or no ARP reply on the final network.",
       "ping 127.0.0.1 tests the local TCP/IP stack; ping the gateway tests the local network."),
    C("must", "A failed ping doesn't prove the host is down: firewalls often block ICMP.", "")], ""),
  S("technical", "Technical explanation", "traceroute / tracert", [
    T(["OS", "Command", "Default probe"], ["Windows", "tracert", "ICMP echo"], ["Linux/macOS", "traceroute", "UDP (ICMP or TCP with options)"]),
    UL("Each hop is found by increasing the TTL; routers return 'time exceeded'.", "'* * *' at one hop but later hops respond = that router just doesn't reply (not a fault).", "Hops repeating = routing loop; trace ending early = break or filtering beyond the last hop."),
    C("tip", "pathping (Windows) and mtr (Linux) combine ping and traceroute statistics per hop.", "")], ""),
  S("example", "Real-world example", "Branch can't reach HQ", [
    LOG(["tracert 10.1.1.20", " 1   1 ms  10.50.1.1", " 2   9 ms  172.16.0.1", " 3   *     *     *   Request timed out.", " 4   *     *     *   Request timed out."]),
    C("compare", "Hop 2 is the branch WAN router. Nothing beyond it replies, so check the WAN link or the next hop's routes.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A user can ping 127.0.0.1 and the default gateway but not a remote server, and tracert stops after the gateway. Where should troubleshooting focus?", ["The path beyond the gateway, such as routing", "The user's NIC and local TCP/IP stack", "The cable between the PC and the wall", "The PC's DNS suffix settings"], 0,
        ["Correct. Local tests pass.", "Loopback works.", "Gateway is reachable.", "Pinging by IP bypasses DNS."], "What passed?",
        [("Traceroute shows '* * *' at hop 4 but hops 5-8 reply normally. What does this mean?", ["Hop 4 doesn't reply to probes but forwards traffic", "The path is broken at hop 4", "There is a routing loop starting at hop 4", "DNS name resolution failed at hop 4"], 0,
          ["Correct.", "Later hops wouldn't reply.", "Would repeat hops.", "Traceroute uses IPs."])])], ""),
 ] + tail(["'No ping reply means the host is down.' ICMP may be blocked.", "'Every * is a fault.' Some routers don't reply.", "'tracert and traceroute behave identically.' Defaults differ."],
          ("Test in order: loopback, own IP, gateway, remote IP, remote name.", ""), ["ping for reachability and RTT.", "traceroute/tracert for the path; pathping/mtr for per-hop stats."],
          [("What does pinging 127.0.0.1 test?", ["The local TCP/IP stack", "The default gateway", "The DNS server", "The internet connection"], 0, ["Correct.", "No.", "No.", "No."]),
           ("How does traceroute discover each hop?", ["By increasing the TTL on each probe", "By querying DNS for each router", "By reading the switch's MAC table", "By sending DHCP requests"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Which Windows tool combines ping and traceroute statistics per hop?", ["pathping", "nslookup", "netstat", "arp"], 0, ["Correct.", "DNS.", "Connections.", "ARP cache."]),
           ("Ping to a server times out but HTTPS to it works. What is MOST likely?", ["ICMP is blocked by a firewall", "The server is powered off", "The default gateway is wrong", "The cable is unplugged"], 0, ["Correct.", "HTTPS works.", "HTTPS works.", "HTTPS works."]),
           ("A trace repeats the same two hops until it ends. This indicates:", ["A routing loop", "A DNS timeout", "A duplex mismatch", "A full DHCP scope"], 0, ["Correct.", "No.", "No.", "No."])]))

L2 = mk(M, 2, O, "ipconfig, ip, arp and netstat", SRC,
 head("Looking at the host itself", ["Before blaming the network, check the host: its addresses, its ARP cache and its connections."],
      ("Expect to pick the command that shows a specific detail.", ""),
      ["Use ipconfig and ip to view and renew addressing", "Use arp to check IP-to-MAC mappings", "Use netstat/ss to view connections and listening ports"],
      ("Classic: see DHCP server and lease = ipconfig /all; see listening ports = netstat -an (or ss -tuln).", "")) + [
  S("concept", "Conceptual explanation", "Addressing commands", [
    T(["Task", "Windows", "Linux"], ["Show addresses", "ipconfig (/all for details)", "ip addr (ip a)"], ["Release / renew DHCP", "ipconfig /release, /renew", "dhclient -r / dhclient (or nmcli)"],
      ["Flush DNS cache", "ipconfig /flushdns", "resolvectl flush-caches (systemd)"], ["Show routes", "route print", "ip route"]),
    C("must", "ifconfig is legacy on Linux; ip is the modern tool.", "")], ""),
  S("technical", "Technical explanation", "arp and netstat", [
    UL("arp -a shows the ARP cache: IP-to-MAC mappings learned on the local network (Linux: ip neigh).", "netstat -an shows connections and listening ports; -b (Windows, admin) shows the program; -r shows routes.",
       "ss -tuln on Linux shows listening TCP/UDP sockets.", "Two IPs with the same MAC in arp output can mean a proxy, a router, or ARP spoofing."),
    C("tip", "netstat -an | find \"LISTEN\" quickly lists listening services on Windows.", "")], ""),
  S("example", "Real-world example", "Is the service listening?", [
    LOG(["C:\\> netstat -an | find \"8443\"", "(no output)", "C:\\> sc query AppSvc", "STATE : 1 STOPPED"]),
    C("compare", "Clients can't connect to port 8443 because the service isn't running, so nothing is listening. Start the service, then confirm with netstat.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which Windows command shows a host's DHCP server, lease times and DNS servers?", ["ipconfig /all", "arp -a", "netstat -an", "route print"], 0,
        ["Correct.", "Shows the ARP cache.", "Shows connections and ports.", "Shows the routing table."], "Detailed addressing.",
        [("Which Linux command lists listening TCP and UDP ports?", ["ss -tuln", "ip addr", "dig", "arp -a"], 0, ["Correct.", "Addresses.", "DNS.", "ARP cache."])])], ""),
 ] + tail(["'ipconfig /renew fixes every problem.' Only DHCP lease issues.", "'arp shows remote hosts' MACs.' Only the local network (remote shows the gateway's MAC).", "'netstat only shows open connections.' It also shows listeners and routes."],
          ("For remote destinations, the ARP entry is the gateway's MAC.", ""), ["ipconfig/ip for addressing and routes.", "arp/ip neigh for IP-to-MAC.", "netstat/ss for connections and listeners."],
          [("Which command clears a Windows host's DNS resolver cache?", ["ipconfig /flushdns", "ipconfig /release", "arp -d *", "netstat -r"], 0, ["Correct.", "Releases DHCP lease.", "Clears ARP cache.", "Shows routes."]),
           ("Which Linux command shows the routing table?", ["ip route", "ip addr", "ss -tuln", "dig"], 0, ["Correct.", "Addresses.", "Sockets.", "DNS."]),
           ("arp -a shows the gateway IP with a MAC that changed today to a desktop's MAC. What should be suspected?", ["ARP spoofing", "A full DHCP scope", "A DNS outage", "Correct operation"], 0, ["Correct.", "No.", "No.", "Suspicious."]),
           ("Which command shows which programs own connections on Windows?", ["netstat -b (as administrator)", "ipconfig /displaydns", "arp -a", "tracert -d"], 0, ["Correct.", "DNS cache.", "ARP.", "Path."]),
           ("A host uses DHCP and has the wrong address after a VLAN change. What is a quick fix?", ["Release and renew the DHCP lease", "Flush the ARP cache only", "Run tracert to the gateway", "Disable IPv6 on the NIC"], 0, ["Correct.", "Not enough.", "Diagnostic only.", "Unrelated."])]))

L3 = mk(M, 3, O, "nslookup, dig and name resolution", SRC,
 head("It works by IP but not by name", ["If ping 10.1.1.20 works but ping app.corp.local fails, the problem is name resolution. nslookup and dig show exactly what DNS returns."],
      ("Expect DNS lookup output and a question about the cause.", ""),
      ["Query DNS with nslookup and dig", "Query specific record types and servers", "Diagnose common resolution faults"],
      ("Classic: works by IP, fails by name = DNS.", "")) + [
  S("concept", "Conceptual explanation", "The tools", [
    T(["Task", "nslookup", "dig"], ["Basic lookup", "nslookup app.corp.local", "dig app.corp.local"], ["Specific record", "nslookup -type=MX corp.com", "dig corp.com MX"],
      ["Specific server", "nslookup app.corp.local 10.1.1.53", "dig @10.1.1.53 app.corp.local"], ["Reverse lookup", "nslookup 10.1.1.20", "dig -x 10.1.1.20"]),
    C("must", "'Non-authoritative answer' just means the reply came from a cache, not the zone's own server.", "")], ""),
  S("technical", "Technical explanation", "Common faults", [
    UL("NXDOMAIN: the name doesn't exist (typo, missing record, wrong zone or suffix).", "Timeout: the DNS server is unreachable or not running.", "Different answers from different servers: replication delay or a stale/poisoned cache.",
       "Old IP returned after a change: TTL not yet expired; flush caches.", "Hosts file entries override DNS on the client."),
    C("tip", "Query the authoritative server directly to tell a cache problem from a zone problem.", "")], ""),
  S("example", "Real-world example", "The moved server", [
    LOG(["$ dig app.corp.local +short", "10.1.1.20", "$ dig @10.1.1.53 app.corp.local +short", "10.1.2.40"]),
    C("compare", "The authoritative server has the new IP; the local resolver still has the old cached one. Wait for the TTL or flush the resolver cache.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Users can reach an intranet server by IP address but not by name. What should be checked FIRST?", ["DNS resolution with nslookup or dig", "The cable to the user's PC", "The switch port's duplex setting", "The DHCP lease time"], 0,
        ["Correct.", "IP works, so the link is fine.", "IP works.", "Address is valid."], "IP works.",
        [("Which command queries a specific DNS server for a mail record?", ["dig @10.1.1.53 corp.com MX", "ipconfig /displaydns", "netstat -an", "tracert corp.com"], 0,
          ["Correct.", "Shows local cache.", "Connections.", "Path."])])], ""),
 ] + tail(["'Non-authoritative means wrong.' It means cached.", "'DNS changes take effect instantly.' TTLs delay them.", "'The hosts file is ignored.' It overrides DNS on the client."],
          ("Compare the resolver's answer with the authoritative server's answer.", ""), ["nslookup and dig; record types, server choice, reverse lookups.", "NXDOMAIN, timeouts, stale caches, hosts file."],
          [("What does NXDOMAIN mean?", ["The queried name does not exist", "The DNS server is unreachable", "The answer came from a cache", "The record is DNSSEC-signed"], 0, ["Correct.", "Timeout.", "Non-authoritative.", "No."]),
           ("Which command performs a reverse lookup with dig?", ["dig -x 10.1.1.20", "dig 10.1.1.20 MX", "dig @10.1.1.20", "dig +short PTR"], 0, ["Correct.", "Wrong type.", "Chooses a server.", "Incomplete."]),
           ("A server's IP changed an hour ago; some clients still use the old IP. What is MOST likely?", ["Cached records with an unexpired TTL", "A broken NIC on the server", "A routing loop forming in the core", "A wrong VLAN allowed on the trunk"], 0, ["Correct.", "Others reach it.", "No.", "No."]),
           ("What overrides DNS on a single client?", ["An entry in the hosts file", "The DHCP option 66 value", "The switch's ARP table", "The router's NAT table"], 0, ["Correct.", "TFTP server.", "No.", "No."]),
           ("A DNS query to the internal server times out. What is MOST likely?", ["The DNS server is unreachable or not running", "The queried name has a typo in it", "The record has a very long TTL set", "The answer is non-authoritative"], 0, ["Correct.", "NXDOMAIN.", "Still answers.", "Still answers."])]))

L4 = mk(M, 4, O, "Protocol analyzers, tcpdump and Nmap", SRC,
 head("Seeing the traffic and the hosts", ["When commands on the host aren't enough, capture the packets themselves, or map what's on the network. These tools are for authorised troubleshooting and inventory on networks you manage."],
      ("Expect tool selection: capture traffic vs. discover hosts and open ports.", "Only scan or capture on networks you're authorised to manage."),
      ["Use a protocol analyzer and tcpdump for captures", "Use Nmap for discovery and port checks on your own network", "Choose the right tool for a scenario"],
      ("Classic: see the TCP handshake failing = packet capture; inventory which hosts answer = Nmap.", "")) + [
  S("concept", "Conceptual explanation", "Capturing traffic", [
    UL("A protocol analyzer (such as Wireshark) captures and decodes packets with a GUI.", "tcpdump is a command-line capture tool, ideal on servers: tcpdump -i eth0 port 443 -w cap.pcap.",
       "Capture filters limit what is recorded; display filters narrow what you view.", "Capture where the traffic actually passes: on the host, via a SPAN port or a tap."),
    C("must", "Captures can contain sensitive data; handle them under policy.", "")], ""),
  S("technical", "Technical explanation", "Nmap for network management", [
    T(["Use", "Example", "Answers"], ["Host discovery", "nmap -sn 10.20.0.0/24", "Which hosts respond?"], ["Port check", "nmap -p 443 10.20.0.15", "Is the service port open, closed or filtered?"],
      ["Service version", "nmap -sV -p 22,443 10.20.0.15", "Which service and version answers?"]),
    C("tip", "'filtered' usually means a firewall is dropping probes; 'closed' means the host answered but nothing listens.", "Get written authorisation before scanning; many organisations require it even internally.")], ""),
  S("example", "Real-world example", "Handshake never completes", [
    LOG(["$ sudo tcpdump -i eth0 host 10.20.0.15 and port 443", "10.30.4.8.51522 > 10.20.0.15.443: Flags [S]", "10.30.4.8.51522 > 10.20.0.15.443: Flags [S]", "10.30.4.8.51522 > 10.20.0.15.443: Flags [S]"]),
    C("compare", "SYNs leave but no SYN-ACK returns: the server isn't answering or something in the path drops traffic. A port check from the server's own subnet helps locate the block.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "An admin needs to confirm whether TCP 443 on an internal server is open, closed or filtered from a branch subnet. Which tool fits BEST?", ["Nmap", "nslookup", "arp", "ipconfig"], 0,
        ["Correct. It reports port state.", "DNS only.", "ARP cache only.", "Local addressing only."], "Port state.",
        [("Which tool captures packets from the command line on a Linux server?", ["tcpdump", "nslookup", "route", "pathping"], 0, ["Correct.", "DNS.", "Routes.", "Windows path stats."])])], ""),
 ] + tail(["'Nmap is only an attack tool.' Admins use it for inventory and verification on their own networks.", "'A capture anywhere sees everything.' Capture on the path.", "'filtered means closed.' Filtered usually means a firewall drop."],
          ("Always have authorisation before scanning or capturing.", ""), ["Wireshark/protocol analyzers and tcpdump capture packets.", "Nmap discovers hosts and checks ports and services."],
          [("What does an Nmap result of 'filtered' usually mean?", ["A firewall is dropping the probes", "The service is running normally", "The host has no IP address", "The port uses UDP only"], 0, ["Correct.", "That's open.", "Wouldn't be scanned.", "No."]),
           ("Which tool decodes packets in a graphical interface?", ["A protocol analyzer such as Wireshark", "A cable certifier for copper runs", "A toner and probe kit", "A loopback adapter"], 0, ["Correct.", "Copper.", "Copper.", "Ports."]),
           ("Repeated SYNs with no SYN-ACK in a capture indicate:", ["No reply from the server or a drop in the path", "A completed three-way TCP handshake", "DNS resolution succeeded for the host", "A duplex mismatch on the PC"], 0, ["Correct.", "Needs SYN-ACK and ACK.", "Unrelated.", "Unrelated."]),
           ("Why use a SPAN port or tap for captures?", ["To see traffic that passes through the switch", "To power connected devices with PoE", "To increase the uplink's bandwidth", "To assign IP addresses to hosts"], 0, ["Correct.", "No.", "No.", "No."]),
           ("What should an admin have before scanning a network segment?", ["Authorisation to scan it", "A static public IP address", "A Wi-Fi analyzer license", "A copy of the DNS zone file"], 0, ["Correct.", "No.", "No.", "No."])]))

L5 = mk(M, 5, O, "Hardware tools and device show commands", SRC,
 head("The physical toolbox and the CLI", ["Some faults need a tool in your hand: a tester, a toner, a light meter. Others need the device to tell you its state through show commands."],
      ("Expect 'Which tool?' questions and output from common show commands.", ""),
      ["Match hardware tools to tasks", "Interpret common device show commands", "Combine tools in a troubleshooting flow"],
      ("Classic: trace an unlabelled cable to the patch panel = toner and probe.", "")) + [
  S("concept", "Conceptual explanation", "Hardware tools", [
    T(["Tool", "Use"], ["Cable tester", "Continuity and wire map"], ["Cable certifier", "Proves a run meets a category (length, NEXT, loss)"], ["Toner and probe", "Locate a cable's other end"],
      ["Loopback plug", "Test a port by looping its transmit to receive"], ["Optical power meter / light meter", "Measure fiber signal strength"], ["OTDR", "Find fiber faults by distance"],
      ["Wi-Fi analyzer", "View networks, channels and signal"], ["Spectrum analyzer", "View all RF energy including non-Wi-Fi interference"], ["Tap", "Copy traffic for capture"]),
    C("must", "Tester = does it connect; certifier = does it meet the standard.", "")], ""),
  S("technical", "Technical explanation", "Show commands", [
    T(["Command (typical)", "Shows"], ["show interface", "Status, speed, duplex, errors and counters"], ["show mac address-table", "Which MAC is on which port and VLAN"], ["show arp", "IP-to-MAC mappings on the device"],
      ["show route (show ip route)", "The routing table"], ["show vlan", "VLANs and their access ports"], ["show running-config", "Current active configuration"], ["show power (PoE)", "Power budget and per-port draw"],
      ["show cdp/lldp neighbors", "Directly connected devices"]),
    C("tip", "Syntax varies by vendor; know what each kind of command shows.", "")], ""),
  S("example", "Real-world example", "Putting it together", [
    DEMO(("Symptom", "A wall jack doesn't work."), ("Trace", "Toner and probe find the cable at patch panel port 23."), ("Test", "Cable tester shows pair 3-6 open; re-terminate the jack."),
         ("Confirm", "show interface Gi1/0/23 shows up/up at 1 Gbps full duplex with no errors.")), C("compare", "Hardware tool to find and fix; show command to confirm.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A technician must find which patch panel port an unlabelled wall jack connects to. Which tool should be used?", ["A toner and probe", "A loopback plug", "An optical power meter", "A spectrum analyzer"], 0,
        ["Correct.", "Tests a port, not a path.", "Fiber signal.", "RF."], "Trace the cable.",
        [("Which command shows which switch port a device's MAC is learned on?", ["show mac address-table", "show route", "show running-config", "show power"], 0,
          ["Correct.", "Layer 3 routes.", "Configuration.", "PoE."])])], ""),
 ] + tail(["'A cable tester certifies cable.' It checks continuity; certifiers prove standards.", "'Wi-Fi analyzers see all interference.' Use a spectrum analyzer.", "'show running-config shows what's saved.' It shows the active config."],
          ("Confirm every physical fix with a device show command.", ""), ["Tester, certifier, toner, loopback, light meter, OTDR, Wi-Fi/spectrum analyzers, tap.", "show interface, mac address-table, arp, route, vlan, running-config, power, neighbors."],
          [("Which tool proves a new cable run meets Cat 6A specifications?", ["A cable certifier", "A basic continuity tester", "A toner and probe", "A loopback plug"], 0, ["Correct.", "Continuity only.", "Tracing.", "Port testing."]),
           ("Which command shows directly connected neighbour devices?", ["show lldp neighbors", "show route", "show vlan", "show arp"], 0, ["Correct.", "Routes.", "VLANs.", "IP-to-MAC."]),
           ("A switch port's status is unknown and no device is handy. Which tool tests the port itself?", ["A loopback plug", "A toner and probe", "An OTDR", "A Wi-Fi analyzer"], 0, ["Correct.", "Tracing.", "Fiber.", "Wireless."]),
           ("Which command shows the PoE budget and per-port power draw?", ["show power inline", "show mac address-table dynamic", "show ip route summary", "show vlan brief"], 0, ["Correct.", "MACs.", "Routes.", "VLANs."]),
           ("Which tool measures received light on a fiber link?", ["An optical power meter", "A cable certifier for copper", "A toner and probe", "A spectrum analyzer"], 0, ["Correct.", "Copper.", "Copper.", "RF."])], "Module 20 complete. You've finished the Network+ Academy."))

LESSONS = [L1, L2, L3, L4, L5]
