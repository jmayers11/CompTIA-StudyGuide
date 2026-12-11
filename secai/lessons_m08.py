from sailib import *

SRC = ["CompTIA SecAI+ CY0-001 exam objectives (3.1, 3.3)", "Model Context Protocol specification (overview)", "NIST SP 800-218 Secure Software Development Framework (overview)"]
M = "m08"

L1 = mk(M, 1, ["3.1"], "AI tools for security tasks", SRC,
 head("Where AI fits in the toolkit", ["Security teams meet AI in IDE plug-ins, browser and CLI assistants, chatbots, personal assistants and MCP servers that connect models to tools. Each placement suits different tasks and carries different risks."],
      ("Expect: 'Which tool placement fits BEST?' scenarios.", ""),
      ["Compare AI tool placements", "Match tools to security tasks", "Identify the risks each placement adds"],
      ("Classic: security feedback while writing code = IDE plug-in; assistant that queries SIEM and ticketing = MCP server connecting tools.", "")) + [
  S("concept", "Conceptual explanation", "Placements", [
    T(["Tool", "Good for", "Watch out for"], ["IDE plug-in", "Secure-coding hints, linting, code review", "Code sent to external services"], ["Browser plug-in", "Summarising pages, phishing checks", "Broad page and session access"],
      ["CLI assistant", "Explaining and drafting commands", "Running commands without review"], ["Chatbot / personal assistant", "Questions, drafting, summaries", "Sensitive data pasted in"],
      ["MCP server", "Giving assistants structured access to tools and data", "Over-broad tool permissions"]),
    C("must", "Every integration widens what the AI can see and do; scope it.", "")], ""),
  S("technical", "Technical explanation", "Choosing well", [
    UL("Put the tool where the work happens (code in the IDE, alerts in the SOC console).", "Prefer approved, enterprise versions with data controls.", "Give MCP servers and plug-ins least-privilege access.",
       "Keep a person in the loop for actions with impact."),
    C("tip", "Inventory AI plug-ins like any other software; unapproved ones are shadow IT.", "")], ""),
  S("example", "Real-world example", "SOC assistant", [
    DEMO(("Need", "Analysts want to ask questions about alerts without switching tools."), ("Design", "An MCP server exposes read-only SIEM search and ticket lookup."),
         ("Limits", "No write access; queries logged per analyst."), ("Result", "Faster triage without giving the assistant the power to change anything.")), C("compare", "Read-only first; add actions carefully.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Developers want security feedback while they type code, before committing. Which placement fits BEST?", ["An IDE plug-in that flags insecure patterns", "A chatbot on the company intranet", "A monthly AI-generated risk report", "A personal assistant that books review meetings"], 0,
        ["Correct.", "Separate from the coding workflow.", "Far too late for the developer.", "Doesn't analyse code."], "Where is the code written?",
        [("What does an MCP server provide to an AI assistant?", ["Structured access to tools and data sources", "A faster GPU for running the model", "Encryption for the model's weights", "A new training dataset for the model"], 0,
          ["Correct.", "Hardware isn't what MCP provides.", "Not its role.", "Not its role."])])], ""),
 ] + tail(["'All AI plug-ins are the same.' Placement changes risk.", "'Read access is harmless.' It can expose sensitive data.", "'Personal AI tools are fine for work data.' Use approved tools."],
          ("Start integrations read-only and add actions with review.", ""), ["IDE, browser, CLI, chatbot, assistant, MCP.", "Place tools where work happens.", "Scope access; inventory plug-ins."],
          [("Which risk is MOST associated with a browser AI plug-in?", ["It may read pages and sessions it doesn't need", "It always slows the network for everyone", "It can't summarise web content at all", "It requires root access to the server"], 0,
            ["Correct.", "Not generally true.", "Summaries are its main use.", "Browser plug-ins don't need server root."]),
           ("A CLI assistant suggests a command. What should happen before running it?", ["A person reviews what it will do", "It runs immediately with sudo", "It's posted to a public forum first", "The terminal history is deleted"], 0,
            ["Correct.", "Dangerous.", "Unnecessary and risky.", "Destroys an audit trail."]),
           ("Unapproved AI plug-ins found on many laptops are an example of:", ["Shadow IT", "Federated learning across laptops", "Model pruning on endpoints", "Data lineage tracking gaps"], 0,
            ["Correct.", "A training approach.", "A compression technique.", "A data record."]),
           ("Why start an MCP integration read-only?", ["It limits impact if the assistant is misled", "Read-only servers respond more quickly", "Write access is impossible with MCP", "Read-only removes the need for logging"], 0,
            ["Correct.", "Speed isn't the reason.", "MCP can expose write tools.", "Logging is still needed."]),
           ("Which placement BEST suits explaining unfamiliar log lines during triage?", ["An assistant inside the SOC console", "An IDE plug-in for developers", "A browser plug-in for shopping", "A monthly email newsletter"], 0,
            ["Correct.", "Wrong user and workflow.", "Wrong purpose.", "Too slow."])]))

