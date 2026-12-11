from lxlib import *

SRC = ["CompTIA Linux+ XK0-006 exam objectives (1.2)", "modprobe(8), lsmod(8), dmesg(1) and dmidecode(8) man pages", "dracut(8) and mkinitrd documentation"]
M = "m02"; O = ["1.2"]

L1 = mk(M, 1, O, "Kernel modules", SRC,
 head("Drivers you can load and unload", ["Most Linux drivers are kernel modules: pieces of code the kernel loads when hardware or features need them. Admins list, inspect, load, unload and block modules when hardware misbehaves."],
      ("Expect: pick the module command for a task.", ""),
      ["List and inspect loaded modules", "Load and remove modules with dependencies", "Block a module from loading"],
      ("Classic: load a module and its dependencies = modprobe; list loaded = lsmod; details = modinfo.", "")) + [
  S("concept", "Conceptual explanation", "The module toolkit", [
    T(["Command", "Purpose"], ["lsmod", "List loaded modules and what uses them"], ["modinfo <mod>", "Show a module's description, parameters, version and file"], ["modprobe <mod>", "Load a module and its dependencies"],
      ["modprobe -r <mod>", "Remove a module and unused dependencies"], ["insmod <file.ko>", "Load one module file, no dependency handling"], ["rmmod <mod>", "Remove one module"], ["depmod", "Rebuild the module dependency map"]),
    C("must", "Prefer modprobe over insmod/rmmod: it handles dependencies.", "")], ""),
  S("technical", "Technical explanation", "Persistent settings", [
    UL("Load at boot: list the module in /etc/modules-load.d/<name>.conf.", "Set options: 'options <mod> <param>=<value>' in /etc/modprobe.d/<name>.conf.",
       "Block a module: 'blacklist <mod>' in /etc/modprobe.d/ (and rebuild initramfs if it loads early).", "Modules live under /lib/modules/$(uname -r)/."),
    C("tip", "After changing modprobe.d for a driver used at boot, rebuild the initramfs.", "")], ""),
  S("example", "Real-world example", "A flaky Wi-Fi driver", [
    LOG("$ lsmod | grep iwl", "iwlmvm   585728  0", "iwlwifi  495616  1 iwlmvm", "$ modinfo iwlwifi | grep -i parm", "parm: power_save:enable WiFi power management (bool)",
        "$ echo 'options iwlwifi power_save=0' | sudo tee /etc/modprobe.d/iwlwifi.conf", "$ sudo modprobe -r iwlmvm iwlwifi && sudo modprobe iwlwifi"),
    C("compare", "modinfo found the parameter; modprobe.d made it persistent; reloading applied it now.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A faulty third-party driver must never load automatically. What is the BEST approach?", ["Blacklist it in /etc/modprobe.d/", "Run rmmod on it after every boot", "Delete it with rm from /lib/modules", "List it in /etc/modules-load.d/"], 0,
        ["Correct. Rebuild initramfs if it loads early.", "Manual and easily forgotten.", "Package updates can restore it; risky.", "That loads it at boot instead."], "Persistent and clean.",
        [("Which command shows a module's available parameters?", ["modinfo", "lsmod", "depmod", "rmmod"], 0,
          ["Correct.", "Lists loaded modules only.", "Builds the dependency map.", "Unloads a module."])])], ""),
 ] + tail(["'insmod handles dependencies.' modprobe does.", "'Deleting .ko files is a clean block.' Blacklist instead.", "'Module options apply immediately.' Reload the module or reboot."],
          ("Use modinfo before changing parameters; it shows what exists.", ""), ["lsmod, modinfo, modprobe (-r), insmod, rmmod, depmod.", "/etc/modprobe.d for options and blacklists.", "/etc/modules-load.d to load at boot."],
          [("Which directory holds modules for the running kernel?", ["/lib/modules/$(uname -r)", "/boot/modules", "/etc/modules.d", "/usr/src/kernels"], 0,
            ["Correct.", "Not standard.", "Configuration lists, not module files.", "Kernel source or headers."]),
           ("Which command unloads a module along with unused dependencies?", ["modprobe -r", "insmod -r", "depmod -r", "lsmod -r"], 0,
            ["Correct.", "insmod only loads.", "depmod builds maps.", "lsmod only lists."]),
           ("A module must load at every boot. Where should it be listed?", ["/etc/modules-load.d/<name>.conf", "/etc/modprobe.d/blacklist.conf", "/etc/fstab", "~/.bashrc"], 0,
            ["Correct.", "That blocks modules.", "That mounts filesystems.", "Runs at login, too late and per-user."]),
           ("After installing a new module file manually, which command updates dependency information?", ["depmod -a", "lsmod -a", "modinfo -a", "rmmod -a"], 0,
            ["Correct.", "Lists modules.", "Shows details.", "Removes modules."]),
           ("Why rebuild the initramfs after blacklisting a storage driver?", ["The old initramfs may still load it early in boot", "Blacklists only take effect inside the initramfs", "dracut physically deletes blacklisted modules", "The kernel ignores /etc until the image is rebuilt"], 0,
            ["Correct.", "They apply later too.", "It includes or excludes; it doesn't delete files.", "The kernel reads /etc via userspace normally."])]))

