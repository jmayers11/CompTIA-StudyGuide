from lib import *

SRC = ["CompTIA Network+ N10-009 exam objectives (1.4)", "IANA Service Name and Transport Protocol Port Number Registry", "RFC 9293 (TCP), RFC 768 (UDP), RFC 792 (ICMP)"]

def lesson(n, title, slides, minutes=25):
    return {"id": f"n10-m03-l{n}", "module": "m03", "n": n, "obj": ["1.4"], "title": title, "minutes": minutes, "sources": SRC, "slides": slides}

def std(intro_title, intro_p, real, objectives, exam):
    return [S("intro", "Introduction", intro_title, [P(intro_p), C("real", real[0], real[1])], ""),
            S("objectives", "Learning objectives", "By the end of this lesson you can", [UL(*objectives), C("exam", exam[0], exam[1])], "")]

L1 = lesson(1, "TCP, UDP and ICMP", std("Three ways to send", "Almost everything on an IP network rides on one of three protocols: TCP for reliable conversations, UDP for fast fire-and-forget messages, and ICMP for network control messages such as ping.",
    ("Knowing which one a service uses tells you what a firewall rule needs and what can go wrong.", "A rule for 'DNS on TCP 53' alone will miss most DNS queries, which use UDP."),
    ["Compare TCP and UDP", "Describe the TCP three-way handshake", "Explain what ICMP is used for", "Pick TCP or UDP for a given service"],
    ("Expect questions on connection-oriented vs. connectionless, the handshake order, and which protocol ping uses.", "")) + [
  S("concept", "Conceptual explanation", "TCP versus UDP", [
    T(["", "TCP", "UDP"],
      ["Connection", "Connection-oriented (handshake first)", "Connectionless"],
      ["Reliability", "Acknowledgements, retransmission, ordering", "None built in"],
      ["Overhead", "Higher", "Lower"],
      ["Typical uses", "Web, email, file transfer, SSH, RDP", "DNS queries, DHCP, TFTP, SNMP, syslog, VoIP media, streaming"]),
    C("must", "TCP three-way handshake: SYN, SYN-ACK, ACK.", "Connections close with FIN exchanges, or are aborted with RST.")], ""),
  S("technical", "Technical explanation", "ICMP: the network's messenger", [
    UL("ICMP carries control and error messages; it has no ports.", "ping sends ICMP echo request and expects echo reply.",
       "Routers send ICMP 'time exceeded' when TTL hits zero (used by traceroute) and 'destination unreachable' when they can't deliver.",
       "Blocking all ICMP can break path MTU discovery and makes troubleshooting harder."),
    C("compare", "A failed ping doesn't always mean a host is down; a firewall may simply block ICMP.", "Test the actual service port too.")], ""),
  S("example", "Real-world example", "Reading the handshake in a capture", [
    DEMO(("SYN", "The client sends a segment with the SYN flag to TCP 443 on the server."),
         ("SYN-ACK", "The server replies with SYN and ACK set: it's listening."),
         ("ACK", "The client acknowledges; the connection is open and TLS begins."),
         ("No reply", "If SYNs repeat with no SYN-ACK, the port is filtered or the server isn't listening. If the server replies RST, the port is closed.")),
    C("tip", "Repeated SYNs with no answer usually means a firewall is silently dropping; an immediate RST means nothing is listening.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A capture shows a client sending SYN to TCP 3389 three times with no reply at all. What is the MOST likely explanation?",
        ["A firewall is dropping traffic to TCP 3389", "The server answered with RST to close the port", "The handshake finished and RDP has started", "The client is using UDP, so no reply is expected"], 0,
        ["Correct. Silent drops cause repeated SYNs with no response.", "A RST would appear in the capture.", "A finished handshake needs SYN-ACK and ACK.", "The capture shows TCP SYNs."],
        "What would a closed port send back?",
        [("Which protocol does ping use?", ["ICMP", "UDP", "TCP", "ARP"], 0,
          ["Correct. ping uses ICMP echo request and reply.", "ping doesn't use UDP.", "ping doesn't use TCP.", "ARP resolves MAC addresses."])])], ""),
  S("misconceptions", "Common misconceptions", "Watch out for these", [
    UL("'UDP is never used for important traffic.' DNS and DHCP depend on it.", "'If ping fails, the server is down.' ICMP may just be blocked.", "'ICMP uses port 0.' ICMP has types and codes, not ports."),
    C("mistake", "DNS uses UDP 53 for most queries and TCP 53 for zone transfers and large responses.", "")], ""),
  S("summary", "Lesson summary", "Key points", [UL("TCP: connection-oriented, reliable, SYN/SYN-ACK/ACK.", "UDP: connectionless, low overhead.", "ICMP: control messages; ping and traceroute rely on it.")], ""),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("What is the correct order of the TCP three-way handshake?", ["SYN, SYN-ACK, ACK", "SYN, ACK, FIN", "ACK, SYN, SYN-ACK", "SYN, RST, ACK"], 0,
          ["Correct.", "FIN closes connections.", "The client starts with SYN.", "RST aborts a connection."]),
       AQ("Which service normally uses UDP?", ["DHCP", "SSH", "HTTPS", "RDP"], 0,
          ["Correct. DHCP uses UDP 67/68.", "SSH uses TCP 22.", "HTTPS uses TCP 443.", "RDP uses TCP 3389 (it can also use UDP for media)."]),
       AQ("Why might a technician avoid blocking all ICMP on a network?", ["It breaks useful diagnostics and path MTU discovery", "It stops TCP handshakes from completing at all", "It disables DHCP address assignment", "It turns off VLAN tagging on trunks"], 0,
          ["Correct. ICMP carries error and diagnostic messages.", "TCP handshakes don't use ICMP.", "DHCP uses UDP.", "VLAN tagging is layer 2."]),
       AQ("A server replies to a SYN with RST. What does this indicate?", ["Nothing is listening on that port", "The connection is now fully open", "A firewall dropped the packet silently", "The client must switch to UDP"], 0,
          ["Correct. RST means the port is closed.", "An open connection needs SYN-ACK.", "Silent drops give no reply.", "RST doesn't request UDP."]),
       AQ("Which protocol provides acknowledgements and retransmission?", ["TCP", "UDP", "ICMP", "GRE"], 0,
          ["Correct.", "UDP doesn't acknowledge.", "ICMP carries control messages.", "GRE is a tunnelling protocol without reliability."]))], "")
])

