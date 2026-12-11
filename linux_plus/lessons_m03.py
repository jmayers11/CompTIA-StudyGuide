from lxlib import *

SRC = ["CompTIA Linux+ XK0-006 exam objectives (1.3)", "lvm(8), mkfs(8), fstab(5) and mdadm(8) man pages", "Red Hat and Ubuntu storage administration guides (overview)"]
M = "m03"; O = ["1.3"]

L1 = mk(M, 1, O, "Partitions and filesystems", SRC,
 head("From blank disk to usable space", ["A new disk needs a partition table, partitions and a filesystem before it can store files. The choices you make, such as GPT vs. MBR and ext4 vs. XFS, affect what you can do later."],
      ("Expect: choose a partition tool or filesystem for a requirement.", ""),
      ["Compare GPT and MBR", "Create partitions and filesystems", "Compare ext4, XFS and Btrfs at a high level"],
      ("Classic: disk over 2 TB = GPT; filesystem that can't shrink = XFS.", "")) + [
  S("concept", "Conceptual explanation", "Partition tables and filesystems", [
    T(["Item", "Key facts"], ["MBR", "Up to 2 TB disks, 4 primary partitions"], ["GPT", "Large disks, many partitions, used with UEFI"], ["ext4", "Mature default; can grow and shrink (offline)"],
      ["XFS", "Default on RHEL; great for large files; grows only"], ["Btrfs", "Snapshots, checksums, subvolumes"], ["swap", "Paging space made with mkswap"]),
    C("must", "XFS can't be shrunk; plan sizes or use LVM so you can add space.", "")], ""),
  S("technical", "Technical explanation", "Commands", [
    T(["Task", "Command"], ["List disks", "lsblk, fdisk -l"], ["Partition (GPT)", "gdisk /dev/sdb or parted /dev/sdb"], ["Make ext4", "mkfs.ext4 /dev/sdb1"], ["Make XFS", "mkfs.xfs /dev/sdb1"],
      ["Show UUID and type", "blkid /dev/sdb1"], ["Grow ext4", "resize2fs /dev/sdb1"], ["Grow XFS (mounted)", "xfs_growfs /mountpoint"]),
    C("tip", "Run partprobe or reboot if the kernel doesn't see a new partition table.", "")], ""),
  S("example", "Real-world example", "Adding a data disk", [
    LOG("# lsblk", "sdb  8:16 0 4T 0 disk", "# parted /dev/sdb mklabel gpt mkpart data xfs 0% 100%", "# mkfs.xfs /dev/sdb1", "# blkid /dev/sdb1",
        "/dev/sdb1: UUID=\"5f2c...\" TYPE=\"xfs\""),
    C("compare", "GPT because the disk is 4 TB; the UUID goes into fstab next.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A 6 TB disk must be partitioned for a single data volume. Which partition table is required?", ["GPT", "MBR", "Extended MBR", "BSD disklabel"], 0,
        ["Correct. MBR tops out at 2 TB.", "Limited to 2 TB.", "Still limited to 2 TB.", "Not used for this on Linux servers."], "Size limit.",
        [("Which command shows a partition's filesystem type and UUID?", ["blkid", "lsmod", "mkswap", "e2label"], 0,
          ["Correct.", "Kernel modules.", "Creates swap.", "Sets an ext label only."])])], ""),
 ] + tail(["'All filesystems can shrink.' XFS can't.", "'MBR is fine for any disk.' Not over 2 TB.", "'mkfs keeps existing data.' It erases it."],
          ("Double-check the device name before mkfs; it destroys data.", ""), ["GPT vs. MBR.", "ext4, XFS, Btrfs, swap.", "lsblk, parted/gdisk, mkfs, blkid, resize2fs, xfs_growfs."],
          [("Which command grows a mounted XFS filesystem after its volume was extended?", ["xfs_growfs /data", "resize2fs /data", "mkfs.xfs -g /data", "fsck.xfs -grow"], 0,
            ["Correct.", "For ext filesystems.", "Would erase it.", "Not a grow tool."]),
           ("Which filesystem offers built-in snapshots and checksums?", ["Btrfs", "ext2", "FAT32", "swap"], 0,
            ["Correct.", "Old, no journal.", "Simple, limited.", "Not a filesystem for files."]),
           ("Which command creates swap space on /dev/sdb2?", ["mkswap /dev/sdb2", "swapon -c /dev/sdb2", "mkfs.ext4 -s /dev/sdb2", "free -m /dev/sdb2"], 0,
            ["Correct; then swapon.", "swapon enables it after mkswap.", "Makes ext4, not swap.", "Shows memory use."]),
           ("Which tool can create GPT partitions interactively?", ["gdisk", "lsblk", "blkid", "mount"], 0,
            ["Correct.", "Lists only.", "Shows IDs.", "Mounts filesystems."]),
           ("What does mkfs do to existing data on a partition?", ["Erases it by creating a new filesystem", "Keeps it and simply adds a journal", "Compresses it automatically to save space", "Moves it to /tmp before formatting"], 0,
            ["Correct.", "It doesn't preserve data.", "No compression.", "No copying."])]))

