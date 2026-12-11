from lxlib import *

SRC = ["CompTIA Linux+ XK0-006 exam objectives (3.2, 3.3)", "firewalld, ufw and nftables documentation", "sudoers(5), chmod(1), chattr(1) and SELinux user guide (overview)"]
M = "m11"

L1 = mk(M, 1, ["3.2"], "firewalld and ufw", SRC,
 head("Front-end firewalls", ["Most admins manage the Linux firewall through firewalld (RHEL family) or ufw (Ubuntu). Both sit on top of the kernel's netfilter and both separate temporary from permanent changes."],
      ("Expect firewall-cmd runtime vs. permanent, zones, services vs. ports and rich rules.", ""),
      ["Use firewalld zones, services and ports", "Make changes permanent", "Write rich rules and ufw rules"],
      ("Classic: rule disappears after reboot = missing --permanent.", "")) + [
  S("concept", "Conceptual explanation", "firewalld concepts", [
    T(["Concept", "Meaning"], ["Zone", "Trust level for interfaces or sources (public, internal, trusted...)"], ["Service", "Named set of ports (https = 443/tcp)"], ["Port", "Raw port/protocol (8443/tcp)"],
      ["Runtime vs. permanent", "Runtime is live now; permanent survives reload/reboot"], ["Rich rule", "Detailed rule: source, service, action, logging"]),
    C("must", "Use --permanent then --reload, or --runtime-to-permanent after testing.", "")], ""),
  S("technical", "Technical explanation", "Commands", [
    LOG("# firewall-cmd --get-active-zones", "# firewall-cmd --zone=public --add-service=https --permanent", "# firewall-cmd --zone=public --add-rich-rule='rule family=ipv4 source address=10.0.5.0/24 service name=ssh accept' --permanent",
        "# firewall-cmd --reload && firewall-cmd --list-all", "--- ufw ---", "# ufw allow 443/tcp", "# ufw allow from 10.0.5.0/24 to any port 22", "# ufw status numbered"),
    C("tip", "Prefer services over raw ports; they're self-documenting.", "")], ""),
  S("example", "Real-world example", "SSH only from the admin network", [
    DEMO(("Goal", "Remove SSH from public; allow it only from 10.0.5.0/24."), ("Add", "A rich rule accepting SSH from that subnet, permanent."),
         ("Remove", "firewall-cmd --zone=public --remove-service=ssh --permanent."), ("Test", "Keep the current session open; connect from the admin network before reloading for good.")), C("compare", "Testing before closing the old path avoids locking yourself out.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A rule added with firewall-cmd works but disappears after a reload. What's the fix?", ["Add it again with --permanent, then reload", "Run firewall-cmd --panic-on to lock it in", "Add the rule to /etc/hosts.allow as well", "Restart sshd once the rule has been added"], 0,
        ["Correct.", "Blocks all traffic.", "TCP wrappers, not firewalld.", "Unrelated to firewall persistence."], "Runtime vs. permanent.",
        [("Which ufw command shows rules with numbers for deletion?", ["ufw status numbered", "ufw list", "ufw show raw", "ufw rules"], 0,
          ["Correct.", "Not a command.", "Shows raw iptables-style output.", "Not a command."])])], ""),
 ] + tail(["'Runtime changes persist.' Add --permanent.", "'Services and ports are unrelated.' Services name port sets.", "'Remove the old rule first.' Add and test the new path first."],
          ("Always list rules after a change: --list-all or ufw status.", ""), ["Zones, services, ports, rich rules.", "--permanent and --reload.", "ufw allow/deny/status."],
          [("Which command lists the active zones and their interfaces?", ["firewall-cmd --get-active-zones", "firewall-cmd --list-services", "firewall-cmd --get-zones", "nft list zones"], 0,
            ["Correct.", "Services in one zone.", "All zones, active or not.", "Not an nft object."]),
           ("Which command copies tested runtime rules into the permanent config?", ["firewall-cmd --runtime-to-permanent", "firewall-cmd --reload", "firewall-cmd --permanent --reload", "firewall-cmd --complete-reload"], 0,
            ["Correct.", "Discards runtime changes.", "Not a combined option.", "Reloads, dropping runtime changes."]),
           ("Which is a firewalld service rather than a port?", ["https", "443/tcp", "8443/udp", "0-1023"], 0,
            ["Correct.", "A port.", "A port.", "A range."]),
           ("Which ufw command allows SSH only from 10.0.5.0/24?", ["ufw allow from 10.0.5.0/24 to any port 22", "ufw allow 22/tcp only from 10.0.5.0/24", "ufw route allow 22 from 10.0.5.0/24", "ufw limit ssh from 10.0.5.0/24 now"], 0,
            ["Correct.", "Wrong syntax.", "Route rules are for forwarding.", "Invalid syntax; limit rate-limits connections rather than restricting the source."]),
           ("Which firewalld option shows everything configured for a zone?", ["--list-all", "--get-all", "--info-all", "--state"], 0,
            ["Correct.", "Not an option.", "Not an option.", "Shows whether firewalld runs."])]))

