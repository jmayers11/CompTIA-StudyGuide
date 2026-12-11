from sailib import *

SRC = ["CompTIA SecAI+ CY0-001 exam objectives (2.3, 2.4)", "NIST SP 800-207 Zero Trust Architecture (principles)", "NIST SP 800-188 and ISO/IEC 20889 de-identification guidance (overview)"]
M = "m05"

L1 = mk(M, 1, ["2.3"], "Model and data access", SRC,
 head("Who can touch the model and its data?", ["Model weights are valuable intellectual property, and training data often holds personal or confidential records. Both need the same least-privilege thinking as any crown-jewel system."],
      ("Expect scenarios about over-broad access to weights, datasets or vector stores.", ""),
      ["Apply least privilege to model weights and training data", "Separate duties across data, training and deployment", "Log and review access to AI assets"],
      ("Classic: data scientists downloading production weights to laptops = model theft risk.", "")) + [
  S("concept", "Conceptual explanation", "Assets and who needs them", [
    T(["Asset", "Typical need", "Control"], ["Model weights", "Deployment pipeline; a few engineers", "Restricted storage, no local downloads, signed artifacts"],
      ["Training data", "Data engineers and scientists during preparation", "Role-based access, masking, logged queries"], ["Vector store", "The RAG retriever service", "Service identity; per-document permissions"],
      ["Inference endpoint", "Approved apps and users", "Authentication and scoped tokens"]),
    C("must", "Most users need to use the model, not read its weights or data.", "")], ""),
  S("technical", "Technical explanation", "Practical steps", [
    UL("Use role-based access control and separate roles for data, training and release.", "Store weights in a registry with access logs and integrity signatures.",
       "Give pipelines their own service identities, not personal accounts.", "Review access quarterly and remove stale permissions."),
    C("tip", "Alert on unusual bulk downloads from model registries and data lakes.", "")], ""),
  S("example", "Real-world example", "Tightening a model registry", [
    DEMO(("Finding", "40 people can download production weights; most never deploy."), ("Change", "Only the release pipeline's service identity can pull weights; engineers get read-only metadata."),
         ("Logging", "Every pull is logged and alerts fire on downloads outside the pipeline."), ("Result", "Exposure shrinks from 40 people to one controlled identity.")), C("compare", "Use the model widely; hold the weights tightly.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which access design BEST protects production model weights?", ["Only the release pipeline's identity can pull them, with logging", "All data scientists can download them for experiments", "Weights are shared on a team file share for convenience", "Anyone with VPN access can copy them for backup"], 0,
        ["Correct.", "Too broad; raises theft risk.", "Uncontrolled copies multiply.", "VPN access isn't a need-to-know check."], "Least privilege.",
        [("Why give an ML pipeline its own service identity?", ["Access is scoped and actions are attributable", "Personal accounts can't run automated jobs", "Service identities never need any permissions", "It makes the model train faster"], 0,
          ["Correct.", "They can, but it breaks accountability.", "They need scoped permissions.", "Identity doesn't change speed."])])], ""),
 ] + tail(["'Weights aren't sensitive.' They're valuable IP and can leak training data.", "'Read-only access is harmless.' Reading weights allows copying.", "'Pipelines can use an admin's account.' Use dedicated identities."],
          ("Review AI asset permissions as often as you review admin groups.", ""), ["Least privilege for weights, data and vector stores.", "Separate duties; service identities.", "Log and alert on bulk access."],
          [("Which risk rises MOST when many staff can copy model weights?", ["Model theft", "Prompt injection", "Hallucination", "Class imbalance"], 0,
            ["Correct.", "Comes through inputs, not copying.", "An output quality issue.", "A data distribution issue."]),
           ("Which control BEST supports accountability for model access?", ["Logging every pull with the requesting identity", "Raising the model's temperature setting", "Using a larger model for production", "Removing the model card from the registry"], 0,
            ["Correct.", "Unrelated to access.", "Size doesn't help accountability.", "Reduces documentation."]),
           ("Separation of duties in an AI program means:", ["Different roles handle data, training and release", "One engineer controls every stage alone", "Users approve their own model changes", "Auditors also deploy the models"], 0,
            ["Correct.", "Concentrates risk.", "Self-approval defeats review.", "Breaks independence."]),
           ("Who typically needs to read a vector store directly?", ["The retriever service, under its own identity", "Every user of the chatbot, directly", "All developers in the company by default", "External partners whenever they request it"], 0,
            ["Correct.", "Users go through the app.", "Too broad.", "Too broad."]),
           ("What should trigger an alert in a model registry?", ["Bulk downloads outside the release pipeline", "The pipeline deploying an approved version", "An engineer reading model metadata", "A scheduled integrity check running"], 0,
            ["Correct.", "Expected activity.", "Low-risk, expected.", "Expected activity."])]))

