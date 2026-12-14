"""Authoring source for Operation Black Feather v2 (rewritten decisions with rising difficulty).
Writes data/campaign.json missions and evidence/*.csv. Run: python campaigns/black-feather/data/build_content.py
Difficulty curve: missions 1-2 (Foundation) 2-3 decisions, 5-6 evidence lines; 3-4 (Intermediate) 3 decisions,
3 key evidence lines; 5-7 (Advanced) 4 decisions incl. select-all; 8 (Capstone) 5 decisions, 4 key evidence lines.
All content is fictional and synthetic (documentation IP ranges, .example domains)."""
import json, csv, os
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def S(text, ok=False): return (text, ok)
M = []
def mission(mid, title, diff, art, prereq, brief, ev, req, qs, deliverable, hint):
    M.append(dict(mid=mid, title=title, diff=diff, art=art, prereq=prereq, brief=brief, ev=ev, req=req, qs=qs, deliverable=deliverable, hint=hint))

mission('BF-01', 'The Bait', 'Foundation', 'images/soc.webp', None,
 '08:20 UTC. A finance employee pressed Report Phish on an unexpected invoice email that the mail gateway delivered. Decide whether this needs escalation and what to do first.',
 [('E01', '08:11', 'mail gateway', 'sender=invoice@billing-rivershore.example reply_to=payments@vendor-check.example spf=pass dkim=none attachment=invoice.html verdict=delivered'),
  ('E02', '08:13', 'mail gateway', 'subject="Overdue invoice 4471" recipients=4 department=finance first_seen=08:11'),
  ('E03', '08:15', 'user report', 'employee=finance-07 opened_attachment=yes entered_password=unsure reported_via=phish_button'),
  ('E04', '08:16', 'proxy', 'user=finance-07 url=https://billing-rivershore.example/login category=uncategorized action=allowed'),
  ('E05', '08:17', 'mail gateway', 'sender=ap@approved-vendor.example spf=pass dkim=pass attachment=invoice.pdf verdict=delivered')],
 ['E01', 'E04'],
 [('Which pair of evidence lines most justifies escalating this report?', 'single', 50, [
    S('E01 with E04: a reply-to on another domain, then a visit to an uncategorized login page', True),
    S('E01 with E05: two separate invoice emails reached the finance team within six minutes of each other'),
    S('E02 with E05: four finance recipients plus a signed PDF invoice from a known vendor'),
    S('E03 alone: the employee opened the attachment and is unsure about the password')],
   'E01 shows a look-alike sender with replies going elsewhere, and E04 shows finance-07 reached a login page on that look-alike domain. Together they point to credential phishing. E03 matters but is uncertain on its own; E05 is a normal, authenticated vendor email.'),
  ('What is the best first response?', 'single', 50, [
    S('Preserve the message and headers, then identify the other three recipients and check their sign-ins', True),
    S('Purge the message from all four mailboxes right away, then close the ticket as contained and monitored'),
    S('Block approved-vendor.example at the gateway, since it also sent an invoice this morning'),
    S('Ask finance-07 to forward the email as an attachment and wait to see if others report it')],
   'Preserving evidence and scoping who else received it comes first. Purging before preserving loses evidence and closing ignores the visit in E04; the approved vendor did nothing wrong; waiting lets a possible credential theft run.')],
 'Record a finding: what happened, the evidence IDs, your confidence and the next action.',
 'Compare the sender, reply-to and the domain the user visited. Look for the line that shows what the user actually did after opening the email.')