L2 = mk(M, 2, ["3.2"], "nftables, NAT and forwarding", SRC,
 head("Under the hood", ["firewalld and ufw generate rules for netfilter in the kernel. nftables is the modern rule language; iptables and ipset still appear. Routers and gateways add NAT and IP forwarding."],
      ("Expect stateful vs. stateless, NAT types and ip_forward.", ""),
      ["Read basic nftables rules", "Configure SNAT/masquerade and DNAT", "Enable IP forwarding"],
      ("Classic: Linux gateway for a LAN = ip_forward=1 plus masquerade.", "")) + [
  S("concept", "Conceptual explanation", "Key ideas", [
    T(["Term", "Meaning"], ["Netfilter", "Kernel packet-filtering framework"], ["nftables / nft", "Modern rule tool and syntax"], ["iptables", "Older tool (often backed by nftables now)"], ["ipset", "Efficient sets of addresses for rules"],
      ["Stateful", "Tracks connections; allows replies automatically"], ["SNAT / masquerade", "Rewrite source address for outbound traffic"], ["DNAT / port forward", "Rewrite destination for inbound traffic"]),
    C("must", "Routing needs net.ipv4.ip_forward=1 (persist it in /etc/sysctl.d/).", "")], ""),
  S("technical", "Technical explanation", "nftables example", [
    LOG("table inet filter {", "  chain input {", "    type filter hook input priority 0; policy drop;", "    ct state established,related accept", "    iif lo accept", "    tcp dport { 22, 443 } accept", "  }", "}",
        "table ip nat {", "  chain postrouting { type nat hook postrouting priority 100; oifname \"eth0\" masquerade }", "}"),
    C("tip", "'ct state established,related accept' is what makes the firewall stateful.", "")], ""),
  S("example", "Real-world example", "Small office gateway", [
    DEMO(("Forwarding", "echo 'net.ipv4.ip_forward=1' > /etc/sysctl.d/90-router.conf; sysctl --system"), ("NAT", "Masquerade traffic leaving eth0 (internet)."),
         ("Port forward", "DNAT tcp 443 arriving on eth0 to the web server 10.0.0.20."), ("Filter", "Allow forwarded traffic only for established connections and the published service.")), C("compare", "Forwarding, NAT and filtering are three separate settings.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Internal hosts behind a Linux gateway must reach the internet using its public IP. Which rule is needed?", ["Masquerade (SNAT) on the outbound interface", "DNAT from the public IP to an internal web server", "A drop policy on the gateway's input chain", "An ipset that blocks high-risk countries"], 0,
        ["Correct.", "That's for inbound publishing.", "Filters traffic to the gateway itself.", "Not related to sharing the address."], "Outbound source rewrite.",
        [("Which rule makes an nftables firewall stateful?", ["ct state established,related accept", "type filter hook input policy drop", "iif lo accept counter comment loopback", "tcp dport { 22, 443 } accept counter"], 0,
          ["Correct.", "Default action.", "Allows loopback.", "Allows SSH."])])], ""),
 ] + tail(["'iptables and nftables can't coexist.' iptables often uses nft underneath.", "'NAT is a firewall.' It rewrites addresses; filtering is separate.", "'ip_forward persists after sysctl -w.' Use sysctl.d."],
          ("Use one firewall manager per host to avoid conflicting rules.", ""), ["netfilter, nftables, iptables, ipset.", "Stateful vs. stateless.", "SNAT/masquerade, DNAT, ip_forward."],
          [("Which command lists the current nftables ruleset?", ["nft list ruleset", "nft show all", "iptables-save -n", "ipset list -r"], 0,
            ["Correct.", "Not valid.", "Saves iptables rules.", "Lists sets, not rules."]),
           ("Publishing an internal web server on the gateway's public IP uses:", ["DNAT (port forwarding)", "Masquerade", "IP forwarding alone", "A stateless allow"], 0,
            ["Correct.", "Outbound only.", "Required but not enough.", "Doesn't rewrite addresses."]),
           ("Which tool stores thousands of IP addresses efficiently for firewall rules?", ["ipset (or nft sets)", "arp", "ethtool", "ss"], 0,
            ["Correct.", "Neighbour table.", "NIC settings.", "Sockets."]),
           ("A stateless firewall:", ["Evaluates each packet without tracking connections", "Tracks every connection and allows replies automatically", "Only works with IPv6 traffic on modern kernels", "Can't filter traffic by port or protocol"], 0,
            ["Correct.", "That's stateful.", "Not true.", "It can."]),
           ("How is IP forwarding made persistent?", ["net.ipv4.ip_forward=1 in a file under /etc/sysctl.d/", "firewall-cmd --forward-now --permanent", "ip route add forward default via the LAN", "echo 1 > /proc/sys/net/ipv4/ip_forward at boot"], 0,
            ["Correct.", "Not a valid option.", "Not valid.", "Works only until reboot unless something reruns it; sysctl.d is the standard persistent method."])]))

