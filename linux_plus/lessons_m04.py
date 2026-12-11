from lxlib import *

SRC = ["CompTIA Linux+ XK0-006 exam objectives (1.4)", "nmcli(1), netplan(5), nsswitch.conf(5) and resolv.conf(5) man pages", "iproute2 (ip-address, ip-route) documentation"]
M = "m04"; O = ["1.4"]

L1 = mk(M, 1, O, "Name resolution files", SRC,
 head("How a Linux host finds names", ["When a program asks for 'db01', Linux checks a sequence of sources set by nsswitch.conf: usually /etc/hosts first, then DNS servers from resolv.conf. Most 'network' problems are really name problems."],
      ("Expect: which file controls lookup order, DNS servers or local overrides.", ""),
      ["Explain /etc/hosts, /etc/resolv.conf and /etc/nsswitch.conf", "Understand systemd-resolved's role", "Troubleshoot name resolution order"],
      ("Classic: local override for one name = /etc/hosts; lookup order = nsswitch.conf.", "")) + [
  S("concept", "Conceptual explanation", "Three files", [
    T(["File", "Purpose", "Example line"], ["/etc/hosts", "Static name-to-IP mappings", "10.0.5.20  db01 db01.corp.local"], ["/etc/resolv.conf", "DNS servers and search domains", "nameserver 10.0.0.53 / search corp.local"],
      ["/etc/nsswitch.conf", "Order of lookup sources", "hosts: files dns"]),
    C("must", "On systemd-resolved systems, resolv.conf often points to 127.0.0.53; use resolvectl status to see real DNS servers.", "")], ""),
  S("technical", "Technical explanation", "Testing", [
    UL("getent hosts db01 follows nsswitch order, like applications do.", "dig or nslookup query DNS directly and bypass /etc/hosts.", "resolvectl query db01 tests systemd-resolved.", "hostnamectl sets the system hostname."),
    C("tip", "If getent and dig disagree, check /etc/hosts for an old override.", "")], ""),
  S("example", "Real-world example", "The stale override", [
    LOG("$ getent hosts app01", "10.0.9.15  app01", "$ dig +short app01.corp.local", "10.0.12.40", "$ grep app01 /etc/hosts", "10.0.9.15  app01   # temp test 2024",
        "-> remove the stale line; getent now returns 10.0.12.40"),
    C("compare", "Applications used /etc/hosts first; DNS had the correct new address.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "An app reaches an old IP for a server, but dig shows the new one. What is the MOST likely cause?", ["A stale entry in /etc/hosts checked before DNS", "The DNS server has the wrong A record", "The default route points to the wrong gateway", "The NIC is negotiating at half duplex"], 0,
        ["Correct.", "dig shows DNS is correct.", "Routing wouldn't change the resolved address.", "Duplex doesn't affect name lookups."], "Which source wins?",
        [("Which command resolves a name the same way most applications do?", ["getent hosts <name>", "dig <name>", "nslookup <name>", "ping -n <name>"], 0,
          ["Correct; it follows nsswitch.conf.", "Queries DNS only.", "Queries DNS only.", "-n skips name resolution of replies."])])], ""),
 ] + tail(["'dig shows what apps see.' It bypasses /etc/hosts.", "'resolv.conf always lists real DNS servers.' It may point to a local stub.", "'nsswitch only affects users.' It sets host lookup order too."],
          ("Compare getent with dig when names resolve unexpectedly.", ""), ["/etc/hosts, resolv.conf, nsswitch.conf.", "getent for app-style lookups; dig for DNS.", "resolvectl for systemd-resolved."],
          [("Which file sets the DNS search domain?", ["/etc/resolv.conf", "/etc/hostname", "/etc/services", "/etc/networks"], 0,
            ["Correct.", "Holds the hostname only.", "Maps service names to ports.", "Rarely used network names."]),
           ("'hosts: files dns' in nsswitch.conf means:", ["Check /etc/hosts, then DNS", "Check DNS, then /etc/hosts", "Use DNS only", "Use /etc/hosts only"], 0,
            ["Correct.", "Order is reversed.", "files is listed first.", "dns is also listed."]),
           ("Which command shows the DNS servers systemd-resolved is really using?", ["resolvectl status", "cat /etc/hostname", "ip link show", "ss -tulpn"], 0,
            ["Correct.", "Hostname only.", "Interface state.", "Listening sockets."]),
           ("Which command changes the system hostname persistently?", ["hostnamectl set-hostname web02", "hostname -t web02", "echo web02 > /etc/hosts", "nmcli con hostname web02"], 0,
            ["Correct.", "No -t option for this.", "Overwrites the hosts file.", "Not the hostname setting."]),
           ("Why might resolv.conf show nameserver 127.0.0.53?", ["systemd-resolved runs a local stub resolver", "DNS is broken and needs a reboot", "The host is its own authoritative DNS", "IPv6 is disabled on the host"], 0,
            ["Correct.", "It's normal on such systems.", "It's a forwarding stub.", "IPv6 settings don't change the stub address."])]))

