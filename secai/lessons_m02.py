from sailib import *

SRC = ["CompTIA SecAI+ CY0-001 exam objectives (1.2, 1.3)", "NIST AI 100-1, AI Risk Management Framework (life cycle and data characteristics)", "Data provenance and C2PA content credentials (overview)"]
M = "m02"

L1 = mk(M, 1, ["1.2"], "Data quality: cleansing, lineage and provenance", SRC,
 head("A model is only as trustworthy as its data", ["If attackers can change training data, or nobody knows where it came from, nobody can trust the model built on it. Data processing practices are the first line of AI security."],
      ("Expect scenarios about verifying where data came from and whether it was changed.", ""),
      ["Explain cleansing, verification and integrity checks", "Distinguish lineage from provenance", "Choose data practices that support trust and audit"],
      ("Classic: 'where did this data originate' = provenance; 'every step it went through' = lineage.", "")) + [
  S("concept", "Conceptual explanation", "Processing steps", [
    T(["Practice", "Purpose"], ["Cleansing", "Remove duplicates, errors and corrupt records"], ["Verification", "Check data matches expected format, ranges and sources"],
      ["Integrity", "Detect unauthorised changes (hashes, signatures, access control)"], ["Lineage", "Record each transformation from source to training set"], ["Provenance", "Record the origin and ownership of the data"]),
    C("must", "Lineage and provenance make poisoning easier to detect and investigate.", "")], ""),
  S("technical", "Technical explanation", "Practical controls", [
    UL("Hash datasets at each stage and store hashes separately.", "Restrict write access to training data stores.", "Log who imported, changed or approved data.",
       "Keep dataset versions so a model can be traced to the exact data it learned from."),
    C("tip", "If you can't say which data version trained a model, you can't investigate it properly.", "")], ""),
  S("example", "Real-world example", "Tracing a bad model", [
    DEMO(("Symptom", "A new spam model lets one campaign through."), ("Lineage", "Records show a feedback dataset was merged last week."),
         ("Provenance", "That feedback came from a public reporting form with no verification."), ("Fix", "Remove the batch, require verified sources and retrain from the last good version.")),
    C("compare", "Lineage answers 'what happened'; provenance answers 'where from'.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "An auditor asks which source systems a training dataset originally came from and who owned them. Which record answers this?", ["Data provenance", "Data augmentation log", "Model card output section", "Inference latency report"], 0,
        ["Correct. Provenance covers origin and ownership.", "Augmentation logs show synthetic additions, not origin.", "Model cards describe the model, usually at a high level.", "Latency has nothing to do with data origin."], "Origin.",
        [("Which control BEST detects unauthorised changes to a stored training set?", ["Comparing dataset hashes with recorded values", "Increasing the number of training epochs", "Lowering the model's temperature setting", "Adding more examples to each prompt"], 0,
          ["Correct.", "Training settings don't detect tampering.", "Temperature affects output randomness only.", "Prompts don't verify stored data."])])], ""),
 ] + tail(["'Cleansing is only about accuracy.' It also removes suspicious or corrupt records.", "'Lineage and provenance are the same.' One tracks steps, the other origin.", "'Data in our own bucket is trustworthy.' Access and change control still matter."],
          ("Version every dataset used for training.", ""), ["Cleanse, verify, protect integrity.", "Lineage = transformations; provenance = origin.", "Hashes, access control and logs support both."],
          [("Which practice removes duplicate and corrupt records before training?", ["Data cleansing", "Data watermarking", "Model quantization", "Prompt templating"], 0,
            ["Correct.", "Watermarking marks content; it doesn't clean it.", "Quantization shrinks a model.", "Templates structure prompts."]),
           ("Why keep versions of each training dataset?", ["To trace a model to the exact data it learned from", "To make the model respond faster to prompts", "To reduce how many tokens each prompt uses", "To hide the data's origin from auditors"], 0,
            ["Correct.", "Versioning doesn't change inference speed.", "Token use depends on prompts, not data versions.", "Versioning supports audit; it doesn't hide anything."]),
           ("Which record shows each transformation applied to data?", ["Lineage", "Provenance", "Watermark", "Embedding"], 0,
            ["Correct.", "Provenance focuses on origin.", "A watermark marks content.", "An embedding is a vector representation."]),
           ("What is the MAIN risk of training on unverified public feedback?", ["Attackers can poison the data", "The model will run out of GPU memory", "The model's software licence will expire", "The data will be too structured to use"], 0,
            ["Correct.", "Memory isn't the main risk.", "Licences aren't affected.", "Structure isn't the concern."]),
           ("Who should be able to change production training data?", ["Only authorised roles, with changes logged", "Anyone who uses the model's outputs daily", "Any developer with access to the code repository", "External data partners, without further review"], 0,
            ["Correct.", "Users shouldn't write training data.", "Broad access invites tampering.", "Unreviewed outside changes are risky."])]))

