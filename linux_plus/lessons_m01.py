from lxlib import *

SRC = ["CompTIA Linux+ XK0-006 exam objectives (1.1)", "Filesystem Hierarchy Standard 3.0 (Linux Foundation)", "GNU GRUB manual; systemd bootup(7) man page"]
M = "m01"; O = ["1.1"]

L1 = mk(M, 1, O, "The boot process: firmware to systemd", SRC,
 head("What happens when you press the power button", ["A Linux server goes through a chain of steps before you can log in: firmware, bootloader, kernel, initramfs, then systemd. When boot fails, knowing the chain tells you where to look."],
      ("Expect: 'the server stops at X; what is the problem or the next step?'", ""),
      ["Describe each stage from firmware to login", "Explain the roles of GRUB, the kernel, initrd/initramfs and systemd", "Recognise PXE network booting"],
      ("Classic: new kernel can't find the root disk = initramfs missing a driver; fix by booting the old kernel and rebuilding.", "")) + [
  S("concept", "Conceptual explanation", "The boot chain", [
    T(["Stage", "What it does"], ["Firmware (UEFI or BIOS)", "Tests hardware and finds a bootloader"], ["Bootloader (GRUB2)", "Shows the menu, loads the kernel and initramfs with parameters"],
      ["Kernel", "Starts, detects hardware, mounts the initramfs"], ["initramfs (initrd)", "Loads drivers needed to find and mount the real root filesystem"],
      ["systemd (PID 1)", "Mounts filesystems and starts services up to the default target"]),
    C("must", "PXE replaces the local disk stage: firmware gets an address by DHCP and downloads a bootloader over the network.", "")], ""),
  S("technical", "Technical explanation", "Where things are configured", [
    T(["Item", "Location or command"], ["Kernel parameters (persistent)", "GRUB_CMDLINE_LINUX in /etc/default/grub, then grub2-mkconfig or update-grub"],
      ["One-time parameters", "Press e at the GRUB menu and edit the kernel line"], ["Rebuild initramfs", "dracut -f (RHEL family) or update-initramfs -u (Debian family)"],
      ["Default target", "systemctl get-default / set-default multi-user.target"]),
    C("tip", "Keep at least one older kernel installed so you can boot it if an update fails.", "")], ""),
  S("example", "Real-world example", "The update that wouldn't boot", [
    LOG(["Kernel panic - not syncing: VFS: Unable to mount root fs on unknown-block(0,0)", "-> reboot, choose previous kernel in GRUB menu", "# dracut -f --kver 6.8.0-45.el9.x86_64", "# reboot   (new kernel now boots)"]),
    C("compare", "The kernel loaded, so GRUB was fine; it couldn't mount root, which points at the initramfs.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A server shows the GRUB menu, loads the kernel, then panics because it can't mount the root filesystem. Which stage MOST likely failed?", ["The initramfs lacked a needed driver", "The firmware failed its power-on test", "systemd failed to start the SSH service", "The bootloader couldn't find any kernels"], 0,
        ["Correct. The initramfs provides root-disk drivers.", "Firmware worked; GRUB appeared.", "systemd hadn't started yet.", "GRUB found and loaded a kernel."], "How far did it get?",
        [("Where should a kernel parameter be set so it applies on every boot?", ["GRUB_CMDLINE_LINUX in /etc/default/grub", "Pressing e at the GRUB menu on each boot", "A new line added to /etc/hostname", "An export in the root user's ~/.profile"], 0,
          ["Correct; then regenerate grub.cfg.", "That edit lasts one boot only.", "Holds only the system name.", "Read after login, far too late."])])], ""),
 ] + tail(["'GRUB loads services.' systemd does.", "'initrd is optional on every server.' Many need it to reach the root disk.", "'Editing grub.cfg directly is fine.' It's regenerated; edit /etc/default/grub."],
          ("When boot fails, note the last thing that worked; the next stage is your suspect.", ""), ["Firmware → GRUB → kernel → initramfs → systemd.", "Persistent kernel parameters in /etc/default/grub.", "Rebuild initramfs with dracut or update-initramfs."],
          [("Which program is PID 1 on modern Linux distributions?", ["systemd", "GRUB", "dracut", "udev only"], 0,
            ["Correct.", "GRUB exits once the kernel starts.", "dracut builds initramfs images.", "udev manages devices under systemd."]),
           ("Servers must boot an installer from the network. Which technology is used?", ["PXE", "LUKS", "VirtIO", "SELinux"], 0,
            ["Correct.", "Disk encryption.", "Paravirtual drivers.", "Mandatory access control."]),
           ("Which command rebuilds the initramfs on a RHEL-family system?", ["dracut -f", "grub2-install", "depmod -a", "systemctl daemon-reload"], 0,
            ["Correct.", "Reinstalls the bootloader.", "Rebuilds module dependency lists.", "Reloads unit files."]),
           ("After changing /etc/default/grub, what must happen next?", ["Regenerate grub.cfg (grub2-mkconfig or update-grub)", "Reboot twice so GRUB picks up the change", "Run dracut to copy the settings into initramfs", "Nothing, because GRUB reads that file directly"], 0,
            ["Correct.", "Rebooting alone won't apply it.", "initramfs doesn't hold GRUB settings.", "GRUB reads grub.cfg, not /etc/default/grub."]),
           ("Which target boots a server to a text console with networking but no desktop?", ["multi-user.target", "graphical.target", "rescue.target", "emergency.target"], 0,
            ["Correct.", "Adds the desktop.", "Single-user maintenance.", "Minimal shell, root mounted read-only."])]))

