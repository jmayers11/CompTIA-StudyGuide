"""CySA+ exhibit rewrites, round 2 (Validation exam 18, to ~45%)."""
X = {
'#15wjm535': dict(q="An analyst investigating spoofed mail needs these DNS records for vendor-pay.example:\nTXT v=spf1 ...\nTXT selector._domainkey ...\nTXT _dmarc ...\nWhich tool is BEST suited to check whether they are published and valid?"),
'#kdzv2z2i': dict(q="An analyst's Splunk notes read:\nIndex: wineventlog\nNeed: all failed Windows logons (event 4625)\nSource: only from 198.51.100.7\nWhich Splunk query is BEST?"),
'#c7v71v': dict(q="EDR on a server recorded:\nrundll32.exe C:\\Windows\\System32\\comsvcs.dll, MiniDump 712 C:\\Temp\\l.dmp full\n(PID 712 = lsass.exe)\nWhich ATT&CK tactic covers this activity?"),
'#oc1ks34n': dict(q="Two intrusion records compare as follows:\nIntrusion  Malware     C2 server            Registrant email\nA          LoaderA     vps-11.hostco.example   ops.reg@mailbox.example\nB          StealerB    vps-42.hostco.example   ops.reg@mailbox.example\nWhich Diamond Model feature links them?"),
'#vzj0xx2g': dict(q="A cloud alert reads:\nInstance: i-07ab (web tier)   Status: suspected compromise\nAutoscaling: may replace this instance within the hour\nWhich TWO actions preserve evidence on this VM? (Select TWO.)"),
'#h0qp1q2e': dict(q="EDR on WS-221 shows:\n10:02  locker.exe renaming files to *.lck (2,300 so far)\n10:02  SMB connections to \\\\FS-01\\Shares in progress\nWhat should happen FIRST?"),
'#1ize7683e': dict(q="An incident tracker shows:\nContainment: done\nNow in progress: malware removed from 4 hosts; attacker accounts deleted; exploited VPN flaw patched\nWhich phase is this?"),
'#10u2r273a': dict(q="Eradication notes for a VPN-based intrusion read:\nEntry: valid VPN account bmorris (password stolen)\nAttacker accessed: 3 servers, the password vault export, 2 service accounts\nDone so far: bmorris disabled\nWhat must be confirmed before declaring eradication complete?"),
'#1e3paov1j': dict(q="Remediation delay reasons logged last quarter:\nWaiting for maintenance window: 61%\nVendor testing: 18%\nNo owner: 12%\nOther: 9%\nWhich inhibitor commonly delays remediation of servers here?"),
'#f9jgus38': dict(q="A remediation ticket reads:\nFinding: critical patch for app-srv-04\nOwner: 'Patch breaks ClaimsLink 3.2, which our customer contract requires us to run until renewal in Q4.'\nWhich inhibitor is this?"),
'#14zswyk1v': dict(q="A remediation ticket's history reads:\nChange ticket CHG-8812: 'completed' (owner)\nScanner: last scan before the change still shows the finding\nWhat should the team do to confirm the finding is closed?"),
'#1u1ezre28': dict(q="The SOC's monthly slide reads:\n'We handled 1,200 alerts last month.'\nNot shown: true-positive rate, incidents confirmed, time to detect/respond\nWhy is this weak on its own?"),
'#19i5q5y1k': dict(q="A draft incident report's sections contain:\nRoot cause: (blank)\nAppendix: attacker's suspected nationality; full SIEM alert history; all open vulnerabilities\nForensics: entry via unpatched VPN appliance (CVE-2026-0101)\nWhat belongs in the root cause section?"),
}
