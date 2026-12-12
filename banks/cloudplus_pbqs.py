"""Cloud+ (CV0-004) performance-based questions, original and vendor-neutral. Injected into PBQ_BANK by tools/inject_cloudplus.py."""

DL = {'1': ('architecture', '1.0 Cloud Architecture'), '2': ('deployment', '2.0 Deployment'), '3': ('operations', '3.0 Operations'),
      '4': ('security', '4.0 Security'), '5': ('devops', '5.0 DevOps Fundamentals'), '6': ('troubleshooting', '6.0 Troubleshooting')}

def base(t, obj, prompt, sim=True):
    d = DL[obj[0]]
    return {"type": t, "cert": "cloud_plus", "domain": d[0], "domainLabel": d[1], "sim": sim, "obj": obj, "prompt": prompt}
def row(fixed, ans, opts): return {"cells": [{"fixed": fixed}, {"opts": opts, "ans": ans}]}

P = []

# 1.1 config: service model per workload
SM = ["IaaS", "PaaS", "SaaS", "FaaS", "DBaaS"]
p = base("config", "1.1", "Choose the BEST service model for each workload.")
p.update({"columns": ["Workload", "Service model"], "rows": [
    row("Legacy app that needs a custom kernel module and a monitoring agent", "IaaS", SM),
    row("Team deploys its own web API code but won't patch servers", "PaaS", SM),
    row("HR needs a ready-made payroll application next month", "SaaS", SM),
    row("Resize each image for a few seconds when it's uploaded", "FaaS", SM),
    row("Relational database with provider-run patching, backups and failover", "DBaaS", SM)],
  "explanation": "OS control needs IaaS; own code without servers is PaaS; finished software is SaaS; short event-driven code is FaaS; a managed database is DBaaS."})
P.append(p)

# 1.3 config: route tables for a three-tier VPC
RT = ["0.0.0.0/0 -> internet gateway", "0.0.0.0/0 -> NAT gateway", "Local VPC route only", "0.0.0.0/0 -> transit gateway"]
p = base("config", "1.3", "Set the default route for each subnet in a three-tier VPC. The load balancer is public, app servers need outbound updates only, and the database must have no internet path.")
p.update({"columns": ["Subnet", "Default route"], "rows": [
    row("public-a (load balancer)", "0.0.0.0/0 -> internet gateway", RT),
    row("app-a (application servers)", "0.0.0.0/0 -> NAT gateway", RT),
    row("db-a (database)", "Local VPC route only", RT)],
  "explanation": "Only the public subnet routes to the internet gateway. Private app servers use NAT for outbound-only access. The database keeps only the local route, so it has no internet path either way."})
P.append(p)

# 1.4 match: storage type
p = base("match", "1.4", "Match each requirement to the storage type.", sim=False)
p.update({"pairs": [
    {"left": "Database volume needing low-latency random I/O", "right": "Block storage"},
    {"left": "Shared folder mounted by 20 Linux servers", "right": "File storage (NFS)"},
    {"left": "Millions of photos served over HTTPS", "right": "Object storage"},
    {"left": "Audit records kept 7 years, rarely read", "right": "Archive tier"},
    {"left": "Scratch space that can be lost on stop", "right": "Ephemeral instance storage"}],
  "explanation": "Block for databases, file shares for many clients, object for web-scale media, archive for rare long-term retention, ephemeral for temporary data."})
P.append(p)

# 1.8 config: pricing model
PR = ["On-demand", "Reserved / committed", "Spot / preemptible", "Dedicated host"]
p = base("config", "1.8", "Choose the MOST cost-effective pricing model for each workload.")
p.update({"columns": ["Workload", "Pricing model"], "rows": [
    row("Production database running steadily 24/7 for three years", "Reserved / committed", PR),
    row("Nightly rendering jobs that checkpoint and can restart", "Spot / preemptible", PR),
    row("Two-week proof-of-concept with unknown usage", "On-demand", PR),
    row("Software licensed per physical core that must run on isolated hardware", "Dedicated host", PR)],
  "explanation": "Commit for steady baselines, spot for interruptible work, on-demand for short or unpredictable use, dedicated hosts for per-core licensing and physical isolation."})
P.append(p)

