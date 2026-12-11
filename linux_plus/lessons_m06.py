from lxlib import *

SRC = ["CompTIA Linux+ XK0-006 exam objectives (1.7)", "KVM, QEMU and libvirt documentation (virsh, qemu-img)", "VirtIO specification overview (OASIS)"]
M = "m06"; O = ["1.7"]

L1 = mk(M, 1, O, "KVM, QEMU and VirtIO", SRC,
 head("Linux as a hypervisor", ["Linux can run virtual machines natively. KVM turns the kernel into a hypervisor, QEMU provides virtual hardware, and libvirt (virsh) manages it all."],
      ("Expect: identify the parts of the stack and performance choices.", ""),
      ["Explain KVM, QEMU and libvirt roles", "Choose VirtIO paravirtualized drivers", "Compare bare metal and VMs"],
      ("Classic: slow VM disk and network = switch to VirtIO drivers.", "")) + [
  S("concept", "Conceptual explanation", "The stack", [
    T(["Component", "Role"], ["KVM", "Kernel module using CPU virtualization extensions (VT-x / AMD-V)"], ["QEMU", "Emulates hardware and runs the VM process"], ["libvirt / virsh", "Manages VMs, networks and storage"],
      ["VirtIO", "Paravirtualized drivers for fast disk and network I/O"]),
    C("must", "Check hardware support with lscpu (look for vmx or svm) before installing KVM.", "")], ""),
  S("technical", "Technical explanation", "Bare metal vs. virtual", [
    T(["Factor", "Bare metal", "Virtual machine"], ["Performance", "Full hardware access", "Small overhead; near-native with VirtIO"], ["Flexibility", "Fixed hardware", "Resize, snapshot, migrate"], ["Isolation", "One OS per server", "Many OSs share a host"]),
    C("tip", "Nested virtualization lets a VM run its own VMs; useful for labs, slower in production.", "")], ""),
  S("example", "Real-world example", "Fixing a slow VM", [
    LOG("# virsh domblklist web01", "Target  Source", "hda     /var/lib/libvirt/images/web01.qcow2", "-> emulated IDE disk; change bus to virtio (vda) and NIC model to virtio", "# virsh edit web01", "# virsh start web01"),
    C("compare", "Emulated IDE and e1000 devices are slow; VirtIO devices aren't.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which component provides the virtual hardware that a KVM guest sees?", ["QEMU", "virsh", "cgroups", "systemd-nspawn"], 0,
        ["Correct.", "Manages VMs through libvirt.", "Limits resources for processes.", "Runs containers, not hardware emulation."], "Device emulation.",
        [("Which lscpu flag shows Intel hardware virtualization support?", ["vmx", "svm", "sse4", "aes"], 0,
          ["Correct.", "AMD's flag.", "SIMD instructions.", "Encryption instructions."])])], ""),
 ] + tail(["'Containers and VMs are the same.' VMs run their own kernel.", "'KVM emulates hardware.' QEMU does; KVM accelerates CPU work.", "'VMs are always much slower.' VirtIO gets close to native."],
          ("Use VirtIO for disk and network on Linux guests.", ""), ["KVM + QEMU + libvirt.", "VirtIO for performance.", "Bare metal vs. VMs trade-offs."],
          [("Which command lists VMs managed by libvirt?", ["virsh list --all", "qemu-img list", "kvm --list", "lsmod | grep vm"], 0,
            ["Correct.", "Works on disk images.", "Not a valid command.", "Shows modules, not VMs."]),
           ("Which lscpu flag indicates AMD virtualization support?", ["svm", "vmx", "lm", "ht"], 0,
            ["Correct.", "Intel.", "64-bit mode.", "Hyper-threading."]),
           ("A developer needs to run VMs inside a VM. Which feature is required?", ["Nested virtualization", "Thin provisioning", "Live migration", "Memory ballooning"], 0,
            ["Correct.", "Storage allocation.", "Moves running VMs.", "Reclaims guest memory."]),
           ("What is the MAIN benefit of VirtIO drivers?", ["Faster disk and network I/O for guests", "Encryption of the VM's disk images", "Automatic nightly backups of each VM", "Running Windows apps directly on Linux"], 0,
            ["Correct.", "Not their role.", "Not their role.", "Not their role."]),
           ("Which statement about bare metal servers is TRUE?", ["The OS has direct access to all hardware", "They can be snapshotted like VMs", "They share a kernel with other hosts", "They require a hypervisor to boot"], 0,
            ["Correct.", "That's a VM feature.", "That's containers.", "No hypervisor is needed."])]))

