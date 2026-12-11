from lxlib import *

SRC = ["CompTIA Linux+ XK0-006 exam objectives (2.3, 2.4)", "procps-ng (ps, top), strace(1) and signal(7) man pages", "dnf(8), apt(8), update-alternatives(1) documentation"]
M = "m08"

L1 = mk(M, 1, ["2.3"], "Process states and monitoring", SRC,
 head("What's running, and how is it doing?", ["Every running program is a process with an ID, a parent, a state and resource use. Admins inspect them to find what's slow, stuck or misbehaving."],
      ("Expect process states and which tool shows what.", ""),
      ["Read process states and PID/PPID", "Use ps, top, htop, pstree and /proc", "Trace system calls with strace"],
      ("Classic: state Z = zombie; state D = uninterruptible I/O wait.", "")) + [
  S("concept", "Conceptual explanation", "States", [
    T(["Code", "State", "Meaning"], ["R", "Running", "On CPU or ready to run"], ["S", "Sleeping", "Waiting for an event"], ["D", "Uninterruptible sleep", "Usually waiting on I/O; can't be killed until it returns"], ["T", "Stopped", "Paused (Ctrl+Z or SIGSTOP)"],
      ["Z", "Zombie", "Exited; parent hasn't collected its status"]),
    C("must", "A zombie uses no CPU; fix it by restarting or fixing the parent.", "")], ""),
  S("technical", "Technical explanation", "Tools", [
    T(["Tool", "Shows"], ["ps aux / ps -ef", "Snapshot of processes"], ["top / htop / atop", "Live CPU and memory use"], ["pstree -p", "Parent-child tree"], ["pidstat, mpstat", "Per-process and per-CPU statistics"],
      ["/proc/<PID>/", "Status, open files, command line"], ["lsof -p <PID>", "Open files"], ["strace -p <PID>", "System calls"]),
    C("tip", "strace -f -e trace=open,openat shows which files a program tries to open.", "")], ""),
  S("example", "Real-world example", "App fails silently", [
    LOG("$ strace -f -e trace=openat ./app 2>&1 | grep ENOENT", "openat(AT_FDCWD, \"/etc/app/app.conf\", O_RDONLY) = -1 ENOENT (No such file or directory)", "-> config path wrong; create it or pass --config"),
    C("compare", "strace showed exactly which file was missing.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Several processes are stuck in state D and kill -9 has no effect. What is MOST likely?", ["They're waiting on I/O, for example a hung NFS mount", "They're zombies waiting for their parent", "They're paused by Ctrl+Z", "They're running at nice -20"], 0,
        ["Correct.", "Zombies show Z.", "Paused shows T.", "Priority doesn't block signals."], "Uninterruptible.",
        [("Which command shows each process's parent in a tree?", ["pstree -p", "mpstat -P ALL", "pidstat -u", "uptime"], 0,
          ["Correct.", "Per-CPU stats.", "Per-process CPU stats.", "Load averages."])])], ""),
 ] + tail(["'Zombies use CPU.' They don't.", "'kill -9 always works.' Not on D-state processes.", "'top is the only tool.' Use ps, pstree, /proc and strace too."],
          ("Look at state first; it tells you what kind of problem it is.", ""), ["R, S, D, T, Z.", "ps, top, htop, pstree, /proc, lsof.", "strace for system calls."],
          [("Which file shows a process's full command line?", ["/proc/<PID>/cmdline", "/proc/<PID>/maps", "/etc/<PID>.conf", "/var/run/<PID>"], 0,
            ["Correct.", "Memory mappings.", "Not a standard path.", "Not a standard path."]),
           ("What is a PPID?", ["The parent process's ID", "The process's priority ID", "A process's port ID", "The previous PID of a restarted process"], 0,
            ["Correct.", "Priority is nice/PRI.", "Not a concept.", "Not a concept."]),
           ("Which tool records system calls a process makes?", ["strace", "pidstat", "atop", "uptime"], 0,
            ["Correct.", "Statistics.", "Resource monitor.", "Load average."]),
           ("What does state T mean?", ["Stopped", "Terminated and reaped", "Thread", "Timer"], 0,
            ["Correct.", "Reaped processes disappear.", "Not a state code.", "Not a state code."]),
           ("Which command lists open files for PID 2041?", ["lsof -p 2041", "ps -o 2041", "find -pid 2041", "stat 2041"], 0,
            ["Correct.", "ps output options.", "find has no -pid.", "stat works on files."])]))

