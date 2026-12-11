from n10lib import *

SRC = ["CompTIA Network+ N10-009 exam objectives (2.3)", "IEEE 802.11 standard overviews, including 802.11h (DFS/TPC)", "Wi-Fi Alliance WPA3 specification overview"]
M = "m10"; O = ["2.3"]

L1 = mk(M, 1, O, "802.11 standards and frequency bands", SRC,
 head("Three bands, different trade-offs", ["A warehouse's Wi-Fi works near the office but fades among the racks; a conference room's Wi-Fi is fast but crowded. Much of that comes down to which frequency band clients use."],
      ("Lower frequencies travel further and through walls better; higher frequencies carry more data over shorter distances.", ""),
      ["Compare 2.4, 5 and 6 GHz", "Explain band steering", "Match Wi-Fi generations to bands"],
      ("Expect: 'longest range' = 2.4 GHz; 'most channels and least interference' = 6 GHz (5 GHz on older questions).", "")) + [
  S("concept", "Conceptual explanation", "Band comparison", [
    T(["Band", "Range", "Interference", "Channels", "Standards"], ["2.4 GHz", "Longest", "High (microwaves, Bluetooth, neighbours)", "Only 3 non-overlapping 20 MHz channels", "802.11b/g/n/ax/be"],
      ["5 GHz", "Medium", "Lower", "Many more channels", "802.11a/n/ac/ax/be"], ["6 GHz", "Shortest", "Lowest (newest band)", "Many wide channels", "Wi-Fi 6E and Wi-Fi 7"]),
    C("must", "2.4 GHz non-overlapping channels (in North America): 1, 6 and 11.", "")], ""),
  S("technical", "Technical explanation", "Band steering", [
    UL("Band steering encourages dual-band clients to use 5 GHz (or 6 GHz) instead of the crowded 2.4 GHz band.", "Older or 2.4 GHz-only devices, such as some IoT sensors, still connect on 2.4 GHz.",
       "Higher bands need more APs for the same coverage because of shorter range."),
    C("tip", "Crowded 2.4 GHz and modern clients = enable band steering.", "")], ""),
  S("example", "Real-world example", "The warehouse and the office", [
    DEMO(("Warehouse", "Handheld scanners need range among metal racks: 2.4 GHz with more APs placed along aisles."), ("Office", "Laptops and phones are steered to 5 and 6 GHz for speed."),
         ("Sensors", "Battery-powered sensors stay on 2.4 GHz."), ("Result", "Each band serves the devices it suits.")), C("compare", "Range: 2.4 > 5 > 6. Capacity: 6 > 5 > 2.4.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which set of 2.4 GHz channels doesn't overlap when using 20 MHz channels in North America?", ["1, 6 and 11", "1, 5 and 9", "2, 7 and 12", "3, 8 and 13"], 0,
        ["Correct.", "These overlap each other.", "These overlap and 12 isn't used in North America.", "13 isn't used in North America and these overlap."], "Five channels apart.",
        [("Which band gives the LONGEST range for the same transmit power?", ["2.4 GHz", "5 GHz", "6 GHz", "60 GHz"], 0, ["Correct.", "Shorter.", "Shortest of the three.", "Very short range."])])], ""),
 ] + tail(["'5 GHz always beats 2.4 GHz.' Not for range or wall penetration.", "'Wi-Fi 6 means 6 GHz.' Wi-Fi 6E added 6 GHz.", "'More channels on 2.4 GHz means no interference.' Only 1, 6 and 11 avoid overlap."],
          ("Only three non-overlapping 20 MHz channels on 2.4 GHz.", ""), ["2.4 GHz: range, interference, 3 clean channels.", "5 GHz: more channels, medium range.", "6 GHz: most capacity, shortest range.", "Band steering moves capable clients up."],
          [("What does band steering do?", ["Encourages dual-band clients onto higher bands", "Forces every client onto 2.4 GHz", "Turns off the 5 GHz radio at night", "Increases transmit power automatically"], 0,
            ["Correct.", "The opposite.", "Not band steering.", "That's power control."]),
           ("Which Wi-Fi generation first added the 6 GHz band?", ["Wi-Fi 6E", "Wi-Fi 5", "Wi-Fi 4", "Wi-Fi 6 (original)"], 0, ["Correct.", "5 GHz only.", "2.4 and 5 GHz.", "2.4 and 5 GHz."]),
           ("Which band is MOST affected by microwave ovens?", ["2.4 GHz", "5 GHz", "6 GHz", "60 GHz"], 0, ["Correct.", "Not usually.", "No.", "No."]),
           ("Why might a site need more APs when moving clients to 6 GHz?", ["6 GHz signals have shorter range", "6 GHz needs a separate controller", "6 GHz can't use WPA3", "6 GHz only supports 20 MHz channels"], 0, ["Correct.", "Not required.", "6 GHz requires WPA3.", "It supports wide channels."]),
           ("Which band has the most interference from neighbouring networks in a typical office building?", ["2.4 GHz", "6 GHz", "5 GHz upper channels", "Licensed cellular bands"], 0, ["Correct.", "Least.", "Less.", "Not Wi-Fi."])]))

