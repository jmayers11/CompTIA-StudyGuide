# QA batch 10 - CySA+ practice exam 2 (standard). Option rewrites only; stems, IDs and keys unchanged.
F = {
 '#1mat12f4w': {'o': [
  'A ban on writing any incident summaries at all',
  'A rule that analysts may use any public AI tool they find useful',
  'An AI usage policy that defines approved tools and data',
  'A plan to have AI agents write all summaries unreviewed']},
 '#2c74bh2n': {'o': [
  'They expose BitLocker recovery keys to anyone on the local subnet',
  'They make Windows Update downloads fail on the LAN',
  'Attackers can spoof replies and capture password hashes',
  'They slow DNS resolution for internal names on the LAN']},
 '#55dq2z2d': {'why': "RC4-encrypted tickets crack quickly; AES takes far longer, especially with long random passwords or gMSAs. Monitoring only detects the requests, and longer tickets or disabled auditing increase risk.",
  'o': [
  'Monitor 4769 events for RC4 and alert on spikes only',
  'Turn off Kerberos auditing on the DCs',
  'Require AES encryption and disable RC4 for Kerberos',
  'Lengthen the Kerberos ticket lifetime']},
 '#pvtv4132': {'o': [
  'Shorten their Kerberos ticket lifetimes to one hour or less',
  'Enable Kerberos pre-authentication and reset passwords',
  'Enable AES-only Kerberos encryption for the accounts',
  'Rename the accounts and move them to a new OU']},
 '#k0anlz2i': {'o': [
  'Disable the Print Spooler service on DC01',
  'Restrict spooler access to the DC admins group',
  'Patch the spooler and leave it running',
  'Set the spooler service to manual start']},
 '#1uwskbg4r': {'o': [
  'The user is renewing their own smart card certificate as normal policy allows',
  'The CA is rotating its root certificate as planned',
  'A misconfigured template is being abused to impersonate an admin',
  'A web server is requesting a routine TLS certificate for its site']},
 '#1lkgpx4p': {'o': [
  'Sysmon is misconfigured and logs spooler children wrongly',
  'The parent process is anomalous and needs investigation',
  'The user opened cmd.exe from the Start menu',
  'The print spooler normally opens command prompts for print jobs']},
 '#4g8t353u': {'o': [
  'Let any responder decide on their own',
  'Take the website offline every month as a practice drill',
  'Buy a second website to fail over to in emergencies',
  'Define decision authority in the incident plan']},
 '#rafnhp2l': {'o': [
  "So responders don't need anyone's approval to take action",
  'So no documentation is needed later on',
  'So the help desk can handle all forensic collection alone',
  'So evidence can be gathered quickly and correctly']},
}
