"""SecurityX (CAS-005) performance-based questions, original, defender-side. Injected into PBQ_BANK by tools/inject_securityx.py."""

DL = {'1': ('grc', '1.0 Governance, Risk, and Compliance'), '2': ('architecture', '2.0 Security Architecture'),
      '3': ('engineering', '3.0 Security Engineering'), '4': ('operations', '4.0 Security Operations')}

def base(t, obj, prompt, sim=True):
    d = DL[obj[0]]
    return {"type": t, "cert": "securityx", "domain": d[0], "domainLabel": d[1], "sim": sim, "obj": obj, "prompt": prompt}
def row(fixed, ans, opts): return {"cells": [{"fixed": fixed}, {"opts": opts, "ans": ans}]}

P = []

# 1.1 config: document types
DT = ["Policy", "Standard", "Procedure", "Guideline", "Baseline"]
p = base("config", "1.1", "Classify each governance statement by document type.")
p.update({"columns": ["Statement", "Document type"], "rows": [
    row("All customer data must be protected according to its classification", "Policy", DT),
    row("Data at rest must use AES-256; TLS 1.2 or later in transit", "Standard", DT),
    row("Step 1: open the KMS console; Step 2: select the key; Step 3: rotate", "Procedure", DT),
    row("Teams are encouraged to prefer the approved crypto library", "Guideline", DT),
    row("Every Linux server must start from the CIS Level 1 hardened build", "Baseline", DT)],
  "explanation": "Policies state intent; standards are mandatory and measurable; procedures are steps; guidelines are recommendations; baselines are minimum configurations."})
P.append(p)

# 1.2 config: risk treatment
RT = ["Mitigate", "Transfer", "Avoid", "Accept"]
p = base("config", "1.2", "Choose the risk treatment each decision represents.")
p.update({"columns": ["Decision", "Treatment"], "rows": [
    row("Buy a cyber insurance policy covering ransomware losses", "Transfer", RT),
    row("Stop storing card numbers by using the processor's hosted page", "Avoid", RT),
    row("Deploy MFA and EDR to reduce the likelihood of account takeover", "Mitigate", RT),
    row("Risk owner signs off a low-impact legacy risk with a 6-month review date", "Accept", RT)],
  "explanation": "Insurance transfers financial impact; stopping the activity avoids it; controls mitigate; documented sign-off accepts it."})
P.append(p)

# 1.2 config: quantitative risk
RV = ["$40,000", "$80,000", "$120,000", "$20,000"]; YN = ["Yes", "No"]
p = base("config", "1.2", "A database is valued at $400,000 with a 20% exposure factor for a breach. Breaches are expected once every two years. A control costing $30,000 a year would halve the ARO. Complete the analysis.")
p.update({"columns": ["Item", "Value"], "rows": [
    row("Single loss expectancy (SLE)", "$80,000", RV),
    row("Annualised loss expectancy (ALE) today", "$40,000", RV),
    row("ALE with the control", "$20,000", RV),
    row("Is the control cost-justified on these numbers?", "No", YN)],
  "explanation": "SLE = 400,000 x 0.2 = 80,000. ALE = 80,000 x 0.5 = 40,000. With the control ALE = 20,000, a 20,000 reduction, which is less than the 30,000 cost."})
P.append(p)

# 1.4 match: STRIDE
p = base("match", "1.4", "Match each threat to its STRIDE category.", sim=False)
p.update({"pairs": [
    {"left": "An attacker reuses a stolen session token to act as a user", "right": "Spoofing"},
    {"left": "A message is altered between two services", "right": "Tampering"},
    {"left": "A user denies approving a payment and no reliable log exists", "right": "Repudiation"},
    {"left": "An API returns other customers' records", "right": "Information disclosure"},
    {"left": "Requests flood a login endpoint until it stops responding", "right": "Denial of service"},
    {"left": "A normal user calls an admin-only function", "right": "Elevation of privilege"}],
  "explanation": "STRIDE maps threats to the property they violate: authentication, integrity, non-repudiation, confidentiality, availability and authorisation."})
P.append(p)

# 2.1 config: resilience strategy
DR = ["Backup and restore", "Pilot light", "Warm standby", "Active-active"]
p = base("config", "2.1", "Pick the lowest-cost recovery design that meets each system's objectives.")
p.update({"columns": ["System (RPO / RTO)", "Design"], "rows": [
    row("Document archive (24 h / 72 h)", "Backup and restore", DR),
    row("HR portal (1 h / 6 h); core data must already be replicated", "Pilot light", DR),
    row("Order management (5 min / 30 min)", "Warm standby", DR),
    row("Payment authorisation (near zero / near zero)", "Active-active", DR)],
  "explanation": "Tighter objectives require more of the system to already be running at the recovery site, at higher cost."})