L2 = lesson(2, "File, remote access and mail protocols", std("Moving files, managing hosts, sending mail", "This lesson covers the ports you'll configure in firewalls almost daily: FTP, SFTP, TFTP, SSH, Telnet, RDP and the mail protocols SMTP and SMTPS.",
    ("Secure replacements are a recurring exam theme: Telnet is replaced by SSH, FTP by SFTP, plain SMTP submission by SMTPS.", ""),
    ["Recall the ports for FTP, SFTP, TFTP, SSH, Telnet, RDP, SMTP and SMTPS", "Choose the secure alternative to an insecure protocol", "Explain where each protocol is typically used"],
    ("Port-number questions are short but frequent. Know them cold.", "")) + [
  S("concept", "Conceptual explanation", "Port table", [
    T(["Protocol", "Port", "Transport", "Notes"],
      ["FTP", "20 (data), 21 (control)", "TCP", "Cleartext credentials and data"],
      ["SFTP", "22", "TCP", "File transfer over SSH; encrypted"],
      ["SSH", "22", "TCP", "Encrypted remote command line"],
      ["Telnet", "23", "TCP", "Cleartext remote command line; avoid"],
      ["TFTP", "69", "UDP", "No authentication; used for firmware/configs and PXE"],
      ["SMTP", "25", "TCP", "Server-to-server mail transfer"],
      ["SMTPS", "587", "TCP", "Secure mail submission (as listed in the N10-009 objectives)"],
      ["RDP", "3389", "TCP", "Windows remote desktop"]),
    C("must", "SSH and SFTP share port 22.", "A firewall rule for 22 allows both.")], ""),
  S("technical", "Technical explanation", "Secure versus insecure pairs", [
    T(["Insecure", "Secure alternative", "Why"],
      ["Telnet (23)", "SSH (22)", "Telnet sends passwords in cleartext"],
      ["FTP (20/21)", "SFTP (22) or FTPS", "FTP sends credentials and files in cleartext"],
      ["SMTP (25) for client submission", "SMTPS / submission (587) with TLS", "Protects credentials and messages"],
      ["TFTP (69)", "SFTP/SCP where possible", "TFTP has no authentication at all"]),
    C("mistake", "SFTP is not FTP with TLS; it runs over SSH. FTP with TLS is called FTPS.", "")], ""),
  S("example", "Real-world example", "Hardening a switch's management", [
    DEMO(("Finding", "An audit shows switches accept Telnet on port 23."), ("Change", "Generate SSH keys, enable SSH on 22 and disable Telnet."),
         ("Firmware", "Firmware uploads use TFTP from a jump host; the team restricts TFTP to the management VLAN only."), ("Verify", "A port scan from a user VLAN now shows 23 and 69 closed.")),
    C("tip", "When asked to 'securely manage' a device from the command line, the answer is SSH.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A firewall must allow administrators to manage Linux servers securely from the command line and copy files to them. Which single port should be opened?",
        ["TCP 22", "TCP 23", "TCP 21", "UDP 69"], 0,
        ["Correct. SSH and SFTP both use TCP 22.", "Telnet is insecure and doesn't copy files.", "FTP control is cleartext.", "TFTP has no authentication."],
        "Which protocol covers both secure shell and secure file transfer?",
        [("Which protocol and port would a network device most likely use to download firmware with no authentication?", ["TFTP on UDP 69", "SFTP on TCP 22", "FTP on TCP 21", "RDP on TCP 3389"], 0,
          ["Correct. TFTP is simple and unauthenticated.", "SFTP requires authentication.", "FTP requires a login.", "RDP is remote desktop."])])], ""),
  S("misconceptions", "Common misconceptions", "Watch out for these", [
    UL("'FTP uses one port.' It uses 21 for control and 20 for data (in active mode).", "'TFTP is just a faster FTP.' It has no authentication and uses UDP.", "'RDP is safe to expose to the internet.' It should sit behind a VPN or gateway."),
    C("mistake", "Port 25 is SMTP; 587 is the secure submission port listed for SMTPS on the exam objectives.", "")], ""),
  S("summary", "Lesson summary", "Key points", [UL("FTP 20/21, SSH/SFTP 22, Telnet 23, SMTP 25, TFTP 69 (UDP), SMTPS 587, RDP 3389.", "Prefer SSH over Telnet and SFTP over FTP.")], ""),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which port does Telnet use?", ["23", "22", "21", "25"], 0, ["Correct.", "22 is SSH.", "21 is FTP control.", "25 is SMTP."]),
       AQ("Which protocol is the secure replacement for Telnet?", ["SSH", "SNMP", "TFTP", "SMTP"], 0, ["Correct.", "SNMP is for monitoring.", "TFTP is unauthenticated.", "SMTP is mail."]),
       AQ("Which port should be allowed for remote desktop to Windows servers?", ["3389", "1433", "5060", "445"], 0, ["Correct.", "1433 is SQL Server.", "5060 is SIP.", "445 is SMB."]),
       AQ("Which protocol uses UDP 69?", ["TFTP", "FTP", "SFTP", "SSH"], 0, ["Correct.", "FTP uses TCP 20/21.", "SFTP uses TCP 22.", "SSH uses TCP 22."]),
       AQ("Which port carries server-to-server email transfer?", ["25", "587", "443", "123"], 0, ["Correct. SMTP between mail servers uses 25.", "587 is for client submission.", "443 is HTTPS.", "123 is NTP."]))], "")
])