# 2.2 config: deployment strategy
DS = ["Blue-green", "Canary", "Rolling", "In-place (all at once)"]
p = base("config", "2.2", "Choose the deployment strategy that fits each requirement.")
p.update({"columns": ["Requirement", "Strategy"], "rows": [
    row("Switch back to the old version within seconds; double capacity is affordable", "Blue-green", DS),
    row("Expose 5% of real users first and watch error rates", "Canary", DS),
    row("No budget for extra instances, but avoid a full outage", "Rolling", DS),
    row("Internal tool with a scheduled downtime window and one server", "In-place (all at once)", DS)],
  "explanation": "Blue-green gives instant switch-back; canary limits exposure; rolling needs little spare capacity; in-place is acceptable when downtime is planned and scope is tiny."})
P.append(p)

# 2.3 config: migration strategy
MS = ["Rehost", "Replatform", "Refactor", "Repurchase", "Retain", "Retire"]
p = base("config", "2.3", "Assign a migration strategy to each application in the portfolio.")
p.update({"columns": ["Application", "Strategy"], "rows": [
    row("File server VMs that must move before the lease ends in 6 weeks", "Rehost", MS),
    row("Order app moving as-is, but its database becomes a managed service", "Replatform", MS),
    row("Monolith to be rebuilt as microservices for scaling", "Refactor", MS),
    row("On-premises email replaced by a hosted email service", "Repurchase", MS),
    row("Factory control system with strict latency needs, staying on site", "Retain", MS),
    row("Old intranet with no users for a year", "Retire", MS)],
  "explanation": "Fast as-is moves are rehost; small optimisations are replatform; rebuilding is refactor; SaaS replacement is repurchase; keeping on-premises is retain; switching off is retire."})
P.append(p)

# 2.4 order: IaC change workflow
p = base("order", "2.4", "Put the steps for changing a security group through infrastructure as code in order.")
p.update({"steps": ["Create a branch and edit the IaC file", "Open a pull request", "Pipeline runs the plan and attaches the output",
                    "Reviewer checks the plan and approves", "Merge to main", "Pipeline applies the change", "Verify the rule and watch for drift"],
  "explanation": "Change in a branch, review the plan in a pull request, merge, let the pipeline apply, then verify. Manual console edits would cause drift."})
P.append(p)

# 3.1 evidence: tracing
p = base("evidence", "3.1", "Checkout is slow. Review the trace and select the TWO lines that best explain where the delay is and why.")
p.update({"mode": "lines", "exhibit": {"title": "Trace 7c1e and related log", "lines": [
    "api-gateway        POST /checkout     14 ms",
    "cart-service       GET /cart/8812      31 ms",
    "payment-service    POST /charge      2,870 ms",
    "email-service      queue publish       6 ms (async)",
    "payment-service log: WARN connection pool exhausted (max=10, waiting=46)",
    "cart-service log: INFO cache hit ratio 94%"]},
  "correct": [2, 4],
  "explanation": "Almost all the time is in payment-service, and its log shows the connection pool is exhausted with requests waiting. The other services are fast."})
P.append(p)

# 3.2 config: scaling approach
SC = ["Scheduled scaling", "Dynamic scaling on queue depth", "Dynamic scaling on request count", "Vertical scaling"]
p = base("config", "3.2", "Choose the scaling approach for each situation.")
p.update({"columns": ["Situation", "Approach"], "rows": [
    row("Traffic triples every weekday at 09:00 and instances take 8 minutes to warm up", "Scheduled scaling", SC),
    row("Workers process jobs from a queue whose size varies through the day", "Dynamic scaling on queue depth", SC),
    row("Stateless web tier with unpredictable spikes", "Dynamic scaling on request count", SC),
    row("Single relational database server running out of memory", "Vertical scaling", SC)],
  "explanation": "Known peaks get schedules; workers scale on backlog; web tiers scale on load per instance; a single stateful database scales up."})
P.append(p)

# 3.3 config: DR strategy from RPO/RTO
DR = ["Backup and restore", "Pilot light", "Warm standby", "Active-active"]
p = base("config", "3.3", "Choose the lowest-cost DR strategy that meets each system's objectives.")
p.update({"columns": ["System (RPO / RTO)", "DR strategy"], "rows": [
    row("Internal wiki (24 h / 48 h)", "Backup and restore", DR),
    row("HR system (1 h / 4 h); core data must already be replicated", "Pilot light", DR),
    row("Order management (5 min / 20 min)", "Warm standby", DR),
    row("Card payments (near zero / near zero)", "Active-active", DR)],
  "explanation": "The tighter the objectives, the more of the system must already be running at the DR site, and the higher the cost."})
P.append(p)