mission('BF-02', 'Unusual Access', 'Foundation', 'images/soc.webp', 'BF-01',
 '08:30 UTC. The identity team escalates sign-in alerts for finance-07, the same employee who visited the fake login page.',
 [('E06', '08:24', 'identity', 'user=finance-07 src=192.0.2.44 geo=unfamiliar result=fail reason=mfa_denied'),
  ('E07', '08:25', 'identity', 'user=finance-07 src=192.0.2.44 mfa_push_sent=6 window=60s'),
  ('E08', '08:26', 'identity', 'user=finance-07 src=192.0.2.44 result=success mfa=approved device=unregistered'),
  ('E09', '08:27', 'identity', 'user=finance-07 src=198.51.100.20 result=success device=FIN-07 managed=yes'),
  ('E10', '08:28', 'identity', 'user=finance-08 src=198.51.100.12 result=success device=managed'),
  ('E11', '08:29', 'mail', 'user=finance-07 new_inbox_rule=move_to_RSS_Feeds match=invoice,payment session_src=192.0.2.44')],
 ['E07', 'E08'],
 [('What best explains how the 08:26 sign-in succeeded?', 'single', 35, [
    S('The phished password was used, then repeated MFA pushes went out until one was approved', True),
    S('A stolen session cookie was replayed, so no MFA prompt was ever sent for that sign-in'),
    S('finance-07 signed in from home on a personal phone, which explains the unknown device'),
    S('A conditional access gap skipped MFA for that address, so only the stolen password was needed')],
   'E06 and E07 show a denied attempt and six pushes in a minute, then E08 succeeds with an approved push: MFA fatigue after password theft. A replayed cookie would not trigger pushes, and the managed sign-in in E09 comes from a different address.'),
  ('Which findings show the attacker is already acting inside the mailbox? Select all that apply.', 'multi', 35, [
    S('An inbox rule now moves invoice and payment mail into a folder the user rarely checks', True),
    S('The rule was created from the same address as the approved unregistered-device session', True),
    S('finance-08 signed in successfully from a managed device a few minutes earlier'),
    S('finance-07 also signed in from the managed workstation FIN-07 at 08:27')],
   'E11 shows a hiding rule created from 192.0.2.44, the attacker session. finance-08 and the managed FIN-07 sign-in are normal activity.'),
  ('What should identity containment include right now?', 'single', 30, [
    S('Revoke all finance-07 sessions, reset the password, remove the rule and review MFA methods', True),
    S('Reset the password only, since MFA is enabled and the existing sessions expire tonight'),
    S('Block 192.0.2.44 at the perimeter firewall and leave the account active so the team can watch'),
    S('Disable every finance account until each user has re-enrolled in MFA this afternoon')],
   'The attacker holds a live session and a mailbox rule. Revoke sessions, reset the credential, remove the rule and check that no new MFA method was added. Blocking one IP is easy to bypass; disabling all of finance is out of proportion.')],
 'Record a finding: how access was gained, what the attacker did, evidence IDs, confidence and next action.',
 'Read the identity lines in time order. Count the MFA pushes, then check which address created the mailbox rule.')

mission('BF-03', 'Compromised Endpoint', 'Intermediate', 'images/infrastructure.webp', 'BF-02',
 "08:40 UTC. EDR on finance-07's workstation FIN-07 raises a chain of alerts that started right after the attachment was opened.",
 [('E12', '08:31', 'edr', 'host=FIN-07 parent=msedge.exe child=wscript.exe cmd=invoice.html.js user=finance-07'),
  ('E13', '08:32', 'edr', 'host=FIN-07 process=wscript.exe action=file_write path=%APPDATA%\\update\\svc.js'),
  ('E14', '08:33', 'edr', 'host=FIN-07 process=wscript.exe dest=203.0.113.77:443 interval=60s bytes_each=~400'),
  ('E15', '08:34', 'edr', 'host=FIN-07 action=scheduled_task_created name=EdgeUpdateCheck runs=%APPDATA%\\update\\svc.js'),
  ('E16', '08:34', 'edr', 'host=FIN-08 process=approved_updater.exe signed=yes verdict=allow'),
  ('E17', '08:35', 'antivirus', 'host=FIN-07 scan=quick result=clean')],
 ['E12', 'E14', 'E15'],
 [('What does the FIN-07 activity chain show?', 'single', 35, [
    S('A browser-launched script dropped a payload, added persistence and started beaconing', True),
    S('A browser update ran a helper script, and the new task keeps the browser up to date'),
    S('The attachment only rendered in the browser, and the clean scan confirms nothing ran'),
    S('Normal scripting; the one-minute traffic is a telemetry agent checking in with a server')],
   'msedge.exe spawning wscript.exe with a .js file (E12), a dropped script (E13), a scheduled task that runs it (E15) and small regular connections to 203.0.113.77 (E14) form an infection, persistence and beacon chain.'),
  ('Why should the clean antivirus scan in E17 not close the case?', 'single', 30, [
    S('A quick scan checks known files and can miss a script payload and its scheduled task', True),
    S('The scan ran on FIN-08 rather than FIN-07, so its result does not apply to this host'),
    S('A clean result means the payload deleted itself, which by itself confirms compromise'),
    S('Antivirus results only count once the user has signed out and signed back in again')],
   'Quick, signature-based scans often miss script loaders and living-off-the-land persistence. The EDR behaviour chain is stronger evidence than a clean quick scan.'),
  ('Which containment step fits best?', 'single', 35, [
    S('Isolate FIN-07 through EDR, collect the task, script and memory, then hunt for 203.0.113.77', True),
    S('Reimage FIN-07 right away to stop the beacon, then review the EDR timeline once it is rebuilt'),
    S('Delete the scheduled task and svc.js, run a full scan and hand FIN-07 back to the user'),
    S('Block 203.0.113.77 at the proxy and keep FIN-07 online to watch what the attacker does')],
   'Isolation stops the beacon while keeping evidence. Reimaging first destroys evidence, deleting files by hand may miss other changes, and leaving the host online risks further harm.')],
 'Record a finding: what ran on FIN-07, how it persists, where it talks to, evidence IDs and confidence.',
 'Follow the parent and child processes, then link the file written, the task created and the outbound connection on the same host.')