L2 = mk(M, 2, ["3.1"], "Detection use cases: anomalies and patterns", SRC,
 head("What AI is good at in security", ["AI shines at spotting patterns in large data: unusual logins, fraud, odd network flows, risky code. It's weaker at explaining itself and at situations unlike its training data."],
      ("Know the use cases listed in 3.1 and their limits.", ""),
      ["Compare anomaly detection and signature matching", "Describe AI for vulnerability analysis, code quality and fraud", "Recognise limits and the need for validation"],
      ("Classic: login unusual for this user's time, device and location = anomaly detection.", "")) + [
  S("concept", "Conceptual explanation", "Use cases", [
    T(["Use case", "What AI adds"], ["Signature matching", "Faster matching and grouping of known patterns"], ["Anomaly detection", "Finds behaviour that differs from a learned baseline"],
      ["Pattern recognition", "Links related events across sources"], ["Vulnerability analysis", "Prioritises findings, explains fixes"], ["Code quality and linting", "Flags insecure code and suggests fixes"],
      ["Fraud detection", "Scores transactions in real time"], ["Translation and summarisation", "Makes foreign-language or long content usable"]),
    C("must", "Anomalous isn't the same as malicious; analysts confirm.", "")], ""),
  S("technical", "Technical explanation", "Validating AI findings", [
    UL("Measure precision (how many alerts are real) and recall (how many real events are caught).", "Sample and review AI verdicts regularly.", "Keep humans responsible for decisions with impact.",
       "Retrain or tune as environments change."),
    C("tip", "An AI that cuts alert volume but misses real attacks is a bad trade.", "")], ""),
  S("example", "Real-world example", "Travel login", [
    DEMO(("Alert", "Anomaly model flags a VP's login from a new country at 03:00."), ("Check", "HR calendar shows approved travel; device is the VP's managed laptop."),
         ("Verdict", "Benign; the model's baseline didn't include travel."), ("Improvement", "Feed travel data into context to reduce such alerts.")), C("compare", "Context turns anomalies into decisions.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A tool flags a login because it differs from the user's usual time, device and location. Which use case is this?", ["Anomaly detection", "Signature matching", "Code linting", "Document translation"], 0,
        ["Correct.", "Signatures match known patterns, not a personal baseline.", "Code linting checks source code.", "Translation converts language."], "Different from normal.",
        [("An AI triage tool cut alerts by 70%, but a red-team test found it suppressed real intrusions. Which metric fell?", ["Recall", "Precision", "Throughput", "Latency"], 0,
          ["Correct. Real events were missed.", "Precision is about false alarms.", "Volume, not detection quality.", "Speed, not detection quality."])])], ""),
 ] + tail(["'Anomalies are attacks.' Many are benign.", "'Fewer alerts means better security.' Check what's missed.", "'AI findings don't need review.' Sample and validate."],
          ("Track precision and recall together.", ""), ["Signatures vs. anomalies.", "Patterns, vulnerabilities, code, fraud, translation.", "Validate and keep humans accountable."],
          [("Which use case BEST fits real-time scoring of card transactions?", ["Fraud detection", "Code quality linting", "Threat modeling of the app", "Change management approval"], 0,
            ["Correct.", "Applies to source code.", "A design activity.", "A process for changes."]),
           ("An AI tool ranks 3,000 scanner findings by exploitability and exposure. This is:", ["Vulnerability analysis", "Signature matching of known malware", "Translation of scanner documentation", "Fraud detection on transactions"], 0,
            ["Correct.", "Matches known patterns only.", "Converts language.", "Scores transactions."]),
           ("What does high precision mean for an AI alerting tool?", ["Most of its alerts are real", "It catches every real event that occurs", "It runs well on small, cheap hardware", "It explains every decision it makes"], 0,
            ["Correct.", "That's recall.", "Hardware needs don't describe detection quality.", "Explainability is separate."]),
           ("Why feed business context such as travel calendars into anomaly models?", ["To reduce benign alerts from expected changes", "To make the model larger and slower", "To remove the need for analysts", "To encrypt the login records"], 0,
            ["Correct.", "Not the goal.", "Analysts still decide.", "Context improves verdicts; it doesn't encrypt records."]),
           ("Who remains accountable for blocking a user based on an AI alert?", ["The people and process that approve the action", "The AI model that produced the alert", "The model's original training dataset", "The vendor's marketing team"], 0,
            ["Correct.", "Tools aren't accountable.", "Data isn't accountable.", "Not involved."])]))

