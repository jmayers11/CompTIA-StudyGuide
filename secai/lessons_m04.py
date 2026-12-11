from sailib import *

SRC = ["CompTIA SecAI+ CY0-001 exam objectives (2.2)", "OWASP Top 10 for LLM Applications (2025) mitigations (overview)", "NIST AI 600-1, Generative AI Profile (overview)"]
M = "m04"; O = ["2.2"]

L1 = mk(M, 1, O, "Model controls and guardrails", SRC,
 head("Controls close to the model", ["Some controls sit with the model itself: evaluating it before release, adding guardrails that check inputs and outputs, and constraining what it's asked to do. They're the inner ring of defence."],
      ("Expect scenarios asking which model-level control fits a requirement.", ""),
      ["Explain model evaluation as a control", "Describe input and output guardrails", "Recognise the limits of guardrails"],
      ("Classic: block the model from returning credit card numbers = output guardrail.", "")) + [
  S("concept", "Conceptual explanation", "Model-level controls", [
    T(["Control", "What it does"], ["Model evaluation", "Tests accuracy, safety and misuse resistance before and after changes"], ["Input guardrail", "Checks prompts for disallowed topics, injection patterns or sensitive data"],
      ["Output guardrail", "Checks responses for sensitive data, unsafe content or policy violations"], ["Prompt template", "Wraps user input in fixed instructions and format"]),
    C("must", "Guardrails reduce risk; they don't make a model safe on their own.", "")], ""),
  S("technical", "Technical explanation", "How guardrails work", [
    UL("Rule-based filters: patterns such as card numbers or keywords.", "Classifier-based filters: a second model scores content for harm or injection.",
       "Policy checks: compare requests against allowed topics or actions.", "Actions: block, redact, rewrite, or route to a human."),
    C("tip", "Layer guardrails with access control and least-privilege tools, so a bypass has limited impact.", "")], ""),
  S("example", "Real-world example", "Support bot leaking data", [
    DEMO(("Problem", "A support bot sometimes repeats customers' card numbers from ticket history."), ("Input side", "Redact card patterns from tickets before they reach the prompt."),
         ("Output side", "Block or mask any card-like number in responses."), ("Evaluation", "Run a test set of 200 tricky prompts before and after the change.")),
    C("compare", "Input guardrails stop data going in; output guardrails stop it coming out.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A chatbot must never return employee home addresses, even if they appear in retrieved documents. Which control acts LAST before the user sees them?", ["An output guardrail that detects and masks addresses", "A system prompt asking the model to be careful", "A higher temperature for more varied answers", "A rate limit on the chatbot's API endpoint"], 0,
        ["Correct.", "Instructions can be ignored or bypassed.", "Randomness doesn't remove data.", "Limits volume, not content."], "Last step before the user.",
        [("Why evaluate a model again after every update?", ["Changes can reduce accuracy or weaken safety", "Evaluations renew the model's licence", "Updates always delete the guardrails", "Regulators require daily evaluations"], 0,
          ["Correct.", "Licensing isn't involved.", "Not always, but they can weaken them.", "No such general rule."])])], ""),
 ] + tail(["'Guardrails make bypass impossible.' Determined users can find gaps.", "'Only inputs need checking.' Outputs can leak data too.", "'A model tested once stays tested.' Re-evaluate after changes."],
          ("Combine guardrails with least privilege and monitoring.", ""), ["Evaluation, input and output guardrails, templates.", "Block, redact, rewrite or escalate.", "Guardrails are one layer."],
          [("Which control checks prompts BEFORE they reach the model?", ["An input guardrail", "An output guardrail", "A monthly cost alert threshold", "A published model card"], 0,
            ["Correct.", "Checks responses afterwards.", "Watches spending, not content.", "Documents the model; doesn't filter."]),
           ("A second model scores each response for harmful content. This is a:", ["Classifier-based guardrail", "Rule-based keyword filter list", "Prompt template with delimiters", "Federated learning model"], 0,
            ["Correct.", "Rules use fixed patterns, not a model.", "Templates structure input.", "A training approach."]),
           ("When a guardrail flags a borderline request, a reasonable action is:", ["Route it to a human for review", "Silently disable the guardrail for that user", "Raise the model's temperature for that request", "Delete the user's account straight away"], 0,
            ["Correct.", "Removes protection.", "Doesn't resolve the decision.", "Disproportionate."]),
           ("Why combine guardrails with least-privilege tool access?", ["A bypass then has limited impact", "Guardrails stop working without it", "It makes the model respond faster", "It removes the need for logging"], 0,
            ["Correct.", "They work independently.", "Not about speed.", "Logging is still needed."]),
           ("What is model evaluation as a security control?", ["Testing accuracy and misuse resistance before release", "Encrypting the model's weight files on the server disk", "Counting the tokens used by each client request", "Assigning roles to the people who use the model"], 0,
            ["Correct.", "That's data protection.", "That's usage monitoring.", "That's access control."])]))