L2 = mk(M, 2, O, "LVM: physical volumes, groups and logical volumes", SRC,
 head("Flexible storage", ["LVM adds a layer between disks and filesystems so you can grow volumes, add disks and move data without downtime. It's the standard way to manage server storage."],
      ("Expect LVM command sequences and 'grow this volume' scenarios.", ""),
      ["Explain PVs, VGs and LVs", "Create and extend LVM volumes", "Use display and reporting commands"],
      ("Classic: grow LV and filesystem in one step = lvextend -r.", "")) + [
  S("concept", "Conceptual explanation", "Three layers", [
    T(["Layer", "Create", "Inspect"], ["Physical volume (PV)", "pvcreate /dev/sdb", "pvs, pvdisplay"], ["Volume group (VG)", "vgcreate vg_data /dev/sdb", "vgs, vgdisplay"], ["Logical volume (LV)", "lvcreate -L 100G -n lv_app vg_data", "lvs, lvdisplay"]),
    C("must", "Filesystems go on LVs: /dev/vg_data/lv_app (also /dev/mapper/vg_data-lv_app).", "")], ""),
  S("technical", "Technical explanation", "Common operations", [
    T(["Task", "Command"], ["Add a disk to a VG", "pvcreate /dev/sdc && vgextend vg_data /dev/sdc"], ["Grow LV and filesystem", "lvextend -r -L +50G /dev/vg_data/lv_app"], ["Move data off a disk", "pvmove /dev/sdb"],
      ["Remove a disk from a VG", "vgreduce vg_data /dev/sdb"], ["Activate or deactivate a VG", "vgchange -ay / -an vg_data"], ["Move a VG between servers", "vgexport, then vgimport"]),
    C("tip", "Shrinking an LV requires shrinking the filesystem first (ext4 only); get it wrong and you lose data.", "")], ""),
  S("example", "Real-world example", "Out of space on /app", [
    LOG("# vgs", "VG      #PV #LV  VSize   VFree", "vg_data   1   1  200.00g    0", "# pvcreate /dev/sdc && vgextend vg_data /dev/sdc", "# lvextend -r -L +100G /dev/vg_data/lv_app",
        "Size of logical volume vg_data/lv_app changed ... resize2fs ... done"),
    C("compare", "No free space in the VG, so add a PV first, then grow the LV with -r.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "vgs shows vg_data with 0 free. A new disk /dev/sdd is installed. What are the first two steps to add its space?", ["pvcreate /dev/sdd, then vgextend vg_data /dev/sdd", "lvcreate /dev/sdd, then vgextend vg_data", "vgcreate vg_data /dev/sdd, then lvextend", "mkfs.xfs /dev/sdd, then mount it on /app"], 0,
        ["Correct.", "lvcreate makes LVs inside a VG, not PVs.", "vgcreate would make a new VG, not extend this one.", "That bypasses LVM entirely."], "PV first.",
        [("Which command moves data off /dev/sdb so the disk can be removed?", ["pvmove /dev/sdb", "pvremove /dev/sdb", "vgremove /dev/sdb", "lvremove /dev/sdb"], 0,
          ["Correct; then vgreduce.", "Only after data is moved and the PV removed from the VG.", "Removes a whole VG.", "Removes an LV and its data."])])], ""),
 ] + tail(["'lvextend grows the filesystem automatically.' Only with -r.", "'pvremove is safe on a PV in use.' Move data first.", "'LVM is slow.' Overhead is minimal."],
          ("Run pvs, vgs and lvs before any change.", ""), ["PV → VG → LV.", "pvcreate, vgextend, lvextend -r.", "pvmove and vgreduce to retire disks."],
          [("Which command shows a brief summary of logical volumes?", ["lvs", "lsblk -l only", "vgscan", "pvmove"], 0,
            ["Correct.", "Shows devices, not LV attributes.", "Scans for VGs.", "Moves data."]),
           ("Which command activates all LVs in vg_data?", ["vgchange -ay vg_data", "lvchange -r vg_data", "vgextend -a vg_data", "pvchange -ay vg_data"], 0,
            ["Correct.", "Refreshes, not activates the VG.", "Adds PVs.", "Changes PV attributes."]),
           ("What must happen before shrinking an ext4 LV?", ["Shrink the filesystem first (resize2fs), unmounted", "Nothing; lvreduce handles everything safely", "Convert the filesystem to XFS", "Run pvmove on the LV"], 0,
            ["Correct (or use lvreduce -r).", "lvreduce alone can destroy data.", "XFS can't shrink at all.", "pvmove moves extents between PVs."]),
           ("A VG must be moved to another server with its disks. Which commands are used?", ["vgexport on the old server, vgimport on the new", "vgcreate with the same name on both servers", "pvremove on the old, then pvcreate on the new", "lvremove on the old, then lvcreate on the new"], 0,
            ["Correct.", "Creates new VGs, losing data.", "Destroys PV metadata.", "Destroys the data."]),
           ("Which path refers to the LV lv_app in vg_data?", ["/dev/vg_data/lv_app", "/dev/lv_app/vg_data", "/vg_data/lv_app", "/etc/lvm/lv_app"], 0,
            ["Correct.", "Reversed.", "Not a device path.", "Configuration directory."])]))

