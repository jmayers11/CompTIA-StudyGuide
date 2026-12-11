from n10lib import *

SRC = ["CompTIA Network+ N10-009 exam objectives (2.4)", "ANSI/TIA-942 data centre infrastructure overview", "ASHRAE thermal guidelines for data processing environments (overview)"]
M = "m11"; O = ["2.4"]

L1 = mk(M, 1, O, "MDF, IDF, racks and cabling", SRC,
 head("Where the network lives", ["Every building has a main equipment room where outside lines arrive and the core gear sits, and smaller closets on each floor that serve the desks nearby. Getting those rooms, racks and cables right prevents years of problems."],
      ("Installation questions are about location, airflow and keeping cabling organised and secure.", ""),
      ["Compare the MDF and IDFs", "Plan rack size and airflow direction", "Describe patch panels and fiber distribution panels", "Explain why racks should lock"],
      ("Expect: 'main room where the ISP line enters' = MDF; 'per-floor closet' = IDF.", "")) + [
  S("concept", "Conceptual explanation", "MDF and IDF", [
    T(["Room", "Contains", "Typical location"], ["MDF (main distribution frame)", "Core switches/routers, ISP demarcation, main patching", "One per building or campus"],
      ["IDF (intermediate distribution frame)", "Access switches and patch panels for nearby desks", "One or more per floor"]),
    C("must", "IDFs connect back to the MDF, usually over fiber.", "Each IDF should be within copper reach (100 m) of the desks it serves.")], ""),
  S("technical", "Technical explanation", "Racks, airflow and panels", [
    UL("Rack height is measured in rack units (U): 1U = 1.75 inches; 42U is a common full-height rack.", "Hot aisle/cold aisle: equipment intakes face the cold aisle and exhausts face the hot aisle.",
       "Port-side intake vs. port-side exhaust: switch fans must match how the rack is oriented, or hot air gets recycled into the intakes.", "Patch panels terminate permanent copper runs; fiber distribution panels do the same for fiber.",
       "Lockable racks and rooms stop unauthorised changes and theft."),
    C("tip", "Switches overheating in an otherwise cool room? Check the fan direction against the aisle layout.", "")], ""),
  S("example", "Real-world example", "The overheating IDF", [
    DEMO(("Symptom", "A floor's access switch reboots on hot afternoons."), ("Inspection", "The switch is installed with ports facing the cold aisle, but it's a port-side exhaust model."),
         ("Effect", "It blows hot air into the cold aisle and pulls in its own exhaust."), ("Fix", "Replace the fan modules with port-side intake or turn the switch round; temperatures drop.")), C("compare", "Airflow direction must match the rack layout.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Where does the ISP's circuit normally terminate in a building?", ["The MDF", "An IDF on the top floor", "The guest Wi-Fi closet", "Each user's desk"], 0,
        ["Correct. The MDF holds the main demarc and core equipment.", "IDFs serve local floors.", "Not a standard location.", "Users connect to the network, not the ISP circuit."], "Main versus intermediate.",
        [("How tall is one rack unit (1U)?", ["1.75 inches", "1 inch", "2.5 inches", "19 inches"], 0, ["Correct.", "Too small.", "Too large.", "That's the standard rack width."])])], ""),
 ] + tail(["'Any switch orientation works.' Airflow direction must match the aisle layout.", "'IDFs connect to the internet directly.' They connect back to the MDF.", "'Patch panels are active devices.' They're passive termination points."],
          ("19 inches is rack width; 1U is 1.75 inches high.", ""), ["MDF: core and demarc; IDF: per-floor access.", "Rack units 1.75 in; 42U common.", "Match port-side intake/exhaust to hot and cold aisles.", "Patch and fiber distribution panels; lock racks."],
          [("What usually connects IDFs back to the MDF?", ["Fiber uplinks", "Coaxial TV cable", "Telephone RJ11 lines", "Bluetooth links"], 0, ["Correct.", "Not for uplinks.", "Too slow.", "No."]),
           ("In hot aisle/cold aisle design, where should equipment intakes face?", ["The cold aisle", "The hot aisle", "The ceiling", "Any direction"], 0, ["Correct.", "Would pull in hot air.", "Not the design.", "No."]),
           ("Which panel terminates permanent fiber runs?", ["Fiber distribution panel", "Power distribution unit", "Patch cable organiser", "KVM switch"], 0, ["Correct.", "Power.", "Cable management.", "Console sharing."]),
           ("Why should network racks be lockable?", ["To prevent unauthorised changes and theft", "To improve the cooling airflow", "To increase PoE power budgets", "To reduce electromagnetic interference"], 0, ["Correct.", "No.", "No.", "No."]),
           ("A building has one main equipment room and a closet on each floor. What are the closets called?", ["IDFs", "MDFs", "DMZs", "SANs"], 0, ["Correct.", "There's one MDF.", "A network zone.", "Storage networks."])]))