L2 = mk(M, 2, O, "Channels, width and interference", SRC,
 head("Wider isn't always better", ["An admin sets every AP to 160 MHz channels for maximum speed. Instead, throughput drops because APs now overlap each other. Channel planning is about balance."],
      ("Channel width and placement decide real-world Wi-Fi performance.", ""),
      ["Explain channel width trade-offs", "Plan non-overlapping channels", "Describe regulatory impacts and 802.11h (DFS and TPC)"],
      ("Expect: dense deployment = narrower channels; radar detection = DFS.", "")) + [
  S("concept", "Conceptual explanation", "Channel width", [
    T(["Width", "Speed", "Non-overlapping channels available"], ["20 MHz", "Lowest", "Most"], ["40 MHz", "Higher", "Fewer"], ["80 MHz", "Higher still", "Fewer again"], ["160 MHz (320 MHz in Wi-Fi 7)", "Highest", "Very few"]),
    C("must", "Wider channels are faster but leave fewer clean channels, so dense areas often use 20 or 40 MHz.", "")], ""),
  S("technical", "Technical explanation", "Regulation and 802.11h", [
    UL("Countries regulate which channels and power levels are allowed.", "802.11h adds Dynamic Frequency Selection (DFS): APs on certain 5 GHz channels must move if they detect radar.",
       "802.11h also adds Transmit Power Control (TPC) to limit interference.", "Co-channel interference: nearby APs on the same channel take turns, reducing capacity."),
    C("tip", "Clients briefly drop and APs change channel at an airport or near weather radar: think DFS.", "")], ""),
  S("example", "Real-world example", "The lecture hall", [
    DEMO(("Problem", "Eight APs in one hall all use 80 MHz on 5 GHz; performance is poor."), ("Survey", "A Wi-Fi analyzer shows heavy co-channel overlap."),
         ("Fix", "Switch to 20 or 40 MHz and assign different channels to neighbouring APs."), ("Result", "More APs transmit at once; total capacity rises.")), C("compare", "One AP in a house: wide channels are fine. Dense office: narrow channels.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "An AP near an airport keeps switching 5 GHz channels. Which feature is MOST likely causing this?", ["Dynamic Frequency Selection", "Band steering", "Captive portal", "Link aggregation"], 0,
        ["Correct. DFS moves APs off channels where radar is detected.", "Band steering moves clients, not AP channels.", "Captive portals are for guest login.", "Aggregation bundles wired links."], "Radar detection.",
        [("A dense office has poor Wi-Fi with 160 MHz channels on every AP. What change is MOST likely to help?", ["Use narrower channels and plan them", "Increase every AP's power to maximum", "Move all clients to 2.4 GHz", "Turn off WPA3 encryption"], 0,
          ["Correct.", "More power increases overlap.", "2.4 GHz has even fewer channels.", "Security doesn't fix overlap."])])], ""),
 ] + tail(["'Wider channels always mean faster Wi-Fi.' Not when they overlap neighbours.", "'Maximum power is best.' It increases co-channel interference.", "'DFS is a fault.' It's a legal requirement on some 5 GHz channels."],
          ("802.11h = DFS and TPC.", ""), ["Wider channels: faster but fewer clean channels.", "Plan channels so neighbours don't overlap.", "DFS avoids radar; TPC limits power."],
          [("What does 802.11h add?", ["DFS and transmit power control", "WPA3 encryption", "6 GHz support", "Mesh backhaul"], 0, ["Correct.", "Separate certification.", "Wi-Fi 6E.", "Not 802.11h."]),
           ("What happens to the number of non-overlapping channels as channel width increases?", ["It decreases", "It increases", "It stays the same", "It doubles every time"], 0, ["Correct.", "Opposite.", "No.", "No."]),
           ("What is co-channel interference?", ["Nearby APs on the same channel sharing airtime", "Two SSIDs that share the same passphrase", "A trunk cable carrying two VLANs at once", "A client roaming between 2.4 and 5 GHz"], 0, ["Correct.", "Not interference.", "Wired.", "Normal behaviour."]),
           ("Who decides which Wi-Fi channels may be used in a country?", ["National regulators", "The AP vendor", "The ISP", "The client's OS vendor"], 0, ["Correct.", "Vendors follow regulators.", "No.", "No."]),
           ("Which channel width is MOST suitable for a very dense deployment?", ["20 MHz", "160 MHz", "320 MHz", "80 MHz"], 0, ["Correct.", "Too wide.", "Too wide.", "Usually too wide for dense areas."])]))

