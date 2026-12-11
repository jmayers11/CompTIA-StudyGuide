from n10lib import *

SRC = ["CompTIA Network+ N10-009 exam objectives (1.7)", "RFC 1918 (private address space), RFC 3927 (IPv4 link-local/APIPA), RFC 4632 (CIDR)"]
M = "m06"; O = ["1.7"]

L1 = mk(M, 1, O, "Binary, octets and masks", SRC,
 head("Why binary still matters", ["Every subnetting question is really a binary question. Once you can turn an octet into eight bits and back, masks and subnets stop being mysterious."],
      ("You don't need to be fast at binary maths, just reliable with eight place values.", ""),
      ["Convert an octet between decimal and binary", "Explain what a subnet mask does", "Translate between dotted masks and /prefix notation", "Split an address into network and host bits"],
      ("Mask conversion (/26 = 255.255.255.192) appears in many questions.", "Lesson 4 builds full subnetting on this.")) + [
  S("concept", "Conceptual explanation", "Eight place values", [
    T(["Bit", "1", "2", "3", "4", "5", "6", "7", "8"], ["Value", "128", "64", "32", "16", "8", "4", "2", "1"]),
    P("An IPv4 address is 32 bits written as four 8-bit octets. 192 = 128 + 64, so it's 11000000. 10 = 8 + 2, so it's 00001010."),
    C("must", "Mask octet values to memorise: 128, 192, 224, 240, 248, 252, 254, 255.", "They're the running totals of 128, 64, 32, 16, 8, 4, 2, 1.")], "Have the learner convert 172 (10101100)."),
  S("technical", "Technical explanation", "Masks and prefixes", [
    T(["Prefix", "Mask", "Host bits"], ["/8", "255.0.0.0", "24"], ["/16", "255.255.0.0", "16"], ["/24", "255.255.255.0", "8"], ["/25", "255.255.255.128", "7"],
      ["/26", "255.255.255.192", "6"], ["/27", "255.255.255.224", "5"], ["/28", "255.255.255.240", "4"], ["/29", "255.255.255.248", "3"], ["/30", "255.255.255.252", "2"]),
    C("remember", "The prefix is the number of 1 bits in the mask. /26 = 24 + 2 bits = 255.255.255.192.", "")], ""),
  S("example", "Real-world example", "Reading 192.168.1.70/26", [
    DEMO(("Mask", "/26 means 255.255.255.192: the first 26 bits are network, the last 6 are host."), ("Last octet", "70 = 01000110. The first two bits (01) are network bits; the last six (000110) are host bits."),
         ("Network", "Keep the network bits, zero the host bits: 01000000 = 64. The network is 192.168.1.64."), ("Meaning", "192.168.1.70 is host 6 in the 192.168.1.64/26 subnet.")),
    C("tip", "You'll learn a faster 'block size' method in lesson 4; this binary view is why it works.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which dotted-decimal mask is the same as /27?", ["255.255.255.224", "255.255.255.192", "255.255.255.240", "255.255.255.248"], 0,
        ["Correct. 24 + 3 bits: 128 + 64 + 32 = 224.", "That's /26.", "That's /28.", "That's /29."], "Add three bits into the last octet: 128 + 64 + 32.",
        [("What is the binary form of 240?", ["11110000", "11100000", "11111000", "10110000"], 0, ["Correct. 128 + 64 + 32 + 16.", "That's 224.", "That's 248.", "That's 176."])])], ""),
 ] + tail(["'A /24 has 256 usable hosts.' It has 254: the network and broadcast addresses can't be assigned.", "'Masks can be any number.' Each octet of a valid mask is one of the nine running totals (0 included).", "'Binary is only for exams.' It explains every subnet boundary you'll see."],
          ("255.255.255.192 is /26, not /27.", ""), ["Place values 128-1.", "Mask octets: 128, 192, 224, 240, 248, 252, 254, 255.", "Prefix = count of mask 1 bits."],
          [("What prefix length is 255.255.255.0?", ["/24", "/16", "/8", "/32"], 0, ["Correct.", "/16 is 255.255.0.0.", "/8 is 255.0.0.0.", "/32 is a single host."]),
           ("How many host bits does a /29 have?", ["3", "5", "29", "4"], 0, ["Correct. 32 - 29.", "That's /27.", "That's the network bits.", "That's /28."]),
           ("What is 01100100 in decimal?", ["100", "96", "104", "68"], 0, ["Correct. 64 + 32 + 4.", "That's 01100000.", "That's 01101000.", "That's 01000100."]),
           ("Which mask is /30?", ["255.255.255.252", "255.255.255.248", "255.255.255.254", "255.255.255.240"], 0, ["Correct.", "That's /29.", "That's /31.", "That's /28."]),
           ("What is the network address of 10.1.1.200/25?", ["10.1.1.128", "10.1.1.0", "10.1.1.192", "10.1.1.200"], 0, ["Correct. 200 is in the upper half (128-255).", "That's the other /25.", "That would be a /26 boundary.", "That's the host itself."])]))

