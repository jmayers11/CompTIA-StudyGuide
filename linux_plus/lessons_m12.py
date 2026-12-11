from lxlib import *

SRC = ["CompTIA Linux+ XK0-006 exam objectives (3.5, 3.6)", "cryptsetup (LUKS2) and GnuPG documentation; WireGuard whitepaper (overview)", "OpenSCAP, CIS Benchmarks, AIDE and rkhunter documentation (overview)"]
M = "m12"

L1 = mk(M, 1, ["3.5"], "Encryption at rest and in transit", SRC,
 head("Protecting data wherever it is", ["Disks get stolen and networks get sniffed. LUKS and GPG protect data at rest; TLS, SSH and WireGuard protect it in transit."],
      ("Expect: match the tool to the state of the data.", ""),
      ["Encrypt disks with LUKS2", "Encrypt files with GPG", "Protect traffic with OpenSSL/TLS and WireGuard"],
      ("Classic: stolen laptop = LUKS2; send a file to one person = GPG with their public key.", "")) + [
  S("concept", "Conceptual explanation", "Tools by state", [
    T(["State", "Tool", "Notes"], ["At rest (volume)", "LUKS2 via cryptsetup", "Argon2 key derivation resists brute force"], ["At rest (file)", "GPG", "Encrypt to a recipient's public key or with a passphrase"],
      ["In transit (web, APIs)", "TLS via OpenSSL or LibreSSL", "Use TLS 1.2/1.3"], ["In transit (tunnel)", "WireGuard", "Simple, fast VPN"], ["In transit (admin)", "SSH", "Keys plus strong ciphers"]),
    C("must", "Encryption is only as strong as key management; protect and back up keys and headers.", "")], ""),
  S("technical", "Technical explanation", "LUKS2 workflow", [
    LOG("# cryptsetup luksFormat --type luks2 /dev/sdb1", "# cryptsetup open /dev/sdb1 secure", "# mkfs.xfs /dev/mapper/secure && mount /dev/mapper/secure /secure", "# cryptsetup luksDump /dev/sdb1 | grep -E 'Version|PBKDF'",
        "Version: 2", "PBKDF: argon2id", "# cryptsetup luksHeaderBackup /dev/sdb1 --header-backup-file /root/sdb1.hdr"),
    C("tip", "Add /etc/crypttab entries so encrypted volumes unlock at boot (with a passphrase or key file).", "")], ""),
  S("example", "Real-world example", "Sending a report securely", [
    LOG("$ gpg --import colleague.pub.asc", "$ gpg --encrypt --recipient colleague@example.com report.pdf", "$ ls report.pdf.gpg", "-> only the colleague's private key can decrypt it"),
    C("compare", "Public-key encryption avoids sharing a password.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which tool protects a server's data partition if the disks are stolen?", ["LUKS2 (cryptsetup)", "WireGuard", "TLS 1.3", "sha256sum"], 0,
        ["Correct. Encryption at rest.", "Protects traffic in transit.", "Protects traffic in transit.", "Hashes; doesn't encrypt."], "At rest.",
        [("Which key derivation function does LUKS2 commonly use to resist brute force?", ["Argon2", "MD5", "CRC32", "Base64"], 0,
          ["Correct.", "Weak hash.", "Checksum.", "Encoding, not crypto."])])], ""),
 ] + tail(["'TLS protects data on disk.' It protects data in transit.", "'Losing the LUKS header is fine.' Back it up.", "'GPG needs a shared password.' Public keys avoid that."],
          ("Back up LUKS headers and GPG private keys securely.", ""), ["LUKS2/Argon2 and GPG for rest.", "TLS, SSH and WireGuard for transit.", "Key management is critical."],
          [("Which command unlocks a LUKS volume as /dev/mapper/secure?", ["cryptsetup open /dev/sdb1 secure", "cryptsetup luksFormat secure", "mount -o luks /dev/sdb1", "gpg --decrypt /dev/sdb1"], 0,
            ["Correct.", "Formats (erases) a volume.", "Not a mount option.", "GPG works on files."]),
           ("Which file configures encrypted volumes to unlock at boot?", ["/etc/crypttab", "/etc/fstab only", "/etc/luks.conf", "/etc/keys"], 0,
            ["Correct; fstab then mounts the mapper device.", "Mounts, not unlocking.", "Not standard.", "Not standard."]),
           ("Which tool creates a simple, fast VPN tunnel between hosts?", ["WireGuard", "OpenSCAP", "AIDE", "logrotate"], 0,
            ["Correct.", "Compliance scanning.", "File integrity.", "Log rotation."]),
           ("Which library provides TLS for many Linux services?", ["OpenSSL", "glibc", "libpam", "ncurses"], 0,
            ["Correct (LibreSSL is an alternative).", "C library.", "PAM.", "Terminal UI."]),
           ("Why back up the LUKS header?", ["If it's damaged, the data can't be unlocked", "A backup copy speeds up every decryption", "It's required to mount the volume read-only", "It stores a copy of the filesystem's files"], 0,
            ["Correct.", "Not related.", "Not required.", "It holds key slots, not files."])]))

