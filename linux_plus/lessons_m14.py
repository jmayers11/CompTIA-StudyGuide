from lxlib import *

SRC = ["CompTIA Linux+ XK0-006 exam objectives (5.1-5.5)", "sysstat (iostat, mpstat, sar), vmstat(8), free(1) man pages", "Red Hat and Ubuntu troubleshooting guides (overview)"]
M = "m14"

L1 = mk(M, 1, ["5.1"], "Monitoring concepts", SRC,
 head("Knowing before users tell you", ["Monitoring turns raw metrics and logs into alerts that matter. Agreements and targets tell you what 'good' means."],
      ("Expect SLA/SLO/SLI, agent vs. agentless and alert tuning.", ""),
      ["Distinguish SLA, SLO and SLI", "Choose data acquisition methods", "Configure thresholds, alerts and notifications"],
      ("Classic: customer commitment = SLA; internal target = SLO; measurement = SLI.", "")) + [
  S("concept", "Conceptual explanation", "Service levels", [
    T(["Term", "Meaning", "Example"], ["SLI", "A measurement", "99th percentile latency"], ["SLO", "Internal target for an SLI", "p99 < 300 ms for 99.5% of minutes"], ["SLA", "Commitment to customers, often with penalties", "99.9% monthly availability"]),
    C("must", "Set SLOs stricter than SLAs so you act before breaking the agreement.", "")], ""),
  S("technical", "Technical explanation", "Collecting and alerting", [
    T(["Method", "Notes"], ["Agent-based", "Software on each host; rich metrics"], ["Agentless", "SNMP, SSH, APIs; nothing installed"], ["SNMP traps and MIBs", "Devices push events; MIBs define values"], ["Webhooks", "Push events to a URL instantly"],
      ["Health checks", "Actively test a service endpoint"], ["Log aggregation", "Central search and correlation"]),
    UL("Thresholds plus duration reduce noise.", "Route notifications by severity and owner."),
    C("tip", "Every alert should have an owner and a documented response.", "")], ""),
  S("example", "Real-world example", "Too many alerts", [
    DEMO(("Problem", "CPU > 80% alerts fire 200 times a day; staff ignore them."), ("Change", "Alert only if > 90% for 10 minutes and the health check is slow."),
         ("Result", "Three meaningful alerts a week."), ("Lesson", "Alert on symptoms users feel, with duration.")), C("compare", "Fewer, better alerts get answered.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A team's internal goal is '99.95% of requests succeed each month'. What is this?", ["An SLO", "An SLA", "An SLI", "A MIB"], 0,
        ["Correct.", "That's a customer commitment.", "That's the measurement itself.", "SNMP data definition."], "Internal target.",
        [("Which method gathers metrics without installing software on the host?", ["Agentless monitoring over SNMP or SSH", "A monitoring agent daemon", "A log forwarder on each host", "A local cron job pushing metrics"], 0,
          ["Correct.", "Installed software.", "Installed software.", "Installed and scheduled locally."])])], ""),
 ] + tail(["'More alerts mean better monitoring.' Noise hides real problems.", "'SLA and SLO are the same.' SLA is external.", "'Agentless means no data.' Protocols supply it."],
          ("Tie alerts to user impact and give each an owner.", ""), ["SLI, SLO, SLA.", "Agent/agentless, SNMP, webhooks, health checks, log aggregation.", "Thresholds, duration, routing."],
          [("Which pushes an event to another system immediately?", ["A webhook", "A weekly report", "A manual check", "A MIB file"], 0,
            ["Correct.", "Delayed.", "Delayed.", "Defines values."]),
           ("What do SNMP MIBs describe?", ["The values a device can report", "The passwords of device users", "The device's firewall rule set", "The kernel modules a device loads"], 0,
            ["Correct.", "MIBs define data objects, not credentials.", "Firewall rules aren't part of a MIB.", "MIBs aren't about kernel modules."]),
           ("Which reduces alert noise from brief spikes?", ["Requiring the threshold to be exceeded for a duration", "Lowering every threshold so alerts fire sooner", "Alerting on every event the system logs", "Sending each alert to everyone in the company"], 0,
            ["Correct.", "More noise.", "More noise.", "More noise."]),
           ("An active test of a URL every minute is a:", ["Health check", "Log rotation job", "Kernel trace", "Package audit"], 0,
            ["Correct.", "Log rotation manages files, not endpoints.", "Tracing records kernel events.", "Audits check installed software."]),
           ("Why set SLOs stricter than the SLA?", ["To act before breaking the customer commitment", "To make the monthly reports look better", "To avoid having to measure anything", "Because SLAs are optional for most teams"], 0,
            ["Correct.", "Not the goal.", "Not the goal.", "Not true."])]))

