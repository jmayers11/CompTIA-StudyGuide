"""Linux+ (XK0-006) performance-based questions, original. Injected into PBQ_BANK by tools/inject_linuxplus.py."""

DL = {'1': ('sysmgmt', '1.0 System Management'), '2': ('services', '2.0 Services and User Management'), '3': ('security', '3.0 Security'),
      '4': ('automation', '4.0 Automation, Orchestration, and Scripting'), '5': ('troubleshooting', '5.0 Troubleshooting')}

def base(t, obj, prompt, sim=True):
    d = DL[obj[0]]
    return {"type": t, "cert": "linux_plus", "domain": d[0], "domainLabel": d[1], "sim": sim, "obj": obj, "prompt": prompt}
def row(fixed, ans, opts): return {"cells": [{"fixed": fixed}, {"opts": opts, "ans": ans}]}

P = []

# 1.1 order: boot
p = base("order", "1.1", "Put the stages of a Linux server's boot in the correct order.")
p.update({"steps": ["Firmware (UEFI/BIOS) runs and finds the bootloader", "GRUB2 shows the menu and loads the kernel and initramfs", "The kernel starts and detects hardware",
                    "The initramfs loads drivers and mounts the real root filesystem", "systemd starts as PID 1", "systemd reaches the default target and starts services"],
  "explanation": "Firmware, bootloader, kernel, initramfs, systemd, then the default target."})
P.append(p)

# 1.3 order: LVM grow
p = base("order", "1.3", "A volume group has no free space. Put the steps to give /app 50 GB more from a new disk /dev/sdd in order.")
p.update({"steps": ["Confirm the new disk with lsblk", "pvcreate /dev/sdd", "vgextend vg_data /dev/sdd", "lvextend -r -L +50G /dev/vg_data/lv_app", "Verify the new size with df -h /app"],
  "explanation": "Identify the disk, make it a PV, add it to the VG, grow the LV and filesystem together, then verify."})
P.append(p)

# 1.4 config: network files/tools
N = ["/etc/hosts", "/etc/resolv.conf", "/etc/nsswitch.conf", "nmcli", "netplan try", "ip route"]
p = base("config", "1.4", "Choose the file or tool that handles each network task MOST directly.")
p.update({"columns": ["Task", "File or tool"], "rows": [
    row("Override the IP for one hostname on this server only", "/etc/hosts", N),
    row("Set which DNS servers and search domain to use (non-systemd)", "/etc/resolv.conf", N),
    row("Make local files be checked before DNS", "/etc/nsswitch.conf", N),
    row("Set a persistent static IP on a NetworkManager system", "nmcli", N),
    row("Change Ubuntu networking remotely with automatic rollback", "netplan try", N),
    row("Check whether a default gateway is configured", "ip route", N)],
  "explanation": "hosts overrides names; resolv.conf lists DNS; nsswitch sets order; nmcli persists NM settings; netplan try rolls back; ip route shows routes."})
P.append(p)

# 1.6 config: backup tools
B = ["tar -czf", "tar -tzf", "rsync -a --delete", "dd", "ddrescue", "zgrep"]
p = base("config", "1.6", "Pick the command for each backup or restore task.")
p.update({"columns": ["Task", "Command"], "rows": [
    row("Create a compressed archive of /etc", "tar -czf", B),
    row("List an archive's contents without extracting", "tar -tzf", B),
    row("Mirror /srv/web to a backup host, removing deleted files", "rsync -a --delete", B),
    row("Make a raw image of a healthy disk", "dd", B),
    row("Copy what can be read from a disk with bad sectors", "ddrescue", B),
    row("Search an old compressed log for a string", "zgrep", B)],
  "explanation": "Match archive, list, mirror, raw image, damaged-disk recovery and compressed search to the right tool."})
P.append(p)

# 2.2 evidence: account review
p = base("evidence", "2.2", "Review /etc/passwd excerpts during an audit. Select the TWO lines that are security concerns.")
p.update({"mode": "lines", "exhibit": {"title": "/etc/passwd (excerpt)", "lines": [
    "root:x:0:0:root:/root:/bin/bash",
    "nginx:x:987:987:Nginx web server:/var/lib/nginx:/sbin/nologin",
    "maria:x:1005:1005:Maria Lopez:/home/maria:/bin/bash",
    "backup2:x:0:0::/home/backup2:/bin/bash",
    "postgres:x:26:26:PostgreSQL Server:/var/lib/pgsql:/bin/bash",
    "jsmith:x:1006:1006:John Smith:/home/jsmith:/bin/bash"]},
  "correct": [3, 4],
  "explanation": "backup2 has UID 0, a second root account. The postgres service account has an interactive shell; service accounts should use /sbin/nologin. The others are normal."})