mission('BF-04', 'Moving Laterally', 'Intermediate', 'images/infrastructure.webp', 'BF-03',
 '09:00 UTC. Authentication logs show FIN-07 reaching other systems, including with an account that is not finance-07.',
 [('E18', '08:40', 'auth', 'src=FIN-07 dst=FILE-02 account=finance-07 logon=network result=success'),
  ('E19', '08:42', 'file audit', 'host=FILE-02 account=finance-07 share=Finance\\Restricted access=read result=denied'),
  ('E20', '08:44', 'auth', 'src=FIN-07 dst=FILE-02 account=svc-backup logon=network result=success'),
  ('E21', '08:45', 'file audit', 'host=FILE-02 account=svc-backup share=Finance\\Restricted files_read=312'),
  ('E22', '08:46', 'auth', 'src=FIN-07 dst=DC-01 account=svc-backup logon=network result=fail'),
  ('E23', '08:47', 'change record', 'host=FILE-03 account=svc-backup job=nightly_backup approved=yes'),
  ('E24', '08:50', 'edr', 'host=FIN-07 process=procdump.exe target=lsass.exe verdict=blocked')],
 ['E20', 'E21', 'E22'],
 [('Why is the svc-backup logon from FIN-07 at 08:44 significant?', 'single', 35, [
    S('A service account is authenticating from a user workstation it never normally runs on', True),
    S('Backups usually start around this time, as the approved FILE-03 job in E23 shows'),
    S('It proves the lsass dump in E24 worked and the service password was taken there'),
    S('svc-backup is expected on FILE-02, so only the failed DC-01 attempt really deserves a review')],
   'svc-backup normally runs from backup infrastructure, not from a finance PC. Its use from FIN-07 right after finance-07 was denied (E19) suggests stolen credentials. E24 was blocked, so the credential came from somewhere else, which is an open question.'),
  ('Which systems are now in scope? Select all that apply.', 'multi', 35, [
    S('FILE-02, where svc-backup read 312 files from the restricted finance share', True),
    S('DC-01, where svc-backup tried to sign in from FIN-07 and failed', True),
    S('FILE-03, where svc-backup ran its approved nightly backup job'),
    S('FIN-08, whose approved updater was allowed by EDR earlier this morning')],
   'FILE-02 was accessed and DC-01 was targeted, so both need review. FILE-03 activity is an approved change, and FIN-08 showed only signed, allowed software.'),
  ('What should happen to svc-backup now?', 'single', 30, [
    S('Rotate its credential, limit where it can sign in and review everything it touched today', True),
    S('Leave it as is so the nightly FILE-03 backup does not fail, and review it next week'),
    S('Delete the account outright; backups can be rebuilt under a new account next month'),
    S('Rotate its credential only after the forensic image of FIN-07 has been fully analyzed and filed')],
   'A misused service account must be rotated and restricted quickly, with its access reviewed. Waiting leaves the attacker a working credential; deleting it breaks backups without addressing how it was stolen.')],
 'Record a finding: which systems and accounts are involved, what was accessed, evidence IDs and confidence.',
 'Compare which account touched which host and whether the access is normal for that account. Watch for an account appearing on a machine it does not belong to.')