L2 = mk(M, 2, ["5.2"], "Hardware, storage and OS issues", SRC,
 head("When the system itself is the problem", ["Disks fill, filesystems break, kernels panic and dependencies conflict. A calm checklist finds the cause fast."],
      ("Expect symptom-to-cause scenarios with storage and boot.", ""),
      ["Troubleshoot full filesystems, inodes and quotas", "Handle read-only and unmountable filesystems", "Recover from kernel panics and dependency issues"],
      ("Classic: space free but 'no space left' = inodes; remounted read-only = filesystem errors or failing disk.", "")) + [
  S("concept", "Conceptual explanation", "Symptoms and checks", [
    T(["Symptom", "Check", "Likely fix"], ["No space left, df shows 100%", "du -sh /var/* | sort -h", "Clean, rotate or grow"], ["No space left, df shows space", "df -i", "Remove many small files"], ["Write fails for one user", "quota -s", "Raise quota or clean up"],
      ["Filesystem remounted read-only", "dmesg, smartctl -a", "fsck, replace disk"], ["Won't mount at boot", "journalctl -b, /etc/fstab", "Fix fstab, add nofail, fsck"], ["Kernel panic after update", "Boot previous kernel", "Rebuild initramfs or remove bad kernel"]),
    C("must", "Never run fsck on a mounted read-write filesystem.", "")], ""),
  S("technical", "Technical explanation", "Devices and drivers", [
    UL("Server won't power on: check power, BMC event log (ipmitool sel list).", "Device missing: lspci/lsusb, dmesg for driver errors, lsmod for the module.", "Package dependency conflict: dnf/apt output, dnf history undo, check repos.",
       "Data corruption: restore from backup; verify with checksums."),
    C("tip", "Look at dmesg early; the kernel usually says what broke.", "")], ""),
  S("example", "Real-world example", "Inode exhaustion", [
    LOG("$ touch /var/spool/app/test", "touch: cannot touch: No space left on device", "$ df -h /var", "/dev/sdb1  50G  21G  29G  42% /var", "$ df -i /var", "/dev/sdb1  3.2M  3.2M  0  100% /var",
        "$ find /var/spool/app -type f | wc -l   # millions of tiny session files"),
    C("compare", "Blocks were free; inodes weren't.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "The kernel remounted /data read-only and dmesg shows I/O errors. What is the BEST next step?", ["Check the disk's health and plan an fsck or replacement", "Remount it read-write with mount -o remount,rw", "Delete files to free space", "Disable the journal"], 0,
        ["Correct.", "Risks more corruption.", "Space isn't the issue.", "Makes recovery harder."], "Why read-only?",
        [("A server stops at an emergency shell after an fstab change. What is the likely cause?", ["A wrong or missing device in /etc/fstab", "A full /tmp directory on the root disk", "An expired password for the admin user", "A firewall rule blocking local mounts"], 0,
          ["Correct.", "Unrelated to boot mounts.", "Not at boot.", "Not at boot."])])], ""),
 ] + tail(["'df always shows the real problem.' Check inodes too.", "'Remount rw fixes read-only.' Find why first.", "'Kernel panics need reinstalling.' Try the previous kernel."],
          ("dmesg and journalctl -b first; they usually name the cause.", ""), ["Space, inodes, quotas.", "Read-only, mount failures, fsck.", "Kernel panics, missing drivers, dependency conflicts."],
          [("Which command shows SMART health data for a disk?", ["smartctl -a /dev/sda", "lsblk -S", "blkid -s", "hdparm --health"], 0,
            ["Correct.", "Lists SCSI devices.", "Shows tags.", "Not an option."]),
           ("Which command undoes the last dnf transaction?", ["dnf history undo last", "dnf remove --last", "rpm -e --undo", "dnf clean all"], 0,
            ["Correct.", "Not valid.", "Not valid.", "Clears caches."]),
           ("Which command reads the BMC's hardware event log?", ["ipmitool sel list", "dmesg -s", "journalctl -k", "lshw -sel"], 0,
            ["Correct.", "Kernel buffer size.", "Kernel messages.", "Not valid."]),
           ("Which option in fstab lets the system boot even if a data disk is missing?", ["nofail", "noatime", "nosuid", "noexec"], 0,
            ["Correct.", "Access times.", "Blocks SUID.", "Blocks execution."]),
           ("Before running fsck on /data, what must be true?", ["The filesystem is unmounted", "The server is rebooted twice", "SELinux is disabled", "Swap is turned off"], 0,
            ["Correct.", "Not required.", "Not required.", "Not required."])]))

