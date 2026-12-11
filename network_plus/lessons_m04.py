from n10lib import *

SRC = ["CompTIA Network+ N10-009 exam objectives (1.5)", "ANSI/TIA-568 structured cabling standards (overview)", "IEEE 802.3 and 802.11 standards overviews"]
M = "m04"; O = ["1.5"]

L1 = mk(M, 1, O, "Copper cabling and categories", SRC,
 head("Why the cable category matters", ["A new 10 Gbps switch is installed, but the links to desks only come up at 1 Gbps. Nobody changed the cabling, which was installed fifteen years ago as Cat 5e."],
      ("The cable decides the maximum speed and distance before any configuration does.", "Many 'slow link' tickets are really cabling tickets."),
      ["Match copper categories to their speeds and distances", "Compare UTP and STP", "Explain plenum versus non-plenum cable", "Describe coaxial and twinax (DAC) uses"],
      ("Expect 'which cable meets this requirement' questions with speed, distance or fire-code clues.", "")) + [
  S("concept", "Conceptual explanation", "Twisted-pair categories", [
    T(["Category", "Typical maximum speed", "Distance", "Notes"],
      ["Cat 5", "100 Mbps", "100 m", "Legacy"], ["Cat 5e", "1 Gbps", "100 m", "Common in older buildings"],
      ["Cat 6", "1 Gbps (10 Gbps up to about 55 m)", "100 m at 1 Gbps", "Better crosstalk performance"],
      ["Cat 6a", "10 Gbps", "100 m", "Common choice for new installs"], ["Cat 7", "10 Gbps", "100 m", "Shielded design"],
      ["Cat 8", "25/40 Gbps", "About 30 m", "Short data-centre runs"]),
    C("must", "The standard maximum length for a twisted-pair Ethernet run is 100 m (328 ft).", "Longer runs need a switch, repeater or fiber.")], "Walk the table top to bottom."),
  S("technical", "Technical explanation", "Shielding, fire codes and other copper", [
    UL("UTP (unshielded twisted pair) relies on the twists to cancel interference; it's cheaper and most common.",
       "STP (shielded twisted pair) adds foil or braid shielding for electrically noisy areas such as factories; the shield must be grounded.",
       "Plenum-rated cable has a fire-resistant jacket that produces less toxic smoke; it's required in air-handling spaces such as above drop ceilings used for return air.",
       "Coaxial cable (with F-type connectors) is used for cable modems and TV; BNC connectors appear on older coax and some video equipment.",
       "Direct attach copper (DAC) twinax cables connect switches and servers over short distances in a rack, with transceivers built into the ends."),
    C("compare", "Plenum vs. non-plenum is about fire safety, not speed.", "If the question mentions the space above a ceiling used for airflow, the answer is plenum.")], ""),
  S("example", "Real-world example", "Fixing the 1 Gbps desks", [
    DEMO(("Check", "A cable tester certifies the existing runs as Cat 5e."), ("Option", "Replacing the runs with Cat 6a supports 10 Gbps over the full 100 m."),
         ("Ceiling", "The new runs pass through a return-air plenum, so plenum-rated Cat 6a is required."), ("Result", "Links come up at 10 Gbps and the install passes the fire inspection.")),
    C("tip", "Speed requirement + distance + environment (noise, fire code) together pick the cable.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A new 10 Gbps link must run 90 m through a return-air ceiling space. Which cable fits BEST?",
        ["Plenum-rated Cat 6a", "Non-plenum Cat 6a", "Plenum-rated Cat 5e", "Non-plenum Cat 8"], 0,
        ["Correct. Cat 6a supports 10 Gbps at up to 100 m, and plenum rating is required in air-handling space.", "Non-plenum cable doesn't meet the fire code in that space.", "Cat 5e is rated for 1 Gbps.", "Cat 8 is limited to about 30 m and this isn't plenum rated."],
        "Check speed, distance and the location.",
        [("Which cable connects two top-of-rack switches 3 m apart with built-in transceivers?", ["Direct attach copper (twinax)", "RG-6 coaxial cable", "Cat 5 patch cable", "Single-mode fiber pair"], 0,
          ["Correct. DAC twinax is designed for short in-rack links.", "RG-6 coax is for cable TV and modems.", "Cat 5 is too slow for modern switch uplinks.", "Fiber works but needs separate transceivers; DAC is the described option."])])], ""),
 ] + tail(["'Shielded cable is always better.' Poorly grounded shielding can make interference worse.", "'Cat 6 always means 10 Gbps.' Only up to about 55 m.", "'Plenum cable is faster.' It's about fire safety."],
          ("The 100 m limit applies to the whole channel, including patch cords.", ""),
          ["Cat 5e 1 Gbps, Cat 6a 10 Gbps at 100 m, Cat 8 up to 40 Gbps at about 30 m.", "UTP is common; STP for noisy areas.", "Plenum jackets for air-handling spaces.", "Coax uses F-type or BNC; DAC twinax for short rack links."],
          [("What is the maximum standard length for a twisted-pair Ethernet run?", ["100 m", "55 m", "185 m", "500 m"], 0, ["Correct.", "55 m is the Cat 6 limit at 10 Gbps.", "185 m is an old thin coax limit.", "500 m is an old thick coax limit."]),
           ("Which category is the usual minimum for 10 Gbps over 100 m?", ["Cat 6a", "Cat 5e", "Cat 6", "Cat 5"], 0, ["Correct.", "Cat 5e is rated for 1 Gbps.", "Cat 6 reaches 10 Gbps only to about 55 m.", "Cat 5 is 100 Mbps."]),
           ("Why would a technician choose STP over UTP?", ["The run passes near heavy electrical noise", "The run is longer than 100 metres", "The link must carry more than 40 Gbps", "The cable must plug into an F-type jack"], 0,
            ["Correct. Shielding helps in noisy environments.", "Shielding doesn't extend the 100 m limit.", "Shielding doesn't raise the speed category.", "F-type is a coax connector."]),
           ("Which connector does a cable modem typically use for the coax line?", ["F-type", "RJ45", "LC", "ST"], 0, ["Correct.", "RJ45 is twisted-pair Ethernet.", "LC is fiber.", "ST is fiber."]),
           ("What does a plenum rating indicate?", ["Fire-resistant, low-smoke jacket", "Extra shielding against noise", "Support for 40 Gbps speeds", "Waterproof outdoor jacket"], 0, ["Correct.", "That's STP.", "Speed comes from category.", "Outdoor rating is different."])]))

