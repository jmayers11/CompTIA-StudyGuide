from sailib import *

SRC = ["CompTIA SecAI+ CY0-001 exam objectives (2.1)", "OWASP Top 10 for LLM Applications (2025) and OWASP Machine Learning Security Top 10 (overview)", "MITRE ATLAS; MIT AI Risk Repository; CVE Program AI Working Group (overviews)"]
M = "m03"; O = ["2.1"]

L1 = mk(M, 1, O, "OWASP lists for LLM and ML security", SRC,
 head("Starting from known risks", ["OWASP publishes community-built lists of the most common risks in LLM applications and in machine learning systems. They're the quickest way to check a design against problems others have already hit."],
      ("Expect: 'Which resource should a developer start with?' and matching a risk to its list.", "Category names are summarised here in our own words; read the OWASP pages for full detail."),
      ["Describe the OWASP Top 10 for LLM Applications", "Describe the OWASP Machine Learning Security Top 10", "Choose which list fits a scenario"],
      ("Classic: building a chatbot app = OWASP LLM Top 10; protecting a classic ML model = OWASP ML Security Top 10.", "")) + [
  S("concept", "Conceptual explanation", "LLM application risks (2025 list, summarised)", [
    T(["Risk area", "In short"], ["Prompt injection", "Inputs that change the model's behaviour against the designer's intent"], ["Sensitive information disclosure", "The app reveals personal, secret or proprietary data"],
      ["Supply chain", "Risky third-party models, datasets or plug-ins"], ["Data and model poisoning", "Tampered training or tuning data"], ["Improper output handling", "Model output used unsafely by other systems"],
      ["Excessive agency", "The model can take more actions than it should"], ["System prompt leakage", "Secrets or logic exposed through the system prompt"], ["Vector and embedding weaknesses", "RAG stores leak or are manipulated"],
      ["Misinformation", "Confident but false output relied on"], ["Unbounded consumption", "Uncontrolled usage driving cost or denial of service"]),
    C("must", "Several items are about the application around the model, not the model itself.", "")], ""),
  S("technical", "Technical explanation", "Machine learning security risks", [
    UL("Input manipulation (adversarial examples) and data poisoning.", "Model inversion and membership inference: learning about training data from outputs.", "Model theft and AI supply chain attacks.",
       "Transfer learning attacks, model skewing, output integrity attacks and model poisoning."),
    C("tip", "The ML list fits classifiers and detectors; the LLM list fits chat, agents and RAG apps. Many systems need both.", "")], ""),
  S("example", "Real-world example", "Design review with the list", [
    DEMO(("System", "A chatbot that reads tickets and can close them."), ("Check", "Prompt injection: tickets are untrusted input. Excessive agency: can it close any ticket?"),
         ("Check", "Improper output handling: is model output inserted into the ticket system unescaped?"), ("Result", "Limit actions to low-severity tickets, sanitise output, log everything.")),
    C("compare", "Use the list as a checklist, then go deeper where risk is high.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "An LLM agent can send email, delete files and change firewall rules, though its job is only to summarise tickets. Which OWASP LLM risk is this?", ["Excessive agency", "Misinformation", "System prompt leakage", "Vector and embedding weaknesses"], 0,
        ["Correct. It has far more power than its task needs.", "Misinformation is about false output.", "Leakage exposes the system prompt.", "Concerns RAG stores."], "More power than needed.",
        [("Which list BEST fits a team protecting a malware classifier from adversarial samples?", ["OWASP Machine Learning Security Top 10", "OWASP Top 10 for web application APIs", "OWASP Top 10 for mobile applications", "OWASP Application Security Verification Standard"], 0,
          ["Correct.", "API risks, not model manipulation.", "Mobile app risks.", "A general app verification standard."])])], ""),
 ] + tail(["'OWASP lists are compliance standards.' They're awareness and design guides.", "'Only the model needs securing.' Output handling and agency are app problems.", "'One list covers everything.' Use the LLM and ML lists together where needed."],
          ("Check output handling: model output is untrusted input to the next system.", ""), ["LLM list: injection, disclosure, supply chain, poisoning, output handling, agency, prompt leakage, vectors, misinformation, consumption.", "ML list: manipulation, poisoning, inversion, inference, theft and more."],
          [("Model output is inserted straight into a web page and runs as script. Which risk is this?", ["Improper output handling", "Unbounded consumption", "Membership inference", "Model skewing"], 0,
            ["Correct.", "That's about cost and resource use.", "That's about inferring training data.", "That's about shifting model behaviour."]),
           ("Users run up huge costs by sending endless long prompts. Which LLM risk is this?", ["Unbounded consumption", "System prompt leakage", "Supply chain", "Excessive agency"], 0,
            ["Correct.", "Different issue.", "Different issue.", "Different issue."]),
           ("Determining whether a specific record was in a model's training data is:", ["Membership inference", "Prompt injection", "Model theft", "Output integrity attack"], 0,
            ["Correct.", "Targets instructions.", "Copies the model.", "Tampers with results."]),
           ("Why does the OWASP LLM list include supply chain risk?", ["Apps rely on third-party models, data and plug-ins", "LLMs are always trained by the app developer", "Supply chain only matters for hardware", "Third-party components are always signed"], 0,
            ["Correct.", "Usually not.", "Software and models too.", "Not always."]),
           ("A chatbot reveals its hidden instructions, including an API key. Which risk applies?", ["System prompt leakage", "Model skewing", "Transfer learning attack", "Data balancing"], 0,
            ["Correct. And never put secrets in prompts.", "Different issue.", "Different issue.", "A data technique."])]))

