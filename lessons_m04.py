from lib import *

OBJ = "CompTIA CySA+ CS0-004 exam objectives, objective 1.1"

L1 = {"id": "m04-l1", "module": "m04", "n": 1, "obj": ["1.1"], "subs": ["IAM: authentication and authorization methods"],
 "title": "Authentication and authorization methods", "minutes": 45,
 "sources": [OBJ, "NIST SP 800-63B, Digital Identity Guidelines: Authentication", "Microsoft Learn: Kerberos authentication overview; Audit Kerberos Service Ticket Operations (4769)", "OASIS SAML 2.0; RFC 6749 (OAuth 2.0); OpenID Connect Core 1.0", "MITRE ATT&CK T1558 Steal or Forge Kerberos Tickets; T1621 MFA Request Generation"],
 "slides": [
  S("intro", "Introduction", "The attacker who logs in", [
    P("An employee's phone buzzes with an MFA push at 1 a.m. Then again, and again. On the eleventh prompt, half asleep, they tap Approve. The attacker, who already had the password from a phishing kit, is now signed in to email, files and the VPN."),
    P("Most modern intrusions use valid identities rather than exploits. Analysts need to understand how authentication and authorization work to recognize when they're being abused."),
    C("must", "Authentication proves who you are; authorization decides what you can do. Attacks target both: stealing or bypassing authentication, and abusing excessive authorization.", "Identity is the most common initial access path in modern incidents.")],
    "Ask: what in the logs would show the push-bombing attack?"),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Compare MFA methods and identify which resist phishing", "Explain SSO with SAML, OAuth 2.0 and OpenID Connect", "Describe Kerberos and recognize Kerberos attacks in logs", "Compare RBAC, ABAC, MAC and DAC")],
    "Objective 1.1 lists authentication and authorization methods under IAM."),
  S("mfa", "Conceptual explanation", "MFA: not all factors are equal", [
    T(["Method", "Factor", "Phishing resistance"],
      ["SMS or voice code", "Something you have (phone number)", "Low: codes can be phished or SIM-swapped"],
      ["Authenticator app code (TOTP)", "Something you have", "Low: codes can be relayed by phishing proxies"],
      ["Push approval", "Something you have", "Low to medium: vulnerable to push fatigue; number matching helps"],
      ["FIDO2 / WebAuthn security key or passkey", "Something you have, often plus biometric or PIN", "High: bound to the real site's origin, so a fake site can't use it"],
      ["Smart card / certificate", "Something you have plus PIN", "High"]),
    C("compare", "Adversary-in-the-middle phishing kits relay a one-time code or steal the session cookie after MFA. FIDO2 and passkeys resist this because the credential only works for the genuine domain.", "This is why 'phishing-resistant MFA' is now the recommended standard for high-risk accounts.")],
    "Ask which method the learner's own organization uses."),
  S("sso", "Technical explanation", "Single sign-on protocols", [
    T(["Protocol", "Purpose", "Key artefact"],
      ["SAML 2.0", "SSO to web apps, common in enterprises", "XML assertion signed by the identity provider (IdP), sent to the service provider (SP)"],
      ["OAuth 2.0", "Delegated authorization: let an app act on your behalf", "Access token (and refresh token) with scopes"],
      ["OpenID Connect (OIDC)", "Authentication layer on top of OAuth 2.0", "ID token (a JWT) describing the user"],
      ["Kerberos", "Ticket-based authentication inside Windows domains", "Ticket-granting ticket (TGT) and service tickets"]),
    C("remember", "OAuth is about authorization (what an app may access); OIDC adds authentication (who the user is). SAML does authentication and is XML-based.", "Distinguishing these three is a common exam item.")],
    "Point out that consent phishing abuses OAuth: users grant a malicious app access to their mailbox."),
  S("kerberos", "Visual diagram", "Kerberos and its attacks", [
    DIAG(SVG("Kerberos flow", 640, 220, [
      ("client", 20, 80, 140, 60, "Client", "User logs on"),
      ("as", 240, 10, 170, 60, "KDC: AS", "Issues TGT (4768)"),
      ("tgs", 240, 150, 170, 60, "KDC: TGS", "Issues service ticket (4769)", True),
      ("svc", 480, 80, 140, 60, "Service", "File share, SQL")],
      "M160 100 L240 40 M160 120 L240 180 M410 180 L480 120"), {
      "client": "The user authenticates once and receives tickets, so the password isn't sent to each service. Kerberos uses TCP/UDP port 88 and needs synchronized clocks.",
      "as": "The Authentication Service on the domain controller checks the user's key and issues a ticket-granting ticket, encrypted with the krbtgt account's key. Event 4768 records the request; 4771 records a pre-authentication failure.",
      "tgs": "The client presents its TGT to request a service ticket for a specific service principal name (SPN). Event 4769 records it. Kerberoasting requests many service tickets, often with weak RC4 encryption (ticket encryption type 0x17), and cracks them offline to recover service account passwords.",
      "svc": "The service accepts the ticket. If an attacker steals the krbtgt hash, they can forge TGTs for any user (a golden ticket); with a service account's hash they can forge tickets for that service (a silver ticket)."}),
    C("exam", "Kerberoasting: many 4769 events from one account for different SPNs, often RC4. Golden ticket: forged TGTs after krbtgt compromise; the fix includes resetting the krbtgt password twice.", "These attacks appear in log-analysis questions.")],
    "Tap each part."),
  S("authz", "Technical explanation", "Authorization models", [
    T(["Model", "How access is decided", "Example"],
      ["RBAC (role-based)", "By job role", "Members of 'HR-Staff' can read the HR share"],
      ["ABAC (attribute-based)", "By attributes of user, resource and context", "Finance users on managed devices, during work hours, can approve payments"],
      ["MAC (mandatory)", "By labels set by the system or policy", "Only 'Secret'-cleared users can read 'Secret' files"],
      ["DAC (discretionary)", "By the resource owner", "A file owner shares a folder with a colleague"]),
    C("tip", "Conditional access policies are ABAC in practice: they combine user, device health, location and risk to allow, block or require extra verification.", "Analysts often read conditional access results in sign-in logs.")],
    "Ask which model the learner's file shares use. (Usually RBAC plus DAC.)"),
  S("demo", "Instructor demonstration", "Watch: spotting MFA fatigue", [
    DEMO(("Sign-in log", "User r.ortiz: 11 MFA push requests between 01:02 and 01:09 from 198.51.100.61, ten denied or timed out, the eleventh approved."),
         ("Context", "r.ortiz is in Chicago; the IP geolocates to another country and belongs to a hosting provider."),
         ("What followed", "Two minutes later a new inbox rule moves messages containing 'invoice' to RSS Feeds, and a new MFA method is registered."),
         ("Decide", "True positive: MFA fatigue leading to account takeover and likely business email compromise preparation."),
         ("Respond", "Revoke sessions and refresh tokens, reset the password, remove the new MFA method and inbox rule, and move the user to number matching or a FIDO2 key.")),
    C("cmd", "In identity provider logs, filter by user and look at MFA result, IP, device and the actions right after success: new MFA methods, inbox rules, OAuth consents.", "Post-logon actions confirm whether an approval was malicious.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: identity attacks", [
    CHK("c1", "A domain controller logs hundreds of 4769 events in a few minutes from one user account, each for a different SPN and using RC4 encryption. What is MOST likely happening?",
        ["A golden ticket attack using a forged TGT", "Kerberoasting to crack service account passwords", "Password spraying against many user accounts", "Normal logon activity from a busy file server"], 1,
        ["A golden ticket forges TGTs; it doesn't need bulk service ticket requests.", "Correct. Bulk service ticket requests, especially RC4, are the Kerberoasting pattern.", "Spraying shows failed logons (4625 or 4771) across many accounts, not 4769 requests.", "One user requesting hundreds of different SPNs in minutes isn't normal."],
        "Which attack collects service tickets to crack offline?",
        [("Which MFA method BEST resists adversary-in-the-middle phishing?",
          ["SMS one-time codes sent to the user's phone", "FIDO2 security keys or passkeys bound to the site", "Push approvals with a 30-second timeout", "Six-digit codes from an authenticator app"], 1,
          ["SMS codes can be relayed or intercepted.", "Correct. FIDO2 credentials only work for the genuine origin, so a proxy site can't use them.", "Pushes can be approved for an attacker's sign-in.", "TOTP codes can be relayed in real time by phishing proxies."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Identity myths", [
    C("mistake", "'MFA stops account takeover.' Phishable MFA can be relayed, fatigued or bypassed by stealing session cookies.", "Session and token theft are now common after MFA."),
    C("mistake", "'OAuth logs you in.' OAuth grants an app access; OIDC is the authentication layer.", "Mixing them up leads to wrong answers about SSO."),
    C("mistake", "'Resetting the password ends the incident.' Existing sessions and refresh tokens may stay valid; revoke them too.", "Attackers keep access through tokens after a reset.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Phishing-resistant MFA (FIDO2, passkeys, smart cards) vs phishable MFA", "SAML vs OAuth vs OIDC vs Kerberos", "Kerberoasting (4769, RC4) and golden tickets (krbtgt)", "RBAC, ABAC, MAC, DAC and conditional access"),
    C("exam", "After an account takeover, the BEST answers include revoking sessions or tokens, not only resetting the password.", "This catches many candidates who stop at the password reset.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Authentication proves identity; authorization grants access", "FIDO2 and passkeys resist phishing; SMS, TOTP and push don't", "SSO: SAML (XML assertions), OAuth (delegated access), OIDC (identity on OAuth)", "Kerberos: 4768 TGT, 4769 service ticket; watch for Kerberoasting and golden tickets")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which protocol adds user authentication on top of OAuth 2.0?", ["SAML 2.0", "OpenID Connect", "Kerberos", "LDAP"], 1, "OIDC adds an ID token to OAuth 2.0."),
       AQ("A user approves the eleventh unexpected push prompt at 1 a.m. What attack is this?", ["Adversary-in-the-middle phishing", "MFA fatigue (push bombing)", "SIM swapping of the user's number", "Session cookie replay"], 1, "Repeated prompts until the user approves is MFA fatigue."),
       AQ("Which access model grants access based on user, device and context attributes?", ["DAC", "MAC", "ABAC", "RBAC"], 2, "Attribute-based access control evaluates multiple attributes."),
       AQ("After a golden ticket attack, which account's password must be reset (twice)?", ["Administrator", "krbtgt", "Guest", "The affected user"], 1, "TGTs are encrypted with the krbtgt key; resetting it twice invalidates forged tickets."),
       AQ("After confirming an account takeover, what should accompany the password reset?", ["Revoking active sessions and refresh tokens", "Forcing the user to re-enroll the same push app", "Blocking sign-ins from the attacker's single IP", "Lowering the account's password expiry to 30 days"], 0, "Existing tokens can keep the attacker signed in after a reset."))],
    "80% passes.")]}

L2 = {"id": "m04-l2", "module": "m04", "n": 2, "obj": ["1.1"], "subs": ["IAM: PAM", "IAM: secrets management"],
 "title": "PAM, secrets and just-in-time access", "minutes": 40,
 "sources": [OBJ, "NIST SP 800-53 Rev. 5, AC-6 Least Privilege", "Microsoft Learn: Windows LAPS; Securing privileged access (enterprise access model)", "OWASP Secrets Management Cheat Sheet"],
 "slides": [
  S("intro", "Introduction", "The keys to the kingdom", [
    P("A ransomware group needs only two things after getting in: a privileged account and time. In many incidents they find both quickly, through a domain admin who logs on to ordinary workstations, a shared local admin password used on every PC, or a cloud key sitting in a script."),
    P("Privileged access management (PAM) and secrets management reduce how many powerful credentials exist, where they live and how long they're valid."),
    C("must", "Fewer standing privileges, stored in a vault, granted just in time and fully logged: that's the goal of PAM.", "Privileged credentials are what turn a single compromised host into a domain-wide incident.")],
    "Ask: how many accounts in your organization could delete every backup?"),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Describe PAM capabilities: vaulting, rotation, session recording and just-in-time access", "Explain why unique local admin passwords matter (LAPS)", "Describe secrets management and how secrets leak", "Recognize privileged-access abuse in logs")],
    "Objective 1.1 lists PAM and secrets management under IAM."),
  S("pam", "Conceptual explanation", "What PAM does", [
    DIAG(SVG("PAM capabilities", 640, 200, [
      ("vault", 10, 30, 145, 65, "Vault", "Credentials stored"),
      ("jit", 170, 30, 145, 65, "Just in time", "Temporary elevation", True),
      ("session", 330, 30, 145, 65, "Session proxy", "Record and monitor"),
      ("rotate", 490, 30, 140, 65, "Rotation", "Change after use"),
      ("approve", 170, 120, 145, 65, "Approval", "Request and justify"),
      ("audit", 330, 120, 145, 65, "Audit", "Who, what, when")]), {
      "vault": "Privileged passwords and keys are held in an encrypted vault rather than known by people. Admins check them out when needed.",
      "jit": "Instead of being permanent members of Domain Admins, admins receive privileges for a limited time for a specific task. No standing privilege means less to steal.",
      "session": "Privileged sessions go through a proxy or jump host that records keystrokes or video, so actions can be reviewed.",
      "rotate": "Passwords are changed automatically after check-out or on a schedule, so a copied password soon stops working.",
      "approve": "Access requests can require a ticket number or manager approval, which also creates an audit trail.",
      "audit": "Every check-out, elevation and session is logged and can be sent to the SIEM."}),
    C("compare", "Standing privilege vs just-in-time: standing admin rights are always available to an attacker who steals the account; JIT rights exist only during an approved window.", "Removing standing privilege shrinks the window of opportunity.")],
    "Tap each capability."),
  S("windows", "Technical explanation", "Privilege on Windows networks", [
    UL("Admin tiering: domain admins only log on to domain controllers and admin workstations, never to user PCs, so their credentials aren't left in memory where attackers harvest them",
       "Windows LAPS gives every computer a unique, rotated local administrator password, stopping attackers reusing one password on every machine",
       "Break-glass (emergency) accounts: vaulted, monitored, alert on every use"),
    T(["Event ID", "Meaning", "Why watch it"],
      ["4672", "Special privileges assigned to new logon", "Admin-level logons; unexpected hosts or times stand out"],
      ["4728 / 4732 / 4756", "Member added to a security-enabled global / local / universal group", "Someone added to Domain Admins or local Administrators"],
      ["4724", "Attempt to reset an account's password", "Takeover of other accounts"]),
    C("remember", "LAPS stops lateral movement with one shared local admin password; tiering stops domain admin credentials ending up on workstations.", "Both are classic answers for limiting credential reuse.")],
    "Ask the learner what pass-the-hash relies on. (Reused credentials.)"),
  S("secrets", "Technical explanation", "Secrets management", [
    T(["Where secrets leak", "Better practice"],
      ["Hard-coded in source code or scripts", "Fetch at runtime from a secrets manager (HashiCorp Vault, AWS Secrets Manager, Azure Key Vault)"],
      ["Committed to Git (even if later deleted)", "Secret scanning in repositories and CI; rewrite history and rotate on exposure"],
      ["Environment variables and config files on servers", "Short-lived, dynamically issued credentials where possible"],
      ["Chat messages, tickets, wikis", "Share through the vault, never in plain text"],
      ["Container images and logs", "Inject at runtime; mask secrets in logs"]),
    C("warn", "Deleting a committed secret doesn't remove it from Git history or from anyone who already cloned the repo. Treat it as compromised and rotate it.", "Removing the file is not the same as revoking the secret.")],
    "Mention that public repositories are scanned by attackers within minutes."),
  S("demo", "Instructor demonstration", "Watch: an unexpected admin", [
    DEMO(("Alert", "SIEM: 4728, user 'svc_print' added to Domain Admins at 23:41 by account 'helpdesk.t2'."),
         ("Context", "No change ticket exists. helpdesk.t2 shouldn't have rights to modify Domain Admins at all."),
         ("Trace", "4624 shows helpdesk.t2 logged on from WS-118 at 23:30; EDR on WS-118 shows a credential-dumping tool ran at 23:25."),
         ("Decide", "True positive: privilege escalation in progress. Remove svc_print from Domain Admins, disable both accounts, isolate WS-118 and escalate."),
         ("Improve", "Find out why helpdesk.t2 could change the group (excess delegation), and move domain admin rights to just-in-time elevation.")),
    C("tip", "Alert on any change to privileged groups. These changes are rare and high-value, so the alert produces little noise.", "It's one of the most effective detections a SOC can run.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: privilege", [
    CHK("c1", "Attackers used one local administrator password, identical on every workstation, to move between 300 PCs. Which control would MOST directly prevent this?",
        ["Windows LAPS with unique, rotated local admin passwords", "A longer password expiry policy for domain users", "Adding every helpdesk user to Domain Admins", "Disabling Windows Event Forwarding on workstations"], 0,
        ["Correct. Unique passwords per machine stop one stolen password unlocking every PC.", "Domain user password policy doesn't change the shared local admin password.", "That would greatly increase privilege, not reduce it.", "Disabling forwarding reduces visibility and doesn't stop reuse."],
        "What made the single password work everywhere?",
        [("A developer deletes a file containing an AWS secret key from a public GitHub repository an hour after committing it. What should happen NEXT?",
          ["Nothing more, since the file has now been deleted", "Rotate or deactivate the key and review its recent activity", "Make the repository private and keep the key in use", "Ask GitHub to remove the commit and wait for confirmation"], 1,
          ["The key remains in history and may already have been copied.", "Correct. Treat the key as compromised: revoke it and check what it was used for.", "Making it private doesn't undo exposure that already happened.", "History cleanup helps, but the key must be revoked first."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Privilege myths", [
    C("mistake", "'Admins need permanent admin rights.' Most admin tasks can use just-in-time elevation.", "Standing privilege is what attackers look for first."),
    C("mistake", "'A vault solves everything.' If admins still log on to workstations with privileged accounts, credentials end up in memory anyway.", "PAM works with tiering and secure admin workstations."),
    C("mistake", "'Service accounts are low risk.' They often have broad rights, weak or old passwords and no MFA.", "They're prime Kerberoasting and lateral movement targets.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("PAM: vaulting, JIT, session recording, rotation, approval", "LAPS for unique local admin passwords", "Secrets managers instead of hard-coded credentials; rotate on exposure", "Event IDs 4672 and 4728/4732/4756 for privileged activity"),
    C("exam", "If a scenario describes hard-coded credentials in code, the BEST fix is a secrets manager plus rotation, not just deleting the line.", "Rotation addresses the exposure that already happened.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Reduce standing privilege: JIT, approval, vaults, rotation", "Record and audit privileged sessions", "Unique local admin passwords (LAPS) and admin tiering limit lateral movement", "Keep secrets in a manager; rotate any secret that's been exposed")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("What is the MAIN benefit of just-in-time privileged access?", ["Admins can skip MFA when making urgent changes", "Admin rights exist only for approved time windows", "Admin passwords no longer need to be rotated", "Fewer admin accounts need to be audited each year"], 1, "JIT removes standing privilege."),
       AQ("Which Event ID records a member being added to a security-enabled global group?", ["4624", "4728", "4688", "4771"], 1, "4728 is added to a global group; 4732 local; 4756 universal."),
       AQ("Where should an application's database password be stored?", ["In an encrypted config file beside the app", "In a secrets manager, fetched at runtime", "In an environment variable set by the image", "In the source code, in a private repository"], 1, "Secrets managers keep credentials out of code and images."),
       AQ("Why should domain admins avoid logging on to ordinary workstations?", ["It triggers Kerberos clock-skew errors on the PCs", "Their credentials can be left in memory and stolen", "It applies domain controller Group Policy to the PC", "It counts against the domain's admin logon limit"], 1, "Credentials cached on compromised workstations can be stolen."),
       AQ("A PAM solution records every privileged session. Which goal does this MOST support?", ["Accountability and later review of actions", "Automatic rotation of the vaulted passwords", "Removal of standing admin group membership", "Stronger authentication for admin logons"], 0, "Recordings show exactly what was done."))],
    "80% passes.")]}

L3 = {"id": "m04-l3", "module": "m04", "n": 3, "obj": ["1.1"], "subs": ["Network: ZTNA / zero trust", "Network: SASE"],
 "title": "Zero trust, ZTNA and SASE", "minutes": 35,
 "sources": [OBJ, "NIST SP 800-207, Zero Trust Architecture", "CISA Zero Trust Maturity Model v2.0", "Gartner definition of SASE (2019), as summarized in vendor-neutral sources"],
 "slides": [
  S("intro", "Introduction", "Inside the network isn't safe any more", [
    P("In a traditional network, once a laptop connected to the VPN it could reach almost everything. When an attacker stole a contractor's VPN password, they could scan the whole internal network and find an unpatched file server."),
    P("Zero trust removes the idea of a trusted inside. Every request is checked: who is asking, from what device, for which resource, and whether it should be allowed right now."),
    C("must", "Zero trust means never granting access based on network location alone. Every access is authenticated, authorized and continuously evaluated.", "It directly limits lateral movement after a compromise.")],
    "Ask: in the contractor example, what would zero trust have changed?"),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Explain zero trust principles and the policy engine, administrator and enforcement point", "Compare ZTNA with traditional VPNs", "Describe what SASE combines", "Interpret zero trust decisions in logs")],
    "Objective 1.1 lists ZTNA/zero trust and SASE."),
  S("principles", "Conceptual explanation", "Zero trust architecture", [
    DIAG(SVG("Zero trust architecture", 640, 220, [
      ("subject", 10, 120, 150, 70, "User and device", "Requests access"),
      ("pep", 245, 120, 150, 70, "Enforcement point", "Allows or blocks", True),
      ("res", 480, 120, 150, 70, "Resource", "App or data"),
      ("pe", 170, 15, 140, 65, "Policy engine", "Makes the decision"),
      ("pa", 330, 15, 140, 65, "Policy admin", "Sets up the session"),
      ("signals", 490, 15, 140, 65, "Signals", "Identity, posture, risk")],
      "M160 155 L245 155 M395 155 L480 155 M240 80 L300 120 M400 80 L340 120 M490 47 L470 47"), {
      "subject": "The user and their device. Both are evaluated: who the user is, how strongly they authenticated, and whether the device is managed, patched and healthy.",
      "pep": "The policy enforcement point sits in front of the resource and only lets the session through if the policy decision allows it. In NIST SP 800-207 terms it's the gatekeeper.",
      "res": "Applications and data are not exposed to the network at large; they're reachable only through the enforcement point.",
      "pe": "The policy engine decides whether to grant access, using policy plus signals such as identity, device posture, threat intelligence and behaviour.",
      "pa": "The policy administrator acts on the decision: it creates or tears down the session and tells the enforcement point.",
      "signals": "Inputs such as identity provider risk, EDR device health, location, time and SIEM data. Decisions are re-evaluated as signals change."}),
    C("remember", "NIST SP 800-207 components: policy engine (decides), policy administrator (executes), policy enforcement point (enforces).", "These names appear in zero trust questions.")],
    "Tap each component."),
  S("ztna", "Technical explanation", "ZTNA vs VPN", [
    T(["", "Traditional VPN", "ZTNA"],
      ["What you reach", "A network segment, often broad", "Specific applications only"],
      ["Trust decision", "Mostly at connection time", "Per request, re-evaluated continuously"],
      ["Device posture", "Often not checked", "Checked as part of policy"],
      ["Exposure", "VPN concentrator exposed to the internet", "Apps hidden behind a broker; no inbound open ports in many designs"],
      ["Lateral movement", "Easy once connected", "Limited to permitted apps"]),
    C("compare", "Microsegmentation applies the same idea inside the data centre: workloads can only talk to the specific workloads they need.", "It's the internal counterpart to ZTNA.")],
    "Point out that VPN appliances have been a frequent target of exploited vulnerabilities."),
  S("sase", "Visual diagram", "SASE: networking plus security from the cloud", [
    T(["Component", "Role"],
      ["SD-WAN", "Connects sites and routes traffic efficiently"],
      ["Secure web gateway (SWG)", "Filters web traffic and blocks malicious sites"],
      ["CASB", "Visibility and control over cloud app use"],
      ["ZTNA", "Application-level remote access"],
      ["Firewall as a service (FWaaS)", "Cloud-delivered firewall"]),
    P("Secure access service edge (SASE) combines wide-area networking with these security services, delivered from the cloud close to users wherever they are. The security-only part is often called security service edge (SSE)."),
    C("exam", "SASE = network connectivity (SD-WAN) + security services (SWG, CASB, ZTNA, FWaaS) delivered as a cloud service.", "Expect a question asking which components make up SASE.")],
    "Ask why SASE suits a workforce that's mostly remote."),
  S("demo", "Instructor demonstration", "Watch: reading a zero trust denial", [
    DEMO(("Log line", "ZTNA: user m.ali, app payroll-web, decision DENY, reason device_noncompliant (EDR not reporting), risk medium."),
         ("Check the device", "The device's EDR agent stopped reporting 3 hours ago; the user says nothing changed."),
         ("Check further", "EDR console shows the agent service was stopped by a local admin account at 09:12, shortly after a suspicious download."),
         ("Decide", "Possible defense evasion. The policy worked: access was blocked. Escalate the device for investigation."),
         ("Lesson", "Zero trust denials are useful detections. A sudden posture failure can be the first sign of tampering.")),
    C("tip", "Don't just help users 'get back in' after a posture denial. Find out why the device failed the check.", "Posture failures can reveal disabled security tools.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: zero trust", [
    CHK("c1", "In NIST SP 800-207, which component decides whether to grant a request?",
        ["The policy enforcement point", "The policy engine", "The policy administrator", "The resource itself"], 1,
        ["The PEP enforces the decision but doesn't make it.", "Correct. The policy engine makes the decision.", "The policy administrator carries out the decision by setting up or ending the session.", "Resources are protected by the architecture, not deciding access."],
        "Which component 'thinks', which 'acts', and which 'guards'?",
        [("A contractor needs access to one web application. Which approach BEST follows zero trust?",
          ["A full-tunnel VPN to the internal network with a strong password", "ZTNA access to that single application with MFA and posture checks", "A shared contractor account with broad network access", "A firewall rule allowing the contractor's home IP to every server"], 1,
          ["A VPN gives network-level access far beyond the one app.", "Correct. Least-privilege, per-application access with continuous checks.", "Shared accounts remove accountability.", "IP-based access trusts location and exposes every server."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Zero trust myths", [
    C("mistake", "'Zero trust is a product.' It's an architecture and set of principles, built from identity, device, network and policy controls.", "Buying one tool doesn't make an environment zero trust."),
    C("mistake", "'Zero trust means trusting no one ever.' It means verifying explicitly, using least privilege and assuming breach, while still granting access.", "The goal is safe access, not no access."),
    C("mistake", "'SASE and ZTNA are the same.' ZTNA is one component inside SASE.", "Component vs framework questions are common.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Zero trust principles: verify explicitly, least privilege, assume breach", "PE, PA and PEP roles", "ZTNA vs VPN: per-application, continuous, posture-aware", "SASE components: SD-WAN, SWG, CASB, ZTNA, FWaaS"),
    C("exam", "If a scenario describes lateral movement after a VPN compromise, zero trust or microsegmentation is usually the BEST long-term answer.", "It addresses the root cause: broad network-level trust.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("No implicit trust from network location; verify every request", "PE decides, PA executes, PEP enforces", "ZTNA gives per-app access with posture checks; VPNs give network access", "SASE delivers networking and security services from the cloud")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which statement BEST describes zero trust?", ["Trust devices once they've joined the internal network", "Evaluate every access request regardless of location", "Require a VPN connection before any app can be used", "Authenticate users strongly once at the start of the day"], 1, "Location alone never grants trust."),
       AQ("Which is a key advantage of ZTNA over a traditional VPN?", ["It encrypts traffic more strongly than IPsec", "Access is limited to specific applications", "It doesn't need an identity provider at all", "It hides the user's IP address from the app"], 1, "ZTNA grants per-application access."),
       AQ("Which set of components is typically part of SASE?", ["SD-WAN, SWG, CASB, ZTNA, FWaaS", "SIEM, SOAR, EDR, UEBA, XDR", "IDS, NAC, RADIUS, TACACS+, VLANs", "HSM, KMS, PKI, CRL, OCSP"], 0, "SASE combines SD-WAN with cloud-delivered security services."),
       AQ("A ZTNA log shows access denied because the device's EDR agent stopped reporting. What should the analyst do?", ["Investigate why the EDR agent stopped", "Reinstall the agent and let the user in", "Exempt the device until the next patch", "Grant temporary VPN access to payroll"], 0, "A failed posture check may indicate tampering."),
       AQ("Which zero trust principle limits damage after an account is compromised?", ["Least privilege access", "Strong perimeter firewalls", "Single sign-on for all apps", "Encrypting all network traffic"], 0, "Least privilege limits what a compromised identity can reach."))],
    "80% passes.")]}

L4 = {"id": "m04-l4", "module": "m04", "n": 4, "obj": ["1.1"], "subs": ["Encryption techniques"],
 "title": "Encryption techniques for analysts", "minutes": 40,
 "sources": [OBJ, "NIST SP 800-175B Rev. 1, Guideline for Using Cryptographic Standards", "RFC 8446 (TLS 1.3); RFC 8996 (Deprecating TLS 1.0 and 1.1)", "NIST SP 800-57 Part 1 Rev. 5, Recommendation for Key Management"],
 "slides": [
  S("intro", "Introduction", "Encryption cuts both ways", [
    P("Encryption protects the organization's data at rest and in transit. It also hides attackers: most command-and-control traffic now runs over HTTPS, and ransomware is simply encryption used against you."),
    P("Analysts don't need to do cryptography by hand, but they must know what each technique protects, what it leaves visible, and what good and bad configurations look like."),
    C("must", "Encryption protects confidentiality; hashing proves integrity; digital signatures prove integrity and origin. They are not interchangeable.", "Picking the right property is central to many questions.")],
    "Ask: if traffic is encrypted, what can an analyst still see?"),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Compare symmetric encryption, asymmetric encryption and hashing", "Describe protection for data at rest, in transit and in use", "Recognize weak TLS and certificate problems", "Describe what metadata remains visible in encrypted traffic")],
    "Objective 1.1 lists encryption techniques."),
  S("types", "Conceptual explanation", "Three building blocks", [
    T(["Technique", "Examples", "Used for"],
      ["Symmetric encryption (one shared key)", "AES-256, ChaCha20", "Bulk data: disks, files, the data part of TLS sessions"],
      ["Asymmetric encryption (public/private key pair)", "RSA, elliptic curve (ECDHE, ECDSA)", "Key exchange, digital signatures, certificates"],
      ["Hashing (one-way)", "SHA-256, SHA-3", "Integrity checks, evidence hashing, password storage with salts and slow algorithms"],
      ["Digital signature", "RSA or ECDSA over a hash", "Proving who signed something and that it hasn't changed"]),
    C("compare", "Encryption is reversible with the key; hashing is one-way. MD5 and SHA-1 are broken for collision resistance and shouldn't be used for signatures or new integrity controls.", "Questions may offer MD5 or SHA-1 as a tempting 'integrity' answer.")],
    "Point out that password storage should use slow, salted algorithms such as bcrypt, scrypt, Argon2 or PBKDF2."),
  S("states", "Visual diagram", "Data states", [
    DIAG(SVG("Data states", 640, 170, [
      ("rest", 10, 40, 190, 90, "At rest", "BitLocker, LUKS, KMS"),
      ("transit", 225, 40, 190, 90, "In transit", "TLS 1.2/1.3, IPsec, SSH", True),
      ("use", 440, 40, 190, 90, "In use", "Memory, enclaves")],
      "M200 85 L225 85 M415 85 L440 85"), {
      "rest": "Stored data: disks, databases, backups, cloud storage. Full-disk encryption (BitLocker, LUKS) protects lost devices; cloud services use key management services (KMS). Encryption at rest doesn't protect data from a logged-on attacker who can read it normally.",
      "transit": "Data moving over networks. Use TLS 1.2 or 1.3; SSL and TLS 1.0/1.1 are deprecated (RFC 8996). IPsec and SSH protect other traffic.",
      "use": "Data being processed in memory is usually decrypted. Confidential computing uses hardware enclaves to protect it; memory dumps by attackers target this state."}),
    C("tip", "Disk encryption protects against theft of the device, not against malware running as the user.", "A common wrong assumption in breach scenarios.")],
    "Tap each state."),
  S("tls", "Technical explanation", "What analysts check in TLS", [
    T(["Finding", "Why it matters"],
      ["SSL 3.0, TLS 1.0 or 1.1 enabled", "Deprecated protocols with known weaknesses"],
      ["Weak ciphers (RC4, 3DES, export or NULL suites)", "Can be broken or provide no protection"],
      ["Expired or self-signed certificate on a public service", "Users learn to click through warnings; possible interception"],
      ["Certificate name (CN/SAN) doesn't match the host", "Misconfiguration or man-in-the-middle"],
      ["Certificate issued by an unexpected CA", "Interception proxy or rogue certificate"]),
    LOG("openssl s_client -connect portal.example.local:443 -tls1_1     # does it still accept TLS 1.1?",
        "nmap --script ssl-enum-ciphers -p 443 portal.example.local    # list protocols and ciphers"),
    C("cmd", "openssl s_client shows the certificate chain and negotiated protocol; nmap's ssl-enum-ciphers script grades supported protocols and ciphers.", "Both are quick ways to verify a TLS finding from a scanner.")],
    "Ask what 'Verify return code: 10 (certificate has expired)' would mean."),
  S("visible", "Technical explanation", "Hunting in encrypted traffic", [
    UL("Still visible without decryption: source and destination IPs, ports, timing, volume, DNS queries (unless encrypted DNS is used), and usually the server name (SNI) in the TLS handshake",
       "TLS client fingerprints (JA3, and the newer JA4) can identify specific malware families or tools",
       "Beaconing: regular connections at fixed intervals to the same destination, even over HTTPS",
       "TLS inspection (decryption at a proxy) gives content visibility but raises privacy, legal and performance issues; some categories, such as banking and health, are often exempted"),
    C("exam", "If a question asks how to detect malware using HTTPS without decrypting it, look for answers using metadata: beaconing patterns, JA3/JA4 fingerprints, SNI, certificate details and destination reputation.", "Decryption isn't the only way to analyze encrypted traffic.")],
    "Point out that TLS 1.3 encrypts the server certificate in the handshake, so certificate-based detection on the wire is harder."),
  S("demo", "Instructor demonstration", "Watch: suspicious HTTPS beacons", [
    DEMO(("Pattern", "Proxy logs show WS-221 connecting to cdn-assets-update[.]com over HTTPS every 60 seconds, plus or minus 2 seconds, for 9 hours."),
         ("Metadata", "The certificate is a free certificate issued 2 days ago; the domain was registered 3 days ago."),
         ("Fingerprint", "The JA3 hash matches a fingerprint published for a known C2 framework's default profile."),
         ("Decide", "Likely C2 beaconing. Isolate WS-221, block the domain and hunt for the same JA3 and domain on other hosts."),
         ("Note", "Nothing was decrypted: timing, domain age, certificate and fingerprint were enough.")),
    C("tip", "Regular timing with small jitter is the signature of automated beacons; human browsing is irregular.", "Timing analysis works on any encrypted protocol.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: pick the property", [
    CHK("c1", "An analyst must prove a disk image hasn't changed since it was collected. Which technique fits BEST?",
        ["Encrypt the image with AES-256", "Calculate and record a SHA-256 hash", "Compress the image to save space", "Store it on a TLS-protected share"], 1,
        ["Encryption protects confidentiality, not proof of no change.", "Correct. Matching hashes later prove integrity.", "Compression doesn't prove anything about changes.", "TLS protects the transfer, not later integrity."],
        "Which technique detects any change?",
        [("A scanner reports that a public web server still accepts TLS 1.0. What is the BEST remediation?",
          ["Disable TLS 1.0 and 1.1; allow only TLS 1.2 and 1.3", "Replace the certificate with a 4096-bit RSA key", "Prefer AES-256 cipher suites in the TLS 1.0 config", "Enable HSTS so browsers always use HTTPS"], 0,
          ["Correct. TLS 1.0 and 1.1 are deprecated; the fix is to disable them.", "Key length doesn't fix a deprecated protocol version.", "Stronger ciphers don't fix weaknesses in the TLS 1.0 protocol itself.", "HSTS forces HTTPS but doesn't stop old TLS versions being negotiated."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Encryption myths", [
    C("mistake", "'Encrypted means safe.' Malware uses HTTPS too, and data is decrypted in use.", "Encryption protects data, not intentions."),
    C("mistake", "'Hashing is encryption.' Hashes can't be reversed with a key; they prove integrity.", "Mixing them up leads to wrong control choices."),
    C("mistake", "'Full-disk encryption stops ransomware.' Ransomware runs on the unlocked system and encrypts files on top.", "At-rest encryption protects against device theft.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Symmetric vs asymmetric vs hashing vs signatures", "Data at rest, in transit and in use", "Deprecated TLS versions and weak ciphers", "Analyzing encrypted traffic with metadata: SNI, JA3/JA4, beaconing"),
    C("exam", "For evidence integrity, choose hashing (SHA-256). For confidentiality, choose encryption. For proving who sent something, choose a digital signature.", "Matching the technique to the security property is a reliable method.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("AES for bulk data; RSA and ECC for key exchange and signatures; SHA-256 for integrity", "Protect data at rest, in transit and in use, knowing what each protects against", "Disable SSL and TLS 1.0/1.1; fix certificate problems", "Encrypted traffic still reveals metadata useful for detection")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which algorithm is symmetric?", ["RSA", "AES", "ECDSA", "SHA-256"], 1, "AES uses one shared key; RSA and ECDSA are asymmetric; SHA-256 is a hash."),
       AQ("What does a digital signature provide?", ["Confidentiality of the message", "Integrity and proof of origin", "Compression of the data", "Anonymity for the sender"], 1, "Signatures prove who signed and that nothing changed."),
       AQ("Which TLS versions should a public server allow today?", ["SSL 3.0 and TLS 1.0", "TLS 1.0 and 1.1", "TLS 1.2 and 1.3", "Any version the client asks for"], 2, "TLS 1.0 and 1.1 are deprecated by RFC 8996."),
       AQ("Without decrypting HTTPS, which data BEST helps identify a malware family?", ["The TLS client fingerprint (JA3 or JA4)", "The negotiated TLS version alone", "The destination port number used", "The size of the HTTPS server's key"], 0, "Fingerprints describe the client's handshake."),
       AQ("A laptop with full-disk encryption is stolen while powered off. What does the encryption protect against?", ["Malware that runs once the user logs on", "The thief reading the data on the disk", "Interception of the laptop's Wi-Fi traffic", "Someone using the user's cached VPN session"], 1, "At-rest encryption protects data on a powered-off, stolen device."))],
    "80% passes.")]}

L5 = {"id": "m04-l5", "module": "m04", "n": 5, "obj": ["1.1"], "subs": ["Data protection concepts", "Device management: mobile", "Device management: endpoint"],
 "title": "Data protection and DLP", "minutes": 40,
 "sources": [OBJ, "NIST SP 800-124 Rev. 2, Guidelines for Managing the Security of Mobile Devices in the Enterprise", "NIST SP 800-122, Guide to Protecting the Confidentiality of PII", "PCI DSS v4.0, Requirement 3 (protect stored account data)"],
 "slides": [
  S("intro", "Introduction", "Data walks out the door", [
    P("A departing sales manager uploads the customer list to a personal cloud drive the week before leaving. Another employee pastes a spreadsheet of patient records into a public AI chatbot to summarize it. Neither used malware."),
    P("Data protection decides which data matters, where it may go and how it's protected. Data loss prevention (DLP) and device management tools enforce those decisions on endpoints, networks, cloud apps and phones."),
    C("must", "You can't protect data you haven't classified. Classification drives which DLP, encryption and access rules apply.", "Most DLP programs fail because nobody defined what sensitive data looks like.")],
    "Ask: which of the two incidents would be harder to detect?"),
  S("objectives", "Learning objectives", "By the end of this lesson you can", [
    UL("Explain data classification and the protections it drives", "Compare tokenization, masking and encryption", "Describe endpoint, network and cloud DLP and their actions", "Describe what MDM and UEM provide for mobile and endpoint security")],
    "Objective 1.1 lists data protection and device management."),
  S("class", "Conceptual explanation", "Classification and data handling", [
    T(["Label (example scheme)", "Example data", "Typical handling"],
      ["Public", "Press releases", "No restrictions"],
      ["Internal", "Policies, org charts", "Employees only"],
      ["Confidential", "Contracts, customer lists", "Need to know; encrypt in transit; DLP monitoring"],
      ["Restricted", "Card numbers, health records, credentials", "Strict access, encryption at rest and in transit, DLP blocking, logging"]),
    C("tip", "Data minimization, collecting and keeping only what's needed, is the cheapest protection: data you don't hold can't leak.", "Retention and minimization reduce breach impact and regulatory exposure.")],
    "Point out that label names differ between organizations; the idea is consistent."),
  S("tech", "Technical explanation", "Protecting the data itself", [
    T(["Technique", "How it works", "Reversible?", "Typical use"],
      ["Encryption", "Transforms data with a key", "Yes, with the key", "Storage, transfer"],
      ["Tokenization", "Replaces data with a random token; the real value is kept in a secure vault", "Only through the token vault", "Payment card numbers"],
      ["Masking", "Hides part of the value, e.g. ****-****-****-4821", "No (for the masked view)", "Displays, support screens, test data"],
      ["Anonymization / pseudonymization", "Removes or replaces identifiers", "Anonymized: no; pseudonymized: with the mapping", "Analytics, research"]),
    C("compare", "Tokenization vs encryption: a token has no mathematical relationship to the original value, so stealing tokens without the vault reveals nothing; encrypted data can be decrypted by anyone with the key.", "Tokenization reduces the scope of systems that hold real card data.")],
    "Ask which technique a help desk screen showing card digits uses. (Masking.)"),
  S("dlp", "Visual diagram", "Where DLP works", [
    DIAG(SVG("DLP coverage", 640, 190, [
      ("endpoint", 10, 50, 190, 90, "Endpoint DLP", "USB, print, clipboard"),
      ("network", 225, 50, 190, 90, "Network DLP", "Email, web uploads", True),
      ("cloud", 440, 50, 190, 90, "Cloud DLP / CASB", "SaaS, storage, sharing")]), {
      "endpoint": "An agent on the device sees copying to USB drives, printing, screenshots, clipboard and uploads, including when the device is off the corporate network.",
      "network": "Inspects outbound email and web traffic at gateways or proxies. Can't see inside encrypted traffic without TLS inspection.",
      "cloud": "Cloud access security brokers and SaaS-native DLP scan data stored and shared in cloud apps, such as files shared publicly from a cloud drive."}),
    T(["DLP action", "When to use it"], ["Monitor / alert", "Learning phase; low-risk data"], ["Warn and let the user justify", "Reduces mistakes while allowing business needs"], ["Block", "Restricted data to unapproved destinations"], ["Encrypt or quarantine", "Allow the transfer but protect or hold it for review"]),
    C("mistake", "Turning on blocking rules everywhere on day one floods the help desk with false positives and leads to rules being disabled.", "Start with monitoring, tune, then enforce.")],
    "Tap each DLP location."),
  S("mdm", "Technical explanation", "MDM and UEM", [
    T(["Capability", "Purpose"],
      ["Enrollment and inventory", "Know which devices access company data"],
      ["Compliance policies", "Require passcode, encryption, OS version; detect jailbreak or root"],
      ["Work profile / containerization", "Separate company apps and data from personal on BYOD devices"],
      ["Remote lock and wipe", "Selective wipe of company data, or full wipe for company-owned devices"],
      ["App management", "Push approved apps; block or restrict risky ones"],
      ["Conditional access integration", "Non-compliant devices can't reach email or files"]),
    P("Unified endpoint management (UEM) extends the same management to laptops and desktops: configuration baselines, patching, software deployment and security agents such as EDR."),
    C("exam", "For a lost BYOD phone, the BEST answer is usually a selective (enterprise) wipe of the work profile, not a full wipe of the user's personal device.", "It protects company data while respecting personal data.")],
    "Ask what a jailbroken device means for app security. (OS protections bypassed.)"),
  S("demo", "Instructor demonstration", "Watch: a DLP alert", [
    DEMO(("Alert", "Cloud DLP: user j.wu uploaded 'Q4_customers_full.xlsx' (Confidential, 18,400 records with emails and phone numbers) to a personal file-sharing site."),
         ("Context", "HR records show j.wu resigned two days ago and leaves on Friday."),
         ("Check", "Endpoint DLP shows two USB copy attempts that were blocked yesterday."),
         ("Decide", "Likely insider data theft. Involve HR and legal per policy, preserve logs, and revoke the user's access to sensitive repositories."),
         ("Improve", "Block uploads of Confidential data to unapproved cloud storage, and add departing employees to a higher-scrutiny monitoring group.")),
    C("real", "Insider cases usually involve HR and legal from the start. Follow the organization's insider threat procedure rather than confronting the user.", "Mishandled insider cases can create legal problems.")],
    "Step through."),
  S("check1", "Knowledge checkpoint", "Checkpoint: data protection", [
    CHK("c1", "An online store wants to keep card numbers out of most of its systems while still processing refunds. Which technique fits BEST?",
        ["Mask the numbers on every application screen", "Tokenize the numbers; keep real values in a vault", "Hash the card numbers with SHA-256 before storing", "Encrypt the database with one shared AES key"], 1,
        ["Masking hides digits on screen but the full number is still stored.", "Correct. Tokens stand in for card numbers, and only the vault holds real values.", "Card numbers have so few possibilities that unsalted hashes can be brute-forced, and refunds need the real value.", "Every system with the key still holds real card data, so the scope isn't reduced."],
        "Which technique replaces the value everywhere except one secure place?",
        [("A user's personally owned phone with a work profile is lost. What is the BEST MDM action?",
          ["Selectively wipe the work profile and its company data", "Do a full factory wipe of the entire device right away", "Wait 30 days in case the phone is returned", "Disable the user's account for the rest of the year"], 0,
          ["Correct. Selective wipe removes company data and respects personal data.", "A full wipe of a personal device may break policy and isn't needed to protect company data.", "Waiting leaves company data exposed.", "Disabling the account is excessive; revoke the device's access instead."])])],
    "Try both."),
  S("misconceptions", "Common misconceptions", "Data protection myths", [
    C("mistake", "'DLP stops all data theft.' Screenshots on personal phones, encrypted archives and slow exfiltration can evade it.", "DLP reduces risk; it doesn't eliminate it."),
    C("mistake", "'Masked data is protected everywhere.' Masking often applies only to the display; the database may hold the full value.", "Check where real data is stored."),
    C("mistake", "'MDM means the company controls the whole phone.' On BYOD, work profiles limit management to company data.", "Privacy and policy shape what's allowed.")],
    "Quick review."),
  S("exam", "Important examination concepts", "What to expect", [
    UL("Classification drives handling and DLP rules", "Encryption vs tokenization vs masking", "Endpoint, network and cloud DLP, and their actions", "MDM/UEM: compliance, containerization, selective wipe, conditional access"),
    C("exam", "Questions about pasting sensitive data into public AI tools combine data protection (classification, DLP) with AI usage policy; Module 8 covers the AI side.", "Cross-topic scenarios are common in CS0-004.")],
    "Keep it short."),
  S("summary", "Lesson summary", "Summary", [
    UL("Classify data first; minimize what you keep", "Tokenization reduces where real values live; masking hides them on screen", "DLP on endpoints, networks and cloud; monitor, tune, then block", "MDM/UEM enforce device compliance and allow selective wipe")],
    "Download the summary."),
  S("assess", "Knowledge assessment", "Lesson assessment", [
    AS(AQ("Which technique replaces sensitive data with a value that has no mathematical link to the original?", ["Encryption", "Tokenization", "Hashing", "Compression"], 1, "Tokens map to real values only through a vault."),
       AQ("Which DLP location BEST detects copying files to a USB drive?", ["Network DLP at the email gateway", "Endpoint DLP agent", "Cloud DLP in the SaaS app", "The web proxy"], 1, "Only an endpoint agent sees local device activity."),
       AQ("What should a new DLP program usually do first?", ["Block all attachments larger than 10 MB", "Classify data and run rules in monitor mode", "Turn on blocking rules for every channel", "Buy a separate DLP tool for each channel"], 1, "Monitoring first allows tuning before enforcement."),
       AQ("Which MDM feature separates company apps and data from personal data on BYOD phones?", ["Full-device encryption", "Work profile (containerization)", "Jailbreak and root detection", "Managed app store allow-listing"], 1, "Containerization keeps work data separate."),
       AQ("A support screen shows only the last four digits of card numbers. What is this?", ["Masking", "Tokenization", "Encryption", "Hashing"], 0, "Masking hides part of the value in the display."))],
    "80% passes.")]}

LESSONS = [L1, L2, L3, L4, L5]