# 4.3 evidence: IAM policy review
p = base("evidence", "4.3", "Review this access summary for a payments account. Select the THREE entries that break least-privilege or best practice.")
p.update({"mode": "lines", "exhibit": {"title": "Identity review", "lines": [
    "role app-payments: read secrets/payments/*, write queue orders",
    "user ci-deploy: AdministratorAccess, access key age 640 days",
    "group auditors: read-only on logs and billing",
    "root account: MFA disabled, access key present",
    "role break-glass: admin, alert on every sign-in, sealed credentials",
    "user jlee (left company 3 months ago): console access active"]},
  "correct": [1, 3, 5],
  "explanation": "The CI user has full admin and a very old long-lived key; root has no MFA and an access key; a leaver still has access. The app role is scoped, auditors are read-only and the break-glass role is controlled."})
P.append(p)

# 4.5 config: control per threat
CT = ["WAF", "DDoS protection", "CSPM", "CASB with DLP", "Network ACL", "KMS customer-managed key"]
p = base("config", "4.5", "Choose the control that addresses each risk MOST directly.")
p.update({"columns": ["Risk", "Control"], "rows": [
    row("SQL injection attempts on a public form", "WAF", CT),
    row("Volumetric flood from thousands of sources", "DDoS protection", CT),
    row("Public buckets appearing across 60 accounts", "CSPM", CT),
    row("Staff uploading confidential files to an unapproved SaaS", "CASB with DLP", CT),
    row("Block a known bad IP range at the subnet boundary", "Network ACL", CT),
    row("Company must be able to revoke the key that encrypts its data", "KMS customer-managed key", CT)],
  "explanation": "Each control targets one kind of risk; layering them gives defence in depth."})
P.append(p)

# 4.6 order: incident response for leaked key
p = base("order", "4.6", "An access key for a CI user was used from an unknown IP to launch GPU instances. Put the response steps in order.")
p.update({"steps": ["Disable the compromised access key", "Terminate the unauthorised instances", "Search audit logs for everything the key did, in all regions",
                    "Block unused regions with an organisation policy", "Issue a new short-lived credential for the pipeline", "Document the incident and add detection rules"],
  "explanation": "Contain first (disable the key, stop the abuse), then scope through audit logs, harden, restore the pipeline safely, and capture lessons learned."})
P.append(p)

# 5.2 order: CI/CD stages
p = base("order", "5.2", "Put the stages of this CI/CD pipeline in order.")
p.update({"steps": ["Commit triggers the pipeline", "Build the artifact", "Run unit tests and static analysis", "Scan dependencies and the container image",
                    "Push the signed image to the private registry", "Deploy to staging and run integration tests", "Manual approval, then deploy to production"],
  "explanation": "Build once, test and scan early, publish a signed artifact, prove it in staging, then promote the same artifact to production."})
P.append(p)

# 5.4 match: DevOps tools
p = base("match", "5.4", "Match each need to the tool category or example.", sim=False)
p.update({"pairs": [
    {"left": "Provision networks and VMs declaratively with state", "right": "Terraform / OpenTofu"},
    {"left": "Configure packages on existing servers over SSH", "right": "Ansible"},
    {"left": "Package a Kubernetes app with versioned values", "right": "Helm"},
    {"left": "Collect and query time-series metrics", "right": "Prometheus"},
    {"left": "Build dashboards from metrics", "right": "Grafana"}],
  "explanation": "Provisioning, configuration management, Kubernetes packaging, metrics collection and dashboards are separate jobs with separate tools."})
P.append(p)

# 6.1 config: deployment errors
DE = ["Service quota reached", "Missing IAM permission", "Image not in this region", "Insufficient capacity in the zone", "Missing environment variable"]
p = base("config", "6.1", "Identify the cause of each deployment error.")
p.update({"columns": ["Error", "Cause"], "rows": [
    row("'vCPU limit exceeded' when launching 12 instances", "Service quota reached", DE),
    row("'AccessDenied: not authorized to perform CreateQueue'", "Missing IAM permission", DE),
    row("'The image id does not exist' only in eu-west", "Image not in this region", DE),
    row("'Insufficient capacity' for gpu.large in zone b", "Insufficient capacity in the zone", DE),
    row("Container exits at start with 'DB_URL is not set'", "Missing environment variable", DE)],
  "explanation": "The error text usually names the cause: limits, authorisation, region-specific images, temporary capacity or missing configuration."})
P.append(p)