L3 = mk(M, 3, O, "Mounting, fstab and RAID", SRC,
 head("Making storage available and resilient", ["A filesystem isn't usable until it's mounted. fstab makes mounts survive reboots, and RAID or multipath keep storage available when hardware fails."],
      ("Expect fstab entries, mount options and RAID level questions.", ""),
      ["Write correct fstab entries with UUIDs", "Use mount options and test fstab safely", "Describe software RAID and multipath"],
      ("Classic: test fstab without rebooting = mount -a.", "")) + [
  S("concept", "Conceptual explanation", "fstab fields", [
    T(["Field", "Example"], ["Device", "UUID=5f2c..."], ["Mount point", "/data"], ["Type", "xfs"], ["Options", "defaults,noatime"], ["Dump", "0"], ["fsck order", "0 for XFS, 2 for other non-root"]),
    C("must", "A wrong fstab line can drop a server into emergency mode at boot; add 'nofail' for non-critical disks.", "")], ""),
  S("technical", "Technical explanation", "Mounts, RAID and multipath", [
    UL("mount -a mounts everything in fstab; use it to test before rebooting.", "findmnt shows the mount tree; umount needs nothing using the filesystem (check with lsof).", "mdadm --create /dev/md0 --level=1 --raid-devices=2 /dev/sdb /dev/sdc makes a mirror.",
       "cat /proc/mdstat shows RAID status and rebuilds.", "Multipath (multipathd) combines several paths to the same SAN LUN for redundancy."),
    C("tip", "RAID isn't a backup: deleted or corrupted files are mirrored too.", "")], ""),
  S("example", "Real-world example", "Safe fstab change", [
    LOG("# echo 'UUID=5f2c... /data xfs defaults,nofail 0 0' >> /etc/fstab", "# mkdir -p /data && mount -a", "# findmnt /data", "TARGET SOURCE    FSTYPE OPTIONS", "/data  /dev/sdb1 xfs    rw,relatime"),
    C("compare", "mount -a proved the entry works before any reboot.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "After editing /etc/fstab, how can an admin check the entry works without rebooting?", ["Run mount -a and check findmnt", "Run fsck -A on every filesystem", "Run systemctl reboot --dry-run", "Run blkid -c /etc/fstab"], 0,
        ["Correct.", "Checks filesystems, not fstab mounts.", "No such option.", "Shows device IDs, doesn't test mounts."], "Test it live.",
        [("Which RAID level mirrors data across two disks?", ["RAID 1", "RAID 0", "RAID 5", "JBOD"], 0,
          ["Correct.", "Striping with no redundancy.", "Striping with parity; needs 3+ disks.", "Just a bunch of disks; no redundancy."])])], ""),
 ] + tail(["'RAID replaces backups.' It doesn't protect against deletion.", "'Device names are stable.' Use UUIDs.", "'umount works while files are open.' Close them first."],
          ("Add nofail for disks the system can boot without.", ""), ["fstab fields and UUIDs.", "mount -a, findmnt, umount, lsof.", "mdadm, /proc/mdstat, multipath."],
          [("Which file shows software RAID status and rebuild progress?", ["/proc/mdstat", "/etc/mdadm.conf only", "/var/log/raid", "/dev/md0.status"], 0,
            ["Correct.", "Configuration, not live status.", "Not standard.", "Not a file."]),
           ("umount reports 'target is busy'. Which command shows what's using it?", ["lsof +f -- /data", "blkid /data", "mount -a", "df -i /data"], 0,
            ["Correct (fuser -m works too).", "Shows IDs.", "Mounts all.", "Shows inodes."]),
           ("Which mount option reduces writes by not updating access times?", ["noatime", "nofail", "noexec", "ro"], 0,
            ["Correct.", "Skips errors at boot.", "Blocks executing files.", "Read-only."]),
           ("What does multipath provide for SAN storage?", ["Redundant paths to the same LUN", "Striping across many LUNs", "Encryption of SAN traffic", "Snapshots of LUNs"], 0,
            ["Correct.", "That's RAID 0 or LVM striping.", "Not its role.", "Storage array feature."]),
           ("Which fsck order value suits a non-root ext4 data filesystem?", ["2", "1", "0 always", "9"], 0,
            ["Correct.", "Reserved for root.", "0 skips checks (normal for XFS).", "Not a meaningful value."])], "Module 3 complete."))

LESSONS = [L1, L2, L3]
