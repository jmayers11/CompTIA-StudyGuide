from sailib import *

SRC = ["CompTIA SecAI+ CY0-001 exam objectives (2.5)", "NIST AI 100-1, AI RMF 'Measure' and 'Manage' functions (overview)", "OWASP Top 10 for LLM Applications (2025): unbounded consumption, misinformation (overview)"]
M = "m06"; O = ["2.5"]

L1 = mk(M, 1, O, "Prompt and log monitoring", SRC,
 head("Seeing what the AI sees", ["You can't defend an AI system you can't see. Prompt and response monitoring shows misuse, injection attempts and data leaks, but the logs themselves become sensitive data."],
      ("Expect scenarios balancing visibility with log protection.", ""),
      ["Monitor queries and responses for misuse", "Sanitize and protect AI logs", "Send AI events to existing security monitoring"],
      ("Classic: prompt logs full of pasted passwords = sanitize and restrict, don't stop logging.", "")) + [
  S("concept", "Conceptual explanation", "What to watch", [
    T(["Signal", "Possible meaning"], ["Prompts containing 'ignore previous instructions' or encoded text", "Injection or jailbreak attempts"], ["Responses containing secrets or personal data", "Leakage through output"],
      ["Repeated near-identical prompts from one client", "Extraction or automated abuse"], ["Tool calls the user didn't ask for", "Manipulated agent behaviour"]),
    C("must", "Monitor both directions: what goes in and what comes out.", "")], ""),
  S("technical", "Technical explanation", "Protecting the logs", [
    UL("Mask or redact secrets and personal data before storage.", "Restrict log access to roles that need it.", "Encrypt logs at rest and set a retention period.",
       "Forward security-relevant events (blocks, alerts, tool calls) to the SIEM.", "Keep integrity controls so logs can serve as evidence."),
    C("tip", "Log metadata (user, time, sizes, verdicts) widely; log full content narrowly and protected.", "")], ""),
  S("example", "Real-world example", "Spotting an injection campaign", [
    DEMO(("Alert", "SIEM rule: more than 5 guardrail blocks per hour from one user."), ("Review", "Prompts show encoded instructions trying to reveal the system prompt."),
         ("Response", "Account rate-limited; the team adds the pattern to the prompt firewall."), ("Logs", "Stored redacted, with access limited to the AI security team.")), C("compare", "Visibility enabled response; protection kept logs from becoming a leak.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Chatbot prompt logs contain employees' pasted passwords. What is the BEST response?", ["Sanitize secrets in logs and restrict access", "Stop logging prompts altogether", "Share logs with all staff for transparency", "Store logs unencrypted for faster search"], 0,
        ["Correct.", "Removes visibility you need for security.", "Expands exposure of the secrets.", "Increases exposure if storage is accessed."], "Keep visibility, reduce exposure.",
        [("Where should AI guardrail blocks and agent tool calls be sent for correlation?", ["The SIEM with other security events", "Only to the model's developers by email", "Nowhere; they're stored locally only", "To the public status page"], 0,
          ["Correct.", "Too narrow and slow.", "No correlation possible.", "Inappropriate disclosure."])])], ""),
 ] + tail(["'Turning off logs protects privacy.' It also blinds security.", "'Only inputs matter.' Outputs leak data too.", "'AI logs are separate from security monitoring.' Integrate them."],
          ("Decide in advance what full-content logs are kept, for how long, and who can read them.", ""), ["Monitor prompts, responses and tool calls.", "Sanitize, restrict, encrypt and retain logs carefully.", "Feed the SIEM."],
          [("Many near-identical prompts from one client in a short time MOST likely indicate:", ["Automated abuse or model extraction", "A normal fine-tuning run on the same model", "A TLS certificate renewal on the gateway", "A routine nightly backup of the vector store"], 0,
            ["Correct.", "Training doesn't go through the chat API.", "Unrelated to prompts.", "Unrelated to prompts."]),
           ("Why monitor model responses, not just prompts?", ["Responses can leak sensitive data", "Responses are always shorter than the prompts", "Prompts can never contain attack attempts", "Responses are never logged by default anywhere"], 0,
            ["Correct.", "Length isn't the reason.", "They can.", "Not the reason."]),
           ("Which detail is usually safe to log widely?", ["Metadata such as user, time and verdict", "Full prompts including any pasted secrets", "Complete responses including personal data", "System prompts that contain API keys"], 0,
            ["Correct.", "Needs protection.", "Needs protection.", "Shouldn't contain keys at all."]),
           ("An agent calls a file-delete tool the user never requested. This should be treated as:", ["A security event to investigate", "Normal creative behaviour by the agent", "An automatic cost optimisation by the agent", "A routine update to the model card"], 0,
            ["Correct.", "Unrequested actions are a red flag.", "Deleting files isn't a cost control the user asked for.", "Model cards are documentation; they don't delete files."]),
           ("Integrity controls on AI logs matter because:", ["Logs may be needed as evidence", "They make the model's answers more accurate", "They shrink the size of each prompt sent", "They remove the need for retention rules"], 0,
            ["Correct.", "No effect on accuracy.", "No effect on prompts.", "Retention rules still apply."])]))