L2 = mk(M, 2, ["1.2"], "Data types, balancing and augmentation", SRC,
 head("Shaping the data", ["Security datasets are messy: millions of normal events, a handful of attacks, and data in every format from tables to screenshots. How you shape the data decides whether the model can learn anything useful."],
      ("Know structured, semi-structured and unstructured data, and why balancing matters.", ""),
      ["Classify data as structured, semi-structured or unstructured", "Explain class imbalance and balancing", "Describe augmentation and watermarking"],
      ("Classic: JSON logs = semi-structured; a model that never flags the rare class = imbalance.", "")) + [
  S("concept", "Conceptual explanation", "Data types", [
    T(["Type", "Examples"], ["Structured", "Database tables, CSV with fixed columns"], ["Semi-structured", "JSON or XML logs, email headers"], ["Unstructured", "Free text, PDFs, images, audio"]),
    C("must", "Most security telemetry is semi-structured; most documents are unstructured.", "")], ""),
  S("technical", "Technical explanation", "Balancing, augmentation and watermarking", [
    UL("Imbalance: if 99.9% of events are benign, a model can score 99.9% accuracy by never flagging anything.", "Balancing: resample or weight classes so the rare class counts.",
       "Augmentation: add realistic variations or synthetic samples to enrich rare classes.", "Watermarking: embed a mark in content (or a model's output) to show origin or detect misuse."),
    C("tip", "Judge imbalanced models with precision and recall, not accuracy alone.", "")], ""),
  S("example", "Real-world example", "The useless 99.9%", [
    DEMO(("Result", "A fraud model reports 99.9% accuracy."), ("Check", "Recall on fraud is 0%: it never flags fraud."),
         ("Fix", "Weight the fraud class and add augmented fraud examples."), ("Outcome", "Accuracy drops slightly; fraud recall rises to 82%.")), C("compare", "Accuracy can hide failure on rare classes.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Firewall logs exported as JSON with nested fields are BEST classified as:", ["Semi-structured data", "Structured data", "Unstructured data", "Synthetic data"], 0,
        ["Correct. Tagged fields without a fixed table schema.", "Structured data fits fixed rows and columns.", "Unstructured data has no tags or schema.", "Synthetic data is generated, not exported."], "Tags but no fixed table.",
        [("A model scores 99% accuracy but misses every attack. What is MOST likely?", ["Class imbalance in the training data", "Too much data provenance recorded", "An overly strict prompt template", "Encryption of the training files"], 0,
          ["Correct.", "Provenance doesn't cause this.", "Templates don't affect a classifier like this.", "Encryption doesn't change learning."])])], ""),
 ] + tail(["'High accuracy means a good model.' Check the rare class.", "'Augmented data is fake, so it's useless.' Realistic variations help.", "'Watermarks prevent copying.' They help show origin or detect misuse."],
          ("Report precision and recall for each class.", ""), ["Structured, semi-structured, unstructured.", "Balance rare classes.", "Augment carefully; watermark to show origin."],
          [("A folder of scanned contracts is:", ["Unstructured data", "Structured data", "Semi-structured data", "Relational data"], 0,
            ["Correct.", "No fixed rows and columns.", "No tags or keys.", "Not tables."]),
           ("What does balancing a dataset do?", ["Gives rare classes enough weight to be learned", "Encrypts each record in the dataset", "Removes all records older than a year", "Converts images into plain text"], 0,
            ["Correct.", "That's a protection control.", "That's retention.", "That's extraction."]),
           ("Which metric BEST shows if a fraud model catches fraud?", ["Recall on the fraud class", "Overall accuracy", "Model file size", "Number of epochs"], 0,
            ["Correct.", "Can be misleading with imbalance.", "Unrelated to detection.", "A training setting."]),
           ("Data augmentation means:", ["Adding realistic variations or synthetic samples", "Deleting rare records to simplify and speed up training", "Encrypting data while it is being processed in memory", "Replacing names with placeholder values"], 0,
            ["Correct.", "The opposite.", "That's confidential computing.", "That's masking."]),
           ("Why might a company watermark AI-generated images it publishes?", ["To show they came from its system", "To make the images load faster on its website", "To shrink the model that generated them", "To block prompt injection attacks"], 0,
            ["Correct.", "Watermarks don't affect speed.", "Unrelated to model size.", "A different control."])]))