P.append(p)

# 2.3 config: signals/process control
S = ["kill -15", "kill -9", "kill -1", "renice -n 10", "Ctrl+Z then bg", "nohup ... &"]
p = base("config", "2.3", "Choose the action for each process task.")
p.update({"columns": ["Task", "Action"], "rows": [
    row("Ask a service to shut down cleanly", "kill -15", S),
    row("Stop a hung process that ignores polite signals", "kill -9", S),
    row("Ask a daemon to reload its configuration", "kill -1", S),
    row("Lower a busy batch job's CPU priority", "renice -n 10", S),
    row("Move a long foreground job to the background", "Ctrl+Z then bg", S),
    row("Start a job that must survive logout", "nohup ... &", S)],
  "explanation": "SIGTERM first, SIGKILL last; SIGHUP reloads many daemons; renice lowers priority; job control; nohup survives logout."})
P.append(p)

# 2.5 config: systemctl
Y = ["systemctl enable --now", "systemctl mask", "systemctl daemon-reload", "systemctl edit", "systemd-analyze blame", "systemctl list-timers"]
p = base("config", "2.5", "Pick the systemd command for each requirement.")
p.update({"columns": ["Requirement", "Command"], "rows": [
    row("Start a service now and at every boot", "systemctl enable --now", Y),
    row("Prevent a service starting at all, even as a dependency", "systemctl mask", Y),
    row("Apply changes after editing a unit file", "systemctl daemon-reload", Y),
    row("Override one setting without editing the vendor unit", "systemctl edit", Y),
    row("Find which units slow down boot", "systemd-analyze blame", Y),
    row("See when scheduled jobs will next run", "systemctl list-timers", Y)],
  "explanation": "Each requirement maps to one systemd command."})
P.append(p)

# 3.2 config: firewalld
F = ["--add-service=https --permanent", "--add-port=8443/tcp --permanent", "--add-rich-rule (source 10.0.5.0/24, ssh)", "--remove-service=ssh --permanent", "--reload", "--list-all"]
p = base("config", "3.2", "Configure firewalld on a web server. Choose the firewall-cmd option for each step.")
p.update({"columns": ["Step", "firewall-cmd option"], "rows": [
    row("Allow HTTPS permanently", "--add-service=https --permanent", F),
    row("Allow a custom admin console on TCP 8443 permanently", "--add-port=8443/tcp --permanent", F),
    row("Allow SSH only from the admin subnet", "--add-rich-rule (source 10.0.5.0/24, ssh)", F),
    row("Remove open SSH for everyone else", "--remove-service=ssh --permanent", F),
    row("Apply the permanent configuration", "--reload", F),
    row("Confirm the zone's final rules", "--list-all", F)],
  "explanation": "Add services and ports permanently, restrict SSH with a rich rule, remove broad SSH, reload, then verify."})
P.append(p)

# 3.3 config: permissions
M = ["chmod 640", "chmod 1777", "chmod 2770", "chmod 4755", "chattr +i", "setfacl -m u:auditor:r"]
p = base("config", "3.3", "Choose the command that meets each permission requirement.")
p.update({"columns": ["Requirement", "Command"], "rows": [
    row("Config readable by owner and group, writable by owner only", "chmod 640", M),
    row("Shared temp directory where users can't delete others' files", "chmod 1777", M),
    row("Team directory where new files inherit the team group", "chmod 2770", M),
    row("Program that must run with its owner's privileges", "chmod 4755", M),
    row("File that must not change even if root edits by mistake", "chattr +i", M),
    row("Give one auditor read access without changing the group", "setfacl -m u:auditor:r", M)],
  "explanation": "640 for config, sticky 1777, SGID 2770, SUID 4755, immutable attribute, and a named-user ACL."})
P.append(p)

# 3.1 evidence: audit log
p = base("evidence", "3.1", "Review the audit search output. Select the TWO lines that show who changed sudo rules.")
p.update({"mode": "lines", "exhibit": {"title": "ausearch -k sudoers -i (excerpt)", "lines": [
    "type=SYSCALL ... comm=visudo exe=/usr/sbin/visudo auid=jsmith uid=root key=sudoers",
    "type=PATH ... name=/etc/sudoers.d/webops nametype=CREATE",
    "type=SYSCALL ... comm=cat exe=/usr/bin/cat auid=maria uid=maria key=sudoers",
    "type=SYSCALL ... comm=vim exe=/usr/bin/vim auid=maria uid=root key=sudoers",
    "type=PATH ... name=/etc/sudoers nametype=NORMAL"]},
  "correct": [0, 3],
  "explanation": "jsmith used visudo as root (creating webops) and maria edited with vim as root. maria's cat as herself only read the file. PATH lines show files, not who acted."})