L2 = mk(M, 2, O, "MITRE ATLAS and the MIT AI Risk Repository", SRC,
 head("Adversary knowledge and risk catalogues", ["OWASP lists risks. MITRE ATLAS describes how adversaries actually attack AI systems, in an ATT&CK-style matrix. The MIT AI Risk Repository gathers AI risks from many sources into one catalogue."],
      ("Expect 'which resource' questions that test the purpose of each.", ""),
      ["Describe MITRE ATLAS and how it relates to ATT&CK", "Describe the MIT AI Risk Repository", "Explain the CVE AI Working Group's role"],
      ("Classic: ATT&CK-style tactics and techniques for AI = ATLAS; broad research catalogue = MIT repository.", "")) + [
  S("concept", "Conceptual explanation", "What each resource is for", [
    T(["Resource", "What it provides", "Typical use"], ["MITRE ATLAS", "Adversary tactics, techniques and case studies against AI systems", "Threat modeling, red-team planning, detection ideas"],
      ["MIT AI Risk Repository", "A large database of AI risks drawn from many frameworks and papers", "Checking a risk register for gaps"],
      ["CVE AI Working Group", "Guidance on how AI-related vulnerabilities are recorded as CVEs", "Understanding how AI flaws are tracked and disclosed"]),
    C("must", "ATLAS extends the ATT&CK approach to machine learning; it doesn't replace ATT&CK.", "")], ""),
  S("technical", "Technical explanation", "Using ATLAS defensively", [
    UL("Map your AI system's components to ATLAS tactics (for example access to the model, staging an attack, exfiltration).", "List techniques that apply to each component.",
       "For each technique, note detections and mitigations you have or need.", "Use case studies to test whether your controls would have stopped real incidents."),
    C("tip", "A gap analysis against ATLAS turns abstract AI risk into concrete detection work.", "")], ""),
  S("example", "Real-world example", "Filling a risk register", [
    DEMO(("Start", "The risk register lists prompt injection and data leakage only."), ("MIT repository", "Review shows missing categories: discrimination, over-reliance, environmental cost."),
         ("ATLAS", "Adds attacker paths: model extraction through the public API."), ("Result", "Register expanded; API rate limits and output monitoring added.")), C("compare", "Repository = breadth; ATLAS = attacker depth.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A red team wants real-world case studies and a tactics matrix for attacks on ML systems. Which resource fits BEST?", ["MITRE ATLAS", "NIST AI RMF Playbook", "ISO/IEC 42001 controls", "EU AI Act annexes"], 0,
        ["Correct.", "A risk management guide, not an attack matrix.", "A management system standard.", "Regulation, not adversary techniques."], "ATT&CK-style.",
        [("A risk team wants to check its AI risk register against risks gathered from many published frameworks. Which fits BEST?", ["The MIT AI Risk Repository", "A STRIDE diagram for one app", "The CVE entry for one library", "A single vendor's model card"], 0,
          ["Correct.", "Too narrow.", "Too narrow.", "Too narrow."])])], ""),
 ] + tail(["'ATLAS replaces ATT&CK.' It extends the approach to AI.", "'The MIT repository is a regulation.' It's a research catalogue.", "'AI flaws can't get CVEs.' The CVE program addresses them."],
          ("Use ATLAS for 'how would they attack'; the repository for 'what could go wrong'.", ""), ["ATLAS: adversary tactics and techniques for AI.", "MIT AI Risk Repository: broad risk catalogue.", "CVE AI Working Group: tracking AI vulnerabilities."],
          [("ATLAS is modelled on which framework?", ["MITRE ATT&CK", "NIST CSF", "ISO 27001", "PCI DSS"], 0,
            ["Correct.", "A cybersecurity framework, not a technique matrix.", "A management standard.", "A payment card standard."]),
           ("What is the MAIN value of the MIT AI Risk Repository?", ["Breadth: risks consolidated from many sources", "Step-by-step attack instructions", "Legal requirements for EU companies", "Vendor ratings for AI products"], 0,
            ["Correct.", "Not its purpose.", "That's regulation.", "Not its purpose."]),
           ("Which resource helps understand how AI-related vulnerabilities are catalogued?", ["CVE AI Working Group guidance", "OWASP Top 10 for mobile apps", "MITRE D3FEND matrix", "NIST SP 800-88 media sanitization"], 0,
            ["Correct.", "Mobile app risks.", "Defensive techniques generally, not CVE handling.", "Media sanitization."]),
           ("How can ATLAS be used defensively?", ["Mapping techniques to detections and mitigations", "Generating working malware samples for testing", "Replacing the organisation's incident response plan", "Certifying a deployed model as secure"], 0,
            ["Correct.", "ATLAS describes techniques; it doesn't produce attack tools.", "It informs IR planning but doesn't replace it.", "It's a knowledge base, not a certification scheme."]),
           ("Model extraction through a public API is an example of:", ["An adversary technique in ATLAS", "A data balancing method", "A responsible AI principle", "A prompt template"], 0,
            ["Correct.", "A data method.", "A governance principle.", "An app design tool."])]))