L2 = mk(M, 2, O, "Public, private, APIPA and loopback", SRC,
 head("Not every address is for the internet", ["Your laptop at home probably has a 192.168 address, but websites see a different, public address. Some ranges are reserved for private use, some for self-assigned link-local use, and one for talking to yourself."],
      ("Recognising these ranges instantly solves a lot of troubleshooting questions.", "169.254 is the classic 'DHCP failed' clue."),
      ["List the RFC 1918 private ranges", "Explain APIPA and when it appears", "Explain the loopback range", "Tell public from private addresses"],
      ("Range recall is tested constantly, often inside troubleshooting scenarios.", "")) + [
  S("concept", "Conceptual explanation", "Special ranges", [
    T(["Range", "Purpose"], ["10.0.0.0/8", "Private (RFC 1918)"], ["172.16.0.0/12 (172.16.0.0-172.31.255.255)", "Private (RFC 1918)"], ["192.168.0.0/16", "Private (RFC 1918)"],
      ["169.254.0.0/16", "APIPA / link-local, self-assigned when DHCP fails"], ["127.0.0.0/8 (usually 127.0.0.1)", "Loopback / localhost"]),
    C("must", "Private addresses aren't routed on the internet; NAT translates them to public addresses at the edge.", "")], ""),
  S("technical", "Technical explanation", "Spotting the trap ranges", [
    UL("172.16-172.31 is private; 172.32.0.1 is public. 172.15.0.1 is public too.", "A host with 169.254.x.x can usually only talk to other link-local hosts on the same segment.",
       "Pinging 127.0.0.1 tests the local TCP/IP stack, not the network card or cable.", "Anything outside these special ranges (and other reserved ranges) is generally public."),
    C("tip", "If ping 127.0.0.1 fails, the problem is the host's own IP stack.", "")], ""),
  S("example", "Real-world example", "Three tickets", [
    DEMO(("Ticket 1", "A PC shows 169.254.10.4: DHCP failed. Check the DHCP server, scope and the port's VLAN."), ("Ticket 2", "A partner says your server's address 172.20.5.10 isn't reachable from the internet: it's private, so it needs NAT or a public address."),
         ("Ticket 3", "ping 127.0.0.1 fails on a workstation: the local stack is broken; reset the stack or reinstall the network driver."), ("Lesson", "The address itself told the tech where to look each time.")),
    C("compare", "169.254 = DHCP problem; 127 = local stack test; 10/172.16-31/192.168 = private.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which address is a private RFC 1918 address?", ["172.20.14.9", "172.34.1.5", "169.254.3.1", "192.169.1.1"], 0,
        ["Correct. 172.16-172.31 is private.", "172.34 is outside the private range.", "That's APIPA link-local, not RFC 1918.", "192.169 isn't 192.168."], "Remember 172.16 to 172.31.",
        [("A workstation shows 169.254.88.12. What does this MOST likely mean?", ["It couldn't get an address from DHCP", "It is using a public internet address", "It has a static loopback address", "It was assigned an address by NAT"], 0,
          ["Correct. APIPA appears when DHCP fails.", "169.254 isn't public internet space.", "Loopback is 127.x.", "NAT doesn't assign client addresses."])])], ""),
 ] + tail(["'172.x is always private.' Only 172.16-172.31.", "'APIPA addresses reach the internet.' They're link-local only.", "'127.0.0.1 tests the cable.' It never leaves the host."],
          ("192.168.0.0/16 is private; 192.169.x.x isn't.", ""), ["Private: 10/8, 172.16/12, 192.168/16.", "APIPA: 169.254/16 means DHCP failed.", "Loopback: 127/8 tests the local stack."],
          [("Which range is used for loopback?", ["127.0.0.0/8", "169.254.0.0/16", "10.0.0.0/8", "224.0.0.0/4"], 0, ["Correct.", "That's APIPA.", "That's private.", "That's multicast."]),
           ("Which address is public?", ["8.8.8.8", "10.10.10.10", "192.168.0.1", "172.16.0.1"], 0, ["Correct.", "Private.", "Private.", "Private."]),
           ("Which range is self-assigned when DHCP fails?", ["169.254.0.0/16", "127.0.0.0/8", "192.168.0.0/16", "172.16.0.0/12"], 0, ["Correct.", "Loopback.", "Private.", "Private."]),
           ("What is the RFC 1918 range that begins with 172?", ["172.16.0.0-172.31.255.255", "172.0.0.0-172.255.255.255", "172.16.0.0-172.16.255.255", "172.10.0.0-172.20.255.255"], 0, ["Correct.", "Too wide.", "Too narrow.", "Wrong boundaries."]),
           ("A user can ping 127.0.0.1 but not their gateway. What does this rule out?", ["A broken local TCP/IP stack", "A bad cable or switch port", "A wrong default gateway setting", "A disconnected wireless link"], 0,
            ["Correct. The local stack works.", "Still possible.", "Still possible.", "Still possible."])]))