P.append(p)

# 3.5 match
p = base("match", "3.5", "Match each requirement to the cryptographic tool.", sim=False)
p.update({"pairs": [
    {"left": "Encrypt a laptop's data partition", "right": "LUKS2"},
    {"left": "Encrypt a file for one colleague", "right": "GPG"},
    {"left": "Fast encrypted tunnel between two servers", "right": "WireGuard"},
    {"left": "Verify a downloaded ISO matches the published value", "right": "sha256sum"},
    {"left": "Check a web server's certificate chain", "right": "openssl s_client"}],
  "explanation": "LUKS2 for volumes, GPG for files, WireGuard for tunnels, sha256sum for integrity, openssl s_client for TLS checks."})
P.append(p)

# 4.2 order: script logic
p = base("order", "4.2", "Order the lines of a Bash script that warns when the root filesystem is over 85% full.")
p.update({"steps": ["#!/bin/bash", "set -euo pipefail", "used=$(df --output=pcent / | tail -1 | tr -dc '0-9')", "if (( used > 85 )); then", "  logger -p user.warning \"root at ${used}%\"", "  exit 1", "fi"],
  "explanation": "Shebang, safe options, gather the value, test it, act, return non-zero, close the if."})
P.append(p)

# 4.4 config: git
G = ["git stash", "git fetch", "git switch -c", "git merge --squash", "git reset --hard", "git tag"]
p = base("config", "4.4", "Pick the Git command for each situation.")
p.update({"columns": ["Situation", "Command"], "rows": [
    row("Shelve uncommitted changes to switch tasks", "git stash", G),
    row("Download remote changes without merging", "git fetch", G),
    row("Create a new branch and switch to it", "git switch -c", G),
    row("Combine a feature branch as one commit", "git merge --squash", G),
    row("Throw away all uncommitted changes", "git reset --hard", G),
    row("Label a release commit as v1.4", "git tag", G)],
  "explanation": "Each situation maps to one Git command."})
P.append(p)

# 4.1 match
p = base("match", "4.1", "Match each automation need to the tool.", sim=False)
p.update({"pairs": [
    {"left": "Agentless configuration over SSH with playbooks", "right": "Ansible"},
    {"left": "Agent-based configuration with classes and manifests", "right": "Puppet"},
    {"left": "Provision cloud resources and track them in state", "right": "OpenTofu"},
    {"left": "Configure cloud VMs on first boot", "right": "cloud-init"},
    {"left": "Unattended RHEL installer answers", "right": "Kickstart"}],
  "explanation": "Match each tool to its typical use."})
P.append(p)

# 5.2 evidence
p = base("evidence", "5.2", "An app can't create files in /var. Review the output and select the TWO lines that identify the cause.")
p.update({"mode": "lines", "exhibit": {"title": "Diagnostics", "lines": [
    "$ df -h /var  ->  /dev/sdb1  50G  21G  29G  42% /var",
    "$ df -i /var  ->  /dev/sdb1  3.2M  3.2M  0  100% /var",
    "$ mount | grep /var  ->  /dev/sdb1 on /var type ext4 (rw,relatime)",
    "$ find /var/spool/app -type f | wc -l  ->  3184211",
    "$ free -h  ->  Mem: 16G total, 9G available"]},
  "correct": [1, 3],
  "explanation": "Inodes are 100% used, and millions of small files in /var/spool/app consumed them. Block space, mount mode and memory are fine."})
P.append(p)

# 5.3 config
T = ["DHCP failure", "DNS misconfiguration", "Missing default route", "MTU mismatch", "Service bound to localhost", "Firewall blocking the port"]
p = base("config", "5.3", "Match each network symptom to its MOST likely cause.")
p.update({"columns": ["Symptom", "Likely cause"], "rows": [
    row("Host has a 169.254.x.x address", "DHCP failure", T),
    row("Ping by IP works; names don't resolve", "DNS misconfiguration", T),
    row("Local subnet reachable; nothing beyond it", "Missing default route", T),
    row("Small pings work; large transfers over VPN stall", "MTU mismatch", T),
    row("ss shows 127.0.0.1:8080; remote clients can't connect", "Service bound to localhost", T),
    row("Service listens on 0.0.0.0:443; firewall-cmd --list-all lacks https", "Firewall blocking the port", T)],
  "explanation": "Each symptom points to one layer of the network stack."})
