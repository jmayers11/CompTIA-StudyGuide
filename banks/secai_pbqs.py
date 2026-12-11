"""SecAI+ (CY0-001) performance-based questions, original. Injected into PBQ_BANK by tools/inject_secai.py.
Formats follow the existing engine: evidence (select lines), order, match, config (dropdown table).
Attack topics are recognise-and-respond only."""

DL = {'1': ('concepts', '1.0 Basic AI Concepts Related to Cybersecurity'), '2': ('securing', '2.0 Securing AI Systems'),
      '3': ('assisted', '3.0 AI-assisted Security'), '4': ('grc', '4.0 AI Governance, Risk, and Compliance')}

def base(t, obj, prompt, sim=True):
    d = DL[obj[0]]
    return {"type": t, "cert": "secai", "domain": d[0], "domainLabel": d[1], "sim": sim, "obj": obj, "prompt": prompt}

P = []

# 1.1 match
p = base("match", "1.1", "Match each security need to the AI technique that fits it BEST.", sim=False)
p.update({"pairs": [
    {"left": "Banks share a fraud model without pooling customer records", "right": "Federated learning"},
    {"left": "Run a classifier on branch firewalls with little memory", "right": "Quantization"},
    {"left": "Group unlabelled network flows to find odd clusters", "right": "Unsupervised learning"},
    {"left": "Adapt a general model to write in the SOC's report format", "right": "Fine-tuning"},
    {"left": "Train a phishing detector from labelled emails", "right": "Supervised learning"}],
  "explanation": "Data that can't move = federated; small memory = quantization; no labels = unsupervised; adapt a pretrained model = fine-tuning; labelled examples = supervised."})
P.append(p)

# 1.3 order
p = base("order", "1.3", "Put these stages of an AI system's life cycle in the correct order.")
p.update({"steps": ["Define the business use case and risk appetite", "Collect data from verified sources", "Prepare, label and protect the data", "Develop or select the model",
                    "Evaluate and validate against thresholds", "Deploy with access, gateway and logging controls", "Monitor for drift, abuse and cost", "Review feedback before retraining"],
  "explanation": "Use case first, then data collection and preparation, model work, evaluation and validation, deployment, monitoring, and finally validated feedback feeding the next iteration."})
P.append(p)

# 1.2 evidence
p = base("evidence", "1.2", "A RAG assistant gave a contractor salary details. Review the retrieval log and select the TWO lines that show the root cause.")
p.update({"mode": "lines", "exhibit": {"title": "rag-retriever.log", "lines": [
    "10:02:11 query user=c.ortiz (contractor) text=\"What is the pay band for my role?\"",
    "10:02:11 embed ok dims=1024 latency=38ms",
    "10:02:12 retrieve top_k=5 acl_filter=DISABLED index=hr-all",
    "10:02:12 hit doc=HR/exec-comp-2026.xlsx score=0.82 doc_acl=HR-Leadership",
    "10:02:12 hit doc=HR/handbook-pay-bands.pdf score=0.79 doc_acl=All-Staff",
    "10:02:13 prompt tokens=2140 template=hr-assistant-v3",
    "10:02:15 response tokens=310 guardrail=pass"]},
  "correct": [2, 3],
  "explanation": "Retrieval ran with the ACL filter disabled (line 3), so a document restricted to HR leadership was returned to a contractor (line 4). The handbook hit is allowed for all staff. Fix: enforce document permissions at retrieval time."})
P.append(p)

# 2.1 match
p = base("match", "2.1", "Match each need to the threat-modeling resource that fits it BEST.", sim=False)
p.update({"pairs": [
    {"left": "ATT&CK-style tactics and case studies for attacks on AI", "right": "MITRE ATLAS"},
    {"left": "Top risks for an LLM chatbot application", "right": "OWASP Top 10 for LLM Applications"},
    {"left": "Top risks for a classic ML classifier", "right": "OWASP ML Security Top 10"},
    {"left": "A broad research catalogue to check a risk register for gaps", "right": "MIT AI Risk Repository"},
    {"left": "How AI-related vulnerabilities are recorded as CVEs", "right": "CVE AI Working Group"}],
  "explanation": "ATLAS = adversary techniques; OWASP lists = common app or ML risks; MIT repository = breadth; CVE AI Working Group = vulnerability records."})
P.append(p)