L2 = mk(M, 2, O, "NetworkManager and Netplan", SRC,
 head("Configuring interfaces that stay configured", ["Commands like 'ip addr add' change settings only until reboot. Persistent configuration lives in NetworkManager profiles (RHEL family, many desktops) or Netplan YAML (Ubuntu)."],
      ("Expect nmcli and netplan commands for static IPs and safe changes.", ""),
      ["Configure static addresses with nmcli", "Use Netplan apply, try and status", "Distinguish temporary from persistent changes"],
      ("Classic: remote change with rollback = netplan try.", "")) + [
  S("concept", "Conceptual explanation", "Two managers", [
    T(["Tool", "Config location", "Key commands"], ["NetworkManager", "/etc/NetworkManager/system-connections/", "nmcli con show / mod / up / down"], ["Netplan", "/etc/netplan/*.yaml", "netplan try / apply / status"],
      ["iproute2 (ip)", "Runtime only", "ip addr, ip link, ip route"]),
    C("must", "Netplan renders config for systemd-networkd or NetworkManager; edit the YAML, not the rendered files.", "")], ""),
  S("technical", "Technical explanation", "Static address examples", [
    LOG("# nmcli con mod ens192 ipv4.method manual ipv4.addresses 10.0.0.5/24 ipv4.gateway 10.0.0.1 ipv4.dns 10.0.0.53", "# nmcli con up ens192",
        "--- /etc/netplan/50-cloud.yaml ---", "network:", "  ethernets:", "    ens3:", "      addresses: [10.0.0.5/24]", "      routes: [{to: default, via: 10.0.0.1}]",
        "      nameservers: {addresses: [10.0.0.53]}", "# netplan try"),
    C("tip", "YAML indentation matters; netplan try reverts if you can't confirm.", "")], ""),
  S("example", "Real-world example", "Changing the gateway over SSH", [
    DEMO(("Risk", "A wrong gateway cuts off the SSH session."), ("Netplan", "netplan try applies and waits 120 seconds for confirmation."),
         ("Mistake", "The new gateway is wrong; the session freezes."), ("Recovery", "No confirmation arrives, so Netplan rolls back automatically.")), C("compare", "netplan apply would have left the server unreachable.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "An admin runs 'ip addr add 10.0.0.9/24 dev ens192' and the address disappears after reboot. Why?", ["ip changes are runtime-only", "The address conflicts with DHCP", "The interface name changed", "NetworkManager was uninstalled"], 0,
        ["Correct. Persist it with nmcli or Netplan.", "A conflict wouldn't remove it at reboot.", "Not indicated.", "Not indicated."], "Runtime vs. persistent.",
        [("Which command shows NetworkManager connection profiles?", ["nmcli con show", "ip route show", "netplan generate", "ethtool -i"], 0,
          ["Correct.", "Routing table.", "Renders Netplan config.", "NIC driver info."])])], ""),
 ] + tail(["'ip addr add is permanent.' It isn't.", "'netplan apply has a safety net.' netplan try does.", "'Edit the generated networkd files.' Edit the YAML."],
          ("Make remote network changes with a rollback path.", ""), ["nmcli con mod/up for NetworkManager.", "netplan try/apply/status.", "ip for runtime changes and checks."],
          [("Where are Netplan configuration files stored?", ["/etc/netplan/", "/etc/sysconfig/network/", "/etc/NetworkManager/conf.d/ only", "/var/lib/netplan/"], 0,
            ["Correct.", "Older RHEL/SUSE layout.", "NetworkManager settings.", "Not the source config."]),
           ("Which nmcli setting makes a connection use a static address?", ["ipv4.method manual", "ipv4.method auto", "ipv4.never-default yes", "connection.autoconnect no"], 0,
            ["Correct.", "auto means DHCP.", "Prevents using it as default route.", "Stops it starting automatically."]),
           ("Which command shows Netplan's current state for interfaces?", ["netplan status", "netplan try --status", "nmcli dev status only", "ip -s link"], 0,
            ["Correct.", "Not a valid flag.", "NetworkManager's view, not Netplan's.", "Link statistics."]),
           ("Which command brings a NetworkManager profile down?", ["nmcli con down <name>", "nmcli dev delete <name>", "ip link set dev up", "netplan down <name>"], 0,
            ["Correct.", "Deletes software devices.", "Brings a link up, without a device name.", "Not a Netplan command."]),
           ("Why does Netplan YAML need careful indentation?", ["Indentation defines structure; mistakes break parsing", "Indentation sets the priority of each interface", "Indentation controls the order DNS servers are used", "Indentation is ignored once netplan apply runs"], 0,
            ["Correct.", "It doesn't.", "It doesn't.", "It isn't ignored."])]))

