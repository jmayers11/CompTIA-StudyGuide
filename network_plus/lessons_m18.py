from n10lib import *

SRC = ["CompTIA Network+ N10-009 exam objectives (5.1, 5.2)", "TIA-568 cabling standard overview", "IEEE 802.3af/at/bt (PoE) overview; IEEE 802.3 interface counter definitions"]
M = "m18"

L1 = mk(M, 1, ["5.1"], "The troubleshooting methodology", SRC,
 head("A method beats guessing", ["Two technicians face the same outage. One reboots things until it works; the other follows a method, fixes it once and writes down why. The exam rewards the second approach, step by step and in order."],
      ("Expect 'What should the technician do NEXT?' questions. Know the order cold.", ""),
      ["List the seven troubleshooting steps in order", "Choose the next step in a scenario", "Explain escalation, verification and documentation"],
      ("Classic: after establishing a theory, test it; if the theory is confirmed, make a plan of action before changing anything.", "")) + [
  S("concept", "Conceptual explanation", "The seven steps", [
    T(["#", "Step", "Includes"], ["1", "Identify the problem", "Gather information, question users, identify symptoms, determine what changed, duplicate the problem, approach multiple problems individually"],
      ["2", "Establish a theory of probable cause", "Question the obvious; consider multiple approaches (top-down, bottom-up, divide and conquer)"],
      ["3", "Test the theory", "If confirmed, determine next steps; if not, establish a new theory or escalate"], ["4", "Establish a plan of action", "Identify potential effects of the fix"],
      ["5", "Implement the solution or escalate", "Make the change, or hand off as needed"], ["6", "Verify full system functionality", "Implement preventive measures if applicable"],
      ["7", "Document findings, actions, outcomes and lessons learned", "Throughout and at the end"]),
    C("must", "Asking 'what changed?' belongs to step 1.", "")], ""),
  S("technical", "Technical explanation", "Approaches to a theory", [
    T(["Approach", "How"], ["Top-down", "Start at the application layer and work down"], ["Bottom-up", "Start at the physical layer and work up"], ["Divide and conquer", "Start in the middle (often Layer 3 with ping) and move up or down based on the result"]),
    C("tip", "If only one user is affected and the link light is off, bottom-up finds it fastest.", "")], ""),
  S("example", "Real-world example", "Printer outage, done properly", [
    DEMO(("Identify", "Ten users can't print since this morning; the change log shows a switch firmware update last night."), ("Theory", "The update reset the printer port's VLAN."),
         ("Test", "show interfaces status: printer port is in VLAN 1, not VLAN 30. Theory confirmed."), ("Plan, fix, verify, document", "Schedule the change, reassign the VLAN, test printing from three users, update the ticket and the change record.")),
    C("compare", "Testing the theory comes before changing anything.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A technician has confirmed that a misconfigured VLAN is causing an outage. What should the technician do NEXT?", ["Establish a plan of action and consider its effects", "Document the findings and lessons learned", "Verify full system functionality", "Question users about recent changes"], 0,
        ["Correct. Step 4 follows a confirmed theory.", "Documentation is the last step.", "Verification follows implementation.", "That was step 1."], "What comes after testing the theory?",
        [("A theory is tested and proven wrong. What should happen?", ["Establish a new theory or escalate", "Implement the original fix anyway", "Document the problem as resolved", "Verify full system functionality"], 0,
          ["Correct.", "The theory was wrong.", "Nothing was resolved.", "Nothing was changed yet."])])], ""),
 ] + tail(["'Documentation happens only at the end.' Notes help throughout; the formal step is last.", "'Fix first, test later.' Test the theory, then plan, then implement.", "'Escalating is failure.' It's a valid step."],
          ("Approach multiple problems individually.", ""), ["Identify, theory, test, plan, implement/escalate, verify, document.", "Top-down, bottom-up, divide and conquer."],
          [("Which is part of identifying the problem?", ["Determining whether anything has changed", "Implementing preventive measures", "Escalating to the vendor immediately", "Documenting lessons learned"], 0, ["Correct.", "Step 6.", "Step 3 or 5.", "Step 7."]),
           ("Where do preventive measures belong?", ["Verify full system functionality", "Identify the problem and its scope", "Establish a theory of probable cause", "Test the theory to determine cause"], 0, ["Correct.", "Too early.", "Too early.", "Too early."]),
           ("Starting at Layer 3 with a ping and moving up or down is:", ["Divide and conquer", "Top-down", "Bottom-up", "Change management"], 0, ["Correct.", "Starts at Layer 7.", "Starts at Layer 1.", "A process, not an approach."]),
           ("Users report three different issues at once. What is the BEST practice?", ["Approach each problem individually", "Assume one root cause for all three", "Reboot the core switch first", "Skip to documenting the issues"], 0, ["Correct.", "May mislead.", "Guessing.", "Too early."]),
           ("What is the final step of the methodology?", ["Document findings, actions and outcomes", "Verify full system functionality", "Implement the solution or escalate", "Establish a plan of action and its effects"], 0, ["Correct.", "Step 6.", "Step 5.", "Step 4."])]))