# 2.2 config
G = ["Token limit", "Rate limit", "Modality limit", "Prompt firewall", "Output guardrail", "Endpoint access control"]
def row(fixed, ans, opts=G): return {"cells": [{"fixed": fixed}, {"opts": opts, "ans": ans}]}
p = base("config", "2.2", "For each problem with a public AI assistant, choose the control that addresses it MOST directly.")
p.update({"columns": ["Problem", "Control"], "rows": [
    row("20,000-token prompts are driving up inference cost", "Token limit"),
    row("One API key sends 60,000 requests overnight", "Rate limit"),
    row("Users upload images carrying hidden text to a text-only bot", "Modality limit"),
    row("Prompts containing API keys are sent to the external model", "Prompt firewall"),
    row("Responses sometimes include customer card numbers", "Output guardrail"),
    row("Devices on guest Wi-Fi can reach the internal model API", "Endpoint access control")],
  "explanation": "Size = token limit; frequency = rate limit; input type = modality limit; secrets in prompts = prompt firewall; sensitive data in responses = output guardrail; who can connect = endpoint access control."})
P.append(p)

# 2.3 config
L = ["Read only", "Read and write (scoped)", "No access", "Requires human confirmation"]
p = base("config", "2.3", "Set permissions for a phishing-triage AI agent. Its job: read reported emails, look up URL reputation, open tickets and quarantine one reported message after analyst approval.")
p.update({"columns": ["Resource or action", "Permission"], "rows": [
    row("Reported-phishing mailbox", "Read only", L),
    row("Threat intelligence lookup API", "Read only", L),
    row("Ticketing system (create and comment)", "Read and write (scoped)", L),
    row("Purge a message from all mailboxes", "Requires human confirmation", L),
    row("Domain admin group membership", "No access", L),
    row("HR personnel records", "No access", L)],
  "explanation": "Least privilege: read what it analyses, scoped write only where it records work, human confirmation for the high-impact purge, and no access to admin rights or unrelated sensitive data."})
P.append(p)

# 2.4 config
D = ["TLS / mutual TLS", "Encryption at rest", "Trusted execution environment", "Redaction", "Consistent masking", "Minimization"]
p = base("config", "2.4", "Choose the data security control that fits each requirement BEST.")
p.update({"columns": ["Requirement", "Control"], "rows": [
    row("Protect prompts travelling to the hosted model API", "TLS / mutual TLS", D),
    row("Protect 90 days of stored prompt and response logs", "Encryption at rest", D),
    row("Protect patient data while the model processes it on a shared host", "Trusted execution environment", D),
    row("Remove card numbers from tickets before external summarising", "Redaction", D),
    row("Hide customer names in a test set but keep records linked", "Consistent masking", D),
    row("Train on 5 needed fields instead of the full 60-field record", "Minimization", D)],
  "explanation": "Transit = TLS; rest = storage encryption; in use = TEE; remove values = redaction; linked substitutes = masking; use less = minimization."})
P.append(p)

# 2.5 evidence
p = base("evidence", "2.5", "AI spending tripled last weekend. Review the usage log and select the THREE lines that point to the cause.")
p.update({"mode": "lines", "exhibit": {"title": "ai-gateway usage (Sat-Sun)", "lines": [
    "Sat 09:14 key=svc-helpdesk requests=410 tokens=0.9M src=10.20.0.0/16",
    "Sat 02:03 key=dev-alpha requests=88,200 tokens=61M src=198.51.100.0/24 (new ASN)",
    "Sat 11:40 key=svc-summariser requests=1,120 tokens=2.1M src=10.30.0.0/16",
    "Sun 03:15 key=dev-alpha requests=91,700 tokens=64M src=198.51.100.0/24 (new ASN)",
    "Sun 10:02 key=svc-helpdesk requests=390 tokens=0.8M src=10.20.0.0/16",
    "Fri 17:55 repo-scan: secret 'dev-alpha' found in public repository commit 7f3c1e"]},
  "correct": [1, 3, 5],
  "explanation": "The dev-alpha key ran huge off-hours volumes from a new external network both nights, and a scan shows that key was committed to a public repo. Revoke and rotate it, add budget caps and secret scanning."})
P.append(p)

# 2.6 match
p = base("match", "2.6", "Match each piece of evidence to the attack it MOST likely indicates.", sim=False)
p.update({"pairs": [
    {"left": "Bot forwards a thread after reading an email with hidden text", "right": "Indirect prompt injection"},
    {"left": "Model misclassifies only when a rare trigger pattern appears", "right": "Backdoor"},
    {"left": "One client sends 400,000 systematic queries and stores outputs", "right": "Model extraction"},
    {"left": "Spam model fails on one campaign after mass false reports", "right": "Data poisoning"},
    {"left": "Model log says high risk; dashboard shows low risk", "right": "Output integrity attack"}],
  "explanation": "Instructions in content = indirect injection; trigger-specific behaviour = backdoor; systematic high volume = extraction; manipulated training feedback = poisoning; changed results downstream = output integrity."})
P.append(p)