L2 = mk(M, 2, O, "VM operations and networking", SRC,
 head("Running VMs day to day", ["Admins create VMs from templates, take snapshots before changes, clone, migrate and resize them, and choose how they connect to the network."],
      ("Expect: pick the operation or network mode for a requirement.", ""),
      ["Use snapshots, clones and templates", "Convert and inspect disk images", "Choose bridged, NAT or host-only networking"],
      ("Classic: rollback before patching = snapshot; guest needs its own LAN address = bridged.", "")) + [
  S("concept", "Conceptual explanation", "Operations", [
    T(["Operation", "Use"], ["Snapshot", "Point-in-time state for quick rollback"], ["Clone", "Full copy of a VM"], ["Template (baseline image)", "Golden image used to build new VMs consistently"], ["Migration", "Move a VM to another host (live or offline)"],
      ["Resource change", "Adjust vCPUs, memory and disk"]),
    C("must", "Snapshots aren't backups; they depend on the original disk.", "")], ""),
  S("technical", "Technical explanation", "Images and networking", [
    UL("qemu-img create -f qcow2 disk.qcow2 50G makes a thin disk.", "qemu-img convert -O qcow2 disk.raw disk.qcow2 changes format.", "qemu-img info disk.qcow2 shows size and backing files.",
       "Bridged: guest appears on the LAN. NAT: guest hides behind the host. Host-only: guest talks only to the host and other guests."),
    C("tip", "VM states include running, paused, shut off and saved; check with virsh domstate.", "")], ""),
  S("example", "Real-world example", "Patch with a safety net", [
    LOG("# virsh snapshot-create-as web01 pre-patch", "# virsh console web01   (apply updates)", "-> app broken after update", "# virsh snapshot-revert web01 pre-patch", "# virsh snapshot-delete web01 pre-patch   # after a successful retry"),
    C("compare", "Delete old snapshots; long chains slow disks and fill storage.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "A guest must get an address from the office DHCP server and be reachable by other office PCs. Which network mode fits?", ["Bridged", "NAT", "Host-only", "Isolated"], 0,
        ["Correct.", "Hides the guest behind the host.", "Only reaches the host.", "No outside connectivity."], "Same LAN as the host.",
        [("Which command shows a disk image's format and virtual size?", ["qemu-img info disk.qcow2", "virsh net-list", "lsblk disk.qcow2", "file -s disk.qcow2 --size"], 0,
          ["Correct.", "Lists virtual networks.", "Works on block devices.", "file doesn't report virtual size."])])], ""),
 ] + tail(["'Snapshots are backups.' They depend on the original disk.", "'Clones and snapshots are the same.' A clone is a separate copy.", "'NAT guests are reachable from the LAN.' Not without port forwarding."],
          ("Clean up snapshots after changes succeed.", ""), ["Snapshots, clones, templates, migration.", "qemu-img create/convert/info.", "Bridged, NAT, host-only."],
          [("Which builds many consistent VMs quickly?", ["A baseline image template", "A paused VM state", "A host-only network", "A nested hypervisor"], 0,
            ["Correct.", "Not a build source.", "A network mode.", "Not for consistency."]),
           ("Moving a running VM to another host with little downtime is:", ["Live migration", "Cloning", "Snapshotting", "Pausing"], 0,
            ["Correct.", "Copies a VM.", "Captures state.", "Stops execution temporarily."]),
           ("Which disk format supports thin provisioning and snapshots in QEMU?", ["qcow2", "raw", "iso", "img with no format"], 0,
            ["Correct.", "Raw is simple and fast but lacks these features.", "Read-only media.", "Not a format name."]),
           ("Which virsh command shows whether a VM is running or shut off?", ["virsh domstate <vm>", "virsh net-info <vm>", "virsh pool-list <vm>", "virsh vol-info <vm>"], 0,
            ["Correct.", "Network info.", "Storage pools.", "Volume info."]),
           ("Why delete old snapshots after a successful change?", ["Long snapshot chains slow I/O and use space", "Snapshots expire and corrupt the VM", "libvirt allows only one snapshot", "Snapshots block network traffic"], 0,
            ["Correct.", "They don't expire.", "Many are allowed.", "Snapshots affect storage, not networking."])], "Module 6 complete."))

LESSONS = [L1, L2]