L3 = mk(M, 3, ["3.3"], "sudo and privilege control", SRC,
 head("Admin rights without sharing root", ["sudo gives specific users specific privileges and logs what they do. Getting sudoers right, and knowing its risky options, is core hardening."],
      ("Expect visudo, sudoers.d, NOPASSWD and su - questions.", ""),
      ["Edit sudoers safely", "Grant least-privilege sudo rules", "Compare sudo -i and su -"],
      ("Classic: edit sudoers = visudo; drop-in files = /etc/sudoers.d.", "")) + [
  S("concept", "Conceptual explanation", "sudoers basics", [
    T(["Item", "Meaning"], ["visudo", "Edits with locking and syntax checks"], ["/etc/sudoers.d/", "Drop-in files (edit with visudo -f)"], ["%wheel / %sudo", "Admin groups on RHEL / Debian"], ["NOPASSWD", "No re-authentication; risky"],
      ["NOEXEC", "Stops an allowed program launching others (shell escapes)"], ["sudo -i", "Root login shell via sudo"], ["su -", "Switch user with their full environment; needs their password"]),
    C("must", "Grant specific commands, not ALL, wherever possible.", "")], ""),
  S("technical", "Technical explanation", "A least-privilege rule", [
    LOG("# visudo -f /etc/sudoers.d/webops", "%webops ALL=(root) /usr/bin/systemctl restart nginx, /usr/bin/systemctl reload nginx", "# sudo -l -U maria", "User maria may run: (root) /usr/bin/systemctl restart nginx, ..."),
    C("tip", "sudo logs to the journal or /var/log/secure (auth.log on Debian).", "")], ""),
  S("example", "Real-world example", "The editor escape", [
    DEMO(("Rule", "A helpdesk group may run 'sudo vim /etc/hosts'."), ("Risk", "From vim, ':!bash' opens a root shell."),
         ("Fix", "Use sudoedit (sudo -e) instead; it edits a copy as the user."), ("Lesson", "Allowing interactive programs as root can grant full root.")), C("compare", "NOEXEC or sudoedit removes the escape.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Why edit sudoers with visudo instead of a normal editor?", ["It checks syntax so a mistake can't break sudo", "It's the only editor root is allowed to use", "It encrypts the sudoers file when saving", "It grants the editor temporary root access"], 0,
        ["Correct.", "Any editor works but risks syntax errors.", "No encryption.", "Not its purpose."], "Lock-out prevention.",
        [("Which command shows what sudo rights a user has?", ["sudo -l -U maria", "id -s maria", "groups --sudo maria", "visudo -c maria"], 0,
          ["Correct.", "Not an option.", "Not an option.", "Checks syntax only."])])], ""),
 ] + tail(["'NOPASSWD is harmless.' A stolen session gets root.", "'Allowing vim as root is safe.' Shell escapes give full root.", "'su and sudo are the same.' su needs the target's password; sudo uses rules and logs."],
          ("Prefer sudoedit for config files.", ""), ["visudo and sudoers.d.", "Specific commands, groups, NOEXEC.", "sudo -i vs. su -."],
          [("Which group commonly grants admin rights on RHEL-family systems?", ["wheel", "adm", "staff", "users"], 0,
            ["Correct.", "Log reading on Debian.", "Not standard admin.", "Regular users."]),
           ("Which command edits a file through sudo without running the editor as root?", ["sudoedit /etc/hosts", "sudo vim /etc/hosts", "su - -c vim /etc/hosts", "sudo -i vim /etc/hosts"], 0,
            ["Correct.", "Runs vim as root.", "Runs as root via su.", "Root shell."]),
           ("What does 'su -' do differently from 'su'?", ["Loads the target user's full login environment", "Requires no password at all", "Logs the session to auditd automatically", "Switches only the group ID"], 0,
            ["Correct.", "It still needs a password.", "Not automatically.", "Switches the user."]),
           ("Which command checks sudoers syntax without editing?", ["visudo -c", "sudo -k", "sudo -v", "visudo -l"], 0,
            ["Correct.", "Clears cached credentials.", "Extends the timeout.", "Not an option."]),
           ("Where should custom sudo rules be placed?", ["/etc/sudoers.d/", "/etc/security/", "/etc/pam.d/sudo only", "/root/.sudo"], 0,
            ["Correct.", "PAM and limits.", "PAM config for sudo.", "Not standard."])]))