L2 = mk(M, 2, ["3.5"], "Hashing, certificates and weak algorithms", SRC,
 head("Proving integrity and identity", ["Hashes prove data hasn't changed; HMACs prove it came from someone with a key; certificates prove who a server is. Old algorithms weaken all three."],
      ("Expect hash/HMAC use, certificate trust and removing weak algorithms.", ""),
      ["Verify files with SHA-256", "Explain HMAC", "Manage certificates and trusted roots", "Remove weak protocols and ciphers"],
      ("Classic: verify a download = sha256sum -c; weak SSH ciphers = remove in sshd_config.", "")) + [
  S("concept", "Conceptual explanation", "Integrity and identity", [
    T(["Tool", "Gives"], ["SHA-256 hash", "Integrity: any change gives a different hash"], ["HMAC", "Integrity plus authenticity using a shared secret"], ["Certificate", "Binds a public key to a name, signed by a CA"],
      ["Trusted roots", "CAs your system trusts (no-cost like Let's Encrypt, or commercial)"]),
    C("must", "Avoid MD5 and SHA-1 for security; use SHA-256 or better.", "")], ""),
  S("technical", "Technical explanation", "Commands", [
    T(["Task", "Command"], ["Hash a file", "sha256sum file"], ["Verify a list", "sha256sum -c SHA256SUMS"], ["Inspect a certificate", "openssl x509 -in cert.pem -noout -subject -issuer -dates"],
      ["Test a server's TLS", "openssl s_client -connect host:443"], ["Add a trusted root (RHEL)", "copy to /etc/pki/ca-trust/source/anchors/ and run update-ca-trust"], ["Add a trusted root (Debian)", "copy to /usr/local/share/ca-certificates/ and run update-ca-certificates"]),
    C("tip", "Disable TLS 1.0/1.1 and SSH ciphers like CBC modes and weak MACs.", "")], ""),
  S("example", "Real-world example", "Certificate about to expire", [
    LOG("$ openssl x509 -in /etc/pki/tls/certs/web.pem -noout -enddate", "notAfter=Dec 18 23:59:59 2026 GMT", "-> renew now; automate renewal (for example certbot timer)"),
    C("compare", "Checking dates prevents outages from expired certificates.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "An internal CA's root certificate must be trusted by a RHEL server. What should be done?", ["Copy it to the anchors directory, run update-ca-trust", "Disable certificate verification in each application", "Rename it to ca.crt and leave it in /tmp", "Add the CA's name and IP address to /etc/hosts"], 0,
        ["Correct.", "Weakens security.", "Not used by the trust store.", "hosts maps names to IPs."], "Trust store.",
        [("Which command checks a TLS server's certificate chain interactively?", ["openssl s_client -connect web01:443", "sha256sum --check web01:443", "gpg --verify web01-cert.pem", "ssh -Q cipher web01 -p 443"], 0,
          ["Correct.", "Hashes files.", "Checks GPG signatures.", "Lists the client's SSH ciphers."])])], ""),
 ] + tail(["'MD5 is fine for security.' It's broken for that.", "'A hash proves who sent a file.' An HMAC or signature does.", "'Self-signed certificates are trusted everywhere.' Add the CA to trust stores."],
          ("Monitor certificate expiry dates centrally.", ""), ["SHA-256, HMAC.", "Certificates, trusted roots, update-ca-trust / update-ca-certificates.", "Remove weak algorithms."],
          [("Which algorithm should NOT be used for security hashes?", ["MD5", "SHA-256", "SHA-512", "SHA3-256"], 0,
            ["Correct.", "Recommended.", "Recommended.", "Recommended."]),
           ("Which command shows a certificate's expiry date?", ["openssl x509 -noout -enddate -in cert.pem", "sha256sum --check cert.pem.sha256", "gpg --list-keys --with-colons cert.pem", "date -r cert.pem +%Y-%m-%d"], 0,
            ["Correct.", "Hash only.", "GPG keys.", "File modification time."]),
           ("What does an HMAC require that a plain hash doesn't?", ["A shared secret key", "A certificate authority", "A public key pair", "An internet connection"], 0,
            ["Correct.", "Not needed.", "That's signatures.", "Not needed."]),
           ("On Debian/Ubuntu, which command rebuilds the trusted CA bundle?", ["update-ca-certificates", "update-ca-trust", "c_rehash --all", "openssl ca -update"], 0,
            ["Correct.", "RHEL equivalent.", "Old helper; not the main tool.", "openssl ca signs certificates; it doesn't manage the trust store."]),
           ("Which SSH change addresses an audit finding about weak algorithms?", ["Restrict Ciphers and MACs in sshd_config to strong ones", "Change the SSH port to 2222 to hide the service", "Allow password logins so admins connect faster", "Disable the host firewall so scanners can test it"], 0,
            ["Correct.", "Obscurity only.", "Weakens security.", "Weakens security."])]))

