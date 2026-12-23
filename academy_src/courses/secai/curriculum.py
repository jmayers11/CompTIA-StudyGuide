# CompTIA SecAI+ CY0-001 Academy outline. Lesson ids must start with META["prefix"].
META = {
  "title": "CompTIA SecAI+ CY0-001",
  "brand": "Academy · CompTIA SecAI+ CY0-001",
  "prefix": "sai-",
  "intro": "A self-paced course built on the official CY0-001 objectives. Each lesson is a slide presentation with a worked example, checkpoints and an assessment. Attack topics are taught at the recognise-and-mitigate level. Original study material; not affiliated with CompTIA.",
  "objs": {
    "1.1": "Compare and contrast various AI types and techniques used in cybersecurity",
    "1.2": "Explain the importance of data security in relation to AI",
    "1.3": "Explain the importance of security throughout the life cycle of AI",
    "2.1": "Given a scenario, use AI threat-modeling resources",
    "2.2": "Given a set of requirements, implement security controls for AI systems",
    "2.3": "Given a scenario, implement appropriate access controls for AI systems",
    "2.4": "Given a scenario, implement data security controls for AI systems",
    "2.5": "Given a scenario, implement monitoring and auditing for AI systems",
    "2.6": "Given a scenario, analyze the evidence of an attack and suggest compensating controls for AI systems",
    "3.1": "Given a scenario, use AI-enabled tools to facilitate security tasks",
    "3.2": "Explain how AI enables or enhances attack vectors",
    "3.3": "Given a scenario, use AI to automate security tasks",
    "4.1": "Explain organizational governance structures that support AI",
    "4.2": "Explain risks associated with AI",
    "4.3": "Summarize the impact of compliance on business use and development of AI"
}
}
MODULES = [
 ("m01", "concepts", ["1.1"], "AI types and techniques", ["AI, machine learning and deep learning", "Generative AI, transformers and language models", "Training approaches: supervised to federated", "Fine-tuning, pruning and quantization", "Prompt engineering for security work"]),
 ("m02", "concepts", ["1.2", "1.3"], "Data and the AI life cycle", ["Data quality: cleansing, lineage and provenance", "Data types, balancing and augmentation", "RAG, embeddings and vector stores", "Security across the AI life cycle"]),
 ("m03", "securing", ["2.1"], "AI threat modeling", ["OWASP lists for LLM and ML security", "MITRE ATLAS and the MIT AI Risk Repository", "Threat modeling an AI system"]),
 ("m04", "securing", ["2.2"], "Security controls for AI systems", ["Model controls and guardrails", "Gateway controls: prompt firewalls and limits", "Prompt templates and output handling", "Testing and validating guardrails"]),
 ("m05", "securing", ["2.3", "2.4"], "Access and data security for AI", ["Model and data access", "Agent and API access", "Encryption in transit, at rest and in use", "Masking, redaction and minimization"]),
 ("m06", "securing", ["2.5"], "Monitoring and auditing AI", ["Prompt and log monitoring", "Rate and cost monitoring", "Auditing quality, bias and compliance"]),
 ("m07", "securing", ["2.6"], "Recognising attacks on AI systems", ["Prompt injection and jailbreaking", "Poisoning, backdoors and the AI supply chain", "Model theft, inversion and membership inference", "Manipulated integrations and output integrity", "Choosing compensating controls"]),
 ("m08", "assisted", ["3.1", "3.3"], "AI-assisted security operations", ["AI tools for security tasks", "Detection use cases: anomalies and patterns", "AI agents and MCP in the SOC", "Automating tickets, documents and changes", "AI in CI/CD pipelines"]),
 ("m09", "assisted", ["3.2"], "How AI changes the threat landscape", ["Deepfakes and AI-assisted social engineering", "AI-assisted reconnaissance and obfuscation", "Defending against AI-enabled attacks"]),
 ("m10", "grc", ["4.1", "4.2", "4.3"], "AI governance, risk and compliance", ["Governance structures and AI roles", "Responsible AI principles", "AI risks for the organization", "Regulations and frameworks: EU AI Act, NIST AI RMF, ISO", "Corporate AI policy and data sovereignty"]),
]
