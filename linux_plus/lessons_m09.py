from lxlib import *

SRC = ["CompTIA Linux+ XK0-006 exam objectives (2.5, 2.6)", "systemd.unit(5), systemctl(1), systemd.timer(5) man pages", "Podman and Docker documentation; OCI image specification (overview)"]
M = "m09"

L1 = mk(M, 1, ["2.5"], "Units and unit states", SRC,
 head("systemd runs the show", ["systemd starts and supervises services, mounts and timers using unit files. Most service problems come down to a unit's state and its file."],
      ("Expect systemctl state commands and when to daemon-reload.", ""),
      ["Identify unit types", "Change unit states with systemctl", "Find and override unit files"],
      ("Classic: never start, even as a dependency = mask; edit unit = daemon-reload after.", "")) + [
  S("concept", "Conceptual explanation", "Unit types and states", [
    T(["Unit type", "Purpose"], [".service", "A daemon or one-off task"], [".timer", "Schedules a service"], [".mount", "A mount point"], [".target", "A group of units, like a runlevel"]),
    T(["Command", "Effect"], ["start / stop / restart", "Now"], ["reload", "Re-read config without restart (if supported)"], ["enable / disable", "At boot"], ["mask / unmask", "Block entirely / allow again"],
      ["status", "State and recent log lines"], ["daemon-reload", "Re-read unit files after editing"]),
    C("must", "enable doesn't start a service now; use enable --now.", "")], ""),
  S("technical", "Technical explanation", "Where unit files live", [
    T(["Path", "Use"], ["/usr/lib/systemd/system/", "Vendor units from packages; don't edit"], ["/etc/systemd/system/", "Admin units and overrides; take precedence"], ["/etc/systemd/system/<unit>.d/override.conf", "Drop-in created by systemctl edit"]),
    C("tip", "systemctl cat <unit> shows the unit plus all drop-ins.", "")], ""),
  S("example", "Real-world example", "Service won't stay up", [
    LOG("# systemctl status app", "Active: failed (Result: exit-code)", "Dec 10 09:02 app[3110]: cannot bind 0.0.0.0:8080: address in use", "# ss -tlnp | grep 8080", "LISTEN ... users:((\"oldapp\",pid=2201))",
        "# systemctl disable --now oldapp && systemctl restart app"),
    C("compare", "status showed the error; ss found the conflicting service.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which command starts a service now AND makes it start at boot?", ["systemctl enable --now app", "systemctl start app", "systemctl unmask app", "systemctl reload app"], 0,
        ["Correct.", "Only now.", "Only removes a mask.", "Reloads config."], "Two things at once.",
        [("Where should an admin's custom unit file be placed?", ["/etc/systemd/system/", "/usr/lib/systemd/system/", "/run/systemd/transient/", "/var/lib/systemd/"], 0,
          ["Correct.", "Vendor area; overwritten by updates.", "Runtime-only units.", "State data."])])], ""),
 ] + tail(["'enable starts it now.' Add --now.", "'Edit vendor unit files.' Use drop-ins.", "'disable stops dependencies starting it.' Use mask."],
          ("systemctl status first; it shows state and recent logs.", ""), ["Service, timer, mount, target.", "start/stop/restart/reload, enable/disable, mask.", "daemon-reload; drop-ins."],
          [("Which command shows a unit file including its overrides?", ["systemctl cat nginx", "systemctl show --file nginx", "journalctl -u nginx", "systemd-analyze nginx"], 0,
            ["Correct.", "Not a valid option.", "Logs.", "Not a unit viewer."]),
           ("Which target is like the old multi-user text runlevel?", ["multi-user.target", "graphical.target", "rescue.target", "default.service"], 0,
            ["Correct.", "Adds GUI.", "Single-user.", "Not a target."]),
           ("What does systemctl reload do?", ["Asks the service to re-read its config", "Re-reads all unit files from disk", "Restarts the whole server gracefully", "Reloads the running kernel image"], 0,
            ["Correct.", "That's daemon-reload.", "That would be a reboot.", "Kernels aren't reloaded this way."]),
           ("Which unit type mounts a filesystem?", [".mount", ".target", ".slice", ".socket"], 0,
            ["Correct.", "Groups units.", "Resource control group.", "Socket activation."]),
           ("Which command shows whether a unit is enabled at boot?", ["systemctl is-enabled app", "systemctl is-active app", "systemctl list-timers app", "systemctl kill app"], 0,
            ["Correct.", "Shows running state.", "Lists timers.", "Sends a signal."])]))