L3 = mk(M, 3, ["3.1", "3.3"], "AI agents and MCP in the SOC", SRC,
 head("Assistants that act", ["AI agents plan steps and call tools: enrich an alert, query logs, open a ticket. Used well, they save hours. Given too much freedom, they create a new insider with superhuman speed."],
      ("Expect agent design questions: scope, approval, logging.", ""),
      ["Describe what an AI agent does", "Design safe agent workflows for the SOC", "Use MCP to expose tools with least privilege"],
      ("Classic: agent that closes low-severity tickets = scope permissions and log every action.", "")) + [
  S("concept", "Conceptual explanation", "Agent loop", [
    UL("Receive a goal (for example 'triage this alert').", "Plan steps and choose tools.", "Call tools and read results.", "Decide next steps or finish with a summary.",
       "Each tool call is an action someone must be able to audit."),
    C("must", "Agents need the same governance as any automation: scope, approval, logging, rollback.", "")], ""),
  S("technical", "Technical explanation", "Safe agent design", [
    T(["Design choice", "Safer option"], ["Permissions", "Read by default; write only for specific, low-impact actions"], ["High-impact actions", "Require analyst confirmation"],
      ["Tool exposure", "MCP servers expose only the needed tools and fields"], ["Limits", "Step, time and cost limits per task"], ["Audit", "Log every plan, tool call and result"]),
    C("tip", "Test agents with tricky alerts that contain injected text before going live.", "")], ""),
  S("example", "Real-world example", "Phishing triage agent", [
    DEMO(("Task", "For each reported email: extract URLs, check reputation, search for other recipients."), ("Allowed", "Read mail metadata, query threat intel, create a ticket."),
         ("Needs approval", "Purge the email from all mailboxes."), ("Outcome", "Triage time drops from 20 minutes to 3; purges still need a click.")), C("compare", "Automate the gathering; keep people on the big decisions.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A SOC agent can close low-severity tickets automatically. Which safeguard is MOST important?", ["Scope its permissions and log every action", "Let it also close high-severity tickets", "Hide its actions from ticket history", "Give it a SOC manager's full rights"], 0,
        ["Correct.", "Expands risk.", "Removes accountability.", "Far too broad."], "Limit and record.",
        [("Which agent action should require analyst confirmation?", ["Purging an email from every mailbox", "Looking up a URL's reputation", "Reading an alert's metadata", "Drafting a ticket summary"], 0,
          ["Correct. High impact and hard to reverse.", "Read-only lookup.", "Read-only.", "Draft only."])])], ""),
 ] + tail(["'Agents are just chatbots.' They take actions.", "'More tools make agents better.' More tools mean more risk.", "'Agents don't need limits.' Set step, time and cost limits."],
          ("Every agent needs an owner who reviews its logs.", ""), ["Goal, plan, tool calls, result.", "Least privilege, confirmation, limits, logging.", "MCP exposes tools narrowly."],
          [("What makes an AI agent different from a simple chatbot?", ["It plans and calls tools to take actions", "It always uses a larger language model", "It never needs any human oversight", "It can only answer yes-or-no questions"], 0,
            ["Correct.", "Size isn't the difference.", "It needs more oversight.", "Not a limit of agents."]),
           ("Why set a step limit on an agent's task?", ["To stop runaway loops and costs", "To make each answer more creative", "To raise the agent's permissions", "To skip logging for short tasks"], 0,
            ["Correct.", "Step limits constrain work; they don't affect creativity.", "The opposite.", "Logging still applies."]),
           ("An MCP server for an agent should expose:", ["Only the tools and fields the task needs", "Every internal API for flexibility", "Administrator credentials for speed", "All customer records by default"], 0,
            ["Correct.", "Too broad.", "Dangerous.", "Too broad."]),
           ("Before going live, an agent should be tested with:", ["Tricky inputs including injected instructions", "Only clean, well-formed sample alerts", "No tests, since vendors test their models", "Only tests run in production by users"], 0,
            ["Correct.", "Misses manipulation risk.", "Your integration needs its own tests.", "Too late and risky."]),
           ("Who should review an agent's action logs?", ["A named owner, regularly", "No one, unless there's a breach", "Only the model vendor", "Any user of the chatbot"], 0,
            ["Correct.", "Too late.", "Not responsible for your use.", "Not appropriate."])]))

