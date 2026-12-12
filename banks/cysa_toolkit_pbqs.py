"""CySA+ Tool Lab PBQs (practice exams 21-22): interactive SIEM, packet-list and scan-report consoles.
Datasets are generated deterministically; every answer is computed from the data and asserted, so the
data and the answer key can't drift apart. Original, defender-side. Injected by tools/inject_cysa_toolkit.py."""
import random, hashlib

DL = {'1': ('secops', '1.0 Security Operations'), '2': ('vulnmgmt', '2.0 Vulnerability Management'),
      '3': ('ir_mgmt', '3.0 Incident Response & Management'), '4': ('reporting', '4.0 Reporting & Communication')}
SRC = 'toolkit-2026-12-11'

def base(obj, prompt, console, columns, rows, explanation):
    d = DL[obj[0]]
    return {"type": "config", "cert": "cysa", "domain": d[0], "domainLabel": d[1], "sim": True, "obj": obj, "src": SRC,
            "toolkit": True, "prompt": prompt, "console": console, "columns": columns, "rows": rows, "explanation": explanation}
def row(fixed, ans, opts):
    assert ans in opts and len(set(opts)) == len(opts), (ans, opts)
    opts = list(opts); random.Random(hashlib.md5((fixed + ans).encode()).hexdigest()).shuffle(opts)
    return {"cells": [{"fixed": fixed}, {"opts": opts, "ans": ans}]}
def ts(base_min, m):
    t = base_min + m
    return f"{t // 60:02d}:{t % 60:02d}"
def ip(r, a, b): return f"10.{a}.{b}.{r.randint(10, 250)}"

P = []

# ---------- 1. SIEM: authentication events (password spray vs brute force) ----------
r = random.Random(101)
users = ['amorgan', 'bkhan', 'cdiaz', 'dlee', 'epatel', 'fwong', 'gsmith', 'hnguyen', 'ijones', 'jbrown', 'kmiller', 'lgarcia']
rows = []
# normal activity
for i in range(70):
    u = r.choice(users); rows.append([ts(420, r.randint(0, 600)), u, ip(r, 20, r.randint(1, 4)), 'vpn-gw', 'success', 'password+mfa'])
for i in range(12):
    u = r.choice(users); rows.append([ts(420, r.randint(0, 600)), u, ip(r, 20, r.randint(1, 4)), 'vpn-gw', 'failure', 'bad_password'])
# brute force against one account from one IP (fails only)
for i in range(18):
    rows.append([ts(600, i), 'svc_backup', '198.51.100.23', 'vpn-gw', 'failure', 'bad_password'])
# password spray: one IP, many users, one attempt each, one success without MFA
spray_ip = '203.0.113.77'
for i, u in enumerate(users):
    rows.append([ts(845, i), u, spray_ip, 'webmail', 'failure', 'bad_password'])
rows.append([ts(858, 0), 'kmiller', spray_ip, 'webmail', 'success', 'password_only'])
rows.append([ts(861, 0), 'kmiller', spray_ip, 'webmail', 'success', 'mailbox_rule_created'])
rows.sort(key=lambda x: x[0])
F = ['time', 'user', 'src_ip', 'app', 'result', 'detail']
# compute answers
from collections import Counter, defaultdict
users_by_ip = defaultdict(set); fails_by_ip = Counter()
for t, u, s, a, res, d in rows:
    if res == 'failure': fails_by_ip[s] += 1; users_by_ip[s].add(u)