L3 = mk(M, 3, O, "Address classes and CIDR", SRC,
 head("Old classes, modern prefixes", ["IPv4 was originally carved into fixed classes. Classless Inter-Domain Routing (CIDR) replaced them, but the exam still expects you to know the classes and their default masks."],
      ("Real networks use CIDR prefixes; class knowledge still helps you read old documentation and exam questions.", ""),
      ["Identify classes A to E by first octet", "State the default masks for classes A, B and C", "Explain CIDR and route summarisation"],
      ("First-octet class questions and default-mask questions are common quick wins.", "")) + [
  S("concept", "Conceptual explanation", "Classes A to E", [
    T(["Class", "First octet", "Default mask", "Use"], ["A", "1-126", "/8 (255.0.0.0)", "Very large networks"], ["B", "128-191", "/16 (255.255.0.0)", "Medium networks"],
      ["C", "192-223", "/24 (255.255.255.0)", "Small networks"], ["D", "224-239", "n/a", "Multicast"], ["E", "240-255", "n/a", "Experimental"]),
    C("must", "127 is reserved for loopback, so class A unicast runs 1-126.", "")], ""),
  S("technical", "Technical explanation", "CIDR and summarisation", [
    UL("CIDR lets any prefix length be used (/20, /27 and so on) instead of fixed class boundaries.", "Route summarisation (supernetting) combines contiguous networks into one route: 192.168.0.0/24 to 192.168.3.0/24 can be advertised as 192.168.0.0/22.",
       "Summaries shrink routing tables and hide small changes inside the summarised block."),
    C("tip", "Four contiguous /24s that start on a multiple of 4 summarise to a /22.", "")], ""),
  S("example", "Real-world example", "Summarising a branch", [
    DEMO(("Branch subnets", "10.20.0.0/24, 10.20.1.0/24, 10.20.2.0/24 and 10.20.3.0/24."), ("Summary", "All four fit in 10.20.0.0/22 (10.20.0.0-10.20.3.255)."),
         ("Benefit", "Head office needs one route to the branch instead of four."), ("Check", "10.20.4.0/24 would NOT be covered; it needs its own route or a larger summary.")), C("compare", "Subnetting borrows bits to make smaller networks; summarisation removes bits to describe bigger blocks.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which class does 150.10.20.30 belong to, and what is its default mask?", ["Class B, 255.255.0.0", "Class A, 255.0.0.0", "Class C, 255.255.255.0", "Class D, no default mask"], 0,
        ["Correct. 128-191 is class B.", "Class A is 1-126.", "Class C is 192-223.", "Class D is 224-239."], "Look at the first octet.",
        [("Which single route summarises 172.16.8.0/24 through 172.16.11.0/24?", ["172.16.8.0/22", "172.16.0.0/22", "172.16.8.0/23", "172.16.8.0/24"], 0,
          ["Correct. 8, 9, 10, 11 start on a multiple of 4: a /22.", "That covers 0-3.", "A /23 covers only 8-9.", "That's just one network."])])], ""),
 ] + tail(["'Class C means /24 always.' Modern networks use any prefix.", "'Class D is for big networks.' It's multicast.", "'127 is class A unicast.' It's loopback."],
          ("Class B starts at 128, not 127.", ""), ["A 1-126 /8, B 128-191 /16, C 192-223 /24, D 224-239 multicast, E 240-255 experimental.", "CIDR allows any prefix; summarisation combines contiguous networks."],
          [("Which class is 224.0.0.5?", ["Class D (multicast)", "Class C", "Class E", "Class B"], 0, ["Correct.", "C ends at 223.", "E starts at 240.", "B is 128-191."]),
           ("What is the default mask for a class C address?", ["255.255.255.0", "255.255.0.0", "255.0.0.0", "255.255.255.255"], 0, ["Correct.", "Class B.", "Class A.", "A single host."]),
           ("What does CIDR replace?", ["Fixed classful network boundaries", "The need for subnet masks", "IPv4 private address ranges", "The TCP three-way handshake"], 0, ["Correct.", "CIDR still uses masks.", "Private ranges still exist.", "Unrelated."]),
           ("Which first octet is class A unicast?", ["10", "127", "130", "200"], 0, ["Correct.", "127 is loopback.", "Class B.", "Class C."]),
           ("Which summary covers 192.168.4.0/24 and 192.168.5.0/24 exactly?", ["192.168.4.0/23", "192.168.4.0/22", "192.168.0.0/21", "192.168.5.0/23"], 0, ["Correct.", "Covers 4-7.", "Covers 0-7.", "Not a valid /23 boundary."])]))