L2 = mk(M, 2, O, "The Filesystem Hierarchy Standard", SRC,
 head("Everything has a place", ["Linux keeps programs, configuration, logs and user data in predictable directories. Knowing the layout makes you faster at finding problems and safer when cleaning up."],
      ("Expect: 'where should this file go?' or 'which directory holds X?'", ""),
      ["Identify the purpose of the main FHS directories", "Distinguish virtual from real filesystems", "Choose the right location for files"],
      ("Classic: logs = /var/log; configuration = /etc; kernel and bootloader files = /boot.", "")) + [
  S("concept", "Conceptual explanation", "Key directories", [
    T(["Directory", "Holds"], ["/etc", "System configuration files"], ["/var", "Variable data: logs, spools, caches, databases"], ["/home", "Users' personal files"], ["/boot", "Kernels, initramfs and bootloader files"],
      ["/usr", "Installed programs and libraries (mostly read-only)"], ["/bin, /sbin, /lib", "Essential commands and libraries (often links into /usr today)"], ["/tmp", "Temporary files, often cleared at boot"],
      ["/dev", "Device files"], ["/proc", "Virtual view of processes and kernel state"]),
    C("must", "/proc (and /sys) aren't on disk; the kernel generates them.", "")], ""),
  S("technical", "Technical explanation", "Useful facts", [
    UL("cat /proc/cpuinfo and /proc/meminfo show hardware and memory details.", "/proc/<PID>/ holds information about one process.", "/var filling up is a common cause of outages; logs and caches grow there.",
       "Third-party software often installs under /opt; site data for services under /srv."),
    C("tip", "Before deleting anything under /var, check what it is with du and lsof.", "")], ""),
  S("example", "Real-world example", "Disk full on a web server", [
    LOG(["$ df -h /", "/dev/mapper/root  50G  50G  0  100% /", "$ sudo du -sh /var/* | sort -h | tail -3", "1.1G /var/cache", "2.4G /var/lib", "41G  /var/log", "-> an app logged in debug mode; rotate and compress logs, fix the log level"]),
    C("compare", "FHS knowledge told us /var was the likely culprit.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Where should a new application's configuration file be placed?", ["/etc", "/var/log", "/tmp", "/proc"], 0,
        ["Correct.", "For logs, not configuration.", "Cleared regularly; not persistent.", "A virtual filesystem generated by the kernel."], "Configuration lives where?",
        [("Which directory is a virtual filesystem showing process and kernel information?", ["/proc", "/opt", "/srv", "/home"], 0,
          ["Correct.", "Add-on software.", "Service data.", "User files."])])], ""),
 ] + tail(["'/tmp is safe for permanent data.' It's cleared.", "'/proc files use disk space.' They're generated in memory.", "'/usr holds user home folders.' That's /home."],
          ("Know the big four for troubleshooting: /etc, /var, /boot, /proc.", ""), ["/etc config, /var variable data, /boot kernels, /home users.", "/proc and /sys are virtual."],
          [("Which directory holds kernels and the initramfs?", ["/boot", "/lib/modules only", "/etc/kernel", "/usr/src"], 0,
            ["Correct.", "Holds modules, not kernels.", "Not the standard location.", "Source code, if installed."]),
           ("Where do mail and print spools usually live?", ["/var/spool", "/etc/spool", "/usr/spool", "/home/spool"], 0,
            ["Correct.", "Configuration area.", "Not standard on modern systems.", "User files."]),
           ("A vendor's self-contained application package installs into which directory by convention?", ["/opt", "/proc", "/dev", "/boot"], 0,
            ["Correct.", "Virtual.", "Device files.", "Kernels and bootloader."]),
           ("Which file shows the CPU model and core count?", ["/proc/cpuinfo", "/etc/cpu.conf", "/var/log/cpu", "/boot/cpu"], 0,
            ["Correct.", "Doesn't exist by default.", "Doesn't exist by default.", "Doesn't exist."]),
           ("Which directory contains device files such as sda and tty?", ["/dev", "/sys/block only", "/mnt", "/media"], 0,
            ["Correct.", "Shows device attributes, not device files.", "Temporary mounts.", "Removable media mounts."])]))

