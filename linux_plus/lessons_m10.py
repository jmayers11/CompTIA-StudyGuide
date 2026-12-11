from lxlib import *

SRC = ["CompTIA Linux+ XK0-006 exam objectives (3.1, 3.4)", "Linux-PAM System Administrators' Guide; sssd(8), realm(8) man pages", "auditd(8), auditctl(8), journalctl(1), logrotate(8) man pages"]
M = "m10"

L1 = mk(M, 1, ["3.1"], "PAM, SSSD, LDAP and Kerberos", SRC,
 head("Who are you, and are you allowed?", ["Linux checks identities through PAM modules, can pull accounts from central directories with SSSD or Winbind, and uses Kerberos tickets for single sign-on. Polkit decides which privileged desktop actions users may take."],
      ("Expect: match the component to the job.", ""),
      ["Explain PAM's role and module types", "Join a host to a directory with realm and SSSD", "Describe LDAP, Kerberos, Samba and Polkit"],
      ("Classic: authenticate Linux users against Active Directory and cache logins = SSSD with realm join.", "")) + [
  S("concept", "Conceptual explanation", "Components", [
    T(["Component", "Job"], ["PAM", "Pluggable authentication: stacks of modules per service in /etc/pam.d/"], ["SSSD", "Connects to LDAP/AD/Kerberos and caches identities"], ["realm", "Discovers and joins domains, configuring SSSD"],
      ["Winbind", "Samba's alternative for AD integration"], ["LDAP", "Directory protocol for users and groups"], ["Kerberos", "Ticket-based authentication (kinit, klist)"], ["Polkit", "Authorises privileged actions for unprivileged processes"]),
    C("must", "Kerberos needs accurate clocks; time drift breaks logins.", "")], ""),
  S("technical", "Technical explanation", "PAM module types", [
    T(["Type", "Purpose"], ["auth", "Verify identity (password, MFA)"], ["account", "Is the account allowed now (expiry, time)?"], ["password", "Rules for changing passwords"], ["session", "Set up and tear down the session"]),
    C("tip", "Keep a root session open while editing PAM files so a mistake doesn't lock you out.", "")], ""),
  S("example", "Real-world example", "Joining Active Directory", [
    LOG("# realm discover corp.example.com", "# realm join --user=admin corp.example.com", "# id alice@corp.example.com", "uid=1855201104(alice@corp.example.com) gid=... groups=...domain users@corp.example.com",
        "# realm permit -g 'linux-admins@corp.example.com'"),
    C("compare", "realm configured SSSD; permit limited logins to one AD group.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which PAM module type checks whether an account is expired or allowed to log in at this time?", ["account", "auth", "password", "session"], 0,
        ["Correct.", "Verifies identity.", "Handles password changes.", "Sets up the session."], "Is the account allowed?",
        [("Which command shows a user's current Kerberos tickets?", ["klist", "kinit -l", "realm list", "getent krb"], 0,
          ["Correct.", "kinit gets a ticket.", "Shows joined realms.", "Not a database."])])], ""),
 ] + tail(["'PAM stores passwords.' It runs modules that check them.", "'SSSD only works with AD.' It supports LDAP and Kerberos too.", "'Polkit is a firewall.' It authorises privileged actions."],
          ("Test PAM changes in a second session before logging out.", ""), ["PAM types: auth, account, password, session.", "SSSD/realm, Winbind, LDAP, Kerberos, Samba.", "Polkit for privileged actions."],
          [("Where are PAM configuration files for each service?", ["/etc/pam.d/", "/etc/security/pam.conf only", "/lib/pam/", "/var/lib/pam/"], 0,
            ["Correct.", "Older single-file style.", "Modules live under lib directories, not configs.", "State, not config."]),
           ("Which command gets a Kerberos ticket?", ["kinit", "klist", "kdestroy", "realm join"], 0,
            ["Correct.", "Lists tickets.", "Removes tickets.", "Joins a domain."]),
           ("Which component lets a desktop user change network settings after authenticating?", ["Polkit", "logrotate", "auditd", "rsyslog"], 0,
            ["Correct.", "Rotates logs.", "Audits events.", "Forwards logs."]),
           ("Which Samba component integrates Linux with AD for identities?", ["Winbind", "smbclient", "nmbd", "testparm"], 0,
            ["Correct.", "Client tool for shares.", "NetBIOS naming.", "Checks smb.conf syntax."]),
           ("Why do Kerberos logins fail when the server clock is 10 minutes off?", ["Tickets are time-stamped and skew is rejected", "Kerberos needs the same time zone everywhere", "PAM blocks logins after 10 minutes", "SSSD clears its cache hourly"], 0,
            ["Correct.", "Time zone doesn't matter; UTC time does.", "Not a PAM rule.", "Not the reason."])]))