L2 = mk(M, 2, ["2.3"], "Signals, jobs and priority", SRC,
 head("Controlling running processes", ["Signals tell processes to stop, reload or end. Job control moves work between foreground and background, and nice values decide who gets CPU first."],
      ("Expect signal numbers, job commands and nice ranges.", ""),
      ["Send the right signal", "Use &, bg, fg, jobs, nohup", "Set priority with nice and renice; know process limits"],
      ("Classic: graceful stop = SIGTERM (15); force = SIGKILL (9); reload config = often SIGHUP (1).", "")) + [
  S("concept", "Conceptual explanation", "Signals", [
    T(["Signal", "Number", "Typical effect"], ["SIGHUP", "1", "Hang-up; many daemons reload config"], ["SIGINT", "2", "Interrupt (Ctrl+C)"], ["SIGKILL", "9", "Kill immediately; can't be caught"], ["SIGTERM", "15", "Polite termination (default for kill)"],
      ["SIGSTOP / SIGCONT", "19 / 18", "Pause / resume"]),
    C("must", "Try SIGTERM before SIGKILL so the program can clean up.", "")], ""),
  S("technical", "Technical explanation", "Jobs and priority", [
    UL("cmd & starts in the background; jobs lists jobs; fg %1 / bg %1 move them.", "Ctrl+Z suspends; Ctrl+C interrupts; Ctrl+D sends end-of-input.", "nohup cmd & keeps running after logout.",
       "nice values run from -20 (highest priority) to 19 (lowest); only root can raise priority.", "ulimit -n shows the open-file limit for the shell; /etc/security/limits.conf sets per-user limits."),
    C("tip", "pkill and killall target processes by name; pgrep shows which PIDs would match.", "")], ""),
  S("example", "Real-world example", "Too many open files", [
    LOG("$ journalctl -u app | tail -1", "app[2210]: accept(): Too many open files", "$ cat /proc/2210/limits | grep 'open files'", "Max open files  1024  1024", "-> set LimitNOFILE=65536 in the unit and restart"),
    C("compare", "The process limit, not the code, caused the failures.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which signal does 'kill <PID>' send by default?", ["SIGTERM (15)", "SIGKILL (9)", "SIGHUP (1)", "SIGSTOP (19)"], 0,
        ["Correct.", "Needs -9.", "Needs -1 or -HUP.", "Needs -STOP."], "Default is polite.",
        [("Which nice value gives a process the LOWEST priority?", ["19", "-20", "0", "-1"], 0,
          ["Correct.", "Highest priority.", "Default.", "Slightly higher than default."])])], ""),
 ] + tail(["'Higher nice means higher priority.' It means lower.", "'kill -9 is the first choice.' Try SIGTERM first.", "'Background jobs survive logout.' Use nohup or a service."],
          ("Use pgrep before pkill to see what will be hit.", ""), ["SIGHUP, SIGINT, SIGKILL, SIGTERM, SIGSTOP/SIGCONT.", "&, jobs, fg, bg, nohup, Ctrl+Z/C/D.", "nice/renice and limits."],
          [("Which command keeps a job running after the user logs out?", ["nohup ./job.sh &", "./job.sh & then exit", "fg ./job.sh", "jobs -r ./job.sh"], 0,
            ["Correct.", "May be killed by SIGHUP at logout.", "Brings to foreground.", "Lists running jobs."]),
           ("Which command lowers PID 900's priority to nice 10?", ["renice -n 10 -p 900", "nice -n 10 900", "kill -10 900", "ulimit -n 10 900"], 0,
            ["Correct.", "nice starts new commands.", "Sends signal 10.", "Sets file limits."]),
           ("Which key combination suspends the foreground job?", ["Ctrl+Z", "Ctrl+C", "Ctrl+D", "Ctrl+L"], 0,
            ["Correct.", "Interrupts.", "End of input.", "Clears the screen."]),
           ("Which signal can't be caught or ignored?", ["SIGKILL", "SIGTERM", "SIGHUP", "SIGINT"], 0,
            ["Correct.", "Can be handled.", "Can be handled.", "Can be handled."]),
           ("Where are per-user process limits usually configured?", ["/etc/security/limits.conf", "/etc/login.defs", "/etc/sysctl.conf only", "/proc/limits"], 0,
            ["Correct.", "Account defaults.", "Kernel parameters.", "Not a config file."])]))