L2 = mk(M, 2, ["2.5"], "systemd utilities and timers", SRC,
 head("The systemd toolbox", ["systemd includes tools for time, hostname, DNS, kernel parameters and boot performance, plus timers that replace many cron jobs."],
      ("Expect: pick the utility, and timer vs. cron.", ""),
      ["Use hostnamectl, timedatectl, resolvectl and sysctl", "Analyse boot time", "Create and inspect timers"],
      ("Classic: slow boot = systemd-analyze blame.", "")) + [
  S("concept", "Conceptual explanation", "Utilities", [
    T(["Tool", "Use"], ["hostnamectl", "Show/set hostname and OS info"], ["timedatectl", "Time, time zone, NTP sync"], ["resolvectl", "DNS status for systemd-resolved"], ["sysctl", "Kernel parameters (with /etc/sysctl.d for persistence)"],
      ["systemd-analyze (blame)", "Boot time (per unit)"]),
    C("must", "Timers need a matching .service unit with the same base name (or Unit=).", "")], ""),
  S("technical", "Technical explanation", "A timer pair", [
    LOG("# /etc/systemd/system/cleanup.service", "[Service]", "Type=oneshot", "ExecStart=/usr/local/bin/cleanup.sh", "# /etc/systemd/system/cleanup.timer", "[Timer]", "OnCalendar=*-*-* 02:30:00", "Persistent=true",
        "[Install]", "WantedBy=timers.target", "# systemctl daemon-reload && systemctl enable --now cleanup.timer"),
    C("tip", "Persistent=true runs a missed job after the machine was off.", "")], ""),
  S("example", "Real-world example", "Clock drift breaks logins", [
    LOG("$ timedatectl", "System clock synchronized: no", "NTP service: inactive", "# timedatectl set-ntp true", "$ timedatectl | grep synchronized", "System clock synchronized: yes"),
    C("compare", "Kerberos and TLS fail when clocks drift; enabling NTP fixed it.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which command lists timers and when they next run?", ["systemctl list-timers", "timedatectl list-timers", "crontab -l", "systemd-analyze timers"], 0,
        ["Correct.", "timedatectl doesn't list timers.", "Shows cron jobs only.", "Not a valid subcommand."], "Timers are units.",
        [("A kernel parameter set with sysctl -w disappears after reboot. How is it made persistent?", ["Add it to a file in /etc/sysctl.d/", "Add it as an option in /etc/fstab", "Run sysctl -w twice in a row", "Add it to root's ~/.bashrc"], 0,
          ["Correct; load with sysctl --system.", "fstab is for mounts.", "Still runtime only.", "Runs at login, per user."])])], ""),
 ] + tail(["'Timers work without a service.' They trigger a service.", "'sysctl -w persists.' Use /etc/sysctl.d.", "'timedatectl only shows time zones.' It manages NTP too."],
          ("Prefer timers for new scheduled jobs: logging and dependencies come free.", ""), ["hostnamectl, timedatectl, resolvectl, sysctl.", "systemd-analyze blame.", ".timer + .service pairs."],
          [("Which command enables NTP time sync?", ["timedatectl set-ntp true", "hostnamectl set-ntp true", "resolvectl ntp on", "sysctl ntp=1"], 0,
            ["Correct.", "Not a hostnamectl option.", "DNS tool.", "Not a kernel parameter."]),
           ("Which timer setting runs a job daily at 02:30?", ["OnCalendar=*-*-* 02:30:00", "OnBootSec=02:30", "OnUnitActiveSec=02:30", "Persistent=02:30"], 0,
            ["Correct.", "After boot.", "After last activation.", "Boolean, not a time."]),
           ("Which command shows the critical chain of units slowing boot?", ["systemd-analyze critical-chain", "systemctl list-dependencies --boot", "journalctl --boot-time", "hostnamectl boot"], 0,
            ["Correct.", "Shows dependencies, not timing.", "Not a valid option.", "Not valid."]),
           ("Which tool shows which DNS servers systemd-resolved uses?", ["resolvectl status", "hostnamectl dns", "timedatectl dns", "sysctl net.dns"], 0,
            ["Correct.", "Not valid.", "Not valid.", "Not a parameter."]),
           ("What does Persistent=true do in a timer?", ["Runs a missed job at next boot", "Keeps the service running forever", "Saves logs permanently", "Prevents the timer being disabled"], 0,
            ["Correct.", "Restart policies (Restart=) keep services running.", "Journal storage settings control log retention.", "Timers can still be disabled or masked."])]))