L2 = mk(M, 2, ["3.1"], "Logging and auditing", SRC,
 head("Records you can trust", ["Logs tell you what happened; audit records prove who did what. The journal, rsyslog, logrotate and auditd each play a part."],
      ("Expect journalctl filters, log rotation and audit rules.", ""),
      ["Filter the journal", "Configure rsyslog and logrotate", "Write and search audit rules"],
      ("Classic: record writes to /etc/shadow = auditd watch rule; search = ausearch -k.", "")) + [
  S("concept", "Conceptual explanation", "The logging pieces", [
    T(["Tool", "Role"], ["systemd-journald", "Collects logs; query with journalctl"], ["rsyslog", "Writes text logs in /var/log and forwards to central servers"], ["logrotate", "Rotates, compresses and expires logs"], ["auditd", "Kernel audit events for security records"]),
    C("must", "The journal may be volatile; set Storage=persistent in journald.conf to keep logs across reboots.", "")], ""),
  S("technical", "Technical explanation", "Commands", [
    T(["Task", "Command"], ["Logs for a unit since boot", "journalctl -u sshd -b"], ["Follow live", "journalctl -f"], ["Errors only", "journalctl -p err"], ["Watch a file", "auditctl -w /etc/shadow -p wa -k shadow"],
      ["Persistent rule", "Add to /etc/audit/rules.d/*.rules"], ["Search", "ausearch -k shadow -i"], ["Summary report", "aureport"]),
    C("tip", "Forward logs to a central server so an attacker on one host can't erase the evidence.", "")], ""),
  S("example", "Real-world example", "Who changed sudoers?", [
    LOG("# cat /etc/audit/rules.d/sudoers.rules", "-w /etc/sudoers -p wa -k sudoers", "-w /etc/sudoers.d/ -p wa -k sudoers", "# ausearch -k sudoers -i | grep -E 'auid|exe'", "auid=jsmith ... exe=/usr/bin/vim"),
    C("compare", "auid shows the original login user even after sudo.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which command shows only error-level and worse messages from the journal?", ["journalctl -p err", "journalctl -k", "journalctl --vacuum-size=1G", "journalctl --verify"], 0,
        ["Correct.", "Kernel messages only.", "Deletes old logs.", "Checks journal file integrity."], "Priority filter.",
        [("Where should a persistent audit rule be saved?", ["/etc/audit/rules.d/", "/var/log/audit/", "/etc/rsyslog.d/", "/etc/logrotate.d/"], 0,
          ["Correct.", "Audit logs, not rules.", "rsyslog config.", "Rotation config."])])], ""),
 ] + tail(["'auditctl rules survive reboot.' Save them in rules.d.", "'The journal always persists.' Check Storage=.", "'Local logs are enough evidence.' Forward them centrally."],
          ("Tag audit rules with -k so searches are easy.", ""), ["journalctl filters: -u, -b, -f, -p, --since.", "rsyslog, logrotate.", "auditctl, rules.d, ausearch, aureport."],
          [("Which tool rotates and compresses old log files?", ["logrotate", "journalctl -r", "auditctl -r", "rsyslogd -r"], 0,
            ["Correct.", "Shows newest first.", "Sets a rate limit.", "Not rotation."]),
           ("Which journalctl option shows logs from the current boot only?", ["-b", "-k", "-x", "-o"], 0,
            ["Correct.", "Kernel messages.", "Adds explanations.", "Output format."]),
           ("Which audit field identifies the original login user after sudo?", ["auid", "uid", "pid", "ses"], 0,
            ["Correct.", "Effective user, which may be root.", "Process ID.", "Session number."]),
           ("Which command produces summary reports from audit logs?", ["aureport", "ausearch -v", "auditctl -s", "journalctl -a"], 0,
            ["Correct.", "Version only.", "Status of the audit system.", "Shows all fields."]),
           ("Why forward logs to a central server?", ["To preserve evidence if a host is compromised", "To speed up the local disk", "To remove the need for log rotation", "To encrypt logs on the source host"], 0,
            ["Correct.", "Not the goal.", "Rotation is still needed.", "Forwarding doesn't encrypt local files."])]))