L2 = mk(M, 2, O, "Hardware inventory tools", SRC,
 head("What's in this box?", ["Before ordering parts or troubleshooting a driver, you need to know exactly what hardware the server has. Linux has a tool for every bus and component."],
      ("Expect: pick the tool that shows a specific hardware detail.", ""),
      ["Choose tools for PCI, USB, CPU, memory and firmware details", "Read kernel device messages", "Use IPMI for out-of-band hardware information"],
      ("Classic: BIOS version and serial number = dmidecode; PCI devices = lspci; kernel detection messages = dmesg.", "")) + [
  S("concept", "Conceptual explanation", "Tool by component", [
    T(["Tool", "Shows"], ["lspci (-k)", "PCI devices (and bound drivers with -k)"], ["lsusb", "USB devices"], ["lscpu", "CPU model, cores, threads, virtualization flags"], ["lsmem", "Memory blocks and ranges"],
      ["lshw", "Detailed hardware tree"], ["dmidecode", "Firmware tables: BIOS, serial, memory slots"], ["dmesg", "Kernel messages about device detection and errors"], ["lm_sensors (sensors)", "Temperatures, fans, voltages"], ["ipmitool", "BMC data over IPMI: sensors, power, event log"]),
    C("must", "lspci -k is the quickest way to see which driver a card is using.", "")], ""),
  S("technical", "Technical explanation", "Reading dmesg", [
    UL("dmesg -T shows human-readable timestamps.", "dmesg | grep -i error surfaces hardware faults.", "journalctl -k shows the same kernel messages from the journal.",
       "Look for I/O errors, link resets and firmware load failures."),
    C("tip", "ipmitool can read sensors and power-cycle a server even when the OS is down.", "")], ""),
  S("example", "Real-world example", "Which NIC driver?", [
    LOG("$ lspci -k | grep -A3 -i ethernet", "3b:00.0 Ethernet controller: Intel Corporation Ethernet Controller X710", "        Kernel driver in use: i40e", "        Kernel modules: i40e",
        "$ dmesg -T | grep i40e | tail -2", "[Wed Dec 10 09:14:02] i40e 0000:3b:00.0: NIC Link is Up, 10 Gbps Full Duplex"),
    C("compare", "lspci named the card and driver; dmesg confirmed the link.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Support needs the server's serial number and BIOS version without a site visit. Which tool provides both?", ["dmidecode", "lsusb", "lsmem", "lscpu"], 0,
        ["Correct. Reads SMBIOS/DMI tables.", "USB devices only.", "Memory ranges only.", "CPU details only."], "Firmware tables.",
        [("Which tool shows whether the CPU supports hardware virtualization?", ["lscpu", "lsusb", "dmesg -c", "ipmitool chassis"], 0,
          ["Correct. Look for VT-x or AMD-V flags.", "USB devices.", "Clears the kernel buffer.", "Chassis power status."])])], ""),
 ] + tail(["'dmesg only shows boot messages.' It shows ongoing kernel events too.", "'lsusb shows PCI cards.' Use lspci.", "'IPMI needs the OS running.' It uses the BMC."],
          ("Start with lspci -k or lsusb, then dmesg for errors.", ""), ["lspci, lsusb, lscpu, lsmem, lshw, dmidecode.", "dmesg/journalctl -k for kernel messages.", "sensors and ipmitool for health."],
          [("Which tool reads temperatures and fan speeds after setup?", ["sensors (lm_sensors)", "lsblk", "dracut", "lsof"], 0,
            ["Correct.", "Block devices.", "Builds initramfs.", "Open files."]),
           ("Which command shows kernel messages with readable timestamps?", ["dmesg -T", "dmesg -c", "lsmod -T", "lshw -T"], 0,
            ["Correct.", "Clears the buffer.", "No such option.", "No such option."]),
           ("Which tool can power-cycle a hung server through its BMC?", ["ipmitool", "lspci", "modprobe", "nvtop"], 0,
            ["Correct.", "Lists PCI devices.", "Loads modules.", "GPU monitor."]),
           ("Which option makes lspci show the kernel driver in use?", ["-k", "-t", "-v only", "-n"], 0,
            ["Correct.", "Tree view.", "Verbose details; -k is the driver view.", "Numeric IDs."]),
           ("Which tool gives the most complete hardware tree?", ["lshw", "lsmem", "lsusb", "uname"], 0,
            ["Correct.", "Memory only.", "USB only.", "Kernel and architecture only."])]))