L3 = mk(M, 3, O, "Network tools for admins", SRC,
 head("Checking what the network is doing", ["A handful of tools answer most questions: which addresses and routes are set, what's listening, whether a port answers, and what the link negotiated."],
      ("Expect: pick the tool for a check.", ""),
      ["Use ip for addresses, links and routes", "Use ss to see listening sockets", "Test services with curl, dig and ethtool"],
      ("Classic: what's listening on port 443 = ss -tlnp.", "")) + [
  S("concept", "Conceptual explanation", "Tool map", [
    T(["Question", "Tool"], ["What IPs are set?", "ip address"], ["Is the link up?", "ip link, ethtool"], ["What's the default route?", "ip route"], ["What's listening?", "ss -tulpn"],
      ["Does the web service answer?", "curl -I https://host"], ["What does DNS return?", "dig, nslookup"], ["What's the neighbour's MAC?", "ip neigh (or arp -n)"], ["What path do packets take?", "traceroute / tracepath"]),
    C("must", "netstat and ifconfig are legacy; ip and ss are their replacements.", "")], ""),
  S("technical", "Technical explanation", "Reading ss output", [
    LOG("$ ss -tulpn", "Netid State  Local Address:Port  Process", "tcp   LISTEN 0.0.0.0:22          users:((\"sshd\",pid=812))", "tcp   LISTEN 127.0.0.1:5432      users:((\"postgres\",pid=990))", "tcp   LISTEN [::]:443            users:((\"nginx\",pid=1201))"),
    C("tip", "127.0.0.1 means local only; 0.0.0.0 or [::] means all addresses.", "")], ""),
  S("example", "Real-world example", "The app can't reach the database", [
    DEMO(("Check", "On the DB host, ss shows postgres listening on 127.0.0.1:5432 only."), ("Cause", "It isn't listening on the network interface."),
         ("Fix", "Set listen_addresses in postgresql.conf and restart; open the firewall for the app server only."), ("Verify", "From the app server: nc -zv db01 5432 succeeds.")), C("compare", "ss pinpointed the bind address before anyone touched the firewall.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which command shows the default gateway?", ["ip route show", "ip neigh show", "ss -tulpn", "ethtool eth0"], 0,
        ["Correct. Look for 'default via'.", "Neighbour cache (MAC addresses).", "Listening sockets.", "Link settings."], "Routes.",
        [("A service listens on 127.0.0.1:8080. What does that mean?", ["Only local processes can connect", "It listens on every interface", "It's an IPv6-only service", "It's blocked by the firewall"], 0,
          ["Correct.", "That would be 0.0.0.0 or [::].", "127.0.0.1 is IPv4 loopback.", "Binding isn't the firewall."])])], ""),
 ] + tail(["'ifconfig is the modern tool.' Use ip.", "'Listening means reachable.' Bind address and firewall matter.", "'ping proves a service works.' Test the port."],
          ("Check bind address, then firewall, then routing.", ""), ["ip address/link/route/neigh.", "ss -tulpn.", "curl, dig, ethtool, traceroute."],
          [("Which tool shows the NIC's negotiated speed and duplex?", ["ethtool", "dig", "curl", "hostname"], 0,
            ["Correct.", "DNS queries.", "HTTP requests.", "Shows or sets the name."]),
           ("Which command shows MAC addresses of nearby hosts the server has talked to?", ["ip neigh", "ip route", "ss -s", "dig -x"], 0,
            ["Correct.", "Routes.", "Socket summary.", "Reverse DNS."]),
           ("Which command checks whether an HTTPS service answers and shows headers?", ["curl -I https://web01", "ping -p 443 web01", "dig web01 https", "ethtool -p web01"], 0,
            ["Correct.", "ping has no ports.", "dig queries DNS.", "ethtool blinks NIC lights."]),
           ("Which tool traces the path packets take to a host?", ["tracepath or traceroute", "ss -t", "ip link", "nmcli general"], 0,
            ["Correct.", "Sockets.", "Interfaces.", "NetworkManager status."]),
           ("Which command lists addresses on all interfaces?", ["ip address", "ip neigh", "ss -l", "arp -s"], 0,
            ["Correct.", "Neighbours.", "Listening sockets.", "Adds static ARP entries."])], "Module 4 complete."))

LESSONS = [L1, L2, L3]
