from n10lib import *

SRC = ["CompTIA Network+ N10-009 exam objectives (4.1)", "NIST SP 800-63B (authentication) overview", "RFC 2865 (RADIUS), RFC 8907 (TACACS+), PCI DSS v4.0 overview, GDPR overview"]
M = "m16"; O = ["4.1"]

L1 = mk(M, 1, O, "CIA, risk and security terms", SRC,
 head("Speaking the language of security", ["A vulnerability scanner reports 400 issues. Which matter? Answering that needs clear terms: threats, vulnerabilities, exploits and risk, all measured against confidentiality, integrity and availability."],
      ("Security terminology questions are quick wins if the definitions are precise.", ""),
      ["Explain the CIA triad", "Define threat, vulnerability, exploit and risk", "Classify a security event by CIA impact"],
      ("Classic: weakness = vulnerability; something that could exploit it = threat; likelihood x impact = risk.", "")) + [
  S("concept", "Conceptual explanation", "CIA triad", [
    T(["Goal", "Means", "Example control"], ["Confidentiality", "Only authorised people can read data", "Encryption, access control"], ["Integrity", "Data isn't changed without authorisation", "Hashing, signatures, change control"],
      ["Availability", "Systems and data are there when needed", "Redundancy, backups, DDoS protection"]),
    C("must", "A DDoS attack hits availability; eavesdropping hits confidentiality; tampering hits integrity.", "")], ""),
  S("technical", "Technical explanation", "Risk terms", [
    T(["Term", "Meaning", "Example"], ["Vulnerability", "A weakness", "An unpatched router firmware bug"], ["Threat", "Something that could cause harm by using a weakness", "An attacker or malware"],
      ["Exploit", "The method or code that takes advantage of a vulnerability", "A published attack script for that bug"], ["Risk", "The likelihood and impact of a threat exploiting a vulnerability", "High if the router is internet-facing"]),
    C("tip", "Remove the vulnerability (patch) or reduce exposure (restrict access) to lower risk.", "")], ""),
  S("example", "Real-world example", "Prioritising findings", [
    DEMO(("Finding A", "Outdated firmware with a known exploit on the internet-facing firewall: high risk."), ("Finding B", "The same flaw on a lab switch with no network access: low risk."),
         ("Decision", "Patch the firewall tonight; schedule the lab switch."), ("Lesson", "Same vulnerability, different risk because exposure and impact differ.")), C("compare", "Vulnerability is the weakness; risk is how much it matters here.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A flood of traffic makes a web server unreachable. Which part of the CIA triad is affected?", ["Availability", "Confidentiality", "Integrity", "Non-repudiation"], 0,
        ["Correct. The service can't be used.", "No data was read.", "No data was changed.", "Not part of the CIA triad itself."], "Can people use it?",
        [("A switch runs firmware with a known flaw. What is the flaw itself called?", ["A vulnerability", "A threat", "An exploit", "A risk register"], 0,
          ["Correct.", "The threat is what could use it.", "The exploit is the method of attack.", "A record of risks."])])], ""),
 ] + tail(["'Threat and vulnerability mean the same.' A vulnerability is a weakness; a threat could use it.", "'Every vulnerability is high risk.' Exposure and impact decide.", "'Encryption protects availability.' It mainly protects confidentiality."],
          ("Risk = likelihood x impact.", ""), ["CIA: confidentiality, integrity, availability.", "Vulnerability, threat, exploit, risk."],
          [("Which control mainly protects integrity?", ["Hashing", "Load balancing", "Disk encryption", "A UPS"], 0, ["Correct.", "Availability.", "Confidentiality.", "Availability."]),
           ("What is an exploit?", ["A method or code that uses a vulnerability", "A weakness in software or firmware", "A person who finds and reports bugs", "A firewall rule"], 0, ["Correct.", "Vulnerability.", "Not the term.", "A control."]),
           ("Which statement about risk is TRUE?", ["It combines likelihood and impact", "It is the same as a vulnerability", "It cannot be reduced", "It only applies to servers"], 0, ["Correct.", "No.", "It can be reduced.", "No."]),
           ("Eavesdropping on unencrypted traffic affects:", ["Confidentiality", "Availability", "Integrity only", "Nothing; it's harmless"], 0, ["Correct.", "Service still works.", "Data isn't changed.", "It's a real risk."]),
           ("Restricting access to a vulnerable device mainly reduces:", ["Risk", "The vulnerability itself", "The CVE number", "The device's MTBF"], 0, ["Correct.", "The flaw remains.", "No.", "No."])]))

