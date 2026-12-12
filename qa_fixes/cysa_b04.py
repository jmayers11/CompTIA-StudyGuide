# QA batch 4 - CySA+ practice exam 22 (toolkit). Option rewrites only; stems, IDs and keys unchanged.
F = {
 '#w2ykh267': {'o': [
  'The single SHA-256 file hash from the report',
  'The two command-and-control domain names',
  'The rundll32-from-%APPDATA% behaviour',
  'The three C2 IP addresses listed in the report']},
 '#x2w5xq24': {'o': [
  'The general public, through a press release on the incident',
  'Security teams and trusted sharing partners',
  "The finance department, for next year's budget planning",
  'Customers whose data was exposed in the incident']},
 '#1eoje2u3j': {'o': [
  'The disk contains no malware or hidden partitions',
  'The image is now encrypted and safe to transfer',
  'The source disk was write-protected during imaging',
  'The image is an exact copy of the source']},
 '#111rrjz5l': {'o': [
  'A new external scan to confirm the VPN is reachable',
  'A second full rebuild of every affected server and VPN',
  "A press release describing the attacker's tools and methods",
  'A lessons-learned review with tracked improvements']},
 '#gqlqr323': {'o': [
  'The DHCP client lease history stored on the host',
  'The browser history database for each user profile',
  'The Windows Firewall log for inbound and outbound rules',
  'USBSTOR registry keys and setupapi device logs']},
 '#pljdrz5v': {'o': [
  'Malware delivery through an attachment-free script dropper',
  'Credential phishing through a hidden login form in the body',
  'Spam from a mailing list with broken email authentication',
  'Business email compromise asking for a payment change']},
 '#z83p979c': {'o': [
  'Install a packet capture appliance on the server VLAN and keep full packet captures for 90 days',
  'Raise the Security log size to 4 GB on each server so older events are kept longer',
  'Turn on object access auditing with SACLs for every folder on the system drive of each server',
  'Enable process creation auditing with command lines and script block logging by Group Policy']},
 '#hffwys6z': {'o': [
  'Firewall events are arriving too fast for the SIEM to keep them for the 90-day retention period',
  'Microsoft 365 audit events are delayed enough to break all real-time correlation rules',
  'EDR agents are reporting with a nine-second gap that hides process events',
  "Remote access logins from the past five days can't be investigated or alerted on"]},
 '#1wjpkr96a': {'o': [
  'Remote execution with PsExec, followed by clearing the log',
  "A remote desktop session that reset the server's audit policy",
  'A Windows Update install that restarted the log',
  'A routine backup job that rotated and archived the Security log']},
 '#1ggb97m63': {'o': [
  'The short duration and small size of each individual session',
  'The very regular connection interval with low variance',
  'The total of 288 connections to one destination recorded today',
  'The use of TCP port 443 for the connections']},
 '#g8ow0k3p': {'o': [
  'Discard the hunt, since the query returned too much data to review',
  'Stack the results by command line and focus on rare entries',
  'Limit the search to the first 100 results and review those by hand',
  'Raise an incident for each of the 9,200 results']},
 '#1hlyp0s47': {'o': [
  'Turn off auto-closing for good and have analysts review every single alert',
  'Lower the threshold or send borderline scores to humans; keep sampling',
  'Keep the threshold, because 97% accuracy on closed alerts is good enough',
  'Retrain the model only on the true positives that were missed']},
 '#2oubjs1z': {'o': [
  'Writing the final incident report for regulators with no human review at all',
  "Drafting a query from an analyst's description, reviewed before running",
  'Deciding whether to notify regulators about a data breach',
  'Running containment actions automatically based on its own risk decisions']},
 '#ebgrrx5a': {'o': [
  'Stop all vulnerability assessment of the OT network to keep plant production fully stable',
  "Scan the OT segment from the internet so traffic doesn't cross the plant LAN",
  'Use passive monitoring and vendor-approved, low-impact scans in maintenance windows',
  'Keep running the same active scan weekly so the PLC firmware grows tolerant of the load']},
 '#128nrhq5d': {'o': [
  'Internal scans are always noisier and their results can be safely discarded',
  'The perimeter firewall blocks most ports from outside, so external scans see less',
  'The external scanner had a stale plugin set that misses every recent finding on the range',
  'The external scan used the wrong scan policy and checked only for web vulnerabilities']},
 '#7r9gy95z': {'o': [
  'A true positive, because CVSS 9.8 findings from version checks are never false positives',
  'The server runs two separate Apache versions, so both installs need to be patched now',
  'A likely false positive from a banner check against a backported package',
  'The scanner is right, and the vendor errata do not fix Apache bugs']},
 '#1mq4ch37e': {'o': [
  "Remove Jackson from the code, since the service doesn't need it",
  'Accept the risk, because only the reporting library uses Jackson in this service',
  'Ignore it, because transitive dependencies are never reachable',
  'Upgrade lib-reporting or override the transitive version, then retest']},
 '#124fjdv4e': {'o': [
  'Lower the finding to medium so the policy deadline changes',
  'Shut down the application on day 31 and keep it offline until the work is done',
  'Use the exception process with compensating controls and a dated plan',
  'Quietly mark the finding as fixed to keep the metrics green']},
}