L3 = lesson(3, "Infrastructure protocols: DNS, DHCP, NTP, SNMP, syslog", std("The services that keep a network running", "Users never think about DNS, DHCP, NTP, SNMP or syslog until they break. Then nothing works, clocks drift, or monitoring goes blind.",
    ("Most of these use UDP, which matters when writing firewall rules.", ""),
    ["Recall ports for DNS, DHCP, NTP, SNMP and syslog", "Describe what each service does", "Recognise symptoms when each one fails"],
    ("Questions mix port recall with 'which service is failing' scenarios.", "")) + [
  S("concept", "Conceptual explanation", "Port table", [
    T(["Service", "Port", "Transport", "Job"],
      ["DNS", "53", "UDP (TCP for zone transfers/large replies)", "Name to address resolution"],
      ["DHCP", "67 (server), 68 (client)", "UDP", "Automatic IP configuration"],
      ["NTP", "123", "UDP", "Clock synchronisation"],
      ["SNMP", "161 (queries), 162 (traps)", "UDP", "Device monitoring and management"],
      ["Syslog", "514", "UDP (TCP also possible)", "Sending log messages to a collector"]),
    C("must", "SNMP: managers poll agents on 161; agents send traps to managers on 162.", "")], ""),
  S("technical", "Technical explanation", "What failure looks like", [
    T(["Service down", "Typical symptom"],
      ["DHCP", "Clients get 169.254.x.x (APIPA) addresses"],
      ["DNS", "Ping by IP works, but names don't resolve"],
      ["NTP", "Log timestamps disagree; Kerberos logins fail when clocks drift too far"],
      ["SNMP", "Monitoring shows devices as unknown or stale"],
      ["Syslog", "Central log collector stops receiving events from devices"]),
    C("tip", "'Works by IP, fails by name' is the classic DNS symptom.", "")], ""),
  S("example", "Real-world example", "Monday morning outage", [
    DEMO(("Symptom", "Users can reach 10.0.5.20 directly but not intranet.example.local."), ("Check", "nslookup intranet.example.local times out against the internal DNS server."),
         ("Cause", "A firewall change over the weekend blocked UDP 53 from the user VLAN to the DNS server."), ("Fix", "Allow UDP and TCP 53 to the DNS server; resolution returns.")), C("remember", "Allow both UDP and TCP 53 for DNS.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Several new laptops show 169.254.x.x addresses after joining a VLAN. Which service is MOST likely unavailable to them?",
        ["DHCP", "DNS", "NTP", "SNMP"], 0,
        ["Correct. APIPA addresses mean no DHCP lease was received.", "DNS failure doesn't change the IP address.", "NTP affects time, not addressing.", "SNMP is monitoring."],
        "Which service hands out IP addresses?",
        [("A monitoring server must receive unsolicited alerts from switches. Which port must be open to the monitoring server?", ["UDP 162", "UDP 161", "UDP 514", "UDP 123"], 0,
          ["Correct. SNMP traps go to the manager on 162.", "161 is where agents receive queries.", "514 is syslog.", "123 is NTP."])])], ""),
  S("misconceptions", "Common misconceptions", "Watch out for these", [
    UL("'DNS is TCP only.' Most queries are UDP.", "'Syslog and SNMP traps are the same.' Both push events, but they're different protocols and ports.", "'Time doesn't matter on a network.' Authentication, logs and certificates all depend on accurate clocks."),
    C("mistake", "DHCP server port 67, client port 68.", "")], ""),
  S("summary", "Lesson summary", "Key points", [UL("DNS 53, DHCP 67/68, NTP 123, SNMP 161/162, syslog 514.", "APIPA = DHCP failure; IP works but names don't = DNS failure.")], ""),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which port does NTP use?", ["UDP 123", "UDP 69", "UDP 161", "TCP 389"], 0, ["Correct.", "69 is TFTP.", "161 is SNMP.", "389 is LDAP."]),
       AQ("Which port does a syslog collector normally listen on?", ["514", "445", "636", "162"], 0, ["Correct.", "445 is SMB.", "636 is LDAPS.", "162 is SNMP traps."]),
       AQ("Users can reach servers by IP address but not by name. Which service should be checked FIRST?", ["DNS", "DHCP", "NTP", "Syslog"], 0, ["Correct.", "They have working addresses, so DHCP worked.", "Time doesn't affect name lookup.", "Syslog only carries logs."]),
       AQ("When does DNS use TCP instead of UDP?", ["For zone transfers and large responses", "For every query from a Windows client", "Only when the client uses IPv6", "Only when DNSSEC is disabled"], 0,
          ["Correct.", "Most client queries use UDP.", "IPv6 doesn't force TCP.", "DNSSEC can make responses larger, which may need TCP, but disabling it doesn't."]),
       AQ("Which ports does DHCP use?", ["UDP 67 and 68", "TCP 67 and 68", "UDP 53 and 123", "TCP 20 and 21"], 0, ["Correct.", "DHCP uses UDP.", "53 is DNS and 123 is NTP.", "20/21 are FTP."]))], "")
])

