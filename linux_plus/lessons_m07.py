from lxlib import *

SRC = ["CompTIA Linux+ XK0-006 exam objectives (2.1, 2.2)", "GNU coreutils and findutils manuals", "shadow-utils man pages: useradd(8), usermod(8), chage(1), passwd(1)"]
M = "m07"

L1 = mk(M, 1, ["2.1"], "Working with files and links", SRC,
 head("The daily file toolkit", ["Copying, moving, comparing and inspecting files are the most common admin tasks. Links add a twist: two names for one file, or a pointer to another path."],
      ("Expect: pick the utility, and hard vs. symbolic link behaviour.", ""),
      ["Use core file utilities", "Compare hard and symbolic links", "Inspect files with stat and file"],
      ("Classic: link across filesystems or to a directory = symbolic link.", "")) + [
  S("concept", "Conceptual explanation", "Hard vs. symbolic links", [
    T(["Property", "Hard link", "Symbolic link"], ["Points to", "The same inode", "A path name"], ["Across filesystems", "No", "Yes"], ["To directories", "No (normally)", "Yes"],
      ["If original is deleted", "Data remains while any link exists", "Link breaks (dangling)"], ["Create", "ln target link", "ln -s target link"]),
    C("must", "ls -li shows inode numbers; hard links share one.", "")], ""),
  S("technical", "Technical explanation", "Utilities", [
    T(["Command", "Use"], ["cp -a", "Copy keeping permissions, owners, times"], ["mv", "Move or rename"], ["rm -r / rmdir", "Remove trees / empty directories"], ["mkdir -p", "Create nested directories"],
      ["touch", "Create empty file or update timestamps"], ["stat", "Inode, size, permissions, times"], ["file", "Identify content type"], ["diff / sdiff", "Compare files"]),
    C("tip", "Use rm -i or check with ls before rm -r on important paths.", "")], ""),
  S("example", "Real-world example", "Versioned config with a symlink", [
    LOG("$ ls -l /opt/app", "current -> releases/2026-12-10", "releases/", "$ ln -sfn releases/2026-12-11 /opt/app/current   # switch version", "$ readlink /opt/app/current", "releases/2026-12-11"),
    C("compare", "Changing one symlink switches the release and makes rollback instant.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "The original file behind a symbolic link is deleted. What happens to the link?", ["It becomes a dangling link that no longer works", "It keeps the data like a hard link", "It's deleted automatically by the kernel", "It converts itself into a regular file"], 0,
        ["Correct.", "Only hard links keep the data.", "Links aren't removed automatically.", "No conversion happens."], "Path vs. inode.",
        [("Which command copies a directory tree keeping ownership and timestamps?", ["cp -a src/ dst/", "cp src dst", "mv -a src dst", "touch -a src dst"], 0,
          ["Correct.", "Not recursive; loses attributes.", "mv has no -a and moves rather than copies.", "Updates access times only."])])], ""),
 ] + tail(["'Hard links can cross filesystems.' They can't.", "'Deleting a hard link deletes the data.' Only when the last link goes.", "'file reads the extension.' It reads content."],
          ("Use ls -li to see link relationships.", ""), ["cp, mv, rm, mkdir, touch, stat, file, diff.", "Hard links share inodes; symlinks point to paths.", "ln and ln -s."],
          [("Which command shows a file's inode number?", ["ls -i", "file -i", "diff -i", "touch -i"], 0,
            ["Correct.", "Shows MIME type.", "Ignores case.", "Not an option."]),
           ("Which command creates /data/a/b/c including missing parents?", ["mkdir -p /data/a/b/c", "mkdir /data/a/b/c", "touch -p /data/a/b/c", "rmdir -p /data/a/b/c"], 0,
            ["Correct.", "Fails if parents are missing.", "touch makes files.", "Removes directories."]),
           ("Which command identifies whether a file is a script, image or binary?", ["file", "stat", "touch", "pwd"], 0,
            ["Correct.", "Metadata, not type.", "Timestamps.", "Current directory."]),
           ("Which command removes an empty directory only?", ["rmdir", "rm -rf", "unlink -r", "mv /dev/null"], 0,
            ["Correct.", "Removes anything, recursively.", "unlink removes single files.", "Not valid."]),
           ("Which command shows the target of a symbolic link?", ["readlink", "stat -L only", "lsof", "pwd -P"], 0,
            ["Correct.", "Follows the link; readlink shows the target path directly.", "Open files.", "Physical current directory."])]))