P.append(p)

# 2.2 order: secure SDLC
p = base("order", "2.2", "Put these security activities in the order they occur in a secure development life cycle.")
p.update({"steps": ["Define security requirements and abuse cases", "Threat model the design", "SAST and SCA during the build",
                    "DAST and fuzzing in the test environment", "Sign artifacts and deploy with hardened configuration",
                    "Monitor and patch in operation", "Sanitise data and revoke access at retirement"],
  "explanation": "Requirements, design, build, test, deploy, operate and retire each carry their own security activities."})
P.append(p)

# 2.4 config: authentication design
AU = ["FIDO2 security key", "OIDC federation", "SCIM provisioning", "Just-in-time elevation via PAM", "ABAC policy"]
p = base("config", "2.4", "Choose the capability that meets each access requirement.")
p.update({"columns": ["Requirement", "Capability"], "rows": [
    row("Administrators need phishing-resistant MFA", "FIDO2 security key", AU),
    row("A partner's staff must use their own company identities in our app", "OIDC federation", AU),
    row("Leavers must lose SaaS access automatically when HR disables them", "SCIM provisioning", AU),
    row("Production admin rights only for 2 hours after approval", "Just-in-time elevation via PAM", AU),
    row("Access depends on data label, device compliance and department", "ABAC policy", AU)],
  "explanation": "Each requirement maps to a specific identity capability."})
P.append(p)

# 2.5 config: key management model
KM = ["Provider-managed keys", "Customer-managed keys in KMS", "Bring your own key (BYOK)", "Hold your own key (HYOK)"]
p = base("config", "2.5", "Choose the key management model that fits each requirement.")
p.update({"columns": ["Requirement", "Model"], "rows": [
    row("Simplest option; no key management by the company", "Provider-managed keys", KM),
    row("Company controls rotation and revocation; managed services must still work", "Customer-managed keys in KMS", KM),
    row("Key material must be generated on the company's own HSM and imported", "Bring your own key (BYOK)", KM),
    row("The provider must never be able to access the keys", "Hold your own key (HYOK)", KM)],
  "explanation": "Control increases from provider-managed to HYOK; HYOK can limit what managed services can do."})
P.append(p)

# 2.6 match: zero trust components
p = base("match", "2.6", "Match each Zero Trust component to its role.", sim=False)
p.update({"pairs": [
    {"left": "Decides whether a request is allowed", "right": "Policy engine"},
    {"left": "Sets up or tears down the session after a decision", "right": "Policy administrator"},
    {"left": "Allows or blocks traffic in the data path", "right": "Policy enforcement point"},
    {"left": "Supplies device health signals", "right": "Endpoint management / EDR"},
    {"left": "Supplies identity and authentication context", "right": "Identity provider"}],
  "explanation": "NIST SP 800-207 separates decision (PE), session control (PA) and enforcement (PEP), fed by identity and device signals."})
P.append(p)

# 3.1 evidence: SSO outage
p = base("evidence", "3.1", "SAML SSO to the HR app fails for every user since 09:00. Select the TWO lines that identify the cause.")
p.update({"mode": "lines", "exhibit": {"title": "SP and IdP logs", "lines": [
    "09:00:02 IdP: signing certificate rotated (new thumbprint 7C:41:..)",
    "09:00:05 SP: user alice@corp.example - SAML response received",
    "09:00:05 SP: ERROR signature validation failed (trusted thumbprint A1:9F:..)",
    "09:00:06 SP: NTP offset +0.3 s",
    "09:01:10 IdP: conditional access - device compliant, MFA satisfied",
    "09:02:00 SP: TLS handshake with IdP metadata URL OK"]},
  "correct": [0, 2],
  "explanation": "The IdP rotated its signing certificate, and the SP still trusts the old thumbprint, so signatures fail. Time, MFA and TLS are fine."})
P.append(p)