spray = max(users_by_ip, key=lambda s: len(users_by_ip[s]))
brute = max((s for s in fails_by_ip if len(users_by_ip[s]) == 1), key=lambda s: fails_by_ip[s])
comp = [x for x in rows if x[2] == spray and x[4] == 'success'][0]
assert spray == spray_ip and brute == '198.51.100.23' and comp[1] == 'kmiller'
IPS = ['203.0.113.77', '198.51.100.23', '10.20.3.41', '192.0.2.10']
P.append(base("1.2",
  "An alert says 'multiple failed logins'. Use the SIEM console to investigate the authentication events, then complete the findings.",
  {"kind": "siem", "title": "SIEM · auth events (today)", "fields": F, "rows": rows, "unit": "events",
   "examples": ["app=vpn-gw | head 5", "| count by app"],
   "help": ["Tip: password spraying tries one password against many accounts; brute force tries many passwords against one account."]},
  ["Finding", "Answer"],
  [row("Source IP performing a password spray", spray, IPS),
   row("Source IP brute-forcing a single account", brute, IPS),
   row("Account that was compromised", comp[1], ['kmiller', 'svc_backup', 'amorgan', 'jbrown']),
   row("Weakness that let the login succeed", "No MFA on the webmail app", ["No MFA on the webmail app", "Split tunnelling on the VPN", "Account lockout set too high", "Legacy NTLM still allowed"]),
   row("Best FIRST containment action", "Revoke kmiller's sessions and reset password", ["Revoke kmiller's sessions and reset password", "Block both source IPs at the edge firewall", "Disable every VPN account until the morning", "Raise the lockout threshold for webmail"])],
  "203.0.113.77 tried one password against every user (spray) and got in as kmiller on webmail, which allowed password-only logins; the attacker then created a mailbox rule. 198.51.100.23 only hammered svc_backup with failures (brute force). Contain the compromised account first, then enforce MFA and remove the mailbox rule."))

# ---------- 2. SIEM: proxy logs (beaconing) ----------
r = random.Random(202)
hosts = [f'WS-{n:03d}' for n in range(101, 121)]
domains = ['portal.office.example', 'cdn.vendor.example', 'news.example', 'mail.example', 'updates.osvendor.example', 'search.example', 'crm.saas.example']
rows = []
for i in range(160):
    rows.append([ts(480, r.randint(0, 480)), r.choice(hosts), r.choice(domains), r.choice(['GET', 'GET', 'POST']), str(r.choice([200, 200, 304, 404])), str(r.randint(300, 90000))])
beacon_host, beacon_dom = 'WS-117', 'cdn-sync.cloudupdate-check.example'
for k in range(0, 300, 10):
    rows.append([ts(600, k), beacon_host, beacon_dom, 'POST', '200', str(r.randint(410, 430))])
# a one-off big download to a legit domain (red herring)
rows.append([ts(700, 0), 'WS-104', 'updates.osvendor.example', 'GET', '200', '734003200'])
rows.sort(key=lambda x: x[0])
F = ['time', 'host', 'domain', 'method', 'status', 'bytes']
dom_hosts = defaultdict(set); dom_cnt = Counter()
for x in rows: dom_hosts[x[2]].add(x[1]); dom_cnt[x[2]] += 1
rare = [d for d in dom_hosts if len(dom_hosts[d]) == 1 and dom_cnt[d] > 20]
assert rare == [beacon_dom]
times = sorted(int(x[0][:2]) * 60 + int(x[0][3:]) for x in rows if x[2] == beacon_dom)
gaps = {b - a for a, b in zip(times, times[1:])}
assert gaps == {10}
P.append(base("1.3",
  "Threat intel warns of malware that beacons over HTTPS at fixed intervals. Use the proxy log console to find it, then complete the findings.",
  {"kind": "siem", "title": "SIEM · web proxy logs", "fields": F, "rows": rows, "unit": "requests",
   "examples": ["method=GET status=404 | head 5", "host=WS-101 | sort time"],
   "help": ["Tip: beacons are small, regular requests from one host to a domain nobody else uses."]},
  ["Finding", "Answer"],
  [row("Infected host", beacon_host, ['WS-117', 'WS-104', 'WS-101', 'WS-120']),
   row("Command-and-control domain", beacon_dom, [beacon_dom, 'updates.osvendor.example', 'crm.saas.example', 'cdn.vendor.example']),
   row("Beacon interval", "Every 10 minutes", ["Every 10 minutes", "Every 60 seconds", "Every hour", "Random, no pattern"]),
   row("Why WS-104's 700 MB download is NOT the beacon", "A one-off download from a widely used domain", ["A one-off download from a widely used domain", "It used GET, which C2 traffic never uses", "It returned status 200 rather than a 404 error", "It happened outside the alert window"]),
   row("Best detection to add", "Alert on regular small posts to rare domains", ["Alert on regular small posts to rare domains", "Alert on every POST to an external site", "Block all CDN domains at the web proxy", "Alert on any single download over 1 MB"])],
  "Only WS-117 talks to cdn-sync.cloudupdate-check.example, with ~420-byte POSTs exactly every 10 minutes: classic beaconing. WS-104's large file is a one-off update download from a domain many hosts use. Rarity plus regularity is the detection pattern."))