L3 = mk(M, 3, ["1.2"], "RAG, embeddings and vector stores", SRC,
 head("Giving models your documents", ["Retrieval-augmented generation (RAG) lets a model answer from your own documents without retraining. It also creates a new data store to secure: the vector database."],
      ("Know what embeddings and vector stores are, and the access risks of RAG.", ""),
      ["Explain RAG step by step", "Describe embeddings and vector storage", "Identify RAG data security risks"],
      ("Classic: users get answers from documents they can't open = retrieval ignores permissions.", "")) + [
  S("concept", "Conceptual explanation", "How RAG works", [
    UL("Documents are split into chunks.", "Each chunk is turned into an embedding: a list of numbers capturing meaning.", "Embeddings are stored in a vector database.",
       "A user's question is embedded, similar chunks are retrieved and added to the prompt.", "The model answers using the retrieved text."),
    C("must", "Embeddings can leak information about the original text; protect the vector store like the source data.", "")], ""),
  S("technical", "Technical explanation", "Securing RAG", [
    T(["Risk", "Control"], ["Users see content they shouldn't", "Filter retrieval by the user's permissions (document ACLs)"], ["Poisoned documents", "Control who can add content; review sources"],
      ["Injected instructions in documents", "Treat retrieved text as data; restrict tool actions"], ["Stale or deleted content returned", "Sync deletions and re-index regularly"]),
    C("tip", "The retriever is an access control point. Enforce permissions there, not in the prompt.", "")], ""),
  S("example", "Real-world example", "The HR chatbot", [
    DEMO(("Setup", "All HR documents are embedded into one vector store."), ("Problem", "A staff member asks about pay and gets a summary of executive salaries."),
         ("Cause", "Retrieval returned chunks without checking the user's access."), ("Fix", "Store document ACLs with each chunk and filter by user at query time.")), C("compare", "Prompt rules can be bypassed; permission filters can't be talked around.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "In a RAG system, what is stored in the vector database?", ["Embeddings of document chunks", "The language model's training weights", "User passwords for the chatbot app", "The system prompt text only"], 0,
        ["Correct.", "Weights live in the model, not the vector store.", "Credentials belong in an identity system.", "The prompt is configuration, not the store's content."], "Numbers that capture meaning.",
        [("Where should RAG enforce document permissions?", ["At retrieval, before chunks reach the prompt", "In the system prompt as an instruction", "In the model's fine-tuning data", "In the user's browser settings"], 0,
          ["Correct.", "Prompts can be bypassed.", "Tuning doesn't enforce access.", "Client settings aren't trusted."])])], ""),
 ] + tail(["'RAG retrains the model.' It retrieves at query time.", "'Embeddings are anonymous.' They can reveal source content.", "'A system prompt can keep secrets safe.' Enforce access in retrieval."],
          ("Delete from the vector store when the source document is deleted.", ""), ["Chunk, embed, store, retrieve, answer.", "Protect the vector store.", "Filter by permissions at retrieval."],
          [("What is an embedding?", ["A numeric vector representing meaning", "An encrypted copy of the original document", "A watermark hidden inside a generated image", "A firewall rule for model APIs"], 0,
            ["Correct.", "Embeddings aren't encryption.", "A watermark is different.", "Not a network control."]),
           ("Why can RAG answers include outdated policy text?", ["Deleted or replaced documents remain indexed", "The model's temperature is set too low", "The user's prompt was too short", "The vector store is encrypted at rest"], 0,
            ["Correct.", "Temperature doesn't add old content.", "Prompt length isn't the cause.", "Encryption doesn't cause staleness."]),
           ("A document in the store contains hidden instructions to the model. What should the design assume?", ["Retrieved text is data and may be hostile", "Retrieved text is always trusted", "Only user prompts can contain instructions", "Hidden text is ignored by all models"], 0,
            ["Correct.", "Unsafe assumption.", "Documents can carry injections.", "Models may follow it."]),
           ("Which control limits poisoning of a RAG knowledge base?", ["Restricting and reviewing who can add content", "Raising the model's context window size", "Lowering the per-user query rate limit", "Switching to a larger, more capable model"], 0,
            ["Correct.", "Bigger context doesn't vet content.", "Rate limits don't vet content.", "Model size doesn't help."]),
           ("Compared with fine-tuning, RAG:", ["Adds knowledge at query time without retraining", "Permanently changes the model's weights", "Requires no document storage at all", "Removes the need for access control"], 0,
            ["Correct.", "That's fine-tuning.", "It needs a store.", "It increases the need."])]))