L2 = mk(M, 2, O, "Gateway controls: prompt firewalls and limits", SRC,
 head("Controls at the front door", ["Most AI services are reached through an API or gateway. That's where you can inspect prompts, enforce limits and decide who may connect, before anything reaches the model."],
      ("Know prompt firewalls, rate limits, token limits, input quotas, modality limits and endpoint access controls.", ""),
      ["Describe a prompt firewall", "Compare rate, token and input quota limits", "Apply modality limits and endpoint access controls"],
      ("Classic: cost spike from very long prompts = token limits; abuse from one client = rate limits.", "")) + [
  S("concept", "Conceptual explanation", "Gateway controls", [
    T(["Control", "Limits"], ["Prompt firewall", "Inspects prompts and responses for injection, secrets and policy violations"], ["Rate limit", "Requests per client per time period"],
      ["Token limit", "Maximum input and output tokens per request"], ["Input quota", "Size and number of inputs (files, characters) per request or per day"],
      ["Modality limit", "Which input types are allowed (text, images, audio, files)"], ["Endpoint access control", "Who and what can reach the API (auth, network rules)"]),
    C("must", "Gateway controls apply to every model behind them, so they're efficient to manage.", "")], ""),
  S("technical", "Technical explanation", "Why each matters", [
    UL("Rate limits slow scraping, extraction attempts and floods.", "Token limits cap cost and reduce room for long injection payloads.", "Modality limits block risky types such as images carrying hidden text where they aren't needed.",
       "Endpoint access controls stop unknown clients reaching internal models."),
    C("tip", "Set limits per client identity, not just per IP, so shared networks don't hide abuse.", "")], ""),
  S("example", "Real-world example", "Public assistant abuse", [
    DEMO(("Event", "One API key sends 80,000 queries in a night, systematically varying inputs."), ("Rate limit", "Caps it at 500 per hour; the pattern triggers an alert."),
         ("Token limit", "Stops 20,000-token prompts that were inflating cost."), ("Access", "Key revoked; client must re-register with verified identity.")), C("compare", "Rate = how often; tokens = how big.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "An internal summariser only needs text, but users are uploading images that sometimes carry hidden instructions. Which gateway control fits BEST?", ["A modality limit allowing text input only", "A higher token limit for each request", "A longer data retention period", "Fine-tuning the model on more images"], 0,
        ["Correct.", "Size isn't the problem.", "Retention doesn't block inputs.", "Increases exposure instead of reducing it."], "Which input types are needed?",
        [("Which control BEST slows an attempt to copy a model through millions of queries?", ["Per-client rate limits with alerting", "A prompt template for the output", "Watermarking of training data", "Quantizing the deployed model"], 0,
          ["Correct.", "Doesn't limit volume.", "Doesn't stop querying.", "Doesn't limit access."])])], ""),
 ] + tail(["'Rate limits only protect cost.' They also slow extraction and abuse.", "'IP-based limits are enough.' Use client identities.", "'All modalities should be allowed by default.' Allow only what's needed."],
          ("Log every block decision for tuning and investigations.", ""), ["Prompt firewall, rate, token and input quota limits.", "Modality limits, endpoint access control.", "Set limits per identity."],
          [("Which control caps the size of a single request?", ["Token limit", "Rate limit", "Endpoint access control list", "Model card"], 0,
            ["Correct.", "Caps frequency, not size.", "Controls who connects.", "Documentation."]),
           ("A prompt firewall can:", ["Block prompts containing secrets or injection patterns", "Retrain the model automatically on every blocked prompt", "Encrypt data while the model is processing it in memory", "Assign roles and permissions to model developers"], 0,
            ["Correct.", "Not its job.", "That's confidential computing.", "That's IAM."]),
           ("Unknown devices on the guest network can call an internal LLM API. What's missing?", ["Endpoint access control", "A larger context window for prompts", "Watermarking of all model output", "Augmentation of the training data"], 0,
            ["Correct.", "About input size.", "Marks output only.", "A training technique."]),
           ("Limiting each user to 20 file uploads per day is a:", ["Input quota", "Sampling temperature setting", "Guardrail regression test", "Pre-release model evaluation"], 0,
            ["Correct.", "Controls randomness.", "Validation activity.", "Quality testing."]),
           ("Why apply limits per API key rather than per IP?", ["Many users can share one IP address", "IP addresses can't be logged", "API keys are always encrypted", "Firewalls can't read IPs"], 0,
            ["Correct.", "They can be logged.", "Not the reason.", "They can."])]))