L4 = mk(M, 4, O, "Subnetting step by step", SRC,
 head("The block-size method", ["Given 192.168.10.0/26, you should be able to list the subnets, the first and last usable hosts and the broadcast address in under a minute. The block-size method makes that possible."],
      ("Subnetting is one of the most tested Network+ skills and it reappears in troubleshooting questions.", ""),
      ["Calculate hosts per subnet and number of subnets", "Find the block size from the mask", "List network, first host, last host and broadcast", "Pick a prefix for a host requirement"],
      ("Formulas: usable hosts = 2^h - 2; subnets = 2^b (bits borrowed).", "")) + [
  S("concept", "Conceptual explanation", "Three numbers", [
    T(["Quantity", "Formula", "Example for /26"], ["Usable hosts", "2^(host bits) - 2", "2^6 - 2 = 62"], ["Block size", "256 - interesting mask octet", "256 - 192 = 64"], ["Subnets from a /24", "2^(borrowed bits)", "2^2 = 4"]),
    C("must", "Subtract 2 because the network address and broadcast address can't be assigned to hosts.", "")], ""),
  S("technical", "Technical explanation", "Listing the subnets of 192.168.10.0/26", [
    T(["Network", "First host", "Last host", "Broadcast"], ["192.168.10.0", ".1", ".62", ".63"], ["192.168.10.64", ".65", ".126", ".127"],
      ["192.168.10.128", ".129", ".190", ".191"], ["192.168.10.192", ".193", ".254", ".255"]),
    C("remember", "Broadcast = next network minus 1. First host = network + 1. Last host = broadcast - 1.", "")], ""),
  S("example", "Real-world example", "Sizing a subnet", [
    DEMO(("Requirement", "A floor needs 50 hosts."), ("Find bits", "2^5 - 2 = 30 is too small; 2^6 - 2 = 62 fits. So 6 host bits: /26."),
         ("Allocate", "Use 10.1.5.0/26: hosts .1-.62, broadcast .63."), ("Check growth", "If the floor might grow past 62, choose /25 (126 hosts) now.")), C("tip", "Pick the smallest prefix that fits, plus room to grow if the question mentions growth.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "What is the broadcast address of 192.168.10.64/26?", ["192.168.10.127", "192.168.10.128", "192.168.10.126", "192.168.10.255"], 0,
        ["Correct. Next network is .128, so broadcast is .127.", "That's the next network.", "That's the last usable host.", "That's the /24 broadcast."], "Block size 64: networks at 0, 64, 128, 192.",
        [("How many usable hosts are in a /28?", ["14", "16", "30", "62"], 0, ["Correct. 2^4 - 2.", "That forgets to subtract 2.", "That's a /27.", "That's a /26."])])], ""),
 ] + tail(["'Hosts = 2^h.' Subtract 2 for network and broadcast.", "'Block size is the prefix.' It's 256 minus the mask octet.", "'The broadcast is always .255.' Only for the last subnet in the octet."],
          ("For a /26, the first subnet's broadcast is .63, not .64.", ""), ["Usable hosts 2^h - 2; block size 256 - mask octet.", "Broadcast = next network - 1.", "Choose the smallest prefix that fits the host count."],
          [("Which prefix gives at least 100 usable hosts with the least waste?", ["/25", "/24", "/26", "/27"], 0, ["Correct. 126 hosts.", "254 hosts wastes more.", "62 is too few.", "30 is too few."]),
           ("What is the first usable host in 10.0.0.32/27?", ["10.0.0.33", "10.0.0.32", "10.0.0.1", "10.0.0.63"], 0, ["Correct.", "That's the network address.", "That's in the previous subnet.", "That's the broadcast."]),
           ("What is the block size for a /29 mask?", ["8", "4", "16", "29"], 0, ["Correct. 256 - 248.", "That's /30.", "That's /28.", "That's the prefix length."]),
           ("How many /26 subnets fit in one /24?", ["4", "2", "8", "64"], 0, ["Correct. 2 bits borrowed.", "That's /25.", "That's /27.", "That's the block size."]),
           ("Which host is in the same subnet as 172.16.1.70/26?", ["172.16.1.100", "172.16.1.130", "172.16.1.60", "172.16.1.10"], 0, ["Correct. Both are in .64-.127.", ".130 is in .128/26.", ".60 is in .0/26.", ".10 is in .0/26."])]))

