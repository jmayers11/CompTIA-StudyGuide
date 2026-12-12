# QA batch 13 - CySA+ items outside the 22 practice exams (quiz/practice pool), strongest length cues first.
# Option rewrites only; stems, IDs and keys unchanged.
F = {
 '#1mfj9ld3z': {'o': [
  "It's exempt from the Act because it's a security tool",
  'It may be high-risk AI making consequential decisions',
  'It must be registered with a national cyber agency first',
  'It counts as general-purpose AI and needs a model card']},
 '#1pry40e20': {'o': [
  'CA, RA, CRL, OCSP responder and hardware security module',
  'CA, RA, directory, certificate management system and policy',
  'Root CA, intermediate CA, leaf certificate, CRL and OCSP responder',
  'CA, key escrow agent, HSM, LDAP directory and the CSR']},
 '#1t80t0146': {'o': [
  'Cardholder Data (CHD) under PCI DSS',
  'Protected Health Information (PHI)',
  'Intellectual property (IP) and designs',
  'Trade secrets']},
 '#1kk5mi42c': {'o': [
  "In each rule's header; they set the direction the rule inspects",
  'In suricata.yaml address-groups; they define internal and external networks',
  'In classification.config; they set the alert priority for each rule classtype',
  'In threshold.config; they limit how often alerts fire per host']},
 '#awwsiz1b': {'o': [
  'Starts inspection in a test mode that logs alerts but never drops',
  'Validates the configuration without starting inspection',
  'Reloads the rules from disk without restarting the engine',
  'Runs the built-in unit tests compiled into the binary']},
 '#19jpmzf46': {'o': [
  'The full URL path of each request in the client hello',
  "Certificate details and the client hello's JA3 fingerprint",
  'The HTTP Host header and request URI sent before encryption',
  'The session keys exchanged in the server hello message']},
 '#156uw981n': {'o': [
  'They generate the final alert output and write the unified2 logs',
  'They normalize and identify packet behavior before detection',
  'They compile the rules into a fast-pattern matcher at startup',
  'They decrypt TLS sessions so the rules can inspect them']},
 '#1mvr21v30': {'o': [
  'snort.conf; an included defaults.conf sets the rule paths',
  'snort.lua; snort_defaults.lua provides baseline settings',
  'snort.yaml; snort_defaults.yaml sets the output plugins',
  'daq.lua; snort_defaults.lua selects the DAQ modules']},
 '#tludpv2p': {'o': [
  'Logs rotate daily and stay uncompressed; use cat or grep',
  'Logs are gzipped hourly into dated folders; use zcat or zgrep',
  'Logs rotate at 1 GB and are deleted after seven days by zeekctl',
  'Logs rotate only when zeekctl restarts; use zeek-cut to read them']},
 '#dxb4oo2x': {'o': [
  'conn.log, dns.log and http.log; dce_rpc.log shows the DNS lookups made by PsExec',
  'smb_files.log, dce_rpc.log, smb_mapping.log; dce_rpc.log shows svcctl calls',
  'files.log, ssl.log and x509.log; dce_rpc.log shows certificates',
  'notice.log, weird.log and conn.log; dce_rpc.log shows anomalies']},
 '#1mfvleq1k': {'o': [
  'A group of domain controllers that share one AD site',
  'A container for users, groups, computers and other OUs',
  'A security group used to grant permissions to resources',
  'A trust relationship between two AD domains']},
 '#z4h37k15': {'o': [
  'The Group Policy store, kept in SYSVOL on every DC',
  'The AD database, in %SystemRoot%\\NTDS on domain controllers',
  'The SAM database, stored on each workstation and member server',
  'The Kerberos ticket cache, held in LSASS memory on the DC']},
 '#189g0yb23': {'o': [
  'The primary domain controller and its backup domain controllers',
  'The authentication server and the ticket-granting server',
  'The LDAP service and the global catalog server',
  'The NTDS.DIT database and the SYSVOL share']},
 '#u63u572t': {'o': [
  'Design limitations, built into how Kerberos issues tickets',
  'Legacy limitations: on-by-default broadcast fallbacks that leak credentials',
  'Complexity limitations, from nested group and GPO settings that administrators overlook',
  'Configuration limitations, from weak defaults in AD-integrated DNS']},
 '#k581kl2x': {'o': [
  "Kerberoasting tools request tickets in a way that doesn't log 4769",
  'Every legitimate service ticket request also creates 4769',
  '4769 records only failed service ticket requests',
  '4769 is logged only on member servers, not DCs']},
 '#xk4tth2f': {'o': [
  'The password in plain text, readable by any domain user',
  'An AES-encrypted password using a publicly known key',
  "A salted hash that can't be reversed without the key",
  "A pointer to the account's entry in the credential vault"]},
 '#1aumlgp2o': {'o': [
  'Mimikatz (lsadump module)',
  'Get-GPPPassword (PowerSploit)',
  'BloodHound (SharpHound collector)',
  'Rubeus (kerberoast mode)']},
 '#pgv7kf3s': {'o': [
  'Send an email alert to the SOC and take no other action',
  'Disable the responsible account and unlink the GPO everywhere',
  'Reboot the domain controller and restore the GPO from the last backup',
  'Delete the GPO and reset the krbtgt account password twice']},
 '#1lpcaq02o': {'o': [
  'It exploits an unpatched flaw in the replication service',
  'Replication is a normal, necessary operation between DCs',
  "It uses a protocol that Windows doesn't let admins disable",
  'It can only be run from another domain controller']},
 '#vp86g93y': {'o': [
  'It also blocks normal outbound SMB traffic from servers to file shares',
  "It stops only today's reverse-connection bug, not a direct-RCE variant",
  'It requires taking the whole network offline while it is put in place',
  'It works only on Windows Server 2012 R2 and earlier server versions']},
 '#1jkb0xl2c': {'o': [
  "Shortening the template's validity period to 30 days or less",
  'Removing CT_FLAG_ENROLLEE_SUPPLIES_SUBJECT where not needed',
  'Requiring a longer RSA key length on the template',
  'Moving the CA role off the domain controller']},
 '#1j0ypf01c': {'o': [
  'EDR covers network and email telemetry; XDR covers only endpoints',
  'EDR covers endpoints; XDR correlates endpoint, email, cloud and network',
  'XDR is agentless, while EDR requires an agent installed on every host',
  "XDR replaces the SIEM's log collection, parsing and its long-term retention"]},
 '#3rncw2p': {'o': [
  'Python uses braces for blocks, and indentation is only a style convention',
  'Indentation defines code blocks, so a wrong indent changes behavior',
  'Indentation matters only inside comments and docstrings',
  'Python strips leading whitespace before it runs each line']},
 '#1eov1a62q': {'o': [
  'Ping always gets a reply if the host exists on the network',
  'Firewalls often block ICMP, or hosts ignore echo requests',
  "ICMP packets can't cross routers between subnets",
  'Ping only works on IPv6 networks, not IPv4']},
 '#57wkta33': {'o': [
  "It can't help, because scans only see hardware and IP addresses",
  'It reveals services, giving a baseline and flagging unexpected ones',
  'It shows which software licenses are in use on each scanned host',
  'It replaces the CMDB as the single source of truth for applications']},
 '#yss8i02n': {'o': [
  "They're always faster than non-credentialed scans of the same hosts",
  'They can verify configuration directly, such as installed patches',
  "They don't need authorization from the system owner to run",
  'They can scan hosts that block every inbound network port']},
 '#1kcb99h1w': {'o': [
  'It adds its own sub-score on top of the base score',
  'It changes Privileges Required and the impact formula',
  'It sets the temporal score multiplier for exploit maturity',
  'It changes only the severity label shown in reports']},
 '#1mpcia726': {'o': [
  'CVSS measures likelihood of exploitation; EPSS measures severity',
  'CVSS measures severity; EPSS measures likelihood of exploitation',
  'They measure the same risk on different scales',
  'CVSS is for web applications; EPSS is for networks']},
 '#yh6cnex': {'o': [
  'A flaw that the vendor patches within 24 hours of disclosure',
  'A flaw unknown to the vendor when exploited, with no patch yet',
  "A flaw found on day zero of a product's public release",
  'A flaw in software that has reached end of life with no patches']},
 '#186kfis1m': {'o': [
  'A WAF, input length limits and encryption of the database at rest',
  'Parameterized queries, server-side validation, least-privilege DB accounts',
  'Stored procedures, client-side input validation and query logging',
  'Escaping quotes, rate limiting logins and MFA for every user']},
 '#100tmsa2o': {'o': [
  "A tool that encrypts the web server's files for ransom",
  'A tool that runs commands over normal HTTP/HTTPS traffic',
  'A browser extension that steals session cookies from visitors',
  'A firewall bypass that tunnels traffic over DNS']},
 '#1fs2ave1h': {'o': [
  'Only the public web servers and the APIs they expose',
  'Every system, service, person and asset exposed to attackers',
  'Only the firewalls and VPN gateways at the network edge',
  'Only the systems that have unpatched vulnerabilities today']},
 '#1vcs3cs18': {'o': [
  "A budget of the organization's software licensing costs",
  'A machine-readable list of components, versions and suppliers',
  'A list of the bugs found during testing, with their status',
  "A vendor's support and maintenance contract for a software product"]},
 '#1f0rtxq20': {'o': [
  "One application's source code for exploitable flaws",
  "The maturity of an organization's software security practices",
  'The expected cost of a data breach for the business',
  "A product's compliance with every category in the OWASP Top 10"]},
 '#ac80va2v': {'o': [
  'Yes, they must be followed exactly, step by step, in every incident',
  'No, responders can deviate when circumstances require',
  'Yes, they replace the need for trained responders',
  'They are only used during tabletop exercises']},
 '#x04hwv27': {'o': [
  'Tactics = specific commands; techniques = objectives; procedures = methods',
  'Tactics = the goal; techniques = the method; procedures = the specifics',
  'All three mean the same thing at different levels of detail',
  'They apply only to malware, not to human attackers']},
}