L2 = mk(M, 2, ["5.2"], "Cable problems and signal loss", SRC,
 head("When the wire is the problem", ["Many 'network' problems are physical: the wrong cable type, a crushed run, too much distance or interference from a nearby motor."],
      ("Expect symptoms that point to a specific cable issue.", ""),
      ["Identify incorrect cable types and pinouts", "Recognise attenuation, interference, crosstalk and decibel loss", "Choose the right tool to confirm"],
      ("Classic: cable near fluorescent lights or motors with CRC errors = EMI; run over 100 m = attenuation.", "")) + [
  S("concept", "Conceptual explanation", "Common cable faults", [
    T(["Fault", "Symptom", "Tool"], ["Wrong cable type (e.g., Cat 5 for 10G, single-mode vs. multimode mix-up)", "Link at a lower speed or no link", "Labels, cable certifier"],
      ["Bad pinout / split pair", "No link, errors, or slow speed", "Cable tester, wire map"], ["Attenuation (too long)", "Errors, intermittent link", "Certifier length test, OTDR for fiber"],
      ["Interference (EMI) and crosstalk", "CRC errors, retransmissions", "Certifier (NEXT/FEXT), reroute away from sources"], ["Bent or dirty fiber", "High dB loss, link flapping", "Light meter, OTDR, inspection scope"]),
    C("must", "Copper Ethernet (twisted pair) is limited to 100 m per channel.", "")], ""),
  S("technical", "Technical explanation", "Signal loss in numbers", [
    UL("Loss is measured in decibels (dB); higher loss means weaker signal.", "Every connector, splice and metre adds loss to a fiber link; compare the total to the optic's loss budget.",
       "Crosstalk: NEXT (near end) and FEXT (far end) measure signal leaking between pairs.", "Improper termination (untwisting too much at the jack) increases crosstalk."),
    C("tip", "Measured fiber loss above the budget? Clean and inspect connectors first.", "")], ""),
  S("example", "Real-world example", "The workshop drop", [
    DEMO(("Symptom", "A PC in the workshop has frequent CRC errors; others are fine."), ("Observation", "The cable runs alongside a large motor's power feed."),
         ("Test", "The certifier passes on the bench run but fails NEXT in place."), ("Fix", "Reroute away from the motor and use shielded cable, properly grounded.")), C("compare", "CRC errors point to Layer 1 signal quality.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A newly installed run to a warehouse office is 140 m long and the link drops intermittently. What is the MOST likely cause?", ["Attenuation from exceeding the distance limit", "A duplex mismatch on the uplink port", "An incorrect VLAN on the access port", "DNS resolution failing for the office"], 0,
        ["Correct. Copper is limited to 100 m.", "Would cause late collisions, not distance issues.", "Would fail consistently, not intermittently.", "Layer 1 problem, not name resolution."], "Check the length.",
        [("Which tool BEST locates a break 60 m into a fiber run?", ["An OTDR", "A toner probe", "A loopback plug", "A Wi-Fi analyzer"], 0,
          ["Correct. It shows events by distance.", "Copper tracing.", "Port testing.", "Wireless."])])], ""),
 ] + tail(["'Any Cat cable works at any speed.' Category limits speed.", "'Fiber is immune to all problems.' Dirt, bends and loss matter.", "'CRC errors are a software bug.' Usually Layer 1."],
          ("Check the loss budget on fiber.", ""), ["Wrong type, bad pinout, attenuation, EMI/crosstalk, fiber dB loss.", "Cable tester, certifier, OTDR, light meter."],
          [("What does a high NEXT failure indicate?", ["Crosstalk between pairs near the tester", "The cable is too short to certify", "The fiber connector is dirty", "The DHCP scope is exhausted"], 0, ["Correct.", "Not a NEXT fail.", "Copper test.", "Unrelated."]),
           ("A link negotiates only 100 Mbps on a 1 Gbps port. A likely physical cause is:", ["A damaged or miswired pair", "An incorrect default gateway", "A duplicate IP address", "A missing DNS PTR record"], 0, ["Correct. Gigabit needs all four pairs.", "Layer 3.", "Layer 3.", "DNS."]),
           ("What unit is used to measure signal loss?", ["Decibels (dB)", "Megahertz (MHz)", "Ohms per pair", "Packets per second"], 0, ["Correct.", "Frequency.", "Resistance.", "Throughput."]),
           ("Excessive untwisting at the jack mainly increases:", ["Crosstalk", "Latency", "Jitter at Layer 7", "DHCP lease time"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Single-mode optics connected with multimode cable will MOST likely show:", ["High loss and no or unstable link", "A normal link at full speed", "A DNS resolution failure", "An IP address conflict"], 0, ["Correct.", "Mismatch causes problems.", "Layer 7.", "Layer 3."])]))

L3 = mk(M, 3, ["5.2"], "Interface counters and port status", SRC,
 head("Reading what the port tells you", ["A switch keeps counters for every port: errors, drops and status. Reading them turns 'the network is slow' into a specific cause."],
      ("Expect counter output and a question about the cause.", ""),
      ["Interpret CRC errors, runts, giants and drops", "Recognise err-disabled, administratively down and suspended ports", "Identify duplex mismatches"],
      ("Classic: late collisions on one side = duplex mismatch; increasing CRC errors = physical issue.", "")) + [
  S("concept", "Conceptual explanation", "Counters", [
    T(["Counter", "Meaning", "Likely cause"], ["CRC errors", "Frames failed the checksum", "Bad cable, EMI, bad transceiver"], ["Runts", "Frames under 64 bytes", "Collisions, duplex mismatch"],
      ["Giants", "Frames over the MTU", "MTU mismatch (jumbo frames on one side)"], ["Output drops / discards", "Frames discarded when buffers are full", "Congestion"], ["Late collisions", "Collisions after the first 64 bytes", "Duplex mismatch or too-long cable"]),
    C("must", "One counter value means little; watch whether it is increasing.", "")], ""),
  S("technical", "Technical explanation", "Port status", [
    T(["Status", "Meaning", "Typical fix"], ["Administratively down", "Shut down in configuration", "no shutdown if it should be up"], ["Err-disabled", "Disabled by a protection feature (port security, BPDU guard)", "Fix the cause, then reset the port"],
      ["Suspended", "LACP member not bundling (mismatched settings)", "Match speed, duplex and LACP mode"], ["Down/down (not connect)", "No physical link", "Check cable, far-end device, transceiver"]),
    C("tip", "Err-disabled ports stay down until reset; find the trigger first or it will happen again.", "")], ""),
  S("example", "Real-world example", "The slow server", [
    LOG(["Gi1/0/12 is up, line protocol is up", "  Full-duplex, 1000Mb/s", "  0 runts, 0 giants", "  1843 input errors, 1843 CRC", "  0 late collision", "(server side: Half-duplex, 100Mb/s, 412 late collisions)"]),
    C("compare", "CRC errors on the switch and late collisions on the server point to a duplex mismatch caused by hard-coded settings. Set both sides to auto (or both to the same fixed values).", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A port connected to a user PC shows err-disabled after someone plugged in a small switch. What is the MOST likely trigger?", ["BPDU guard or port security on the access port", "A DNS server failing to respond to the PC's queries", "A misconfigured default gateway", "An expired DHCP lease on the PC"], 0,
        ["Correct. These protections disable the port.", "Doesn't change port status.", "Layer 3 config doesn't disable ports.", "Doesn't change port status."], "Protection features.",
        [("Giants are increasing on a port. What is the MOST likely cause?", ["An MTU mismatch between the two sides", "A cable longer than 100 metres", "A DHCP scope that has run out", "STP electing a new root bridge"], 0,
          ["Correct.", "Usually CRC errors.", "Layer 3.", "Not a frame-size issue."])])], ""),
 ] + tail(["'Up/up means healthy.' Counters may show errors.", "'Err-disabled fixes itself.' It needs a reset (or auto-recovery).", "'Output drops mean a bad cable.' Usually congestion."],
          ("Clear counters, then watch whether they increase.", ""), ["CRC, runts, giants, drops, late collisions.", "Admin down, err-disabled, suspended, not connected."],
          [("What does 'administratively down' mean?", ["The port is shut down in the configuration", "The cable has been unplugged at the far end", "The port failed a BPDU guard check", "The LACP partner is misconfigured"], 0, ["Correct.", "Down/down.", "Err-disabled.", "Suspended."]),
           ("Rising output discards during busy hours MOST likely indicate:", ["Congestion on the interface", "A miswired pair in the cable", "A duplicate MAC address", "A bad DNS record"], 0, ["Correct.", "CRC errors.", "Unrelated.", "Unrelated."]),
           ("An LACP member port shows 'suspended'. What should be checked?", ["Speed, duplex and LACP settings on both ends", "The DNS suffix search list on all clients", "The DHCP option 3 value in the scope", "The Wi-Fi channel width on the APs"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Late collisions on a full-duplex network usually indicate:", ["A duplex mismatch", "An MTU mismatch", "Correct operation", "DNS poisoning"], 0, ["Correct.", "Giants.", "No collisions expected.", "Unrelated."]),
           ("Runts are frames that are:", ["Smaller than 64 bytes", "Larger than the MTU", "Tagged with VLAN 1", "Sent to broadcast addresses"], 0, ["Correct.", "Giants.", "No.", "No."])]))

L4 = mk(M, 4, ["5.2"], "PoE and transceiver issues", SRC,
 head("Power and optics", ["A new camera won't power on; a new uplink won't come up. Both are common installs that fail for physical reasons: not enough power, or mismatched optics."],
      ("Expect power budget maths and transceiver mismatch questions.", ""),
      ["Compare PoE standards and power budgets", "Diagnose PoE failures", "Diagnose transceiver mismatches and signal strength issues"],
      ("Classic: new PTZ camera won't start on an 802.3af switch = needs PoE+ or more.", "")) + [
  S("concept", "Conceptual explanation", "PoE standards", [
    T(["Standard", "Name", "Power at PSE (per port)"], ["802.3af", "PoE", "15.4 W"], ["802.3at", "PoE+", "30 W"], ["802.3bt Type 3", "PoE++", "60 W"], ["802.3bt Type 4", "PoE++", "90-100 W"]),
    C("must", "The switch also has a total PoE budget; many devices together can exceed it even if each port could supply enough.", "")], ""),
  S("technical", "Technical explanation", "Transceiver checks", [
    UL("Match the optic type (SR, LR and so on) to the fiber type and distance.", "Match the wavelength at both ends; BiDi optics must be complementary pairs.", "Match speed: a 10G optic won't link to a 1G optic.",
       "Check received light (dBm) in the interface's transceiver details against the optic's range.", "Some switches reject unsupported third-party optics."),
    C("tip", "Too much light can also be a problem on short single-mode runs with long-range optics; attenuators fix it.", "")], ""),
  S("example", "Real-world example", "Cameras going dark", [
    DEMO(("Symptom", "Cameras 21-24 on a 24-port switch stay off; 1-20 work."), ("Check", "The switch's PoE budget is 370 W; 20 cameras x 18 W = 360 W used."),
         ("Cause", "Budget exhausted, not a port fault."), ("Fix", "Move four cameras to another switch or add a power supply/upgrade to a higher budget.")), C("compare", "Per-port limit vs. total budget: check both.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "An AP that needs 25 W powers up on some ports but reboots repeatedly on an older 802.3af switch. What is the MOST likely cause?", ["The port supplies too little power for the AP", "The AP is configured with a wrong SSID", "The DHCP server is out of addresses", "The switch has a duplicate VLAN name"], 0,
        ["Correct. 802.3af supplies 15.4 W; it needs PoE+.", "Wouldn't cause reboots.", "Wouldn't cause power cycling.", "Wouldn't affect power."], "Compare power needed with power supplied.",
        [("A new 10 km fiber uplink won't come up. One end has an LR optic and the other an SR optic. What is the problem?", ["The transceiver types don't match", "The VLAN is not allowed on the trunk", "The STP root bridge is wrong", "The DNS server is unreachable"], 0,
          ["Correct. SR is multimode short range; LR is single-mode long range.", "Link would still come up.", "Link would still come up.", "Unrelated to link state."])])], ""),
 ] + tail(["'Any PoE port powers any device.' Check class and standard.", "'If the light is on, the optic is fine.' Check dBm levels.", "'Third-party optics always work.' Some switches reject them."],
          ("Check the switch's total PoE budget, not just the port.", ""), ["802.3af 15.4 W, at 30 W, bt 60/90-100 W.", "Match optic type, wavelength, speed; check dBm."],
          [("Which standard supplies up to 30 W per port?", ["802.3at (PoE+)", "802.3af (PoE)", "802.3bt Type 4", "802.11ax"], 0, ["Correct.", "15.4 W.", "Up to 90-100 W.", "Wi-Fi 6."]),
           ("Twenty-four devices draw 20 W each on a switch with a 400 W PoE budget. What happens?", ["Some devices won't get power", "All devices power up normally", "The switch converts to 802.3bt", "Devices fall back to Wi-Fi"], 0, ["Correct. 480 W needed.", "Exceeds budget.", "No.", "No."]),
           ("Received optical power is far below the optic's range. What should be checked FIRST?", ["Dirty or damaged fiber connectors", "The DHCP lease duration", "The VLAN trunk allowed list", "The NTP server setting"], 0, ["Correct.", "No.", "No.", "No."]),
           ("BiDi transceivers on a single strand must be:", ["Complementary wavelength pairs", "Identical part numbers", "Copper SFP modules", "Running half duplex"], 0, ["Correct.", "Same wavelengths wouldn't work.", "Fiber.", "No."]),
           ("A switch shows 'unsupported transceiver' for a new optic. What is MOST likely?", ["The switch rejects that third-party optic", "The fiber patch cable is too short for it", "The PoE budget on the switch is exhausted", "The port is in the wrong VLAN"], 0, ["Correct.", "Different symptom.", "Unrelated.", "Unrelated."])], "Module 18 complete."))

LESSONS = [L1, L2, L3, L4]