L3 = mk(M, 3, O, "initrd and custom hardware", SRC,
 head("Early boot drivers and special hardware", ["The initramfs holds the drivers needed before the root filesystem is mounted. Servers with special storage, GPUs or embedded hardware often need it rebuilt or tuned."],
      ("Expect: initramfs rebuild scenarios and GPU or embedded use cases.", ""),
      ["Rebuild the initramfs with dracut or mkinitrd", "Know when a rebuild is needed", "Recognise GPU and embedded system use cases"],
      ("Classic: new storage controller driver needed at boot = add to initramfs and rebuild.", "")) + [
  S("concept", "Conceptual explanation", "When to rebuild", [
    UL("After adding a storage or RAID controller driver needed to mount root.", "After changing module options or blacklists for early-boot drivers.", "After moving root onto LVM, RAID or encryption (LUKS).",
       "Kernel updates normally rebuild it automatically."),
    C("must", "dracut -f overwrites the current initramfs; keep an older kernel entry as a fallback.", "")], ""),
  S("technical", "Technical explanation", "Commands", [
    T(["Task", "Command"], ["Rebuild for running kernel (RHEL family)", "dracut -f"], ["Rebuild for a specific kernel", "dracut -f --kver <version>"], ["Debian/Ubuntu equivalent", "update-initramfs -u"],
      ["List contents", "lsinitrd (dracut) or lsinitramfs"], ["Older tool on some systems", "mkinitrd"]),
    C("tip", "Check the image includes your driver with lsinitrd | grep <module>.", "")], ""),
  S("example", "Real-world example", "GPU server for AI workloads", [
    DEMO(("Need", "A server hosts a GPU for model training."), ("Driver", "Vendor driver installed; open-source nouveau blacklisted and initramfs rebuilt."),
         ("Check", "nvtop shows GPU memory and per-process usage."), ("Embedded", "Edge devices often run minimal Linux on Arm with fixed drivers built in.")), C("compare", "GPU and embedded systems both depend on matching drivers early.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "The root filesystem was moved onto a new hardware RAID controller, and the server now drops to an emergency shell. What should be done?", ["Add the controller driver to the initramfs and rebuild", "Reinstall GRUB onto a different boot disk", "Disable SELinux in its config file and reboot", "Increase the swap partition size and reboot"], 0,
        ["Correct.", "GRUB already loaded the kernel.", "SELinux doesn't stop the disk being found.", "Swap is unrelated to finding root."], "What's missing early?",
        [("Which command lists the files inside a dracut-built initramfs?", ["lsinitrd", "lsmod", "lsblk", "lspci"], 0,
          ["Correct.", "Loaded modules.", "Block devices.", "PCI devices."])])], ""),
 ] + tail(["'initramfs is rebuilt only by reinstalling.' Use dracut or update-initramfs.", "'Every module change needs a rebuild.' Only early-boot ones.", "'GPU drivers work without changes.' Conflicting drivers may need blacklisting."],
          ("Verify the rebuilt image contains the driver before rebooting.", ""), ["Rebuild with dracut -f or update-initramfs -u.", "Needed for early storage, encryption, LVM/RAID root.", "GPU and embedded systems need matching drivers."],
          [("Which command rebuilds the initramfs on Ubuntu?", ["update-initramfs -u", "dracut --list", "grub-install", "depmod -n"], 0,
            ["Correct.", "Not the Ubuntu tool, and --list isn't a rebuild.", "Installs the bootloader.", "Dry-run dependency output."]),
           ("Root is moved onto an encrypted LUKS volume. Why must the initramfs change?", ["It must unlock the volume before root can mount", "LUKS volumes can't be listed in fstab", "Encryption requires a new bootloader", "The kernel can't read encrypted swap"], 0,
            ["Correct.", "They can, via crypttab and fstab.", "GRUB can stay the same.", "Not the reason."]),
           ("Which tool monitors GPU utilisation per process in a terminal?", ["nvtop", "iotop", "htop only", "atop -g"], 0,
            ["Correct.", "Disk I/O.", "CPU and memory; not GPU detail.", "Not a GPU view."]),
           ("Why keep an older kernel entry after rebuilding the initramfs?", ["It gives a fallback if the new image fails", "GRUB needs at least two entries to boot", "dracut refuses to run without an older kernel", "Having two entries makes the boot faster"], 0,
            ["Correct.", "One entry is enough to boot.", "Not required.", "No effect on speed."]),
           ("Embedded Linux devices commonly:", ["Run minimal images with fixed drivers on Arm or RISC-V", "Require a full desktop environment to operate", "Use x86_64 processors only, never Arm chips", "Can't use any kernel modules under any circumstances"], 0,
            ["Correct.", "Rarely.", "Many use Arm or RISC-V.", "Modules are allowed, though often built in."])], "Module 2 complete."))

LESSONS = [L1, L2, L3]
