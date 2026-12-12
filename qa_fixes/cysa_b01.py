# QA batch 1 - CySA+ practice exam 14 (advanced). Option rewrites only; stems, IDs and keys (index + meaning) unchanged.
# Goal: the key's length rank should be spread evenly across the exam (about a quarter longest, a quarter shortest),
# distractors made realistic (each wrong for a defensible reason), no reverse "shortest is right" cue.
F = {
 '#15q8r5j4u': {'o': [
  'Log gaps are expected while backups run on a DC',
  'Missing logs suggest possible tampering',
  "The SIEM's clock drift hid events from the search",
  'The DC was idle overnight']},
 '#16d3q7b5g': {'o': [
  'Scale out the API servers so all clients get capacity',
  "Rate-limit the client and verify the partner's activity",
  'Allow it, since the credentials are valid',
  "Revoke the partner's API key and delete its account"]},
 '#ymm8q84m': {'o': [
  'High-severity alerts missing a source',
  'High-severity alerts from internal sources',
  'All alerts from 10.x sources, regardless of severity',
  'High-severity alerts from external sources only']},
 '#7k1q4m4p': {'o': [
  'Block 198.51.100.0/24 and close the alert',
  'Check the endpoint for the process and validate the alert',
  'Close the alert; no application data was sent',
  'Isolate and reimage WS-310 before reviewing any evidence']},
 '#9or7bi42': {'o': [
  'Any file under 300 KB that contains all six of the defined strings',
  'Windows executables under 300 KB with at least three of the six strings',
  'Any PE file of any size with three or more strings',
  'Windows executables of 300 KB or more with all six strings']},
 '#1w9v28h52': {'o': [
  'Block it now, since any C2 report outweighs the rest',
  'Wait until the free source confirms it',
  'The number of internal hosts that contacted it this week, on its own',
  'Confidence, relevance and the business impact of blocking']},
 '#349z0x4g': {'o': [
  'An internal threat intelligence report tailored to the organization',
  "A vendor's release notes for new email filtering features",
  'A generic open-source news article about phishing trends worldwide',
  "A compliance audit of the finance team's payment controls"]},
 '#1u0ckkf44': {'o': [
  'Reducing the number of log sources the SIEM collects',
  'Adding a shift lead to review triage decisions',
  'Giving each analyst a second monitor for the consoles',
  'Automated enrichment that adds that context to each alert']},
 '#3ou1fg3w': {'o': [
  'Keep the automation unchanged, since handling time is the key SOC metric',
  'Roll back to fully manual triage for every reported email from now on',
  'Tune the gateway to quarantine more mail before it is reported',
  "Review the playbook's decision points and add human review for edge cases"]},
 '#lcq9z23n': {'o': [
  'Add decision criteria and approvers to the runbook',
  'Let each analyst decide case by case',
  "Require the CISO's approval every time",
  'Allow isolation of production servers only after business hours']},
 '#i870im4g': {'o': [
  'Trust the AI, since it saw more data',
  "Disable the user's account now and investigate the alert later",
  'Verify the correlation against the raw logs before acting',
  'Close the alert; the user was on vacation']},
 '#1gsto4v4b': {'o': [
  "Treat ticket text as untrusted input and restrict the assistant's data access",
  'Add a system prompt telling the assistant never to reveal runbooks',
  'Let the assistant answer tickets only during staffed hours',
  "Turn off the assistant's logging so attackers learn less"]},
 '#1puniug4c': {'o': [
  'The 8,914 findings overstate the true risk of the hosts',
  'The COMPLETE status means remediation can be scheduled now',
  'The failed hosts will be dropped from the asset inventory',
  'Local vulnerabilities on those hosts are missed']},
 '#16dltpk3c': {'o': [
  'Network-based scans from the corporate data center',
  'A WSUS approval report showing the patch was released',
  'Agent-based scans reporting patch status',
  'An external perimeter scan of the VPN concentrators']},
 '#scqc8k3v': {'o': [
  'Sensitivity levels and access to scan data',
  'How often the scanner plugins are updated per enclave',
  'Network performance tuning for scans across enclaves',
  'Scan scheduling and timing windows']},
 '#voir5m2g': {'o': [
  'Report all 4,012 hosts as exposed',
  'Rerun Masscan at a higher packet rate to confirm the results',
  'Run targeted Nmap version scans on the results',
  'Block 443/tcp until hosts are reviewed']},
 '#p9aykh3y': {'o': [
  'Secure-coding training plus SAST checks in the pipeline',
  'A WAF rule set tuned for SQL injection on all public forms',
  'More frequent DAST scans of the website after each sprint',
  'Fixing each form as scans report it']},
 '#1w7qjz73t': {'o': [
  'Add the server to a weekly rescan list',
  'Update the golden image so rebuilds include the fix',
  'Stop rescanning rebuilt servers',
  "Lower the finding's severity because it was fixed once before"]},
 '#43qc2m40': {'o': [
  "Accept it, since the board's statement is only general guidance",
  'Accept it as it is, because compensating controls already exist',
  'Reclassify the finding as low risk so it fits within the appetite',
  'Add controls or escalate for a decision, since it exceeds appetite']},
 '#1cgtwke3m': {'o': [
  'A heat map of Group-17 techniques',
  'A list of detection rules that fire on Group-17',
  'A gap analysis of uncovered techniques',
  'A count of the techniques both layers share']},
 '#1afpnb83b': {'o': [
  'Restoring will remove the malware',
  "Last night's backup may be too large",
  'The backup may include attacker changes',
  'The restore will need downtime during business hours']},
 '#djm7uw2i': {'o': [
  'Close the case, since the 1,900 EDR hosts show no activity',
  'Examine only the 14 confirmed hosts and remediate those first',
  'Treat unmonitored hosts as likely affected and deploy coverage',
  'Reimage all 2,000 hosts at once, monitored or not, this week']},
 '#xqplb436': {'o': [
  'Coordinate with the owner on a workaround, then disable',
  'Wait until after the 22:00 batch run, then disable the account',
  'Disable it now and let the payroll team fix the batch job later',
  'Rotate the password but leave it enabled']},
 '#5ppxk23m': {'o': [
  'Export the event logs',
  'Capture a memory image',
  'Image the system disk',
  'Run a full EDR scan']},
 '#1swmmc947': {'o': [
  'Consult legal and follow the contract terms',
  'Image the laptop now and request consent afterward',
  'Collect only the EDR telemetry the company already holds',
  'Return the laptop and close the case']},
 '#xhulbi32': {'o': [
  'The mailbox size and retention period',
  'Legal authorization and policy for the collection',
  'Whether the employee has been notified of the review',
  'Whether the email is stored on-premises or in the cloud']},
 '#p7dzks2b': {'o': [
  'Patch servers this month, starting with the critical ones first',
  'Patch all 42 hosts with KB50xxxxx within 15 days',
  'Owner, target date, affected hosts, steps and escalation contact',
  "A link to the vendor's advisory and the patch download page"]},
 '#g0gb8p2c': {'o': [
  'Total number of findings reported this month',
  'Number of plugins enabled in the scan policy',
  'Findings weighted by severity and asset value',
  'Number of scans completed during the quarter']},
 '#1stolzf2j': {'o': [
  'Create tickets in their existing workflow with due dates',
  'Send the PDF reports weekly instead of once a month',
  'Copy the CISO on every remediation email that goes out',
  'Add a per-developer table to the monthly PDF']},
 '#a5cysm2l': {'o': [
  'A detailed internal wiki post',
  'Add it to the next scheduled report',
  'An out-of-cycle alert to owners and leadership',
  "Wait for the vendor's patch, then report the fix status"]},
 '#1jiuxh636': {'o': [
  'As remediated, since no further fix will ever be available',
  'As a false positive, because no vendor patch can be applied',
  'As an exception with isolation and monitoring as compensating controls',
  'As accepted risk with no added controls']},
 '#11fc6lu2a': {'o': [
  'Letting agents explain the incident in their own words',
  'Approved talking points from the communication plan',
  'Sending every caller to legal',
  'Giving agents the forensic report']},
 '#1b3bzds44': {'o': [
  'Block inbound email mentioning payroll until it stops',
  'Send a company-wide phishing warning to every employee each week',
  'Targeted awareness for finance and payroll plus email filtering rules',
  'Ask the payroll provider to move to a new email domain right away']},
}