L2 = mk(M, 2, O, "Encryption and certificates", SRC,
 head("Protecting data moving and stored", ["A laptop is stolen; a Wi-Fi network is sniffed; a web form sends passwords. Encryption protects the data in each case, and certificates prove who you're talking to."],
      ("Expect: protect a lost laptop = data at rest; protect a login form = data in transit with TLS.", ""),
      ["Compare encryption of data in transit and at rest", "Explain PKI and certificate authorities", "Explain the risk of self-signed certificates"],
      ("Classic: browser warning on an internal device = self-signed certificate.", "")) + [
  S("concept", "Conceptual explanation", "Transit vs. rest", [
    T(["State", "Examples", "Typical protection"], ["In transit", "Web traffic, VPNs, email between servers", "TLS, IPSec, SSH"], ["At rest", "Laptop disks, backups, databases", "Full-disk encryption, encrypted backups"]),
    C("must", "Encrypt both: a VPN doesn't protect a stolen laptop's disk.", "")], ""),
  S("technical", "Technical explanation", "PKI and certificates", [
    UL("A certificate binds a public key to an identity (such as a server name).", "A certificate authority (CA) signs certificates; clients trust CAs in their trust store.",
       "Public key infrastructure (PKI) is the CAs, policies and processes around certificates, including revocation.", "A self-signed certificate is signed by its own key; clients can't verify it, so they warn users unless it's explicitly trusted."),
    C("tip", "Users trained to click through certificate warnings are easier to trick with fake sites.", "Replace self-signed certificates with ones from an internal or public CA.")], ""),
  S("example", "Real-world example", "Switch management certificates", [
    DEMO(("Problem", "Every switch's web GUI shows a browser warning."), ("Cause", "They use factory self-signed certificates."),
         ("Fix", "Issue certificates from the company's internal CA; devices' names match the certificates."), ("Result", "Warnings disappear, and real warnings now stand out.")), C("compare", "CA-signed: verifiable. Self-signed: untrusted by default.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which control protects data if a laptop is stolen while powered off?", ["Full-disk encryption", "A site-to-site VPN", "TLS on the web server", "An SNMPv3 configuration"], 0,
        ["Correct. It protects data at rest.", "Protects data in transit between sites.", "Protects data in transit to the server.", "Monitoring only."], "Data at rest.",
        [("Why do browsers warn about self-signed certificates?", ["No trusted CA vouches for the certificate", "Self-signed certificates use no encryption", "They always use expired dates", "They only work over HTTP"], 0,
          ["Correct.", "The traffic is still encrypted.", "Not necessarily.", "They're used with HTTPS."])])], ""),
 ] + tail(["'Self-signed means unencrypted.' It means unverified.", "'TLS protects stored files.' It protects data in transit.", "'Certificates last forever.' They expire and can be revoked."],
          ("PKI includes issuing, trusting and revoking certificates.", ""), ["Encrypt in transit (TLS, IPSec, SSH) and at rest (disk, backup encryption).", "CAs sign certificates; self-signed ones aren't trusted by default."],
          [("Which protects data in transit to a website?", ["TLS (HTTPS)", "Full-disk encryption", "A UPS", "Port mirroring"], 0, ["Correct.", "At rest.", "Power.", "Monitoring."]),
           ("What does a certificate authority do?", ["Signs certificates so clients can trust them", "Encrypts every disk in the company", "Assigns IP addresses", "Blocks malicious websites"], 0, ["Correct.", "No.", "No.", "No."]),
           ("What is PKI?", ["The system of CAs, certificates and policies", "A wireless encryption and security protocol", "A routing protocol", "A type of fiber cable"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Encrypted backups protect data:", ["At rest", "In transit only", "In use", "On the wire only"], 0, ["Correct.", "No.", "No.", "No."]),
           ("What is the BEST fix for warnings caused by self-signed certificates on internal devices?", ["Issue certificates from a trusted internal CA", "Tell users to always click through", "Switch the devices to HTTP", "Disable certificate checks in browsers"], 0, ["Correct.", "Trains bad habits.", "Removes encryption.", "Unsafe."])]))

L3 = mk(M, 3, O, "Authentication and authorization services", SRC,
 head("Who are you, and what may you do?", ["A VPN login, a switch admin login and a cloud app login can all use the same identity, but through different services: RADIUS, TACACS+, LDAP and SAML."],
      ("AAA service questions are very common.", ""),
      ["Explain MFA, SSO and time-based authentication", "Compare RADIUS and TACACS+", "Describe LDAP and SAML", "Apply least privilege, RBAC and geofencing"],
      ("Classic: network device admin with per-command authorization = TACACS+; VPN/Wi-Fi user authentication = RADIUS; web SSO = SAML.", "")) + [
  S("concept", "Conceptual explanation", "Authentication methods", [
    UL("MFA: two or more factor types (something you know, have, are).", "SSO: sign in once, access many apps.", "Time-based authentication: time-based one-time passwords (TOTP codes) and rules that allow logins only during set hours.",
       "Least privilege: only the access needed. RBAC: permissions assigned to roles, users assigned to roles.", "Geofencing: allow or block access based on location."),
    C("must", "A password plus a PIN is still one factor (two things you know).", "")], ""),
  S("technical", "Technical explanation", "AAA services", [
    T(["Service", "Transport", "Typical use"], ["RADIUS", "UDP (1812/1813)", "Network access: VPN, Wi-Fi 802.1X; encrypts only the password"], ["TACACS+", "TCP 49", "Device administration; separates AAA and encrypts the whole payload; per-command authorization"],
      ["LDAP / LDAPS", "389 / 636", "Directory lookups and authentication"], ["SAML", "XML over HTTPS", "Web single sign-on between an identity provider and apps"]),
    C("compare", "RADIUS for user network access; TACACS+ for admin access to network devices.", "")], ""),
  S("example", "Real-world example", "One identity, many doors", [
    DEMO(("Wi-Fi", "Staff Wi-Fi uses 802.1X with RADIUS checking directory credentials."), ("Switches", "Admins log into switches via TACACS+, with each command authorised and logged."),
         ("Cloud apps", "SaaS apps use SAML SSO from the company identity provider with MFA."), ("Location", "Logins from countries where the company doesn't operate are blocked by geofencing.")), C("tip", "Need to log every command an admin runs on a router = TACACS+.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Network admins must be authorised per command on routers, with full encryption of the AAA exchange. Which service fits BEST?", ["TACACS+", "RADIUS", "SAML", "LDAP"], 0,
        ["Correct. TACACS+ separates AAA, encrypts the whole payload and supports per-command authorization.", "RADIUS encrypts only the password and is typically used for network access.", "SAML is for web SSO.", "LDAP is a directory protocol."], "Device administration.",
        [("Which combination is true multifactor authentication?", ["A password and a code from an authenticator app", "A password followed by a personal security question", "Two different passwords", "A username and a password"], 0,
          ["Correct. Knowledge plus possession.", "Both are knowledge.", "Both are knowledge.", "Only one factor."])])], ""),
 ] + tail(["'SSO means less security.' With MFA, it often improves security.", "'RADIUS encrypts everything.' Only the password is encrypted.", "'RBAC gives everyone admin rights.' It grants rights by role."],
          ("TACACS+ uses TCP 49; RADIUS uses UDP 1812/1813.", ""), ["MFA, SSO, time-based authentication.", "RADIUS (network access) vs. TACACS+ (device admin).", "LDAP directories, SAML web SSO.", "Least privilege, RBAC, geofencing."],
          [("Which protocol commonly provides web single sign-on between an identity provider and SaaS apps?", ["SAML", "TACACS+", "SNMP", "NTP"], 0, ["Correct.", "Device admin.", "Monitoring.", "Time."]),
           ("Which AAA protocol uses UDP and is common for Wi-Fi 802.1X?", ["RADIUS", "TACACS+", "LDAPS", "Kerberos only"], 0, ["Correct.", "TCP.", "Directory.", "Not the 802.1X backend here."]),
           ("What does least privilege mean?", ["Users get only the access they need", "Users get admin rights by default", "Passwords never expire", "Everyone shares one account"], 0, ["Correct.", "Opposite.", "Unrelated.", "Bad practice."]),
           ("Blocking logins from countries where staff don't work is an example of:", ["Geofencing", "RBAC", "SSO", "Port security"], 0, ["Correct.", "Role-based.", "Single sign-on.", "Switch feature."]),
           ("Assigning permissions to 'Network Admins' and adding users to it is:", ["Role-based access control", "Geofencing", "Single sign-on", "Time-based OTP"], 0, ["Correct.", "Location.", "Login once.", "Code generation."])]))

L4 = mk(M, 4, O, "Segmentation and compliance", SRC,
 head("Keeping risky devices apart", ["Smart cameras, factory controllers, guests and personal phones all need network access, but none should sit on the same network as payroll. Segmentation enforces that, and regulations often require it."],
      ("Segmentation scenarios name a device type and ask where it belongs.", ""),
      ["Explain why IoT/IIoT, OT/SCADA/ICS, guest and BYOD devices are segmented", "Describe data locality, PCI DSS and GDPR at a high level", "Choose segmentation controls"],
      ("Classic: cardholder data = PCI DSS; EU personal data = GDPR; data must stay in-country = data locality.", "")) + [
  S("concept", "Conceptual explanation", "Who gets their own segment", [
    T(["Group", "Why segment"], ["IoT and IIoT", "Weak security, rarely patched"], ["OT, SCADA and ICS", "Safety-critical; outages can harm people or equipment"], ["Guest", "Untrusted devices; internet only"],
      ["BYOD", "Personal devices the company doesn't fully control"]),
    C("must", "Segment with VLANs plus firewall rules between them; VLANs alone don't filter traffic.", "")], ""),
  S("technical", "Technical explanation", "Compliance basics", [
    T(["Requirement", "Applies to", "Network impact"], ["PCI DSS", "Organisations handling payment card data", "Segment the cardholder data environment; restrict and log access"],
      ["GDPR", "Personal data of people in the EU", "Protect personal data; control where it goes"], ["Data locality", "Laws requiring data to stay in a country or region", "Choose data centre and cloud regions carefully"]),
    C("tip", "Good segmentation can reduce how much of the network is in scope for a PCI audit.", "")], ""),
  S("example", "Real-world example", "A retail store", [
    DEMO(("Tills", "Card terminals sit in a PCI segment; only the payment processor is reachable."), ("Cameras", "IP cameras sit in an IoT VLAN that can reach only the video recorder."),
         ("Guests", "Guest Wi-Fi reaches the internet only."), ("Staff phones", "BYOD devices get email and the intranet portal, nothing else.")), C("compare", "Different trust, different segment.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A factory's PLCs and SCADA servers share a network with office PCs. What is the BEST improvement?", ["Place OT systems in a separate segment with strict firewall rules", "Give office PCs admin rights on the PLCs", "Move the PLCs onto the guest Wi-Fi so they are separated from office PCs", "Disable logging on the SCADA servers"], 0,
        ["Correct.", "Increases risk.", "Even less trusted.", "Reduces visibility."], "Safety-critical systems.",
        [("A company stores payment card numbers. Which standard applies?", ["PCI DSS", "GDPR only", "ISO 8601", "IEEE 802.1Q"], 0, ["Correct.", "Personal data in the EU; may also apply but isn't the card standard.", "Date format.", "VLAN tagging."])])], ""),
 ] + tail(["'A VLAN is a firewall.' VLANs separate; firewall rules enforce.", "'IoT devices are low risk because they're small.' They're often the weakest.", "'Compliance only matters to auditors.' It drives real design decisions."],
          ("Data locality is about where data is stored and processed.", ""), ["Segment IoT/IIoT, OT/ICS/SCADA, guest and BYOD.", "PCI DSS for card data, GDPR for EU personal data, data locality for location."],
          [("Which regulation focuses on personal data of people in the EU?", ["GDPR", "PCI DSS", "SOX", "HIPAA only"], 0, ["Correct.", "Card data.", "US financial reporting.", "US health data."]),
           ("Why are IoT devices often placed in their own segment?", ["They are often weakly secured and rarely patched", "They need jumbo frames that office VLANs can't carry", "They can't use DHCP at all", "They only support IPv6"], 0, ["Correct.", "No.", "No.", "No."]),
           ("A law requires customer data to stay inside the country. This is:", ["Data locality", "Geofencing", "Load balancing", "Multitenancy"], 0, ["Correct.", "Login location control.", "Traffic distribution.", "Shared infrastructure."]),
           ("What enforces rules between segments?", ["Firewall rules or ACLs", "VLAN names", "Cable colours", "SSIDs"], 0, ["Correct.", "Names don't filter.", "No.", "No."]),
           ("Which group should normally get internet-only access?", ["Guest devices", "Domain controllers", "SCADA servers", "Core switches"], 0, ["Correct.", "Internal.", "Internal and isolated.", "Infrastructure."])]))

L5 = mk(M, 5, O, "Physical security and deception", SRC,
 head("Locks, cameras and traps", ["The strongest firewall doesn't help if someone can walk into the server room. And some defenders set traps: fake systems that attackers can't resist touching."],
      ("Physical and deception controls round out objective 4.1.", ""),
      ["Describe cameras and locks as physical controls", "Explain honeypots and honeynets", "Choose a control for a scenario"],
      ("Classic: decoy system to detect attackers = honeypot; network of decoys = honeynet.", "")) + [
  S("concept", "Conceptual explanation", "Physical controls", [
    UL("Locks on doors, racks and cabinets: keys, badges, PINs or biometrics.", "Cameras deter and record; useful for investigations.", "Combine with visitor logs and escort policies."),
    C("must", "Physical access often defeats logical controls; protect network closets.", "")], ""),
  S("technical", "Technical explanation", "Deception", [
    T(["Technology", "What it is", "Value"], ["Honeypot", "A single decoy system that looks valuable", "Any interaction is suspicious, giving early warning"], ["Honeynet", "A network of decoys", "Studies attacker behaviour in more depth"]),
    C("tip", "Legitimate users have no reason to touch a honeypot, so alerts from it are high-confidence.", "Keep decoys isolated from real systems.")], ""),
  S("example", "Real-world example", "The fake file server", [
    DEMO(("Setup", "A decoy 'finance-backup' server is placed on the internal network and monitored."), ("Alert", "At 02:00 something scans it and tries to log in."),
         ("Response", "The source is an infected workstation; it's isolated before it reaches real servers."), ("Physical", "Cameras show who entered the IDF the same night, closing another question.")), C("compare", "Honeypots detect; locks and cameras prevent and record.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A security team deploys a fake server that no legitimate user should access, and alerts on any connection to it. What is this?", ["A honeypot", "A jump box", "A proxy server", "A load balancer"], 0,
        ["Correct.", "A hardened admin host.", "Relays traffic.", "Distributes traffic."], "A decoy.",
        [("Which control BEST records who entered a network closet?", ["A badge lock with access logs", "A longer Wi-Fi password", "An SNMP trap", "A DHCP reservation"], 0, ["Correct.", "Unrelated.", "Monitoring network events.", "Addressing."])])], ""),
 ] + tail(["'Honeypots stop attacks.' They detect and distract.", "'Cameras prevent all intrusions.' They deter and record.", "'Physical security is facilities' job only.' Network closets need it too."],
          ("Keep honeypots isolated so they can't be used to attack real systems.", ""), ["Locks and cameras protect equipment.", "Honeypot = one decoy; honeynet = network of decoys."],
          [("What is a honeynet?", ["A network of decoy systems", "A secure Wi-Fi network", "A type of VPN", "A backup site"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Why are honeypot alerts high-confidence?", ["Legitimate users have no reason to access them", "They block all malware automatically", "They encrypt traffic", "They replace firewalls"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Which is a physical security control?", ["A locked rack", "An ACL", "A VLAN", "TLS"], 0, ["Correct.", "Logical.", "Logical.", "Logical."]),
           ("What should a honeypot be isolated from?", ["Real production systems", "The monitoring system", "Its own logs", "The security team"], 0, ["Correct.", "It must be monitored.", "No.", "No."]),
           ("Cameras in a data centre mainly:", ["Deter and record physical access", "Encrypt traffic leaving the server racks", "Assign IP addresses", "Filter URLs"], 0, ["Correct.", "No.", "No.", "No."])], "Module 16 complete."))

LESSONS = [L1, L2, L3, L4, L5]