L2 = mk(M, 2, O, "Fiber: single-mode and multimode", SRC,
 head("When copper isn't enough", ["Two buildings 800 m apart need a 10 Gbps link. Copper stops at 100 m. Fiber is the answer, but which kind?"],
      ("Fiber is immune to electrical interference and carries signals much further than copper.", "Choosing the wrong fiber type is a common and expensive mistake."),
      ["Compare single-mode and multimode fiber", "Recognise SC, LC, ST and MPO connectors", "Choose fiber for distance and speed requirements"],
      ("Distance clues decide most fiber questions: kilometres = single-mode, a few hundred metres = multimode.", "")) + [
  S("concept", "Conceptual explanation", "Single-mode vs. multimode", [
    T(["", "Single-mode (SMF)", "Multimode (MMF)"], ["Core", "Very small (about 9 microns)", "Larger (50 or 62.5 microns)"],
      ["Light source", "Laser", "LED or VCSEL"], ["Distance", "Kilometres", "Hundreds of metres"], ["Typical jacket colour", "Yellow", "Orange or aqua"], ["Cost", "Optics cost more", "Cheaper optics"]),
    C("must", "Long distance = single-mode; short, cheaper runs inside a building or data centre = multimode.", "")], ""),
  S("technical", "Technical explanation", "Fiber connectors", [
    DIAG(SVG("Fiber connectors", 420, 290, [
      ("lc", 10, 10, 400, 60, "LC (local connector)", "Small, latching; common on SFPs", True), ("sc", 10, 80, 400, 60, "SC (subscriber connector)", "Square, push-pull"),
      ("st", 10, 150, 400, 60, "ST (straight tip)", "Round, twist-lock bayonet"), ("mpo", 10, 220, 400, 60, "MPO (multi-fiber push on)", "Many fibers in one connector", True)]), {
      "lc": "LC is small and latches like an RJ45. It's the most common connector on modern SFP transceivers.",
      "sc": "SC is square and pushes in and pulls out. Still common on patch panels and some ISP equipment.",
      "st": "ST is round and twists to lock, like a BNC. Mostly found on older installations.",
      "mpo": "MPO holds 12 or more fibers in one connector, used for high-speed links such as 40/100 Gbps and dense data-centre cabling."}),
    C("remember", "Fiber links use a pair (transmit and receive). Swapping them (TX/RX reversed) stops the link coming up.", "You'll see this again in troubleshooting (5.2).")], ""),
  S("example", "Real-world example", "Connecting two buildings", [
    DEMO(("Requirement", "800 m between buildings, 10 Gbps."), ("Choice", "Multimode is marginal or too short at that distance for 10 Gbps, so single-mode fiber with 10G long-reach SFP+ optics is chosen."),
         ("Connectors", "The patch panels and SFP+ modules use LC connectors."), ("Verify", "The link comes up; light levels on both ends are within spec.")),
    C("tip", "Match the optic to the fiber: a single-mode optic on multimode fiber (or the reverse) is a classic transceiver mismatch.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A campus link must run 5 km between buildings at 10 Gbps. Which media should be used?", ["Single-mode fiber", "Multimode fiber", "Cat 6a twisted pair", "RG-6 coaxial cable"], 0,
        ["Correct. Single-mode fiber carries signals for kilometres.", "Multimode is limited to hundreds of metres.", "Copper stops at 100 m.", "Coax isn't used for this."], "Kilometres means...",
        [("Which fiber connector is small, latching and most common on SFP modules?", ["LC", "ST", "BNC", "F-type"], 0, ["Correct.", "ST is a twist-lock fiber connector.", "BNC is coax.", "F-type is coax."])])], ""),
 ] + tail(["'Multimode goes further because it carries more modes.' The opposite: more modes cause dispersion, limiting distance.", "'Fiber needs shielding from interference.' Light isn't affected by EMI.", "'Any SFP works with any fiber.' Optics are made for single-mode or multimode."],
          ("Yellow jacket usually means single-mode; orange or aqua usually multimode.", "Colours are conventions; always check the label."),
          ["Single-mode: laser, small core, kilometres.", "Multimode: LED/VCSEL, larger core, hundreds of metres.", "Connectors: LC, SC, ST, MPO.", "Fiber is immune to EMI; TX/RX pairs must match."],
          [("Which fiber type uses a laser light source and supports the longest distances?", ["Single-mode", "Multimode", "Plastic optical", "Twinax"], 0, ["Correct.", "Multimode is shorter range.", "Not the exam's long-distance answer.", "Twinax is copper."]),
           ("Which connector holds many fibers in one ferrule for high-density links?", ["MPO", "LC", "SC", "RJ11"], 0, ["Correct.", "LC is one fiber per side of a duplex pair.", "SC is a single-fiber connector.", "RJ11 is for phone lines."]),
           ("Why is fiber a good choice near heavy machinery?", ["It is immune to electromagnetic interference", "It is cheaper than copper per metre", "It needs no transceivers at either end", "It can carry power to devices like PoE"], 0, ["Correct.", "Fiber is usually more expensive.", "Fiber always needs optics.", "Fiber doesn't carry power."]),
           ("A link won't come up after new fiber patch cords were installed, and both optics show no light received. What should be checked FIRST?", ["Whether TX and RX are swapped", "Whether the VLAN is correct", "Whether DNS resolves the switch", "Whether the DHCP scope is full"], 0, ["Correct.", "VLANs don't affect physical link.", "DNS doesn't affect link.", "DHCP doesn't affect link."]),
           ("Which connector uses a twist-lock bayonet?", ["ST", "LC", "SC", "MPO"], 0, ["Correct.", "LC latches.", "SC pushes and pulls.", "MPO pushes on."])]))