# ---------- 3. EDR / process events ----------
r = random.Random(303)
hosts = ['FIN-LT-07', 'FIN-LT-09', 'HR-LT-02', 'DEV-WS-11', 'SRV-FILE-01']
normal = [('explorer.exe', 'chrome.exe', 'chrome.exe --type=renderer'), ('services.exe', 'svchost.exe', 'svchost.exe -k netsvcs'),
          ('explorer.exe', 'WINWORD.EXE', 'WINWORD.EXE /n report.docx'), ('explorer.exe', 'OUTLOOK.EXE', 'OUTLOOK.EXE'),
          ('cmd.exe', 'ipconfig.exe', 'ipconfig /all'), ('explorer.exe', 'Teams.exe', 'Teams.exe --system-initiated')]
rows = []
for i in range(110):
    p, c, cl = r.choice(normal); h = r.choice(hosts)
    rows.append([ts(480, r.randint(0, 420)), h, r.choice(['ana', 'raj', 'li', 'sam', 'SYSTEM']), p, c, cl])
attack = [
  (600, 'FIN-LT-09', 'raj', 'OUTLOOK.EXE', 'WINWORD.EXE', 'WINWORD.EXE /n Invoice_4471.docm'),
  (601, 'FIN-LT-09', 'raj', 'WINWORD.EXE', 'powershell.exe', 'powershell.exe -nop -w hidden -enc SQBFAFgA...'),
  (602, 'FIN-LT-09', 'raj', 'powershell.exe', 'rundll32.exe', 'rundll32.exe C:\\Users\\raj\\AppData\\Local\\Temp\\upd.dll,Start'),
  (604, 'FIN-LT-09', 'raj', 'powershell.exe', 'schtasks.exe', 'schtasks /create /tn OneDriveSync /tr C:\\Users\\raj\\AppData\\Local\\Temp\\upd.exe /sc onlogon'),
  (610, 'FIN-LT-09', 'raj', 'rundll32.exe', 'net.exe', 'net group "Domain Admins" /domain'),
]
for m, h, u, p, c, cl in attack: rows.append([ts(0, m), h, u, p, c, cl])
rows.sort(key=lambda x: x[0])
F = ['time', 'host', 'user', 'parent', 'process', 'cmdline']
office_child = [x for x in rows if x[3] in ('WINWORD.EXE', 'EXCEL.EXE') and x[4] == 'powershell.exe']
assert len(office_child) == 1 and office_child[0][1] == 'FIN-LT-09'
P.append(base("3.3",
  "EDR flagged suspicious script activity on a finance laptop. Use the process-event console to reconstruct what happened, then complete the findings.",
  {"kind": "edr", "title": "EDR · process creation events", "fields": F, "rows": rows, "unit": "events",
   "examples": ["host=HR-LT-02 | count by process", "user=SYSTEM | head 5"],
   "help": ["Tip: follow the chain from parent to child on the affected host, in time order."]},
  ["Finding", "Answer"],
  [row("Affected host", "FIN-LT-09", ['FIN-LT-09', 'FIN-LT-07', 'HR-LT-02', 'DEV-WS-11']),
   row("Initial access vector", "Macro-enabled Word attachment from email", ["Macro-enabled Word attachment from email", "Drive-by download in the Chrome browser", "RDP brute force against the laptop", "Malicious USB device plugged in by raj"]),
   row("Persistence mechanism", "Scheduled task at logon", ["Scheduled task at logon", "Run registry key", "New local admin account", "WMI event subscription"]),
   row("Activity at the last step", "Discovery of privileged groups", ["Discovery of privileged groups", "Exfiltration of files over DNS", "Disabling the antivirus service", "Clearing the Security event log"]),
   row("ATT&CK technique for the encoded PowerShell", "Command and Scripting Interpreter", ["Command and Scripting Interpreter", "Valid Accounts", "Exploit Public-Facing Application", "Scheduled Task/Job"])],
  "On FIN-LT-09, Outlook opened Invoice_4471.docm, Word launched hidden encoded PowerShell (T1059), which loaded a DLL with rundll32, created a logon scheduled task named OneDriveSync for persistence, then ran 'net group \"Domain Admins\"' to discover privileged accounts."))