L3 = mk(M, 3, ["5.3"], "Networking issues", SRC,
 head("Why can't it connect?", ["Network problems stack in layers: link, address, route, name, firewall, service. Work up the stack and the cause shows itself."],
      ("Expect symptom-to-cause network scenarios.", ""),
      ["Troubleshoot link, addressing and routing", "Troubleshoot DHCP, DNS and dual stack", "Spot firewall, MTU, bonding and conflict issues"],
      ("Classic: ping by IP works, name fails = DNS; small packets work, large stall = MTU.", "")) + [
  S("concept", "Conceptual explanation", "Bottom-up checklist", [
    T(["Layer", "Check", "Typical fault"], ["Link", "ip link, ethtool", "Cable, negotiation, link down"], ["Address", "ip addr", "Wrong subnet, 169.254 (no DHCP), IP conflict"], ["Route", "ip route", "Missing default gateway"],
      ["Name", "getent hosts, dig", "Bad resolv.conf or DNS server"], ["Firewall", "firewall-cmd --list-all, nft list ruleset", "Port blocked"], ["Service", "ss -tulpn, curl", "Not listening or bound to 127.0.0.1"]),
    C("must", "Change one thing at a time and re-test.", "")], ""),
  S("technical", "Technical explanation", "Special cases", [
    UL("MTU mismatch: ping -M do -s 1472 host fails while small pings work.", "IP conflict: 'duplicate address detected' or ARP flapping; arping -D tests.", "Bonding: mode must match switch config (802.3ad needs LACP).",
       "Dual stack: IPv6 preferred but broken causes hangs; test with curl -4 and -6.", "MAC spoofing or cloned VMs can cause address conflicts."),
    C("tip", "Compare a working host's config with the broken one.", "")], ""),
  S("example", "Real-world example", "Works by IP, not by name", [
    LOG("$ ping -c1 10.0.0.53   # ok", "$ getent hosts api.internal   # nothing", "$ resolvectl status | grep 'DNS Servers'", "DNS Servers: 192.0.2.1   (old provider)", "-> fix the connection's DNS setting; resolvectl flush-caches"),
    C("compare", "The network was fine; name resolution pointed at the wrong server.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A host has address 169.254.33.10. What is the MOST likely problem?", ["It didn't get a DHCP lease", "Its DNS server is wrong", "Its MTU is too large", "Its firewall blocks SSH"], 0,
        ["Correct.", "DNS doesn't assign addresses.", "MTU doesn't change addressing.", "Firewalls don't change addressing."], "Link-local fallback.",
        [("curl -6 hangs but curl -4 works to the same site. What should be investigated?", ["IPv6 routing or firewall rules", "The disk's inode usage", "The user's shell profile", "The kernel's swappiness"], 0,
          ["Correct.", "Inodes don't affect one protocol only.", "Shell settings don't affect curl's IP version.", "Swappiness affects memory, not routing."])])], ""),
 ] + tail(["'Ping fails, so the server is down.' ICMP may be blocked.", "'DNS problems look like routing problems.' Test by IP vs. name.", "'Bonding works with any switch config.' Modes must match."],
          ("Work bottom-up and write down what each test showed.", ""), ["Link, address, route, name, firewall, service.", "DHCP, DNS, dual stack.", "MTU, conflicts, bonding."],
          [("Which command tests the path MTU to a host?", ["ping -M do -s 1472 host", "ping -c 1 host", "traceroute -n host", "dig host"], 0,
            ["Correct.", "Small default packets.", "Shows hops.", "DNS only."]),
           ("Which command checks whether an IP is already in use before assigning it?", ["arping -D 10.0.0.50", "ip addr add 10.0.0.50", "ss -t 10.0.0.50", "hostname 10.0.0.50"], 0,
            ["Correct.", "Assigns it.", "Sockets.", "Sets the hostname."]),
           ("A service listens on 127.0.0.1:8080 and remote clients can't connect. What is the fix?", ["Bind it to the network interface address", "Open port 8080 on each client's firewall", "Point the clients at a different DNS server", "Increase the MTU on the server interface"], 0,
            ["Correct.", "Client firewall isn't the issue.", "Not related.", "Not related."]),
           ("Which bonding mode needs LACP configured on the switch?", ["802.3ad (mode 4)", "active-backup (mode 1)", "balance-rr (mode 0)", "balance-alb (mode 6)"], 0,
            ["Correct.", "No switch config needed.", "Static, not LACP.", "No switch support needed."]),
           ("Which command shows the default gateway?", ["ip route", "ip neigh", "ss -s", "ethtool -S"], 0,
            ["Correct.", "Neighbours.", "Socket stats.", "NIC stats."])]))