# 2.6 config (compensating controls)
C = ["Restrict agent tools and require confirmation", "Roll back to last known-good model", "Rate limits and reduced output detail", "Sign outputs and verify downstream", "Verify model source and signatures"]
p = base("config", "2.6", "For each confirmed attack, choose the compensating control that limits it MOST directly.")
p.update({"columns": ["Attack", "Compensating control"], "rows": [
    row("Injected email made the agent forward mail externally", "Restrict agent tools and require confirmation", C),
    row("Last night's retrain used poisoned feedback", "Roll back to last known-good model", C),
    row("A client is copying the classifier through its API", "Rate limits and reduced output detail", C),
    row("Middleware rewrote fraud scores before display", "Sign outputs and verify downstream", C),
    row("A downloaded base model hides a backdoor", "Verify model source and signatures", C)],
  "explanation": "Remove the harmful capability; contain poisoning by rollback; limit volume and detail against extraction; integrity-protect outputs; trust only verified model sources."})
P.append(p)

# 3.1 match
p = base("match", "3.1", "Match each security task to the AI tool placement that fits it BEST.", sim=False)
p.update({"pairs": [
    {"left": "Secure-coding feedback while typing", "right": "IDE plug-in"},
    {"left": "Assistant that queries the SIEM and ticketing system", "right": "MCP server"},
    {"left": "Explaining an unfamiliar command before running it", "right": "CLI assistant"},
    {"left": "Summarising a suspicious web page an analyst is viewing", "right": "Browser plug-in"}],
  "explanation": "Put the AI where the work happens, and scope what each integration can see and do."})
P.append(p)

# 3.3 order
p = base("order", "3.3", "A pipeline retrains a detection model weekly. Put the release steps in the BEST order.")
p.update({"steps": ["Verify hashes of the training data and base model", "Train the candidate model", "Run model tests against accuracy, fairness and guardrail thresholds",
                    "Block release automatically if any gate fails", "Release to a small canary group", "Monitor canary metrics", "Roll out fully or roll back automatically"],
  "explanation": "Verify inputs, train, test against gates, stop on failure, release gradually, watch metrics, then complete or roll back."})
P.append(p)

# 3.2 config
T = ["Out-of-band call-back verification", "Phishing-resistant MFA", "Behaviour-based detection", "Impersonation monitoring and takedown", "Reduce public footprint"]
p = base("config", "3.2", "Choose the defence that counters each AI-enabled threat MOST effectively.")
p.update({"columns": ["Threat", "Defence"], "rows": [
    row("Deepfake video call from 'the CFO' requesting a transfer", "Out-of-band call-back verification", T),
    row("Fluent, personalised credential-phishing emails at scale", "Phishing-resistant MFA", T),
    row("Malware that changes its code on every infection", "Behaviour-based detection", T),
    row("Fake executive profiles with AI-generated photos", "Impersonation monitoring and takedown", T),
    row("Attackers correlating staff pages and job ads to plan targeting", "Reduce public footprint", T)],
  "explanation": "Verify through a separate channel, remove the value of stolen passwords, detect what code does, monitor and remove impersonation, and publish less."})
P.append(p)

# 4.1 match
p = base("match", "4.1", "Match each responsibility to the AI role that owns it.", sim=False)
p.update({"pairs": [
    {"left": "Deploys, monitors and retrains models through pipelines", "right": "MLOps engineer"},
    {"left": "Independently checks AI use against policy and law", "right": "AI auditor"},
    {"left": "Designs guardrails, access and monitoring for AI systems", "right": "AI security architect"},
    {"left": "Assesses and tracks AI risks in the register", "right": "AI risk analyst"},
    {"left": "Builds and maintains the data pipelines feeding training", "right": "Data engineer"}],
  "explanation": "Keep building, securing, assessing and assuring as distinct responsibilities."})
P.append(p)

# 4.3 config
R = ["EU AI Act", "NIST AI RMF", "ISO/IEC 42001", "Data sovereignty", "Corporate AI policy"]
p = base("config", "4.3", "Match each compliance situation to the instrument or concept that governs it MOST directly.")
p.update({"columns": ["Situation", "Instrument or concept"], "rows": [
    row("An AI tool will screen job applicants for roles in the EU", "EU AI Act", R),
    row("A US firm wants a voluntary Govern-Map-Measure-Manage structure", "NIST AI RMF", R),
    row("A provider wants a certifiable AI management system", "ISO/IEC 42001", R),
    row("German customer data must be processed only in EU regions", "Data sovereignty", R),
    row("Staff need rules on which chat tools may receive confidential data", "Corporate AI policy", R)],
  "explanation": "EU recruitment AI is high-risk under the EU AI Act; NIST AI RMF is voluntary; ISO/IEC 42001 is certifiable; data location rules are sovereignty; tool and data rules are corporate policy."})
P.append(p)