L2 = mk(M, 2, ["2.3"], "Agent and API access", SRC,
 head("When the AI can act", ["Agents don't just answer; they call tools, APIs and other systems. Every permission an agent holds is a permission an attacker can try to borrow through its inputs."],
      ("Expect scenarios about agents with excessive rights and shared API keys.", ""),
      ["Scope agent permissions to the task", "Require confirmation for high-impact actions", "Secure network and API access to models"],
      ("Classic: agent running as domain admin 'to avoid errors' = give it a dedicated least-privilege identity.", "")) + [
  S("concept", "Conceptual explanation", "Agent access principles", [
    UL("Dedicated identity per agent, never a person's credentials.", "Only the tools the task needs, with the narrowest scopes.", "Confirmation from a person for irreversible or high-impact actions.",
       "Short-lived tokens; revoke on misuse.", "Full logging of tool calls and parameters."),
    C("must", "An agent's permissions should match its job description, not its developer's convenience.", "")], ""),
  S("technical", "Technical explanation", "Network and API access", [
    T(["Weakness", "Better approach"], ["Shared static API key for everyone", "Per-client credentials with scopes"], ["Model API reachable from any network", "Private endpoints, network rules, zero trust checks"],
      ["Long-lived tokens in code", "Secrets manager and short-lived tokens"], ["No record of which client called", "Authenticated calls logged per identity"]),
    C("tip", "Treat model APIs like any internal API: authenticate, authorise, log, rate-limit.", "")], ""),
  S("example", "Real-world example", "Ticket agent redesign", [
    DEMO(("Before", "A triage agent used a domain admin account."), ("After", "A dedicated identity can read tickets, add comments and close low-severity tickets only."),
         ("High impact", "Disabling accounts requires an analyst's click to confirm."), ("Logs", "Every tool call is recorded with ticket ID and parameters.")), C("compare", "Scope plus confirmation limits what a manipulated agent can do.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "An internal LLM API uses one shared key stored in a wiki. Which change MOST improves access control?", ["Per-client scoped credentials plus network rules", "A longer shared key that is rotated once a year", "A system prompt asking callers to identify themselves", "A higher rate limit for the most trusted teams"], 0,
        ["Correct.", "Still shared, still exposed.", "Not an access control.", "Rate isn't identity."], "Who is calling?",
        [("Which agent action MOST needs human confirmation?", ["Disabling a user account", "Adding a comment to a ticket", "Summarising a log file", "Suggesting a ticket category"], 0,
          ["Correct. High impact and disruptive.", "Low impact.", "Read-only.", "Advisory only."])])], ""),
 ] + tail(["'Agents need broad rights to be useful.' They need the right rights.", "'A secret key in code is fine if the repo is private.' Use a secrets manager.", "'Confirmation slows everything.' Apply it to high-impact actions only."],
          ("List every tool an agent can call and justify each one.", ""), ["Dedicated identities and scoped tools.", "Confirmation for high-impact actions.", "Authenticate, authorise, log and rate-limit model APIs."],
          [("Where should an agent's API tokens be stored?", ["In a secrets manager with short lifetimes", "Hard-coded in the agent's source code", "In a shared spreadsheet for the team", "In the system prompt for easy access"], 0,
            ["Correct.", "Leaks with the code.", "Uncontrolled.", "Prompts can leak."]),
           ("An agent only needs to read tickets and add comments. Which permission is excessive?", ["Deleting user accounts", "Reading ticket text", "Adding ticket comments", "Viewing ticket status"], 0,
            ["Correct.", "Needed.", "Needed.", "Reasonable for its task."]),
           ("Why log every agent tool call with parameters?", ["To investigate and attribute actions later", "To make the agent respond more quickly", "To train users on prompt writing", "To reduce the model's token usage"], 0,
            ["Correct.", "Logging doesn't speed it up.", "Training users isn't what tool-call logs are for.", "Logging records actions; it doesn't change token use."]),
           ("A model API should be reachable:", ["Only from approved clients and networks", "From any device on the corporate LAN", "From the internet without authentication", "Only through a shared admin laptop"], 0,
            ["Correct.", "Too broad.", "Dangerous.", "Single point of failure; poor accountability."]),
           ("Zero trust applied to AI APIs means:", ["Verify every request's identity and context", "Trust requests from inside the network", "Allow all requests from known IP ranges", "Skip checks for internal agents"], 0,
            ["Correct.", "The opposite of zero trust.", "Location isn't trust.", "Agents need checks too."])]))