L4 = mk(M, 4, ["5.4"], "Security issues", SRC,
 head("When security blocks the work", ["SELinux, permissions, ACLs, attributes, certificates and repositories can all stop legitimate work. The fix is to correct the configuration, not to switch security off."],
      ("Expect: diagnose an access denial and choose the right fix.", ""),
      ["Troubleshoot SELinux contexts and Booleans", "Troubleshoot permissions, ACLs and attributes", "Fix remote access, certificate and repository issues"],
      ("Classic: moved files + Enforcing = restorecon; app needs network = setsebool -P.", "")) + [
  S("concept", "Conceptual explanation", "Denial checklist", [
    T(["Check", "Command"], ["Unix permissions", "ls -l, namei -l /path"], ["ACLs", "getfacl file"], ["Attributes", "lsattr file"], ["SELinux", "getenforce, ls -Z, ausearch -m avc -ts recent"],
      ["Account state", "chage -l, faillock --user, passwd -S"], ["Service exposure", "ss -tulpn, firewall rules"]),
    C("must", "Setting SELinux to Permissive is a test, not a fix.", "")], ""),
  S("technical", "Technical explanation", "Other common issues", [
    UL("SSH keys refused: ~/.ssh must be 700, authorized_keys 600, owned by the user.", "Certificate errors: expired, wrong name or missing chain; check with openssl s_client.", "Repository errors: wrong URL or missing GPG key; never disable gpgcheck as a fix.",
       "Unpatched systems: apply updates; track with scanners.", "Exposed services: bind to the right interface and restrict with the firewall."),
    C("tip", "namei -l /full/path shows permissions on every directory in the path.", "")], ""),
  S("example", "Real-world example", "Web content moved", [
    LOG("$ curl -I http://localhost/report.html", "HTTP/1.1 403 Forbidden", "# ausearch -m avc -ts recent | tail -1", "avc: denied { read } for comm=\"httpd\" name=\"report.html\" scontext=httpd_t tcontext=user_home_t",
        "# restorecon -Rv /var/www/html", "$ curl -I http://localhost/report.html   # 200 OK"),
    C("compare", "The file kept its home-directory label after mv; restorecon fixed it.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "SSH key login fails. The log says 'bad ownership or modes for directory /home/ana/.ssh'. What is the fix?", ["chmod 700 ~/.ssh and 600 authorized_keys, owned by ana", "chmod 777 ~/.ssh so sshd can definitely read it", "Set StrictModes no in sshd_config and restart", "Copy ana's key into /root/.ssh/authorized_keys"], 0,
        ["Correct.", "Too open; sshd refuses it.", "Weakens security.", "Wrong account."], "Permissions too open.",
        [("Which command shows permissions on every directory leading to a file?", ["namei -l /srv/app/data/file", "lsattr -R /srv", "getenforce /srv", "stat -f /srv"], 0,
          ["Correct.", "Attributes.", "SELinux mode.", "Filesystem stats."])])], ""),
 ] + tail(["'Disable SELinux to fix it.' Fix contexts or Booleans.", "'chmod 777 solves permission issues.' It creates new ones.", "'gpgcheck=0 fixes repo errors.' Fix the key or URL."],
          ("Read the denial message; it usually names the fix.", ""), ["Permissions, ACLs, attributes, SELinux.", "SSH, certificates, repositories.", "Patching and exposed services."],
          [("Which command lists recent SELinux denials?", ["ausearch -m avc -ts recent", "getsebool -a", "sestatus -v", "ls -Z /"], 0,
            ["Correct.", "Lists Booleans.", "Shows status.", "Shows contexts."]),
           ("A file has the immutable attribute and root can't edit it. Which command checks?", ["lsattr file", "getfacl file", "ls -Z file", "stat -c %a file"], 0,
            ["Correct.", "ACLs.", "SELinux context.", "Octal permissions."]),
           ("A TLS client reports 'certificate has expired'. What is the fix?", ["Renew and install the certificate", "Disable verification on clients", "Change the server's time zone", "Switch to HTTP"], 0,
            ["Correct.", "Weakens security.", "Doesn't change expiry.", "Removes encryption."]),
           ("A service listens on 0.0.0.0 but should only serve localhost. What is the BEST fix?", ["Bind it to 127.0.0.1 and restrict the firewall", "Disable SELinux so the bind can change", "Move it to a different, unusual port", "Rename the service unit to hide it"], 0,
            ["Correct.", "SELinux isn't why it listens on all interfaces.", "Obscurity only.", "Names don't change exposure."]),
           ("A user is locked out after failed logins. Which command checks and resets?", ["faillock --user ana (--reset)", "chage -l ana only", "passwd -S --reset ana", "usermod -L ana"], 0,
            ["Correct.", "Shows ageing, not failures.", "Not valid.", "Locks the account."])]))