# ---- batch 2 PBQs (2026-12-10) ----
# 1.1 config
TT = ["Supervised learning", "Unsupervised learning", "Reinforcement learning", "Federated learning", "Fine-tuning", "Quantization"]
p = base("config", "1.1", "Choose the training approach or technique that fits each security project BEST.")
p.update({"columns": ["Project", "Approach"], "rows": [
    row("Detect known fraud patterns from 2 years of labelled transactions", "Supervised learning", TT),
    row("Find unusual groups in unlabelled OT network traffic", "Unsupervised learning", TT),
    row("Tune automated response playbooks in a simulator with rewards", "Reinforcement learning", TT),
    row("Build a shared model across hospitals that can't share records", "Federated learning", TT),
    row("Adapt a general model to the SOC's ticket style", "Fine-tuning", TT),
    row("Fit a model onto edge sensors with little memory", "Quantization", TT)],
  "explanation": "Labels = supervised; no labels = unsupervised; rewards = reinforcement; data stays local = federated; adapt a pretrained model = fine-tuning; shrink a model = quantization."})
P.append(p)

# 2.2 evidence
p = base("evidence", "2.2", "Review the AI gateway log and select the THREE lines where a gateway control correctly stopped a problem.")
p.update({"mode": "lines", "exhibit": {"title": "ai-gateway.log", "lines": [
    "09:01:12 client=helpdesk-app prompt_tokens=420 status=200",
    "09:03:47 client=dev-test prompt_tokens=38,500 status=413 rule=max_input_tokens(8000)",
    "09:04:10 client=helpdesk-app upload=image/png status=415 rule=modality(text-only)",
    "09:05:33 client=helpdesk-app prompt_tokens=610 status=200",
    "09:06:02 client=unknown-host src=172.16.9.44 status=403 rule=endpoint_acl",
    "09:07:15 client=summariser prompt_tokens=1,200 status=200"]},
  "correct": [1, 2, 4],
  "explanation": "The 413 enforced the token limit, the 415 enforced the text-only modality limit, and the 403 blocked an unknown host at the endpoint ACL. The 200 lines are normal requests within limits."})
P.append(p)

# 2.5 config
MM = ["Prompt and response monitoring", "Rate monitoring", "Cost monitoring", "Bias and fairness audit", "Access audit", "Hallucination audit"]
p = base("config", "2.5", "Choose the monitoring or audit activity that would catch each problem FIRST.")
p.update({"columns": ["Problem", "Monitoring or audit"], "rows": [
    row("Users paste instructions telling the bot to reveal its rules", "Prompt and response monitoring", MM),
    row("One client suddenly sends 30 times its usual requests per hour", "Rate monitoring", MM),
    row("Monthly spend jumps although request counts are flat", "Cost monitoring", MM),
    row("Approval rates differ sharply between two applicant groups", "Bias and fairness audit", MM),
    row("A departed contractor's account still uses the HR assistant", "Access audit", MM),
    row("The assistant cites policies that don't exist", "Hallucination audit", MM)],
  "explanation": "Content problems show in prompt/response monitoring; volume in rate monitoring; spend without volume (longer prompts, bigger models) in cost monitoring; outcomes by group in fairness audits; who uses it in access audits; invented facts in hallucination audits."})
P.append(p)

# 3.3 config
AA = ["Automate fully", "Automate with human approval", "Keep manual"]
p = base("config", "3.3", "Decide how much each SOC task should be automated with AI.")
p.update({"columns": ["Task", "Automation level"], "rows": [
    row("Enrich alerts with threat intel and asset owner", "Automate fully", AA),
    row("Group duplicate phishing reports into one campaign ticket", "Automate fully", AA),
    row("Isolate a production database server from the network", "Automate with human approval", AA),
    row("Push an AI-drafted firewall rule change", "Automate with human approval", AA),
    row("Decide whether to notify regulators of a breach", "Keep manual", AA),
    row("Approve the incident's lessons-learned report", "Keep manual", AA)],
  "explanation": "Low-risk, reversible enrichment and grouping can be automated; high-impact actions need approval; legal, regulatory and accountability decisions stay with people."})
P.append(p)

# 4.2 match
p = base("match", "4.2", "Match each situation to the responsible AI principle it MOST directly concerns.", sim=False)
p.update({"pairs": [
    {"left": "Customers must be told why a loan was declined", "right": "Explainability"},
    {"left": "Users are told they're chatting with an AI system", "right": "Transparency"},
    {"left": "A named manager answers for the model's outcomes", "right": "Accountability"},
    {"left": "The voice assistant works for users with speech impairments", "right": "Inclusiveness"},
    {"left": "Noise is added so no individual's data can be inferred", "right": "Privacy and security"}],
  "explanation": "Explaining a decision = explainability; disclosing AI use = transparency; owners = accountability; serving diverse users = inclusiveness; protecting individuals' data = privacy and security."})
P.append(p)
