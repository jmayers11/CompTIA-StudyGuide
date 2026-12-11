from lxlib import *

SRC = ["CompTIA Linux+ XK0-006 exam objectives (1.5, 1.6)", "GNU Bash Reference Manual (redirections, startup files)", "tar(1), rsync(1), dd(1), ddrescue documentation"]
M = "m05"

L1 = mk(M, 1, ["1.5"], "Variables, paths and shell profiles", SRC,
 head("Your shell's environment", ["Every shell has environment variables like PATH and HOME, and reads startup files when it starts. Knowing which file runs when solves 'it works for me but not over SSH' problems."],
      ("Expect: which file to edit, and absolute vs. relative paths.", ""),
      ["Use common environment variables", "Distinguish absolute and relative paths", "Choose the right shell startup file"],
      ("Classic: login shells read .bash_profile/.profile; interactive non-login shells read .bashrc.", "")) + [
  S("concept", "Conceptual explanation", "Variables and paths", [
    T(["Variable", "Holds"], ["PATH", "Directories searched for commands"], ["HOME", "User's home directory"], ["USER", "Current username"], ["SHELL", "User's login shell"], ["PS1", "Prompt format"], ["DISPLAY", "X display for graphical apps"]),
    UL("Absolute path starts at /: /etc/ssh/sshd_config.", "Relative path starts from the current directory: ../logs.", "~ is home; . is current; .. is parent; - (with cd) is previous directory."),
    C("must", "export makes a variable visible to child processes.", "")], ""),
  S("technical", "Technical explanation", "Startup files", [
    T(["File", "Read by"], ["/etc/profile, ~/.bash_profile or ~/.profile", "Login shells (SSH, console login)"], ["~/.bashrc", "Interactive non-login shells (new terminal tabs)"], ["/etc/environment", "System-wide variables via PAM"]),
    C("tip", "Many distributions source ~/.bashrc from ~/.bash_profile, so put shared settings in .bashrc.", "")], ""),
  S("example", "Real-world example", "Tool not found over SSH", [
    LOG("$ echo $PATH", "/usr/local/bin:/usr/bin:/bin", "$ grep -n tools ~/.bashrc", "3:export PATH=\"$PATH:/opt/tools/bin\"", "$ head -3 ~/.bash_profile", "# (empty: doesn't source .bashrc)",
        "-> add: [ -f ~/.bashrc ] && . ~/.bashrc"),
    C("compare", "SSH started a login shell, which never read .bashrc.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A variable set with 'APP_ENV=prod' isn't seen by a script launched from the shell. What's missing?", ["export APP_ENV", "source APP_ENV", "unset APP_ENV", "alias APP_ENV"], 0,
        ["Correct. Exported variables pass to child processes.", "source runs a file in the current shell.", "unset removes it.", "alias defines command shortcuts."], "Children need it exported.",
        [("Which is an absolute path?", ["/var/log/messages", "../log/messages", "log/messages", "./messages"], 0,
          ["Correct.", "Relative to parent.", "Relative to current.", "Relative to current."])])], ""),
 ] + tail(["'.bashrc runs for every login.' Login shells read .bash_profile/.profile.", "'Setting a variable shares it with scripts.' Export it.", "'~ means root's home.' It's the current user's home."],
          ("Keep login and interactive settings consistent by sourcing .bashrc.", ""), ["PATH, HOME, USER, SHELL, PS1, DISPLAY.", "Absolute vs. relative paths, ~ . .. -.", "Login vs. interactive startup files."],
          [("Which variable lists where the shell looks for commands?", ["PATH", "HOME", "PS1", "SHELL"], 0,
            ["Correct.", "Home directory.", "Prompt.", "Login shell."]),
           ("Which file holds system-wide variables read at login by PAM?", ["/etc/environment", "/etc/hostname", "/etc/shells", "/etc/motd"], 0,
            ["Correct.", "Hostname.", "Allowed shells.", "Login message."]),
           ("What does '..' mean in a path?", ["The parent directory", "The current directory", "The home directory", "The root directory"], 0,
            ["Correct.", "That's '.'.", "That's '~'.", "That's '/'."]),
           ("A new terminal tab on a desktop usually reads which file?", ["~/.bashrc", "~/.bash_logout", "/etc/issue", "~/.ssh/config"], 0,
            ["Correct.", "Runs when a login shell exits.", "Pre-login banner.", "SSH client settings."]),
           ("Which variable sets how the Bash prompt looks?", ["PS1", "PS4", "IFS", "TERM"], 0,
            ["Correct.", "Used for debug traces.", "Field separator.", "Terminal type."])]))