L3 = mk(M, 3, ["2.4"], "Package managers and repositories", SRC,
 head("Installing software the safe way", ["Package managers install software with its dependencies from trusted, signed repositories. Knowing how to manage repos, keys and exclusions keeps servers stable and secure."],
      ("Expect dnf/apt commands, GPG signature issues and exclusions.", ""),
      ["Install, update and remove packages", "Manage repositories and GPG keys", "Exclude or hold packages"],
      ("Classic: never trust a repo by disabling gpgcheck; import and verify the right key.", "")) + [
  S("concept", "Conceptual explanation", "Families", [
    T(["Task", "RHEL family", "Debian family"], ["Install", "dnf install pkg", "apt install pkg"], ["Update all", "dnf upgrade", "apt update && apt upgrade"], ["Remove", "dnf remove pkg", "apt remove / purge pkg"],
      ["Search", "dnf search term", "apt search term"], ["Which package owns a file", "rpm -qf /path", "dpkg -S /path"], ["Hold / exclude", "exclude= in dnf.conf or versionlock", "apt-mark hold pkg"]),
    C("must", "apt update refreshes the package lists; apt upgrade installs updates.", "")], ""),
  S("technical", "Technical explanation", "Repositories and trust", [
    UL("RHEL repos live in /etc/yum.repos.d/*.repo; Debian repos in /etc/apt/sources.list(.d).", "Enable or disable: dnf config-manager --set-enabled/--set-disabled; edit sources for apt.",
       "GPG keys prove packages came from the vendor; import them from the vendor's verified source.", "Third-party repos add risk; limit them and pin or exclude where needed."),
    C("tip", "Building from source skips the package manager's tracking; prefer packages when available.", "")], ""),
  S("example", "Real-world example", "Signature error", [
    LOG("# dnf install agent", "Public key for agent-3.2.rpm is not installed", "# rpm --import https://vendor.example/keys/RPM-GPG-KEY-vendor", "# rpm -qi gpg-pubkey | grep -i vendor", "# dnf install agent   (succeeds)"),
    C("compare", "Import the vendor's key from its official site; don't set gpgcheck=0.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which command shows which installed package provides /usr/bin/ss on a RHEL-family system?", ["rpm -qf /usr/bin/ss", "dnf search /usr/bin/ss", "dpkg -S /usr/bin/ss", "apt-file list ss"], 0,
        ["Correct.", "Searches names and descriptions.", "Debian equivalent.", "Debian tool, different purpose."], "Query by file.",
        [("What does 'apt update' do?", ["Refreshes the package lists from repositories", "Installs every available package update", "Removes packages that are no longer needed", "Upgrades the system to the next release"], 0,
          ["Correct.", "That's apt upgrade.", "That's apt autoremove.", "That's do-release-upgrade."])])], ""),
 ] + tail(["'Disabling gpgcheck is a quick fix.' It removes trust.", "'apt update installs updates.' It refreshes lists.", "'More repos is better.' Each adds risk."],
          ("Keep repo lists short and keys verified.", ""), ["dnf/rpm vs. apt/dpkg.", "Repos, GPG keys, enabling/disabling.", "Exclusions, versionlock, apt-mark hold."],
          [("Where are dnf repository definitions stored?", ["/etc/yum.repos.d/", "/etc/apt/sources.list.d/", "/var/cache/dnf/repos", "/usr/share/repos"], 0,
            ["Correct.", "Debian family.", "Cache, not config.", "Not standard."]),
           ("Which command removes a package and its configuration files on Debian?", ["apt purge pkg", "apt remove pkg", "apt autoclean pkg", "dpkg -L pkg"], 0,
            ["Correct.", "Keeps config files.", "Cleans the cache.", "Lists files."]),
           ("Which command lists files installed by an RPM package?", ["rpm -ql pkg", "rpm -qf pkg", "rpm -e pkg", "rpm -V --list"], 0,
            ["Correct.", "Finds a file's owner.", "Erases the package.", "Verifies; not a list option."]),
           ("A third-party repo should only provide one package. What helps limit it?", ["Repository includepkgs or priority settings", "Disabling the main operating system repos", "Setting gpgcheck=0 for that one repository", "Running every dnf command with --nogpgcheck"], 0,
            ["Correct.", "Breaks OS updates.", "Removes trust.", "Removes trust."]),
           ("Which command prevents nginx from upgrading on Ubuntu?", ["apt-mark hold nginx", "apt remove nginx", "apt-mark auto nginx", "dpkg --purge nginx"], 0,
            ["Correct.", "Removes it.", "Marks as auto-installed.", "Purges it."])]))