L3 = mk(M, 3, O, "Transceivers and connectors", SRC,
 head("The module that makes the port work", ["A switch has empty SFP cages. Whether a port speaks copper or fiber, 1 Gbps or 100 Gbps, depends on the transceiver plugged in."],
      ("Transceivers let one switch model serve many cable types and speeds.", ""),
      ["Compare SFP and QSFP form factors", "Explain Ethernet versus Fibre Channel transceivers", "Match copper connectors RJ11, RJ45, F-type and BNC to their uses"],
      ("Expect 'which transceiver' questions with speed or protocol clues, and connector identification.", "")) + [
  S("concept", "Conceptual explanation", "Form factors", [
    T(["Form factor", "Typical speeds", "Notes"], ["SFP", "1 Gbps", "Small form-factor pluggable"], ["SFP+", "10 Gbps", "Same size as SFP, faster"],
      ["SFP28", "25 Gbps", "Common server uplink"], ["QSFP / QSFP+", "40 Gbps", "Quad: four lanes in one module"], ["QSFP28", "100 Gbps", "Four 25 Gbps lanes"]),
    C("must", "Q in QSFP means quad: four lanes, so higher total speed than SFP.", "")], ""),
  S("technical", "Technical explanation", "Protocol and copper connectors", [
    UL("Transceivers are built for a protocol: Ethernet for LANs, Fibre Channel (FC) for storage area networks.", "RJ45 (8 pins) is the twisted-pair Ethernet connector.",
       "RJ11 (smaller, 4-6 positions) is for telephone lines and DSL.", "F-type screws on to coax for cable modems and TV.", "BNC is a bayonet coax connector, mostly legacy networking and video."),
    C("compare", "An FC transceiver plugs into a SAN switch; an Ethernet transceiver into a LAN switch. They aren't interchangeable.", "")], ""),
  S("example", "Real-world example", "Ordering optics", [
    DEMO(("Need", "Connect a server's 25 Gbps NIC to a top-of-rack switch."), ("Choice", "SFP28 optics or a 25G DAC cable."),
         ("Uplink", "The top-of-rack switch uplinks to the spine at 100 Gbps using QSFP28."), ("Storage", "The SAN array uses Fibre Channel transceivers on a separate FC switch.")),
    C("tip", "Check the switch's compatibility list; some vendors restrict third-party optics.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A switch needs a 40 Gbps uplink using a single module. Which form factor fits?", ["QSFP+", "SFP", "SFP+", "RJ45 copper port"], 0,
        ["Correct. QSFP+ carries four 10 Gbps lanes for 40 Gbps.", "SFP is 1 Gbps.", "SFP+ is 10 Gbps.", "Standard RJ45 ports don't reach 40 Gbps here."], "Q is for quad.",
        [("Which connector is used for a telephone or DSL line?", ["RJ11", "RJ45", "LC", "MPO"], 0, ["Correct.", "RJ45 is Ethernet.", "LC is fiber.", "MPO is multi-fiber."])])], ""),
 ] + tail(["'SFP and SFP+ are different sizes.' Same size, different speeds.", "'BNC is a fiber connector.' It's coax.", "'Any optic works in any switch.' Vendors may restrict optics; speed and fiber type must match."],
          ("RJ45 and RJ11 look similar; RJ11 is narrower and for phone lines.", ""),
          ["SFP 1G, SFP+ 10G, SFP28 25G, QSFP+ 40G, QSFP28 100G.", "Ethernet vs. Fibre Channel transceivers.", "RJ45 Ethernet, RJ11 phone, F-type and BNC coax."],
          [("Which form factor typically provides 10 Gbps?", ["SFP+", "SFP", "QSFP28", "QSFP+"], 0, ["Correct.", "SFP is 1 Gbps.", "QSFP28 is 100 Gbps.", "QSFP+ is 40 Gbps."]),
           ("Which protocol's transceivers are used with storage area network switches?", ["Fibre Channel", "Ethernet only", "Bluetooth", "802.11"], 0, ["Correct.", "SANs often use FC.", "Bluetooth is short-range wireless.", "802.11 is Wi-Fi."]),
           ("Which connector screws on to a coaxial cable modem line?", ["F-type", "BNC", "RJ45", "SC"], 0, ["Correct.", "BNC is a bayonet coax connector, not usual on modems.", "RJ45 is twisted pair.", "SC is fiber."]),
           ("What does the 'Q' in QSFP stand for?", ["Quad", "Quality", "Quick", "Queue"], 0, ["Correct. Four lanes.", "Not quality.", "Not quick.", "Not queue."]),
           ("Which connector is standard for twisted-pair Ethernet?", ["RJ45", "RJ11", "F-type", "ST"], 0, ["Correct.", "RJ11 is phone.", "F-type is coax.", "ST is fiber."])]))

