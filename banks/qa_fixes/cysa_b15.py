# QA batch 15 - CySA+ items outside the practice exams, continued. Option rewrites only; stems and IDs unchanged.
# Two keys are reworded for technical accuracy (AD history), keeping the same key index:
#   #1mfi8tj1k  forests already existed in Windows 2000; Server 2003 added forest trusts (and AD FS was 2003 R2, so it
#               can't be a distractor for "2003")
#   #14ud5v727  AD FS first shipped with Windows Server 2003 R2 (AD FS 1.0), not 2008
# #1medi133g: CISA AA21-265A lists Conti using the Windows SMBv1 flaws too, so the EternalBlue distractor was replaced.
F = {
 '#v801xb2i': {'o': [
  "Checking DNS TTL values and the firewall's uptime counter",
  'Excess HTTP traffic from one host, checked in logs',
  'Antivirus alerts raised on the web server itself',
  "A spike in the web server's CPU temperature readings"]},
 '#ierkpb2a': {'o': [
  'One request a day that returns very long responses',
  'Rapid requests for missing files that return 404s',
  'Only HTTPS sessions with valid, trusted certificates',
  'A steady trickle of DNS queries to one resolver']},
 '#1er69xd21': {'o': [
  "DNS traffic is always encrypted end-to-end, so firewalls can't read the payload",
  'DNS is usually allowed across boundaries, even where proxies inspect only HTTP(S)',
  "Firewalls can't process UDP traffic at all, so DNS is never inspected",
  'DNS packets are too small for DLP tools and web proxies to inspect for any hidden data']},
 '#a0l1s92r': {'o': [
  'One short connection to port 80 on an internal web server',
  'Heavy traffic on an unusual port with telnet-style content',
  'Regular NTP synchronization traffic to an external time server',
  'A DNS query for a well-known domain from the client host']},
 '#rdvnsk2f': {'o': [
  'A signed hash list for each sample and nothing more',
  "Metadata such as each sample's family and observed behavior",
  'A decryption key for each ransomware sample it hosts',
  'The live C2 server addresses each sample still connects to today']},
 '#rxgr752j': {'o': [
  'It hosts only malware source code, with no samples or PCAPs',
  'It offers traffic analysis exercises built from real malware PCAPs',
  'It needs a government security clearance before anyone can access it',
  'It covers only mobile malware for Android and iOS']},
 '#wge42v2b': {'o': [
  'It needs physical RAM to be partitioned before it can capture',
  'It combines 32-bit and 64-bit physical memory into one file',
  'It works only when the system is powered off and booted from USB',
  'It needs a paid license key to run']},
 '#bg9h4o2y': {'o': [
  'It runs only inside virtual machines, where malware is sandboxed',
  'It captures RAM even with anti-debugging or anti-dumping protection',
  'It decrypts ransomware-encrypted files in memory before capture',
  'The malware must be disabled with an EDR kill command before it runs']},
 '#nqu36f1v': {'o': [
  'Encryption, compression, obfuscation and packing of the collected samples',
  'Detection/classification, reverse engineering, behavior analysis, threat intel',
  'Patching, deployment, testing and rollback of fixes',
  'Static, dynamic, hybrid and memory analysis, each applied to every sample']},
 '#trbgqa30': {'o': [
  'kernel32.dll rejects the call because it came from another process',
  'NTDLL turns it into NtReadVirtualMemory and issues a syscall',
  'The call is handled entirely in user mode',
  "NTDLL reads the target process's file on disk"]},
 '#1gvlxl92p': {'o': [
  'It returns control to user mode at once and runs the request later',
  'It validates parameters and checks access rights before acting',
  'It skips parameter checks to keep the syscall fast',
  'It hands the call to the HAL to run on the hardware directly']},
 '#5mw88i1q': {'o': [
  'Capturing network traffic from the sample',
  'Comparing before-and-after registry snapshots',
  'Encrypting samples for safe storage',
  "Generating YARA rules from the sample's strings"]},
 '#9trhik1l': {'o': [
  "One function's disassembly in graph form",
  'A graph of all function call relationships',
  'A list of the imported DLLs and functions',
  'A hex dump of the PE header and each of its sections']},
 '#1q1r6j2s': {'o': [
  'It deletes itself from disk to avoid analysis',
  'It persists a download and injects into notepad',
  'It shows a benign-looking error message and exits',
  'It encrypts all files on the system it runs on']},
 '#1cweu1i3h': {'o': [
  'Any .exe file written anywhere on the disk',
  "svchost.exe in a user's AppData\\Local\\Temp folder",
  'Any file larger than 60 KB written to Temp',
  'A file in Temp signed with a valid Microsoft signature']},
 '#1ovklqg2v': {'o': [
  'It fully deobfuscates the code and removes every layer of packing',
  "It restores readable formatting but doesn't undo obfuscation",
  'It deletes comments and dead code from the script',
  'It converts the minified JavaScript into Python']},
 '#ijnao72m': {'o': [
  'Run the code in a sandbox and wait for it to unpack itself',
  "Replace the wrapper's final eval with console.log to print the code",
  'Rewrite the whole script from scratch by guessing what it is meant to do',
  'Delete the eval() call and hope the remaining code still runs']},
 '#6c7h692q': {'o': [
  'Delete the script without reading it',
  'Read it line by line and research unfamiliar functions',
  'Run it in production to see what it does to real systems',
  'Re-obfuscate it before analysis']},
 '#1mfi8tj1k': {'why': "Windows Server 2003 added forest trusts (with the 2003 forest functional level), so two separate forests could trust each other. Forests themselves date from Windows 2000, fine-grained password policies came with Server 2008, gMSAs with Server 2012, and Azure AD Connect is a cloud sync tool.",
  'o': [
  'Group Managed Service Accounts for services',
  'Forest trusts that link two separate AD forests',
  'Fine-grained password policies for each group',
  'Azure AD Connect for syncing to the cloud']},
 '#14ud5v727': {'why': "AD FS provides federated single sign-on using claims-based authorization. It first shipped with Windows Server 2003 R2 (AD FS 1.0); later versions came with Server 2008 and newer.",
  'o': [
  'Federation Services, from Server 2003 R2, using claims-based authorization',
  'A firewall service, in Server 2016, using role-based access control',
  'A distributed file-sharing service, in Server 2003, using attribute-based access',
  'A DNS service, in Server 2000, using mandatory access control']},
 '#1medi133g': {'o': [
  'BlueKeep (CVE-2019-0708) and Heartbleed (CVE-2014-0160)',
  'PrintNightmare (CVE-2021-34527) and Zerologon (CVE-2020-1472)',
  'Log4Shell (CVE-2021-44228) and Shellshock',
  'Citrix Bleed (CVE-2023-4966) and MOVEit (CVE-2023-34362)']},
 '#1hkyu1c1u': {'o': [
  'BloodHound, for mapping AD attack paths from collected data',
  'Responder, which poisons LLMNR, NBT-NS and mDNS to capture hashes',
  'Rubeus, for requesting and abusing Kerberos tickets from memory on Windows hosts',
  'Impacket, a Python toolkit for SMB and RPC protocol attacks']},
 '#13srqy81b': {'o': [
  'Detecting forged Golden Tickets with Windows event logs',
  'Abusing resource-based constrained delegation (RBCD)',
  'Auditing AD security posture with Ping Castle',
  'Using BloodHound to map Kerberos attack paths']},
 '#19nnhzo22': {'o': [
  'A website hosted by IIS on a domain controller',
  'Well-connected subnets grouped to make replication efficient',
  'Another name for a forest with multiple domain trees',
  'A container that holds deleted users until the tombstone period ends']},
 '#1db9suf2e': {'o': [
  'Group Policy changes and domain time synchronization',
  "The Global Catalog and the domain's DNS zones",
  'SYSVOL encryption and creating external trusts',
  'Schema changes and adding or removing domains in the forest']},
 '#97bmad2k': {'o': [
  'The Global Catalog service running on each DC',
  'The Knowledge Consistency Checker (KCC) on every DC',
  'The Schema Master role holder for the forest',
  'The DFS Replication service that copies SYSVOL between DCs']},
 '#wqupb416': {'o': [
  'To link two unrelated forests in different organizations',
  'To shorten authentication between child domains',
  'To replace a forest trust between two forests',
  'To stop trust transitivity across the forest']},
 '#awazal2z': {'o': [
  "Print spooling RPC calls; it can't be abused to steal password hashes",
  'Directory Replication Service; abused (DCSync) to pull NTDS hashes',
  'DNS zone transfers between DCs, abused to dump zone records',
  'Group Policy replication between DCs via the SYSVOL share']},
 '#vxobue28': {'o': [
  'Yes, both work just like a raw NT hash for pass-the-hash',
  "No, they're challenge-bound responses, not reusable credentials",
  'Only Net-NTLMv2, because it includes a client challenge and timestamp',
  'Only Net-NTLMv1, because its weaker algorithm can be replayed']},
 '#asgj0127': {'o': [
  'NTDS.DIT on the DC; every user who ever logged on',
  'HKLM\\SECURITY\\Cache; the last 10 users',
  'SYSVOL on the DC; the last 100 users',
  'The local SAM file; only one user']},
 '#1jka5la1y': {'o': [
  'Yes, distribution groups can be added to share ACLs like security groups',
  "No, distribution groups are for email and can't grant permissions",
  'Only if the group is also Universal in scope',
  'Only if the group is Domain Local in scope']},
 '#vuad1x22': {'o': [
  '8 characters, changed yearly by an admin',
  '120 characters, rotated automatically',
  '16 characters, never changed after creation',
  '64 characters, changed manually by the owner']},
 '#1sbv4x330': {'o': [
  'GPOs processed first override the settings of later ones',
  'Each later GPO overrides matching settings from earlier ones',
  'The first GPO processed always wins whenever two settings conflict',
  'Only the first GPO in the order can set any values at all']},
 '#p1be3i1j': {'o': [
  "A user changing the order ID in the URL to read another user's order",
  "A regular user calling /api/admin/deleteUser because roles aren't checked",
  'A server returning 404 for a request to a removed endpoint',
  'An API rate-limiting requests from one IP address']},
 '#dviw182y': {'o': [
  'Lower environmental priority and document compensating controls',
  'Accept it permanently, since the lab system holds no sensitive data',
  'Remove the lab from the scanning schedule',
  'Emergency patch within an hour']},
 '#18gkg6a3s': {'o': [
  'Pre-staged, access-controlled break-glass credentials documented in the playbook',
  "Share the tool passwords in the team's password spreadsheet for speed",
  'Disable MFA on the forensic tools so responders can log in quickly',
  'Wait for IT to reset the accounts each time a new incident starts']},
}
