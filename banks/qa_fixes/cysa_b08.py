# QA batch 8 - CySA+ practice exam 7 (standard). Option rewrites only; stems, IDs and keys unchanged.
F = {
 '#kayf8f2r': {'why': "Blocking requires the sensor to sit in the traffic path in prevention mode. On a SPAN port it only sees a copy, so changing the policy, adding signatures or forwarding alerts can't make it drop traffic.",
  'o': [
  'Raise the policy from Balanced to Security and keep drop actions',
  'Forward the alerts to a second SIEM',
  'Place the sensor inline and enable prevention mode',
  'Add more signatures to the rule set']},
 '#op5enl4k': {'o': [
  'Ask users to report whether they notice it',
  'Convert it to a Sigma rule and test it in the SIEM',
  'Replay a saved pcap containing the target traffic',
  'Deploy it inline on the main firewall right away and watch']},
 '#10vl3kl1s': {'why': "A trusted acquisition tool run from external media captures RAM while changing as little as possible. The server's own tools may be tampered with, and shutting down or rebooting loses the memory evidence.",
  'o': [
  'Copy the page file after shutting down the server',
  'Run a trusted memory acquisition tool from external media',
  "Trigger a full crash dump with the server's own built-in tools",
  'Reboot the server and then image its system drive']},
 '#ckdpee2o': {'why': "Comparing active Event Tracing for Windows sessions and providers to a baseline reveals tampering, such as a disabled provider. Security log entries don't show ETW state, rebooting destroys volatile evidence, and disabling PowerShell doesn't show which providers run.",
  'o': [
  'Review the Security event log for new process creation events',
  'Disable PowerShell on the host right away',
  'Reboot the host so the providers restart',
  'Compare active ETW sessions with a known-good baseline']},
 '#ypmcg334': {'o': [
  'An expected backup job to an offsite provider',
  'Spoofed traffic that should be dropped',
  'Normal traffic from a remote employee',
  "A routine DNS reply from the ISP's resolver"]},
 '#1g51h5b2m': {'o': [
  'Reboot the web server to clear the sessions',
  'Block all HTTP traffic company-wide',
  'Review the packet capture of those requests in Wireshark',
  'Close the alert because HTTP header errors are common from load balancers']},
 '#n23g5i1z': {'why': "Actively exploited flaws in identity infrastructure need rapid, prioritized patching. Replacing Kerberos or dismantling trusts doesn't close the flaws, and waiting for a yearly window leaves the exposure open.",
  'o': [
  'Replacing Kerberos with SAML for every internal login',
  'Waiting for the yearly maintenance window to patch',
  'Prompt, prioritized patching of DCs and servers',
  'Disabling Active Directory trusts across the company']},
 '#lcn0j040': {'o': [
  'Wait until the vendor releases a patch, then report',
  "Add it to next month's scheduled vulnerability report",
  'An out-of-cycle alert to stakeholders now',
  'Record it only in the scanner database for tracking']},
 '#1ef44rz3b': {'o': [
  'Executives get impact and decisions; engineers get details and IOCs',
  'Only executives receive the recommendations section',
  'Both get the same findings, but executives get fewer pages',
  'Executives get the raw logs and IOCs; engineers get a one-page summary']},
 '#1n2nx462z': {'o': [
  'The full forensic report for every incident handled this year',
  'An annual summary of incidents, response times and trends',
  'A list of all SIEM rule names now in production',
  "The packet capture and timeline from the year's largest incident"]},
 '#dw4pez2u': {'o': [
  'A history of all incidents from last year',
  'The full list of every tool currently licensed by the SOC',
  "What happened, what's affected and what's needed",
  "The analyst's shift schedule for the week"]},
}