L2 = mk(M, 2, ["1.5"], "Redirection and pipes", SRC,
 head("Moving output where you need it", ["Every command has three channels: stdin (0), stdout (1) and stderr (2). Redirection sends them to files; pipes send one command's output into another."],
      ("Expect: pick the redirection that achieves a result.", ""),
      ["Redirect stdout and stderr", "Use pipes, tee, here-docs and here-strings", "Combine output safely"],
      ("Classic: both outputs to one file = > file 2>&1.", "")) + [
  S("concept", "Conceptual explanation", "Operators", [
    T(["Operator", "Effect"], ["> file", "stdout to file (overwrite)"], [">> file", "stdout to file (append)"], ["2> file", "stderr to file"], ["> file 2>&1 (or &> file)", "both to file"],
      ["< file", "file as stdin"], ["cmd1 | cmd2", "stdout of cmd1 to stdin of cmd2"], ["<< EOF ... EOF", "here-document: multiline stdin"], ["<<< 'text'", "here-string: one string as stdin"]),
    C("must", "Order matters: '2>&1 > file' sends stderr to the old stdout (the terminal).", "")], ""),
  S("technical", "Technical explanation", "Useful patterns", [
    UL("cmd | tee out.log shows output and saves it.", "cmd 2>/dev/null hides errors.", "grep ERROR app.log | sort | uniq -c | sort -rn counts and ranks errors.",
       "cat <<EOF > config.ini writes multi-line text from a script."),
    C("tip", "Use >> for logs so you don't wipe earlier runs.", "")], ""),
  S("example", "Real-world example", "Collecting a script's output", [
    LOG("$ ./nightly.sh >> /var/log/nightly.log 2>&1", "$ grep -c ERROR /var/log/nightly.log", "3", "$ ./nightly.sh 2>&1 | tee -a /var/log/nightly.log  # watch and save"),
    C("compare", ">> appends; 2>&1 captures errors too; tee lets you watch at the same time.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which command sends only error messages to errors.log?", ["cmd 2> errors.log", "cmd > errors.log", "cmd < errors.log", "cmd | errors.log"], 0,
        ["Correct.", "Sends stdout, not stderr.", "Reads from the file.", "A pipe needs a command, not a file."], "Channel 2.",
        [("Which command shows output on screen and writes it to a file?", ["cmd | tee out.log", "cmd > out.log", "cmd 2>&1", "cmd <<< out.log"], 0,
          ["Correct.", "Writes only to the file.", "Merges channels, no file.", "Feeds a string as input."])])], ""),
 ] + tail(["'> appends.' It overwrites.", "'Pipes carry stderr.' Only stdout unless redirected.", "'2>&1 > file' captures both.' Order is wrong."],
          ("When in doubt, put 2>&1 at the end.", ""), ["> >> 2> 2>&1 &> < |.", "Here-docs and here-strings.", "tee to see and save."],
          [("Which operator appends stdout to a file?", [">>", ">", "2>", "<"], 0,
            ["Correct.", "Overwrites.", "Redirects stderr.", "Reads input."]),
           ("Which construct supplies several lines of input inside a script?", ["A here-document (<< EOF)", "A here-string (<<<)", "A pipe to /dev/null", "Output redirection (>)"], 0,
            ["Correct.", "One string only.", "Discards output.", "Writes output."]),
           ("What is file descriptor 0?", ["stdin", "stdout", "stderr", "/dev/null"], 0,
            ["Correct.", "That's 1.", "That's 2.", "A device, not a descriptor number."]),
           ("Which pipeline counts how many times each error occurs?", ["grep ERROR app.log | sort | uniq -c", "grep ERROR app.log > uniq", "sort app.log < uniq -c", "uniq -c | grep ERROR app.log"], 0,
            ["Correct.", "Writes to a file named uniq.", "Invalid input direction.", "Wrong order and input."]),
           ("Which sends both stdout and stderr to the same file in Bash?", ["&> out.log", "1> out.log", "2>&1 out.log", "<> out.log"], 0,
            ["Correct.", "stdout only.", "Missing the first redirect.", "Opens for read and write; not this."])]))