L4 = lesson(4, "Directory, database, voice and web ports", std("The application ports you'll see in rules", "Firewall rule reviews are full of these: HTTP and HTTPS, LDAP and LDAPS, SMB, SQL Server and SIP.",
    ("Many of these also have secure versions on different ports, which shows up often in exam questions.", ""),
    ["Recall ports for HTTP, HTTPS, LDAP, LDAPS, SMB, SQL Server and SIP", "Choose the secure version of a protocol", "Spot risky exposures in a rule set"],
    ("Expect 'which port should be allowed' questions and 'which protocol is insecure here' questions.", "")) + [
  S("concept", "Conceptual explanation", "Port table", [
    T(["Protocol", "Port", "Notes"],
      ["HTTP", "TCP 80", "Unencrypted web"], ["HTTPS", "TCP 443", "Web over TLS"],
      ["LDAP", "389", "Directory queries; cleartext unless upgraded"], ["LDAPS", "636", "LDAP over TLS"],
      ["SMB", "TCP 445", "Windows file and printer sharing"], ["SQL Server", "TCP 1433", "Microsoft SQL Server database"],
      ["SIP", "5060 (unencrypted), 5061 (TLS)", "VoIP call signalling"]),
    C("must", "Secure pairs: HTTP 80 / HTTPS 443, LDAP 389 / LDAPS 636, SIP 5060 / 5061.", "")], ""),
  S("technical", "Technical explanation", "Exposure risks", [
    UL("SMB (445) should never be exposed to the internet; it has a long history of serious vulnerabilities.", "Databases (1433) should only be reachable from the application servers that use them.",
       "LDAP over 389 can expose directory credentials; prefer LDAPS on 636.", "SIP signals calls; the voice media itself usually flows over RTP on a range of UDP ports."),
    C("tip", "In a rule review, look for internal-only services (445, 1433, 389) allowed from 'any'.", "")], ""),
  S("example", "Real-world example", "A rule review", [
    DEMO(("Rule 1", "Allow any -> web server TCP 443: expected."), ("Rule 2", "Allow any -> file server TCP 445: high risk; SMB exposed to the internet."),
         ("Rule 3", "Allow app servers -> DB TCP 1433: expected and well scoped."), ("Rule 4", "Allow phones -> call manager 5061: secure SIP; expected.")),
    C("remember", "Least privilege applies to ports: only allow what a defined source needs.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "An application authenticates users against the directory, and the security team requires encrypted directory traffic. Which port should be allowed to the domain controllers?",
        ["TCP 636", "TCP 389", "TCP 445", "TCP 1433"], 0,
        ["Correct. LDAPS uses 636.", "389 is plain LDAP.", "445 is SMB.", "1433 is SQL Server."], "Which is the secure directory port?",
        [("Which port carries encrypted SIP signalling?", ["5061", "5060", "3389", "443"], 0, ["Correct.", "5060 is unencrypted SIP.", "3389 is RDP.", "443 is HTTPS."])])], ""),
  S("misconceptions", "Common misconceptions", "Watch out for these", [
    UL("'SIP carries the voice audio.' SIP sets up calls; RTP carries audio.", "'Port 443 always means a website.' Many apps and tunnels use 443.", "'SMB is safe inside the network.' It still needs patching and segmentation."),
    C("mistake", "LDAPS is 636; don't confuse it with 389.", "")], ""),
  S("summary", "Lesson summary", "Key points", [UL("HTTP 80, HTTPS 443, LDAP 389, LDAPS 636, SMB 445, SQL Server 1433, SIP 5060/5061.", "Never expose SMB or databases to the internet.")], ""),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which port does Microsoft SQL Server use by default?", ["1433", "3389", "445", "636"], 0, ["Correct.", "3389 is RDP.", "445 is SMB.", "636 is LDAPS."]),
       AQ("Which port does SMB use?", ["445", "443", "389", "514"], 0, ["Correct.", "443 is HTTPS.", "389 is LDAP.", "514 is syslog."]),
       AQ("Which port carries unencrypted web traffic?", ["80", "443", "8443", "636"], 0, ["Correct.", "443 is HTTPS.", "8443 is a common alternate HTTPS port, not listed on the exam.", "636 is LDAPS."]),
       AQ("Which rule is the BIGGEST risk?", ["Allow any to file server on TCP 445", "Allow any to web server on TCP 443", "Allow app servers to DB on TCP 1433", "Allow phones to call server on 5061"], 0,
          ["Correct. Exposing SMB to any source is high risk.", "Public HTTPS to a web server is expected.", "This is properly scoped.", "Secure SIP from phones is expected."]),
       AQ("Which protocol is used for directory lookups without encryption?", ["LDAP", "LDAPS", "HTTPS", "SFTP"], 0, ["Correct.", "LDAPS is encrypted.", "HTTPS is web.", "SFTP is file transfer."]))], "")
])