L3 = mk(M, 3, O, "Architectures and distributions", SRC,
 head("Not every Linux is the same", ["Packages are built for specific CPU architectures, and distributions differ in package formats, release cycles and tools. Picking the right image and package matters."],
      ("Expect architecture names and distribution family differences.", ""),
      ["Identify x86_64, AArch64 and RISC-V", "Compare RPM-based and Debian-based distributions", "Check a system's architecture and release"],
      ("Classic: Arm cloud instance = aarch64/arm64 packages.", "")) + [
  S("concept", "Conceptual explanation", "Architectures", [
    T(["Name", "Also called", "Typical use"], ["x86_64", "AMD64, x64", "Most servers and PCs"], ["AArch64", "arm64", "Arm servers, cloud instances, Raspberry Pi 4+"], ["RISC-V", "riscv64", "Open instruction set; embedded and emerging servers"], ["x86 (i686)", "32-bit", "Legacy systems"]),
    C("must", "A binary built for one architecture won't run on another without emulation.", "")], ""),
  S("technical", "Technical explanation", "Distribution families", [
    T(["Family", "Examples", "Package tools"], ["RPM-based", "RHEL, Rocky, AlmaLinux, Fedora", "rpm, dnf"], ["Debian-based", "Debian, Ubuntu", "dpkg, apt"], ["SUSE", "SLES, openSUSE", "rpm, zypper"]),
    UL("uname -m shows the architecture.", "cat /etc/os-release shows the distribution and version.", "hostnamectl shows both, plus the kernel."),
    C("tip", "Enterprise distributions favour long support lifecycles; rolling releases update continuously.", "")], ""),
  S("example", "Real-world example", "Wrong package, wrong CPU", [
    LOG(["$ ./agent", "-bash: ./agent: cannot execute binary file: Exec format error", "$ uname -m", "aarch64", "$ file agent", "agent: ELF 64-bit LSB executable, x86-64", "-> download the arm64 build"]),
    C("compare", "'Exec format error' usually means an architecture mismatch.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A binary fails with 'Exec format error' on a new cloud server. uname -m shows aarch64. What is the MOST likely cause?", ["The binary was built for x86_64", "The binary needs a newer glibc", "The file isn't executable (chmod)", "The disk is mounted read-only"], 0,
        ["Correct. Architecture mismatch.", "That gives a library error instead.", "That gives 'Permission denied'.", "That affects writes, not execution format."], "What does uname say?",
        [("Which command shows the distribution name and version?", ["cat /etc/os-release", "uname -m", "lscpu --version", "dmesg | head"], 0,
          ["Correct.", "Shows architecture only.", "Shows the tool's version.", "Kernel messages, not distribution."])])], ""),
 ] + tail(["'arm64 and x86_64 binaries are interchangeable.' They aren't.", "'All distributions use apt.' RPM-based ones use dnf.", "'uname shows the distribution.' It shows kernel and architecture."],
          ("Check uname -m before downloading agents or binaries.", ""), ["x86_64, AArch64, RISC-V.", "RPM vs. Debian families.", "uname -m, /etc/os-release, hostnamectl."],
          [("Which package manager is used on Rocky Linux?", ["dnf", "apt", "zypper", "pacman"], 0,
            ["Correct.", "Debian/Ubuntu.", "SUSE.", "Arch Linux."]),
           ("Another name for x86_64 is:", ["AMD64", "AArch64", "riscv64", "i386"], 0,
            ["Correct.", "64-bit Arm.", "RISC-V.", "32-bit x86."]),
           ("Which tool shows the hostname, OS and kernel together?", ["hostnamectl", "lsusb", "blkid", "nproc"], 0,
            ["Correct.", "USB devices.", "Block device IDs.", "CPU count only."]),
           ("Which architecture is an open, royalty-free instruction set?", ["RISC-V", "x86_64", "AArch64", "i686"], 0,
            ["Correct.", "Licensed x86 architecture.", "Licensed Arm architecture.", "32-bit x86."]),
           ("Ubuntu packages use which format?", [".deb", ".rpm", ".apk only", ".msi"], 0,
            ["Correct.", "RPM-based distributions.", "Alpine or Android.", "Windows installers."])], "Module 1 complete."))

LESSONS = [L1, L2, L3]
