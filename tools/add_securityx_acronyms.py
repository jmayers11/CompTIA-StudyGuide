"""Adds the SecurityX CAS-005 acronym study set ("sx") to ACRONYMS in the build base and wires it into the Acronym Trainer.
Idempotent. Original descriptions; a study list built from the objectives, not an official CompTIA list."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'index_backup_2026-12-01_before-academy.html')
h = open(BASE, encoding='utf-8').read()

TAG = ['ABAC', 'ACL', 'AES', 'ALE', 'ARO', 'ATT&CK', 'BIA', 'BCP', 'CA', 'CASB', 'CMK', 'CRL', 'CSP', 'CSPM', 'CSR', 'CSRF', 'CVE', 'CVSS', 'CWPP',
       'DAST', 'DDoS', 'DLP', 'DMARC', 'DKIM', 'SPF', 'DNSSEC', 'DR', 'EDR', 'XDR', 'FIM', 'GDPR', 'HIPAA', 'HSM', 'IaC', 'IAM', 'IdP', 'IDS', 'IPS',
       'IoC', 'IoT', 'JIT', 'KMS', 'KPI', 'MDM', 'MFA', 'ML', 'MTTR', 'NAC', 'NIST', 'OAuth', 'OCSP', 'OIDC', 'OT', 'PBKDF2', 'PFS', 'PKI', 'RPO', 'RTO',
       'SASE', 'SAML', 'SAST', 'SBOM', 'SCA', 'SCADA', 'SIEM', 'SLE', 'SOAR', 'SOC', 'SSO', 'SSRF', 'STIX', 'TAXII', 'STRIDE', 'TLS', 'TPM', 'UEBA',
       'WAF', 'XSS', 'ZTNA', 'ICS', 'ECC', 'RSA', 'HMAC', 'IKE', 'SDLC', 'TTP', 'PAM:Privileged', 'RBAC:Role', 'AI-TEE', 'PCI DSS', 'SOC 2']

def N(acr, exp, cat, desc, scen, id=None):
    return {"id": id or ("SX-" + acr), "acr": acr, "exp": {"sx": exp}, "sets": ["sx"], "cat": cat, "desc": desc, "scen": scen, "note": ""}

NEW = [
 N("ASR", "Attack Surface Reduction (rules)", "ops", "Endpoint rules that block risky behaviours such as Office apps launching scripts.", "A rule stops a Word macro from spawning PowerShell."),
 N("BYOK", "Bring Your Own Key", "crypto", "Customer generates key material and imports it into the provider's key service.", "A bank creates keys in its own HSM and imports them into cloud KMS."),
 N("HYOK", "Hold Your Own Key", "crypto", "Keys stay in a customer-controlled system outside the provider, which can't access them.", "A regulated archive is encrypted with keys in an external key manager."),
 N("CNAPP", "Cloud-Native Application Protection Platform", "cloud", "Platform combining posture management, workload protection and identity risk for cloud.", "One console shows misconfigurations, vulnerable containers and risky roles."),
 N("COBIT", "Control Objectives for Information and Related Technologies", "grc", "Framework for governing and managing enterprise IT in line with business goals.", "Leadership aligns IT processes with business objectives using its governance model."),
 N("CSF", "Cybersecurity Framework (NIST)", "grc", "Outcome-based framework with Govern, Identify, Protect, Detect, Respond and Recover functions.", "A company scores its current and target profiles across the six functions."),
 N("CT", "Certificate Transparency", "crypto", "Public logs of issued certificates that let domain owners spot mis-issuance.", "Monitoring alerts when an unknown CA issues a certificate for the company domain."),
 N("CTI", "Cyber Threat Intelligence", "threat", "Analysed information about adversaries, their intent and methods.", "Hunters use reports on a group's techniques to plan a search."),
 N("DAI", "Dynamic ARP Inspection", "net", "Switch feature that drops ARP packets not matching trusted IP-to-MAC bindings.", "Spoofed ARP replies on a user VLAN are blocked."),
 N("DoH", "DNS over HTTPS", "net", "Encrypts DNS lookups inside HTTPS, which can bypass corporate resolvers if unmanaged.", "Policy forces endpoints to use the corporate resolver instead of public encrypted DNS."),
 N("EF", "Exposure Factor", "grc", "Percentage of an asset's value lost in a single incident.", "A breach would destroy 30% of the database's value."),
 N("FIDO2", "Fast Identity Online 2", "idm", "Standard for phishing-resistant, public-key authentication bound to the website.", "Admins sign in with security keys that a fake site can't use."),
 N("FPE", "Format-Preserving Encryption", "crypto", "Encryption whose output keeps the original data's format and length.", "Encrypted account numbers still pass a legacy system's field validation."),
 N("GRC", "Governance, Risk and Compliance", "grc", "Combined management of policies, risks, controls and regulatory obligations, often in one tool.", "A platform tracks policies, exceptions, risks and audit evidence together."),
 N("HSTS", "HTTP Strict Transport Security", "app", "Header that tells browsers to use only HTTPS for a domain.", "Typing http:// still loads the secure version of the site."),
 N("IAST", "Interactive Application Security Testing", "app", "Testing with an agent inside the running app that sees code paths during tests.", "Integration tests reveal an injection flaw along with the exact code line."),
 N("KEM", "Key Encapsulation Mechanism", "crypto", "Method for securely establishing a shared key; post-quantum standards define new ones.", "A hybrid TLS handshake combines a classical exchange with ML-KEM."),
 N("KRI", "Key Risk Indicator", "grc", "Metric that warns of rising risk before an incident occurs.", "Unpatched internet-facing systems above zero triggers escalation."),
 N("LAPS", "Local Administrator Password Solution", "idm", "Randomises and rotates each device's local admin password and stores it securely.", "Stolen local admin credentials from one PC don't work on any other."),
 N("MAB", "MAC Authentication Bypass", "net", "Lets devices without an 802.1X supplicant authenticate by hardware address, usually to a restricted VLAN.", "Printers and badge readers are profiled and placed on a limited segment."),
 N("MPC", "Secure Multiparty Computation", "crypto", "Lets several parties compute a result without revealing their private inputs.", "Banks detect shared fraud patterns without exchanging customer records."),
 N("MTD", "Maximum Tolerable Downtime", "grc", "Longest a process can be unavailable before unacceptable harm; recovery time must fit within it.", "Payroll can be down at most 48 hours, so its recovery target is set at 24."),
 N("MTTC", "Mean Time to Contain", "ops", "Average time from detecting an incident to containing it.", "Containment time fell from 9 to 3 hours after automated isolation."),
 N("MTTD", "Mean Time to Detect", "ops", "Average time between an incident starting and the team noticing it.", "New detections cut average detection time from days to hours."),
 N("NDR", "Network Detection and Response", "ops", "Analyses network traffic to detect threats and support response.", "A sensor on a tap flags beaconing from a server to an unknown host."),
 N("PAW", "Privileged Access Workstation", "idm", "Hardened, dedicated device used only for administrative tasks.", "Domain admins manage servers only from locked-down admin laptops."),
 N("PQC", "Post-Quantum Cryptography", "crypto", "Algorithms designed to resist attacks by future quantum computers.", "A roadmap moves long-lived data to quantum-resistant key exchange."),
 N("RACI", "Responsible, Accountable, Consulted, Informed", "grc", "Matrix that assigns roles for tasks and decisions, with one person accountable.", "The data owner is accountable for access approvals; IT is responsible for changes."),
 N("RASP", "Runtime Application Self-Protection", "app", "Security inside the running application that detects and blocks attacks in real time.", "An agent blocks an injection attempt at the vulnerable function."),
 N("RMF", "Risk Management Framework", "grc", "Structured process for categorising systems, selecting controls and authorising operation (NIST).", "A system goes through control selection, assessment and authorisation before go-live."),
 N("RPKI", "Resource Public Key Infrastructure", "net", "Cryptographically links IP prefixes to authorised origin networks so routers can reject hijacks.", "Routers drop route announcements from an unauthorised origin."),
 N("SCIM", "System for Cross-domain Identity Management", "idm", "Standard for automatically creating, updating and removing user accounts across apps.", "Disabling a leaver in the directory removes their SaaS accounts."),
 N("SoD", "Separation of Duties", "grc", "Splitting critical tasks so no single person can complete them alone.", "The person who requests a payment can't also approve it."),
 N("SOX", "Sarbanes-Oxley Act", "grc", "US law requiring controls over financial reporting for public companies.", "Changes to the finance system need approval and logged review."),
 N("SPN", "Service Principal Name", "idm", "Unique identifier Kerberos uses to find the account running a service.", "A missing name for a web alias makes clients fall back to NTLM."),
 N("TLP", "Traffic Light Protocol", "threat", "Labels (CLEAR, GREEN, AMBER, RED) that control how shared intelligence may be redistributed.", "An AMBER report may be shared inside the recipient's organisation only."),
 N("XXE", "XML External Entity", "app", "Parser flaw where external entity references read files or reach internal systems.", "An XML upload returns the contents of a server's password file."),
 N("ZTA", "Zero Trust Architecture", "idm", "Design with no implicit trust from network location; every request is verified.", "Each app request is checked against identity, device and context."),
 N("PLC", "Programmable Logic Controller", "hw", "Industrial computer that controls machinery and processes.", "A plant's conveyor speeds are set by controllers on the field network."),
 N("HMI", "Human-Machine Interface", "hw", "Screen or panel operators use to monitor and control industrial processes.", "Operators view tank levels and alarms on a control-room panel."),
 N("TOCTOU", "Time of Check to Time of Use", "app", "Race condition where a value changes between being checked and being used.", "Two simultaneous requests redeem one voucher twice."),
 N("CSPRNG", "Cryptographically Secure Pseudo-Random Number Generator", "crypto", "Random number source suitable for keys and tokens.", "Session tokens are generated from the OS secure random source."),
 N("DevSecOps", "Development, Security and Operations", "app", "Practice of building security checks and ownership into development pipelines.", "Every merge runs code, dependency and image scans owned by the dev team."),
 N("SSDF", "Secure Software Development Framework", "app", "NIST practices (SP 800-218) for building secure software.", "A vendor shows how its build process meets the published practices."),
 N("SLSA", "Supply-chain Levels for Software Artifacts", "app", "Framework of levels for build integrity and provenance.", "Release artifacts carry signed provenance showing how they were built."),
 N("DGA", "Domain Generation Algorithm", "threat", "Malware technique that creates many pseudo-random domains to find its controller.", "DNS logs show hundreds of random-looking domains queried each hour."),
 N("C2", "Command and Control", "threat", "Channel attackers use to send instructions to compromised systems.", "An infected host beacons to an external server every 60 seconds."),
 N("ISAC", "Information Sharing and Analysis Center", "threat", "Sector organisation through which members share threat information.", "A bank receives early warning of a campaign from its sector group."),
]

i = h.index('const ACRONYMS = ['); j = h.index('];\n', i)
A = json.loads(h[i + 17:j + 1])
byid = {a['id']: a for a in A}
for t in TAG:
    a = byid[t]
    if 'sx' not in a['sets']: a['sets'].append('sx')
    a['exp']['sx'] = next(iter(v for k, v in a['exp'].items() if k != 'sx'))
for n in NEW:
    assert n['id'] not in byid or byid[n['id']]['sets'] == ['sx'], ('id clash', n['id'])
    assert not (len(n['acr']) > 2 and re.search(r'\b' + re.sub(r'[^A-Za-z0-9]', '.', n['acr']) + r'\b', n['desc'])), ('desc contains acronym', n['acr'])
    if n['id'] in byid: A[A.index(byid[n['id']])] = n
    else: A.append(n)
A.sort(key=lambda a: a['acr'].lower())
h = h[:i + 17] + json.dumps(A, ensure_ascii=False) + h[j + 1:]
sx = sum('sx' in a['sets'] for a in A)

def rep(a, b, cnt=1):
    global h
    if b in h and a not in h: return
    assert h.count(a) == cnt, (a[:60], h.count(a)); h = h.replace(a, b)
rep("cl: 'Cloud+ CV0-004', both: 'All lists' };", "cl: 'Cloud+ CV0-004', sx: 'SecurityX CAS-005', both: 'All lists' };")
h = re.sub(r'<option value="sx">SecurityX CAS-005 \(\d+\)</option>', '', h)
h = re.sub(r'(<option value="cl">Cloud\+ CV0-004 \(\d+\)</option>)<option value="both">All lists \(\d+\)</option>',
           lambda m: m.group(1) + f'<option value="sx">SecurityX CAS-005 ({sx})</option><option value="both">All lists ({len(A)})</option>', h)
h = re.sub(r'(Linux\+ XK0-006 \(\d+\)) and (Cloud\+ CV0-004 \(\d+\))( and SecurityX CAS-005 \(\d+\))? study lists',
           lambda m: f'{m.group(1)}, {m.group(2)} and SecurityX CAS-005 ({sx}) study lists', h)
h = re.sub(r'(Linux\+ XK0-006 \(\d+\)), (Cloud\+ CV0-004 \(\d+\)) and SecurityX CAS-005 \(\d+\) study lists',
           lambda m: f'{m.group(1)}, {m.group(2)} and SecurityX CAS-005 ({sx}) study lists', h)
rep("activeTrack === 'cloud_plus' ? 'cl' : 'both'; }", "activeTrack === 'cloud_plus' ? 'cl' : activeTrack === 'securityx' ? 'sx' : 'both'; }")
rep("a.exp.cysa || a.exp.sec || a.exp.ai || a.exp.lx || a.exp.cl; }", "a.exp.cysa || a.exp.sec || a.exp.ai || a.exp.lx || a.exp.cl || a.exp.sx; }")
rep("(a.exp.cysa || a.exp.sec || a.exp.ai || a.exp.lx || a.exp.cl)) || '');", "(a.exp.cysa || a.exp.sec || a.exp.ai || a.exp.lx || a.exp.cl || a.exp.sx)) || '');")
rep("ck !== 'linux_plus' && ck !== 'cloud_plus') return;", "ck !== 'linux_plus' && ck !== 'cloud_plus' && ck !== 'securityx') return;")
rep("ck === 'cloud_plus' ? 'cl' : 'sec', pool", "ck === 'cloud_plus' ? 'cl' : ck === 'securityx' ? 'sx' : 'sec', pool")
rep("securityx: [['Learn', ['notes', 'flashcards']],", "securityx: [['Learn', ['notes', 'flashcards', 'acronyms']],")
rep("const ACR_EXPAND_SKIP = new Set(['AZ', ", "const ACR_EXPAND_SKIP = new Set(['CT', 'EF', 'C2', 'SoD', 'AZ', ")
open(BASE, 'w', encoding='utf-8').write(h)
print('ACRONYMS:', len(A), 'SecurityX set:', sx, 'new:', len(NEW), 'tagged:', len(TAG))