L5 = mk(M, 5, ["5.5"], "Performance issues", SRC,
 head("Slow is a symptom; find the resource", ["Performance problems come down to CPU, memory, disk or network. A few commands show which one is saturated."],
      ("Expect metric-to-cause questions: load, iowait, swapping, OOM.", ""),
      ["Diagnose CPU and load issues", "Diagnose memory pressure and OOM", "Diagnose disk I/O and responsiveness"],
      ("Classic: high load + low CPU = processes waiting on I/O (state D).", "")) + [
  S("concept", "Conceptual explanation", "Resource checklist", [
    T(["Resource", "Commands", "Warning signs"], ["CPU", "top, mpstat -P ALL, uptime", "High usage, high load, context switching"], ["Memory", "free -h, vmstat 1", "Swapping (si/so), OOM killer in dmesg"], ["Disk", "iostat -x 1, iotop", "High %util, high await, high wa"],
      ["Processes", "ps -eo stat,pid,cmd | grep '^D'", "Blocked processes"], ["History", "sar", "Compare with normal periods"]),
    C("must", "Load average counts runnable and uninterruptible tasks; compare it with the core count (nproc).", "")], ""),
  S("technical", "Technical explanation", "Reading vmstat", [
    LOG("$ vmstat 1 3", "r  b  swpd  free  si  so  bi    bo   us sy id wa", "2  9  812M  120M 340 420 12000 900 5  4  31 60",
        "-> b=9 blocked, wa=60% I/O wait, si/so swapping: memory pressure causing disk thrash"),
    C("tip", "Slow startup? systemd-analyze blame. Sluggish terminal? Check for a saturated CPU or swap storm.", "")], ""),
  S("example", "Real-world example", "The nightly slowdown", [
    DEMO(("Symptom", "App slows every night at 01:00."), ("sar", "Disk %util hits 100% and await jumps at that time."), ("Cause", "Backup job reads the same disk as the database."),
         ("Fix", "Move the backup to a snapshot, schedule it later, and lower its I/O priority with ionice.")), C("compare", "Historical data pointed straight to the time and resource.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "dmesg shows 'Out of memory: Killed process 4120 (java)'. What happened?", ["The OOM killer ended the process to free memory", "The process crashed from a disk error", "systemd stopped it for a timer", "A user sent SIGTERM"], 0,
        ["Correct.", "Would show I/O errors.", "Would appear in the journal for the unit.", "Would show a different message."], "Memory exhausted.",
        [("Which tool shows per-disk utilisation and wait times?", ["iostat -x", "free -h", "uptime", "lscpu"], 0,
          ["Correct.", "Memory.", "Load averages.", "CPU details."])])], ""),
 ] + tail(["'High load means high CPU.' It may be I/O wait.", "'Swap is always bad.' Constant heavy swapping is the problem.", "'Reboot fixes performance.' It hides the cause."],
          ("Capture metrics during the problem, not after.", ""), ["CPU, memory, disk, processes.", "top, mpstat, free, vmstat, iostat, iotop, sar.", "OOM, swapping, iowait, blocked processes."],
          [("Which command shows the number of CPU cores to compare with load?", ["nproc", "free", "df", "w -c"], 0,
            ["Correct.", "Memory.", "Disk space.", "Not valid."]),
           ("Which tool shows historical performance data collected over time?", ["sar", "top", "htop", "ps"], 0,
            ["Correct.", "Live only.", "Live only.", "Snapshot."]),
           ("In vmstat, high 'si' and 'so' values indicate:", ["Heavy swapping in and out", "High CPU user time", "Network packet loss", "Disk space is low"], 0,
            ["Correct.", "That's 'us'.", "Not shown by vmstat.", "That's df."]),
           ("Which command lowers a backup job's disk I/O priority?", ["ionice -c3 -p <PID>", "nice -n 19 --io <PID>", "renice --disk <PID>", "ulimit -io <PID>"], 0,
            ["Correct.", "nice affects CPU, not I/O.", "Not valid.", "Not valid."]),
           ("Which tool shows which processes cause the most disk I/O live?", ["iotop", "mpstat", "free", "lscpu"], 0,
            ["Correct.", "CPU.", "Memory.", "CPU details."])], "Module 14 complete. You've finished the Linux+ Academy."))

LESSONS = [L1, L2, L3, L4, L5]