L4 = mk(M, 4, ["3.3"], "Automating tickets, documents and changes", SRC,
 head("Taking the drudgery out", ["Much security work is paperwork: tickets, reports, change requests. AI can draft, summarise and route them. The controls that made those processes trustworthy still apply."],
      ("Expect scenarios on AI in change management and IR ticketing.", ""),
      ["Use AI for document synthesis and summarisation", "Apply AI to IR ticket management", "Keep change management accountable with AI assistance", "Review low-code and no-code automations"],
      ("Classic: AI recommends approval of a change = a person with authority still approves and the record is kept.", "")) + [
  S("concept", "Conceptual explanation", "Good automation targets", [
    T(["Task", "AI help", "Control"], ["Document synthesis", "Draft reports and summaries from many sources", "Human review before publishing"], ["IR tickets", "Classify, deduplicate, enrich, suggest next steps", "Analyst owns decisions"],
      ["Change management", "Draft requests, check conflicts, recommend approval", "Authorised approver; full record"], ["Deployment / rollback", "Automate execution with checks", "Tested rollback; approvals"],
      ["Low-code / no-code flows", "Quick automations by analysts", "Review data flows and credentials"]),
    C("must", "AI can recommend; accountable people approve.", "")], ""),
  S("technical", "Technical explanation", "Reviewing a low-code automation", [
    UL("What data leaves the company, and to which services?", "What credentials does the flow hold, and how are they stored?", "Who owns it and can change it?",
       "Is there logging and an off switch?"),
    C("tip", "Low-code flows often run with the creator's broad permissions; move them to service identities.", "")], ""),
  S("example", "Real-world example", "Post-incident report", [
    DEMO(("Input", "Timeline, ticket notes and chat logs from a 3-day incident."), ("AI step", "Draft a report with timeline, impact and actions."),
         ("Review", "IR lead corrects two dates and an over-confident root cause."), ("Publish", "Approved report stored with the case record.")), C("compare", "AI saved hours; review kept it accurate.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "An AI tool drafts change requests and recommends approval for routine firewall changes. What keeps this compliant?", ["An authorised person still approves, with a record kept", "The AI approves its own recommendations", "Routine changes skip the change record", "Approvals are logged only when changes fail"], 0,
        ["Correct.", "No separation of duties.", "Loses accountability.", "Records are needed for every change."], "Who's accountable?",
        [("An analyst builds a no-code flow that sends alerts to an external enrichment service. What should be reviewed FIRST?", ["Data sent outside and the credentials it uses", "How quickly the flow finishes each run", "Whether the flow diagram looks tidy", "How many steps the flow contains"], 0,
          ["Correct.", "Performance, not security.", "Appearance doesn't matter.", "Size doesn't matter."])])], ""),
 ] + tail(["'AI-written reports are accurate.' Review them.", "'AI approvals are fine for routine changes.' People stay accountable.", "'No-code means no risk.' Data flows and credentials still matter."],
          ("Keep AI drafts and human edits in the record.", ""), ["Synthesis, IR tickets, change and deployment.", "Recommend vs. approve.", "Review low-code data and credentials."],
          [("Deduplicating and enriching IR tickets with AI is an example of:", ["Incident response ticket management", "Model inversion against the ticket model", "Data sovereignty for the ticket system", "Guardrail testing before release"], 0,
            ["Correct.", "An attack on models.", "A compliance concept.", "A validation activity."]),
           ("Automated deployment with AI checks should always include:", ["A tested rollback path", "No logging to save time", "Disabled approvals for speed", "Production testing only"], 0,
            ["Correct.", "Removes evidence.", "Removes control.", "Too risky."]),
           ("Why move low-code flows to service identities?", ["They avoid running with a person's broad rights", "They make the flows run on faster servers", "They remove the need for credentials", "They let flows skip approval"], 0,
            ["Correct.", "Speed isn't the reason.", "Credentials are still needed.", "Approval still applies."]),
           ("Which is the BEST use of AI in a post-incident report?", ["Drafting from case data for human review", "Publishing automatically without review", "Replacing the incident timeline", "Deciding who was at fault"], 0,
            ["Correct.", "Errors go out unchecked.", "The timeline is evidence.", "Accountability decisions stay with people."]),
           ("What should a reviewer check in an AI-drafted change request?", ["Accuracy of scope, risk and rollback plan", "Only the spelling of the title", "Only the length of the description", "Only the requester's job title"], 0,
            ["Correct.", "Superficial.", "Superficial.", "Not the main concern."])]))