L3 = mk(M, 3, ["2.4"], "Encryption in transit, at rest and in use", SRC,
 head("Protecting AI data in every state", ["Training data, prompts, embeddings and model weights all move, sit in storage and get processed in memory. Each state needs its own protection."],
      ("Know which control covers in transit, at rest and in use.", ""),
      ["Match encryption controls to data states", "Explain confidential computing for data in use", "Identify AI-specific data to encrypt"],
      ("Classic: protect data while the model processes it on shared hardware = trusted execution environment (data in use).", "")) + [
  S("concept", "Conceptual explanation", "Three states", [
    T(["State", "AI examples", "Control"], ["In transit", "Prompts to a model API; data to a training cluster", "TLS, mutual TLS, VPN"], ["At rest", "Training sets, vector stores, weights, logs", "Storage encryption with managed keys"],
      ["In use", "Data and weights in memory during training or inference", "Confidential computing / trusted execution environments"]),
    C("must", "Encryption at rest doesn't protect data being processed; that's in-use protection.", "")], ""),
  S("technical", "Technical explanation", "Keys and scope", [
    UL("Use a key management service; separate keys per environment.", "Restrict who can use keys, not just who can read files.", "Encrypt logs that contain prompts and responses.",
       "Remember backups and snapshots of vector stores and datasets."),
    C("tip", "Losing control of keys undoes encryption; protect and rotate them.", "")], ""),
  S("example", "Real-world example", "Healthcare inference", [
    DEMO(("Need", "Run a diagnosis-support model on patient data in a shared cloud."), ("Transit", "Mutual TLS between the app and the inference service."),
         ("Rest", "Encrypted storage for inputs and logs, with customer-managed keys."), ("In use", "Inference runs inside a confidential-computing enclave.")), C("compare", "Three states, three controls.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which control protects sensitive features while a model processes them in memory on a shared host?", ["A trusted execution environment", "TLS to the API gateway", "Disk encryption on volumes", "Classification labels on files"], 0,
        ["Correct. Protects data in use.", "Protects data in transit.", "Protects data at rest.", "Labels don't protect data."], "Data in use.",
        [("Prompt and response logs contain customer data. Which control applies to them at rest?", ["Encrypted storage with managed keys", "A higher token limit per request", "A prompt template for each user", "Mutual TLS between services"], 0,
          ["Correct.", "Unrelated to storage.", "Unrelated to storage.", "Protects transit, not stored logs."])])], ""),
 ] + tail(["'TLS protects stored data.' It protects data in transit.", "'Disk encryption protects data in memory.' It doesn't.", "'Encryption alone is enough.' Key management decides its strength."],
          ("Inventory every place AI data lands, including logs and snapshots.", ""), ["Transit: TLS. Rest: storage encryption. Use: TEEs.", "Manage and restrict keys.", "Don't forget logs and backups."],
          [("Encrypting a vector store's disk protects data:", ["At rest", "In transit", "In use", "In the prompt"], 0,
            ["Correct.", "Network protection is separate.", "Memory protection is separate.", "Not a data state."]),
           ("Mutual TLS between an app and a model service provides:", ["Encryption and authentication of both ends", "Encryption of the model's weights on disk", "Protection of data inside the model's memory", "Removal of personal data from prompts"], 0,
            ["Correct.", "That's at rest.", "That's in use.", "That's redaction."]),
           ("Who should be able to use the key that decrypts training data?", ["Only authorised services and roles", "Every developer in the company", "Any user of the deployed model", "External auditors by default"], 0,
            ["Correct.", "Too broad.", "Users don't need it.", "Grant only when required."]),
           ("Which AI data is MOST often forgotten when encrypting?", ["Logs and snapshots of prompts and data", "The model's public documentation", "The company's AI policy document", "The list of approved AI tools"], 0,
            ["Correct.", "Public anyway.", "Not sensitive data.", "Not sensitive data."]),
           ("Confidential computing mainly protects:", ["Data while it is being processed", "Data while it is backed up to tape", "Data while it crosses the internet", "Data after it has been deleted"], 0,
            ["Correct.", "That's at rest.", "That's in transit.", "Deleted data isn't processed."])]))