L3 = mk(M, 3, O, "Threat modeling an AI system", SRC,
 head("Thinking like a defender, early", ["Threat modeling asks 'what could go wrong?' before the system is built. AI systems add new components (models, prompts, vector stores, agents, tools) and new trust boundaries."],
      ("Expect a scenario: a design is described; pick the most important threat or control.", ""),
      ["Draw trust boundaries for an AI app", "Apply STRIDE to AI components", "Prioritise threats and controls"],
      ("Classic: untrusted content crossing into the prompt = injection risk at a trust boundary.", "")) + [
  S("concept", "Conceptual explanation", "Components and boundaries", [
    UL("Users and their inputs (untrusted).", "Retrieved documents, web pages and emails (untrusted content).", "The model and system prompt.",
       "Tools and APIs the model can call (actions).", "Data stores: training data, vector store, logs.", "Every arrow between them is a place to check identity, input and output."),
    C("must", "Anything the model reads can influence it; anything it can call can be misused.", "")], ""),
  S("technical", "Technical explanation", "STRIDE for AI", [
    T(["STRIDE", "AI example", "Control"], ["Spoofing", "A fake user or agent identity calls the model API", "Per-client authentication"], ["Tampering", "Poisoned training or RAG data", "Integrity checks, write controls"],
      ["Repudiation", "No record of who prompted an action", "Logging with identities"], ["Information disclosure", "Model reveals sensitive data", "Retrieval permissions, output filtering"],
      ["Denial of service", "Prompt floods drive up cost", "Rate and token limits"], ["Elevation of privilege", "Injected prompt makes agent use admin tools", "Least-privilege tools, confirmations"]),
    C("tip", "Rank threats by impact and likelihood, then fix the top ones first.", "")], ""),
  S("example", "Real-world example", "Email-summarising agent", [
    DEMO(("Design", "An agent reads inbound email and can reply and forward."), ("Threat", "An email contains hidden instructions to forward the mailbox: elevation via injection."),
         ("Controls", "Remove forward-to-external ability; require user confirmation for sends; label email content as data."), ("Residual", "Some summaries may still be manipulated; monitor and allow reporting.")),
    C("compare", "Removing a dangerous capability beats trying to filter every malicious input.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "In a threat model, an agent's ability to call an admin API after reading untrusted web pages is BEST classified under:", ["Elevation of privilege", "Repudiation", "Spoofing", "Denial of service"], 0,
        ["Correct. Untrusted input could drive privileged actions.", "Repudiation is about missing accountability.", "Spoofing is about faked identity.", "DoS is about availability."], "Who gains power?",
        [("Which control BEST addresses repudiation in an AI assistant that takes actions?", ["Logging each action with the requesting identity", "Raising the model's temperature setting", "Adding more few-shot examples to the prompt", "Using a larger context window for each request"], 0,
          ["Correct.", "Affects output variety.", "Affects output quality.", "Affects input size."])])], ""),
 ] + tail(["'Threat modeling is for finished systems.' Do it during design.", "'Filtering inputs is enough.' Limit capabilities too.", "'The model is the only asset.' Data stores, tools and logs matter."],
          ("Mark every trust boundary where untrusted content reaches the model.", ""), ["Identify components and trust boundaries.", "Apply STRIDE.", "Prioritise; remove dangerous capabilities first."],
          [("Which is untrusted input to an LLM app?", ["Web pages the agent retrieves", "The developer's own system prompt", "The approved prompt template", "The app's signed configuration"], 0,
            ["Correct.", "Controlled by the developer.", "Controlled by the developer.", "Controlled and verified."]),
           ("Prompt floods that exhaust the inference budget map to which STRIDE category?", ["Denial of service", "Tampering", "Spoofing", "Repudiation"], 0,
            ["Correct.", "About changing data.", "About identity.", "About accountability."]),
           ("Poisoned documents added to a RAG store map to:", ["Tampering", "Repudiation", "Spoofing", "Denial of service"], 0,
            ["Correct.", "About accountability.", "About identity.", "About availability."]),
           ("What is usually the MOST effective fix for an agent that could be tricked into sending data out?", ["Remove or restrict its ability to send externally", "Write a longer system prompt about honesty", "Increase the number of training epochs", "Switch to a different output format"], 0,
            ["Correct.", "Prompts can be bypassed.", "Training doesn't limit actions.", "Format doesn't limit actions."]),
           ("When should an AI threat model be created?", ["During design, then updated as the system changes", "Only after the first security incident", "Only once the model is retired", "Only when regulators request it"], 0,
            ["Correct.", "Too late.", "Too late.", "Too narrow."])], "Module 3 complete."))

LESSONS = [L1, L2, L3]