L3 = mk(M, 3, O, "SSIDs, network types and antennas", SRC,
 head("Names, layouts and antenna shapes", ["A building has one Wi-Fi name but forty APs. Clients roam between them without noticing. Behind that are SSIDs, BSSIDs and ESSIDs, a network type, and antennas pointing signal where it's needed."],
      ("These terms appear in both configuration and troubleshooting questions.", ""),
      ["Compare SSID, BSSID and ESSID", "Describe infrastructure, ad hoc, mesh and point-to-point networks", "Choose omnidirectional or directional antennas"],
      ("Expect: 'link two buildings' = directional point-to-point; 'one name across many APs' = ESSID.", "")) + [
  S("concept", "Conceptual explanation", "Identifiers", [
    T(["Term", "Meaning"], ["SSID", "The network name users see"], ["BSSID", "The MAC address of a specific AP radio serving that SSID"], ["ESSID", "One SSID spread across many APs so clients can roam"]),
    C("must", "Same SSID on many APs = extended service set; each AP radio has its own BSSID.", "")], ""),
  S("technical", "Technical explanation", "Network types and antennas", [
    T(["Type", "Description"], ["Infrastructure", "Clients connect through APs (normal enterprise Wi-Fi)"], ["Ad hoc", "Devices connect directly to each other with no AP"],
      ["Mesh", "APs connect to each other wirelessly to extend coverage"], ["Point to point", "Two directional antennas link two sites"]),
    T(["Antenna", "Pattern", "Use"], ["Omnidirectional", "All around (horizontal)", "General room or floor coverage"], ["Directional (Yagi, panel, dish)", "Focused beam", "Hallways, building-to-building links"]),
    C("tip", "Long, narrow coverage or building-to-building = directional.", "")], ""),
  S("example", "Real-world example", "Two buildings and a car park", [
    DEMO(("Link", "Directional antennas on each roof create a point-to-point bridge between buildings."), ("Car park", "Mesh APs extend coverage where cabling is impossible."),
         ("Offices", "Ceiling APs with omnidirectional antennas cover each floor; all share the ESSID 'CorpWiFi'."), ("Roaming", "A laptop moves from one BSSID to another without reconnecting.")), C("compare", "Omni covers around; directional reaches far in one direction.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which identifier is the MAC address of one specific AP radio?", ["BSSID", "SSID", "ESSID", "VLAN ID"], 0,
        ["Correct.", "The network name.", "The name across many APs.", "A wired segment identifier."], "B for basic: one AP.",
        [("Which antenna type BEST links two buildings 500 m apart?", ["Directional", "Omnidirectional", "Internal laptop antenna", "Dipole on a desk AP"], 0,
          ["Correct.", "Spreads signal everywhere.", "Too weak and unfocused.", "Omni pattern."])])], ""),
 ] + tail(["'SSID and BSSID are the same.' One is a name, the other a radio's MAC.", "'Mesh means ad hoc.' Mesh links APs; ad hoc links clients directly.", "'Omni antennas reach further.' Directional focuses energy for distance."],
          ("ESSID = one SSID across many APs.", ""), ["SSID name, BSSID radio MAC, ESSID roaming set.", "Infrastructure, ad hoc, mesh, point to point.", "Omnidirectional for coverage, directional for distance."],
          [("Devices connected directly to each other without an AP form which network type?", ["Ad hoc", "Infrastructure", "Mesh", "Point to point"], 0, ["Correct.", "Uses APs.", "AP-to-AP.", "Two sites."]),
           ("Which network type uses APs that connect to each other wirelessly?", ["Mesh", "Ad hoc", "Infrastructure only", "Wired backbone"], 0, ["Correct.", "Clients only.", "APs usually wired.", "Not wireless."]),
           ("What lets a laptop roam between APs without changing networks?", ["Same SSID across APs (ESSID)", "A different SSID on each AP", "Turning off all but one AP", "Using only ad hoc mode"], 0, ["Correct.", "Would force reconnection.", "No roaming then.", "No APs to roam between."]),
           ("A long warehouse aisle needs coverage along its length only. Which antenna fits BEST?", ["Directional panel or Yagi", "Omnidirectional ceiling antenna", "No antenna", "Cellular booster"], 0, ["Correct.", "Spreads coverage everywhere.", "No.", "Not Wi-Fi."]),
           ("What do users see in their Wi-Fi list?", ["The SSID", "The BSSID", "The VLAN ID", "The AP's serial number"], 0, ["Correct.", "Usually hidden detail.", "Not shown.", "Not shown."])]))

