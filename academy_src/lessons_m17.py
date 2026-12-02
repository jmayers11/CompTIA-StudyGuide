from lib import *

OBJ = "CompTIA CySA+ CS0-004 exam objectives, objective 3.3"
FOR = "NIST SP 800-86, Guide to Integrating Forensic Techniques into Incident Response"

L1 = {"id": "m17-l1", "module": "m17", "n": 1, "obj": ["3.3"], "subs": ["Evidence: chain of custody", "Evidence: legal hold"],
 "title": "Chain of custody and legal hold", "minutes": 35,
 "sources": [OBJ, FOR, "US Federal Rules of Civil Procedure, Rule 37(e) (preservation of electronically stored information), as context"],
 "slides": [
  S("intro", "Introduction", "Evidence nobody can trust", [
    P("A company fires an employee for stealing data and the case goes to court. The defence asks: who had the laptop between Tuesday and Friday, and how do you know nobody changed it? Nobody wrote it down. The evidence may be excluded, and the case collapses."),
    C("must", "Chain of custody documents every person who handled evidence, when and why. A legal hold stops relevant data from being deleted once litigation or investigation is reasonably expected.", "Unrecorded handling or deleted data can make evidence unusable.")],
    "Ask the learner who should sign for evidence when it changes hands."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Explain chain of custody and what a record contains", "Handle and store evidence properly", "Explain legal holds, triggers and scope", "Describe the analyst's role in each")],
    "Objective 3.3 lists chain of custody and legal hold."),
  S("coc", "Technical explanation", "Chain of custody records", [
    T(["Field", "Example"],
      ["Item description", "Dell laptop, serial ABC123, asset tag 4471"],
      ["Collected by, date, time, location", "R. Diaz, 2026-11-30 14:05 UTC, HR office 3"],
      ["Identifiers", "Evidence number, SHA-256 hash of the image"],
      ["Each transfer", "From whom, to whom, when, why, signatures"],
      ["Storage", "Locked evidence locker 2, access-logged"],
      ["Condition", "Sealed in tamper-evident bag 00921"]),
    C("tip", "Record transfers every time, even within the team; gaps are what opposing counsel looks for.", "An unbroken record is the goal.")],
    "Ask what a tamper-evident bag proves."),
  S("hold", "Visual diagram", "Legal hold", [
    DIAG(SVG("Legal hold lifecycle", 640, 190, [
      ("trig", 10, 50, 145, 85, "Trigger", "Litigation expected"),
      ("issue", 170, 50, 145, 85, "Issue", "Legal notifies", True),
      ("preserve", 330, 50, 145, 85, "Preserve", "Suspend deletion"),
      ("release", 490, 50, 140, 85, "Release", "Legal ends it")]), {
      "trig": "A hold applies when litigation, a regulatory investigation or a dispute is reasonably anticipated, not only when a lawsuit is filed.",
      "issue": "Legal counsel issues the hold to custodians (people and system owners) identifying the relevant data, people and date ranges.",
      "preserve": "Automatic deletion, log rotation and backup rotation are suspended for in-scope data, including email, files, logs and backups. Custodians confirm compliance.",
      "release": "Only legal can release the hold once the matter ends. Normal retention then resumes."}),
    C("warn", "Deleting data under legal hold, even through routine automatic deletion, can lead to sanctions for spoliation of evidence.", "Holds override retention schedules.")],
    "Tap each stage."),
  S("demo", "Instructor demonstration", "Watch: handling a seized laptop", [
    DEMO(("Collect", "Analyst photographs the laptop in place, notes it's powered on and locked, and captures memory with approved tools."),
         ("Seal", "Laptop placed in a tamper-evident bag; bag number and time recorded on the custody form."),
         ("Transfer", "Handed to the forensic examiner, who signs and records time and purpose."),
         ("Image", "Disk imaged with a write blocker; SHA-256 of image recorded; original returned to the locker."),
         ("Hold", "Legal issues a hold covering the user's mailbox, file shares and 90 days of proxy logs.")),
    C("real", "Analysts often trigger holds by escalating early to legal when an incident could lead to litigation or regulatory action.", "Early escalation protects evidence.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: evidence handling", [
    CHK("c1", "When should a legal hold be put in place?",
        ["When litigation is reasonably anticipated", "Only once a lawsuit has formally been filed", "At the close of every security incident", "When a regulator formally requests records"], 0,
        ["Correct. The duty to preserve starts with reasonable anticipation.", "Waiting for filing can mean evidence is already gone.", "Not every incident needs a hold, and it may be too late by then.", "A regulator's request can trigger a hold, but the duty can start earlier."],
        "Before the lawsuit, not after.",
        [("Which record proves who had an evidence drive between collection and analysis?",
          ["The chain of custody form", "The drive's SHA-256 hash", "The evidence locker's access log", "The incident's case ticket notes"], 0,
          ["Correct. It records every handler and transfer.", "Hashes prove integrity, not who held it.", "The locker log shows access to the locker, not every transfer outside it.", "Tickets track work, not physical custody."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Evidence traps", [
    C("mistake", "'Chain of custody only matters for criminal cases.' Civil, HR and regulatory matters rely on it too.", "Treat evidence consistently."),
    C("mistake", "'A legal hold is just a memo.' Systems must actually stop deleting in-scope data.", "Confirm with system owners."),
    C("mistake", "'Analysts decide when holds end.' Only legal releases holds.", "Retention resumes on legal's instruction.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Chain of custody: who, what, when, where, why, every transfer", "Tamper-evident storage and access logging", "Legal hold: triggered by anticipation, issued by legal, suspends deletion, released by legal", "Spoliation risk"),
    C("exam", "If a question asks what makes evidence admissible or defensible, chain of custody and integrity hashes are the usual answers.", "Handling and integrity go together.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Record every handler and transfer of evidence", "Seal and store evidence securely", "Legal holds start when litigation is anticipated", "Holds override deletion until legal releases them")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Who issues and releases a legal hold?", ["Legal counsel", "The SOC manager", "The system owner", "The forensic examiner"], 0, "Holds are legal instruments."),
       AQ("What is spoliation?", ["Destruction or loss of relevant evidence", "Failing to hash evidence on collection", "Analyzing the original instead of a copy", "Breaking a seal during a transfer"], 0, "Spoliation is destruction or loss of relevant evidence and can lead to sanctions. The other options are handling errors that weaken evidence."),
       AQ("What does a tamper-evident bag help show?", ["Whether evidence was opened", "Who collected the evidence", "The evidence's hash value", "The incident's severity level"], 0, "Broken seals reveal tampering."),
       AQ("Which data does a legal hold typically cover?", ["Relevant email, files, logs and backups", "Only records the custodians nominate", "Only data stored on company servers", "Only the data seized by the SOC team"], 0, "Holds cover all relevant electronically stored information."),
       AQ("What should be recorded when evidence changes hands?", ["Who, when, why and both signatures", "The new holder's name and the time", "The evidence's hash and the location", "The reason for transfer and the date"], 0, "Each transfer needs full details."))],
    "80% passes.")]}

L2 = {"id": "m17-l2", "module": "m17", "n": 2, "obj": ["3.3"], "subs": ["Evidence: data integrity validation", "Evidence: preservation"],
 "title": "Data integrity and preservation", "minutes": 40,
 "sources": [OBJ, FOR, "RFC 3227, Guidelines for Evidence Collection and Archiving (order of volatility)"],
 "slides": [
  S("intro", "Introduction", "Capture the fragile things first", [
    P("A compromised server is still running. Its memory holds the attacker's injected code, active network connections and encryption keys. If someone reboots it 'to be safe', all of that is gone. The disk will still be there tomorrow; the memory won't."),
    C("must", "Preserve evidence in order of volatility (most fleeting first), work on verified copies, and prove integrity with hashes.", "Volatile evidence is lost quickly and permanently.")],
    "Ask the learner what's lost when a machine powers off."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Apply the order of volatility", "Capture memory and image disks correctly", "Validate integrity with hashes", "Preserve cloud and log evidence")],
    "Objective 3.3 lists data integrity validation and preservation."),
  S("order", "Visual diagram", "Order of volatility", [
    DIAG(SVG("Order of volatility", 640, 240, [
      ("cpu", 10, 10, 620, 36, "1. CPU registers and cache", "Nanoseconds"),
      ("mem", 10, 52, 620, 36, "2. Memory, routing and ARP tables, process list, network connections", "", True),
      ("temp", 10, 94, 620, 36, "3. Temporary file systems and swap", ""),
      ("disk", 10, 136, 620, 36, "4. Disk", ""),
      ("remote", 10, 178, 300, 50, "5. Remote logs, monitoring", ""),
      ("arch", 330, 178, 300, 50, "6. Physical config, archives", "")]), {
      "cpu": "Changes constantly; rarely collected in practice.",
      "mem": "RAM contents, running processes, open connections and keys. Capture with tools such as WinPmem or Magnet RAM Capture on Windows, LiME on Linux, or an EDR memory acquisition feature.",
      "temp": "Temporary files and swap or page files that may be overwritten soon.",
      "disk": "Persistent storage, imaged with a write blocker (FTK Imager, dd or dc3dd) into formats such as raw or E01.",
      "remote": "Logs on SIEMs, firewalls and cloud services; may roll over on short retention, so export early.",
      "arch": "Network topology, physical configuration and backups or archives: the least volatile."})],
    "Tap each level, from top to bottom."),
  S("integrity", "Technical explanation", "Proving integrity", [
    T(["Practice", "Why"],
      ["Hash originals and images (SHA-256)", "Matching hashes later prove nothing changed"],
      ["Use write blockers for disks", "Prevent the analysis machine changing the original"],
      ["Analyze working copies, never originals", "Mistakes don't damage the evidence"],
      ["Record tools and versions used", "Others can reproduce the results"],
      ["Re-hash before and after analysis", "Shows the evidence stayed intact"]),
    LOG("sha256sum /evidence/FS-02.E01",
        "Get-FileHash -Algorithm SHA256 D:\\evidence\\laptop_mem.raw"),
    C("compare", "MD5 is still sometimes recorded alongside SHA-256 for compatibility, but SHA-256 should be the primary integrity hash.", "MD5 collisions are practical; SHA-256 is preferred.")],
    "Point out that cloud volumes can be preserved by snapshots."),
  S("demo", "Instructor demonstration", "Watch: preserving a live server", [
    DEMO(("Decide", "The server is running and compromised; the IC approves evidence capture before containment changes."),
         ("Memory", "EDR memory acquisition writes a full memory image to the evidence share; SHA-256 recorded."),
         ("Volatile details", "Capture running processes, network connections and logged-on users to text files and hash them."),
         ("Contain and image", "Isolate the server; shut down per procedure; image the disk with a write blocker; hash the image."),
         ("Logs", "Export the server's event logs and related firewall logs; hash and record on the custody form.")),
    C("tip", "For cloud instances, snapshot volumes and export logs before terminating anything; terminated instances may be unrecoverable.", "Cloud evidence disappears with the resource.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: preservation", [
    CHK("c1", "A compromised server is running. Which should be collected FIRST?",
        ["Memory and network connections", "A full forensic image of its disk", "The server's swap and page files", "The firewall logs for its subnet"], 0,
        ["Correct. RAM and connections are most volatile.", "Disk is less volatile than memory.", "Swap and page files are less volatile than live memory.", "Remote logs are less volatile, though they should be exported early."],
        "Order of volatility.",
        [("How does an examiner show a disk image hasn't changed since collection?",
          ["Compare its SHA-256 with the recorded hash", "Check the image's size against the drive's size", "Open the image and check the file list matches", "Confirm the chain of custody form is complete"], 0,
          ["Correct. Matching hashes prove integrity.", "Same size doesn't mean same content.", "A matching file list doesn't prove contents are unchanged.", "Custody records show handling, not that the content is unchanged."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Preservation traps", [
    C("mistake", "'Shut it down to stop the attack.' Shutdown destroys memory evidence; isolate instead where possible.", "Containment and preservation must be balanced."),
    C("mistake", "'Analyze the original drive; it's faster.' Analysis changes evidence.", "Use write blockers and copies."),
    C("mistake", "'A hash once is enough.' Re-hash before and after analysis.", "Show integrity at each stage.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Order of volatility: registers, memory, temp/swap, disk, remote logs, archives", "Memory capture tools; disk imaging with write blockers", "SHA-256 hashing; working copies; re-hashing", "Cloud snapshots and early log export"),
    C("exam", "Order-of-volatility questions usually hinge on memory before disk, and disk before archives or backups.", "Memorize the sequence.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Collect most volatile evidence first", "Image with write blockers; work on copies", "Hash and re-hash to prove integrity", "Snapshot cloud resources and export logs early")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which is MORE volatile?", ["Running process list", "Disk file contents", "Swap file contents", "Remote syslog data"], 0, "Process lists vanish on reboot."),
       AQ("What does a write blocker do?", ["Prevents changes to the original drive", "Hashes the drive while it's being imaged", "Copies only the allocated sectors", "Records chain of custody details"], 0, "It blocks writes from the analysis machine."),
       AQ("Which hash should be the primary integrity check?", ["SHA-256", "MD5", "CRC32", "SHA-1"], 0, "SHA-256 is collision-resistant; MD5 and SHA-1 have practical collisions, and CRC32 is a checksum, not a cryptographic hash."),
       AQ("Why analyze a working copy rather than the original?", ["Mistakes won't alter the evidence", "Copies load faster in analysis tools", "Originals may be needed by other teams", "Copies can be shared without approval"], 0, "The original stays pristine."),
       AQ("What should be done before terminating a compromised cloud instance?", ["Snapshot its volumes and export logs", "Stop it to preserve its current disk", "Detach its IAM role to stop misuse", "Apply a deny-all security group"], 0, "Termination may destroy evidence. Stopping loses memory, detaching the role and applying a deny-all group are containment steps, not preservation."))],
    "80% passes.")]}

L3 = {"id": "m17-l3", "module": "m17", "n": 3, "obj": ["3.3"], "subs": ["Isolating affected targets", "Release from isolation"],
 "title": "Isolation and release", "minutes": 30,
 "sources": [OBJ, "NIST SP 800-61 Rev. 2", "Vendor EDR documentation: network containment (concepts)"],
 "slides": [
  S("intro", "Introduction", "Getting in and out of quarantine", [
    P("Isolating a compromised host is quick. Deciding when it's safe to reconnect is harder. Release it too early and the attacker walks back in; keep it isolated too long and the business can't work."),
    C("must", "Isolate affected targets with the method that fits the asset, and release them only when defined criteria are met and approved.", "Release without criteria is a common route to reinfection.")],
    "Ask the learner who should approve reconnecting a server."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Choose isolation methods for endpoints, servers, accounts and cloud resources", "Keep investigation access during isolation", "Define release criteria", "Release in stages with monitoring")],
    "Objective 3.3 lists isolating affected targets and release from isolation."),
  S("methods", "Technical explanation", "Isolation methods", [
    T(["Target", "Method", "Note"],
      ["Endpoint", "EDR network containment", "Keeps the EDR channel for investigation"],
      ["Server", "Move to a quarantine VLAN or apply restrictive ACLs", "Allow only investigator access"],
      ["Network device or segment", "Shut the switch port or firewall the segment", "Broad; affects all hosts on it"],
      ["Cloud instance", "Replace security groups with a deny-all 'quarantine' group", "Snapshot first for evidence"],
      ["User account", "Disable; revoke sessions and tokens", "Check for attacker-added MFA and rules"],
      ["Application or service", "Disable the integration, rotate its keys", "May affect business processes"]),
    C("tip", "Pre-build quarantine VLANs and cloud quarantine security groups so isolation takes seconds during an incident.", "Preparation makes isolation fast.")],
    "Ask which method keeps investigation access."),
  S("release", "Visual diagram", "Release criteria", [
    DIAG(SVG("Release from isolation", 640, 200, [
      ("erad", 10, 60, 110, 75, "Eradicated", "Footholds removed"),
      ("patch", 135, 60, 110, 75, "Hardened", "Entry fixed"),
      ("verify", 260, 60, 110, 75, "Verified", "Scans, hunts clean"),
      ("approve", 385, 60, 110, 75, "Approved", "IC and owner", True),
      ("monitor", 510, 60, 120, 75, "Staged return", "Watched closely")],
      "M120 97 L135 97 M245 97 L260 97 M370 97 L385 97 M495 97 L510 97"), {
      "erad": "All known malware, persistence and attacker accounts have been removed, or the system has been rebuilt.",
      "patch": "The vulnerability or weakness used for entry is fixed, and credentials used on the host have been reset.",
      "verify": "Credentialed vulnerability scans and indicator-of-compromise hunts on the host are clean.",
      "approve": "The incident commander and the business owner approve release, recorded in the case.",
      "monitor": "Reconnect in stages (first limited access, then full) with extra monitoring and alerting on the incident's indicators."})],
    "Tap each criterion."),
  S("demo", "Instructor demonstration", "Watch: releasing a server", [
    DEMO(("Status", "FS-02 rebuilt from the gold image after compromise; in the quarantine VLAN."),
         ("Check", "Credentialed scan clean; hunt for the attacker's hashes, domains and tool names finds nothing."),
         ("Approve", "IC and the file services owner approve release; recorded with time."),
         ("Stage 1", "Reconnected to the server VLAN with access only from IT; monitored for 24 hours."),
         ("Stage 2", "Full user access restored; heightened alerting kept for 30 days.")),
    C("warn", "If any release criterion fails, keep the system isolated and find out why; don't release 'temporarily'.", "Temporary exceptions are how attackers return.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: isolation and release", [
    CHK("c1", "Which isolation method for a compromised laptop BEST keeps the ability to investigate it remotely?",
        ["EDR network containment", "Unplugging it from power", "Shutting the switch port down", "Deleting it from the domain"], 0,
        ["Correct. The EDR channel stays open while other traffic is blocked.", "Power loss destroys memory and access.", "Port shutdown cuts the EDR connection too.", "Removing it from the domain doesn't isolate it."],
        "Isolated, but still reachable by investigators.",
        [("Which condition should be met before releasing a host from isolation?",
          ["Scans and IoC hunts are clean and owners approve", "Users have complained about losing access", "Twenty-four hours have passed since isolation", "The malware sample has been submitted to the AV vendor"], 0,
          ["Correct. Verified clean plus approval.", "Pressure isn't a release criterion.", "Time alone proves nothing.", "Submitting samples doesn't clean the host."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Isolation traps", [
    C("mistake", "'Isolation means unplug it.' Network isolation usually preserves more evidence and access.", "Choose the method deliberately."),
    C("mistake", "'Release when the business asks.' Release when criteria are met.", "Business pressure is real, but criteria protect everyone."),
    C("mistake", "'Isolating the host is enough.' Accounts and tokens used on it may still be active.", "Isolate identities too.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Isolation methods for endpoints, servers, networks, cloud, accounts, apps", "Pre-built quarantine VLANs and security groups", "Release criteria: eradicated, hardened, verified, approved", "Staged release with monitoring"),
    C("exam", "If asked what must happen before reconnecting an isolated system, choose verification plus approval, not elapsed time or user requests.", "Criteria-based release is the standard.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Isolate with the method that fits the asset", "Keep investigation access where possible", "Release only on defined, verified criteria", "Reconnect in stages under heightened monitoring")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("How can a compromised cloud instance be isolated quickly?", ["Attach a deny-all quarantine security group", "Stop the instance and detach its volumes", "Remove its public IP but keep its rules", "Detach the instance's IAM role entirely"], 0, "Restrictive security groups cut its network access while keeping it running for evidence. Stopping loses memory, removing a public IP leaves internal paths open, and detaching the role doesn't block network traffic."),
       AQ("Who should approve releasing a server from isolation?", ["The incident commander and business owner", "The technical lead who rebuilt the server", "The SOC manager on the next day shift", "The server's system administrator team"], 0, "Accountable roles approve and record release; the people who did the work provide evidence but shouldn't approve their own release."),
       AQ("Why release in stages?", ["To catch reinfection with limited exposure", "To give users time to test the system", "To spread the network load of reconnecting", "To let the SIEM rebuild its baselines"], 0, "Staged access limits harm if something was missed."),
       AQ("Which is part of isolating a compromised user identity?", ["Revoking sessions and tokens", "Forcing a password change at next logon", "Moving the account to a new OU", "Removing the user's licence"], 0, "Active tokens keep attackers signed in."),
       AQ("What preparation step speeds up isolation?", ["Pre-built quarantine VLANs and groups", "A written host isolation policy", "More EDR licences for servers", "An IR retainer with a vendor"], 0, "Ready-made isolation targets take seconds to apply."))],
    "80% passes.")]}

L4 = {"id": "m17-l4", "module": "m17", "n": 4, "obj": ["3.3"], "subs": ["Remediation and verification", "Performing restoration"],
 "title": "Remediation, restoration and verification", "minutes": 30,
 "sources": [OBJ, "NIST SP 800-61 Rev. 2", "NIST SP 800-184, Guide for Cybersecurity Event Recovery"],
 "slides": [
  S("intro", "Introduction", "Fix it, bring it back, prove it", [
    P("After an incident, the IR team hands IT a list: patch the VPN, reset 40 accounts, rebuild 3 servers, restore the HR share, remove 2 persistence mechanisms. Each item must be done, checked and recorded before the incident can close."),
    C("must", "Remediation fixes what the attacker exploited and left behind; restoration brings services and data back; verification proves both worked.", "Unverified remediation is an assumption.")],
    "Ask the learner how they'd track 40 account resets."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Turn findings into remediation tasks", "Restore services and data safely", "Verify remediation and restoration", "Close an incident with evidence")],
    "Objective 3.3 lists remediation and verification, and performing restoration."),
  S("tasks", "Technical explanation", "From findings to tasks", [
    T(["Finding", "Remediation task", "Verification"],
      ["Exploited VPN flaw", "Patch the appliance; rotate its admin credentials", "Version check; scan; vendor integrity tool"],
      ["Stolen credentials", "Reset passwords, revoke tokens, remove rogue MFA", "Sign-in logs show no further attacker use"],
      ["Persistence", "Remove tasks, services, keys", "EDR hunt for the artefacts returns nothing"],
      ["Compromised servers", "Rebuild from gold images", "Credentialed scan and IoC hunt clean"],
      ["Encrypted data", "Restore from clean backups", "Integrity checks; owners confirm files"]),
    C("tip", "Track remediation like a project: one task per item, an owner, a due date and verification evidence attached.", "It prevents 'I thought someone else did it'.")],
    "Point out that this lesson builds on Modules 12 and 15."),
  S("restore", "Visual diagram", "Restoring services and data", [
    DIAG(SVG("Restoration flow", 640, 190, [
      ("deps", 10, 50, 145, 85, "Dependencies", "Identity, network first"),
      ("clean", 170, 50, 145, 85, "Clean sources", "Verified backups"),
      ("integ", 330, 50, 145, 85, "Integrity", "Check restored data", True),
      ("users", 490, 50, 140, 85, "User check", "Owners confirm")]), {
      "deps": "Restore foundational services first: directory, DNS, network, then business applications in priority order.",
      "clean": "Use backups from before the compromise, or rebuild and restore data that has been scanned.",
      "integ": "Check restored data: hash comparisons where possible, database consistency checks, application checks.",
      "users": "Business owners and key users confirm the service works as expected before declaring it restored."})],
    "Tap each stage."),
  S("demo", "Instructor demonstration", "Watch: closing the remediation list", [
    DEMO(("Track", "24 remediation tasks in the case, each with owner and due date."),
         ("Verify accounts", "Sign-in logs for the 40 reset accounts show no attacker IPs for 14 days."),
         ("Verify systems", "Rescans and EDR hunts clean on rebuilt servers; VPN at the fixed version."),
         ("Restore data", "HR share restored from the clean backup; HR confirms key folders and permissions."),
         ("Close", "IC confirms all tasks verified; incident closed and moved to post-incident review.")),
    C("real", "Closing an incident on verified evidence protects the team if questions come later from auditors, insurers or regulators.", "Evidence outlasts memory.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: verify", [
    CHK("c1", "How BEST verifies that reset credentials are no longer being used by the attacker?",
        ["Review sign-in logs for attacker IPs and devices", "Ask each user to confirm they changed passwords", "Confirm the identity system recorded each reset", "Check that MFA is enabled on every account"], 0,
        ["Correct. Logs show whether the attacker still signs in.", "Users' answers aren't evidence.", "A recorded reset doesn't prove old tokens stopped working.", "MFA helps, but it doesn't show whether the attacker is still using the accounts."],
        "Look for evidence of continued use.",
        [("Which should be restored FIRST after a domain-wide incident?",
          ["Directory and DNS services", "The ERP finance system", "Email and collaboration", "File shares for staff"], 0,
          ["Correct. Other services depend on them.", "ERP depends on directory and DNS.", "Email depends on directory and DNS.", "File shares depend on directory and DNS."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Remediation traps", [
    C("mistake", "'Task done' means 'task verified'.", "Attach evidence to every task."),
    C("mistake", "'Restored means working.' Data can be incomplete or permissions wrong.", "Have owners confirm."),
    C("mistake", "'Close the incident when systems are back.' Remediation and verification must finish first.", "Closure follows evidence.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Map findings to remediation tasks with owners", "Restore in dependency order from clean sources", "Verify with scans, hunts, logs and owner confirmation", "Close incidents on evidence"),
    C("exam", "Verification answers usually involve rescans, IoC hunts, log review for continued attacker activity, or owner validation.", "Choose evidence over assurances.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Turn every finding into a tracked task", "Restore dependencies first, from clean sources", "Verify with evidence", "Close only when all tasks are verified")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which is the BEST evidence that persistence was removed?", ["An EDR hunt for its artefacts finds nothing", "The owner confirms the task was deleted", "Antivirus reports no detections on the host", "The host's last vulnerability scan was clean"], 0, "A hunt checks for the artefacts directly."),
       AQ("Who should confirm a restored service works correctly?", ["Business owners and key users", "The incident commander", "The backup administrator", "The SOC's Tier 2 analyst"], 0, "Owners know what correct looks like."),
       AQ("Why check data integrity after restoration?", ["Restored data may be incomplete or corrupt", "Restores always change file permissions", "Backups may contain the attacker's tools", "It's needed to calculate the RPO achieved"], 0, "Restores can fail partially."),
       AQ("What should each remediation task have?", ["An owner, due date and proof of completion", "A severity rating and a ticket category", "A link to the RCA and the IR playbook", "A risk score and an approval signature"], 0, "Accountability and proof."),
       AQ("When can an incident be closed?", ["When all remediation is verified", "When systems are back online", "When the attacker stops emailing", "When the insurer pays the claim"], 0, "Closure follows verified remediation."))],
    "80% passes.")]}

L5 = {"id": "m17-l5", "module": "m17", "n": 5, "obj": ["3.3"], "subs": ["Root cause analysis"],
 "title": "Root cause analysis", "minutes": 30,
 "sources": [OBJ, "NIST SP 800-61 Rev. 2 (lessons learned)", "Quality management methods: 5 Whys, Ishikawa (fishbone) diagrams, fault tree analysis"],
 "slides": [
  S("intro", "Introduction", "Why did it really happen?", [
    P("'An employee clicked a phishing link' is where many reviews stop. But why did one click lead to ransomware on 200 machines? No MFA on the VPN, flat networks, admin rights on laptops, and alerts that nobody watched at night. The click was the trigger; those were the causes."),
    C("must", "Root cause analysis looks past the immediate trigger to the underlying conditions that let the incident happen and grow.", "Fixing only the trigger leaves the real weaknesses.")],
    "Ask the learner why 'user error' is rarely a complete root cause."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Distinguish proximate cause, root cause and contributing factors", "Apply the 5 Whys", "Use fishbone diagrams and fault trees", "Write a clear root cause statement")],
    "Objective 3.3 lists root cause analysis."),
  S("whys", "Visual diagram", "The 5 Whys", [
    DIAG(SVG("Five whys", 640, 240, [
      ("w1", 10, 10, 620, 36, "Why did ransomware spread? Attackers used a domain admin account.", ""),
      ("w2", 10, 52, 620, 36, "Why did they have it? It was cached on a helpdesk laptop.", ""),
      ("w3", 10, 94, 620, 36, "Why was it cached there? Admins log on to user machines.", ""),
      ("w4", 10, 136, 620, 36, "Why? No admin tiering or separate admin workstations.", ""),
      ("w5", 10, 178, 620, 50, "Why? Privileged access was never designed or governed.", "Root cause", True)]), {
      "w1": "Start with the problem and ask why it happened.",
      "w2": "Each answer becomes the next question.",
      "w3": "Keep asking until you reach a process or design condition.",
      "w4": "Contributing technical factor.",
      "w5": "A root cause the organization can fix systemically: here, the lack of a privileged access model. Fixing it prevents a whole class of incidents."})],
    "Tap each level."),
  S("tools", "Technical explanation", "Other RCA tools", [
    T(["Tool", "How it works", "Best for"],
      ["5 Whys", "Repeatedly ask why until reaching a systemic cause", "Quick, single-chain problems"],
      ["Fishbone (Ishikawa) diagram", "Group causes by category: people, process, technology, environment", "Problems with many contributing factors"],
      ["Fault tree analysis", "Top-down logic tree of conditions (AND/OR) that lead to the event", "Complex technical failures"],
      ["Timeline analysis", "Compare what happened with what should have happened at each step", "Finding missed detection or response points"]),
    T(["Term", "Meaning"], ["Proximate (immediate) cause", "The event that directly triggered the incident, such as a click"], ["Root cause", "The underlying condition that, if fixed, prevents recurrence"], ["Contributing factors", "Conditions that made it worse, such as missing alerts or flat networks"]),
    C("tip", "Write root causes as fixable conditions, such as 'VPN allowed password-only access', not as blame, such as 'user was careless'.", "Fixable statements lead to corrective actions.")],
    "Ask the learner to classify 'no MFA on the VPN'."),
  S("demo", "Instructor demonstration", "Watch: a fishbone review", [
    DEMO(("Problem", "Ransomware encrypted 200 machines."),
         ("People", "Phishing click; on-call analyst not alerted overnight."),
         ("Process", "No admin tiering; no escalation rule for night-time EDR alerts."),
         ("Technology", "VPN without MFA; flat network; admin rights on laptops; slow backup restores."),
         ("Root causes", "Missing privileged access model and missing MFA on remote access; contributing: flat network and overnight alert routing.")),
    C("real", "Most significant incidents have several root causes and many contributing factors.", "Expect more than one.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: causes", [
    CHK("c1", "Which statement is the BEST root cause?",
        ["Remote access allowed password-only logons", "An employee clicked a phishing link", "The attacker was highly skilled and persistent", "The ransomware used strong encryption"], 0,
        ["Correct. It's a fixable condition that enabled the attack.", "That's the proximate trigger, not the root cause.", "Attacker skill isn't something you can fix.", "Encryption strength describes the malware, not your weakness."],
        "Something you can fix.",
        [("Which RCA tool groups causes into categories such as people, process and technology?",
          ["Fishbone (Ishikawa) diagram", "The 5 Whys technique", "Fault tree analysis", "Timeline comparison"], 0,
          ["Correct. Fishbones organize causes by category.", "5 Whys follows a single chain.", "Fault trees use AND/OR logic, not categories.", "Timeline comparison checks what should have happened at each step."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "RCA traps", [
    C("mistake", "'User error is the root cause.' Users will click; systems should limit the damage.", "Look at controls and design."),
    C("mistake", "'There's one root cause.' Usually there are several.", "Capture all that matter."),
    C("mistake", "'RCA is about blame.' It's about conditions to fix.", "Blameless analysis finds more.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Proximate cause vs root cause vs contributing factors", "5 Whys, fishbone, fault tree, timeline comparison", "Root causes as fixable conditions", "RCA feeds corrective actions"),
    C("exam", "If options include 'user clicked a link' and 'no MFA allowed stolen passwords to work', the second is usually the BEST root cause.", "Choose the systemic, fixable condition.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Look past the trigger to the conditions", "Use 5 Whys, fishbones and fault trees", "Write root causes as fixable statements", "Expect several root causes")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("What is a proximate cause?", ["The event that directly triggered it", "The underlying design flaw behind it", "A factor that made the incident worse", "The control that failed to detect it"], 0, "It's the immediate trigger."),
       AQ("Which RCA method uses AND/OR logic from the top event down?", ["Fault tree analysis", "5 Whys", "Fishbone diagram", "Pareto chart"], 0, "Fault trees model logical conditions."),
       AQ("Why avoid 'user error' as a root cause?", ["Systems should limit the impact of errors", "Training already covers user errors", "HR handles user errors separately", "It can't be proven from the logs"], 0, "Fixable system conditions prevent recurrence."),
       AQ("A flat network let ransomware spread widely. This is BEST described as:", ["A contributing factor", "The proximate cause", "An attacker capability", "A legal hold trigger"], 0, "It worsened the impact."),
       AQ("What should RCA findings lead to?", ["Corrective actions", "Disciplinary hearings", "A new SIEM vendor", "Shorter retention"], 0, "RCA drives specific fixes."))],
    "80% passes.")]}

L6 = {"id": "m17-l6", "module": "m17", "n": 6, "obj": ["3.3"], "subs": ["Corrective action development"],
 "title": "Corrective actions", "minutes": 25,
 "sources": [OBJ, "NIST SP 800-61 Rev. 2 (lessons learned)", "ISO 9001 / quality management concepts: corrective and preventive action"],
 "slides": [
  S("intro", "Introduction", "From findings to fixes that stick", [
    P("A lessons-learned report lists twelve recommendations. Six months later, three are done, five are 'in progress' with no owner, and four are forgotten. The next incident exploits two of the forgotten ones."),
    C("must", "Corrective actions are specific, owned, prioritized and tracked changes that address root causes, and their effectiveness is checked afterwards.", "Recommendations without ownership don't happen.")],
    "Ask the learner what makes an action item likely to be completed."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Write SMART corrective actions", "Prioritize actions by risk reduction", "Distinguish short-term and long-term actions", "Verify that actions worked")],
    "Objective 3.3 lists corrective action development."),
  S("smart", "Visual diagram", "SMART actions", [
    DIAG(SVG("SMART corrective actions", 640, 190, [
      ("s", 10, 50, 115, 85, "Specific", "What exactly"),
      ("m", 135, 50, 115, 85, "Measurable", "How we know"),
      ("a", 260, 50, 115, 85, "Assigned", "Who owns it", True),
      ("r", 385, 50, 115, 85, "Relevant", "Fixes a cause"),
      ("t", 510, 50, 120, 85, "Time-bound", "By when")]), {
      "s": "'Enforce MFA for all VPN users', not 'improve remote access security'.",
      "m": "'100% of VPN logons require MFA, shown in identity reports'.",
      "a": "A named owner who has authority and resources to deliver it (SMART is sometimes written with 'Achievable').",
      "r": "Linked to a root cause or contributing factor from the RCA.",
      "t": "A due date, with review points for longer actions."})],
    "Tap each letter."),
  S("types", "Technical explanation", "Short-term vs long-term", [
    T(["Type", "Example", "Purpose"],
      ["Short-term (tactical)", "Block legacy authentication this week", "Reduce risk immediately"],
      ["Long-term (strategic)", "Implement admin tiering and PAM over two quarters", "Remove the root cause"],
      ["Process", "Add overnight escalation for SEV1 EDR alerts", "Fix response gaps"],
      ["Training", "Run a tabletop on ransomware decisions", "Improve people's readiness"]),
    C("compare", "Corrective actions fix the causes of an incident that happened; preventive actions address weaknesses found elsewhere before they cause an incident. Many programs track both together.", "The distinction is about timing and trigger.")],
    "Ask the learner for one short-term and one long-term action."),
  S("demo", "Instructor demonstration", "Watch: writing the action plan", [
    DEMO(("Root cause 1", "No MFA on VPN. Action: enforce MFA for all VPN users; owner: IAM lead; due in 30 days; measure: identity report."),
         ("Root cause 2", "No admin tiering. Action: design and roll out tiered admin model with PAM; owner: infrastructure director; milestones quarterly."),
         ("Contributing", "Overnight alerts unrouted. Action: page on-call for SEV1/SEV2 EDR alerts; owner: SOC manager; due in 14 days."),
         ("Prioritize", "MFA and alert routing first (high risk reduction, low effort); tiering scheduled as a project."),
         ("Verify", "60 days later: MFA at 100%; a test SEV1 alert pages on-call within 2 minutes.")),
    C("tip", "Check effectiveness after implementation. An action that was 'done' but didn't change the outcome isn't finished.", "Verification closes the loop.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: corrective actions", [
    CHK("c1", "Which corrective action is BEST written?",
        ["IAM lead enforces VPN MFA for all by 31 Jan", "Improve the company's remote access security", "Security team reviews VPN logs more often", "Purchase an MFA product in the next budget"], 0,
        ["Correct. Specific, owned, measurable and dated.", "Too vague to act on or measure.", "Vague frequency, no measure or date, and it doesn't fix the cause.", "Buying isn't enforcing; no owner, date or measure of use."],
        "SMART.",
        [("After an action is implemented, what should happen next?",
          ["Verify that it actually reduced the risk", "Close it and report it to leadership", "Hand it to operations to maintain it", "Add it to the next audit's scope"], 0,
          ["Correct. Effectiveness checks confirm the fix works.", "Closing without verification risks false confidence.", "Handover matters, but effectiveness should be checked first.", "Audit is later and periodic; check effectiveness now."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Action traps", [
    C("mistake", "'More recommendations show a thorough review.' A few well-owned actions beat a long list.", "Prioritize."),
    C("mistake", "'Buying a tool is the corrective action.' Tools help only if they address the root cause and are deployed well.", "Link actions to causes."),
    C("mistake", "'Done means effective.' Verify outcomes.", "Measure the result.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("SMART corrective actions linked to root causes", "Short-term vs long-term actions", "Owners, due dates, tracking", "Verify effectiveness"),
    C("exam", "Pick corrective actions that address the root cause directly and have clear ownership; vague awareness actions are usually distractors.", "Specific beats general.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Make actions specific, measurable, assigned, relevant and time-bound", "Combine quick risk reduction with long-term fixes", "Track to completion", "Verify the risk actually went down")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("What makes an action 'measurable'?", ["A clear way to show it's achieved", "A named owner with authority", "A due date and review points", "A link to the root cause found"], 0, "Measurable means you can show it's achieved. An owner is 'assigned', a date is 'time-bound', and a link to the cause is 'relevant'."),
       AQ("Blocking legacy authentication this week is an example of:", ["A short-term action", "A long-term action", "A preventive action", "A process action"], 0, "It reduces risk quickly."),
       AQ("Corrective actions should be linked to:", ["Root causes and contributing factors", "The incident's timeline of events", "The highest-severity alerts raised", "The audit findings from last year"], 0, "They exist to fix causes."),
       AQ("Why verify effectiveness after implementation?", ["An action can be done but not work", "Auditors require two signatures", "It extends the incident's duration", "It replaces the RCA"], 0, "Verification confirms the risk fell."),
       AQ("Which action is LEAST effective as written?", ["Be more careful with emails", "Enforce MFA on the VPN by Friday", "Page on-call for SEV1 EDR alerts", "Remove local admin from laptops"], 0, "It's vague, unowned and unmeasurable."))],
    "80% passes.")]}

L7 = {"id": "m17-l7", "module": "m17", "n": 7, "obj": ["3.3"], "subs": ["Evidence: preservation", "Evidence: chain of custody"],
 "title": "Forensics workflow end to end", "minutes": 40,
 "sources": [OBJ, FOR, "Volatility Foundation documentation (memory analysis)", "The Sleuth Kit / Autopsy documentation; KAPE documentation (Kroll)"],
 "slides": [
  S("intro", "Introduction", "From seized laptop to court-ready report", [
    P("A forensic investigation follows a disciplined path so results are accurate and defensible: collect evidence properly, examine it with sound tools, analyze it to answer specific questions, and report findings clearly. This lesson ties together the evidence handling covered in this module."),
    C("must", "The forensic process is collection, examination, analysis and reporting, with chain of custody and integrity checks throughout.", "Skipping a step weakens every conclusion after it.")],
    "Ask the learner what question a forensic investigation should start with."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Describe the NIST forensic process", "Name common forensic tools and what they examine", "Frame investigation questions", "Write findings that others can verify")],
    "Integrates objective 3.3's evidence topics."),
  S("process", "Visual diagram", "The forensic process", [
    DIAG(SVG("Forensic process", 640, 190, [
      ("coll", 10, 50, 145, 85, "Collection", "Acquire, preserve", True),
      ("exam", 170, 50, 145, 85, "Examination", "Extract data"),
      ("ana", 330, 50, 145, 85, "Analysis", "Answer questions"),
      ("rep", 490, 50, 140, 85, "Reporting", "Clear, verifiable")],
      "M155 92 L170 92 M315 92 L330 92 M475 92 L490 92"), {
      "coll": "Identify sources, acquire them in order of volatility, hash, and record chain of custody (Lessons 1 and 2).",
      "exam": "Process the data with forensic tools: parse file systems, recover deleted files, extract artefacts, filter to what's relevant.",
      "ana": "Interpret the examined data to answer the investigation's questions: what happened, when, how, by whom, what was affected.",
      "rep": "Document methods, tools and versions, findings, evidence references and limitations so another examiner could reproduce the results."})],
    "Tap each stage."),
  S("tools", "Technical explanation", "Common forensic tools", [
    T(["Tool", "Examines"],
      ["FTK Imager, dd / dc3dd", "Disk and memory acquisition, image hashing"],
      ["KAPE", "Fast triage collection and parsing of key Windows artefacts"],
      ["Volatility", "Memory images: processes, network connections, injected code, command history"],
      ["Autopsy / The Sleuth Kit", "Disk images: file systems, deleted files, timelines, keyword search"],
      ["Plaso (log2timeline)", "Super timelines across many artefact types"],
      ["EDR live response", "Remote collection from endpoints during response"]),
    LOG("vol -f laptop_mem.raw windows.pslist      # list processes in a memory image (Volatility 3)",
        "vol -f laptop_mem.raw windows.netscan     # network connections and sockets",
        "vol -f laptop_mem.raw windows.malfind     # memory regions that look like injected code"),
    C("cmd", "Volatility 3 plugins such as windows.pslist, windows.netscan and windows.malfind are standard first steps in memory analysis.", "Memory often reveals what disk analysis can't.")],
    "Point out that tools and versions must be recorded in the report."),
  S("demo", "Instructor demonstration", "Watch: answering the questions", [
    DEMO(("Questions", "Did the contractor copy design files to a USB drive before leaving? When? Which files?"),
         ("Collect", "Laptop imaged with a write blocker; memory captured; hashes and custody recorded."),
         ("Examine", "Registry (USBSTOR) shows a SanDisk drive first connected Nov 28 16:12; link files and shellbags show folders browsed."),
         ("Analyze", "File system timestamps and EDR file events show 214 design files copied to drive E: at 16:14-16:20."),
         ("Report", "Findings with evidence references, tools and versions, and a limitation: the USB drive itself wasn't recovered.")),
    C("tip", "Start with specific questions. 'Find everything' investigations take longer and answer less.", "Questions focus the examination.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: forensics", [
    CHK("c1", "Which tool is MOST suited to finding injected code in a memory image?",
        ["Volatility", "Autopsy", "Plaso", "KAPE"], 0,
        ["Correct. Volatility analyzes memory images, including malfind for injected code.", "Autopsy examines disk images.", "Plaso builds timelines from artefacts.", "KAPE collects and parses triage artefacts, not deep memory analysis."],
        "The tool must read memory images.",
        [("Which forensic stage interprets data to answer what happened and when?",
          ["Analysis", "Collection", "Examination", "Reporting"], 0,
          ["Correct. Analysis draws conclusions from examined data.", "Collection acquires evidence.", "Examination extracts and filters data.", "Reporting documents results."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Forensic traps", [
    C("mistake", "'Forensics is only for court.' It answers scope and impact questions in every serious incident.", "Good forensics guides response."),
    C("mistake", "'One artefact proves it.' Corroborate across artefacts and logs.", "Single sources can mislead."),
    C("mistake", "'The report only needs conclusions.' Methods, tools, evidence references and limitations are essential.", "Others must be able to verify the work.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("NIST process: collection, examination, analysis, reporting", "Tools: FTK Imager, KAPE, Volatility, Autopsy/Sleuth Kit, Plaso", "Chain of custody and hashing throughout", "Reports with methods, evidence references and limitations"),
    C("exam", "If asked which stage comes after examination, the answer is analysis; reporting is last.", "Know the order.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Collect, examine, analyze, report", "Use proven tools and record their versions", "Start with clear questions", "Corroborate and state limitations")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("What are the four stages of the NIST forensic process?", ["Collection, examination, analysis, reporting", "Preparation, detection, containment, recovery", "Identify, protect, detect, respond", "Plan, do, check, act"], 0, "NIST SP 800-86's forensic process."),
       AQ("Which tool collects key Windows artefacts quickly for triage?", ["KAPE", "Volatility", "Autopsy", "Plaso"], 0, "KAPE targets and collects artefacts fast. Volatility analyzes memory, Autopsy examines full disk images, and Plaso builds timelines."),
       AQ("Why record tool names and versions in a forensic report?", ["So results can be reproduced", "So the report looks longer", "To meet software licence rules", "To choose the next vendor"], 0, "Reproducibility supports defensibility."),
       AQ("Which Windows artefact shows USB storage devices that were connected?", ["The USBSTOR registry key", "The Prefetch folder", "The Amcache hive", "The $MFT records"], 0, "USBSTOR records USB storage device history. Prefetch and Amcache show program execution, and the MFT records file metadata."),
       AQ("What should a forensic report state about gaps?", ["Its limitations", "Nothing at all", "Only the conclusions", "The analyst's opinions"], 0, "Limitations help readers judge the findings."))],
    "80% passes.")]}

LESSONS = [L1, L2, L3, L4, L5, L6, L7]