L4 = mk(M, 4, O, "Wireless, cellular and satellite links", SRC,
 head("Links without cables", ["A construction site office needs internet. There's no cable or fiber nearby. The options are cellular, satellite or a point-to-point wireless bridge."],
      ("Each wireless option trades speed, latency and cost differently.", ""),
      ["Summarise 802.11 standards at a high level", "Compare cellular and satellite links", "Choose a wireless WAN option for a scenario"],
      ("Satellite latency and cellular backup are common scenario themes.", "Detailed Wi-Fi configuration is covered in Module 10.")) + [
  S("concept", "Conceptual explanation", "802.11 generations", [
    T(["Standard", "Wi-Fi name", "Bands"], ["802.11n", "Wi-Fi 4", "2.4 and 5 GHz"], ["802.11ac", "Wi-Fi 5", "5 GHz"], ["802.11ax", "Wi-Fi 6 / 6E", "2.4, 5 and (6E) 6 GHz"], ["802.11be", "Wi-Fi 7", "2.4, 5 and 6 GHz"]),
    C("must", "802.3 is wired Ethernet; 802.11 is wireless LAN.", "")], ""),
  S("technical", "Technical explanation", "Cellular and satellite", [
    UL("Cellular (4G LTE, 5G) provides mobile and fixed wireless broadband; often used as a backup WAN link.",
       "Geostationary (GEO) satellite sits about 36,000 km up; round-trip latency is around 600 ms, which hurts voice and interactive apps.",
       "Low Earth orbit (LEO) satellite constellations are much closer, with far lower latency.", "Weather can degrade satellite and some wireless links."),
    C("compare", "Satellite: wide coverage, high latency (GEO). Cellular: lower latency, depends on tower coverage.", "")], ""),
  S("example", "Real-world example", "The construction office", [
    DEMO(("Option 1", "5G fixed wireless: good speed and latency where coverage is strong."), ("Option 2", "GEO satellite: available anywhere, but video calls lag."),
         ("Decision", "5G as primary with a LEO satellite service as backup."), ("Note", "The firewall uses both links with failover.")), C("tip", "Remote site + no cable + voice calls matter = avoid GEO satellite as the primary link.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A remote site uses GEO satellite internet. Users complain that VoIP calls have long delays, though web pages eventually load. What is the MOST likely cause?",
        ["High latency inherent to geostationary satellite", "A duplex mismatch on the office switch port", "An expired DHCP lease on the phones", "Crosstalk on the Cat 6a patch cables"], 0,
        ["Correct. GEO satellite round trips are long, which hurts real-time traffic.", "Duplex issues cause errors on all traffic, not just delay.", "Expired leases cause loss of connectivity.", "Crosstalk causes errors, not consistent delay."], "Think about distance to the satellite.",
        [("Which IEEE standard family defines wireless LANs?", ["802.11", "802.3", "802.1Q", "802.1X"], 0, ["Correct.", "802.3 is Ethernet.", "802.1Q is VLAN tagging.", "802.1X is port-based access control."])])], ""),
 ] + tail(["'All satellite internet has high latency.' LEO services have much lower latency than GEO.", "'Wi-Fi 6E is just faster Wi-Fi 6.' It adds the 6 GHz band.", "'Cellular can't be a business link.' It's widely used as primary or backup WAN."],
          ("GEO latency is roughly 600 ms round trip.", ""), ["802.11 = Wi-Fi; Wi-Fi 6E and 7 add 6 GHz.", "Cellular is a common backup WAN.", "GEO satellite has high latency; LEO much lower."],
          [("Which wireless standard is known as Wi-Fi 6?", ["802.11ax", "802.11ac", "802.11n", "802.11g"], 0, ["Correct.", "802.11ac is Wi-Fi 5.", "802.11n is Wi-Fi 4.", "802.11g is older."]),
           ("Which WAN option is MOST affected by long latency?", ["Geostationary satellite", "5G cellular", "Metro fiber", "Cable broadband"], 0, ["Correct.", "5G latency is relatively low.", "Fiber is low latency.", "Cable is low latency."]),
           ("A company wants a WAN backup that doesn't depend on the same buried cables as its fiber link. What fits BEST?", ["A cellular (4G/5G) link", "A second fiber from the same conduit", "A longer Cat 6a run", "A faster SFP+ module"], 0, ["Correct. Diverse path.", "Same conduit shares the same failure.", "Copper can't reach the ISP.", "Optics don't add a path."]),
           ("Which band did Wi-Fi 6E add?", ["6 GHz", "900 MHz", "60 GHz", "3.5 GHz"], 0, ["Correct.", "Not 900 MHz.", "60 GHz is 802.11ad/ay.", "3.5 GHz is used by some cellular."]),
           ("Which standard family defines wired Ethernet?", ["802.3", "802.11", "802.15", "802.1X"], 0, ["Correct.", "802.11 is Wi-Fi.", "802.15 covers personal area networks like Bluetooth.", "802.1X is access control."])], "Module 4 complete."))

LESSONS = [L1, L2, L3, L4]
