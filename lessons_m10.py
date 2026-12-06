from lib import *

OBJ = "CompTIA CySA+ CS0-004 exam objectives, objective 2.2"

L1 = {"id": "m10-l1", "module": "m10", "n": 1, "obj": ["2.2"], "subs": ["Nmap output", "Network scanning: Angry IP / Masscan"],
 "title": "Nmap and network scanner output", "minutes": 40,
 "sources": [OBJ, "Nmap Reference Guide (nmap.org): port states, output formats, NSE", "Masscan documentation (github.com/robertdavidgraham/masscan)", "Angry IP Scanner documentation (angryip.org)"],
 "slides": [
  S("intro", "Introduction", "Reading the map", [
    P("A scan of a new subnet returns pages of ports and services. The analyst has to decide quickly: which hosts are exposed, which services are out of date, and which results are just a firewall saying 'no comment'."),
    C("must", "Reading scanner output means understanding port states, service versions and what the scanner could and couldn't see.", "Misreading 'filtered' as 'closed', or trusting a guessed version, leads to wrong conclusions.")],
    "Ask the learner what they think 'filtered' means."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Interpret Nmap port states and version output", "Use Nmap output formats and NSE scripts", "Describe when to use Masscan and Angry IP Scanner", "Spot risky services in scan results")],
    "Objective 2.2 lists Nmap output, Angry IP Scanner and Masscan."),
  S("output", "Technical explanation", "Reading an Nmap result", [
    LOG("$ nmap -sS -sV -p 22,80,445,3306,3389 10.30.1.25",
        "PORT     STATE    SERVICE       VERSION",
        "22/tcp   open     ssh           OpenSSH 7.4 (protocol 2.0)",
        "80/tcp   open     http          Apache httpd 2.4.6 ((CentOS))",
        "445/tcp  filtered microsoft-ds",
        "3306/tcp open     mysql         MySQL 5.5.62",
        "3389/tcp closed   ms-wbt-server"),
    T(["State", "Meaning"],
      ["open", "A service is accepting connections"],
      ["closed", "The host answered, but nothing is listening on that port"],
      ["filtered", "No reply or an ICMP error: a firewall is likely dropping probes, so Nmap can't tell"],
      ["open|filtered", "Nmap can't tell which (common with UDP scans)"]),
    C("exam", "Old versions in the VERSION column, such as OpenSSH 7.4, Apache 2.4.6 or MySQL 5.5, point to likely vulnerabilities, but confirm with a vulnerability scan; some vendors backport fixes without changing version strings.", "Version-based conclusions are leads, not proof.")],
    "Ask which service should worry the learner most if this server is internet-facing. (MySQL exposed.)"),
  S("features", "Technical explanation", "Output formats and scripts", [
    T(["Option", "Use"],
      ["-oN file.txt", "Normal human-readable output"],
      ["-oX file.xml", "XML for importing into other tools"],
      ["-oG file.gnmap", "Grepable one-line-per-host output"],
      ["-oA basename", "All three formats at once"],
      ["-Pn", "Skip host discovery; treat every host as up (useful when ICMP is blocked)"],
      ["--script vuln", "Run NSE vulnerability-detection scripts"],
      ["--script ssl-enum-ciphers -p 443", "List supported TLS versions and ciphers"],
      ["-T0 to -T5", "Timing templates from slowest (stealthy) to fastest (noisy)"]),
    C("cmd", "Save results with -oA so you have readable, grepable and XML versions for reporting and comparison.", "Comparing scans over time shows newly opened ports.")],
    "Point out that -Pn on a large range can make scans very slow."),
  S("fast", "Visual diagram", "Masscan and Angry IP Scanner", [
    DIAG(SVG("Network scanner choices", 640, 190, [
      ("nmap", 10, 50, 190, 85, "Nmap", "Detailed, versatile", True),
      ("masscan", 225, 50, 190, 85, "Masscan", "Very fast, ports only"),
      ("angry", 440, 50, 190, 85, "Angry IP Scanner", "Simple GUI sweeps")]), {
      "nmap": "Detailed host discovery, port scanning, version and OS detection, and scripting. The standard tool for most assessments.",
      "masscan": "An asynchronous scanner that can sweep huge address ranges very quickly (masscan -p80,443 10.0.0.0/8 --rate 10000). It finds open ports but does little service analysis; results are often fed into Nmap for detail. High rates can overwhelm networks.",
      "angry": "A lightweight, cross-platform GUI tool for quick ping sweeps and basic port checks, handy for fast inventory of a subnet."}),
    C("warn", "Very high scan rates can saturate links and trigger IPS blocks or outages. Set rates to what the network can handle and scan only authorized ranges.", "Speed is a risk as well as a feature.")],
    "Tap each tool."),
  S("demo", "Instructor demonstration", "Watch: from sweep to finding", [
    DEMO(("Sweep", "masscan -p1-65535 203.0.113.0/24 --rate 2000 (authorized public range) finds 9 hosts with open ports."),
         ("Detail", "nmap -sV -p <found ports> on those hosts shows one host running Elasticsearch 6.8 on 9200, reachable from the internet."),
         ("Check", "curl http://203.0.113.44:9200/_cat/indices returns index names without authentication."),
         ("Finding", "Critical: an unauthenticated database exposed to the internet, containing customer data."),
         ("Act", "Escalate immediately; block the port at the firewall and engage the owner to enable authentication.")),
    C("tip", "Use fast tools to find what's open, then precise tools to understand it. Don't stop at the port list.", "Context turns an open port into a finding.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: port states", [
    CHK("c1", "Nmap reports 445/tcp as filtered. What does this MOST likely mean?",
        ["SMB is running and accepting new connections", "A firewall is dropping probes to that port", "The host went offline and didn't answer at all", "SMB is installed but its service is stopped"], 1,
        ["That would be 'open'.", "Correct. No useful reply suggests filtering.", "An offline host would usually not appear as up with port results.", "A stopped service on a reachable host usually shows 'closed'."],
        "Nmap couldn't get a clear answer.",
        [("You must find open ports across a /8 public range you're authorized to test, as fast as possible. Which tool fits BEST?",
          ["Masscan with a controlled rate", "Nmap with -A against every host", "An Angry IP Scanner ping sweep", "Nikto run against each address"], 0,
          ["Correct. Masscan is built for very large, fast port sweeps.", "-A on a /8 would take an extremely long time.", "A ping sweep doesn't find open ports in depth.", "Nikto tests web servers, not port discovery."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Scanner output traps", [
    C("mistake", "'Filtered means closed.' It means unknown; the service may be reachable from elsewhere.", "Filtered results need checking from another vantage point."),
    C("mistake", "'The version column is always right.' Versions can be guessed, hidden or backported.", "Confirm with credentialed checks."),
    C("mistake", "'Faster scans are better.' High rates can cause outages and miss responses.", "Tune speed to the network.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Port states: open, closed, filtered, open|filtered", "VERSION column and outdated services", "Output formats (-oN, -oX, -oG, -oA), -Pn, NSE scripts, timing", "Masscan for speed, Angry IP for quick sweeps, Nmap for detail"),
    C("exam", "Expect an Nmap output exhibit and a question about which service is MOST concerning. Look for sensitive services exposed (databases, RDP, SMB) and old versions.", "Exposure plus age usually decides it.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Open, closed and filtered mean different things", "Versions are leads; confirm them", "Save output in all formats for comparison", "Masscan finds, Nmap explains")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which Nmap state means the host answered but nothing listens on the port?", ["closed", "filtered", "open", "open|filtered"], 0, "Closed ports reply with a reset."),
       AQ("Which option saves Nmap output in normal, XML and grepable formats at once?", ["-oA", "-oN", "-oX", "-oG"], 0, "-oA writes all three."),
       AQ("Which finding in an internet-facing server's scan is MOST concerning?", ["3306/tcp open mysql 5.5.62", "443/tcp open https nginx 1.25", "3389/tcp closed ms-wbt-server", "25/tcp filtered smtp"], 0, "An old database exposed to the internet is high risk."),
       AQ("What does nmap -Pn do?", ["Skips discovery and treats hosts as up", "Pings each host before every port probe", "Prints only the open ports in the output", "Runs the scan in paranoid timing mode"], 0, "Useful when hosts block ICMP."),
       AQ("Why are Masscan results often fed into Nmap?", ["Nmap adds service and version detail", "Masscan output can't be saved to files", "Nmap is faster on very large ranges", "Masscan can only scan UDP ports"], 0, "Masscan finds open ports quickly; Nmap characterizes them."))],
    "80% passes.")]}

L2 = {"id": "m10-l2", "module": "m10", "n": 2, "obj": ["2.2"], "subs": ["Vuln scanners: Nessus / Nuclei / OpenVAS", "Scanner output interpretation"],
 "title": "Vulnerability scanner reports", "minutes": 40,
 "sources": [OBJ, "Tenable Nessus documentation: plugins and severity", "Greenbone OpenVAS documentation: NVTs and Quality of Detection", "ProjectDiscovery Nuclei documentation: templates"],
 "slides": [
  S("intro", "Introduction", "Four thousand findings and a deadline", [
    P("A quarterly scan returns 4,200 findings across 600 hosts. Leadership wants to know what's urgent. The analyst's first job is to read the report correctly: what each finding means, how it was detected, how confident the scanner is, and what fixes it."),
    C("must", "A finding is only as trustworthy as its evidence. Read the plugin output, not just the title and severity.", "Evidence shows whether the scanner confirmed the issue or guessed it.")],
    "Ask how the learner would start on 4,200 findings."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Compare Nessus, OpenVAS and Nuclei", "Read the fields of a vulnerability finding", "Judge detection confidence from evidence", "Group findings to plan remediation")],
    "Objective 2.2 lists these scanners and output interpretation."),
  S("tools", "Conceptual explanation", "Three scanners", [
    T(["Scanner", "Model", "Notes"],
      ["Nessus (Tenable)", "Commercial; checks called plugins with numeric IDs", "Broad coverage; credentialed and compliance scans"],
      ["OpenVAS (Greenbone)", "Open source; checks called NVTs", "Reports a Quality of Detection (QoD) value showing how reliable each detection is"],
      ["Nuclei (ProjectDiscovery)", "Open source; YAML templates", "Fast, template-driven checks, popular for web and newly published issues; community templates vary in quality"]),
    C("compare", "Nessus and OpenVAS are general vulnerability scanners; Nuclei is a template engine that's excellent for targeted, fast checks across many hosts.", "Pick based on breadth vs speed of targeted checks.")],
    "Point out that all three can produce false positives."),
  S("finding", "Visual diagram", "Anatomy of a finding", [
    LOG("Plugin ID: 123456   Severity: Critical   CVSS v3.1: 9.8   CVE: CVE-2026-XXXXX (example)",
        "Name: Example Web Server < 2.4.60 Multiple Vulnerabilities",
        "Host: 10.30.1.25   Port: 80/tcp",
        "Plugin output: Installed version : 2.4.6   Fixed version : 2.4.60   (from Server banner)",
        "Solution: Upgrade to version 2.4.60 or later.",
        "First seen: 2026-08-14   Last seen: 2026-12-01"),
    DIAG(SVG("Finding fields", 640, 160, [
      ("sev", 10, 40, 145, 80, "Severity, CVSS", "How bad in general"),
      ("evid", 170, 40, 145, 80, "Plugin output", "How it was detected", True),
      ("fix", 330, 40, 145, 80, "Solution", "What fixes it"),
      ("age", 490, 40, 140, 80, "First/last seen", "How long open")]), {
      "sev": "The scanner's severity is usually based on the CVSS base score. It's a starting point; context (Module 11) adjusts priority.",
      "evid": "Shows what the scanner saw. 'From Server banner' means the version was read from a banner, which can be wrong if fixes were backported. Credentialed evidence (package version read from the host) is stronger.",
      "fix": "The recommended remediation, often an upgrade or configuration change. Many findings share one fix, such as a single OS update.",
      "age": "How long the finding has been open. Old critical findings may breach remediation SLAs."})],
    "Tap each field. The CVE number in the example is a placeholder, not a real CVE."),
  S("triage", "Technical explanation", "Working through a big report", [
    T(["Step", "Why"],
      ["Filter out informational findings", "They describe the system, not vulnerabilities"],
      ["Group by solution, not by finding", "One patch may close hundreds of findings"],
      ["Check evidence and detection method", "Spot likely false positives early"],
      ["Add context: exposure, asset criticality, exploitation (KEV, EPSS)", "Severity alone doesn't set priority"],
      ["Compare with the last scan", "New, fixed and recurring findings show progress and regressions"]),
    C("tip", "Grouping by solution often shrinks thousands of findings to a few dozen remediation actions.", "Owners act on fixes, not finding counts.")],
    "Ask why grouping by solution helps system owners."),
  S("demo", "Instructor demonstration", "Watch: reading the evidence", [
    DEMO(("Finding", "OpenVAS: 'OpenSSH < 8.8 vulnerability' on a RHEL server, QoD 30%."),
         ("Evidence", "Detected from the SSH banner 'OpenSSH_7.4' only."),
         ("Context", "Red Hat backports security fixes to its OpenSSH 7.4 packages, so the banner doesn't show patch status."),
         ("Validate", "A credentialed scan reads the installed package release, which includes the fix for this CVE."),
         ("Result", "False positive; documented with evidence and excluded for this host until the package changes.")),
    C("remember", "Low QoD or banner-only evidence on distributions that backport fixes is a common false positive pattern.", "Credentialed checks resolve most of these.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: interpreting reports", [
    CHK("c1", "A critical finding's evidence says the version was taken from a service banner on a host from a vendor that backports patches. What should the analyst do FIRST?",
        ["Patch immediately, since it's rated critical", "Validate with a credentialed check of the package", "Close it as a false positive straight away", "Lower its severity to medium in the report"], 1,
        ["Patching may be unnecessary if the fix is already installed.", "Correct. Confirm the installed package before acting.", "Closing without validation risks missing a real issue.", "Changing severity doesn't resolve whether it's real."],
        "Is it real? Check before acting.",
        [("A report has 3,000 findings, and 1,900 share the solution 'Apply the November cumulative update'. How should remediation be planned?",
          ["As one remediation action covering all 1,900", "As 1,900 separate tickets, one per finding", "By ignoring them as informational findings", "By rescanning before planning anything"], 0,
          ["Correct. Group by solution to make work manageable.", "Separate tickets for one fix waste effort.", "They're real vulnerabilities, not informational.", "Rescanning won't change the plan."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Report traps", [
    C("mistake", "'Severity equals priority.' Exposure, exploitation and asset value change priority.", "Module 11 covers prioritization."),
    C("mistake", "'Every finding is real.' Banner-based and version-only checks produce false positives.", "Read the evidence."),
    C("mistake", "'Fewer findings means safer.' A scan that couldn't log on finds less.", "Check credential success and coverage.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Nessus plugins, OpenVAS NVTs and QoD, Nuclei templates", "Finding fields: severity, CVSS, CVE, evidence, solution, first/last seen", "Banner-based evidence and backporting false positives", "Group by solution; compare scans over time"),
    C("exam", "If an exhibit shows a finding and asks for the BEST next step, check whether the evidence is confirmed or inferred before choosing 'patch'.", "Validation questions hinge on the evidence line.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Read the evidence and detection method for each finding", "Group findings by solution", "Add context before setting priority", "Use credentialed checks to validate doubtful findings")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("What does OpenVAS's QoD value indicate?", ["How reliable the detection is", "How severe the vulnerability is", "How old the finding is", "How many hosts are affected"], 0, "Quality of Detection reflects detection confidence."),
       AQ("Which scanner uses YAML templates for its checks?", ["Nuclei", "Nessus", "OpenVAS", "Nikto"], 0, "Nuclei is template-driven."),
       AQ("Which evidence is STRONGEST for a missing patch finding?", ["The installed package version, read with credentials", "A version number taken from the service's login banner", "The vendor's advisory listing all affected versions", "An Nmap -sV guess at the running service version"], 0, "Direct reads of installed packages are most reliable."),
       AQ("Why compare this quarter's scan with last quarter's?", ["To see new, fixed and recurring findings", "To recalculate every finding's CVSS score", "To close findings older than ninety days", "To reset every remediation SLA deadline"], 0, "Trends show progress and regressions."),
       AQ("Which findings can usually be filtered out first when triaging?", ["Informational findings", "Findings rated critical", "Findings on public hosts", "Findings listed in KEV"], 0, "Informational items describe the system rather than vulnerabilities."))],
    "80% passes.")]}

L3 = {"id": "m10-l3", "module": "m10", "n": 3, "obj": ["2.2"], "subs": ["Web app scanners: Burp / ZAP / Nikto"],
 "title": "Web application scanners", "minutes": 40,
 "sources": [OBJ, "PortSwigger Burp Suite documentation", "ZAP (Zed Attack Proxy) documentation (zaproxy.org)", "Nikto documentation (cirt.net / github.com/sullo/nikto)", "OWASP Web Security Testing Guide"],
 "slides": [
  S("intro", "Introduction", "The network scan said it was fine", [
    P("A network vulnerability scan shows a company's web server fully patched. A web application scan of the same site finds SQL injection in the search box and an admin page without authentication. The server software was fine; the application code wasn't."),
    C("must", "Web application scanners test the application itself: inputs, sessions, authentication and logic. Network scanners mostly check server software versions.", "Most web breaches exploit application flaws, not missing server patches.")],
    "Ask what a network scanner can't see about a web app."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Compare Burp Suite, ZAP and Nikto", "Describe crawling, passive scanning and active scanning", "Interpret common web scanner findings", "Plan web scanning safely")],
    "Objective 2.2 lists Burp, ZAP and Nikto."),
  S("tools", "Conceptual explanation", "Three tools", [
    T(["Tool", "What it is", "Typical use"],
      ["Burp Suite", "Intercepting proxy with tools such as Repeater and Intruder; automated scanner in the Professional edition", "Manual and assisted testing of requests and responses"],
      ["ZAP", "Free, open-source intercepting proxy and scanner", "Automated scans, including in CI pipelines, plus manual testing"],
      ["Nikto", "Command-line web server scanner", "Quick checks for outdated server software, default files and dangerous configurations; noisy and easy to detect"]),
    LOG("nikto -h https://test-portal.example.local",
        "+ Server: Apache/2.4.6 (CentOS)",
        "+ /phpinfo.php: Output from the phpinfo() function was found.",
        "+ /admin/: Admin login page found.",
        "+ The X-Content-Type-Options header is not set."),
    C("compare", "Burp and ZAP sit between the browser and the site to inspect and modify traffic; Nikto just fires a list of known checks at the server.", "Proxies support deep testing; Nikto gives a fast, shallow sweep.")],
    "Ask what phpinfo exposure reveals. (Detailed configuration.)"),
  S("modes", "Visual diagram", "Crawl, passive, active", [
    DIAG(SVG("Web scanning modes", 640, 190, [
      ("crawl", 10, 50, 190, 85, "Crawl / spider", "Map pages and inputs"),
      ("passive", 225, 50, 190, 85, "Passive scan", "Inspect traffic only"),
      ("active", 440, 50, 190, 85, "Active scan", "Send attack payloads", True)]), {
      "crawl": "The scanner follows links and forms to discover pages, parameters and API endpoints. Modern apps may need an authenticated, browser-based crawl to find everything.",
      "passive": "Analyzes requests and responses as they pass through, flagging issues such as missing security headers, cookies without Secure or HttpOnly flags and information leaks. It doesn't send extra requests.",
      "active": "Sends crafted payloads to every input to test for SQL injection, XSS, command injection and more. It can submit forms, create records or trigger emails, so run it against test environments or with care."}),
    C("warn", "Active web scans can change data: create accounts, place orders, delete records. Get permission, prefer test environments and exclude dangerous functions.", "Production damage from a scan is a real risk.")],
    "Tap each mode."),
  S("findings", "Technical explanation", "Common findings and what they mean", [
    T(["Finding", "Meaning", "Typical severity"],
      ["SQL injection", "Input reaches a database query unsafely", "High to critical"],
      ["Reflected or stored XSS", "Input is returned in pages without proper encoding", "Medium to high"],
      ["Missing security headers (CSP, HSTS, X-Content-Type-Options)", "Weaker browser-side protections", "Low to medium"],
      ["Cookie without Secure or HttpOnly", "Session cookies more exposed to theft", "Low to medium"],
      ["Directory listing or exposed backup files", "Sensitive files can be downloaded", "Medium to high"],
      ["Outdated server or framework", "Known vulnerabilities may apply", "Varies"]),
    C("tip", "Confirm high-severity findings manually, for example by replaying the request in Burp Repeater and checking the response, before reporting them.", "Manual confirmation filters false positives.")],
    "Point out that business-logic flaws are rarely found by automated scanners."),
  S("demo", "Instructor demonstration", "Watch: confirming a finding", [
    DEMO(("Scan", "ZAP active scan of the staging site reports 'SQL Injection' on parameter id in /orders?id=1042."),
         ("Replay", "In Burp Repeater, id=1042' returns a database error; id=1042 AND 1=1 and id=1042 AND 1=2 return different pages."),
         ("Conclusion", "Boolean-based SQL injection confirmed on staging; the same code runs in production."),
         ("Report", "Include the request, response evidence, impact and fix: parameterized queries."),
         ("Verify", "After the fix, re-test the parameter and run ZAP against staging again.")),
    C("exam", "Confirmed SQL injection is fixed in code with parameterized queries (prepared statements). A WAF rule is a compensating control while the fix is made.", "Questions often contrast the fix with the stopgap.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: web scanning", [
    CHK("c1", "A team wants a free scanner it can run automatically in its CI pipeline against a test deployment. Which fits BEST?",
        ["ZAP", "Nikto run by hand", "Masscan", "Recon-ng"], 0,
        ["Correct. ZAP is open source and designed to run automated scans, including in pipelines.", "Nikto checks servers, not application flaws in depth, and isn't run by hand in CI.", "Masscan scans ports, not web applications.", "Recon-ng is an OSINT framework."],
        "Free, automated, web application.",
        [("Which scan mode is MOST likely to change data in the application?",
          ["Active scanning", "Passive scanning", "Crawling only", "Header analysis"], 0,
          ["Correct. Active scans submit payloads to inputs and forms.", "Passive scans only inspect existing traffic.", "Crawling follows links, though it can trigger actions if not configured carefully.", "Header analysis just reads responses."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Web scanner traps", [
    C("mistake", "'A clean web scan means a secure app.' Scanners miss logic flaws and authorization issues such as BOLA.", "Combine scanning with manual testing."),
    C("mistake", "'Unauthenticated scans cover the app.' Most functions sit behind login.", "Configure authenticated scanning."),
    C("mistake", "'Nikto is a full web app scanner.' It mainly checks server configuration and known files.", "Use Burp or ZAP for application testing.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Burp (proxy, Repeater, Intruder), ZAP (open-source scanner and proxy), Nikto (server checks)", "Crawl, passive and active scanning", "Common findings and their fixes", "Scan safely: permission, test environments, authenticated scans"),
    C("exam", "If asked which tool to use to intercept and modify a request manually, choose Burp Suite (or ZAP); for a quick web server configuration check, Nikto.", "Tool purpose questions are common.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Web scanners test the application, not just the server", "Crawl, passive scan, active scan", "Confirm serious findings manually", "Active scans can change data: use test environments")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which Burp Suite tool replays and edits a single request?", ["Repeater", "Intruder", "Decoder", "Comparer"], 0, "Repeater resends edited requests."),
       AQ("Which finding would a passive scan typically report?", ["Missing security headers", "Blind SQL injection", "Stored XSS in comments", "Command injection"], 0, "Header issues are visible in normal responses."),
       AQ("What is the BEST fix for confirmed SQL injection?", ["Parameterized queries", "A new WAF signature", "Hiding the parameter", "Encoding the URL"], 0, "Parameterized queries fix the root cause."),
       AQ("Why configure authenticated web scans?", ["Most functions are behind login", "They can test the login page's TLS", "They avoid nearly all false positives", "They don't need a crawl of the site"], 0, "Unauthenticated scans miss logged-in functionality."),
       AQ("Nikto reports /phpinfo.php is accessible. Why does it matter?", ["It exposes detailed server configuration", "It proves SQL injection is present", "It means TLS is disabled on the site", "It shows the admin password in plain text"], 0, "phpinfo reveals versions, paths and settings useful to attackers."))],
    "80% passes.")]}

L4 = {"id": "m10-l4", "module": "m10", "n": 4, "obj": ["2.2"], "subs": ["Cloud assessment: ScoutSuite / Prowler / Trivy / Checkov"],
 "title": "Cloud assessment tools", "minutes": 40,
 "sources": [OBJ, "Prowler documentation (docs.prowler.com)", "ScoutSuite documentation (NCC Group, github.com/nccgroup/ScoutSuite)", "Trivy documentation (aquasecurity.github.io/trivy)", "Checkov documentation (checkov.io)"],
 "slides": [
  S("intro", "Introduction", "Misconfiguration is the cloud's top risk", [
    P("A cloud account has no unpatched servers at all; it's mostly managed services. Yet it has a storage bucket open to the public, an IAM user with no MFA and admin rights, and logging switched off in two regions. A traditional vulnerability scanner would report nothing."),
    C("must", "Cloud assessment tools check configuration through provider APIs and scan images and templates. They find the misconfigurations that cause most cloud breaches.", "Cloud risk is mostly configuration, not missing patches.")],
    "Ask why a network scanner can't see bucket permissions."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Describe what ScoutSuite, Prowler, Trivy and Checkov assess", "Choose the right tool for accounts, images and templates", "Read typical cloud findings", "Fit these tools into a cloud security workflow")],
    "Objective 2.2 lists these four tools."),
  S("tools", "Visual diagram", "Four tools, four targets", [
    DIAG(SVG("Cloud assessment tools", 640, 200, [
      ("scout", 10, 50, 145, 90, "ScoutSuite", "Account configuration"),
      ("prowler", 170, 50, 145, 90, "Prowler", "Best practice, compliance", True),
      ("trivy", 330, 50, 145, 90, "Trivy", "Images, filesystems, IaC"),
      ("checkov", 490, 50, 140, 90, "Checkov", "IaC templates")]), {
      "scout": "Open-source multi-cloud auditing tool from NCC Group. Reads configuration through APIs (AWS, Azure, GCP and others) and produces a report of risky settings by service.",
      "prowler": "Open-source tool for AWS, Azure and GCP that runs hundreds of security checks and maps them to frameworks such as CIS Benchmarks, PCI DSS and others.",
      "trivy": "Open-source scanner from Aqua Security for container images, filesystems, Git repositories, Kubernetes and IaC; finds vulnerable packages, misconfigurations, secrets and can produce SBOMs.",
      "checkov": "Open-source static analysis for IaC such as Terraform, CloudFormation, Kubernetes manifests and Helm charts; catches misconfigurations before deployment."})],
    "Tap each tool."),
  S("cmds", "Technical explanation", "Typical commands and findings", [
    LOG("prowler aws                               # run checks against the current AWS account",
        "scout aws                                 # ScoutSuite report for AWS",
        "trivy image registry.example.local/web:1.4  # vulnerabilities in a container image",
        "trivy config ./k8s                         # misconfigurations in manifests",
        "checkov -d ./terraform                     # IaC misconfigurations",
        "",
        "FAIL  s3_bucket_public_read          bucket: marketing-assets-prod",
        "FAIL  iam_user_mfa_enabled_console   user: build-admin",
        "FAIL  cloudtrail_multi_region_enabled",
        "HIGH  CVE-2026-XXXXX  openssl 3.0.2 -> fixed in 3.0.x   (image web:1.4, example)"),
    C("tip", "Run Checkov or Trivy config in the CI pipeline to stop misconfigurations before deployment, and Prowler or ScoutSuite on running accounts to catch drift and manual changes.", "Shift left and verify right.")],
    "Point out that these tools need read-only credentials to the cloud account."),
  S("demo", "Instructor demonstration", "Watch: assessing a new account", [
    DEMO(("Run", "Prowler with a read-only audit role across all regions."),
         ("Top findings", "A public S3 bucket with customer exports; an IAM user with admin rights and no MFA; CloudTrail not enabled in three regions."),
         ("Images", "Trivy scan of the main app image: 2 critical OS package vulnerabilities with fixes available."),
         ("Templates", "Checkov flags the Terraform that created the bucket: public ACL set in code."),
         ("Fix", "Fix the Terraform (so the issue doesn't return), block public access at account level, enforce MFA, enable organization-wide CloudTrail, rebuild the image.")),
    C("real", "Fixing the template rather than the live resource prevents the misconfiguration from being redeployed.", "IaC fixes are durable fixes.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: pick the tool", [
    CHK("c1", "A team wants to find vulnerable packages inside container images before pushing them to production. Which tool fits BEST?",
        ["Trivy", "Prowler", "ScoutSuite", "Nikto"], 0,
        ["Correct. Trivy scans container images for vulnerable packages.", "Prowler checks cloud account configuration.", "ScoutSuite audits cloud account configuration.", "Nikto checks web servers."],
        "The target is an image.",
        [("Which tool would BEST check running AWS accounts against CIS Benchmark controls?",
          ["Prowler", "Checkov", "Trivy image", "Masscan"], 0,
          ["Correct. Prowler runs checks mapped to CIS and other frameworks.", "Checkov analyzes templates before deployment, not running accounts.", "Trivy image scans images, not account settings.", "Masscan finds open ports."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Cloud tool traps", [
    C("mistake", "'The cloud provider scans our configuration for us.' Provider tools help, but configuration is the customer's responsibility.", "Shared responsibility applies."),
    C("mistake", "'Scanning templates is enough.' Manual console changes cause drift.", "Also assess running accounts."),
    C("mistake", "'Image scanning once is enough.' New CVEs affect existing images.", "Rescan images regularly.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("ScoutSuite and Prowler: cloud account configuration (Prowler maps to CIS and more)", "Trivy: images, filesystems, IaC, Kubernetes, secrets, SBOM", "Checkov: IaC static analysis", "Pipeline scanning plus running-account assessment"),
    C("exam", "Match the tool to the target: account, image, template. That's usually all a tool-choice question needs.", "Targets map cleanly to tools.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Cloud risk is mostly misconfiguration", "Prowler and ScoutSuite assess accounts", "Trivy scans images and more; Checkov scans IaC", "Fix templates, not only live resources")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which tool performs static analysis of Terraform templates?", ["Checkov", "Prowler", "Nmap", "ZAP"], 0, "Checkov scans IaC."),
       AQ("What kind of credentials should a cloud assessment tool normally use?", ["Read-only audit credentials", "The root account's access keys", "A developer's personal account", "No credentials at all"], 0, "Least privilege: assessment needs read access."),
       AQ("Which issue is a cloud configuration tool MOST likely to find?", ["A storage bucket open to the public", "A missing Windows security update", "SQL injection in an app's login form", "An outdated OpenSSL library in an image"], 0, "Configuration tools read cloud resource settings."),
       AQ("Why fix the IaC template as well as the live resource?", ["So the issue isn't redeployed later", "Because the console can't change ACLs", "So Prowler stops checking that bucket", "Because Checkov can only scan templates"], 0, "The template recreates the problem otherwise."),
       AQ("Which tool can also generate a software bill of materials for an image?", ["Trivy", "Nikto", "Recon-ng", "Angry IP Scanner"], 0, "Trivy can produce SBOMs."))],
    "80% passes.")]}

L5 = {"id": "m10-l5", "module": "m10", "n": 5, "obj": ["2.2"], "subs": ["Metasploit Framework", "BAS: Atomic Red Team / Caldera", "Maltego / Recon-ng"],
 "title": "Exploitation frameworks and BAS", "minutes": 40,
 "sources": [OBJ, "Metasploit documentation (docs.metasploit.com)", "Atomic Red Team (Red Canary, github.com/redcanaryco/atomic-red-team)", "MITRE Caldera documentation (caldera.mitre.org)", "Maltego and Recon-ng documentation"],
 "slides": [
  S("intro", "Introduction", "Proving it, safely", [
    P("A scanner says a server is vulnerable. The system owner says it isn't exploitable in practice and doesn't want downtime for a patch. With written authorization, a tester uses Metasploit in a test window and opens a shell on the server. The debate ends; the patch is scheduled."),
    P("Exploitation frameworks validate real exploitability; breach and attack simulation (BAS) tools test whether defences detect attacker techniques; OSINT tools map what attackers can learn."),
    C("must", "These are attacker tools used defensively, and only with explicit written authorization and agreed rules of engagement.", "Unauthorized use is illegal and can cause outages.")],
    "Ask why proof of exploitability can change a remediation decision."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Describe Metasploit's structure and basic workflow", "Explain how Atomic Red Team and Caldera test detections", "Describe Maltego and Recon-ng for OSINT reconnaissance", "State the authorization requirements for using them")],
    "Objective 2.2 lists Metasploit, BAS tools, Maltego and Recon-ng."),
  S("msf", "Technical explanation", "Metasploit Framework", [
    T(["Module type", "Purpose"],
      ["exploit", "Uses a vulnerability to run code on a target"],
      ["payload", "What runs after exploitation, such as a Meterpreter session or reverse shell"],
      ["auxiliary", "Scanning, fuzzing and other non-exploit tasks"],
      ["post", "Actions after access, such as gathering information"]),
    LOG("msfconsole",
        "msf6 > search type:exploit name:example_service",
        "msf6 > use exploit/multi/http/example_service_rce",
        "msf6 exploit(...) > set RHOSTS 10.30.1.25",
        "msf6 exploit(...) > set LHOST 10.30.9.5",
        "msf6 exploit(...) > check        # many modules can test without exploiting",
        "msf6 exploit(...) > run"),
    C("tip", "Many exploit modules support 'check', which tests whether a target appears vulnerable without running the exploit. Use it first where available.", "Less risk, often enough evidence.")],
    "Module names in the example are illustrative."),
  S("bas", "Visual diagram", "Breach and attack simulation", [
    DIAG(SVG("BAS tools", 640, 190, [
      ("art", 10, 50, 300, 90, "Atomic Red Team", "Small tests per ATT&CK technique", True),
      ("cal", 330, 50, 300, 90, "MITRE Caldera", "Automated adversary emulation")]), {
      "art": "A library of small, focused tests ('atomics'), each mapped to an ATT&CK technique, such as dumping lsass for T1003.001. Run individually (for example with Invoke-AtomicTest in PowerShell) to check whether detections fire.",
      "cal": "A platform that deploys agents and chains techniques into automated operations that emulate an adversary's behaviour, useful for repeatable purple-team exercises."}),
    LOG("Invoke-AtomicTest T1053.005 -TestNumbers 1     # create a scheduled task, as an attacker would",
        "Invoke-AtomicTest T1053.005 -TestNumbers 1 -Cleanup"),
    C("compare", "Vulnerability scanning asks 'are we vulnerable?'; BAS asks 'would we detect and stop this technique?'", "BAS validates the SOC's detections and the ATT&CK heat map.")],
    "Tap each tool."),
  S("osint", "Technical explanation", "Maltego and Recon-ng", [
    T(["Tool", "What it does"],
      ["Maltego", "Graphical link analysis: 'transforms' query data sources and draw relationships between domains, IPs, people, email addresses and organizations"],
      ["Recon-ng", "Command-line, modular OSINT framework with workspaces; modules gather subdomains, contacts, hosts and more from public sources"]),
    C("tip", "Run OSINT tools against your own organization to see what attackers can learn: exposed subdomains, staff names and email formats for phishing, and leaked technology details.", "Knowing your exposure helps reduce it.")],
    "Ask what an attacker could do with a list of employee email addresses."),
  S("demo", "Instructor demonstration", "Watch: validating a detection", [
    DEMO(("Goal", "Confirm the new detection for scheduled-task persistence works."),
         ("Authorize", "A change ticket and the SOC lead approve an Atomic Red Team test on a lab workstation."),
         ("Run", "Invoke-AtomicTest T1053.005 creates a task the way attackers do."),
         ("Observe", "EDR records the task; the SIEM rule fires within 2 minutes; the alert has the right severity and context."),
         ("Record", "The ATT&CK heat map cell turns green with the test date; the test is cleaned up and scheduled monthly.")),
    C("warn", "Run exploitation and simulation tools only within written scope, on approved systems and times, with stakeholders informed.", "Rules of engagement protect the business and the tester.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: pick the tool", [
    CHK("c1", "The SOC wants to test whether its detections fire for specific ATT&CK techniques on a lab host. Which tool fits BEST?",
        ["Atomic Red Team", "Maltego transforms", "Nessus Professional", "Metasploit Framework"], 0,
        ["Correct. Atomic tests are mapped to ATT&CK techniques for detection testing.", "Maltego is for OSINT link analysis.", "Nessus scans for vulnerabilities, not detection coverage.", "Metasploit validates exploitability; it isn't organized around testing detections technique by technique."],
        "Technique-by-technique tests.",
        [("In Metasploit, which module type runs code on the target after exploitation?",
          ["Payload", "Auxiliary", "Encoder", "Post"], 0,
          ["Correct. The payload is what runs once the exploit succeeds, such as Meterpreter.", "Auxiliary modules scan or fuzz without exploitation.", "Encoders transform payloads; they don't run on their own.", "Post modules run after a session exists, not as the initial code."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Offensive-tool traps", [
    C("mistake", "'Internal staff can exploit anything inside our own network.' Authorization and scope are still required.", "Get written approval."),
    C("mistake", "'BAS replaces penetration testing.' BAS tests known techniques repeatedly; pen tests find new paths creatively.", "They complement each other."),
    C("mistake", "'OSINT is harmless.' It's the attacker's first step and reveals real exposure.", "Treat findings as risk to reduce.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Metasploit modules: exploit, payload, auxiliary, post; check before run", "Atomic Red Team (ATT&CK-mapped tests) and Caldera (automated emulation)", "Maltego (graphical link analysis) and Recon-ng (modular CLI OSINT)", "Authorization and rules of engagement"),
    C("exam", "If a scenario needs proof that a vulnerability is exploitable, an exploitation framework under authorization is the answer; if it needs proof that detections work, choose BAS.", "Validation of the vulnerability vs validation of the defence.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Metasploit validates exploitability", "BAS validates detections against ATT&CK techniques", "Maltego and Recon-ng map public exposure", "Always work within written authorization")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which Metasploit command tests some targets without exploiting them?", ["check", "run", "sessions", "exploit -j"], 0, "check tests vulnerability where the module supports it."),
       AQ("What is MITRE Caldera mainly used for?", ["Automated adversary emulation", "Passive DNS history lookups", "Static analysis of IaC files", "Container image scanning"], 0, "Caldera chains techniques to emulate adversaries."),
       AQ("Which tool draws graphs of relationships between OSINT entities?", ["Maltego", "Recon-ng", "Nuclei", "Prowler"], 0, "Maltego visualizes links using transforms."),
       AQ("What must be in place before running Metasploit against company systems?", ["Written authorization and scope", "The latest Metasploit Pro licence", "A credentialed Nessus scan", "An external ASV scan report"], 0, "Authorization and rules of engagement are required."),
       AQ("Which question does BAS answer?", ["Would we detect this technique?", "Which CVEs affect this host?", "Which ports are open here?", "Which domains are newly registered?"], 0, "BAS validates detection and prevention."))],
    "80% passes.")]}

L6 = {"id": "m10-l6", "module": "m10", "n": 6, "obj": ["2.2"], "subs": ["Scanner output interpretation", "Criteria: true/false positives", "Criteria: true/false negatives"],
 "title": "Validating findings: true and false results", "minutes": 35,
 "sources": [OBJ, "NIST SP 800-115", "NIST SP 800-40 Rev. 4"],
 "slides": [
  S("intro", "Introduction", "Trust, but verify the scanner", [
    P("A system owner pushes back: 'Your scanner says we're missing a patch we installed last month.' Sometimes the owner is right. Sometimes the patch failed silently. The analyst's job is to find out with evidence, not argument."),
    C("must", "Validate before you escalate: confirm true positives, document false positives, and look for false negatives the scan may have missed.", "Credibility with system owners depends on accurate findings.")],
    "Ask how the learner would settle that disagreement."),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Apply true/false positive and negative terms to scan results", "Recognize common causes of false positives and false negatives", "Validate findings with appropriate methods", "Document and manage false positive exceptions")],
    "Objective 2.2 covers output interpretation; 2.3 lists true/false positives and negatives."),
  S("matrix", "Conceptual explanation", "The four outcomes for scans", [
    T(["", "Vulnerability really present", "Not present"],
      ["Scanner reports it", "True positive: fix it", "False positive: document and suppress"],
      ["Scanner doesn't report it", "False negative: the dangerous one", "True negative"]),
    T(["Common false positive causes", "Common false negative causes"],
      ["Banner-based version detection with backported patches", "Non-credentialed scans that can't see local software"],
      ["Mitigating configuration the scanner can't see", "Firewalls blocking probes; hosts offline during the scan"],
      ["Outdated or overly broad plug-ins", "Missing or outdated plug-ins for new vulnerabilities"],
      ["Shared hostnames or IPs reused by another device", "Failed credential logons that silently reduce checks"]),
    C("warn", "Always check whether credentialed logons succeeded. A failed logon turns a deep scan into a shallow one without obvious errors.", "This is a classic hidden false negative source.")],
    "Ask which outcome is most dangerous and why."),
  S("validate", "Visual diagram", "Validation methods", [
    DIAG(SVG("Validating a finding", 640, 190, [
      ("cred", 10, 50, 145, 85, "Credentialed check", "Read installed versions"),
      ("manual", 170, 50, 145, 85, "Manual check", "Commands, config", True),
      ("second", 330, 50, 145, 85, "Second tool", "Different method"),
      ("exploit", 490, 50, 140, 85, "Safe proof", "Authorized test")]), {
      "cred": "Rescan with credentials, or read the package or file version directly. Resolves most banner-based disputes.",
      "manual": "Run commands such as rpm -q openssl, dpkg -l | grep openssl, or check the registry or file version on Windows; review the configuration that would mitigate the issue.",
      "second": "Confirm with another scanner or method, such as Nmap NSE, Nuclei or a manual request.",
      "exploit": "Where authorized and safe, use a check module or proof-of-concept in a test environment to show exploitability."}),
    C("tip", "Record the evidence for every false positive decision: what was checked, the result, who verified it and when to review it again.", "Documented exceptions survive audits and staff changes.")],
    "Tap each method."),
  S("demo", "Instructor demonstration", "Watch: settling a dispute", [
    DEMO(("Claim", "Scanner: 'Missing KB5012345' (example update) on SQL-02. Owner: 'We installed it last month.'"),
         ("Check", "Get-HotFix -Id KB5012345 on SQL-02 returns nothing; Windows Update history shows the install failed and rolled back."),
         ("Result", "True positive: the patch never applied. The owner's records showed the attempt, not the result."),
         ("Second case", "On SQL-03 the update is installed, but the scan's credentialed logon failed, so it fell back to remote checks."),
         ("Fix", "Repair the scan credentials for SQL-03 and add an alert on credential failures in scan results.")),
    C("cmd", "Get-HotFix (Windows), rpm -q or dpkg -l (Linux) quickly confirm whether a specific update or package version is installed.", "Direct checks end most patch disputes.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: true or false?", [
    CHK("c1", "A scan reports a vulnerability, but a credentialed check shows the fixed package is installed and the banner simply wasn't updated. How should it be classified?",
        ["True positive", "False positive", "False negative", "True negative"], 1,
        ["The vulnerability isn't actually present.", "Correct. Reported, but not really present.", "A false negative is a missed real vulnerability.", "A true negative means correctly not reported."],
        "Reported, but not real.",
        [("A scanner reports a host as clean, but its credentialed logon failed and an attacker later exploits an unpatched service. What happened in the scan?",
          ["A false negative", "A false positive", "A true positive", "A true negative"], 0,
          ["Correct. A real vulnerability was present but not reported.", "A false positive is reported but not real.", "A true positive would have reported it.", "A true negative means it really wasn't vulnerable."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Validation traps", [
    C("mistake", "'The owner says it's patched, so it's a false positive.' Records show intent; systems show results.", "Verify on the host."),
    C("mistake", "'Suppress false positives permanently.' Conditions change with updates and redeployments.", "Set review dates on exceptions."),
    C("mistake", "'No findings means no vulnerabilities.' Check coverage and credential success first.", "Clean results can be false negatives.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("TP, FP, FN, TN for scan findings", "False positive causes: banners, backports, unseen mitigations", "False negative causes: no credentials, blocked probes, outdated plug-ins, offline hosts", "Validation: credentialed checks, manual commands, second tool, safe proof"),
    C("exam", "If asked how to reduce false positives in vulnerability scans, the BEST answer is usually credentialed scanning; if asked about missed findings, check coverage, credentials and plug-in updates.", "These pairings come up repeatedly.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("False negatives are the most dangerous outcome", "Banner-based detection causes many false positives", "Validate with credentialed and manual checks", "Document exceptions with evidence and review dates")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which scan outcome is MOST dangerous?", ["False negative", "False positive", "True positive", "True negative"], 0, "A missed vulnerability gets no remediation."),
       AQ("Which change MOST reduces false positives from banner-based checks?", ["Credentialed scanning", "Faster scan timing", "Scanning fewer ports", "Turning off safe checks"], 0, "Credentialed scans read actual versions."),
       AQ("Which Linux command confirms an installed package version on RHEL?", ["rpm -q openssl", "uname -a", "ls /etc/openssl", "ps -ef | grep ssl"], 0, "rpm -q queries the installed package."),
       AQ("A credentialed scan's logon failed on several hosts. What is the risk?", ["Missed findings (false negatives)", "More false positive findings reported", "Inflated CVSS scores on those hosts", "Duplicate findings across the hosts"], 0, "Without logon, local checks don't run."),
       AQ("What should a false positive exception record include?", ["The evidence and a review date", "Only the scanner's plugin ID", "The system owner's opinion", "A screenshot of the report title"], 0, "Evidence and review dates keep exceptions trustworthy."))],
    "80% passes.")]}

LESSONS = [L1, L2, L3, L4, L5, L6]