# 3.3 config: network fixes
NF = ["DHCP snooping", "Dynamic ARP inspection", "MSS clamping on the tunnel", "Negative trust anchor (temporary)", "MAB with profiling to a restricted VLAN", "DMARC p=reject"]
p = base("config", "3.3", "Choose the fix for each network security problem.")
p.update({"columns": ["Problem", "Fix"], "rows": [
    row("Clients get addresses from a rogue DHCP server", "DHCP snooping", NF),
    row("ARP spoofing redirects traffic between hosts", "Dynamic ARP inspection", NF),
    row("Large transfers stall across a site-to-site VPN", "MSS clamping on the tunnel", NF),
    row("One external domain fails DNSSEC validation while its owner fixes it", "Negative trust anchor (temporary)", NF),
    row("Badge readers can't run an 802.1X supplicant", "MAB with profiling to a restricted VLAN", NF),
    row("Outsiders spoof email from the company's domain", "DMARC p=reject", NF)],
  "explanation": "Each control addresses a specific layer-2, tunnel, DNS, access or email problem without disabling security."})
P.append(p)

# 3.4 match: hardware security
p = base("match", "3.4", "Match each requirement to the hardware security technology.", sim=False)
p.update({"pairs": [
    {"left": "Root CA private key in certified, tamper-resistant hardware", "right": "HSM"},
    {"left": "Release disk keys only if the boot chain is unchanged", "right": "TPM sealing with measured boot"},
    {"left": "Block unsigned bootloaders", "right": "UEFI Secure Boot"},
    {"left": "Protect data in use from the host administrator", "right": "Secure enclave (TEE)"},
    {"left": "Restore known-good firmware after corruption", "right": "Firmware resiliency recovery"}],
  "explanation": "Each technology anchors a different part of hardware trust."})
P.append(p)

# 3.5 config: OT controls
OT = ["Data diode", "Passive monitoring via tap", "Monitored jump host", "Virtual patching (IPS)", "Isolated segment with allow-list"]
p = base("config", "3.5", "Choose the control for each operational technology requirement.")
p.update({"columns": ["Requirement", "Control"], "rows": [
    row("Plant data flows to IT, but nothing may flow back", "Data diode", OT),
    row("Watch PLC traffic without sending any packets", "Passive monitoring via tap", OT),
    row("A vendor needs occasional, recorded remote access", "Monitored jump host", OT),
    row("Block exploits for a known flaw that can't be patched", "Virtual patching (IPS)", OT),
    row("An unsupported HMI must only talk to its two controllers", "Isolated segment with allow-list", OT)],
  "explanation": "OT security relies on isolation, passive visibility and compensating controls because systems often can't change."})
P.append(p)

# 3.8 config: crypto use cases
CU = ["Digital signature", "Tokenisation", "Format-preserving encryption", "Mutual TLS", "Salted Argon2 hashing", "Envelope encryption"]
p = base("config", "3.8", "Choose the cryptographic technique for each use case.")
p.update({"columns": ["Use case", "Technique"], "rows": [
    row("Prove a firmware update came from the vendor and wasn't altered", "Digital signature", CU),
    row("Remove card numbers from most systems while a vault maps them back", "Tokenisation", CU),
    row("Encrypt account numbers but keep the field format for a legacy system", "Format-preserving encryption", CU),
    row("Two internal services must prove their identities to each other", "Mutual TLS", CU),
    row("Store user passwords so offline guessing is slow", "Salted Argon2 hashing", CU),
    row("Encrypt terabytes of data while the master key stays in the HSM", "Envelope encryption", CU)],
  "explanation": "Match the security goal (authenticity, scope reduction, format, identity, password storage, key protection) to the technique."})
P.append(p)

# 4.1 evidence: monitoring
p = base("evidence", "4.1", "Review these alerts for one user. Select the THREE lines that together suggest account compromise.")
p.update({"mode": "lines", "exhibit": {"title": "Entity timeline: j.ortiz", "lines": [
    "08:02 Sign-in from Chicago, managed laptop, MFA passed",
    "08:14 Sign-in from Lagos, unmanaged device, MFA push approved",
    "08:20 Mailbox rule created: forward all mail to external address",
    "08:31 Opened quarterly report from SharePoint (normal pattern)",
    "08:40 Downloaded 12 GB from finance share (baseline 150 MB/day)",
    "09:00 Password changed via self-service after MFA"]},
  "correct": [1, 2, 4],
  "explanation": "Impossible travel from an unmanaged device, a forwarding rule to an external address and a download 80x the baseline together indicate compromise. The other events fit normal activity."})
P.append(p)

# 4.2 config: vulnerability fixes
VF = ["Parameterised queries", "Context-aware output encoding", "Object-level authorisation checks", "Destination allow-list", "Disable external entities", "Atomic transactions"]
p = base("config", "4.2", "Choose the root-cause fix for each finding.")
p.update({"columns": ["Finding", "Fix"], "rows": [
    row("User input concatenated into SQL statements", "Parameterised queries", VF),
    row("Search terms reflected into HTML without encoding", "Context-aware output encoding", VF),
    row("Changing an invoice ID returns another customer's invoice", "Object-level authorisation checks", VF),
    row("URL-fetch feature can reach the metadata service", "Destination allow-list", VF),
    row("XML upload can read local server files", "Disable external entities", VF),
    row("Two simultaneous requests redeem one voucher twice", "Atomic transactions", VF)],
  "explanation": "Fix the class of flaw at its root; WAF rules or IP blocks only mitigate."})