L2 = mk(M, 2, ["2.1"], "Device files and finding things", SRC,
 head("Finding the right file fast", ["Servers have hundreds of thousands of files. find and locate search by name, size, age and permissions; lsof shows which files processes are using; /dev holds files that represent hardware."],
      ("Expect find expressions, locate vs. find, and device types.", ""),
      ["Write find expressions by name, size, time and permission", "Use locate and lsof", "Identify block and character devices"],
      ("Classic: files modified in the last day = find -mtime -1; SUID files = find -perm -4000.", "")) + [
  S("concept", "Conceptual explanation", "find essentials", [
    T(["Expression", "Matches"], ["-name '*.log'", "Name pattern"], ["-size +100M", "Larger than 100 MB"], ["-mtime -1", "Modified within the last day"], ["-user alice", "Owned by alice"],
      ["-perm -4000", "SUID bit set"], ["-type f / d / l", "File / directory / link"], ["-exec cmd {} \\;", "Run a command on each match"]),
    C("must", "locate is fast but uses a database (updatedb); new files may not appear yet.", "")], ""),
  S("technical", "Technical explanation", "/dev and lsof", [
    UL("Block devices (b): disks and partitions, read in blocks.", "Character devices (c): terminals, serial ports, /dev/null, /dev/random.", "Special devices: /dev/null discards; /dev/zero gives zeros; /dev/urandom gives random bytes.",
       "lsof +D /data lists open files under a directory; lsof -i :443 shows who holds a port."),
    C("tip", "find ... -print0 | xargs -0 handles names with spaces safely.", "")], ""),
  S("example", "Real-world example", "Cleaning old logs", [
    LOG("# find /var/log/app -name '*.log' -mtime +30 -print", "# find /var/log/app -name '*.log' -mtime +30 -delete", "# find / -xdev -size +1G -type f 2>/dev/null | head"),
    C("compare", "Print first, then delete; -xdev keeps the search on one filesystem.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which command finds files over 500 MB under /home?", ["find /home -type f -size +500M", "locate -size +500M /home", "ls -S /home | head", "du -h /home --over 500M"], 0,
        ["Correct.", "locate searches names only.", "Lists only the top level, sorted.", "No such du option."], "Search by size.",
        [("A file created a minute ago doesn't show up with locate. Why?", ["The locate database hasn't been updated yet", "locate only searches /etc", "The file is a hard link", "locate needs root to see new files"], 0,
          ["Correct; run updatedb.", "It searches the whole indexed tree.", "Link type doesn't matter.", "Permissions aren't the issue here."])])], ""),
 ] + tail(["'locate is real-time.' It uses a periodic database.", "'/dev/null is a disk.' It's a character device that discards data.", "'find -delete is safe to run first.' Print first."],
          ("Always run find with -print before -delete or -exec rm.", ""), ["find by name, size, time, owner, permission, type.", "locate and updatedb.", "Block, character and special devices; lsof."],
          [("In 'ls -l /dev/tty1', the first character is 'c'. What is it?", ["A character device", "A block device", "A symbolic link", "A named pipe"], 0,
            ["Correct.", "Would show 'b'.", "Would show 'l'.", "Would show 'p'."]),
           ("Which command updates the database used by locate?", ["updatedb", "mandb", "depmod", "ldconfig"], 0,
            ["Correct.", "Manual page index.", "Module dependencies.", "Library cache."]),
           ("Which find option runs a command on each result?", ["-exec", "-print", "-name", "-xdev"], 0,
            ["Correct.", "Prints results.", "Matches names.", "Stays on one filesystem."]),
           ("Which device returns endless zero bytes?", ["/dev/zero", "/dev/null", "/dev/random", "/dev/sda"], 0,
            ["Correct.", "Discards writes; reads return nothing.", "Random bytes.", "A disk."]),
           ("Which command shows which process holds TCP port 443 open?", ["lsof -i :443", "find -port 443", "stat :443", "file :443"], 0,
            ["Correct (ss -tlnp works too).", "find searches files.", "Not for ports.", "Not for ports."])]))