L4 = mk(M, 4, ["2.4"], "Masking, redaction and minimization", SRC,
 head("Less data, less risk", ["The safest sensitive data is data you never send to the model. Classification, redaction, masking, anonymization and minimization shrink what can leak."],
      ("Expect scenarios choosing the right data-safety technique.", ""),
      ["Distinguish anonymization, masking, redaction and minimization", "Use classification labels to drive controls", "Choose a technique that keeps data useful"],
      ("Classic: consistent fake values so records still link = pseudonymization (masking).", "")) + [
  S("concept", "Conceptual explanation", "Techniques", [
    T(["Technique", "What it does", "Example"], ["Classification labels", "Mark data sensitivity to drive handling rules", "'Confidential - customer' label blocks upload to public AI"],
      ["Redaction", "Removes sensitive values", "Account numbers cut from a ticket before summarising"], ["Masking / pseudonymization", "Replaces values with consistent substitutes", "Customer names become CUST-001, CUST-002"],
      ["Anonymization", "Removes the ability to identify people at all", "Aggregated statistics with identifiers removed"], ["Minimization", "Collect and use only what's needed", "Five fields instead of 60"]),
    C("must", "Pseudonymized data can often be re-identified; true anonymization is harder.", "")], ""),
  S("technical", "Technical explanation", "Choosing well", [
    UL("Need to link records? Use consistent masking, and protect the mapping table.", "Need no identity at all? Anonymize, and test for re-identification.", "Sending to an external model? Redact or mask before it leaves.",
       "Building a dataset? Minimize fields first; it reduces every later risk."),
    C("tip", "Apply data-safety steps automatically in the pipeline or gateway, not by asking users to remember.", "")], ""),
  S("example", "Real-world example", "Summarising incident tickets externally", [
    DEMO(("Policy", "Tickets labelled Confidential can't go to external services unchanged."), ("Pipeline", "Names masked consistently; account and card numbers redacted."),
         ("Model", "External LLM summarises the masked tickets."), ("Return", "Mapping table re-inserts names inside the company only.")), C("compare", "Masking kept the summary useful; redaction removed what wasn't needed.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A test dataset must hide real customer names but keep each customer's records linked. Which technique fits BEST?", ["Consistent masking (pseudonymization)", "Full redaction of every name field", "Encryption of the dataset in transit", "Watermarking every record in the set"], 0,
        ["Correct.", "Breaks the links between records.", "Doesn't hide names from users of the data.", "Marks data; doesn't hide names."], "Hidden but linked.",
        [("Training a model on 5 needed fields instead of the full 60-field record is:", ["Data minimization", "Data augmentation", "Data provenance", "Data watermarking"], 0,
          ["Correct.", "Adds data.", "Records origin.", "Marks content."])])], ""),
 ] + tail(["'Masked data is anonymous.' It can often be re-identified.", "'Redaction keeps data useful for linking.' It removes the values.", "'Users will remember to remove secrets.' Automate it."],
          ("Protect the masking map like the original data.", ""), ["Classify, redact, mask, anonymize, minimize.", "Pick the technique that keeps needed utility.", "Automate in pipelines and gateways."],
          [("Removing account numbers from a ticket before an LLM summarises it is:", ["Redaction", "Augmentation", "Quantization", "Federation"], 0,
            ["Correct.", "Adds data rather than removing it.", "Compresses a model.", "A training approach."]),
           ("What drives automated handling rules for sensitive documents?", ["Classification labels", "Model temperature", "Token limits", "Embedding size"], 0,
            ["Correct.", "Controls output randomness.", "Control request size.", "A model detail."]),
           ("Why protect the mapping table used for pseudonymization?", ["It can reverse the masking", "It speeds up the model", "It contains the model weights", "It stores the system prompt"], 0,
            ["Correct.", "Not its function.", "It doesn't.", "It doesn't."]),
           ("Which technique aims to make identification impossible?", ["Anonymization", "Pseudonymization", "Classification", "Tokenization for prompts"], 0,
            ["Correct.", "Reversible with the map.", "Only labels data.", "Splits text for the model; doesn't anonymize."]),
           ("Where should redaction for an external AI service happen?", ["Automatically in the pipeline or gateway", "Only when a user remembers to do it", "After the model has replied", "Inside the external provider's model"], 0,
            ["Correct.", "Unreliable.", "Too late; data already left.", "Outside your control."])], "Module 5 complete."))

LESSONS = [L1, L2, L3, L4]
