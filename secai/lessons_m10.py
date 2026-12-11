from sailib import *

SRC = ["CompTIA SecAI+ CY0-001 exam objectives (4.1, 4.2, 4.3)", "NIST AI 100-1, AI Risk Management Framework 1.0; EU AI Act (Regulation (EU) 2024/1689) overview", "OECD AI Principles; ISO/IEC 42001 and ISO/IEC 23894 (overviews)"]
M = "m10"

L1 = mk(M, 1, ["4.1"], "Governance structures and AI roles", SRC,
 head("Who decides, who builds, who checks", ["AI programmes fail when nobody owns the rules. Governance structures set policy, and clearly defined roles make sure models are built, run, secured and audited by the right people."],
      ("Expect: 'Which role is MOST responsible for...' questions.", ""),
      ["Describe an AI Center of Excellence and AI policies", "Match AI roles to responsibilities", "Keep build, operate and assure duties separate"],
      ("Classic: pipelines that deploy, monitor and retrain = MLOps engineer; independent checking = AI auditor.", "")) + [
  S("concept", "Conceptual explanation", "Structures", [
    UL("AI Center of Excellence (CoE): shared expertise, standards, reusable tooling and guidance.", "AI policies and procedures: what AI may be used for, with what data and approvals.",
       "Steering or risk committee: approves high-risk uses and accepts residual risk.", "Clear escalation paths for incidents and ethical concerns."),
    C("must", "Governance sets the rules; it doesn't build models itself.", "")], ""),
  S("technical", "Technical explanation", "Roles", [
    T(["Role", "Main responsibility"], ["Data scientist", "Explores data and builds models"], ["Data engineer", "Builds and maintains data pipelines and stores"], ["ML engineer", "Turns models into reliable software"],
      ["MLOps engineer", "Deploys, monitors and retrains models through pipelines"], ["Platform engineer", "Runs the infrastructure AI workloads use"], ["AI architect", "Designs overall AI solutions"],
      ["AI security architect", "Designs security controls for AI systems"], ["AI governance engineer", "Implements policy controls and evidence in tooling"], ["AI risk analyst", "Assesses and tracks AI risks"], ["AI auditor", "Independently checks compliance with policy and law"]),
    C("tip", "The people who build a model shouldn't be the only ones who approve it.", "")], ""),
  S("example", "Real-world example", "Launching a claims model", [
    DEMO(("Build", "Data engineers prepare data; data scientists train; ML engineers package."), ("Secure", "AI security architect defines access, guardrails and monitoring."),
         ("Approve", "Risk analyst assesses; steering committee approves the high-risk use."), ("Assure", "AI auditor reviews evidence six months after launch.")), C("compare", "Build, approve and assure are different hands.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Many teams are adopting AI separately with inconsistent standards. Which structure BEST brings shared expertise and standards?", ["An AI Center of Excellence", "A separate help desk for each AI tool", "A list of unsanctioned AI tools", "A quarterly vendor newsletter"], 0,
        ["Correct.", "Support, not standards.", "Helpful but not a structure for standards.", "Information, not governance."], "Shared expertise.",
        [("Which role MOST directly builds and runs the pipelines that deploy, monitor and retrain models?", ["MLOps engineer", "AI auditor", "AI risk analyst", "Research data scientist"], 0,
          ["Correct.", "Independent assurance, not operations.", "Assesses risk, doesn't run pipelines.", "Builds models, usually not production pipelines."])])], ""),
 ] + tail(["'Data scientists should approve their own models.' Separate approval.", "'Governance is just a policy document.' It needs structures and roles.", "'Auditors build controls.' They check them independently."],
          ("Name an owner for every production model.", ""), ["CoE, policies, steering committee.", "Roles from data engineer to AI auditor.", "Separate build, approve, assure."],
          [("Who independently checks AI systems against policy and regulation?", ["AI auditor", "ML engineer", "Platform engineer", "Data engineer"], 0,
            ["Correct.", "Builds model software.", "Runs infrastructure.", "Builds data pipelines."]),
           ("Who designs security controls such as guardrails and access for AI systems?", ["AI security architect", "Research data scientist", "AI risk analyst", "Help desk technician"], 0,
            ["Correct.", "Builds models.", "Assesses risk; doesn't design controls.", "Supports users."]),
           ("Which document sets organisation-wide rules for what AI may be used for?", ["AI policies and procedures", "A model card for one model", "A vector database schema", "A prompt template library"], 0,
            ["Correct.", "Describes one model.", "A technical design.", "An app component."]),
           ("Why separate model building from approval?", ["Independent review catches risks builders miss", "Builders lack permission to see the data", "Approval must be done by the vendor", "It makes models train faster"], 0,
            ["Correct.", "Builders normally do have data access.", "Vendors don't have to approve your models.", "Approval steps don't change training speed."]),
           ("Who MOST likely builds and maintains the data pipelines feeding training?", ["Data engineer", "AI auditor", "AI governance engineer", "Steering committee"], 0,
            ["Correct.", "Assures, doesn't build.", "Implements policy controls.", "Approves, doesn't build."])]))