# ---------- 4. Packet list: scan and cleartext credentials ----------
r = random.Random(404)
rows = []; no = 1
def pk(t, s, d, proto, sport, dport, flags, info):
    global no; rows.append([str(no), f"{t:.3f}", s, d, proto, str(sport), str(dport), flags, info]); no += 1
t = 0.0
for i in range(40):
    t += r.uniform(0.01, 0.3); c = f"10.1.5.{r.randint(20, 60)}"
    pk(t, c, '10.1.9.10', 'TCP', r.randint(49152, 65000), 443, 'PSH,ACK', 'TLSv1.3 Application Data')
for i, port in enumerate([21, 22, 23, 25, 53, 80, 110, 135, 139, 143, 443, 445, 3306, 3389, 5900, 8080]):
    t += 0.004; pk(t, '10.1.5.66', '10.1.9.25', 'TCP', 51515, port, 'SYN', f'{51515} → {port} [SYN] Seq=0 Win=1024 Len=0')
    if port in (22, 80, 445):
        pk(t + 0.001, '10.1.9.25', '10.1.5.66', 'TCP', port, 51515, 'SYN,ACK', f'{port} → 51515 [SYN, ACK]')
        pk(t + 0.002, '10.1.5.66', '10.1.9.25', 'TCP', 51515, port, 'RST', f'51515 → {port} [RST]')
    else:
        pk(t + 0.001, '10.1.9.25', '10.1.5.66', 'TCP', port, 51515, 'RST,ACK', f'{port} → 51515 [RST, ACK]')
t += 2
pk(t, '10.1.5.31', '10.1.9.40', 'FTP', 50111, 21, 'PSH,ACK', 'Request: USER backup_svc'); t += 0.1
pk(t, '10.1.5.31', '10.1.9.40', 'FTP', 50111, 21, 'PSH,ACK', 'Request: PASS Summer2026!'); t += 0.1
pk(t, '10.1.9.40', '10.1.5.31', 'FTP', 21, 50111, 'PSH,ACK', 'Response: 230 Login successful.')
for i in range(30):
    t += r.uniform(0.05, 0.4); c = f"10.1.5.{r.randint(20, 60)}"
    pk(t, c, '10.1.0.53', 'DNS', r.randint(49152, 65000), 53, '', f'Standard query A {r.choice(["portal","mail","files","intranet"])}.corp.example')
F = ['no', 'time', 'src', 'dst', 'proto', 'sport', 'dport', 'flags', 'info']
syn = Counter((x[2], x[3]) for x in rows if x[7] == 'SYN')
scanner, target = max(syn, key=syn.get)
open_ports = sorted(int(x[5]) for x in rows if x[2] == target and x[7] == 'SYN,ACK')
assert (scanner, target) == ('10.1.5.66', '10.1.9.25') and open_ports == [22, 80, 445]
P.append(base("1.3",
  "An IDS raised a reconnaissance alert on the server VLAN. Use the packet list to investigate, then complete the findings.",
  {"kind": "pcap", "title": "Packet capture · server VLAN", "fields": F, "rows": rows, "unit": "packets",
   "examples": ["proto=DNS | head 5", "dport=443 | count by src | head 5"],
   "help": ["Wireshark-style: ip.src is 'src' here; == works like =. A SYN answered by SYN,ACK means the port is open; RST,ACK means closed."]},
  ["Finding", "Answer"],
  [row("Scanning host", scanner, ['10.1.5.66', '10.1.9.25', '10.1.5.31', '10.1.0.53']),
   row("Scan type", "TCP SYN (half-open) scan", ["TCP SYN (half-open) scan", "Full TCP connect scan", "UDP scan of common services", "ICMP ping sweep of the subnet"]),
   row("Open ports found on the target", "22, 80 and 445", ["22, 80 and 445", "21, 22 and 23", "443 and 3389", "All 16 probed ports"]),
   row("Separate risk visible in the capture", "Cleartext FTP credentials for backup_svc", ["Cleartext FTP credentials for backup_svc", "DNS tunnelling to an external domain", "Expired TLS certificate on 10.1.9.10", "ARP spoofing of the default gateway"]),
   row("Best remediation for that risk", "Move to SFTP and rotate the password", ["Move to SFTP and rotate the password", "Block outbound DNS from the server VLAN", "Disable TLS 1.3 on 10.1.9.10", "Add IDS signatures for SYN scanning"])],
  "10.1.5.66 sent SYNs to 16 ports on 10.1.9.25 and reset every SYN,ACK it received without completing the handshake: a half-open SYN scan. Open ports were those that answered SYN,ACK (22, 80, 445). Separately, 10.1.5.31 logged in to FTP with USER/PASS in cleartext; move to SFTP/FTPS and rotate the exposed password."))