L5 = lesson(5, "GRE, IPSec and traffic types", std("Tunnels and who receives a packet", "The last part of objective 1.4 covers two tunnelling protocols, GRE and IPSec, and the four traffic types: unicast, multicast, anycast and broadcast.",
    ("Site-to-site VPNs often combine both: GRE to carry routing traffic, IPSec to encrypt it.", ""),
    ["Describe GRE and IPSec and how they differ", "Explain AH, ESP and IKE", "Compare unicast, multicast, anycast and broadcast"],
    ("Expect questions like 'which IPSec component encrypts' and 'which traffic type reaches the nearest server'.", "")) + [
  S("concept", "Conceptual explanation", "GRE and IPSec", [
    T(["", "GRE", "IPSec"], ["Purpose", "Encapsulates other packets in a tunnel", "Authenticates and encrypts IP traffic"], ["Encryption", "None", "Yes, with ESP"],
      ["Carries multicast/routing protocols", "Yes", "Not natively in basic policy-based tunnels"], ["IP protocol", "47", "AH 51, ESP 50; IKE on UDP 500"]),
    C("must", "IPSec parts: IKE negotiates keys; AH provides integrity and authentication only; ESP provides encryption (and integrity).", "If the question asks which part encrypts, the answer is ESP.")], ""),
  S("technical", "Technical explanation", "Traffic types", [
    T(["Type", "Delivered to", "Example"], ["Unicast", "One specific host", "Browsing a website"], ["Multicast", "A group of subscribed hosts", "IPTV streams, some routing protocol updates"],
      ["Anycast", "The nearest of several hosts sharing an address", "Public DNS resolvers, CDN edges"], ["Broadcast", "Every host in the local network", "ARP requests, DHCP discover"]),
    C("compare", "IPv6 has no broadcast; it uses multicast instead.", "")], ""),
  S("example", "Real-world example", "Branch VPN with routing", [
    DEMO(("Need", "Two offices must share routes dynamically and keep traffic private."), ("GRE", "A GRE tunnel carries OSPF multicast updates between the routers."),
         ("IPSec", "The GRE tunnel runs inside IPSec with ESP, so everything is encrypted."), ("Result", "Dynamic routing works and traffic is protected.")), C("tip", "GRE alone is not secure; pair it with IPSec.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which IPSec component provides confidentiality by encrypting the payload?", ["Encapsulating Security Payload", "Authentication Header", "Internet Key Exchange", "Generic Routing Encapsulation"], 0,
        ["Correct. ESP encrypts.", "AH provides integrity and authentication only.", "IKE negotiates keys.", "GRE is a separate, unencrypted tunnel."], "Which part's name mentions security of the payload?",
        [("A DNS provider announces the same IP address from many sites so users reach the closest one. Which traffic type is this?", ["Anycast", "Multicast", "Broadcast", "Unicast"], 0,
          ["Correct.", "Multicast goes to a group.", "Broadcast goes to all local hosts.", "Unicast goes to one fixed host."])])], ""),
  S("misconceptions", "Common misconceptions", "Watch out for these", [
    UL("'GRE encrypts traffic.' It doesn't.", "'Broadcasts cross routers.' Routers don't forward broadcasts by default.", "'AH encrypts.' AH only authenticates and checks integrity."),
    C("mistake", "IPv6 has no broadcast traffic type.", "")], ""),
  S("summary", "Lesson summary", "Key points", [UL("GRE tunnels, IPSec secures (IKE negotiates, AH authenticates, ESP encrypts).", "Unicast one, multicast group, anycast nearest, broadcast all local.")], "Module 3 complete."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which protocol creates tunnels but provides no encryption?", ["GRE", "ESP", "IKE", "TLS"], 0, ["Correct.", "ESP encrypts.", "IKE negotiates keys.", "TLS encrypts."]),
       AQ("Which IPSec component negotiates security associations and keys?", ["IKE", "AH", "ESP", "GRE"], 0, ["Correct.", "AH authenticates packets.", "ESP encrypts packets.", "GRE isn't part of IPSec."]),
       AQ("A DHCP discover message is sent to every host on the local network. Which traffic type is it?", ["Broadcast", "Multicast", "Anycast", "Unicast"], 0, ["Correct.", "Multicast targets a group.", "Anycast targets the nearest.", "Unicast targets one host."]),
       AQ("Which traffic type sends one stream to many subscribed receivers efficiently?", ["Multicast", "Broadcast", "Anycast", "Unicast"], 0, ["Correct.", "Broadcast hits every local host.", "Anycast picks one nearest host.", "Unicast needs one copy per receiver."]),
       AQ("Which IPSec component authenticates packets but does NOT encrypt them?", ["AH", "ESP", "IKE", "SSL"], 0, ["Correct.", "ESP encrypts.", "IKE negotiates.", "SSL isn't part of IPSec."]))], "")
])

LESSONS = [L1, L2, L3, L4, L5]