L3 = mk(M, 3, ["2.6"], "Container runtimes and images", SRC,
 head("Packaging apps as images", ["Containers run applications from images: layered, read-only templates built from a Dockerfile (Containerfile). Runtimes such as Podman, Docker, containerd and runC turn images into running containers."],
      ("Expect Dockerfile instructions and runtime differences.", ""),
      ["Name container runtimes and their roles", "Write and read Dockerfile instructions", "Manage images: pull, build, tag, prune"],
      ("Classic: run as non-root inside the image = USER; base image = FROM.", "")) + [
  S("concept", "Conceptual explanation", "Runtimes", [
    T(["Runtime", "Role"], ["Docker", "Popular engine with a daemon"], ["Podman", "Daemonless, supports rootless containers"], ["containerd", "Core runtime used by Docker and Kubernetes"], ["runC", "Low-level runtime that starts containers"]),
    C("must", "Images are built in layers; each instruction adds one, and unchanged layers are cached.", "")], ""),
  S("technical", "Technical explanation", "Dockerfile essentials", [
    LOG("FROM registry.example.com/ubi9/python-311", "WORKDIR /app", "COPY requirements.txt .", "RUN pip install -r requirements.txt", "COPY . .", "USER 1001", "EXPOSE 8080",
        "ENTRYPOINT [\"python\"]", "CMD [\"app.py\"]"),
    UL("ENTRYPOINT sets the executable; CMD supplies default arguments (overridable).", "Tag images: myapp:1.4 and push to a registry.", "docker/podman image prune removes unused images."),
    C("tip", "Copy dependency files before source code so the install layer is cached.", "")], ""),
  S("example", "Real-world example", "Building and tagging", [
    LOG("$ podman build -t myapp:1.4 .", "$ podman images | grep myapp", "localhost/myapp  1.4  9c2f...  210 MB", "$ podman tag myapp:1.4 registry.example.com/team/myapp:1.4", "$ podman push registry.example.com/team/myapp:1.4"),
    C("compare", "Explicit version tags make rollbacks easy; avoid relying on 'latest'.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which Dockerfile instruction sets the base image?", ["FROM", "RUN", "COPY", "WORKDIR"], 0,
        ["Correct.", "Runs a build command.", "Copies files in.", "Sets the working directory."], "Start point.",
        [("Which runtime runs containers without a central daemon and supports rootless mode?", ["Podman", "Docker Engine", "containerd", "runC alone"], 0,
          ["Correct.", "Uses dockerd.", "A daemon used by other tools.", "Low-level; not a full tool."])])], ""),
 ] + tail(["'CMD and ENTRYPOINT are identical.' ENTRYPOINT is the executable; CMD is default args.", "'latest is a safe tag.' Pin versions.", "'Each container needs its own full OS kernel.' They share the host kernel."],
          ("Run as a non-root USER inside images.", ""), ["Docker, Podman, containerd, runC.", "FROM, RUN, COPY, USER, ENTRYPOINT, CMD.", "Layers, tags, pruning."],
          [("Which instruction makes the container run as a non-root user?", ["USER", "EXPOSE", "ENV", "LABEL"], 0,
            ["Correct.", "Documents a port.", "Sets variables.", "Adds metadata."]),
           ("Why copy requirements.txt before the rest of the source?", ["So the dependency layer stays cached when code changes", "So the finished image is encrypted at rest", "So the container always starts as the root user", "So the EXPOSE instruction can read the file"], 0,
            ["Correct.", "Instruction order doesn't encrypt images.", "USER controls that.", "EXPOSE only documents a port."]),
           ("Which command downloads an image without running it?", ["podman pull nginx:1.27", "podman run nginx:1.27", "podman exec nginx:1.27", "podman logs nginx:1.27"], 0,
            ["Correct.", "Pulls and runs.", "Needs a running container.", "Shows container output."]),
           ("What does EXPOSE do?", ["Documents the port the app listens on", "Publishes the port on the host", "Opens the host firewall", "Sets the container's IP"], 0,
            ["Correct.", "Needs -p at run time.", "Not related.", "Not related."]),
           ("Which component starts containers at the lowest level?", ["runC", "Docker Compose", "Buildah", "A registry"], 0,
            ["Correct.", "Orchestrates multi-container apps.", "Builds images.", "Stores images."])]))