L3 = mk(M, 3, ["2.2"], "Creating and modifying accounts", SRC,
 head("Managing who can log in", ["Accounts and groups control who can do what. Creating them consistently, with the right shell, home directory and group memberships, prevents access problems later."],
      ("Expect useradd/usermod options and the files they change.", ""),
      ["Create users and groups", "Modify memberships without removing existing ones", "Know the account files"],
      ("Classic: add to a group without losing others = usermod -aG.", "")) + [
  S("concept", "Conceptual explanation", "Commands", [
    T(["Task", "Command"], ["Create user with home and shell", "useradd -m -s /bin/bash maria (adduser on Debian is interactive)"], ["Create group", "groupadd devops"], ["Add to supplementary group", "usermod -aG devops maria"],
      ["Change primary group", "usermod -g devops maria"], ["Change shell", "chsh -s /bin/zsh maria or usermod -s"], ["Rename group", "groupmod -n newname oldname"], ["Delete user and home", "userdel -r maria"]),
    C("must", "usermod -G without -a replaces all supplementary groups.", "")], ""),
  S("technical", "Technical explanation", "Account files", [
    T(["File", "Holds"], ["/etc/passwd", "User name, UID, GID, home, shell"], ["/etc/shadow", "Password hashes and ageing (root only)"], ["/etc/group", "Groups and members"], ["/etc/skel", "Template files for new homes"],
      ["/etc/login.defs", "Defaults such as UID ranges and password ageing"]),
    C("tip", "getent passwd maria shows the account even if it comes from LDAP or SSSD.", "")], ""),
  S("example", "Real-world example", "Onboarding a developer", [
    LOG("# useradd -m -s /bin/bash -c 'Maria Lopez' maria", "# passwd maria", "# usermod -aG devops,docker maria", "# id maria", "uid=1005(maria) gid=1005(maria) groups=1005(maria),1010(devops),980(docker)"),
    C("compare", "id confirms groups; new memberships apply at the user's next login.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which command adds bob to the 'web' group while keeping his existing groups?", ["usermod -aG web bob", "usermod -G web bob", "groupadd web bob", "useradd -G web bob"], 0,
        ["Correct.", "Replaces all supplementary groups.", "Creates a group.", "Creates a new user."], "Append.",
        [("Which file stores password hashes?", ["/etc/shadow", "/etc/passwd", "/etc/group", "/etc/login.defs"], 0,
          ["Correct.", "Holds an 'x' placeholder today.", "Groups.", "Defaults."])])], ""),
 ] + tail(["'usermod -G adds a group.' It replaces the list.", "'Passwords live in /etc/passwd.' Hashes are in /etc/shadow.", "'Group changes apply instantly to sessions.' Log in again."],
          ("Confirm with id after every membership change.", ""), ["useradd, groupadd, usermod -aG, chsh, groupmod, userdel -r.", "passwd, shadow, group, skel, login.defs.", "getent for directory-backed accounts."],
          [("Which command deletes a user and their home directory?", ["userdel -r maria", "usermod -d maria", "deluser --keep maria", "passwd -d maria"], 0,
            ["Correct.", "Changes the home path.", "Keeps the home.", "Removes the password only."]),
           ("Where are default UID ranges defined?", ["/etc/login.defs", "/etc/skel", "/etc/shells", "/etc/hosts"], 0,
            ["Correct.", "Home templates.", "Allowed shells.", "Host names."]),
           ("Which command shows a user's account even when it comes from LDAP?", ["getent passwd alice", "grep alice /etc/passwd", "cat /etc/shadow | grep alice", "ls /home/alice"], 0,
            ["Correct.", "Local file only.", "Local file only, and root-only.", "A home folder doesn't prove an account."]),
           ("Which command renames the group 'dev' to 'engineering'?", ["groupmod -n engineering dev", "groupadd -r dev engineering", "usermod -g engineering dev", "chgrp engineering dev"], 0,
            ["Correct.", "Creates a system group.", "Changes a user's primary group.", "Changes file group ownership."]),
           ("Which command changes a user's login shell?", ["chsh -s /bin/zsh alice", "chage -s /bin/zsh alice", "passwd -s /bin/zsh alice", "usermod -G zsh alice"], 0,
            ["Correct.", "chage handles password ageing.", "passwd -S shows status.", "Changes groups."])]))