L2 = mk(M, 2, ["4.2"], "Responsible AI principles", SRC,
 head("What 'responsible' means in practice", ["Responsible AI turns values into checks: is it fair, reliable, transparent, private, explainable, inclusive and accountable? Each principle maps to tests and controls you can show an auditor."],
      ("Expect scenarios naming a principle from a description.", ""),
      ["Define the responsible AI principles", "Map principles to practical controls", "Explain differential privacy and explainability"],
      ("Classic: explain why a loan was declined = explainability; calibrated noise protects individuals = differential privacy.", "")) + [
  S("concept", "Conceptual explanation", "Principles", [
    T(["Principle", "In practice"], ["Fairness", "Outcomes don't differ unjustifiably between groups"], ["Reliability and safety", "Performs consistently; fails safely"], ["Transparency", "People know when AI is used and how it's governed"],
      ["Privacy and security", "Data protected; techniques like differential privacy"], ["Explainability", "Individual decisions can be explained"], ["Inclusiveness", "Works for diverse users, including people with disabilities"],
      ["Accountability", "Named people answer for outcomes"], ["Consistency", "Similar inputs get similar results"], ["Awareness training", "Staff know the rules and risks"]),
    C("must", "Transparency is about the system; explainability is about a specific decision.", "")], ""),
  S("technical", "Technical explanation", "Two techniques", [
    UL("Differential privacy: add calibrated noise to data or training so no individual's presence can be inferred.", "Explainability methods show which factors drove a decision (for example feature importance).",
       "Both have trade-offs: privacy noise can reduce accuracy; simpler explainable models may be less powerful."),
    C("tip", "Pick explainable models where people must be told why.", "")], ""),
  S("example", "Real-world example", "Loan decisions", [
    DEMO(("Requirement", "Customers declined must be told the main reasons."), ("Choice", "A model whose factors can be reported per decision."),
         ("Fairness", "Approval rates checked by group every month."), ("Accountability", "Credit risk manager signs off each model version.")), C("compare", "Principles became checks with owners.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A bank must tell a customer why an AI model declined their loan. Which principle is MOST relevant?", ["Explainability", "Inclusiveness", "Consistency", "Awareness training"], 0,
        ["Correct.", "About serving diverse users.", "About similar results for similar inputs.", "About staff knowledge."], "Why this decision?",
        [("Adding calibrated noise so no single person's data can be inferred is:", ["Differential privacy", "Data augmentation", "Model pruning", "Output watermarking"], 0,
          ["Correct.", "Adds training variations.", "Shrinks a model.", "Marks output."])])], ""),
 ] + tail(["'Transparency and explainability are the same.' System vs. decision.", "'Fairness means identical outcomes.' It means no unjustified differences.", "'Principles are just values.' They need checks and owners."],
          ("Map each principle to a test and an owner.", ""), ["Fairness, reliability, transparency, privacy, explainability, inclusiveness, accountability, consistency, training.", "Differential privacy; explainability methods."],
          [("Telling users they're chatting with an AI system supports:", ["Transparency", "Differential privacy", "Model pruning", "Consistency"], 0,
            ["Correct.", "A privacy technique.", "A compression method.", "About similar results."]),
           ("A model gives different answers to the same question asked twice in a row. Which principle is at issue?", ["Consistency", "Inclusiveness", "Transparency", "Accountability"], 0,
            ["Correct.", "About diverse users.", "About disclosure.", "About ownership."]),
           ("Making sure a voice assistant works for users with speech impairments supports:", ["Inclusiveness", "Explainability", "Data minimization", "Rate limiting"], 0,
            ["Correct.", "About explaining decisions.", "About collecting less data.", "A gateway control."]),
           ("Naming a manager who answers for a model's outcomes supports:", ["Accountability", "Differential privacy", "Augmentation", "Quantization"], 0,
            ["Correct.", "A privacy technique.", "A data technique.", "A compression technique."]),
           ("What is a common trade-off of differential privacy?", ["Some loss of accuracy for stronger privacy", "Much larger model files stored on disk", "No way to explain any individual decision", "Loss of the ability to log model usage"], 0,
            ["Correct.", "Size isn't the main effect.", "Explainability is separate.", "Logging is unaffected."])]))