mission('BF-05', 'The Bigger Picture', 'Advanced', 'images/intelligence.webp', 'BF-04',
 '09:20 UTC. Threat intelligence shares a bulletin about a cluster called Black Feather (fictional). Leadership asks whether "Black Feather" is behind this.',
 [('E25', '09:00', 'intel', 'indicator=203.0.113.77 type=ip first_seen=2026-10 cluster=BlackFeather confidence=medium'),
  ('E26', '09:02', 'intel', 'indicator=vendor-check.example type=domain hosting=shared confidence=low'),
  ('E27', '09:04', 'intel', 'ttps=mfa_push_fatigue,inbox_rule_hiding,wscript_loader cluster=BlackFeather source=vendor_report'),
  ('E28', '09:06', 'intel', 'indicator=203.0.113.77 note=reassigned_by_hosting_provider date=2026-11-28'),
  ('E29', '09:08', 'analyst note', 'internal_correlation=identity+endpoint+file_server timeline=consistent'),
  ('E30', '09:10', 'intel', 'indicator=198.51.100.20 cluster=none note=rivershore_vpn_egress'),
  ('E31', '09:12', 'osint', 'claim=BlackFeather_posted_rivershore_data source=unverified_forum')],
 ['E25', 'E27', 'E28'],
 [('What attribution statement is justified?', 'single', 25, [
    S('It resembles the fictional Black Feather cluster, a low-to-moderate confidence hypothesis', True),
    S('Black Feather is confirmed, since the C2 address and all three techniques match the vendor report'),
    S('Attribution is impossible, so the intelligence should stay out of the incident record'),
    S('Black Feather is ruled out, because the C2 address changed owner in late November')],
   'Shared techniques (E27) and an IP overlap (E25) support a hypothesis, but E28 weakens the IP link. State it as a hypothesis with confidence, neither confirmed nor ruled out.'),
  ('Why does E28 matter?', 'single', 25, [
    S('A reassigned address is a weaker indicator, so the overlap after 28 Nov may be coincidence', True),
    S('It proves the actor moved to new hosting infrastructure, which is typical behaviour for Black Feather'),
    S('It shows the Rivershore VPN shares an address range with the attacker infrastructure'),
    S('It means 203.0.113.77 is now safe to unblock at the proxy and the perimeter firewall')],
   'IP addresses change hands. After reassignment, a match to an older cluster report says less about who is using it now. It is still the C2 for this incident, so the block stays.'),
  ('Which indicators should be used to hunt across Rivershore? Select all that apply.', 'multi', 25, [
    S('203.0.113.77, which FIN-07 beaconed to during this incident', True),
    S('The svc.js path and the EdgeUpdateCheck scheduled task seen on FIN-07', True),
    S('198.51.100.20, the address that appears in finance-07 managed sign-ins'),
    S('The data sample named in the unverified forum post about Rivershore')],
   'Hunt with indicators seen in your own environment: the C2 address and the persistence artefacts. 198.51.100.20 is Rivershore VPN egress and would flood results; the forum claim is unverified.'),
  ('How should the forum claim in E31 be handled?', 'single', 25, [
    S('Log it as unverified and do not report data loss unless internal evidence supports it', True),
    S('Notify customers at once, since a public forum now says Rivershore data has been posted online'),
    S('Ignore it completely, because forum posts are never a valid source in incident work'),
    S('Treat it as confirmation of exfiltration and move straight to the recovery phase')],
   'Unverified claims are recorded and checked, not acted on as fact. Internal evidence decides whether data left; that is the next mission.')],
 'Record a finding: what the intelligence supports, what it does not, your confidence and which indicators to hunt.',
 'Separate internal evidence from outside reports. Check the dates on each indicator and ask whether it still points to the same owner.')

