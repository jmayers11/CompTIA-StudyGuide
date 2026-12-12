# Distractor review d06 - CySA+ practice exam 19 (gauntlet). Most distractors here are deliberate, trap-tagged
# misconceptions and stay. Only options a candidate could dismiss without the evidence were replaced, with a
# mistake of the same trap type, so the per-option trap tags (re-stated below) remain accurate. Keys unchanged.
F = {
 '#1tw34qt2t': {'trap': 'xx-x', 'o': [
  "It exposes the PHP source code of the site's pages",
  "It reveals the server's internal IP address to clients",
  'It reveals the exact end-of-life runtime to target',
  'It enables cross-site scripting through header injection'],
  'why': "X-Powered-By: PHP/7.2.24 tells an attacker the exact runtime, which is end-of-life since 2020, so they can pick known exploits for it. Removing the header helps, but the bigger fix is upgrading PHP. The header doesn't expose page source; that would need a misconfiguration or file disclosure flaw. Internal IP leaks come from other headers, such as Via or X-Forwarded-For. A static version header gives no injection point for XSS."},
 '#1uvw7c738': {'trap': 'xx-x', 'o': [
  'It proves each mapped detection fires in production',
  'It assigns a severity score to each technique the attackers use',
  'It shows which behaviors are detected or missed',
  'It ranks techniques by how often attackers use them'],
  'why': "Mapping detections to techniques shows which adversary behaviours you'd see and which you'd miss, which drives detection engineering and purple-team test planning. A mapping alone doesn't prove a detection works; that's what the purple-team test checks. ATT&CK doesn't score severity. It catalogues techniques without ranking how common they are."},
 '#1caoq3b4o': {'trap': 'EWW--', 'o': [
  'Terminate the web server instance right away to cut access',
  'Reimage the web server and redeploy it from a clean build',
  'Rotate the password of the cloud root account',
  'Remove the attacker-created IAM user and its keys',
  "Rotate or restrict the web server role's credentials and review its actions in CloudTrail"],
  'why': "The attacker used the web server's role to create an administrator IAM user with access keys, which is persistence that doesn't depend on the web server. Remove that user and its keys, and rein in the abused role and review everything it did. Terminating the instance destroys host evidence and leaves the IAM backdoor in place. Reimaging cleans the host but not the cloud persistence. The root account wasn't used, so rotating its password doesn't address this path."},
 '#1kd6sz82p': {'trap': 'EEE-', 'o': [
  'Use the image and note the mismatch in the case file',
  'Hash the source again, assuming the first hash was wrong',
  'Delete the image and analyze the original drive directly',
  'Re-image with a write blocker and document the mismatch'],
  'why': "The image doesn't match the source, and there's no record of a write blocker, so the copy can't be shown to be faithful. Document the mismatch and re-acquire with a write blocker. Using a known-mismatched image, even with a note, undermines everything derived from it. Assuming the first hash was wrong, with no evidence, cherry-picks the convenient result. Analysing the original directly risks changing the only reliable copy of the evidence."},
 '#g5tre32o': {'trap': 'xx-x', 'o': [
  'Reopened findings are counted twice in the average',
  'It should be replaced with the count of open findings',
  'Fast low-severity fixes hide slow critical ones',
  'Nine days already breaches most low-severity SLAs'],
  'why': "2,100 low findings fixed in about 4 days pull the overall mean down to 9 days, while 38 criticals take 46. The headline hides the slow criticals. Report the metric by severity. Nothing in the data suggests reopened findings are double-counted. An open-findings count drops timing entirely. Whether 9 days breaches a low-severity SLA is beside the point when criticals are the problem."},
 '#1udvgl32z': {'trap': 'xxx-', 'o': [
  'It should list the exact KB number for each server',
  'It should give a CVSS score for each server',
  'A single due date is acceptable once the change board approves it',
  'It lacks prioritization, owners per system and staged deadlines'],
  'why': "400 servers of mixed criticality across 6 owner teams share one action and one date. Nothing says what to do first or who owns what. A plan needs risk-based order, a named owner per system group and staged deadlines. KB numbers and CVSS scores add detail but don't fix ownership or order. Change board approval doesn't turn one blanket date into a workable plan."},
 '#1wigx344q': {'trap': 'WW-W', 'o': [
  'Base64-encode the key inside the playbook so it is unreadable',
  "Replace the key with an admin user's password that has MFA enabled",
  'A least-privilege service identity with a vaulted, rotated key',
  'Rotate the key once a year and restrict who can edit the playbook'],
  'why': "The integration credential is over-privileged (admin) and stored in plain text. Use a dedicated service identity with only the rights the integration needs, with its key kept in a vault and rotated. Base64 is encoding, not protection, and anyone can decode it. A human admin's password with MFA can't be used by an unattended integration, and it ties automation to a person. Yearly rotation and edit restrictions reduce exposure, but the key stays in plain text with admin rights."},
}