L3 = mk(M, 3, ["4.2"], "AI risks for the organization", SRC,
 head("What can go wrong for the business", ["Beyond attackers, AI brings business risks: biased decisions, data leaking into public tools, reputational damage, poor accuracy, IP disputes and autonomous systems doing things nobody intended."],
      ("Expect: identify the MOST direct risk in a scenario.", ""),
      ["Identify common AI business risks", "Link each risk to a mitigating control", "Recognise autonomy and over-reliance risks"],
      ("Classic: employee pastes source code into a public chatbot = accidental data leakage and IP loss.", "")) + [
  S("concept", "Conceptual explanation", "Risk list", [
    T(["Risk", "Example", "Mitigation"], ["Bias", "Screening model disadvantages a group", "Fairness testing, diverse data, oversight"], ["Accidental data leakage", "Staff paste confidential data into public tools", "Approved tools, DLP, training"],
      ["Reputational loss", "Chatbot gives offensive or false answers publicly", "Guardrails, testing, response plan"], ["Accuracy and performance", "Model degrades or hallucinates", "Monitoring, thresholds, human review"],
      ["IP-related risks", "Generated content infringes rights; own IP exposed", "Licensing review, content policy, data controls"], ["Autonomy", "Agent takes unintended actions", "Least privilege, confirmations, limits"]),
    C("must", "Most AI risks have familiar mitigations: policy, access, testing, monitoring, oversight.", "")], ""),
  S("technical", "Technical explanation", "Over-reliance", [
    UL("People may stop checking AI output once it's usually right.", "Design reviews so important outputs still get verified.", "Show confidence and sources; make challenge easy.",
       "Track how often humans override AI suggestions; zero overrides can be a warning sign."),
    C("tip", "Add AI risks to the enterprise risk register with owners, like any other risk.", "")], ""),
  S("example", "Real-world example", "Public chatbot incident", [
    DEMO(("Event", "A public support bot promised a refund policy that doesn't exist."), ("Risk", "Reputational and financial: customers expect the promise to be honoured."),
         ("Response", "Bot limited to approved policy text via retrieval; answers outside scope go to a person."), ("Lesson", "Accuracy risk became a business risk the moment the bot was public.")), C("compare", "Public-facing AI raises the stakes of every error.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "An employee pastes unreleased source code into a public chatbot for debugging help. Which risk is MOST direct?", ["Accidental data leakage and IP loss", "Model drift in the public chatbot", "Bias in the chatbot's training data", "Overfitting of the employee's code"], 0,
        ["Correct.", "Drift isn't caused by one paste.", "Not the direct risk here.", "Not a meaningful risk here."], "What left the company?",
        [("An AI agent with broad permissions takes actions nobody requested after misreading an instruction. Which risk is this?", ["Excessive autonomy without oversight", "Reputational loss from marketing", "Low model accuracy in testing", "Data sovereignty violation"], 0,
          ["Correct.", "Not the core issue.", "Not what happened.", "Unrelated to location."])])], ""),
 ] + tail(["'AI risks are only technical.' Many are legal and reputational.", "'Accurate models remove the need for review.' Over-reliance is a risk.", "'AI risks need a separate register.' Use the enterprise one."],
          ("Give every AI risk an owner and a review date.", ""), ["Bias, leakage, reputation, accuracy, IP, autonomy.", "Familiar mitigations apply.", "Watch for over-reliance."],
          [("A marketing team publishes AI-generated images that closely copy an artist's work. Which risk is MOST direct?", ["IP-related risk", "Model inversion", "Rate limit abuse", "Class imbalance"], 0,
            ["Correct.", "A privacy attack.", "A usage issue.", "A data issue."]),
           ("Which control BEST reduces accidental leakage to public AI tools?", ["Approved tools plus DLP and training", "Blocking only image uploads to AI sites", "Longer and more complex password rules", "Encrypting files stored on employee laptops"], 0,
            ["Correct.", "Text and code can still be pasted.", "Passwords don't stop staff pasting data.", "Encryption at rest doesn't stop deliberate pasting."]),
           ("Humans never override an AI tool's suggestions over six months. What might this indicate?", ["Over-reliance on the tool", "Perfect model accuracy", "A data sovereignty issue", "A rate limit problem"], 0,
            ["Correct.", "Unlikely to be perfect.", "Data location isn't related to overrides.", "Request limits don't explain zero overrides."]),
           ("Where should AI risks be recorded?", ["The enterprise risk register with owners", "Only in developers' personal notes", "Only in the model vendor's portal", "Nowhere until an incident occurs"], 0,
            ["Correct.", "Not governed.", "Not under your control.", "Too late."]),
           ("A screening model rejects more applicants from one group without justification. Which risk is this?", ["Bias", "IP-related risk", "Autonomy", "Cost overrun"], 0,
            ["Correct.", "About rights to content.", "About unintended actions.", "About spending."])]))