L4 = mk(M, 4, ["3.3"], "Permissions, attributes and SELinux basics", SRC,
 head("Locking down files", ["Permissions, special bits, ACLs, attributes and SELinux contexts work together to decide who can touch a file. Each layer can block access, so each can be the cause of a mystery denial."],
      ("Expect chmod octal/symbolic, special bits, chattr, umask and SELinux modes.", ""),
      ["Set permissions and ownership", "Use SUID, SGID, sticky bit, ACLs and umask", "Use chattr and understand SELinux modes"],
      ("Classic: shared dir where users can't delete others' files = sticky bit; immutable config = chattr +i.", "")) + [
  S("concept", "Conceptual explanation", "Permission layers", [
    T(["Layer", "Tools"], ["Owner/group/other rwx", "chmod 640, chmod u+x, chown, chgrp"], ["Special bits", "SUID 4xxx, SGID 2xxx, sticky 1xxx"], ["ACLs", "setfacl -m u:alice:r file; getfacl"], ["Default permissions", "umask 027 → files 640, dirs 750"],
      ["Attributes", "chattr +i (immutable), +a (append only); lsattr"], ["SELinux", "Labels and policy: Enforcing, Permissive, Disabled"]),
    C("must", "SELinux denials happen even when Unix permissions allow access.", "")], ""),
  S("technical", "Technical explanation", "SELinux essentials", [
    UL("getenforce / setenforce 0|1 shows or toggles Enforcing and Permissive until reboot.", "ls -Z shows contexts; restorecon -Rv path resets them to policy defaults.", "semanage fcontext adds persistent context rules for custom paths.",
       "getsebool -a | grep httpd lists Booleans; setsebool -P sets them permanently.", "AppArmor is the profile-based alternative on Ubuntu and SUSE."),
    C("tip", "Use Permissive briefly to confirm SELinux is the cause, then fix the context or Boolean and return to Enforcing.", "")], ""),
  S("example", "Real-world example", "A secure shared folder", [
    LOG("# mkdir /srv/team && chgrp team /srv/team", "# chmod 3770 /srv/team     # SGID + sticky + rwx for owner/group", "# setfacl -m g:auditors:rx /srv/team", "# ls -ld /srv/team", "drwxrws--T+ root team /srv/team"),
    C("compare", "SGID keeps the group, sticky protects files, the ACL adds read access for auditors.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "With umask 027, what permissions does a newly created file get?", ["640", "750", "644", "600"], 0,
        ["Correct (666 minus 027).", "That's for directories (777 minus 027).", "That's umask 022.", "That's umask 077."], "Files start at 666.",
        [("Which command makes /etc/app.conf immutable, even for root?", ["chattr +i /etc/app.conf", "chmod 000 /etc/app.conf", "chown nobody /etc/app.conf", "setfacl -b /etc/app.conf"], 0,
          ["Correct.", "Root can still write.", "Root can still write.", "Removes ACLs."])])], ""),
 ] + tail(["'chmod 777 fixes permission problems.' It creates security problems.", "'SELinux disabled is a fix.' Fix contexts or Booleans.", "'ACLs replace normal permissions.' They add to them."],
          ("Check each layer in order: rwx, ACL, attributes, SELinux.", ""), ["chmod/chown/chgrp, special bits, umask.", "setfacl/getfacl, chattr/lsattr.", "SELinux modes, contexts, Booleans; AppArmor."],
          [("Which octal mode sets SUID on an executable with 755 permissions?", ["4755", "2755", "1755", "0755"], 0,
            ["Correct.", "SGID.", "Sticky.", "No special bit."]),
           ("Which command shows SELinux contexts of files?", ["ls -Z", "ls -l", "lsattr", "getfacl"], 0,
            ["Correct.", "Standard permissions.", "Attributes.", "ACLs."]),
           ("Which command restores default SELinux labels on /var/www?", ["restorecon -Rv /var/www", "chcon --default /var/www", "setenforce 0 /var/www", "semanage boolean -l /var/www"], 0,
            ["Correct.", "Not the default-restoring command.", "Changes mode system-wide.", "Lists Booleans."]),
           ("Which attribute lets a log file be appended to but not overwritten?", ["chattr +a", "chattr +i", "chmod +t", "chmod g+s"], 0,
            ["Correct.", "Blocks all changes.", "Sticky bit on directories.", "SGID."]),
           ("Which command grants alice read access to a file without changing its group?", ["setfacl -m u:alice:r file", "chmod o+r file", "chgrp alice file", "chown alice file"], 0,
            ["Correct.", "Gives everyone read.", "Changes the group.", "Changes the owner."])], "Module 11 complete."))

LESSONS = [L1, L2, L3, L4]