L4 = mk(M, 4, O, "WPA2, WPA3, PSK and Enterprise", SRC,
 head("Locking the airwaves", ["A small office shares one Wi-Fi password with every employee, contractor and visitor. When someone leaves, the password should change for everyone. Enterprise authentication solves that."],
      ("Wireless security questions are some of the most common on the exam.", ""),
      ["Compare WPA2 and WPA3", "Compare PSK (personal) and Enterprise (802.1X) authentication", "Choose a security setting for a scenario"],
      ("Classic: individual logins and per-user revocation = Enterprise with RADIUS. Protection against offline password guessing = WPA3 SAE.", "")) + [
  S("concept", "Conceptual explanation", "WPA2 vs. WPA3", [
    T(["", "WPA2", "WPA3"], ["Encryption", "AES (CCMP)", "AES (GCMP/CCMP), stronger suites"], ["Personal mode handshake", "PSK 4-way handshake (vulnerable to offline guessing of weak passwords)", "SAE (Simultaneous Authentication of Equals), resists offline guessing"],
      ["Enterprise mode", "802.1X", "802.1X, optional 192-bit mode"]),
    C("must", "WPA3-Personal uses SAE instead of a plain PSK handshake.", "")], ""),
  S("technical", "Technical explanation", "PSK vs. Enterprise", [
    T(["", "PSK (Personal)", "Enterprise"], ["Credentials", "One shared passphrase", "Individual credentials or certificates"], ["Backend", "None", "RADIUS server via 802.1X"], ["Revoking one user", "Change the password for everyone", "Disable that user's account"]),
    C("tip", "Employee leaves and must lose Wi-Fi access without affecting others = Enterprise.", "")], ""),
  S("example", "Real-world example", "Upgrading an office", [
    DEMO(("Before", "WPA2-PSK with a password shared since 2019."), ("Staff", "Moved to WPA3-Enterprise; users log in with directory credentials checked by RADIUS."),
         ("Leaver", "A departing employee's account is disabled; their Wi-Fi access ends immediately."), ("IoT", "Devices that can't do Enterprise go on a separate WPA3-Personal SSID and VLAN.")), C("compare", "PSK: simple, shared. Enterprise: per-user, needs RADIUS.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A company needs each employee to sign in to Wi-Fi with their own credentials. What should be deployed?", ["WPA3-Enterprise with RADIUS", "WPA2-Personal with a long PSK", "An open SSID with MAC filtering", "WPS push-button pairing"], 0,
        ["Correct.", "Still one shared key.", "Open networks aren't encrypted and MACs can be spoofed.", "WPS is for easy home setup and has known weaknesses."], "Individual credentials need a server.",
        [("Which WPA3 feature protects personal networks against offline password guessing?", ["SAE", "TKIP", "WEP", "WPS"], 0, ["Correct.", "Old and weak.", "Broken.", "Weak pairing method."])])], ""),
 ] + tail(["'A long PSK makes Personal as good as Enterprise.' It's still shared and hard to revoke.", "'MAC filtering is strong security.' MACs are easy to spoof.", "'WPA2 is broken.' It's still usable with strong passwords, but WPA3 is better."],
          ("Enterprise mode uses 802.1X and RADIUS.", ""), ["WPA2: AES with PSK or 802.1X.", "WPA3: SAE for personal, stronger enterprise options.", "Enterprise gives per-user access and revocation."],
          [("Which server does WPA2/WPA3-Enterprise rely on?", ["RADIUS", "DHCP", "DNS", "NTP"], 0, ["Correct.", "Addresses only.", "Names only.", "Time only."]),
           ("What is a weakness of PSK mode in larger organisations?", ["Everyone shares one key that's hard to revoke", "It doesn't support AES encryption at all", "It requires a RADIUS server to work", "It only works on the 6 GHz band"], 0, ["Correct.", "It supports AES.", "That's Enterprise.", "Works on all bands."]),
           ("Which protocol carries authentication in Enterprise Wi-Fi?", ["802.1X", "802.1Q", "802.3af", "802.11h"], 0, ["Correct.", "VLAN tagging.", "PoE.", "DFS/TPC."]),
           ("Which is the strongest option listed for a new deployment?", ["WPA3-Enterprise", "WPA2-Personal", "WEP", "Open with captive portal"], 0, ["Correct.", "Weaker.", "Broken.", "Unencrypted."]),
           ("What does SAE replace in WPA3-Personal?", ["The PSK four-way handshake approach", "The AES cipher used for encryption", "The SSID broadcast in beacon frames", "802.1X authentication in Enterprise"], 0, ["Correct.", "AES remains.", "SSIDs still broadcast.", "Enterprise still uses 802.1X."])]))