L5 = mk(M, 5, O, "VLSM design", SRC,
 head("Different sizes for different needs", ["A company has one /24 and four networks to build: 100 users, 50 users, 25 users and a point-to-point router link. Giving each a /26 wastes space and doesn't even fit the 100-user network. Variable Length Subnet Masking (VLSM) gives each network the size it needs."],
      ("VLSM is how real address plans avoid waste.", ""),
      ["Explain VLSM", "Allocate subnets largest first", "Choose /30 for point-to-point links", "Check that allocations don't overlap"],
      ("Expect design questions: 'which subnet should be assigned to the 25-host network?'", "")) + [
  S("concept", "Conceptual explanation", "Largest first", [
    UL("List the requirements from largest to smallest.", "Give each the smallest prefix that fits.", "Allocate each block starting at the next free boundary.", "Point-to-point links need only 2 hosts: /30 (some networks use /31 on point-to-point links)."),
    C("must", "Allocating largest first keeps every block on a valid boundary and avoids overlaps.", "")], ""),
  S("technical", "Technical explanation", "Plan for 192.168.50.0/24", [
    T(["Need", "Prefix", "Subnet", "Usable range"], ["100 hosts", "/25 (126)", "192.168.50.0/25", ".1-.126"], ["50 hosts", "/26 (62)", "192.168.50.128/26", ".129-.190"],
      ["25 hosts", "/27 (30)", "192.168.50.192/27", ".193-.222"], ["2 hosts (P2P)", "/30 (2)", "192.168.50.224/30", ".225-.226"]),
    C("remember", "After these, 192.168.50.228 to .255 is still free for future use.", "")], ""),
  S("example", "Real-world example", "Catching an overlap", [
    DEMO(("Proposal", "A junior admin assigns 10.5.0.0/25 to Sales and 10.5.0.64/26 to HR."), ("Check", "10.5.0.0/25 covers .0-.127, which includes .64-.127."),
         ("Problem", "The HR subnet overlaps Sales: routing and addressing conflicts will follow."), ("Fix", "Move HR to 10.5.0.128/26.")), C("tip", "Always write the full range of each block before assigning the next.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Using VLSM on 192.168.50.0/24, which prefix should a link between two routers receive?", ["/30", "/24", "/27", "/26"], 0,
        ["Correct. Two usable hosts is enough.", "Far too large.", "30 hosts is wasteful.", "62 hosts is wasteful."], "How many devices are on a point-to-point link?",
        [("A /25 has been assigned 172.16.0.0. Which next block is valid for a /26 without overlapping?", ["172.16.0.128/26", "172.16.0.64/26", "172.16.0.0/26", "172.16.0.96/26"], 0,
          ["Correct.", "Inside the /25.", "Inside the /25.", "Not a /26 boundary and overlaps."])])], ""),
 ] + tail(["'All subnets must be the same size.' That's fixed-length subnetting; VLSM allows different sizes.", "'Order doesn't matter.' Allocating smallest first can leave large blocks misaligned.", "'Point-to-point links need a /24.' A /30 is enough."],
          ("Check every block's full range for overlap.", ""), ["VLSM sizes each subnet to its need.", "Allocate largest first, on valid boundaries.", "/30 for point-to-point links."],
          [("Which prefix fits 25 hosts with the least waste?", ["/27", "/26", "/28", "/25"], 0, ["Correct. 30 usable.", "62 wastes more.", "14 is too few.", "126 wastes more."]),
           ("Why allocate the largest subnets first in VLSM?", ["To keep blocks aligned and avoid overlaps", "To make routing tables longer", "To use more broadcast addresses", "Because smaller subnets need NAT"], 0, ["Correct.", "Not a goal.", "Not a goal.", "Unrelated."]),
           ("Which pair of subnets overlaps?", ["10.0.0.0/25 and 10.0.0.64/26", "10.0.0.0/26 and 10.0.0.64/26", "10.0.0.128/26 and 10.0.0.192/26", "10.0.0.0/27 and 10.0.0.32/27"], 0,
            ["Correct. .64/26 sits inside .0/25.", "Adjacent, no overlap.", "Adjacent, no overlap.", "Adjacent, no overlap."]),
           ("How many usable addresses does a /30 provide?", ["2", "4", "6", "1"], 0, ["Correct.", "That includes network and broadcast.", "That's a /29.", "Too few."]),
           ("After 192.168.50.0/25 and 192.168.50.128/26 are used, which /27 is the next free block?", ["192.168.50.192/27", "192.168.50.160/27", "192.168.50.96/27", "192.168.50.224/27"], 0,
            ["Correct.", "Inside the /26.", "Inside the /25.", "Free, but not the next block."])]))