L3 = mk(M, 3, ["3.4"], "Account hardening", SRC,
 head("Making accounts hard to abuse", ["Most break-ins use valid credentials. Strong password policy, MFA, lockouts, restricted shells and not working as root shrink that risk."],
      ("Expect password policy settings and lockout modules.", ""),
      ["Set password complexity, length, history and expiry", "Lock accounts after failed logins", "Use restricted shells and avoid working as root"],
      ("Classic: lock after repeated failures = pam_faillock (pam_tally2 on older systems).", "")) + [
  S("concept", "Conceptual explanation", "Controls", [
    T(["Control", "Mechanism"], ["Length and complexity", "pam_pwquality (/etc/security/pwquality.conf)"], ["History", "pam_pwhistory remember=N"], ["Expiry", "chage, /etc/login.defs"], ["Lockout", "pam_faillock (faillock --user to view/reset)"],
      ["MFA", "PAM modules for OTP or hardware keys"], ["Breach checks", "Reject passwords found in known breach lists"], ["Restricted shells", "/sbin/nologin for service accounts; rbash for limited users"]),
    C("must", "Long passphrases beat complex short passwords; check against breach lists.", "")], ""),
  S("technical", "Technical explanation", "Avoid running as root", [
    UL("Use personal accounts and sudo for admin tasks.", "Disable direct root SSH: PermitRootLogin no.", "Give service accounts nologin shells and only the permissions they need.",
       "Review accounts with UID 0: awk -F: '$3==0' /etc/passwd should show only root."),
    C("tip", "faillock --user alice --reset unlocks a locked account after verifying the user.", "")], ""),
  S("example", "Real-world example", "Brute force stopped", [
    LOG("# grep pam_faillock /etc/pam.d/system-auth", "auth required pam_faillock.so preauth deny=5 unlock_time=900", "# faillock --user web", "web: When  Type  Source  Valid", "2026-12-10 09:31:02 RHOST 203.0.113.50 V (x5)"),
    C("compare", "Five failures locked the account for 15 minutes and recorded the source.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which file sets minimum password length and complexity on most modern distributions?", ["/etc/security/pwquality.conf", "/etc/login.defs only", "/etc/shadow", "/etc/sudoers"], 0,
        ["Correct.", "Sets ageing defaults; complexity is pwquality.", "Stores hashes.", "sudo rules."], "Quality rules.",
        [("Which check finds accounts other than root with UID 0?", ["awk -F: '$3==0' /etc/passwd", "grep root /etc/group", "id -u root", "lastlog -u 0"], 0,
          ["Correct.", "Group membership only.", "Shows root's UID.", "Login times."])])], ""),
 ] + tail(["'Complexity rules alone make passwords strong.' Length and breach checks matter more.", "'Locking stops all logins.' SSH keys may still work.", "'Working as root is faster and fine.' Use sudo."],
          ("Review lockout logs; repeated sources are attack indicators.", ""), ["pwquality, pwhistory, chage.", "pam_faillock (pam_tally2 legacy), MFA.", "nologin, rbash, no root SSH, single UID 0."],
          [("Which command resets the failed-login counter for alice?", ["faillock --user alice --reset", "passwd -u alice", "chage -d 0 alice", "usermod -U alice"], 0,
            ["Correct.", "Unlocks a locked password, not faillock.", "Forces a password change.", "Unlocks the password field."]),
           ("Which shell should a service account use?", ["/sbin/nologin", "/bin/bash", "/bin/zsh", "/bin/sh"], 0,
            ["Correct.", "Interactive.", "Interactive.", "Interactive."]),
           ("Which sshd setting blocks direct root logins?", ["PermitRootLogin no", "PasswordAuthentication yes", "UsePAM no", "AllowUsers root"], 0,
            ["Correct.", "Allows passwords.", "Disables PAM checks.", "Allows root."]),
           ("Which module prevents reuse of recent passwords?", ["pam_pwhistory", "pam_limits", "pam_motd", "pam_env"], 0,
            ["Correct.", "Resource limits.", "Message of the day.", "Environment variables."]),
           ("What does rbash do?", ["Restricts what a user can do in the shell", "Encrypts the commands the user types", "Runs Bash with root privileges", "Logs every keystroke to the journal"], 0,
            ["Correct.", "rbash doesn't encrypt anything.", "It restricts; it doesn't elevate.", "Keystroke logging is a different tool."])], "Module 10 complete."))

LESSONS = [L1, L2, L3]