L3 = mk(M, 3, O, "Prompt templates and output handling", SRC,
 head("Structure in, safety out", ["Two places where many AI apps go wrong: letting users write the whole prompt, and trusting whatever the model returns. Templates fix the first; careful output handling fixes the second."],
      ("Expect scenarios where model output is used by another system.", ""),
      ["Design prompt templates that separate instructions from data", "Treat model output as untrusted", "Validate structured output before use"],
      ("Classic: model output inserted into a web page or command = improper output handling.", "")) + [
  S("concept", "Conceptual explanation", "Templates", [
    UL("Fixed instructions set by the app, not the user.", "User input placed in a clearly delimited slot.", "Required output format (for example JSON with set fields).",
       "Scope limits: what topics and actions are allowed."),
    C("must", "Templates narrow the task; they don't stop injection by themselves.", "")], ""),
  S("technical", "Technical explanation", "Output handling", [
    T(["If output goes to...", "Then..."], ["A web page", "Encode it so it can't run as script"], ["A database query", "Use parameterised queries, never string building"],
      ["A shell or API call", "Validate against an allow-list of actions and arguments"], ["A person making a decision", "Show confidence and sources; allow challenge"]),
    C("tip", "Parse structured output with a strict schema and reject anything that doesn't match.", "")], ""),
  S("example", "Real-world example", "Ticket bot writes to a database", [
    LOG(["template: 'Classify the ticket between <t> tags. Reply as JSON: {\"category\": one of [billing, access, hardware]}'", "model output: {\"category\": \"access'); DROP TABLE tickets;--\"}",
         "validator: category not in allow-list -> rejected, logged, routed to analyst"]),
    C("compare", "The schema and allow-list stopped bad output; the template alone didn't.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "An LLM's answer is inserted directly into an internal web page and a user's browser runs a script from it. What is the BEST fix?", ["Encode model output before rendering it", "Ask the model not to produce scripts", "Raise the model's temperature setting", "Use a larger, more capable model"], 0,
        ["Correct.", "Instructions aren't enforcement.", "Randomness doesn't prevent scripts.", "Any model can produce this."], "Treat output as untrusted.",
        [("What should a prompt template do with user input?", ["Place it in a delimited slot, separate from instructions", "Merge it directly into the system instructions", "Translate it into another language first", "Encrypt it so the model can't read it"], 0,
          ["Correct.", "Mixing invites injection.", "Not a security step.", "The model must read it."])])], ""),
 ] + tail(["'If the model wrote it, it's safe.' Output is untrusted input.", "'Templates stop injection.' They reduce it.", "'JSON output is always valid.' Validate against a schema."],
          ("Every downstream system should validate model output as if a stranger wrote it.", ""), ["Templates separate instructions from data.", "Encode, parameterise, allow-list.", "Validate structured output."],
          [("Model output used in a database query should be:", ["Passed as a parameter, never concatenated", "Concatenated into the SQL string", "Trusted because it came from the model", "Stored without any checks"], 0,
            ["Correct.", "Enables injection.", "Unsafe.", "Unsafe."]),
           ("A strict JSON schema for model output helps by:", ["Rejecting malformed or unexpected values", "Making the model generate its answers faster", "Encrypting each response while it's in transit", "Reducing how much training data the model needs"], 0,
            ["Correct.", "Validation adds a check; it doesn't speed the model up.", "Encryption in transit is TLS's job, not a schema's.", "Schemas check output; they don't change training needs."]),
           ("An agent's suggested shell command should be:", ["Checked against an allow-list before running", "Run immediately with administrator rights", "Run only if the command looks short and simple", "Emailed to all staff for approval before it runs"], 0,
            ["Correct.", "Dangerous.", "Length isn't safety.", "Impractical and insecure."]),
           ("Which statement about prompt templates is TRUE?", ["They narrow scope but don't stop all injection", "They remove the need for any output validation", "They encrypt the user's input before the model sees it", "They prevent hallucinations completely in every case"], 0,
            ["Correct.", "Output still needs validating.", "Templates structure text; they don't encrypt it.", "Templates can reduce but never eliminate hallucinations."]),
           ("When AI output informs a person's decision, the app should show:", ["Confidence and sources so it can be checked", "Only the final answer, without detail", "The full system prompt to the user", "Nothing until the model is retrained"], 0,
            ["Correct.", "Hides uncertainty.", "May leak secrets.", "Impractical."])]))