L6 = mk(M, 6, O, "Subnetting under exam pressure", SRC,
 head("Speed without mistakes", ["On exam day you'll see subnetting inside other questions: 'this PC can't reach its gateway; here is its address and mask'. You need a fast, reliable routine."],
      ("Most test sessions give you a note board or digital whiteboard where you can sketch a small grid. Check your test provider's current rules.", ""),
      ["Use a mask/block-size grid quickly", "Find a host's network and broadcast in seconds", "Spot hosts and gateways in different subnets"],
      ("Troubleshooting questions often hide a subnet mismatch.", "")) + [
  S("concept", "Conceptual explanation", "The one-line grid", [
    T(["Prefix (last octet)", "/25", "/26", "/27", "/28", "/29", "/30"], ["Mask", "128", "192", "224", "240", "248", "252"], ["Block", "128", "64", "32", "16", "8", "4"], ["Usable hosts", "126", "62", "30", "14", "6", "2"]),
    C("must", "Find the multiple of the block size at or below the host's octet: that's the network.", "")], ""),
  S("technical", "Technical explanation", "Worked: 172.16.45.130/27", [
    DEMO(("Block", "/27 has a block size of 32."), ("Multiples", "0, 32, 64, 96, 128, 160... 130 falls in the 128 block."),
         ("Answer", "Network 172.16.45.128, hosts .129-.158, broadcast .159."), ("Time", "With the grid written down, this takes under 20 seconds.")),
    C("tip", "Works the same for the third octet with /17 to /24 (block sizes 128 down to 1 in the third octet).", "")], ""),
  S("example", "Real-world example", "The hidden mismatch", [
    DEMO(("Ticket", "PC 10.10.10.70/26 can't reach gateway 10.10.10.62."), ("Check", "/26 blocks: 0, 64, 128. The PC is in .64-.127; the gateway .62 is in .0-.63."),
         ("Cause", "The gateway is in a different subnet: either the PC's address or the gateway setting is wrong."), ("Fix", "Assign the PC an address in .1-.61 or give it the correct gateway for its subnet.")),
    C("compare", "Same subnet: talk directly. Different subnet: need a router.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A PC is 192.168.4.37/28 with gateway 192.168.4.33. Is the gateway in the PC's subnet?", ["Yes, both are in 192.168.4.32/28", "No, the PC is in 192.168.4.48/28", "No, the gateway is a broadcast address", "Yes, but only with a /24 mask set"], 0,
        ["Correct. Block 16: .32-.47.", ".37 is below .48.", ".33 is a usable host.", "The /28 already works."], "Block size 16.",
        [("What is the network address for 10.0.0.200/29?", ["10.0.0.200", "10.0.0.192", "10.0.0.196", "10.0.0.208"], 0,
          ["Correct. 200 is a multiple of 8.", "That's a /26 or /27 boundary.", "That's a /30 boundary.", "That's the next /29."])])], ""),
 ] + tail(["'You must convert to binary every time.' The block-size grid is faster.", "'The gateway must be .1.' It can be any usable address in the subnet.", "'A mismatch always shows an error message.' Usually it just fails silently."],
          ("Always check that the host and gateway share a subnet.", ""), ["Write the grid: mask, block, hosts.", "Network = multiple of the block at or below the octet.", "Check host and gateway are in the same subnet."],
          [("Which subnet contains 192.168.1.100/27?", ["192.168.1.96/27", "192.168.1.64/27", "192.168.1.128/27", "192.168.1.100/27"], 0, ["Correct. 96-127.", "64-95.", "128-159.", "Not a /27 boundary."]),
           ("What is the broadcast address of 10.1.1.16/28?", ["10.1.1.31", "10.1.1.32", "10.1.1.30", "10.1.1.255"], 0, ["Correct.", "Next network.", "Last host.", "Wrong block."]),
           ("Host 172.16.8.66/26 has gateway 172.16.8.1. What is wrong?", ["The gateway is in a different subnet", "The host address is a broadcast", "The mask is invalid for a host", "Nothing; this is a valid setup"], 0,
            ["Correct. Host is in .64/26; gateway in .0/26.", ".66 is usable.", "/26 is valid.", "They can't reach each other directly."]),
           ("How many usable hosts does a /27 have?", ["30", "32", "62", "14"], 0, ["Correct.", "Includes network and broadcast.", "/26.", "/28."]),
           ("Which mask matches a block size of 16 in the last octet?", ["255.255.255.240", "255.255.255.224", "255.255.255.248", "255.255.255.192"], 0, ["Correct.", "Block 32.", "Block 8.", "Block 64."])], "Module 6 complete."))

LESSONS = [L1, L2, L3, L4, L5, L6]