L5 = mk(M, 5, O, "Guest networks and AP types", SRC,
 head("Visitors and management at scale", ["Visitors need internet but must never reach internal systems. And as the number of APs grows, managing each one separately stops being practical."],
      ("Guest isolation and AP management models are common design questions.", ""),
      ["Design a guest network with a captive portal", "Compare autonomous and lightweight APs", "Choose a management model for a site"],
      ("Classic: guest login page = captive portal; centrally managed APs = lightweight with a controller.", "")) + [
  S("concept", "Conceptual explanation", "Guest networks", [
    UL("A separate guest SSID mapped to its own VLAN.", "Firewall rules allow internet only and block internal networks.", "A captive portal shows a login or terms page before granting access.",
       "Client isolation stops guest devices talking to each other."),
    C("must", "Captive portal = web page users must accept or log in through before using the network.", "")], ""),
  S("technical", "Technical explanation", "AP types", [
    T(["", "Autonomous AP", "Lightweight AP"], ["Configuration", "Each AP individually", "Central controller (on-site or cloud)"], ["Best for", "One or a few APs", "Many APs, roaming, consistent policy"], ["If the controller fails", "Not applicable", "Depends on design; some APs keep serving clients"]),
    C("tip", "Remember the controller from Module 2: lightweight APs depend on it.", "")], ""),
  S("example", "Real-world example", "A hotel", [
    DEMO(("Guests", "SSID 'Hotel-Guest' on VLAN 99; a captive portal asks for the room number."), ("Isolation", "Client isolation and firewall rules keep guests apart and away from hotel systems."),
         ("Staff", "Separate WPA3-Enterprise SSID on VLAN 20."), ("Management", "Eighty lightweight APs are managed from one cloud controller.")), C("compare", "Guest: internet only, isolated. Staff: authenticated, internal access.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Visitors must accept terms of use before they can browse. What should be configured?", ["A captive portal on the guest SSID", "WPA3-Enterprise on the staff SSID", "A trunk port to the guest AP", "Port mirroring on the guest VLAN"], 0,
        ["Correct.", "That's for staff authentication.", "Trunks carry VLANs; they don't present terms.", "Mirroring copies traffic."], "A web page before access.",
        [("A school wants to manage 200 APs with consistent settings. Which AP type fits?", ["Lightweight APs with a controller", "Autonomous APs configured individually", "Ad hoc networks in each classroom", "Point-to-point bridges"], 0,
          ["Correct.", "Too much manual work.", "No central management.", "For site links."])])], ""),
 ] + tail(["'A separate SSID alone isolates guests.' It also needs its own VLAN and firewall rules.", "'Captive portals encrypt traffic.' They control access; encryption still matters.", "'Lightweight APs work without any controller.' They depend on one for configuration."],
          ("Guest = separate SSID + VLAN + firewall rules + often a captive portal.", ""), ["Guest networks: separate VLAN, internet only, client isolation, captive portal.", "Autonomous APs: individual config; lightweight: controller-managed."],
          [("What is the main purpose of client isolation on a guest network?", ["Stop guest devices reaching each other", "Speed up guest internet access", "Encrypt guest DNS queries", "Assign guests static IPs"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Which AP type is configured one by one?", ["Autonomous", "Lightweight", "Controller-based", "Cloud-managed"], 0, ["Correct.", "Uses a controller.", "Same as lightweight.", "Central management."]),
           ("Which control keeps guests out of internal servers?", ["Firewall rules between the guest VLAN and internal VLANs", "A longer and more complex guest Wi-Fi password", "A higher transmit power on the guest APs", "Band steering of guests onto 5 GHz only"], 0, ["Correct.", "Doesn't restrict routing.", "No.", "No."]),
           ("A captive portal is BEST described as:", ["A web page that gates network access", "A type of directional antenna", "An 802.1Q trunking method", "A wireless encryption cipher"], 0, ["Correct.", "No.", "No.", "No."]),
           ("Why map a guest SSID to its own VLAN?", ["To separate guest traffic at layer 2", "To increase Wi-Fi range", "To enable WPA3 automatically", "To avoid needing DHCP"], 0, ["Correct.", "No.", "No.", "Guests still need DHCP."])], "Module 10 complete."))

LESSONS = [L1, L2, L3, L4, L5]