L2 = mk(M, 2, O, "Power: UPS, PDU and load", SRC,
 head("Keeping the lights on", ["A one-second power blip can reboot every switch in a closet and drop every phone call. Uninterruptible power supplies, PDUs and careful load planning prevent that."],
      ("Power planning questions test what each device does and whether a circuit can handle the load.", ""),
      ["Explain the role of a UPS", "Explain the role of a PDU", "Calculate whether power load fits a circuit", "Consider voltage requirements"],
      ("Expect: short outage protection = UPS; distributing power to devices in a rack = PDU.", "")) + [
  S("concept", "Conceptual explanation", "UPS and PDU", [
    T(["Device", "Job"], ["UPS", "Batteries keep equipment running through outages and smooth out power problems until power returns or a generator starts"],
      ["PDU", "Distributes power to devices in a rack; metered and switched models report load and allow remote outlet control"]),
    C("must", "A UPS bridges short outages; a generator covers long ones.", "")], ""),
  S("technical", "Technical explanation", "Load and voltage", [
    UL("Add up the power draw (watts) of every device on a circuit or UPS and leave headroom (for example, keep under about 80% of capacity).", "UPS runtime falls as load rises.",
       "Voltage must match: many data-centre PDUs run at 208 V or 230 V; office outlets in North America are 120 V.", "Dual power supplies on critical switches should connect to separate PDUs fed by separate circuits."),
    C("tip", "New PoE switch keeps tripping the breaker? Recalculate the total load including PoE.", "")], ""),
  S("example", "Real-world example", "Adding a PoE switch", [
    DEMO(("Plan", "A 48-port PoE switch can draw up to about 900 W with full PoE."), ("Check", "The rack's UPS is 1500 VA / about 1000 W and already carries 600 W."),
         ("Problem", "Adding the switch would overload the UPS."), ("Fix", "Upgrade the UPS or move the switch to a second UPS and PDU.")), C("compare", "UPS protects; PDU distributes.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which device keeps switches running for a few minutes during a power cut until a generator starts?", ["UPS", "PDU", "Patch panel", "Surge-only power strip"], 0,
        ["Correct.", "A PDU only distributes power.", "Passive cabling.", "No battery backup."], "Battery backup.",
        [("A critical switch has two power supplies. How should they be connected?", ["To separate PDUs on separate circuits", "Both to the same PDU outlet strip", "One to a UPS, one unplugged", "Both to a wall outlet"], 0,
          ["Correct. That removes a single point of failure.", "Same PDU is a single point of failure.", "Then there's no redundancy.", "No UPS protection."])])], ""),
 ] + tail(["'A UPS runs equipment for hours.' Usually minutes, depending on load.", "'A PDU provides backup power.' It only distributes power.", "'Voltage doesn't matter.' Equipment and PDUs must match the supply."],
          ("Plan load with headroom; runtime drops as load rises.", ""), ["UPS: battery bridge for outages.", "PDU: distributes power, often metered or switched.", "Sum the load; match voltage; separate redundant supplies."],
          [("What happens to UPS runtime as more equipment is added?", ["It decreases", "It increases", "It stays the same", "It doubles"], 0, ["Correct.", "No.", "No.", "No."]),
           ("What can a switched PDU do that a basic one can't?", ["Turn individual outlets on and off remotely", "Provide several hours of battery backup", "Convert fiber uplinks to copper ports", "Assign IP addresses to connected devices"], 0, ["Correct.", "That's a UPS.", "Media converter.", "DHCP."]),
           ("Which device protects against short outages?", ["UPS", "Patch panel", "Media converter", "Wireless controller"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Why leave headroom when planning circuit load?", ["To avoid tripping breakers and overloading equipment", "To make PoE deliver power to devices faster", "To lower network latency across the switch", "To reduce attenuation on long copper runs"], 0, ["Correct.", "No.", "No.", "No."]),
           ("A rack's PDU is rated for 208 V. What must be true?", ["The circuit and devices must support 208 V", "Only 120 V devices can be connected", "The PDU will work on any voltage", "Voltage only matters for fiber"], 0, ["Correct.", "Mismatch.", "Not true.", "No."])]))

L3 = mk(M, 3, O, "Environmental controls", SRC,
 head("Heat, humidity and fire", ["Network rooms are often cupboards that were never meant to hold electronics. Heat, humidity and the wrong fire suppression can destroy equipment faster than any cyberattack."],
      ("Environmental questions focus on safe ranges and choosing suppression that won't wreck the equipment.", ""),
      ["Explain why temperature and humidity matter", "Compare fire suppression options for equipment rooms", "Recommend environmental monitoring"],
      ("Expect: low humidity = static; high humidity = condensation; equipment rooms often use clean-agent suppression.", "")) + [
  S("concept", "Conceptual explanation", "Temperature and humidity", [
    UL("Too hot: devices throttle, fail early or shut down.", "Too dry (low humidity): electrostatic discharge risk.", "Too humid: condensation and corrosion.",
       "Common guidance keeps equipment rooms roughly in the high-60s to high-70s °F (about 18-27 °C) with moderate humidity; follow the equipment and standards guidance for your site."),
    C("must", "Low humidity = static risk; high humidity = condensation risk.", "")], ""),
  S("technical", "Technical explanation", "Fire suppression", [
    T(["Type", "Notes"], ["Clean agent (gas)", "Suppresses fire without water damage; common in server rooms"], ["Pre-action sprinkler", "Pipes fill with water only after a detection event; reduces accidental discharge"],
      ["Wet-pipe sprinkler", "Always full of water; simple but risky for electronics"], ["Handheld extinguishers", "Use a type rated for electrical fires"]),
    C("tip", "Need to suppress fire without damaging equipment = clean agent.", "")], ""),
  S("example", "Real-world example", "Monitoring a closet", [
    DEMO(("Sensor", "A temperature and humidity sensor reports to the monitoring system."), ("Alert", "Temperature rises after the building's air conditioning is switched off at weekends."),
         ("Action", "Facilities add a dedicated cooling unit for the closet."), ("Prevention", "Alerts now fire before temperatures reach unsafe levels.")), C("compare", "Monitor first; you can't fix what you don't measure.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A server room needs fire suppression that won't damage electronics with water. What fits BEST?", ["A clean-agent gas system", "A wet-pipe sprinkler system", "A standard water extinguisher", "Opening the windows"], 0,
        ["Correct.", "Water damages equipment.", "Not for electrical fires.", "Not suppression."], "No water.",
        [("Which risk increases when humidity is very low?", ["Electrostatic discharge", "Condensation", "Corrosion", "Water leaks"], 0, ["Correct.", "That's high humidity.", "That's high humidity.", "Unrelated."])])], ""),
 ] + tail(["'Colder is always better.' Overcooling wastes energy and can cause condensation.", "'Any extinguisher works on equipment.' Use one rated for electrical fires.", "'Network closets don't need monitoring.' They often have the worst cooling."],
          ("Pre-action sprinklers fill with water only after detection.", ""), ["Keep temperature and humidity in safe ranges.", "Low humidity: static; high humidity: condensation.", "Clean-agent suppression protects equipment."],
          [("Which suppression system fills its pipes with water only after a detection event?", ["Pre-action", "Wet-pipe", "Clean agent", "Handheld CO2 only"], 0, ["Correct.", "Always full.", "Gas, no pipes of water.", "Not a pipe system."]),
           ("What is the main risk of high humidity in an equipment room?", ["Condensation and corrosion", "Electrostatic discharge", "Faster CPU speeds", "Shorter cable runs"], 0, ["Correct.", "Low humidity.", "No.", "No."]),
           ("Why monitor temperature in network closets?", ["To catch cooling failures before equipment fails", "To improve Wi-Fi signal strength on the floor", "To shorten DHCP lease times for the closet", "To make spanning tree converge more quickly"], 0, ["Correct.", "No.", "No.", "No."]),
           ("What may happen to a switch that gets too hot?", ["It throttles, fails early or shuts down", "It routes packets faster to save time", "It assigns new VLANs to its ports", "It turns on jumbo frames automatically"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Which is MOST appropriate in a room full of network equipment?", ["Clean-agent suppression with environmental sensors", "Wet-pipe sprinklers above every rack only", "No fire suppression system of any kind", "Water extinguishers mounted beside each rack"], 0, ["Correct.", "Risky.", "Unsafe.", "Wrong type."])], "Module 11 complete."))

LESSONS = [L1, L2, L3]