L4 = mk(M, 4, ["4.3"], "Regulations and frameworks: EU AI Act, NIST AI RMF, ISO", SRC,
 head("The rulebook landscape", ["Laws and standards shape how AI can be built and used. Some are binding (the EU AI Act); some are voluntary frameworks (NIST AI RMF, OECD principles); some are certifiable standards (ISO)."],
      ("Expect: pick the law or framework that fits a scenario.", "This is a summary for exam study, not legal advice."),
      ["Describe the EU AI Act's risk-based approach", "Describe NIST AI RMF and OECD principles", "Describe ISO AI standards and third-party evaluations"],
      ("Classic: voluntary US framework with Govern, Map, Measure, Manage = NIST AI RMF.", "")) + [
  S("concept", "Conceptual explanation", "Key instruments", [
    T(["Instrument", "Type", "Core idea"], ["EU AI Act", "Law (EU)", "Risk tiers: prohibited practices, high-risk systems with strict duties, transparency duties, minimal risk"],
      ["NIST AI RMF", "Voluntary framework (US)", "Govern, Map, Measure, Manage"], ["OECD AI Principles", "International principles", "Trustworthy, human-centred AI adopted by many countries"],
      ["ISO/IEC 42001", "Certifiable standard", "AI management system"], ["ISO/IEC 23894", "Guidance standard", "AI risk management"]),
    C("must", "Employment, credit, education and critical infrastructure uses are typical high-risk areas under the EU AI Act.", "")], ""),
  S("technical", "Technical explanation", "Third-party compliance evaluations", [
    UL("Assess AI vendors against your policy and applicable law.", "Ask for documentation: model cards, data sources, testing results, certifications.", "Include contract terms on data use, retention and incident notification.",
       "Re-evaluate when the vendor changes models or terms."),
    C("tip", "A vendor's certification helps but doesn't replace your own risk assessment of your use case.", "")], ""),
  S("example", "Real-world example", "Recruiting tool in the EU", [
    DEMO(("Plan", "An AI tool will rank job applicants for EU roles."), ("Classification", "Recruitment is a high-risk use under the EU AI Act."),
         ("Duties", "Risk management, data governance, documentation, human oversight, accuracy and robustness."), ("Framework", "The team uses NIST AI RMF and ISO/IEC 42001 to organise the work.")), C("compare", "Law sets duties; frameworks help meet them.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A US organisation wants a voluntary framework structured around Govern, Map, Measure and Manage. Which fits BEST?", ["NIST AI Risk Management Framework", "EU Artificial Intelligence Act", "PCI Data Security Standard", "General Data Protection Regulation"], 0,
        ["Correct.", "A binding EU law, not this structure.", "Covers payment cards.", "EU data protection law."], "Four functions.",
        [("Which ISO standard specifies an AI management system that organisations can be certified against?", ["ISO/IEC 42001", "ISO/IEC 27001", "ISO 9001", "ISO/IEC 23894"], 0,
          ["Correct.", "Information security management, not AI-specific.", "Quality management.", "AI risk guidance, not the management system standard."])])], ""),
 ] + tail(["'The EU AI Act bans most AI.' It regulates by risk; few practices are prohibited.", "'NIST AI RMF is mandatory.' It's voluntary.", "'Vendor certification covers our use.' Assess your own use case."],
          ("Map each AI use case to the laws and frameworks that apply before building.", ""), ["EU AI Act risk tiers.", "NIST AI RMF: Govern, Map, Measure, Manage.", "OECD principles; ISO 42001 and 23894.", "Evaluate third parties."],
          [("Under the EU AI Act, an AI system used to screen job applicants is MOST likely:", ["High-risk, with specific obligations", "Minimal risk, with no specific duties", "Prohibited in every member state", "Exempt as internal HR use"], 0,
            ["Correct.", "Employment uses are listed as high-risk.", "Not prohibited outright.", "No such general exemption."]),
           ("Which instrument is international principles for trustworthy AI adopted by many governments?", ["OECD AI Principles", "ISO/IEC 42001", "NIST SP 800-53", "PCI DSS"], 0,
            ["Correct.", "A certifiable standard.", "US security controls catalogue.", "Payment card standard."]),
           ("What should a third-party AI evaluation request from a vendor?", ["Model documentation, testing evidence and data terms", "Only the vendor's marketing brochure and case studies", "Only the price per thousand tokens and discounts", "Only the vendor's office locations and headcount"], 0,
            ["Correct.", "Not evidence.", "Cost isn't compliance.", "Location alone isn't enough."]),
           ("Which NIST AI RMF function focuses on establishing policies, roles and culture?", ["Govern", "Map", "Measure", "Manage"], 0,
            ["Correct.", "Establishes context and risks.", "Analyses and tracks risks.", "Prioritises and acts on risks."]),
           ("Why re-evaluate a vendor after it changes its model?", ["Risk and compliance properties may change", "Contracts always expire on model changes", "Certifications are revoked automatically", "Prices always decrease after changes"], 0,
            ["Correct.", "Not automatically.", "Not automatically.", "Not a compliance reason."])]))