L3 = mk(M, 3, ["1.6"], "Archives and compression", SRC,
 head("Packing files for backup", ["tar bundles files into one archive; gzip, bzip2 and xz compress it. Knowing the flags saves time and prevents overwriting the wrong thing."],
      ("Expect tar flag combinations and compression tool choices.", ""),
      ["Create, list and extract tar archives", "Compare gzip, bzip2, xz and zip", "Search compressed logs without extracting"],
      ("Classic: create gzip archive = tar -czf; list = tar -tzf; extract = tar -xzf.", "")) + [
  S("concept", "Conceptual explanation", "tar flags", [
    T(["Flag", "Meaning"], ["-c", "Create"], ["-x", "Extract"], ["-t", "List"], ["-f", "Archive file name (next argument)"], ["-z / -j / -J", "gzip / bzip2 / xz"], ["-v", "Verbose"], ["-C dir", "Change to dir before extracting"]),
    C("must", "Always list (-t) an unfamiliar archive before extracting it.", "")], ""),
  S("technical", "Technical explanation", "Compression tools", [
    T(["Tool", "Notes"], ["gzip", "Fast, common (.gz)"], ["bzip2", "Smaller, slower (.bz2)"], ["xz", "Smallest, slowest (.xz)"], ["zip/unzip", "Cross-platform archives"], ["7-Zip (7z)", "High compression, many formats"], ["cpio", "Older archive format used in initramfs and RPMs"]),
    UL("zcat, zless and zgrep read gzip files without extracting."),
    C("tip", "Use -C to extract into a specific directory instead of the current one.", "")], ""),
  S("example", "Real-world example", "Backing up and restoring /etc", [
    LOG("# tar -czf /backup/etc-$(date +%F).tar.gz /etc", "# tar -tzf /backup/etc-2026-12-10.tar.gz | head -3", "etc/", "etc/hostname", "etc/fstab",
        "# tar -xzf /backup/etc-2026-12-10.tar.gz -C /tmp/restore etc/fstab"),
    C("compare", "Restore one file into /tmp first, compare, then copy into place.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which command extracts an xz-compressed archive into /opt/app?", ["tar -xJf app.tar.xz -C /opt/app", "tar -cJf app.tar.xz /opt/app", "tar -tzf app.tar.xz /opt/app", "xz -c app.tar.xz /opt/app"], 0,
        ["Correct.", "-c creates an archive.", "-t lists, and -z is gzip.", "xz -c writes decompressed data to stdout; no extraction."], "Extract, xz, target.",
        [("Which command searches a .gz log for 'timeout' without decompressing it to disk?", ["zgrep timeout app.log.gz", "grep -z timeout app.log.gz", "tar -t timeout app.log.gz", "gzip -l timeout app.log.gz"], 0,
          ["Correct.", "-z changes line handling; doesn't decompress.", "Not a tar archive.", "Lists compression stats."])])], ""),
 ] + tail(["'tar compresses by default.' Add -z, -j or -J.", "'xz is fastest.' It's slowest and smallest.", "'Extracting is safe anywhere.' Check contents and paths first."],
          ("Name archives with dates for easy restores.", ""), ["tar -c/-x/-t with -f, -z/-j/-J, -C.", "gzip, bzip2, xz, zip, 7z, cpio.", "zcat, zgrep, zless."],
          [("Which flag tells tar which archive file to use?", ["-f", "-v", "-p", "-r"], 0,
            ["Correct.", "Verbose.", "Preserve permissions.", "Append."]),
           ("Which compression usually gives the smallest file?", ["xz", "gzip", "zip", "no compression"], 0,
            ["Correct.", "Faster, larger.", "Similar to gzip.", "Largest."]),
           ("Which archive format is used inside many initramfs images?", ["cpio", "zip", "7z", "rar"], 0,
            ["Correct.", "Not for initramfs.", "Not for initramfs.", "Not for initramfs."]),
           ("Which command shows a gzip file's contents page by page?", ["zless app.log.gz", "zcat -p app.log.gz", "gunzip -l app.log.gz", "tar -tzf app.log.gz"], 0,
            ["Correct.", "zcat has no pager option.", "Shows compression ratio.", "Not a tar archive."]),
           ("Which tar flag combination creates a bzip2 archive?", ["-cjf", "-czf", "-xjf", "-tJf"], 0,
            ["Correct.", "gzip.", "Extracts.", "Lists xz."])]))