mission('BF-06', 'Data at Risk', 'Advanced', 'images/infrastructure.webp', 'BF-05',
 '09:40 UTC. Network monitoring flags a large upload from FIN-07, shortly after svc-backup read the restricted finance share.',
 [('E32', '09:12', 'file audit', 'host=FILE-02 account=svc-backup share=Finance\\Restricted copied_to=FIN-07 files=312 size=81MB'),
  ('E33', '09:13', 'edr', 'host=FIN-07 process=powershell.exe action=create_archive file=q4.zip size=79MB'),
  ('E34', '09:15', 'proxy', 'host=FIN-07 dst=203.0.113.77 method=POST bytes_out=84000000 duration=120s action=allowed'),
  ('E35', '09:16', 'dlp', 'host=FIN-07 inspection=unavailable reason=tls_not_decrypted'),
  ('E36', '09:17', 'backup', 'host=BACKUP-01 dst=backup.approved-cloud.example bytes_out=90000000 job=scheduled'),
  ('E37', '09:18', 'proxy', 'host=FIN-12 dst=cdn.video.example bytes_out=60000000 category=streaming'),
  ('E38', '09:20', 'data owner', 'share=Finance\\Restricted contents=vendor_bank_details,payroll_summaries classification=confidential')],
 ['E32', 'E33', 'E34'],
 [('What can you state from the evidence so far?', 'single', 25, [
    S('Restricted files were staged on FIN-07 and a similar volume was sent to the C2 address', True),
    S('Payroll data was stolen, since 84 MB left FIN-07 for the attacker-controlled address'),
    S('No exfiltration took place, because DLP could not inspect the traffic and saw nothing'),
    S('BACKUP-01 also leaked data, because it sent an even larger volume out at the same time')],
   'File copies (E32), an archive of similar size (E33) and an 84 MB upload to the C2 (E34) make exfiltration likely, but content is not confirmed. DLP being blind is not evidence of absence; BACKUP-01 is a scheduled approved job.'),
  ('Which detail best links the upload in E34 to the restricted share?', 'single', 25, [
    S('The upload size and timing match the 79 MB archive created two minutes earlier on FIN-07', True),
    S('The upload used POST, which is normally only seen when files are taken from a network'),
    S('The DLP event in E35 names the restricted share as the source of the outbound data'),
    S('The upload went to an address that the vendor intelligence report linked to Black Feather in October')],
   'Volume and timing correlation between the archive and the upload is the link. POST is ordinary web traffic, DLP saw nothing, and the intel link is about the destination, not the content.'),
  ('Which records should be preserved for the impact assessment? Select all that apply.', 'multi', 25, [
    S('Proxy records for the FIN-07 upload, with exact timestamps and byte counts', True),
    S('The EDR record of q4.zip being created, including its size and process', True),
    S('The FILE-02 audit of which 312 files svc-backup copied to FIN-07', True),
    S('The FIN-12 streaming record, as an example of normal large outbound traffic')],
   'Keep every record in the chain from file access to upload. The FIN-12 record is unrelated noise.'),
  ('Given E38, what is the right escalation?', 'single', 25, [
    S('Brief legal and privacy now: confidential financial data may be involved, impact unconfirmed', True),
    S('Wait to involve legal until the content of the upload has been confirmed by decrypting the traffic'),
    S('Tell all employees that payroll data was stolen and that passwords must be changed'),
    S('Report a confirmed data breach to the regulator within the hour, before scope is known')],
   'Possible exposure of confidential data starts legal and privacy review early, because notification clocks may apply. Do not overstate what is confirmed.')],
 'Record a finding: what data may be affected, how confident you are, the evidence chain and who was told.',
 'Line up the file copy, the archive and the upload by time and size. Then ask what each source can and cannot see.')