L4 = mk(M, 4, O, "Testing and validating guardrails", SRC,
 head("Trust, but test", ["A guardrail that's never tested is a guess. Teams need repeatable tests, including deliberate bypass attempts, before release and after every change."],
      ("Expect: 'What should happen before release?' with guardrails just added.", ""),
      ["Build a guardrail test set", "Measure false positives and false negatives", "Run regression tests after changes"],
      ("Classic: added guardrails, release tomorrow = test with adversarial prompts and record results.", "")) + [
  S("concept", "Conceptual explanation", "What to test", [
    UL("Should-block cases: requests the policy forbids, including disguised versions.", "Should-allow cases: legitimate requests that look similar.", "Data leakage cases: attempts to extract secrets or personal data.",
       "Tool-use cases: attempts to trigger actions the user isn't allowed."),
    C("must", "Test both what should be blocked and what should be allowed.", "")], ""),
  S("technical", "Technical explanation", "Measuring results", [
    T(["Measure", "Meaning"], ["False negative", "A harmful request got through"], ["False positive", "A legitimate request was blocked"], ["Bypass rate", "Share of adversarial prompts that succeeded"], ["Regression", "A previously passing test now fails"]),
    C("tip", "Keep the test set in version control and run it automatically in the deployment pipeline.", "")], ""),
  S("example", "Real-world example", "Pre-release check", [
    DEMO(("Set", "300 test prompts: 150 should-block (including role-play and encoding tricks), 150 should-allow."), ("Run 1", "Bypass rate 9%; false positives 6%."),
         ("Fix", "Tune the classifier threshold and add a rule for encoded text."), ("Run 2", "Bypass rate 2%; false positives 3%. Results recorded; release approved.")), C("compare", "Numbers make the release decision defensible.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A guardrail update blocks 99% of harmful prompts but also blocks 30% of normal customer questions. What is the problem?", ["A high false positive rate", "A high false negative rate", "A low bypass rate", "A regression in latency"], 0,
        ["Correct. Legitimate use is being blocked.", "That would be harmful requests getting through.", "Low bypass is good.", "Latency wasn't measured here."], "Who's being blocked?",
        [("Where should guardrail tests run automatically?", ["In the deployment pipeline before release", "Only on the analyst's laptop once", "In production only after complaints", "In the vendor's marketing materials"], 0,
          ["Correct.", "Not repeatable.", "Too late.", "Not a test."])])], ""),
 ] + tail(["'Blocking more is always safer.' False positives drive users to unsanctioned tools.", "'One test run is enough.' Re-run after every change.", "'Only test obvious attacks.' Include disguised attempts."],
          ("Keep and grow the test set as new bypass techniques appear.", ""), ["Test block and allow cases.", "Measure false positives, false negatives, bypass rate.", "Automate regression tests."],
          [("A harmful prompt gets through a guardrail. This is a:", ["False negative", "False positive", "True negative", "Regression in throughput"], 0,
            ["Correct.", "A wrongly blocked good request.", "Correctly allowed good request.", "Not a detection term."]),
           ("Why include should-allow cases in a guardrail test set?", ["To measure how often legitimate use is blocked", "To make the test set larger for reports", "To train the model on customer data", "To check the API's network latency"], 0,
            ["Correct.", "Size isn't the goal.", "Testing isn't training.", "Different test."]),
           ("A test that passed last month now fails after an update. This is a:", ["Regression", "Hallucination", "Membership inference", "Watermark"], 0,
            ["Correct.", "Model output issue.", "Privacy attack.", "Marking technique."]),
           ("Which belongs in an adversarial test set?", ["Role-play and encoded versions of forbidden requests", "Only polite, plainly worded requests", "Only requests in the developer's language", "Only prompts copied from the user manual"], 0,
            ["Correct.", "Too easy.", "Too narrow.", "Too narrow."]),
           ("Before approving a release, the team should have:", ["Recorded test results against agreed thresholds", "A verbal assurance that guardrails work", "A plan to test after customer complaints", "A larger model than the previous release"], 0,
            ["Correct.", "Not evidence.", "Too late.", "Size doesn't prove safety."])], "Module 4 complete."))

LESSONS = [L1, L2, L3, L4]