L4 = mk(M, 4, ["1.6"], "Copying and imaging: rsync and dd", SRC,
 head("Moving and imaging data reliably", ["rsync is the workhorse for efficient copies and mirrors; dd and ddrescue make raw images of disks. Each can destroy data if pointed the wrong way."],
      ("Expect rsync options and dd/ddrescue scenarios.", ""),
      ["Mirror directories efficiently with rsync", "Image disks with dd", "Recover data from failing disks with ddrescue"],
      ("Classic: mirror with deletions = rsync -a --delete; failing disk = ddrescue.", "")) + [
  S("concept", "Conceptual explanation", "rsync essentials", [
    T(["Option", "Effect"], ["-a", "Archive: recursive, keep permissions, times, links"], ["-z", "Compress in transit"], ["--delete", "Remove files at destination that no longer exist at source"], ["-n (--dry-run)", "Show what would happen"], ["-v / --progress", "Show details"]),
    C("must", "A trailing slash matters: rsync src/ dst/ copies contents; rsync src dst/ copies the directory itself.", "")], ""),
  S("technical", "Technical explanation", "Raw imaging", [
    UL("dd if=/dev/sdb of=/backup/sdb.img bs=4M status=progress copies a whole disk.", "Swapping if and of overwrites the source; double-check.", "ddrescue /dev/sdb sdb.img sdb.map copies good areas first, retries bad ones and can resume.",
       "Verify images with sha256sum before trusting them."),
    C("tip", "Always run rsync with -n first when using --delete.", "")], ""),
  S("example", "Real-world example", "Mirroring a web root", [
    LOG("$ rsync -an --delete /srv/web/ backup:/srv/web/   # dry run", "deleting old/banner.png", "sending incremental file list", "index.html", "$ rsync -az --delete /srv/web/ backup:/srv/web/"),
    C("compare", "The dry run showed one deletion, which was expected, before the real run.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A disk returns read errors. Which tool BEST recovers as much data as possible into an image?", ["ddrescue", "rsync -a", "tar -czf", "zcat"], 0,
        ["Correct. It handles bad sectors and resumes.", "Works on files and stops at errors.", "Archives files; fails on unreadable ones.", "Reads compressed files."], "Bad sectors.",
        [("What does rsync's --delete option do?", ["Removes destination files that are gone from the source", "Deletes the source files once they are copied", "Deletes files older than a day at the destination", "Deletes the rsync log file after each run"], 0,
          ["Correct.", "That's --remove-source-files.", "Not its function.", "Not its function."])])], ""),
 ] + tail(["'dd is safe to experiment with.' Swapped if/of destroys data.", "'rsync always copies everything.' It sends only changes.", "'Trailing slashes don't matter.' They change what's copied."],
          ("Dry-run first; verify with checksums after.", ""), ["rsync -a, -z, --delete, -n.", "dd for raw images.", "ddrescue for failing disks."],
          [("Which rsync option shows what would happen without copying?", ["-n", "-a", "-z", "-u"], 0,
            ["Correct.", "Archive mode.", "Compression.", "Skip newer files at destination."]),
           ("In dd, what does 'if' specify?", ["The input file or device", "The interface to use", "A conditional test", "The image format"], 0,
            ["Correct.", "Not a network tool.", "Not shell if.", "dd has no format option."]),
           ("How should a disk image be checked after creation?", ["Compare checksums such as sha256sum", "Open it in a text editor", "Run ls -l on it only", "Mount it read-write and edit it"], 0,
            ["Correct.", "Not meaningful for images.", "Size alone isn't proof.", "Changes the image."]),
           ("'rsync -a /data/ /mnt/backup/' copies:", ["The contents of /data into /mnt/backup", "The /data directory itself into /mnt/backup/data", "Only files changed today", "Only hidden files"], 0,
            ["Correct; trailing slash on the source.", "That's without the trailing slash.", "rsync isn't date-filtered.", "It copies everything."]),
           ("Which rsync option compresses data during transfer?", ["-z", "-c", "-x", "-l"], 0,
            ["Correct.", "Compares checksums.", "Stays on one filesystem.", "Copies symlinks as links."])], "Module 5 complete."))

LESSONS = [L1, L2, L3, L4]