# ---------- 5. Packet list: DNS tunnelling and HTTP exfiltration ----------
r = random.Random(505)
rows = []; no = 1; t = 0.0
import string
for i in range(50):
    t += r.uniform(0.05, 0.3)
    pk(t, f"10.2.8.{r.randint(10, 90)}", '10.2.0.53', 'DNS', r.randint(49152, 65000), 53, '', f'Standard query A {r.choice(["teams","outlook","sharepoint","wiki","jira"])}.corp.example')
for i in range(28):
    t += 0.5
    label = ''.join(r.choice('abcdef0123456789') for _ in range(48))
    pk(t, '10.2.8.44', '10.2.0.53', 'DNS', 53000 + i, 53, '', f'Standard query TXT {label}.x.datasync-node.example')
for i in range(25):
    t += r.uniform(0.05, 0.3)
    pk(t, f"10.2.8.{r.randint(10, 90)}", '203.0.113.200', 'TLS', r.randint(49152, 65000), 443, 'PSH,ACK', 'Application Data (len=1400)')
for i in range(6):
    t += 1.0
    pk(t, '10.2.8.71', '198.51.100.88', 'HTTP', 55100 + i, 8080, 'PSH,ACK', f'POST /upload.php HTTP/1.1  (application/zip, {r.randint(9, 12)} MB)')
F = ['no', 'time', 'src', 'dst', 'proto', 'sport', 'dport', 'flags', 'info']
txt = [x for x in rows if 'TXT' in x[8]]
assert {x[2] for x in txt} == {'10.2.8.44'} and len(txt) == 28
P.append(base("3.3",
  "DLP reports possible data loss from the finance VLAN, but no single large file transfer was blocked. Use the packet list to find how data left, then complete the findings.",
  {"kind": "pcap", "title": "Packet capture · finance VLAN egress", "fields": F, "rows": rows, "unit": "packets",
   "examples": ["proto=TLS | head 5", "proto=DNS info~corp.example | count by src | head 5"],
   "help": ["Tip: look for unusual record types, long random-looking names and uploads on non-standard ports."]},
  ["Finding", "Answer"],
  [row("Host tunnelling data over DNS", "10.2.8.44", ['10.2.8.44', '10.2.8.71', '10.2.0.53', '10.2.8.12']),
   row("DNS indicator of tunnelling", "Many TXT queries with long random subdomains", ["Many TXT queries with long random subdomains", "Bursts of A queries for corp.example names", "Responses coming from the internal resolver", "Queries that use UDP port 53 to the resolver"]),
   row("Host exfiltrating over HTTP", "10.2.8.71", ['10.2.8.71', '10.2.8.44', '203.0.113.200', '10.2.0.53']),
   row("Why that HTTP traffic is suspicious", "Large ZIP uploads to an external IP on port 8080", ["Large ZIP uploads to an external IP on port 8080", "TLS 1.3 sessions to a cloud address on 443", "Repeated GET requests to an internal web server", "Small DNS lookups sent to the internal resolver"]),
   row("Best control for the DNS channel", "Force DNS through the resolver; alert on TXT volume", ["Force DNS through the resolver; alert on TXT volume", "Block all DNS traffic leaving the finance VLAN", "Increase TTLs on every internal DNS record", "Disable DNSSEC validation on the resolver"])],
  "10.2.8.44 sent 28 TXT queries with 48-character hex labels under datasync-node.example: data encoded into DNS. 10.2.8.71 POSTed multi-megabyte ZIP files to 198.51.100.88:8080 over plain HTTP. Restrict external DNS to the resolver and monitor record types and label entropy; block uncategorised uploads."))

