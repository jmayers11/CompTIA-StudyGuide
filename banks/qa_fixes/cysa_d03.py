# Distractor review d03 - CySA+ practice exam 16 (validation). Validation exams stay near the real exam's difficulty:
# only giveaway options and mismatched explanations were changed. Keys unchanged.
F = {
 '#daxde74c': {'o': [
  'Serve the API only over HTTPS with a valid certificate',
  'Apply rate limiting to the API',
  'Publish the API documentation only to partners',
  'Require authentication and check that the caller owns the requested record',
  'Return generic error messages instead of detailed ones'],
  'why': "Requests with no Authorization header return any customer's record, and 31,000 sequential IDs in 15 minutes went through unthrottled. Authenticating callers and checking record ownership stops unauthorized reads, and rate limiting slows bulk scraping. HTTPS protects data in transit but doesn't stop an unauthenticated client. Hiding the documentation is obscurity, because the endpoint is already being enumerated. Generic error messages don't matter when every request returns 200 with data."},
 '#1jepyln48': {'o': [
  'Impossible travel',
  'Credential stuffing',
  'Geo-IP drift from a VPN exit node',
  'Password spraying'],
  'why': "Two successful sign-ins 20 minutes apart from New York and Singapore, with no VPN, can't both be the user travelling. That's impossible travel, which suggests stolen credentials or a stolen session. Credential stuffing and password spraying show up as many failed attempts across accounts, while these are two successes. VPN exit-node drift is ruled out because both sign-ins show no VPN."},
 '#1rscpv84u': {'o': [
  'A larger-than-usual backup to the usual vendor',
  'A cloud migration project moving the file shares',
  'Replication to a new disaster-recovery site',
  'Data exfiltration'],
  'why': "On Wednesday FS-07 sent 180 GB, about 90 times its normal volume, to a cloud storage service the company doesn't use. That fits exfiltration. It isn't a larger backup, because the destination changed from backup-vendor.example. A sanctioned migration or DR replication would go to an approved destination, and this one is explicitly not used by the company. Confirm with IT, but treat it as exfiltration until proven otherwise."},
 '#1s6c4du3i': {'o': [
  "The firewall's own deny logs for that IP",
  "WHOIS for the IP's network owner",
  'AbuseIPDB',
  'A passive DNS database'],
  'why': "AbuseIPDB aggregates abuse reports, including SSH brute forcing, submitted by many organizations, which is exactly what's being asked. Your firewall logs show only what hit you. WHOIS tells you who owns the network, not how the IP has behaved. Passive DNS shows which domains resolved to the IP over time, not abuse reports."},
 '#1h6rzg93d': {'o': [
  'Passive DNS history for the domain',
  'Certificate transparency logs',
  'WHOIS',
  'nslookup'],
  'why': "WHOIS (RDAP) holds the registration record, including the creation date, even when a privacy service hides the registrant. Passive DNS shows when the domain was first seen resolving, which can lag registration. Certificate transparency shows when a TLS certificate was issued, not when the domain was registered. nslookup returns current DNS records with no dates."},
 '#1der4s143': {'o': [
  'Prioritize patching the ERP vulnerability',
  "Add the group's known IP addresses to the firewall blocklist",
  "Block the threat group's suspected countries at the firewall",
  "Raise the ERP risk rating in the register and review next quarter"],
  'why': "The intelligence names a specific vulnerability in the company's own ERP, so closing it removes the attack path regardless of which IPs or countries the group uses. IP blocklists go stale quickly. Geoblocking is easily bypassed with infrastructure in other countries. Updating the register without acting leaves the exposure open for months."},
 '#4dw4tq3j': {'o': [
  'Automate enrichment with a SOAR playbook',
  'Check reputation only for high-severity alerts',
  'Cache lookup results for a day in a shared spreadsheet',
  'Buy a larger threat-intelligence feed subscription'],
  'why': "The same lookups are repeated by hand for every alert, so automating enrichment removes the repetitive work and puts the results in the alert. Checking only high-severity alerts skips context where low-severity alerts hide real activity. A shared spreadsheet is still manual and goes stale. A bigger feed adds sources to look up, which means more work, not less."},
 '#2ouapb3l': {'o': [
  'Data poisoning',
  'Model inversion',
  'Jailbreaking',
  'Prompt injection'],
  'why': "Instructions hidden in content the model processes, here a document, are (indirect) prompt injection. Data poisoning corrupts training or feedback data, not a single input. Model inversion tries to recover training data from the model. Jailbreaking is a user deliberately crafting prompts to bypass safety rules, not instructions planted in a file someone else asks the AI to read."},
 '#14ckb3r2i': {'o': [
  'A documented vulnerability exception with no added controls',
  'A web application firewall rule that blocks the exploit pattern',
  'Weekly credentialed rescans of the application',
  'Restricting access to the application to known IP ranges',
  'TLS 1.3 on all connections to the application'],
  'why': "Compensating controls reduce the risk the unpatched flaw creates. A WAF rule blocks the exploit pattern, and restricting access to known ranges limits who can reach it. An exception with no controls records the risk but doesn't reduce it. Weekly rescans re-detect the flaw without lowering exposure. TLS 1.3 protects traffic in transit, and exploit traffic is still delivered inside it."},
 '#1l6etwb2o': {'o': [
  'Escaping single quotes in the user input',
  'Client-side JavaScript validation only',
  'Parameterized queries (prepared statements)',
  'A WAF rule that blocks common SQL keywords'],
  'why': "Parameterized queries send code and data separately, so input can never change the query structure. That fixes the root cause. Escaping quotes is incomplete: numeric contexts and encoding tricks bypass it. Client-side validation is bypassed by sending requests directly. A WAF keyword rule is a compensating control that attackers often evade with obfuscation."},
 '#1anwkh53u': {'o': [
  'Server-side request forgery (SSRF)',
  'Open redirect through the url parameter',
  'Cross-site request forgery (CSRF)',
  'Local file inclusion via the preview feature'],
  'why': "The server itself fetched the supplied URLs, including the cloud metadata service and its IAM credential path, and returned 200. That's SSRF. An open redirect sends the user's browser elsewhere; it doesn't make the server fetch content. CSRF abuses a victim's browser session to submit requests. Local file inclusion reads local files by path, while these are HTTP URLs to an internal service."},
 '#1g74osk2j': {'o': [
  'A full disk image, taken after shutdown',
  'The firewall rule base for the server\'s subnet',
  "A copy of the server's event log files",
  'Active network connections and running processes',
  'A memory image'],
  'why': "Memory and live state such as processes and network connections disappear at power-off, so they're collected first (order of volatility, RFC 3227). A disk image and the event log files survive shutdown and can be collected afterwards. The firewall rule base lives on the firewall, so it isn't affected by powering off the server."},
 '#ijv79j1r': {'o': [
  'Dwell time',
  'Mean time to respond, from detection to containment',
  'Total incident duration, from first access to containment',
  'Mean time to acknowledge the first alert'],
  'why': "Dwell time runs from first attacker access (Jan 04) to detection (Mar 19), which is exactly how long the attacker went unnoticed. Time to respond starts at detection (Mar 19-20). Total duration to containment includes the response day. Time to acknowledge measures how fast the SOC picked up an alert, not how long the attacker was present."},
 '#33cw132t': {'o': [
  'The incident commander or IR manager',
  'The service desk manager who logged the ticket',
  'The legal counsel assigned to the case',
  'The SOC analyst who first saw the alert'],
  'why': "A designated incident commander coordinates technical, legal and business work and makes sure decisions get made and recorded. Legal counsel advises on obligations but doesn't run the technical response. The analyst who saw the first alert and the service desk manager who logged the ticket are participants, not the role with cross-team authority."},
 '#wa9ro72e': {'o': [
  'An asset inventory (CMDB)',
  'A risk register',
  'A vulnerability scan report',
  'A single risk acceptance form'],
  'why': "A risk register tracks each risk with its owner, rating and treatment decision over time. A CMDB lists assets, not risk decisions. A scan report lists technical findings without treatment decisions. One acceptance form records a single decision, but doesn't track all risks together."},
 '#rjtev824': {'o': [
  'An executive summary at the top of the report',
  'Findings sorted by CVSS within each business unit',
  'A glossary of technical terms in an appendix',
  'Findings grouped by system owner'],
  'why': "The owners' main complaint is 'I can't tell which ones are mine', so grouping findings by owner fixes it directly. An executive summary helps leadership, not owners finding their own systems. Sorting by business unit narrows things down, but still mixes several owners' systems. A glossary helps readability, not ownership."},
 '#1uo52g82k': {'o': [
  'GDPR',
  'CCPA',
  'SOX',
  'HIPAA'],
  'why': "GDPR covers personal data of people in the EU and requires notifying the supervisory authority within 72 hours where feasible (Art. 33). CCPA is California's privacy law. SOX covers financial reporting controls. HIPAA covers US health information."},
}
