from n10lib import *

SRC = ["CompTIA Network+ N10-009 exam objectives (3.1)", "ITIL 4 change enablement overview", "NIST SP 800-128 (security-focused configuration management) overview"]
M = "m12"; O = ["3.1"]

L1 = mk(M, 1, O, "Diagrams and documentation", SRC,
 head("The map before the fix", ["A switch fails at 2 a.m. The on-call tech has never seen this site. Good documentation tells them which rack, which ports, which VLANs and which upstream links, in minutes instead of hours."],
      ("Documentation questions ask which document answers which question.", ""),
      ["Compare physical and logical diagrams", "Describe rack diagrams and cable maps", "Explain layer 1, 2 and 3 network diagrams", "Explain wireless surveys and heat maps"],
      ("Expect: 'where is the device physically' = physical/rack diagram; 'which subnet and VLAN' = logical diagram.", "")) + [
  S("concept", "Conceptual explanation", "Which document answers what", [
    T(["Document", "Answers"], ["Physical diagram", "Where devices and cables actually are"], ["Logical diagram", "How traffic flows: subnets, VLANs, routing"], ["Rack diagram", "Which device is in which rack unit"],
      ["Cable map", "Which patch port goes to which wall jack or switch port"], ["Layer 1/2/3 diagrams", "Cabling and links / switching and VLANs / IP addressing and routing"], ["Wireless survey / heat map", "Signal coverage and dead spots"]),
    C("must", "Physical = where; logical = how traffic flows.", "")], ""),
  S("technical", "Technical explanation", "Keeping it current", [
    UL("Update documentation as part of every change, not afterwards.", "Label both ends of every cable and every port.", "Store diagrams where on-call staff can reach them during an outage.",
       "A wireless heat map before and after deployment proves coverage."),
    C("tip", "Out-of-date documentation can be worse than none: it sends techs to the wrong place.", "")], ""),
  S("example", "Real-world example", "The 2 a.m. failure", [
    DEMO(("Alert", "Switch IDF3-SW2 is down."), ("Rack diagram", "Shows it in IDF3, rack B, units 30-31."), ("Cable map", "Shows its uplinks on panel port 1-2 to the MDF core."),
         ("Logical diagram", "Shows it carries VLANs 20 and 30, so the tech knows which users are affected.")), C("compare", "You need both physical and logical views during an outage.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which document BEST shows which subnets and VLANs exist and how they route to each other?", ["Logical network diagram", "Rack diagram", "Physical floor plan", "Warranty report"], 0,
        ["Correct.", "Shows rack positions.", "Shows locations.", "Shows support dates."], "How traffic flows.",
        [("A new AP deployment must prove there are no dead spots. Which document is produced?", ["A wireless heat map", "A cable map", "An SLA", "A rack diagram"], 0, ["Correct.", "Wired.", "Service agreement.", "Rack positions."])])], ""),
 ] + tail(["'Diagrams are done once at install.' They must change with the network.", "'Physical and logical diagrams are the same.' They answer different questions.", "'Labels are optional.' They save hours in outages."],
          ("Layer 1 diagrams show cabling; layer 3 diagrams show addressing and routing.", ""), ["Physical: where. Logical: how traffic flows.", "Rack diagrams and cable maps locate equipment.", "Heat maps show wireless coverage."],
          [("Which diagram shows IP subnets and routers?", ["Layer 3 diagram", "Layer 1 diagram", "Rack diagram", "Floor plan"], 0, ["Correct.", "Cabling.", "Rack units.", "Rooms."]),
           ("What does a cable map record?", ["Which panel port connects to which jack or switch port", "Which users hold admin rights on switches", "Which subnets are in use at each site", "Which APs use which channels on each floor"], 0, ["Correct.", "Access control.", "IPAM.", "Wireless plan."]),
           ("When should documentation be updated?", ["As part of every change", "Once a year", "Only after outages", "Only during audits"], 0, ["Correct.", "Too late.", "Too late.", "Too late."]),
           ("Which document shows device positions within a rack?", ["Rack diagram", "Logical diagram", "SLA", "Heat map"], 0, ["Correct.", "Traffic flow.", "Service levels.", "Wireless."]),
           ("A layer 2 diagram mainly shows:", ["Switches, links and VLANs", "IP routes and subnets", "Building floor plans", "Software licences"], 0, ["Correct.", "Layer 3.", "Physical.", "Inventory."])]))