L4 = mk(M, 4, ["2.6"], "Running and managing containers", SRC,
 head("Day-to-day container operations", ["Running a container means choosing ports, volumes, environment variables and networks; managing it means logs, exec, inspect, restart and cleanup."],
      ("Expect run options, persistence and troubleshooting commands.", ""),
      ["Run containers with ports, volumes and variables", "Inspect, log and exec into containers", "Persist data and connect networks"],
      ("Classic: data lost on recreate = use a volume.", "")) + [
  S("concept", "Conceptual explanation", "run options", [
    T(["Option", "Effect"], ["-d", "Run in background"], ["-p 8080:80", "Publish host 8080 to container 80"], ["-v data:/var/lib/app", "Named volume for persistent data"], ["-e KEY=value", "Environment variable"],
      ["--name web", "Friendly name"], ["--network appnet", "Attach to a user network"], ["--restart unless-stopped", "Restart policy (Docker)"]),
    C("must", "The container's writable layer is lost when it's removed; keep data in volumes or bind mounts.", "")], ""),
  S("technical", "Technical explanation", "Managing", [
    T(["Command", "Use"], ["ps (-a)", "Running (and stopped) containers"], ["logs -f", "Follow output"], ["exec -it c sh", "Shell inside"], ["inspect", "Full JSON details: mounts, IPs, env"],
      ["stop / start / rm", "Lifecycle"], ["system prune", "Remove unused data"]),
    C("tip", "Podman can generate systemd units (or Quadlet files) so containers start at boot.", "")], ""),
  S("example", "Real-world example", "A database that keeps its data", [
    LOG("$ podman volume create pgdata", "$ podman run -d --name db -e POSTGRES_PASSWORD_FILE=/run/secrets/pg -v pgdata:/var/lib/postgresql/data -p 127.0.0.1:5432:5432 postgres:16",
        "$ podman rm -f db && podman run ... (same options)   # data still there"),
    C("compare", "The volume survived the container; binding to 127.0.0.1 kept it off the network.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which command shows a container's mounts, IP address and environment variables?", ["podman inspect web", "podman logs web", "podman ps web", "podman top web"], 0,
        ["Correct.", "Output only.", "Lists containers.", "Processes inside."], "Full details.",
        [("Which option publishes container port 80 on host port 8080?", ["-p 8080:80", "-p 80:8080", "--expose 8080", "-e PORT=8080"], 0,
          ["Correct.", "Reversed.", "Documents only.", "Sets a variable."])])], ""),
 ] + tail(["'Container data persists by default.' Only in volumes or mounts.", "'exec starts a new container.' It runs inside an existing one.", "'Publishing ports is safe by default.' Bind to specific addresses where possible."],
          ("Name containers and volumes so they're easy to manage.", ""), ["-d, -p, -v, -e, --name, --network.", "ps, logs, exec, inspect, prune.", "Volumes for persistence."],
          [("Which command follows a container's log output live?", ["podman logs -f web", "podman inspect -f web", "podman attach --logs web", "podman top -f web"], 0,
            ["Correct.", "-f is a format string here.", "Not a valid option.", "Not a log view."]),
           ("Which command lists stopped containers too?", ["podman ps -a", "podman ps", "podman images -a", "podman volume ls"], 0,
            ["Correct.", "Running only.", "Images.", "Volumes."]),
           ("Which run option sets an environment variable?", ["-e KEY=value", "-v KEY=value", "-p KEY=value", "--name KEY=value"], 0,
            ["Correct.", "Volumes.", "Ports.", "Container name."]),
           ("Two containers must talk by name. What helps?", ["Attach them to the same user-defined network", "Publish every port on both to 0.0.0.0", "Run both containers with --privileged", "Give both containers the same name"], 0,
            ["Correct.", "Exposes them unnecessarily.", "Grants far too much access.", "Names must be unique."]),
           ("Which command removes all unused containers, networks and images?", ["podman system prune -a", "podman rm --all-images", "podman volume inspect", "podman kill -a"], 0,
            ["Correct.", "Not valid.", "Inspects volumes.", "Stops running containers only."])], "Module 9 complete."))

LESSONS = [L1, L2, L3, L4]