L4 = mk(M, 4, ["2.4"], "Language packages and alternatives", SRC,
 head("Beyond the OS package manager", ["Applications often need Python, Node or Rust libraries from pip, npm or cargo. Mixing them with system packages carelessly breaks things; alternatives and sandboxed formats help."],
      ("Expect pip/npm/cargo use, update-alternatives and sandboxed apps.", ""),
      ["Install language packages safely", "Switch default versions with alternatives", "Recognise sandboxed packages"],
      ("Classic: two Java versions, set default = update-alternatives.", "")) + [
  S("concept", "Conceptual explanation", "Language package managers", [
    T(["Tool", "Ecosystem", "Safer practice"], ["pip", "Python", "Use a virtual environment, not system Python"], ["npm", "Node.js", "Install per project (node_modules)"], ["cargo", "Rust", "Builds and installs crates per user"]),
    C("must", "Avoid 'sudo pip install' into the system Python; it can break OS tools.", "")], ""),
  S("technical", "Technical explanation", "Alternatives and sandboxed apps", [
    UL("update-alternatives --config java lists and selects the default java.", "alternatives (RHEL) and update-alternatives (Debian) manage the same symlinks under /etc/alternatives.",
       "Flatpak, Snap and AppImage bundle apps with dependencies in sandboxes.", "Software configuration usually lives in /etc/<app>/ and should be backed up before upgrades."),
    C("tip", "Pin dependency versions (requirements.txt, package-lock.json) for repeatable installs.", "")], ""),
  S("example", "Real-world example", "Two Pythons, one app", [
    LOG("$ python3 -m venv /opt/report/.venv", "$ /opt/report/.venv/bin/pip install -r requirements.txt", "$ /opt/report/.venv/bin/python report.py", "-> system Python untouched; app has its own libraries"),
    C("compare", "The venv isolated the app's libraries from the OS.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Two JDKs are installed and the wrong one runs. Which command sets the default?", ["update-alternatives --config java", "ldconfig -p | grep java-21-openjdk", "dnf swap java-17-openjdk java-21-openjdk", "export JAVA_DEFAULT=java-21-openjdk"], 0,
        ["Correct.", "Lists library cache.", "Swaps packages, not defaults.", "Sets a meaningless variable."], "Default selection.",
        [("Why avoid 'sudo pip install' on a server?", ["It can overwrite libraries the OS depends on", "pip refuses to run with root privileges", "It installs Node packages instead of Python ones", "It changes the system's firewall settings"], 0,
          ["Correct.", "It can, which is the problem.", "pip is Python's.", "pip doesn't touch the firewall."])])], ""),
 ] + tail(["'pip and dnf manage the same files.' They can conflict.", "'Alternatives install software.' They choose defaults.", "'Snaps share system libraries.' They bundle their own."],
          ("Isolate app dependencies per project.", ""), ["pip, npm, cargo with isolation.", "update-alternatives / alternatives.", "Flatpak, Snap, AppImage."],
          [("Where do alternatives symlinks live?", ["/etc/alternatives/", "/usr/share/alternatives-cache", "/opt/alternatives", "/var/lib/defaults"], 0,
            ["Correct.", "Not standard.", "Not standard.", "Not standard."]),
           ("Which file pins Node.js dependency versions for repeatable installs?", ["package-lock.json", "requirements.txt", "Cargo.toml only", "Makefile"], 0,
            ["Correct.", "Python's equivalent.", "Declares deps; Cargo.lock pins them.", "Build rules."]),
           ("Which packaging format runs as a single executable file without installation?", ["AppImage", "RPM", "DEB", "Flatpak runtime"], 0,
            ["Correct.", "Installed via rpm/dnf.", "Installed via dpkg/apt.", "Needs Flatpak installed."]),
           ("Which tool installs Rust command-line programs?", ["cargo install", "npm install -g", "pip install --user", "apt-mark install"], 0,
            ["Correct.", "Node.", "Python.", "Not an install command."]),
           ("Before upgrading an application, what should be backed up?", ["Its configuration under /etc", "The /proc directory", "The /dev directory", "The kernel's dmesg buffer"], 0,
            ["Correct.", "Virtual; nothing to back up.", "Device files are recreated.", "Not configuration."])], "Module 8 complete."))

LESSONS = [L1, L2, L3, L4]