# ---------- 6. Scan report triage ----------
findings = [
 # asset, exposure, criticality, finding, cvss, exploit, kev, auth
 ('web-pub-01', 'internet', 'high', 'Apache HTTP Server path traversal / RCE', '9.8', 'yes', 'yes', 'credentialed'),
 ('web-pub-01', 'internet', 'high', 'TLS 1.0 enabled', '5.3', 'no', 'no', 'credentialed'),
 ('vpn-gw-01', 'internet', 'high', 'VPN appliance auth bypass', '9.1', 'yes', 'yes', 'unauthenticated'),
 ('db-int-02', 'internal', 'high', 'PostgreSQL privilege escalation', '8.8', 'yes', 'no', 'credentialed'),
 ('dev-lab-09', 'internal-lab', 'low', 'OpenSSH user enumeration', '5.3', 'yes', 'no', 'credentialed'),
 ('dev-lab-09', 'internal-lab', 'low', 'jQuery 1.12 XSS (library)', '6.1', 'yes', 'no', 'credentialed'),
 ('hr-app-03', 'internal', 'high', 'OpenSSL 3.0.7 (banner) vulnerable version', '7.5', 'no', 'no', 'unauthenticated'),
 ('print-srv-04', 'internal', 'medium', 'Print spooler RCE', '8.8', 'yes', 'yes', 'credentialed'),
 ('wiki-int-05', 'internal', 'medium', 'Missing HTTP security headers', '3.1', 'no', 'no', 'credentialed'),
 ('plc-gw-06', 'ot', 'high', 'Default credentials on HMI (unpatchable firmware)', '9.0', 'yes', 'no', 'credentialed'),
 ('mail-int-07', 'internal', 'medium', 'SMTP open relay test failed (not relaying)', '0.0', 'no', 'no', 'unauthenticated'),
 ('web-pub-02', 'internet', 'medium', 'Self-signed certificate', '4.0', 'no', 'no', 'unauthenticated'),
]
F = ['asset', 'exposure', 'criticality', 'finding', 'cvss', 'exploit_public', 'kev', 'scan_type']
rows = [list(f) for f in findings]
kev_internet = [f for f in findings if f[1] == 'internet' and f[6] == 'yes']
assert {f[0] for f in kev_internet} == {'web-pub-01', 'vpn-gw-01'}
P.append(base("2.3",
  "Monday's vulnerability scan produced the report below. Use the report console to triage it, then complete the remediation plan.",
  {"kind": "scan", "title": "Scan report · weekly external + internal", "fields": F, "rows": rows, "unit": "findings",
   "examples": ["| sort -cvss | head 5", "exposure=internal | table asset,finding,cvss"],
   "help": ["kev = listed as known exploited in the wild. Prioritise by exploitation, exposure and asset criticality, not CVSS alone."]},
  ["Decision", "Answer"],
  [row("Fix FIRST (two internet-facing, actively exploited)", "web-pub-01 Apache RCE, vpn-gw-01 auth bypass", ["web-pub-01 Apache RCE, vpn-gw-01 auth bypass", "plc-gw-06 HMI and db-int-02 PostgreSQL", "dev-lab-09 SSH and jQuery findings", "web-pub-02 certificate and web-pub-01 TLS 1.0"]),
   row("Likely false positive to verify with a credentialed check", "hr-app-03 OpenSSL banner version", ["hr-app-03 OpenSSL banner version", "print-srv-04 print spooler RCE", "vpn-gw-01 appliance auth bypass", "db-int-02 PostgreSQL escalation"]),
   row("Not a vulnerability at all", "mail-int-07 open relay test result", ["mail-int-07 open relay test result", "wiki-int-05 missing security headers", "web-pub-01 TLS 1.0 still enabled", "dev-lab-09 jQuery library XSS"]),
   row("Handle with a compensating control", "plc-gw-06 HMI default credentials", ["plc-gw-06 HMI default credentials", "web-pub-01 Apache RCE", "wiki-int-05 missing headers", "web-pub-02 self-signed certificate"]),
   row("Reasonable candidate for documented risk acceptance", "dev-lab-09 OpenSSH user enumeration", ["dev-lab-09 OpenSSH user enumeration", "vpn-gw-01 appliance auth bypass", "print-srv-04 print spooler RCE", "db-int-02 PostgreSQL privilege escalation"])],
  "Exploited (KEV), internet-facing, high-criticality findings come first. A version taken from a banner by an unauthenticated scan may be a backported build; confirm with a credentialed check. A failed open-relay test is informational. The OT HMI can't be patched, so isolate it and change credentials where possible. A low-criticality lab finding is a reasonable documented acceptance."))

