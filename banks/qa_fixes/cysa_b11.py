# QA batch 11 - CySA+ practice exam 19 (gauntlet). Option rewrites only; stems, IDs, keys and option order unchanged,
# so the per-option trap tags stay valid. Distractors only become more specific (difficulty is not reduced).
F = {
 '#l14nrr6j': {'o': [
  'Alert on newly registered domains from that registrar with same-day certificates',
  'Block the five domains in the report and add their resolved IPs to the perimeter firewall',
  "Hunt for the actor's published file hashes across all endpoints and email",
  "Block all newly issued Let's Encrypt certificates at the proxy for every user"]},
 '#13s94gd3e': {'o': [
  'Test it on known-bad and known-good data to measure hits and false positives',
  'Deploy it in alert-only mode and tune it after the first false positives appear',
  "Have a second AI tool review the rule's logic for errors",
  'Run it through a Sigma converter to confirm it compiles for the target SIEM']},
 '#1k6qtd95r': {'o': [
  'Discard the incident, since the attribution rests on weak, single-IP evidence',
  "Block the cloud provider's IP range, since the APT uses it",
  'Rate the attribution low confidence and keep investigating the shared IP',
  'Accept the attribution, since the AI correlated 15 separate alerts into one']},
 '#c6znxq31': {'o': [
  'The Diamond Model for executives and CVSS for engineers',
  'ATT&CK for both, so the executives see the same technique detail as engineers',
  'OWASP Top 10 for executives and the Kill Chain for engineers',
  'Kill Chain for the executive story; ATT&CK techniques for detections']},
 '#17byx9s3m': {'o': [
  'Wireshark counts each SYN twice because of TCP retransmission and dup-ACK tracking',
  'It also matches SYN-ACK replies; add tcp.flags.ack == 0 to isolate SYNs',
  'The filter matches the SYN flag in the IP header as well as TCP',
  'The capture includes both directions, so each SYN appears twice']},
 '#hodf285r': {'o': [
  "The attacker reuses a Kerberos ticket or session the rotation didn't invalidate",
  "The attacker is logging in with the PAM vault's own privileged service credentials",
  'The vault rotated the password, but the old one stays valid for 24 hours on the DC',
  'The attacker added the account to a group that bypasses password checks']},
 '#cxfcdo2s': {'o': [
  'A compromised scanner or captured credential gives an attacker domain-wide admin access',
  'Domain admin scans report fewer findings, because admin accounts have policy exceptions',
  'The scanner will lock the domain admin account after too many logons',
  'Credentialed scans with domain admin rights take much longer and can time out on hosts']},
 '#1tpwf263l': {'o': [
  "There's no risk, since existing detections still run normally",
  'Scans will stop at the license check and report no results',
  'Scans will produce more false positives from outdated, unpatched detection logic',
  'Newly disclosed vulnerabilities go undetected, creating false negatives']},
 '#2uw4nb8e': {'o': [
  'Synchronize the SIEM and Exchange server clocks with the same NTP source',
  'Lower the rule threshold so a single sign-in event from any new country triggers it',
  'Widen the correlation window or correlate on event time rather than ingestion time',
  'Switch the Entra ID connector to streaming so its logs arrive in near real time']},
}
