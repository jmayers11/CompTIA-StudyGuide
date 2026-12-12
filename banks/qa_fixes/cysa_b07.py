# QA batch 7 - CySA+ practice exam 10 (standard). Option rewrites only; stems, IDs and keys unchanged.
F = {
 '#v3no1u52': {'o': [
  'Replacing all domain controllers on a yearly refresh cycle',
  'Disabling Windows Update to avoid outages',
  'A consistent, risk-based patch management process',
  'Patching only when an incident occurs']},
 '#hc7oef3p': {'o': [
  'Old flaws under active attack still need urgent fixes',
  'Only flaws published in the last year need priority attention',
  'Older flaws are no longer used by real attackers',
  "The finding is probably a false positive given the CVE's age"]},
 '#19j9k7u4r': {'why': "MDM tracks device compliance (including encryption) and check-ins and can remotely lock or wipe a device. A proxy, a SIEM rule and NAC posture checks can't wipe a lost laptop or report on it once it's off the network.",
  'o': [
  'A forward web proxy with TLS inspection',
  'Mobile device management',
  'A SIEM correlation rule for the device',
  'A NAC system with posture checking']},
 '#1rs0h6s3u': {'why': "EVTX is the binary Windows event log format, read with Event Viewer or Get-WinEvent -Path. It isn't plain text or CSV, so renaming it or opening it in an editor shows unreadable data, and it isn't executable.",
  'o': [
  'Run it as an executable in a sandbox to replay the events',
  'Open it in a text editor and import it as a CSV file',
  'Rename it to .log and open it in Notepad',
  'Open it in Event Viewer or with Get-WinEvent -Path']},
 '#1ggr67622': {'o': [
  'The file is a plain-text configuration file renamed to .exe',
  'The file is a digitally signed and timestamped Windows driver',
  'The executable is packed, hiding its real code',
  'The sample has already been fully decrypted by the unpacker']},
 '#any7o13d': {'o': [
  'Compromising them gives control over every domain account',
  'They are excluded from most logging and audit requirements',
  "They hold the only copy of the company's web content",
  "They can't be reached from the rest of the network"]},
 '#9qmwep3a': {'o': [
  'A single risk score for the help desk',
  'An executive summary plus a technical appendix',
  'The full scanner output, sent to the board and help desk',
  'The same detailed technical report for both groups']},
 '#648mc52f': {'o': [
  'A summary of impact, status and decisions needed',
  'A complete list of the firewall rules involved in the incident',
  "The command history from each responder's shell session",
  'Every log entry collected during the incident']},
 '#86s5q23g': {'o': [
  'A copy of the full technical forensic report for each agent',
  'Approved talking points from the comms plan',
  "Each agent's own understanding of the events so far",
  'The firewall logs from the attack, filtered by customer']},
 '#zp68ft4n': {'o': [
  'The scanner plugin IDs and output for each of the 412 hosts',
  'Validated findings with false positives removed',
  'The CVSS vector for the vulnerability',
  'A list of every port on each host']},
 '#nq27962q': {'o': [
  'A verbal statement from the system administrator to the auditor',
  'Ticket history and a clean rescan before the due date',
  'The original scan that showed the vulnerability',
  'The May 3 email saying that the patch had been scheduled']},
 '#1fh26w42c': {'o': [
  'The criteria in the incident response plan',
  'Whether the newest detection tool raised the alert',
  'The time of day the alert was received',
  'How many analysts are working that shift']},
 '#1wpd7db28': {'o': [
  'To speed up accurate messaging under pressure',
  'To avoid having to update stakeholders later in the incident',
  'To replace legal review of public statements during incidents',
  'To let anyone publish statements freely']},
}