L4 = mk(M, 4, ["2.2"], "Locking, expiry and account information", SRC,
 head("Controlling account lifetime", ["Contractors leave, passwords age, and accounts get compromised. Locking, expiring and reviewing accounts keeps access tidy."],
      ("Expect chage, passwd -l, usermod -L and who/last questions.", ""),
      ["Lock and unlock accounts", "Set password and account expiry", "Review who is logged in and recent logins"],
      ("Classic: account must stop working on a date = chage -E.", "")) + [
  S("concept", "Conceptual explanation", "Locking and expiry", [
    T(["Task", "Command"], ["Lock password", "passwd -l user or usermod -L user"], ["Unlock", "passwd -u user or usermod -U user"], ["Account expiry date", "chage -E 2027-03-31 user"], ["Max password age", "chage -M 90 user"],
      ["Force change at next login", "chage -d 0 user"], ["Show ageing", "chage -l user"]),
    C("must", "Locking the password doesn't block SSH key logins; also expire the account or set nologin.", "")], ""),
  S("technical", "Technical explanation", "Who's on the system", [
    T(["Command", "Shows"], ["whoami", "Current user"], ["who / w", "Logged-in users (w adds what they're running)"], ["last", "Login history"], ["lastlog", "Last login per account"], ["id / groups", "Identity and groups"]),
    C("tip", "Review lastlog for accounts that never or rarely log in; they're candidates for removal.", "")], ""),
  S("example", "Real-world example", "A contractor leaves", [
    LOG("# chage -E 0 contractor        # expire now", "# usermod -s /sbin/nologin contractor", "# pkill -KILL -u contractor   # end active sessions", "# chage -l contractor | grep 'Account expires'", "Account expires : Jan 01, 1970"),
    C("compare", "Expiry blocks all logins, including SSH keys; nologin adds a second barrier.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A user's password is locked with passwd -l, but they still log in with an SSH key. What else should be done?", ["Expire the account with chage -E", "Run passwd -l a second time", "Delete the user's .bashrc", "Change the user's primary group"], 0,
        ["Correct.", "Locking twice changes nothing.", "Doesn't affect authentication.", "Doesn't affect authentication."], "Keys bypass passwords.",
        [("Which command shows who is logged in and what they're running?", ["w", "id", "last -x", "chage -l"], 0,
          ["Correct.", "Identity only.", "History, including shutdowns.", "Password ageing."])])], ""),
 ] + tail(["'Locking a password blocks every login.' Keys still work.", "'last shows current sessions only.' It shows history.", "'Expired passwords delete accounts.' They block logins only."],
          ("Offboard with expiry, nologin and session termination.", ""), ["passwd -l/-u, usermod -L/-U.", "chage -E, -M, -d 0, -l.", "who, w, last, lastlog, id."],
          [("Which command forces a user to change password at next login?", ["chage -d 0 user", "chage -E 0 user", "passwd -l user", "usermod -L user"], 0,
            ["Correct.", "Expires the whole account.", "Locks the password.", "Locks the password."]),
           ("Which command shows the last login time for every account?", ["lastlog", "whoami", "groups", "w -s"], 0,
            ["Correct.", "Current user.", "Group list.", "Short format of current sessions."]),
           ("Which command sets passwords to expire every 90 days for user ana?", ["chage -M 90 ana", "chage -E 90 ana", "passwd -x 90 -l ana", "usermod -e 90 ana"], 0,
            ["Correct.", "Sets an account expiry date, not age.", "Also locks the account.", "Expects a date, not days."]),
           ("Which command unlocks a locked password?", ["passwd -u user", "passwd -d user", "chage -u user", "usermod -G user"], 0,
            ["Correct.", "Deletes the password.", "Not a chage option.", "Changes groups."]),
           ("Why set a departing user's shell to /sbin/nologin?", ["It blocks interactive logins as an extra barrier", "It deletes all of the user's files immediately", "It moves the home directory into /var/archive", "It removes the user from every supplementary group"], 0,
            ["Correct.", "Files stay.", "Home stays.", "Groups stay."])], "Module 7 complete."))

LESSONS = [L1, L2, L3, L4]