L5 = mk(M, 5, ["3.3"], "AI in CI/CD pipelines", SRC,
 head("Security in the delivery pipeline", ["Pipelines build, test and ship code and models automatically. AI can help scan code and dependencies, and AI models themselves need testing before deployment."],
      ("Know code scanning, SCA, unit, regression and model tests, and automated rollback.", ""),
      ["Place security checks in CI/CD", "Test models like code: unit, regression and quality gates", "Automate deployment with rollback"],
      ("Classic: weekly retraining pipeline = model tests with thresholds plus automatic rollback.", "")) + [
  S("concept", "Conceptual explanation", "Pipeline checks", [
    T(["Check", "What it finds"], ["Code scanning (SAST)", "Insecure code patterns"], ["Software composition analysis (SCA)", "Vulnerable or risky dependencies and licences"],
      ["Unit tests", "Broken functions"], ["Regression tests", "Things that used to work and now don't"], ["Model tests", "Accuracy, safety and guardrail results below thresholds"]),
    C("must", "A failing gate should stop the release automatically.", "")], ""),
  S("technical", "Technical explanation", "Model releases", [
    UL("Version data, code and model together.", "Compare the new model with the current one on the same test set.", "Block release if accuracy, fairness or guardrail scores drop past thresholds.",
       "Deploy gradually (canary) and roll back automatically on bad metrics."),
    C("tip", "Treat the model file like a dependency: verify its hash and origin in the pipeline.", "")], ""),
  S("example", "Real-world example", "Weekly retrain", [
    LOG(["stage: train         ok", "stage: model-tests   precision 0.91 (min 0.90) ok; recall 0.78 (min 0.85) FAIL", "stage: deploy        skipped (gate failed)", "notify: ml-team; current model stays in production"]),
    C("compare", "The gate kept a weaker model out of production.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A pipeline retrains and deploys a model weekly. Which step BEST stops a degraded model reaching production?", ["Automated model tests with thresholds and rollback", "Skipping tests to keep the weekly schedule", "Deploying to everyone, then testing", "Waiting for user complaints"], 0,
        ["Correct.", "Lets regressions through.", "Users are exposed first.", "Too late."], "Gate before release.",
        [("Which pipeline check finds a vulnerable open-source library?", ["Software composition analysis", "Unit testing", "Model fairness testing", "Canary deployment"], 0,
          ["Correct.", "Checks functions.", "Checks outcomes.", "A release method."])])], ""),
 ] + tail(["'Models don't need tests like code.' They need more.", "'Passing once means passing always.' Run regression tests.", "'Rollback is manual work.' Automate it."],
          ("Fail closed: if a gate can't run, don't deploy.", ""), ["SAST, SCA, unit, regression, model tests.", "Quality gates block release.", "Canary and automatic rollback."],
          [("A test that passed last week now fails after a change. This is caught by:", ["Regression testing", "Training data augmentation", "Prompt templating in the app", "Model pruning before release"], 0,
            ["Correct.", "A data technique.", "A design control.", "A compression method."]),
           ("Releasing a model to 5% of users first is:", ["A canary deployment", "A tabletop exercise for the release", "A membership inference test", "A data minimization review"], 0,
            ["Correct.", "A discussion exercise.", "An attack.", "A privacy principle."]),
           ("Why verify a model file's hash in the pipeline?", ["To confirm it hasn't been tampered with", "To make the model file smaller to store", "To improve the model's accuracy before release", "To translate the model's outputs for users"], 0,
            ["Correct.", "Hashing doesn't shrink files.", "Hashing doesn't change accuracy.", "Hashes verify files; they don't touch output language."]),
           ("If a security gate can't run, the pipeline should:", ["Stop the release (fail closed)", "Release anyway to stay on schedule", "Skip the gate silently", "Delete the build logs"], 0,
            ["Correct.", "Unsafe.", "Unsafe.", "Removes evidence."]),
           ("What should be versioned together for a model release?", ["Data, code and the model", "Only the model's name and version tag", "Only the date of the deployment", "Only the developer's release notes"], 0,
            ["Correct.", "Not enough to reproduce.", "Not enough.", "Not enough."])], "Module 8 complete."))

LESSONS = [L1, L2, L3, L4, L5]