# 6.2 evidence: connectivity
p = base("evidence", "6.2", "An app server can't reach the database on port 5432, and the flow log shows a REJECT. Select the TWO configuration lines that explain it.")
p.update({"mode": "lines", "exhibit": {"title": "Diagnostics", "lines": [
    "$ dig +short db.internal  ->  10.20.21.15",
    "$ nc -zv 10.20.21.15 5432  ->  timed out",
    "flow log: 10.20.11.8 -> 10.20.21.15:5432 REJECT",
    "sg-db inbound: tcp 5432 from sg-app",
    "app instance security groups: sg-app-v2",
    "route table app-a: 10.20.0.0/16 local"]},
  "correct": [3, 4],
  "explanation": "The database only allows sg-app, but the app server now uses sg-app-v2, so the flow is rejected. DNS resolves, and the local route exists."})
P.append(p)

# 6.3 config: security issue causes
SI = ["Explicit deny in another policy", "Certificate expired", "KMS key disabled", "Clock skew", "Bucket policy allows public read"]
p = base("config", "6.3", "Identify the MOST likely cause of each security symptom.")
p.update({"columns": ["Symptom", "Cause"], "rows": [
    row("Role has an allow, but the request is still denied", "Explicit deny in another policy", SI),
    row("Browsers warn about a site that worked yesterday", "Certificate expired", SI),
    row("App can't read encrypted snapshots after a key setting changed", "KMS key disabled", SI),
    row("SSO fails with 'assertion not yet valid'", "Clock skew", SI),
    row("Access logs show anonymous downloads of customer files", "Bucket policy allows public read", SI)],
  "explanation": "Deny beats allow; expiry causes sudden warnings; disabled keys block decryption; skewed clocks break SAML; public policies allow anonymous reads."})
P.append(p)

# ---- added for practice exams 4-5 ----
# 3.1 config: observability signal
OB = ["Distributed trace", "Metrics with a baseline alert", "Centralised logs", "Synthetic monitoring", "Real user monitoring"]
p = base("config", "3.1", "Choose the observability approach that answers each question MOST directly.")
p.update({"columns": ["Question", "Approach"], "rows": [
    row("Which of eight microservices makes checkout slow?", "Distributed trace", OB),
    row("Is API latency unusual for this time of day?", "Metrics with a baseline alert", OB),
    row("What error did a since-terminated instance write at 03:12?", "Centralised logs", OB),
    row("Does the login flow work from three continents every five minutes?", "Synthetic monitoring", OB),
    row("How fast do pages load for real users in one country?", "Real user monitoring", OB)],
  "explanation": "Traces follow requests, baselined metrics show anomalies, central logs outlive instances, synthetic checks test flows on schedule and RUM measures real users."})
P.append(p)

# 5.2 config: pipeline controls
PC = ["SAST in the build stage", "Dependency (SCA) scan gate", "Secrets manager at run time", "Signed artifact verified at deploy", "Manual approval before production"]
p = base("config", "5.2", "Choose the pipeline control that addresses each requirement.")
p.update({"columns": ["Requirement", "Control"], "rows": [
    row("Find injection flaws in source code before it runs", "SAST in the build stage", PC),
    row("Stop builds that include a library with a critical CVE", "Dependency (SCA) scan gate", PC),
    row("Keep database passwords out of pipeline YAML", "Secrets manager at run time", PC),
    row("Prove production runs the exact image the pipeline built", "Signed artifact verified at deploy", PC),
    row("Continuous delivery with a human decision for production", "Manual approval before production", PC)],
  "explanation": "Each pipeline control targets a different risk: code flaws, vulnerable dependencies, secret exposure, artifact integrity and release approval."})
P.append(p)

# 4.6 evidence: cloud audit log
p = base("evidence", "4.6", "Review the audit log for user ci-bot. Select the THREE entries that indicate compromise.")
p.update({"mode": "lines", "exhibit": {"title": "Cloud audit log (UTC)", "lines": [
    "01:58 ci-bot PutObject artifacts/build-512.zip from 10.20.1.15 (CI runner)",
    "03:02 ci-bot CreateAccessKey for ci-bot from 198.51.100.77",
    "03:05 ci-bot RunInstances x30 gpu.xlarge region=ap-south (unused region)",
    "03:07 ci-bot StopLogging trail=org-trail",
    "09:00 ci-bot PutObject artifacts/build-513.zip from 10.20.1.15 (CI runner)",
    "09:01 ci-bot GetObject config/app.yaml from 10.20.1.15"]},
  "correct": [1, 2, 3],
  "explanation": "A new key from an unknown external IP, GPU launches in an unused region and an attempt to stop logging point to stolen credentials. The runner's normal artifact activity is expected."})
P.append(p)
