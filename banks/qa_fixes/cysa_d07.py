# Distractor review d07 - CySA+ practice exam 20 (gauntlet). Weak options replaced with same-trap-type mistakes;
# trap tags re-stated unchanged. Keys unchanged.
F = {
 '#ueeoa64q': {'trap': 'TT-T', 'o': [
  'Report it to the vendor as a likely false positive for your environment',
  "Monitor the domain but don't block it, since there's no evidence of exposure",
  "Block and detect it proactively; no lookups isn't proof of safety",
  'Add it to a watchlist and wait for a first lookup before acting'],
  'why': "Two independent sources agree, one of them high-confidence and both sector-relevant, so block the domain and add detection now. 90 days without lookups shows you haven't been hit yet, not that you're safe. Calling it a false positive, monitoring only, or waiting for the first lookup all treat the absence of hits as reassurance, and the first lookup could be the intrusion itself."},
 '#1sqi81a58': {'trap': 'xx-x', 'o': [
  'Sessions break; remove HttpOnly so the browser can read the cookie',
  'Cross-site scripting; add a Content-Security-Policy header',
  'Sessions break; set Secure with SameSite=None, or use Lax',
  'Session fixation; regenerate the session ID at login'],
  'why': "Current browsers reject a cookie with SameSite=None unless it also has the Secure attribute, so the session cookie is dropped and users are logged out. Add Secure, or use SameSite=Lax if the session isn't needed cross-site. Removing HttpOnly doesn't fix the rejection and lets scripts read the session. Nothing shows XSS or session fixation; the symptom is the cookie being discarded."},
 '#twe5wa2i': {'trap': 'xx-x', 'o': [
  'Token leakage; mask the Authorization header in the API logs',
  'Privilege escalation; remove the role claim from issued tokens',
  "Forged tokens; reject 'none' and pin the algorithm",
  'Replay; add a refresh token and shorten the expiry time'],
  'why': "An unsigned token (alg: none) was accepted and granted admin, so anyone can mint tokens with any claims. Reject 'none' and accept only the expected signing algorithm, with signatures verified. Masking logs addresses leakage, not forgery. Removing the role claim still leaves unsigned tokens accepted for any user ID. Shorter expiry and refresh tokens limit replay, but forged tokens can simply be minted fresh."},
 '#1wmipgj2a': {'trap': 'GGG-', 'o': [
  'Review only the technical timeline and skip the action items',
  'Have only management attend so staff feel less pressure',
  'Identify the analyst who missed the alert so they can be retrained',
  'A blameless review focusing on system and process factors, with specific actions'],
  'why': "A blameless review gets honest accounts from the people involved and turns them into specific, owned actions on process and systems. Reviewing the timeline without actions produces no improvement. A management-only review loses the people who know what actually happened. Singling out one analyst brings blame back and hides the systemic causes, such as noisy rules and staffing."},
 '#ux3by32t': {'trap': 'xxx-', 'o': [
  'The Kill Chain only covers network-based attacks, not endpoint activity',
  'Insiders rarely exfiltrate data, so the later stages never apply',
  'The model requires an external C2 channel at every stage',
  'Delivery and exploitation may never happen, so the model misses most of it'],
  'why': "An insider already has legitimate access, so the early intrusion stages (reconnaissance through exploitation) may never happen, and the linear model has little to describe. Behaviour-based models such as ATT&CK fit better. The Kill Chain does include endpoint stages such as installation. Insiders often exfiltrate data. C2 is one stage, not a requirement at every stage."},
 '#s2okni38': {'trap': 'T-xx', 'o': [
  'None, since backups are scanned by antivirus when restored',
  "The restored system may still contain the attacker's persistence",
  'The restore will overwrite recent logs needed for the investigation',
  'Antivirus signatures on the restored system will be out of date'],
  'why': "The backup was taken on March 10, a week after the compromise began on March 3, so it may include the attacker's tools and persistence. Restore from before March 3, or verify the backup is clean. Antivirus scanning on restore misses custom implants and configuration-based persistence. Log overwrite matters, but it's an evidence-handling detail, not the main risk. Outdated signatures are updated after restore anyway."},
 '#17v0st54g': {'trap': 'W-xW', 'o': [
  "Blocking the phishing sender's domain at the mail gateway",
  'Revoking refresh tokens and OAuth app consents granted to the attacker',
  'Deleting the inbox rules the attacker created',
  "Running a full antivirus scan on the user's laptop"],
  'why': "After the password reset, the attacker still read mail through an existing session and through the OAuth app consented before the reset. Both survive a password change unless tokens and consents are revoked. Blocking the sender prevents new phishing, not existing access. Deleting inbox rules removes one artifact, but not the access. The laptop isn't the access path, because the mailbox is reached from the attacker's IP and the cloud app."},
 '#g2jezb49': {'trap': '-xxx', 'o': [
  "It wasn't specific, owned, dated or verified",
  "It focused on patching instead of the VPN's lack of MFA",
  'It was too ambitious to complete in one quarter',
  'The review happened too soon after the incident'],
  'why': "'Improve patching', with no owner, date or verification, couldn't be tracked to completion, and the same unpatched VPN caused the second incident. MFA would add defense in depth, but both root causes are recorded as unpatched VPN, so the patching action was the right target and simply wasn't done. Nothing shows the scope was too large. Reviews are meant to happen soon after incidents."},
 '#dpdhkg4b': {'trap': 'x-Ex', 'o': [
  'Remove reimaging from the playbook and clean hosts in place',
  'Capture memory and a triage package before reimaging',
  'Reimage hosts faster so attackers cannot move laterally',
  'Reimage hosts only after the incident is formally closed'],
  'why': "Reimaging was right for recovery, but it destroyed the evidence needed to scope the attacker's other access, which cost 9 days. Capture memory and a triage package first, then reimage. Cleaning in place leaves possibly hidden persistence. Faster reimaging destroys evidence sooner. Waiting until the incident closes leaves infected hosts in service."},
}