L5 = mk(M, 5, ["4.3"], "Corporate AI policy and data sovereignty", SRC,
 head("Making it work inside the company", ["Laws set the outer limits. Corporate policy decides the day-to-day: which tools are sanctioned, when public versus private models may be used, how sensitive data is governed, and where data may be processed."],
      ("Expect: unsanctioned tool use, public vs. private model choices, and data location scenarios.", ""),
      ["Separate sanctioned from unsanctioned AI use", "Choose public or private models by data sensitivity", "Apply data sovereignty to AI services"],
      ("Classic: German customer data must stay in EU data centres, including AI processing = data sovereignty.", "")) + [
  S("concept", "Conceptual explanation", "Policy building blocks", [
    T(["Topic", "Policy decision"], ["Sanctioned vs. unsanctioned", "Approved tools list; process to request new ones; consequences for bypassing"], ["Public vs. private models", "Which data classes may go to public services vs. private or self-hosted models"],
      ["Sensitive data governance", "Classification rules, redaction requirements, retention"], ["Data sovereignty", "Where data and processing may be located; region settings for AI services"]),
    C("must", "Banning AI without alternatives drives shadow use; offer approved options.", "")], ""),
  S("technical", "Technical explanation", "Enforcing policy", [
    UL("Publish a short, clear acceptable-use policy for AI.", "Provide an approved enterprise AI tool with data protections.", "Use DLP and web controls to block or warn on unsanctioned services.",
       "Configure AI services to process and store data in approved regions.", "Review usage and exceptions regularly."),
    C("tip", "Make the approved path easier than the unapproved one.", "")], ""),
  S("example", "Real-world example", "Rolling out an approved assistant", [
    DEMO(("Problem", "Staff use several free chat tools with customer data."), ("Policy", "Public tools allowed for public data only; confidential data only in the approved private assistant."),
         ("Controls", "DLP warns on confidential uploads to public tools; approved tool runs in the EU region."), ("Result", "Shadow use falls as staff move to the easier approved option.")), C("compare", "Policy plus a good alternative beats a ban.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Staff are using free AI chat tools the company hasn't approved. Which response is MOST appropriate?", ["Define sanctioned tools and data rules, with an approved option", "Ignore it, since the tools are free and popular with staff", "Allow any tool as long as staff remove customers' names", "Ban all AI use permanently, with no alternative offered"], 0,
        ["Correct.", "Leaves data risk unmanaged.", "Name removal alone isn't enough protection.", "Drives use underground."], "Rules plus a path.",
        [("Customer data from Germany must be processed only in EU data centres, including by AI services. Which concept is this?", ["Data sovereignty", "Model explainability", "Prompt chaining", "Federated evaluation"], 0,
          ["Correct.", "About explaining decisions.", "A prompting technique.", "Not this concept."])])], ""),
 ] + tail(["'A ban solves shadow AI.' It usually hides it.", "'Private models need no data rules.' They still need classification and access control.", "'Cloud region doesn't matter for AI.' It does for sovereignty."],
          ("Review the approved tools list at least quarterly.", ""), ["Sanctioned vs. unsanctioned tools.", "Public vs. private models by data class.", "Sensitive data governance and sovereignty."],
          [("Which data is MOST appropriate for a public AI service under a typical policy?", ["Public marketing text already published", "Unreleased product source code", "Customer payment records", "Employee performance reviews"], 0,
            ["Correct.", "Confidential IP.", "Highly sensitive.", "Personal and confidential."]),
           ("Which control warns staff when uploading confidential files to an unsanctioned AI site?", ["Data loss prevention (DLP)", "Model pruning", "Few-shot prompting", "Canary deployment"], 0,
            ["Correct.", "A model technique.", "A prompting technique.", "A release method."]),
           ("Why offer an approved AI tool alongside the policy?", ["Staff are less likely to use unsanctioned tools", "Approved tools never make any mistakes", "It removes the need for any data handling rules", "It lets staff skip the annual security training"], 0,
            ["Correct.", "They can still err.", "Data rules still apply.", "Training still applies."]),
           ("A private, self-hosted model is MOST suitable when:", ["Confidential data must stay under company control", "The data involved is already fully public", "The team wants to avoid any access control", "Data must be processed outside the region"], 0,
            ["Correct.", "Public services may be fine then.", "Access control is still needed.", "The opposite of sovereignty."]),
           ("Configuring an AI service to store and process data in the EU region supports:", ["Data sovereignty requirements", "Model explainability requirements", "Shorter prompts and lower token use", "Faster training of the underlying model"], 0,
            ["Correct.", "Region settings don't make decisions explainable.", "Location doesn't change prompt size.", "Not the purpose."])], "Module 10 complete. You've finished the SecAI+ Academy."))

LESSONS = [L1, L2, L3, L4, L5]