P.append(p)

# 5.5 config
R = ["Disk I/O bottleneck", "Memory exhaustion", "CPU saturation", "Process blocked on I/O"]
p = base("config", "5.5", "Read each metric and choose the MOST likely bottleneck.")
p.update({"columns": ["Metric", "Bottleneck"], "rows": [
    row("iostat: %util 99, await 180 ms on sdb", "Disk I/O bottleneck", R),
    row("dmesg: Out of memory: Killed process (java)", "Memory exhaustion", R),
    row("mpstat: all cores 98% user time, load 8 on 8 cores", "CPU saturation", R),
    row("ps: many processes in state D on an NFS mount", "Process blocked on I/O", R)],
  "explanation": "Utilisation and await = disk; OOM = memory; all cores busy = CPU; D state = blocked I/O."})
P.append(p)

# ---- added for practice exams 4-5 ----
# 5.4 config: security troubleshooting
ST = ["restorecon -Rv", "setsebool -P", "faillock --reset", "chmod 600 ~/.ssh/authorized_keys", "Fix the system clock (chronyc)", "semanage port -a"]
p = base("config", "5.4", "Choose the fix for each security-related failure on a RHEL-family server with SELinux enforcing.")
p.update({"columns": ["Symptom", "Fix"], "rows": [
    row("Web files copied from a home directory return 403; ls -Z shows user_home_t", "restorecon -Rv", ST),
    row("httpd can't connect to a remote database only when SELinux is enforcing", "setsebool -P", ST),
    row("A user is locked out after five failed logins", "faillock --reset", ST),
    row("SSH key login fails; log says bad modes for authorized_keys", "chmod 600 ~/.ssh/authorized_keys", ST),
    row("All TLS connections fail with 'certificate not yet valid'", "Fix the system clock (chronyc)", ST),
    row("A service must listen on TCP 8088 but SELinux denies the bind", "semanage port -a", ST)],
  "explanation": "Fix the specific cause (context, Boolean, lockout, permissions, time, port label) instead of disabling SELinux."})
P.append(p)

# 2.5 order: create a timer-driven job
p = base("order", "2.5", "Put the steps to run /usr/local/bin/report.sh every night at 02:00 with systemd in order.")
p.update({"steps": ["Create report.service with ExecStart=/usr/local/bin/report.sh", "Create report.timer with OnCalendar=*-*-* 02:00:00",
                    "Run systemctl daemon-reload", "Run systemctl enable --now report.timer", "Confirm with systemctl list-timers"],
  "explanation": "A service defines the work, a timer schedules it; reload systemd, enable the timer and verify."})
P.append(p)

# 4.2 evidence: script bug
p = base("evidence", "4.2", "A backup script deletes the wrong directory when BACKUP_DIR is unset. Select the TWO lines that cause or allow the problem.")
p.update({"mode": "lines", "exhibit": {"title": "backup.sh", "lines": [
    "#!/bin/bash",
    "# BACKUP_DIR should come from the environment",
    "rm -rf $BACKUP_DIR/*",
    "tar -czf /tmp/etc.tgz /etc",
    "cp /tmp/etc.tgz \"$BACKUP_DIR/\"",
    "echo done"]},
  "correct": [0, 2],
  "explanation": "Without 'set -u' (or a check), an unset variable expands to nothing, so 'rm -rf /*' runs. Add set -euo pipefail and quote/validate the variable."})
P.append(p)

# 3.2 config: firewall tasks
FW = ["firewall-cmd --add-service=https --permanent", "firewall-cmd --reload", "firewall-cmd --zone=internal --add-source=10.0.0.0/8 --permanent", "nft list ruleset", "ufw allow from 10.0.0.0/8 to any port 22"]
p = base("config", "3.2", "Choose the command for each firewall task.")
p.update({"columns": ["Task", "Command"], "rows": [
    row("Permanently allow HTTPS in the default firewalld zone", "firewall-cmd --add-service=https --permanent", FW),
    row("Apply saved firewalld changes to the running firewall", "firewall-cmd --reload", FW),
    row("Treat all traffic from 10.0.0.0/8 using the internal zone", "firewall-cmd --zone=internal --add-source=10.0.0.0/8 --permanent", FW),
    row("Show every active nftables table, chain and rule", "nft list ruleset", FW),
    row("On an Ubuntu host with ufw, allow SSH only from 10.0.0.0/8", "ufw allow from 10.0.0.0/8 to any port 22", FW)],
  "explanation": "firewalld changes need --permanent and --reload; sources map to zones; nft shows the underlying ruleset; ufw is used on Ubuntu."})
P.append(p)