mission('BF-07', 'Contain and Recover', 'Advanced', 'images/soc.webp', 'BF-06',
 '10:05 UTC. The incident commander asks for a containment and recovery plan, and the finance manager wants FIN-07 back today.',
 [('E39', '09:30', 'response', 'FIN-07 isolation=confirmed finance-07_sessions_revoked=yes'),
  ('E40', '09:32', 'response', 'svc-backup password_rotated=yes logon_restricted_to=FILE-02,FILE-03'),
  ('E41', '09:35', 'response', 'FILE-02 review=pending owner=storage-team'),
  ('E42', '09:40', 'response', 'proxy_block=203.0.113.77 status=active'),
  ('E43', '09:45', 'hunt', 'indicator=EdgeUpdateCheck hosts_found=FIN-07,FIN-11'),
  ('E44', '10:00', 'recovery', 'FIN-07 clean_image=available validation=pending'),
  ('E45', '10:02', 'change request', 'reconnect=FIN-07 requested_by=finance_manager approval=none')],
 ['E43', 'E44', 'E45'],
 [('Which evidence changes the containment plan the most?', 'single', 25, [
    S('E43: the same persistence task is on FIN-11, so the scope is wider than a single host', True),
    S('E42: the proxy block on the C2 address means no further containment is required'),
    S('E40: rotating svc-backup has closed every access path the attacker had into Rivershore'),
    S('E39: isolating FIN-07 and revoking sessions means the incident is now fully contained')],
   'A second infected host means containment is incomplete. The block, rotation and isolation are good steps, but none of them covers FIN-11.'),
  ('The finance manager wants FIN-07 reconnected today (E45). What do you recommend?', 'single', 25, [
    S('Give the user a clean loaner now, and reconnect FIN-07 only after rebuild and approval', True),
    S('Reconnect FIN-07 now, since it is isolated and the C2 address is blocked at the proxy'),
    S('Reconnect FIN-07 after svc.js and the scheduled task have been deleted by the SOC team'),
    S('Decline and leave the user without a computer until the whole incident has been closed')],
   'Business needs can be met without reconnecting an untrusted host. Recovery goes through rebuild, validation and approval; manual clean-up may miss other changes.'),
  ('Which steps belong in the recovery gate for FIN-07? Select all that apply.', 'multi', 25, [
    S('Rebuild from the known-good image rather than cleaning the existing install', True),
    S('Confirm after rebuild that no beacon or EdgeUpdateCheck task reappears', True),
    S('Reset finance-07 credentials and check that only approved MFA methods remain', True),
    S("Restore the user profile, including %APPDATA%, from this morning's backup")],
   'Rebuild, validate and secure the identity. Restoring %APPDATA% from this morning would bring back the svc.js payload.'),
  ('What remains open after this plan?', 'single', 25, [
    S('FIN-11 containment, the FILE-02 review and validation of the rebuilt FIN-07', True),
    S('Only the FILE-02 review, because the proxy block stopped all of the C2 traffic'),
    S('Nothing material, because isolation, rotation and the proxy block are complete'),
    S('Only attribution to Black Feather, which must be confirmed before the case closes')],
   'Several actions are still pending (E41, E43, E44). Attribution is not a closure requirement.')],
 'Record a finding: what is contained, what is not, the recovery gate and who owns each open item.',
 'Check each response line for its status. Pending and newly found items matter more than completed ones.')