L4 = mk(M, 4, ["1.3"], "Security across the AI life cycle", SRC,
 head("Security at every stage", ["AI systems pass through stages from business idea to retirement. Each stage has its own security questions, and skipping one usually shows up later as an incident."],
      ("Expect 'which stage' questions and human-in-the-loop scenarios.", ""),
      ["List the AI life-cycle stages", "Match security activities to stages", "Explain human-centric design: human-in-the-loop and oversight"],
      ("Classic: a model degrading months after launch = monitoring and maintenance.", "")) + [
  S("concept", "Conceptual explanation", "Stages and questions", [
    T(["Stage", "Security question"], ["Business use case", "Is AI appropriate and aligned with objectives and risk appetite?"], ["Data collection", "Is the data trustworthy, authentic and lawfully obtained?"],
      ["Data preparation", "Is it clean, labelled correctly and protected?"], ["Model development / selection", "Is the model or base model from a trusted source?"], ["Evaluation and validation", "Does it meet accuracy, safety and fairness thresholds?"],
      ["Deployment", "Are access, gateway and logging controls in place?"], ["Monitoring and maintenance", "Is drift, abuse or cost being watched?"], ["Feedback and iteration", "Are changes reviewed before retraining?"]),
    C("must", "Security isn't a final gate; it's part of every stage.", "")], ""),
  S("technical", "Technical explanation", "Human-centric design", [
    UL("Human-in-the-loop: a person approves before an action takes effect.", "Human-on-the-loop / oversight: people supervise and can intervene.", "Clear escalation paths when the model is unsure.",
       "Users should know when they're interacting with AI and how to challenge a decision."),
    C("tip", "Use stronger human control for high-impact, hard-to-reverse actions.", "")], ""),
  S("example", "Real-world example", "Automated account lockout", [
    DEMO(("Plan", "An AI tool will disable accounts it judges compromised."), ("Evaluation", "Testing shows 4% false positives on executives' travel logins."),
         ("Decision", "Deploy with human approval for disables during the first quarter."), ("Monitoring", "Track false positives weekly; reduce oversight only when they fall.")), C("compare", "Oversight level follows impact and confidence.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A model's precision falls six months after launch because attacker behaviour changed. Which stage should catch this?", ["Monitoring and maintenance", "Business use case definition", "Initial data collection", "Model selection"], 0,
        ["Correct.", "Too early to see future change.", "Happens before training.", "Happens before deployment."], "After launch.",
        [("Requiring a person to approve each automated account block is:", ["Human-in-the-loop", "Model pruning", "Data augmentation", "Federated evaluation"], 0,
          ["Correct.", "A model compression technique.", "A data technique.", "Not a standard oversight term."])])], ""),
 ] + tail(["'Security starts at deployment.' It starts with the use case.", "'Once validated, a model stays good.' Drift happens.", "'Human oversight means no automation.' It means appropriate checks."],
          ("Match oversight to impact: the harder an action is to undo, the more human control.", ""), ["Use case → data → prep → model → evaluation → deployment → monitoring → feedback.", "Human-in-the-loop for high-impact actions."],
          [("Checking that training data came from authentic sources belongs to:", ["Data collection", "Deployment", "Feedback and iteration", "Business use case"], 0,
            ["Correct.", "Too late.", "Later stage.", "Earlier, strategic stage."]),
           ("Testing a model on held-out data before release belongs to:", ["Evaluation and validation", "Monitoring", "Data collection", "Use case review"], 0,
            ["Correct.", "After release.", "Before training.", "Strategic stage."]),
           ("Which action MOST needs human-in-the-loop control?", ["Automatically deleting user mailboxes", "Suggesting a ticket category", "Drafting a meeting summary", "Recommending a knowledge article"], 0,
            ["Correct. High impact and hard to reverse.", "Low impact.", "Low impact.", "Low impact."]),
           ("User feedback is used to retrain a model. What should happen first?", ["Review and validate the feedback", "Retrain immediately on all of the feedback", "Delete the older training data first", "Raise the model's temperature setting"], 0,
            ["Correct. Feedback can be poisoned.", "Unreviewed feedback can carry poisoned labels.", "Old data is still useful; deleting it loses history.", "Temperature affects output randomness, not training quality."]),
           ("Which stage decides whether AI is appropriate at all?", ["Business use case", "Data preparation", "Deployment", "Monitoring"], 0,
            ["Correct.", "Later.", "Later.", "Later."])], "Module 2 complete."))

LESSONS = [L1, L2, L3, L4]
