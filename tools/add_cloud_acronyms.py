"""Adds the Cloud+ CV0-004 acronym set ("cl") to ACRONYMS in the build base and wires it into the Acronym Trainer.
Idempotent: re-running retags existing entries and replaces the new entries by id. Original descriptions; study list built from the objectives."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'index_backup_2026-12-01_before-academy.html')
h = open(BASE, encoding='utf-8').read()

# Existing entries to tag (by id) with the Cloud+ meaning.
TAG = ['IaaS', 'PaaS', 'SaaS', 'VPC', 'VPN', 'DNS', 'NAT', 'BGP', 'SLA', 'SLO', 'LX-SLI', 'RPO', 'RTO', 'MTTR', 'MTBF', 'HA', 'DR', 'IAM', 'MFA', 'SSO', 'SAML',
       'RBAC:Role', 'HSM', 'TLS', 'WAF', 'DDoS', 'CASB', 'DLP', 'SIEM', 'SOAR', 'CVE', 'CVSS', 'IaC', 'API', 'JSON', 'YAML', 'VM', 'GPU', 'LX-CPU', 'LX-RAM', 'SSD',
       'LX-NFS', 'SMB', 'LX-NAS', 'SAN:Storage', 'RAID', 'ACL', 'SDN', 'VLAN', 'MTU', 'HTTPS', 'SSH', 'RDP', 'SQL', 'IoT', 'ML', 'GDPR', 'SDK', 'XSS', 'VDI', 'EDR',
       'DHCP', 'PKI', 'CA', 'PAM:Privileged', 'LDAP', 'GRE', 'IKE', 'SASE', 'ZTNA', 'LX-NIC', 'PCI DSS', 'AI-CI_CD']

def N(acr, exp, cat, desc, scen, id=None):
    return {"id": id or acr, "acr": acr, "exp": {"cl": exp}, "sets": ["cl"], "cat": cat, "desc": desc, "scen": scen, "note": ""}

NEW = [
 N("FaaS", "Function as a Service", "cloud", "Serverless model where the provider runs short pieces of code when events fire and bills per execution.", "An upload event triggers code that resizes the image, then the code stops and billing ends."),
 N("DBaaS", "Database as a Service", "cloud", "Managed database where the provider handles patching, backups and failover while you design schemas.", "The team creates a managed relational database with automatic backups instead of installing one on a VM."),
 N("CaaS", "Container as a Service", "cloud", "Managed platform for running containers without managing the underlying orchestration hosts.", "Developers push images and the provider schedules them on hosts it maintains."),
 N("DaaS", "Desktop as a Service", "cloud", "Virtual desktops hosted and managed by a cloud provider and streamed to users.", "Contractors get cloud-hosted Windows desktops for six months without company laptops."),
 N("CDN", "Content Delivery Network", "net", "Network of edge servers that cache content close to users to cut latency and offload origin servers.", "Product images load quickly in Asia because they're served from a nearby edge cache."),
 N("AZ", "Availability Zone", "cloud", "Isolated data centre location inside a region with its own power, cooling and network.", "Web servers are spread across three zones so a facility power failure doesn't stop the site."),
 N("OIDC", "OpenID Connect", "idm", "Identity layer on top of OAuth 2.0 that lets apps verify who a user is through an identity provider.", "Staff sign in to a web app with their company identity using ID tokens from the IdP."),
 N("OAuth", "Open Authorization", "idm", "Framework for delegated authorisation that issues access tokens instead of sharing passwords.", "A reporting tool gets read-only access to a calendar API without ever seeing the user's password."),
 N("ABAC", "Attribute-Based Access Control", "idm", "Access model that decides using attributes such as department, resource tags, time or location.", "Users can stop only instances whose team tag matches their own team attribute."),
 N("KMS", "Key Management Service", "crypto", "Managed service that creates, stores, rotates and controls use of encryption keys.", "Volumes and buckets are encrypted with keys whose use is logged and restricted by key policy."),
 N("CMK", "Customer-Managed Key", "crypto", "Encryption key whose policy, rotation and deletion the customer controls rather than the provider.", "The company disables its own key to make an old dataset unreadable after retention ends."),
 N("CSPM", "Cloud Security Posture Management", "cloud", "Tool that continuously checks cloud configurations across accounts against security policies.", "A daily report flags public buckets and open admin ports in 60 accounts."),
 N("CWPP", "Cloud Workload Protection Platform", "cloud", "Security for VMs, containers and serverless workloads at runtime, such as vulnerability and behaviour monitoring.", "An agent alerts when a container starts an unexpected shell process."),
 N("REST", "Representational State Transfer", "app", "API style using HTTP methods such as GET, POST, PUT and DELETE on resources, usually with JSON bodies.", "The client sends POST /orders with a JSON body and receives 201 Created."),
 N("vCPU", "Virtual Central Processing Unit", "hw", "A virtual processor assigned to a VM, scheduled onto physical cores by the hypervisor.", "A host with 32 cores runs VMs totalling 96 virtual processors, a 3:1 ratio."),
 N("IOPS", "Input/Output Operations Per Second", "hw", "Measure of how many read and write operations storage can handle each second; key for databases.", "A database volume hits its operations limit, so the team provisions a faster tier."),
 N("iSCSI", "Internet Small Computer Systems Interface", "hw", "Protocol that carries block storage commands over IP networks.", "A server mounts a remote disk over the network as if it were a local drive."),
 N("VXLAN", "Virtual Extensible LAN", "net", "Overlay protocol that tunnels layer 2 networks over layer 3, supporting millions of segments.", "VMs on hosts in different racks share one logical network through an overlay."),
 N("TTL", "Time to Live", "net", "Value that limits how long a DNS answer is cached, or how many hops a packet may travel.", "The team lowers the record's cache time a day before moving the site."),
 N("ACID", "Atomicity, Consistency, Isolation, Durability", "app", "Properties that make database transactions all-or-nothing and reliable.", "A bank transfer either debits and credits both accounts or changes neither."),
 N("NoSQL", "Not Only SQL", "app", "Family of non-relational databases such as key-value, document, graph and wide-column stores.", "A product catalogue with varying attributes is stored as JSON documents."),
 N("ETL", "Extract, Transform, Load", "app", "Process that pulls data from sources, reshapes it and loads it into a warehouse.", "Nightly jobs copy sales data, clean it and load it for reporting."),
 N("HIPAA", "Health Insurance Portability and Accountability Act", "grc", "US law that sets privacy and security rules for protected health information.", "A clinic's cloud provider signs an agreement before hosting patient records."),
 N("FedRAMP", "Federal Risk and Authorization Management Program", "grc", "US government programme that authorises cloud services for use by federal agencies.", "An agency may only use cloud services with an authorisation at the right impact level."),
 N("SOC 2", "System and Organization Controls 2", "grc", "Independent audit report on a service provider's controls for security, availability and confidentiality.", "A customer reviews the provider's annual audit report during vendor due diligence.", id="SOC 2"),
 N("CMDB", "Configuration Management Database", "ops", "Inventory of IT assets and their relationships, used for change, incident and life-cycle management.", "Before retiring an app, the team checks which systems depend on it in the asset database."),
 N("CAB", "Change Advisory Board", "ops", "Group that reviews, approves and schedules significant changes.", "A production database upgrade is approved with a rollback plan and a maintenance window."),
 N("CLI", "Command-Line Interface", "app", "Text-based way to run commands, script tasks and manage cloud resources.", "An engineer lists all instances in a region with one command in a terminal."),
 N("WORM", "Write Once, Read Many", "hw", "Storage that prevents data from being changed or deleted until retention ends.", "Backups are locked so even an administrator can't delete them for 35 days."),
 N("JIT", "Just-in-Time (access)", "idm", "Granting elevated rights only for a limited time after approval.", "An admin requests production rights for two hours during a maintenance window."),
 N("SSRF", "Server-Side Request Forgery", "app", "Flaw that tricks a server into making requests to internal resources, such as instance metadata.", "A URL-fetch feature is abused to read the cloud metadata service and steal temporary credentials."),
 N("QoS", "Quality of Service", "net", "Techniques that prioritise some traffic, such as voice, over less urgent traffic.", "Video calls are marked and prioritised so they stay clear during large file transfers."),
 N("SR-IOV", "Single Root I/O Virtualization", "hw", "Lets one physical network card present several virtual functions directly to VMs for near-native speed.", "A latency-sensitive VM gets its own virtual function on the physical card."),
 N("ELK", "Elasticsearch, Logstash, Kibana", "ops", "Open-source stack for collecting, searching and visualising logs.", "Logs from all instances are shipped, indexed and searched from one dashboard."),
 N("P2V", "Physical to Virtual", "cloud", "Migration that converts a physical server into a virtual machine.", "An old physical file server is converted into a VM before moving to the cloud."),
 N("V2V", "Virtual to Virtual", "cloud", "Migration of a VM from one hypervisor or platform to another.", "VMs are converted from the on-premises hypervisor format to the cloud provider's format."),
 N("TCO", "Total Cost of Ownership", "grc", "All costs of a system over its life, including purchase, operation, staff and retirement.", "The team compares five-year costs of staying on-premises with moving to cloud."),
 N("OpEx", "Operational Expenditure", "grc", "Ongoing spending on services and operations, such as pay-as-you-go cloud bills.", "Cloud usage is paid monthly from the operating budget instead of buying servers.", id="OPEX"),
 N("CapEx", "Capital Expenditure", "grc", "Up-front spending on assets such as servers and data centres.", "Buying a new storage array is a large one-time purchase depreciated over years.", id="CAPEX"),
 N("HCI", "Hyperconverged Infrastructure", "hw", "Compute, storage and networking combined in software on standard servers, managed as one system.", "A private cloud is built from identical nodes that each add compute and storage."),
 N("RUM", "Real User Monitoring", "ops", "Measures performance and errors as experienced by actual users in their browsers or apps.", "Data shows users in one country see slow page loads that synthetic checks missed."),
 N("IPsec", "Internet Protocol Security", "crypto", "Suite of protocols that authenticates and encrypts IP packets, used for site-to-site VPNs.", "An encrypted tunnel links the office network to the cloud network over the internet."),
 N("MACsec", "Media Access Control Security", "crypto", "Layer 2 encryption between directly connected devices, often used on dedicated links.", "Traffic on a private circuit to the provider is encrypted hop by hop."),
 N("FinOps", "Financial Operations (cloud financial management)", "grc", "Practice that brings finance, engineering and business together to manage cloud spending.", "Teams get weekly cost reports by tag and agree on savings targets."),
 N("SRE", "Site Reliability Engineering", "ops", "Discipline that applies software engineering to operations, using service objectives and error budgets.", "Releases pause when the error budget for the month is used up."),
 N("ENI", "Elastic Network Interface", "net", "Virtual network card that can be attached to and moved between cloud instances.", "A second virtual interface in a management subnet is attached to a firewall appliance."),
]

i = h.index('const ACRONYMS = ['); j = h.index('];\n', i)
A = json.loads(h[i + 17:j + 1])
new_ids = {n['id'] for n in NEW}
A = [a for a in A if a['id'] not in new_ids or 'cl' not in a['sets'] or len(a['sets']) > 1]
byid = {a['id']: a for a in A}
for t in TAG:
    a = byid[t]
    if 'cl' not in a['sets']: a['sets'].append('cl')
    a['exp']['cl'] = next(iter(v for k, v in a['exp'].items() if k != 'cl'))
for n in NEW:
    assert n['id'] not in byid or byid[n['id']]['sets'] == ['cl'], ('id clash', n['id'])
    assert n['acr'].lower() not in n['desc'].lower(), ('desc contains acronym', n['acr'])
    if n['id'] in byid: A[A.index(byid[n['id']])] = n
    else: A.append(n)
A.sort(key=lambda a: a['acr'].lower())
h = h[:i + 17] + json.dumps(A, ensure_ascii=False) + h[j + 1:]

cl = sum('cl' in a['sets'] for a in A)
def rep(a, b, cnt=1):
    global h
    if b in h and a not in h: return
    assert h.count(a) == cnt, (a[:60], h.count(a)); h = h.replace(a, b)
rep("lx: 'Linux+ XK0-006', both: 'All lists' };", "lx: 'Linux+ XK0-006', cl: 'Cloud+ CV0-004', both: 'All lists' };")
h = re.sub(r'<option value="cl">Cloud\+ CV0-004 \(\d+\)</option>', '', h)
h = re.sub(r'(<option value="lx">Linux\+ XK0-006 \(\d+\)</option>)<option value="both">All lists \(\d+\)</option>',
           lambda m: m.group(1) + f'<option value="cl">Cloud+ CV0-004 ({cl})</option><option value="both">All lists ({len(A)})</option>', h)
h = re.sub(r'(SecAI\+ CY0-001 \(\d+\)) and (Linux\+ XK0-006 \(\d+\))( and Cloud\+ CV0-004 \(\d+\))? study lists', lambda m: f'{m.group(1)}, {m.group(2)} and Cloud+ CV0-004 ({cl}) study lists', h)
h = re.sub(r'(SecAI\+ CY0-001 \(\d+\)), (Linux\+ XK0-006 \(\d+\)) and Cloud\+ CV0-004 \(\d+\) study lists', lambda m: f'{m.group(1)}, {m.group(2)} and Cloud+ CV0-004 ({cl}) study lists', h)
rep("activeTrack === 'linux_plus' ? 'lx' : 'both'; }", "activeTrack === 'linux_plus' ? 'lx' : activeTrack === 'cloud_plus' ? 'cl' : 'both'; }")
rep("a.exp.cysa || a.exp.sec || a.exp.ai || a.exp.lx; }", "a.exp.cysa || a.exp.sec || a.exp.ai || a.exp.lx || a.exp.cl; }")
rep("(a.exp.cysa || a.exp.sec || a.exp.ai || a.exp.lx)) || '');", "(a.exp.cysa || a.exp.sec || a.exp.ai || a.exp.lx || a.exp.cl)) || '');")
rep("if(ck !== 'cysa' && ck !== 'security_plus' && ck !== 'secai' && ck !== 'linux_plus') return;", "if(ck !== 'cysa' && ck !== 'security_plus' && ck !== 'secai' && ck !== 'linux_plus' && ck !== 'cloud_plus') return;")
rep("ck === 'linux_plus' ? 'lx' : 'sec', pool", "ck === 'linux_plus' ? 'lx' : ck === 'cloud_plus' ? 'cl' : 'sec', pool")
rep("cloud_plus: [['Learn', ['notes', 'flashcards']],", "cloud_plus: [['Learn', ['notes', 'flashcards', 'acronyms']],")
rep("const ACR_EXPAND_SKIP = new Set(['PV', ", "const ACR_EXPAND_SKIP = new Set(['AZ', 'JIT', 'CAB', 'RUM', 'PV', ")
open(BASE, 'w', encoding='utf-8').write(h)
print('ACRONYMS:', len(A), 'Cloud+ set:', cl, 'new:', len(NEW), 'tagged:', len(TAG))