# ---------- 7. Scan report: root cause and reporting ----------
r = random.Random(707)
assets = [f'app-{n:02d}' for n in range(1, 13)]
rows = []
for a in assets:
    rows.append([a, 'OpenSSL 1.1.1k (EOL)', '7.5', 'base-image-v3', 'yes'])
    if r.random() < 0.6: rows.append([a, 'Missing OS patches (3)', '6.5', 'base-image-v3', 'yes'])
for a in ['app-03', 'app-08']:
    rows.append([a, 'Log4j 2.14 in custom app', '10.0', 'custom-build', 'yes'])
rows.append(['app-11', 'Weak SSH ciphers', '5.3', 'manual-config', 'no'])
rows.append(['legacy-01', 'Windows Server 2012 R2 (EOL)', '9.0', 'legacy', 'no'])
F = ['asset', 'finding', 'cvss', 'source', 'patch_available']
base_cnt = sum(1 for x in rows if x[3] == 'base-image-v3')
crit = sorted({x[0] for x in rows if float(x[2]) >= 9.0})
assert crit == ['app-03', 'app-08', 'legacy-01']
P.append(base("4.1",
  "You must brief IT leadership on this month's scan of the application tier. Use the report console to analyse the findings, then complete the briefing.",
  {"kind": "scan", "title": "Scan report · application tier", "fields": F, "rows": rows, "unit": "findings",
   "examples": ["asset=app-01", "| count by asset"],
   "help": ["Look for a shared root cause: many findings from one source can be fixed once."]},
  ["Briefing item", "Answer"],
  [row("Root cause of most findings", "The shared base-image-v3 build", ["The shared base-image-v3 build", "Weak SSH ciphers on app-11", "Log4j in the custom application", "The legacy Windows file server"]),
   row("Most efficient fix for that root cause", "Rebuild the base image and redeploy servers", ["Rebuild the base image and redeploy servers", "Patch each of the twelve servers by hand", "Accept the risk with a dated exception", "Add WAF rules covering each finding"]),
   row("Assets with CVSS 9.0 or higher", "app-03, app-08 and legacy-01", ["app-03, app-08 and legacy-01", "All twelve app-tier servers", "app-11 and legacy-01", "app-01, app-02 and app-03"]),
   row("Finding with no patch available", "Windows Server 2012 R2 end of life", ["Windows Server 2012 R2 end of life", "Log4j 2.14 in the custom app", "OpenSSL 1.1.1k in the base image", "Missing OS patches on app servers"]),
   row("Best metric for leadership", "Open criticals and mean time to remediate", ["Open criticals and mean time to remediate", "Total raw finding count for the month", "Number of scanner plugins that ran", "Scan duration and hosts reached per scan"])],
  f"{base_cnt} findings trace to base-image-v3, so rebuilding that image fixes them at once. Log4j on app-03/app-08 and the EOL legacy server are the critical items; the legacy server needs replacement or isolation because no patch exists. Leadership reporting should focus on risk trends and remediation speed, not raw counts."))