mission('BF-08', 'Final Briefing', 'Capstone', 'images/briefing.webp', 'BF-07',
 '10:30 UTC. The executive team wants a briefing: what happened, what is affected, what is still unknown and what happens next.',
 [('E46', '10:15', 'case status', 'identity=finance-07_compromised endpoints=FIN-07,FIN-11 file_server=FILE-02_accessed'),
  ('E47', '10:16', 'case status', 'data=Finance\\Restricted staged_and_sent volume=84MB content=unconfirmed'),
  ('E48', '10:18', 'case status', 'containment=partial FIN-11=isolation_pending FIN-07=validation_pending'),
  ('E49', '10:20', 'case status', 'attribution=hypothesis cluster=BlackFeather confidence=low-moderate'),
  ('E50', '10:22', 'management', 'request=summary,impact,next_actions,owners,deadlines'),
  ('E51', '10:24', 'legal', 'privacy_review=started notification_deadline=under_assessment'),
  ('E52', '10:25', 'communications', 'customer_statement=draft approval=not_given'),
  ('E53', '10:26', 'case status', 'root_cause=phishing+mfa_fatigue gaps=no_number_matching,service_account_unrestricted')],
 ['E46', 'E47', 'E48', 'E53'],
 [('Which executive summary is accurate?', 'single', 20, [
    S('A phished account led to two infected PCs and an 84 MB upload; content and scope are unconfirmed', True),
    S('Black Feather stole Rivershore payroll data, and every affected system is now fully contained and clean'),
    S('A user clicked a phishing link, but no data left the network and the recovery is complete'),
    S('Two PCs and a file server were compromised, and the entire finance share has been taken')],
   'Stick to what E46 to E48 establish and say clearly what is unconfirmed. The other summaries overstate attribution, containment or data loss.'),
  ('Which attribution line belongs in the briefing?', 'single', 20, [
    S('It resembles the fictional Black Feather cluster at low-to-moderate confidence, unconfirmed', True),
    S('This was a confirmed Black Feather operation, based on the matching C2 and techniques'),
    S('Attribution is unknown, so no outside threat intelligence was considered at any point in the case'),
    S('An insider is most likely, since the service account was used from inside the network')],
   'Executives need the hypothesis and its confidence, not certainty that is not there. The service account was stolen and used from a compromised PC, which does not suggest an insider.'),
  ('Which root-cause fixes should get an owner and a deadline? Select all that apply.', 'multi', 20, [
    S('Turn on number matching or phishing-resistant MFA for all staff', True),
    S('Restrict where service accounts such as svc-backup are allowed to sign in', True),
    S('Flag or hold external invoices whose reply-to domain differs from the sender', True),
    S("Remove email access for the finance team until next quarter's review")],
   'Each fix closes a gap seen in this case (E53, E01, E20). Cutting finance off from email is disruptive and does not fix a root cause.'),
  ('Communications have drafted a customer statement (E52). What is the right position?', 'single', 20, [
    S('Hold it until legal and privacy review finishes, and do not confirm loss that is not proven', True),
    S('Publish it now saying no customer data was affected, so that customers are reassured'),
    S('Publish it now saying payroll data was stolen by Black Feather, in order to be fully transparent'),
    S('Never issue a statement, because security incidents should always stay internal only')],
   'External statements follow legal and privacy review (E51) and must match the evidence. Saying nothing was affected, or that data was stolen, are both unsupported today.'),
  ('Which next-actions list is ready for the executives?', 'single', 20, [
    S('Isolate FIN-11 (IT, today); validate FIN-07 (SOC, tomorrow); FILE-02 review (storage, 2 days)', True),
    S('Isolate FIN-11, validate the FIN-07 rebuild and finish the FILE-02 review as soon as possible'),
    S('Close the incident today and hold a lessons-learned meeting with the whole team next month'),
    S('Rebuild every finance PC and reset every password in the company before tomorrow morning')],
   'E50 asks for owners and deadlines. The second list names the right work but has no owners or dates; the others either close too early or overreact.')],
 'Record a finding: the one-paragraph briefing you would give, with evidence IDs, confidence and open risks.',
 'Executives need facts, unknowns, decisions and owners. Check each statement against the case status lines before you commit to it.')

if __name__ == '__main__':
    camp = json.load(open(os.path.join(B, 'data', 'campaign.json'), encoding='utf-8'))
    out = []
    for m in M:
        with open(os.path.join(B, 'evidence', m['mid'] + '.csv'), 'w', encoding='utf-8', newline='') as f:
            w = csv.writer(f); w.writerow(['id', 'time_utc', 'source', 'synthetic_event'])
            for e in m['ev']: w.writerow(e)
        qs = []
        for qi, (prompt, typ, pts, opts, fb) in enumerate(m['qs']):
            q = {'id': '%s-Q%d' % (m['mid'], qi + 1), 'prompt': prompt, 'type': typ,
                 'options': [{'id': 'o%d' % i, 'text': t} for i, (t, ok) in enumerate(opts)], 'feedback': fb, 'points': pts}
            ok = ['o%d' % i for i, (t, k) in enumerate(opts) if k]
            if typ == 'multi': q['correctOptionIds'] = ok
            else: q['correctOptionId'] = ok[0]
            qs.append(q)
        out.append({'id': m['mid'], 'title': m['title'], 'difficulty': m['diff'], 'art': m['art'], 'brief': m['brief'], 'prerequisite': m['prereq'],
                    'evidence': 'evidence/%s.csv' % m['mid'], 'questions': qs, 'requiredEvidence': m['req'], 'passScore': 70, 'xp': 500,
                    'deliverable': m['deliverable'], 'talonHint': m['hint']})
    camp['missions'] = out
    camp['version'] = 2
    json.dump(camp, open(os.path.join(B, 'data', 'campaign.json'), 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
    for m in out: print(m['id'], m['difficulty'], len(m['questions']), 'decisions', [q['points'] for q in m['questions']], 'key evidence', m['requiredEvidence'])