L2 = mk(M, 2, O, "Asset inventory, IPAM and SLAs", SRC,
 head("Knowing what you have", ["You can't patch, renew or support what you don't know exists. An accurate inventory, an IP address management system and clear service-level agreements keep operations predictable."],
      ("Inventory and IPAM questions are about preventing surprises: expired support, duplicate IPs, missed obligations.", ""),
      ["Describe an asset inventory (hardware, software, licensing, warranty)", "Explain IPAM", "Explain what an SLA defines"],
      ("Expect: 'track which addresses are used' = IPAM; 'guaranteed uptime from a provider' = SLA.", "")) + [
  S("concept", "Conceptual explanation", "Three records", [
    T(["Record", "Contents", "Prevents"], ["Asset inventory", "Hardware, software, licences, warranty/support dates", "Unsupported devices, licence violations"], ["IPAM", "Subnets, used and free addresses, DHCP scopes, DNS links", "Duplicate IPs, exhausted subnets"],
      ["SLA", "Agreed service levels: uptime, response times, remedies", "Unclear expectations with providers"]),
    C("must", "An SLA is a contract-level promise, such as 99.9% uptime and four-hour response.", "")], ""),
  S("technical", "Technical explanation", "Using them together", [
    UL("Warranty dates from the inventory feed renewal reminders.", "IPAM shows which addresses are free before a new server is built.", "SLA response times decide how quickly a provider must act and what you can claim if they don't.",
       "Licensing records prove compliance during audits."),
    C("tip", "Duplicate IP after a manual assignment = check IPAM before assigning static addresses.", "")], ""),
  S("example", "Real-world example", "The unsupported firewall", [
    DEMO(("Failure", "A branch firewall fails; the vendor says support expired last year."), ("Cause", "Warranty dates weren't tracked in the inventory."),
         ("Fix", "Emergency purchase; the inventory now tracks support end dates with alerts."), ("IPAM", "The replacement's address is reserved in IPAM before it ships.")), C("compare", "Inventory: what you own. IPAM: which addresses are used. SLA: what you were promised.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Two servers were given the same static IP address. Which tool would have prevented this?", ["IP address management (IPAM)", "A service-level agreement", "A wireless heat map", "A rack diagram"], 0,
        ["Correct.", "Contract terms.", "Coverage.", "Physical layout."], "Tracking addresses.",
        [("A provider promises 99.95% uptime with service credits if it misses. Where is this defined?", ["SLA", "IPAM", "Cable map", "Baseline configuration"], 0, ["Correct.", "Addressing.", "Cabling.", "Device settings."])])], ""),
 ] + tail(["'Inventory is only hardware.' Software, licences and warranty matter too.", "'IPAM replaces DHCP.' It tracks and often integrates with DHCP and DNS.", "'An SLA guarantees no outages.' It defines targets and remedies."],
          ("SLAs define measurable targets and penalties.", ""), ["Inventory: hardware, software, licensing, warranty.", "IPAM: track addresses and scopes.", "SLA: agreed service levels."],
          [("What does IPAM stand for?", ["IP address management", "Internet protocol access monitor", "Integrated port aggregation method", "Internal patch and maintenance"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Which record helps avoid running unsupported hardware?", ["Asset inventory with warranty dates", "Wireless heat map of the building", "Logical diagram of VLANs and routing", "Syslog archive from the last month"], 0, ["Correct.", "No.", "No.", "No."]),
           ("What does an SLA typically include?", ["Uptime targets and response times", "VLAN assignments for users", "Rack unit positions", "Wi-Fi channel plans"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Why track software licensing?", ["To stay compliant and plan renewals", "To speed up routing between sites", "To reduce faults on copper cabling", "To enable PoE on the access switches"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Before assigning a static IP to a new server, what should a tech check?", ["IPAM for a free, reserved address", "The provider's SLA uptime target", "The rack diagram for the server room", "The wireless heat map for that floor"], 0, ["Correct.", "Unrelated.", "Physical only.", "Wireless only."])]))

L3 = mk(M, 3, O, "Life-cycle management", SRC,
 head("From install to retirement", ["Every device eventually stops receiving security fixes. Life-cycle management plans for that day: patching while supported, replacing before end of support, and decommissioning safely."],
      ("Exam questions test the difference between end of life and end of support, and safe decommissioning.", ""),
      ["Compare end of life (EOL) and end of support (EOS)", "Plan patches, OS and firmware updates", "Decommission devices safely"],
      ("Classic: device past EOS = no more security patches; plan replacement.", "")) + [
  S("concept", "Conceptual explanation", "EOL vs. EOS", [
    T(["Term", "Meaning"], ["End of life (EOL)", "The vendor stops selling (and often developing) the product"], ["End of support (EOS)", "The vendor stops providing fixes, patches and support"]),
    C("must", "After EOS, new vulnerabilities won't be patched.", "Replace or isolate unsupported devices.")], ""),
  S("technical", "Technical explanation", "Software management and decommissioning", [
    UL("Patches and bug fixes: test, schedule in a maintenance window, keep a rollback plan.", "Operating system and firmware updates follow the same process; firmware can brick devices if interrupted.",
       "Decommissioning: back up and remove configuration, wipe or destroy storage, update inventory, IPAM and diagrams, revoke credentials and certificates."),
    C("tip", "A wiped device should also disappear from monitoring and documentation.", "")], ""),
  S("example", "Real-world example", "Retiring an old core switch", [
    DEMO(("Notice", "The vendor announces EOS for the core switch model in 12 months."), ("Plan", "Budget and order replacements; schedule migration."),
         ("Migrate", "Move links in a maintenance window, with rollback ready."), ("Decommission", "Wipe the old switch's config, remove it from monitoring and IPAM, and record disposal.")), C("compare", "EOL: can't buy. EOS: can't get fixes.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A router has passed its vendor's end-of-support date. What is the MAIN risk?", ["New vulnerabilities will not be patched", "It will stop routing packets immediately", "Its IP address will change", "Its warranty becomes longer"], 0,
        ["Correct.", "It keeps working; it just isn't fixed.", "Unrelated.", "The opposite."], "Support means fixes.",
        [("Which step belongs in decommissioning a switch?", ["Wipe its configuration and update documentation", "Leave it in the rack unplugged forever", "Reuse its admin password on the new switch", "Keep it in monitoring as 'down'"], 0,
          ["Correct.", "Configs and data remain.", "Credentials should be retired.", "Creates false alerts."])])], ""),
 ] + tail(["'EOL and EOS are the same.' EOL stops sales; EOS stops fixes.", "'Firmware updates are risk-free.' Test and plan rollback.", "'Unplugging is decommissioning.' Data, configs and records must be handled."],
          ("Update inventory, IPAM, monitoring and diagrams when decommissioning.", ""), ["EOL vs. EOS.", "Patch, OS and firmware updates need testing and maintenance windows.", "Decommission: wipe, revoke, update records."],
          [("What does EOL usually mean?", ["The vendor stops selling the product", "The vendor stops all patches immediately", "The device is physically broken", "The device has a new OS"], 0, ["Correct.", "That's EOS.", "No.", "No."]),
           ("Why schedule firmware updates in a maintenance window?", ["They can cause reboots and outages", "They require internet downtime worldwide", "They only work at night", "They change all IP addresses"], 0, ["Correct.", "No.", "No.", "No."]),
           ("What should happen to a device's storage when it's retired?", ["It is wiped or destroyed", "It is left as it is", "It is copied to a guest laptop", "It is shared publicly"], 0, ["Correct.", "Unsafe.", "Unsafe.", "Unsafe."]),
           ("Which document must be updated after decommissioning?", ["The asset inventory", "The vendor's price list", "The ISP's SLA", "The Wi-Fi password"], 0, ["Correct.", "No.", "No.", "No."]),
           ("A device is past EOS but can't be replaced yet. What reduces risk?", ["Isolate it and restrict access to it", "Expose it directly to the internet", "Disable its logging to save space", "Remove the firewall rules in front of it"], 0, ["Correct.", "Worse.", "Worse.", "Worse."])]))

L4 = mk(M, 4, O, "Change and configuration management", SRC,
 head("Controlled change", ["Most outages are caused by changes. Change management makes sure changes are requested, reviewed, scheduled and reversible; configuration management makes sure you know what 'normal' looks like."],
      ("Expect process-order questions and baseline questions.", ""),
      ["Describe the change management process", "Explain production, backup and baseline (golden) configurations", "Use a baseline to detect unauthorised changes"],
      ("Classic: approved change with a rollback plan in a maintenance window.", "")) + [
  S("concept", "Conceptual explanation", "The change process", [
    UL("Request: a service request or change ticket describes what, why and impact.", "Review and approval (often a change advisory board).", "Schedule in a maintenance window and notify users.",
       "Implement with a rollback plan ready.", "Verify and document; close the request."),
    C("must", "Every change needs a rollback plan.", "")], ""),
  S("technical", "Technical explanation", "Configuration management", [
    T(["Config type", "Purpose"], ["Production configuration", "What's running now"], ["Backup configuration", "A saved copy for recovery"], ["Baseline / golden configuration", "The approved standard that devices should match"]),
    C("tip", "Compare running configs to the golden config to spot unauthorised changes (drift).", "")], ""),
  S("example", "Real-world example", "An ACL change", [
    DEMO(("Request", "Allow a new app server to reach the database on TCP 1433."), ("Approval", "CAB approves for Saturday 22:00 with a rollback plan (restore the backup config)."),
         ("Implement", "The ACL is updated; the app is tested."), ("Close", "The backup is refreshed and the golden config updated to include the new rule.")), C("compare", "Change management controls how; configuration management records what.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which configuration is the approved standard that devices are compared against?", ["Baseline (golden) configuration", "Running configuration", "Factory default configuration", "Temporary test configuration"], 0,
        ["Correct.", "What's live now; may have drifted.", "Not the approved standard.", "Not approved."], "Golden.",
        [("What should be prepared BEFORE implementing a network change?", ["A rollback plan", "A new VLAN for every user", "A replacement switch", "A public announcement"], 0, ["Correct.", "Unrelated.", "Not needed.", "Not needed."])])], ""),
 ] + tail(["'Small changes don't need approval.' Many outages start with 'quick' changes.", "'A backup config is the same as a baseline.' A backup is a copy; a baseline is the approved standard.", "'Documentation can wait.' It's part of closing the change."],
          ("Change: request, approve, schedule, implement, verify, document.", ""), ["Change management: request, approval, window, rollback, documentation.", "Production, backup and golden configurations.", "Compare against the baseline to find drift."],
          [("Who typically approves significant changes?", ["A change advisory board", "Any end user", "The ISP", "The DHCP server"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Why are changes scheduled in maintenance windows?", ["To minimise impact on users", "To make changes permanent", "To avoid documentation", "To skip testing"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Which configuration is restored if a change fails?", ["The backup configuration", "The baseline audit report", "A wireless survey", "The SLA"], 0, ["Correct.", "Not a config.", "No.", "No."]),
           ("How is unauthorised change detected?", ["Comparing running configs with the golden config", "Checking the cable map for changed patching", "Reading the provider's SLA for alerts", "Counting the used rack units each week"], 0, ["Correct.", "No.", "No.", "No."]),
           ("A tech changes a switch config without a ticket and causes an outage. Which process was skipped?", ["Change management", "IP address management", "Asset tagging", "Heat mapping"], 0, ["Correct.", "No.", "No.", "No."])], "Module 12 complete."))

LESSONS = [L1, L2, L3, L4]