L2 = mk(M, 2, O, "Rate and cost monitoring", SRC,
 head("Usage as a security signal", ["AI services charge by prompts, tokens, storage and processing. A sudden cost jump is often the first sign of abuse, a runaway agent or a leaked key."],
      ("Expect cost-spike scenarios and rate monitoring questions.", ""),
      ["Monitor request rates per client", "Track AI cost by prompts, storage, responses and processing", "Respond to usage anomalies"],
      ("Classic: monthly spend triples with no new projects = cost monitoring by client and tokens.", "")) + [
  S("concept", "Conceptual explanation", "Cost drivers", [
    T(["Driver", "Examples"], ["Prompts", "Number of requests and input tokens"], ["Responses", "Output tokens, longer answers cost more"], ["Processing", "Model size, GPU time, agent tool loops"], ["Storage", "Vector stores, logs, datasets, model versions"]),
    C("must", "Break cost down by client or API key, or you can't find the cause.", "")], ""),
  S("technical", "Technical explanation", "Watching rates", [
    UL("Baseline normal requests per client per hour.", "Alert on spikes, off-hours bursts and new clients with heavy use.", "Cap spend per key with budgets and automatic throttling.",
       "Watch agent loops: repeated tool calls can multiply cost quickly."),
    C("tip", "A leaked API key often shows up as usage from unfamiliar networks and times.", "")], ""),
  S("example", "Real-world example", "The weekend bill", [
    DEMO(("Signal", "Weekend spend is 12 times normal."), ("Breakdown", "One API key accounts for 94% of tokens, from an unknown cloud IP range."),
         ("Cause", "The key was committed to a public code repository."), ("Response", "Revoke the key, rotate secrets, add a budget cap and secret scanning.")), C("compare", "Cost data pointed straight to a credential leak.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Monthly LLM spending tripled with no new projects. Which monitoring would MOST quickly show the cause?", ["Cost broken down by API key, prompts and tokens", "A quarterly bias and fairness review", "A review of the model's training lineage", "A check of the model card's intended use"], 0,
        ["Correct.", "Doesn't show usage patterns.", "About data history, not usage.", "Documentation, not usage."], "Who's spending?",
        [("An agent repeatedly calls the same tool in a loop overnight. What MOST helps limit damage?", ["Per-agent budgets and loop or step limits", "A larger context window for the agent", "A more detailed system prompt", "Encrypting the agent's logs"], 0,
          ["Correct.", "Makes loops more expensive.", "Can't enforce limits reliably.", "Doesn't stop the loop."])])], ""),
 ] + tail(["'Cost is a finance problem.' It's a security signal too.", "'One total bill is enough.' Break it down by client.", "'Rate limits remove the need to monitor.' Watch trends anyway."],
          ("Set budget alerts per key before launch.", ""), ["Prompts, responses, processing, storage.", "Baselines and alerts per client.", "Budgets, throttling and loop limits."],
          [("Which is a cost driver for a RAG system even with few users?", ["Storage of vector data and logs", "The colour of the chat interface", "The number of approved policies", "The length of the model's name"], 0,
            ["Correct.", "No cost impact.", "Governance, not usage.", "No cost impact."]),
           ("Usage from an unfamiliar cloud IP range at 03:00 on one key suggests:", ["The key may have leaked", "Normal daytime usage by staff", "A model accuracy problem", "A training data balancing problem"], 0,
            ["Correct.", "Off-hours, unfamiliar source.", "Not an accuracy symptom.", "Not a data symptom."]),
           ("What does an automatic budget cap per API key do?", ["Throttles or blocks use after a spend limit", "Encrypts the API key while it's in storage", "Retrains the model on cheaper training data", "Translates prompts into a shorter language"], 0,
            ["Correct.", "That's secret storage.", "Budgets limit spending; they don't change training.", "Budgets don't rewrite prompts."]),
           ("Why baseline normal request rates?", ["So unusual spikes stand out", "So the models train faster each week", "So users' prompts become shorter", "So the logs need no further protection"], 0,
            ["Correct.", "Baselines describe usage; they don't affect training.", "Monitoring doesn't change what users type.", "Logs still need protection."]),
           ("After finding a leaked key driving costs, what should happen FIRST?", ["Revoke the key and issue a new one", "Wait for the end of the billing month", "Increase the spending limit for that key", "Delete the usage logs to reduce storage"], 0,
            ["Correct.", "Costs keep rising.", "Rewards the abuse.", "Destroys evidence."])]))