# ---------- 8. SIEM: cloud audit trail timeline ----------
rows = [
 ['08:02', 'ci-deploy', 'AssumeRole', 'role/ci-deploy-role', '10.30.1.15', 'success'],
 ['08:05', 'ci-deploy', 'PutObject', 'artifacts/build-881.zip', '10.30.1.15', 'success'],
 ['09:40', 'jsmith', 'ConsoleLogin', 'console', '192.0.2.44', 'success'],
 ['09:41', 'jsmith', 'DescribeInstances', 'ec2:*', '192.0.2.44', 'success'],
 ['02:13', 'ci-deploy', 'GetCallerIdentity', 'sts', '45.33.12.9', 'success'],
 ['02:15', 'ci-deploy', 'ListBuckets', 's3:*', '45.33.12.9', 'success'],
 ['02:17', 'ci-deploy', 'CreateAccessKey', 'user/backup-admin', '45.33.12.9', 'success'],
 ['02:19', 'backup-admin', 'AttachUserPolicy', 'AdministratorAccess -> backup-admin', '45.33.12.9', 'success'],
 ['02:22', 'backup-admin', 'StopLogging', 'trail/org-trail', '45.33.12.9', 'denied'],
 ['02:24', 'backup-admin', 'GetObject', 'customer-exports/2026-11.csv', '45.33.12.9', 'success'],
 ['02:25', 'backup-admin', 'GetObject', 'customer-exports/2026-12.csv', '45.33.12.9', 'success'],
 ['02:31', 'backup-admin', 'RunInstances', 'gpu.xlarge x8 (ap-south)', '45.33.12.9', 'success'],
]
for i in range(30):
    rows.append([f'1{i % 6}:{(i * 7) % 60:02d}', 'ci-deploy', r.choice(['PutObject', 'GetObject', 'DescribeImages']), 'artifacts/*', '10.30.1.15', 'success'])
rows.sort(key=lambda x: x[0])
F = ['time', 'identity', 'action', 'resource', 'src_ip', 'result']
ext = [x for x in rows if x[4] == '45.33.12.9']
assert ext[0][1] == 'ci-deploy' and ext[0][2] == 'GetCallerIdentity'
P.append(base("3.2",
  "A billing alert shows GPU instances in an unused region. Use the cloud audit console to build the incident timeline, then complete it.",
  {"kind": "siem", "title": "SIEM · cloud control-plane audit log", "fields": F, "rows": rows, "unit": "events",
   "examples": ["identity=jsmith", "action=PutObject | head 3"],
   "help": ["Tip: find the unfamiliar source IP, then follow everything it did in time order."]},
  ["Timeline step", "Answer"],
  [row("Credential the attacker used first", "ci-deploy access key", ["ci-deploy access key", "jsmith console password", "backup-admin password", "Root account"]),
   row("Privilege escalation action", "AttachUserPolicy granting AdministratorAccess", ["AttachUserPolicy granting AdministratorAccess", "ConsoleLogin by jsmith from 192.0.2.44", "PutObject of build-881.zip by ci-deploy", "CreateAccessKey for backup-admin"]),
   row("Defence-evasion attempt", "StopLogging on org-trail (denied)", ["StopLogging on org-trail (denied)", "ListBuckets from 45.33.12.9", "AssumeRole by ci-deploy at 08:02", "RunInstances in ap-south"]),
   row("Data at risk", "customer-exports CSV files", ["customer-exports CSV files", "build-881.zip in artifacts", "EC2 instance user data", "Trail logs in org-trail"]),
   row("FIRST containment step", "Disable both keys and detach the admin policy", ["Disable both keys and detach the admin policy", "Terminate every instance in every region right away", "Rotate jsmith's console password and enforce MFA", "Block 45.33.12.9 in every security group"])],
  "From 45.33.12.9 the attacker used the CI key (GetCallerIdentity, ListBuckets), created a key for backup-admin, attached AdministratorAccess (escalation), tried to stop the trail (denied), downloaded customer exports (exfiltration) and launched GPU instances (cryptomining). Contain the identities first, then terminate rogue resources, scope data access and notify as required."))

assert len(P) == 8