L3 = mk(M, 3, ["3.6"], "Scanning, baselines and file integrity", SRC,
 head("Proving the system is in a good state", ["Compliance means showing that systems meet a standard and stay that way: scan for vulnerabilities, check against baselines, and detect unexpected changes."],
      ("Expect: pick the tool for vulnerability, baseline or integrity checks.", ""),
      ["Interpret CVEs, CVSS and backporting", "Scan against baselines with OpenSCAP and CIS", "Detect changes with AIDE, rkhunter and package verification"],
      ("Classic: CIS profile report = OpenSCAP; file changes = AIDE.", "")) + [
  S("concept", "Conceptual explanation", "Tools", [
    T(["Need", "Tool or concept"], ["Identify known vulnerabilities", "CVE IDs, CVSS scores, vulnerability scanners"], ["Distro fixed it without a new version", "Backported patches; check changelogs"], ["Compare with a standard", "OpenSCAP with CIS or STIG profiles"],
      ["Detect file changes", "AIDE, signed package verification (rpm -V)"], ["Detect rootkits", "rkhunter"], ["Find exposed services", "Port scanners and protocol analyzers on your own systems"], ["Detection and response", "Anti-malware and IoC checks"]),
    C("must", "Only scan systems you're authorised to test.", "")], ""),
  S("technical", "Technical explanation", "Commands", [
    LOG("# oscap xccdf eval --profile cis --report /tmp/cis.html /usr/share/xml/scap/ssg/content/ssg-rhel9-ds.xml", "# aide --init && mv /var/lib/aide/aide.db.new.gz /var/lib/aide/aide.db.gz", "# aide --check",
        "# rpm -Va | grep '^..5'   # files whose checksums changed", "# rkhunter --check --sk"),
    C("tip", "Store AIDE's database off the host or read-only so an attacker can't update it.", "")], ""),
  S("example", "Real-world example", "A scanner false positive", [
    DEMO(("Finding", "Scanner flags OpenSSL 3.0.7 for a 2024 CVE."), ("Check", "rpm -q --changelog openssl | grep CVE-2024-xxxx shows the fix was backported."),
         ("Result", "Documented as not affected with evidence."), ("Lesson", "Version-only scanners miss distribution backports.")), C("compare", "Evidence turns a false positive into a closed finding.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which tool builds a baseline of file hashes and reports later changes?", ["AIDE", "OpenSCAP", "rkhunter", "nmap"], 0,
        ["Correct.", "Checks configuration against profiles.", "Looks for rootkits.", "Scans network ports."], "Integrity baseline.",
        [("What does a CVSS score tell you?", ["How severe a vulnerability is", "Which package owns a file", "How long a certificate is valid", "Which CIS level applies"], 0,
          ["Correct.", "That's rpm -qf.", "That's openssl x509.", "Set by the profile choice."])])], ""),
 ] + tail(["'Version numbers prove vulnerability.' Check backports.", "'AIDE prevents changes.' It detects them.", "'Compliance is a one-time scan.' Rescan regularly."],
          ("Keep evidence for every closed finding.", ""), ["CVE, CVSS, backporting.", "OpenSCAP and CIS Benchmarks.", "AIDE, rkhunter, rpm -V, anti-malware."],
          [("Which command evaluates a system against an SCAP profile?", ["oscap xccdf eval", "aide --check", "rpm -Va", "rkhunter --update"], 0,
            ["Correct.", "File integrity.", "Package verification.", "Updates rkhunter data."]),
           ("Which command verifies installed RPM files against the package database?", ["rpm -Va", "rpm -qa", "rpm -e", "rpm -ivh"], 0,
            ["Correct.", "Lists packages.", "Erases.", "Installs."]),
           ("What is a backported patch?", ["A fix applied to an older version without a version bump", "A patch that rolls the software back to a prior release", "A patch that only applies to backup software", "A patch installed only after a full system backup"], 0,
            ["Correct.", "Rollback is a different action.", "The term isn't about backup software.", "Timing relative to backups isn't what it means."]),
           ("Where should the AIDE database ideally be kept?", ["Read-only or off the host", "In /tmp for speed", "In the web root", "In a world-writable directory"], 0,
            ["Correct.", "Cleared and writable.", "Exposed.", "Easily tampered with."]),
           ("Which publishes consensus security configuration guides?", ["CIS Benchmarks", "CVSS", "SHA-256", "PEP 8"], 0,
            ["Correct.", "Scores vulnerabilities.", "Hash algorithm.", "Python style guide."])], "Module 12 complete."))

LESSONS = [L1, L2, L3]