L3 = mk(M, 3, O, "Auditing quality, bias and compliance", SRC,
 head("Is it right, fair and allowed?", ["Security isn't only about attackers. An AI system that hallucinates, treats groups unfairly or is used by the wrong people creates real harm and compliance exposure. Audits check for these."],
      ("Expect scenarios about hallucinations, bias and access audits.", ""),
      ["Audit for hallucinations and accuracy", "Audit for bias and fairness", "Audit access and compliance", "Use response confidence"],
      ("Classic: unjustified difference in outcomes between groups = bias and fairness finding.", "")) + [
  S("concept", "Conceptual explanation", "Audit areas", [
    T(["Area", "Question", "Evidence"], ["Hallucinations", "Does it invent facts or sources?", "Sampled answers checked against sources"], ["Accuracy", "Does it meet agreed quality thresholds?", "Test sets and production sampling"],
      ["Bias and fairness", "Do outcomes differ unfairly between groups?", "Outcome rates by group, with justification"], ["Access", "Are only approved people and systems using it?", "Access logs, entitlement reviews"]),
    C("must", "Audits need evidence: samples, metrics and logs, not opinions.", "")], ""),
  S("technical", "Technical explanation", "Response confidence", [
    UL("Some systems report a confidence score or uncertainty with outputs.", "Low-confidence answers can be routed to a human or flagged.", "Confidence isn't proof of correctness; well-calibrated scores still need checking.",
       "Track the share of low-confidence answers over time as a quality signal."),
    C("tip", "Combine confidence thresholds with source citations so reviewers can verify quickly.", "")], ""),
  S("example", "Real-world example", "Claims model audit", [
    DEMO(("Finding", "Approval rate is 71% in one region and 43% in another with similar claim profiles."), ("Analysis", "A feature correlated with region was driving decisions."),
         ("Action", "Remove the feature, retrain, re-test fairness metrics."), ("Record", "Audit report filed with metrics before and after.")), C("compare", "Fairness issues are found with data, then fixed with design changes.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A chatbot gives confident but invented citations in about 5% of answers. Which monitoring helps MOST?", ["Track confidence and audit sampled answers for accuracy", "Increase the API rate limit for the chatbot", "Encrypt the chatbot's responses at rest", "Shorten retention of the prompt logs"], 0,
        ["Correct.", "Volume, not quality.", "Protection, not quality.", "Reduces evidence."], "Quality, measured.",
        [("An audit finds a contractor account still using an internal AI tool after the contract ended. Which audit area is this?", ["Access", "Hallucination", "Bias and fairness", "Cost"], 0,
          ["Correct.", "Output quality.", "Outcome fairness.", "Spending."])])], ""),
 ] + tail(["'High confidence means correct.' Verify anyway.", "'Bias only matters for HR tools.' It affects any decision system.", "'Audits are a one-off.' Repeat after changes."],
          ("Keep audit evidence so findings and fixes can be shown later.", ""), ["Audit hallucinations, accuracy, bias and access.", "Use confidence to route uncertain answers.", "Evidence-based, repeated audits."],
          [("Unjustified differences in outcomes between groups are a:", ["Bias and fairness issue", "Rate monitoring issue", "Token limit configuration issue", "Data-at-rest encryption issue"], 0,
            ["Correct.", "About volume.", "About size.", "About protection."]),
           ("What is a reasonable action for low-confidence answers?", ["Route them to a person or flag them", "Hide them from the audit logs entirely", "Delete the model and start over from scratch", "Send them to all users without any warning"], 0,
            ["Correct.", "Hides problems.", "Disproportionate.", "Risky."]),
           ("Which is the BEST evidence for a hallucination audit?", ["Sampled answers checked against sources", "The vendor's marketing description", "The number of users each day", "The model's file size"], 0,
            ["Correct.", "Marketing claims aren't evidence.", "Usage counts say nothing about accuracy.", "File size has nothing to do with factual accuracy."]),
           ("When should a fairness audit be repeated?", ["After model or data changes", "Never, once the first audit passes", "Only if a lawsuit is filed against the company", "Only when monthly costs rise"], 0,
            ["Correct.", "Changes can introduce bias.", "Too late.", "Unrelated trigger."]),
           ("Auditing who used an AI tool supports which goal?", ["Compliance and accountability", "Lower inference latency for every user", "Larger and more varied training datasets", "Better-structured prompt templates"], 0,
            ["Correct.", "Usage audits don't change response speed.", "Audits review use; they don't add training data.", "Templates are a design control, not an audit outcome."])], "Module 6 complete."))

LESSONS = [L1, L2, L3]