P.append(p)

# 4.4 order: evidence collection
p = base("order", "4.4", "A cloud VM is confirmed compromised. Put the response steps in the correct order to preserve evidence and contain the threat.")
p.update({"steps": ["Attach a quarantine security group allowing only forensics access", "Capture memory from the running instance",
                    "Snapshot all attached volumes and record their hashes", "Revoke the instance role's active sessions",
                    "Export relevant control-plane and flow logs to the evidence store", "Rebuild the service from a clean, patched image"],
  "explanation": "Contain without destroying evidence, collect volatile data first, preserve disks and logs, cut credentials, then recover cleanly."})
P.append(p)

# 4.3 config: threat intel
TI = ["Strategic", "Operational", "Tactical", "Technical", "TLP:AMBER", "TLP:RED"]
p = base("config", "4.3", "Classify each threat intelligence item or sharing requirement.")
p.update({"columns": ["Item", "Classification"], "rows": [
    row("Board briefing on which groups target our sector and why", "Strategic", TI),
    row("Expected timing and targets of an upcoming campaign", "Operational", TI),
    row("Actor's techniques mapped to ATT&CK for hunters", "Tactical", TI),
    row("List of malicious IP addresses and file hashes for blocking", "Technical", TI),
    row("Share within the recipient's organisation only, need-to-know", "TLP:AMBER", TI),
    row("Share only with the named people in the meeting", "TLP:RED", TI)],
  "explanation": "Intel levels match audiences from executives to tools; TLP labels control redistribution."})
P.append(p)

# ---- added for practice exams 4-5 ----
# 1.3 config: privacy and cross-jurisdiction requirements
PR = ["GDPR", "CCPA/CPRA", "LGPD", "COPPA", "Export controls", "Legal hold"]
p = base("config", "1.3", "Choose the requirement that applies MOST directly to each situation.")
p.update({"columns": ["Situation", "Requirement"], "rows": [
    row("Processing personal data of people in Germany", "GDPR", PR),
    row("California consumers ask what personal data is sold", "CCPA/CPRA", PR),
    row("A Brazilian subsidiary stores customer records", "LGPD", PR),
    row("A US learning app collects data from 10-year-olds", "COPPA", PR),
    row("Shipping strong encryption software to a restricted country", "Export controls", PR),
    row("Records relevant to a lawsuit must not be deleted", "Legal hold", PR)],
  "explanation": "Privacy laws are tied to where data subjects live; export controls cover technology transfer; legal holds suspend deletion for litigation."})
P.append(p)

# 3.6 match: SCAP components
p = base("match", "3.6", "Match each SCAP component to its role.", sim=False)
p.update({"pairs": [
    {"left": "Checklist and benchmark format (e.g. CIS settings)", "right": "XCCDF"},
    {"left": "Language for testing a system's state", "right": "OVAL"},
    {"left": "Standard names for platforms and products", "right": "CPE"},
    {"left": "Identifiers for publicly known vulnerabilities", "right": "CVE"},
    {"left": "Severity scoring for vulnerabilities", "right": "CVSS"}],
  "explanation": "SCAP combines these standards so scanners can check configuration and vulnerability status consistently."})
P.append(p)

# 4.4 evidence: phishing email headers
p = base("evidence", "4.4", "A finance user received a payment-change email that appears to come from a supplier. Select the THREE header lines that show it was spoofed.")
p.update({"mode": "lines", "exhibit": {"title": "Message headers (excerpt)", "lines": [
    "From: \"Accounts\" <billing@supplier.example>",
    "Reply-To: billing@supp1ier-payments.example",
    "Received: from mail.supplier.example (203.0.113.10) by mx.corp.example",
    "Authentication-Results: spf=fail (198.51.100.40 not permitted) smtp.mailfrom=supplier.example",
    "Authentication-Results: dmarc=fail (p=reject) header.from=supplier.example",
    "Subject: Updated bank details for invoice 4471"]},
  "correct": [1, 3, 4],
  "explanation": "The Reply-To uses a look-alike domain, SPF fails for the sending IP and DMARC fails. The From display, a plausible Received line and the subject alone don't prove spoofing."})
P.append(p)
