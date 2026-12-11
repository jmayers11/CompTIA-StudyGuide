from lxlib import *

SRC = ["CompTIA Linux+ XK0-006 exam objectives (4.1-4.5)", "Ansible, Puppet and OpenTofu documentation; cloud-init and Kickstart guides (overview)", "GNU Bash manual; Python documentation and PEP 8; Pro Git (overview)"]
M = "m13"

L1 = mk(M, 1, ["4.1"], "Infrastructure as code: Ansible, Puppet, OpenTofu", SRC,
 head("Describe it once, apply it everywhere", ["Infrastructure as code replaces manual steps with files that describe the desired state. Tools then apply that state consistently to many servers or cloud resources."],
      ("Expect: agent vs. agentless, tool vocabulary and state.", ""),
      ["Describe Ansible playbooks, inventory, modules and facts", "Compare Puppet and Ansible", "Explain OpenTofu providers, resources and state"],
      ("Classic: agentless over SSH = Ansible; tracks real resources in a state file = OpenTofu.", "")) + [
  S("concept", "Conceptual explanation", "Three tools", [
    T(["Tool", "Model", "Key terms"], ["Ansible", "Agentless push over SSH", "Playbooks, inventory, modules, ad hoc commands, collections, facts"], ["Puppet", "Usually agent pulls from a server", "Manifests, classes, modules, facts, certificates"],
      ["OpenTofu", "Declarative cloud/infra provisioning via APIs", "Providers, resources, state, plan/apply"]),
    C("must", "Idempotent: running the same code twice leaves the system unchanged the second time.", "")], ""),
  S("technical", "Technical explanation", "A small playbook", [
    LOG("- hosts: web", "  become: true", "  tasks:", "    - name: Install nginx", "      ansible.builtin.package: { name: nginx, state: present }", "    - name: Start nginx", "      ansible.builtin.service: { name: nginx, state: started, enabled: true }",
        "$ ansible-playbook -i inventory.ini site.yml --check   # dry run first"),
    C("tip", "Keep secrets in Ansible Vault or a secrets manager, not in plain playbooks.", "")], ""),
  S("example", "Real-world example", "Drift caught", [
    DEMO(("Before", "Twenty web servers configured by hand drift apart."), ("Change", "One playbook defines packages, config and services."),
         ("Run", "--check shows 4 servers would change; apply fixes them."), ("Ongoing", "A scheduled run reports drift weekly.")), C("compare", "Code makes servers consistent and reviewable.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which tool manages hosts over SSH without installing an agent?", ["Ansible", "Puppet with its agent", "cloud-init", "Kickstart"], 0,
        ["Correct.", "Uses an agent in its common setup.", "Runs on first boot of cloud instances.", "Automates OS installation."], "Agentless.",
        [("In OpenTofu, what records the real resources it manages?", ["The state file", "The inventory", "The playbook", "The Puppet manifest"], 0,
          ["Correct.", "Ansible term.", "Ansible term.", "Puppet term."])])], ""),
 ] + tail(["'Ansible needs agents.' It's agentless.", "'IaC removes the need for review.' Review code like any change.", "'State files can be shared publicly.' They may hold secrets."],
          ("Run in check or plan mode before applying.", ""), ["Ansible terms.", "Puppet terms.", "OpenTofu providers, resources, state."],
          [("Which Ansible term describes information gathered about each host?", ["Facts", "Handlers", "Providers", "Manifests"], 0,
            ["Correct.", "Triggered tasks.", "OpenTofu.", "Puppet."]),
           ("Which OpenTofu command previews changes before applying?", ["tofu plan", "tofu apply -auto", "tofu state rm", "tofu destroy"], 0,
            ["Correct.", "Applies changes.", "Removes state entries.", "Deletes resources."]),
           ("What does idempotent mean?", ["Re-running changes nothing once the state is reached", "It can run only once and is then disabled", "It always restarts every service it touches", "It only works when run against Windows hosts"], 0,
            ["Correct.", "Idempotent code can run any number of times.", "Restarting regardless would make it non-idempotent.", "The idea applies to any platform."]),
           ("Which Ansible feature stores secrets encrypted?", ["Ansible Vault", "Ansible Galaxy", "Ansible facts", "Ansible inventory"], 0,
            ["Correct.", "Shares collections and roles.", "Host information.", "Host list."]),
           ("Puppet agents authenticate to the server using:", ["Certificates", "Shared root passwords", "SSH keys only", "No authentication"], 0,
            ["Correct.", "Insecure and not Puppet's method.", "Ansible's approach.", "Not true."])]))

L2 = mk(M, 2, ["4.1"], "Unattended deployment and CI/CD", SRC,
 head("Building servers and shipping code automatically", ["Kickstart and cloud-init install and configure systems without clicks. CI/CD pipelines build, test and deploy code using version control as the source of truth."],
      ("Expect Kickstart vs. cloud-init and CI/CD concepts.", ""),
      ["Use Kickstart and cloud-init", "Describe CI/CD stages", "Explain GitOps, shift-left testing and DevSecOps"],
      ("Classic: first-boot config of cloud VMs = cloud-init; Anaconda answers = Kickstart.", "")) + [
  S("concept", "Conceptual explanation", "Deployment tools", [
    T(["Tool", "When"], ["Kickstart", "Unattended RHEL-family installs (PXE or ISO)"], ["cloud-init", "First boot of cloud instances: users, keys, packages, files"], ["Autoinstall (Ubuntu)", "Unattended Ubuntu server installs"]),
    C("must", "cloud-init user-data often holds keys and scripts; protect it.", "")], ""),
  S("technical", "Technical explanation", "CI/CD ideas", [
    UL("Version control is the single source of truth.", "CI builds and tests every change; CD deploys automatically or after approval.", "Shift-left: test and scan early in the pipeline.",
       "GitOps: the desired state lives in Git; tools reconcile systems to match.", "DevSecOps: security checks (SAST, dependency scans) are pipeline stages."),
    C("tip", "Fail the pipeline on test or security failures; don't make them warnings.", "")], ""),
  S("example", "Real-world example", "cloud-init user-data", [
    LOG("#cloud-config", "users:", "  - name: ops", "    groups: wheel", "    ssh_authorized_keys: [\"ssh-ed25519 AAAA... ops@corp\"]", "packages: [chrony, auditd]", "runcmd:", "  - systemctl enable --now chronyd auditd"),
    C("compare", "Every new VM starts with the same users, packages and services.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "New cloud VMs must create an admin user and install packages on first boot. Which tool fits?", ["cloud-init", "Kickstart", "logrotate", "rsync"], 0,
        ["Correct.", "Automates installer-based installs.", "Rotates logs.", "Copies files."], "First boot in the cloud.",
        [("In GitOps, what is the source of truth for desired state?", ["The Git repository", "Each server's local config", "The admin's laptop", "The monitoring dashboard"], 0,
          ["Correct.", "Drifts.", "Not shared or controlled.", "Shows state; doesn't define it."])])], ""),
 ] + tail(["'Kickstart configures cloud images.' cloud-init does.", "'CI/CD skips testing to go faster.' Tests are the point.", "'Security comes after release.' Shift it left."],
          ("Treat pipeline config as code and review it.", ""), ["Kickstart, cloud-init, autoinstall.", "CI/CD, GitOps.", "Shift-left and DevSecOps."],
          [("What does 'shift-left' mean in CI/CD?", ["Test and scan earlier in development", "Deploy to the left data centre first", "Move logs to an older server", "Run tests after release"], 0,
            ["Correct.", "It's about timing in the pipeline, not data centres.", "It has nothing to do with log storage.", "The opposite."]),
           ("Which file format starts cloud-init user-data?", ["#cloud-config", "#!kickstart", "---ansible", "[cloud]"], 0,
            ["Correct.", "Not valid.", "Not valid.", "Not valid."]),
           ("Which stage typically runs unit tests on every commit?", ["Continuous integration", "Continuous deployment only", "Change advisory board", "Disaster recovery"], 0,
            ["Correct.", "Deploys after tests.", "A review process.", "Recovery planning."]),
           ("Which unattended installer format is used by Anaconda?", ["Kickstart", "cloud-init", "Netplan", "Dockerfile"], 0,
            ["Correct.", "Cloud first boot.", "Network config.", "Container images."]),
           ("DevSecOps adds which element to pipelines?", ["Automated security checks", "Manual paper approvals only", "Longer release cycles", "No testing"], 0,
            ["Correct.", "Not the idea.", "Not the idea.", "Not the idea."])]))

L3 = mk(M, 3, ["4.2"], "Bash scripting essentials", SRC,
 head("Automating with the shell", ["Bash scripts glue commands together: variables, tests, loops and functions turn a repeated task into one reliable command."],
      ("Expect: read a script snippet and pick the behaviour or fix.", ""),
      ["Use expansion, variables and functions", "Write conditionals and loops", "Use comparisons, regex, exit codes and safe options"],
      ("Classic: numeric test = -eq/-gt; string or regex = == or =~ inside [[ ]].", "")) + [
  S("concept", "Conceptual explanation", "Building blocks", [
    T(["Feature", "Example"], ["Shebang", "#!/bin/bash"], ["Variables", "name=web; echo \"${name}01\""], ["Command substitution", "today=$(date +%F)"], ["Conditionals", "if [[ -f $file ]]; then ...; fi / case"],
      ["Loops", "for h in web1 web2; do ...; done / while / until"], ["Functions", "backup() { tar -czf \"$1.tgz\" \"$1\"; }"], ["Exit codes", "$? ; exit 1 for failure"]),
    C("must", "Quote variables (\"$var\") to handle spaces and empty values safely.", "")], ""),
  S("technical", "Technical explanation", "Comparisons and safety", [
    T(["Test", "Meaning"], ["-eq -ne -gt -ge -lt -le", "Numeric comparisons"], ["== != =~", "String equality and regex match (in [[ ]])"], ["-f -d -x", "File exists, directory, executable"], ["-z / -n", "String empty / not empty"]),
    UL("set -euo pipefail stops on errors, unset variables and failed pipes.", "IFS controls how input is split into words.", "source script.sh runs it in the current shell; ./script.sh runs a new process.",
       "Built-ins like read, echo and test; ShellCheck finds common bugs."),
    C("tip", "Run shellcheck on scripts before deploying them.", "")], ""),
  S("example", "Real-world example", "Disk alert script", [
    LOG("#!/bin/bash", "set -euo pipefail", "limit=85", "used=$(df --output=pcent / | tail -1 | tr -dc '0-9')", "if (( used >= limit )); then", "  logger -p user.warning \"root fs at ${used}%\"", "  exit 1", "fi"),
    C("compare", "Command substitution, a numeric test and a non-zero exit make it monitor-friendly.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which test is TRUE when $host matches the pattern web followed by digits?", ["[[ $host =~ ^web[0-9]+$ ]]", "[ $host -eq web[0-9] ]", "[[ $host -gt ^web ]]", "[ $host == ^web[0-9]+$ ]"], 0,
        ["Correct.", "-eq is numeric.", "-gt is numeric.", "[ ] doesn't support regex."], "Regex needs =~ in [[ ]].",
        [("What does 'set -e' do in a script?", ["Exits when a command fails", "Echoes every command", "Exports all variables", "Enables extended globbing"], 0,
          ["Correct.", "That's set -x.", "That's set -a.", "That's shopt -s extglob."])])], ""),
 ] + tail(["'Unquoted variables are fine.' Spaces and empties break them.", "'[ ] supports regex.' Use [[ =~ ]].", "'source and ./ behave the same.' source runs in the current shell."],
          ("Lint with ShellCheck and test with bad input.", ""), ["Shebang, variables, $(...), functions.", "if/case, for/while/until.", "Comparisons, exit codes, set -euo pipefail."],
          [("Which loop runs until a condition becomes true?", ["until", "for", "case", "select"], 0,
            ["Correct.", "Iterates a list.", "Pattern matching.", "Menu prompts."]),
           ("Which test checks that a variable is empty?", ["[[ -z $var ]]", "[[ -n $var ]]", "[[ -e $var ]]", "[[ -x $var ]]"], 0,
            ["Correct.", "Not empty.", "File exists.", "Executable file."]),
           ("What does $1 hold in a script?", ["The first argument", "The script's PID", "The exit code", "The number of arguments"], 0,
            ["Correct.", "That's $$.", "That's $?.", "That's $#."]),
           ("Which option prints each command as it runs, for debugging?", ["set -x", "set -e", "set -u", "set -o pipefail"], 0,
            ["Correct.", "Exits on error.", "Errors on unset variables.", "Fails pipelines on any error."]),
           ("Which tool finds common bugs in shell scripts?", ["shellcheck", "strace", "lsof", "ldd"], 0,
            ["Correct.", "System calls.", "Open files.", "Library dependencies."])]))

L4 = mk(M, 4, ["4.3"], "Python for admins", SRC,
 head("When Bash isn't enough", ["Python handles structured data, APIs and larger automation more cleanly than Bash. Admins need the basics: data types, modules, virtual environments and style."],
      ("Expect data types, venvs, pip and PEP 8.", ""),
      ["Use core data types", "Create virtual environments and install dependencies", "Use built-in modules and follow PEP 8"],
      ("Classic: isolate dependencies = python3 -m venv; style guide = PEP 8.", "")) + [
  S("concept", "Conceptual explanation", "Fundamentals", [
    T(["Type", "Example"], ["int / float", "3 / 0.75"], ["str", "\"web01\""], ["bool", "True / False"], ["list", "[\"web01\", \"web02\"]"], ["dict", "{\"host\": \"web01\", \"port\": 443}"]),
    UL("Indentation defines blocks.", "Modules are .py files; packages are folders of modules.", "Use a current Python 3 version; Python 2 is end of life."),
    C("must", "Don't install packages into the system Python with sudo pip; use a venv.", "")], ""),
  S("technical", "Technical explanation", "Venvs and built-ins", [
    LOG("$ python3 -m venv .venv && source .venv/bin/activate", "(.venv) $ pip install -r requirements.txt", "(.venv) $ python check_disk.py"),
    T(["Built-in module", "Use"], ["os / pathlib", "Files and paths"], ["subprocess", "Run commands"], ["json", "Parse and write JSON"], ["logging", "Structured logs"], ["argparse", "Command-line options"]),
    C("tip", "Pin versions in requirements.txt for repeatable installs.", "")], ""),
  S("example", "Real-world example", "Parsing JSON output", [
    LOG("import json, subprocess", "out = subprocess.run([\"ip\", \"-j\", \"addr\"], capture_output=True, text=True).stdout", "for iface in json.loads(out):", "    print(iface[\"ifname\"], [a[\"local\"] for a in iface[\"addr_info\"]])"),
    C("compare", "ip -j gives JSON; Python turns it into data without fragile text parsing.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which data type maps keys to values, such as host to IP?", ["Dictionary", "List", "Tuple", "Boolean"], 0,
        ["Correct.", "Ordered values without keys.", "Immutable ordered values.", "True or False."], "Key-value.",
        [("Which built-in module runs external commands?", ["subprocess", "json", "math", "random"], 0,
          ["Correct.", "JSON handling.", "Maths.", "Random numbers."])])], ""),
 ] + tail(["'Indentation is cosmetic in Python.' It defines blocks.", "'sudo pip is fine.' Use venvs.", "'Python 2 is still current.' It's end of life."],
          ("Follow PEP 8 so scripts are easy for others to read.", ""), ["int, float, str, bool, list, dict.", "venv and pip install -r.", "os, subprocess, json, logging, argparse; PEP 8."],
          [("Which command creates a virtual environment in .venv?", ["python3 -m venv .venv", "pip venv .venv", "python3 --env .venv", "virtualenv --system .venv"], 0,
            ["Correct.", "Not valid.", "Not valid.", "--system isn't a valid way to isolate."]),
           ("Which module parses JSON text?", ["json", "os", "csv only", "re"], 0,
            ["Correct.", "OS functions.", "CSV files.", "Regular expressions."]),
           ("What is PEP 8?", ["Python's style guide", "A Python package manager", "A Python web framework", "A Python version"], 0,
            ["Correct.", "That's pip.", "Frameworks like Flask aren't PEP 8.", "PEP 8 is a document, not a release."]),
           ("Which value is a Python Boolean?", ["True", "\"true\"", "1.0", "None"], 0,
            ["Correct.", "A string.", "A float.", "NoneType."]),
           ("Which module adds command-line options to a script?", ["argparse", "subprocess", "pathlib", "logging"], 0,
            ["Correct.", "Runs commands.", "Paths.", "Logs."])]))

L5 = mk(M, 5, ["4.4"], "Git workflows", SRC,
 head("Version control for configs and scripts", ["Git records every change to scripts, playbooks and configs, so teams can review, roll back and work in parallel."],
      ("Expect: pick the git command for a situation.", ""),
      ["Initialise, clone, commit and push", "Branch, merge and rebase", "Stash, reset, tag and ignore files"],
      ("Classic: save uncommitted work temporarily = git stash; one combined commit = merge --squash.", "")) + [
  S("concept", "Conceptual explanation", "Core commands", [
    T(["Command", "Use"], ["git init / clone", "Start or copy a repository"], ["git add / commit", "Stage and record changes"], ["git push / pull / fetch", "Send / fetch+merge / fetch only"], ["git branch / checkout (switch)", "Create and change branches"],
      ["git merge (--squash) / rebase", "Combine histories"], ["git stash", "Shelve uncommitted changes"], ["git reset", "Move HEAD; --hard discards changes"], ["git tag", "Label a commit (e.g., v1.2)"], ["git diff / log", "See changes and history"]),
    C("must", ".gitignore keeps secrets, logs and build files out of the repository.", "")], ""),
  S("technical", "Technical explanation", "A typical flow", [
    LOG("$ git switch -c fix-ntp", "$ vim roles/ntp/tasks/main.yml", "$ git add -A && git commit -m 'Use chrony pool servers'", "$ git push -u origin fix-ntp", "  -> open a merge request, review, merge",
        "$ git switch main && git pull && git tag v1.4 && git push --tags"),
    C("tip", "git config --global user.name and user.email identify your commits.", "")], ""),
  S("example", "Real-world example", "Oops, committed a secret", [
    DEMO(("Mistake", "An API key was committed and pushed."), ("Immediate", "Revoke and rotate the key; assume it's exposed."),
         ("Clean up", "Remove it from history with a history-rewriting tool and force-push, coordinating with the team."), ("Prevent", "Add the file to .gitignore and use a pre-commit secret scanner.")), C("compare", "Rotation comes first; history cleanup alone isn't enough.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "Which command downloads remote changes without merging them?", ["git fetch", "git pull", "git push", "git merge"], 0,
        ["Correct.", "Fetches and merges.", "Uploads.", "Combines branches locally."], "Download only.",
        [("Which command discards all uncommitted changes and resets to the last commit?", ["git reset --hard", "git stash list", "git log --oneline", "git tag -d"], 0,
          ["Correct; use with care.", "Lists stashes.", "Shows history.", "Deletes a tag."])])], ""),
 ] + tail(["'Deleting a secret in a new commit removes it.' It's still in history.", "'pull and fetch are the same.' pull merges.", "'reset --hard is harmless.' It discards work."],
          ("Commit small, descriptive changes; review before merging.", ""), ["init, clone, add, commit, push, pull, fetch.", "branch, checkout/switch, merge, rebase.", "stash, reset, tag, diff, log, .gitignore."],
          [("Which command rewrites a branch on top of another for a linear history?", ["git rebase main", "git merge --no-ff main", "git stash main", "git tag main"], 0,
            ["Correct.", "Creates a merge commit.", "Shelves changes.", "Labels a commit."]),
           ("Which command shows what changed in files not yet staged?", ["git diff", "git log", "git tag", "git fetch"], 0,
            ["Correct.", "History.", "Tags.", "Downloads."]),
           ("Which command restores the most recent stash?", ["git stash pop", "git stash clear", "git reset --soft", "git clone stash"], 0,
            ["Correct.", "Deletes all stashes.", "Moves HEAD.", "Not valid."]),
           ("Which file stops Git tracking *.log files?", [".gitignore", ".gitattributes", ".git/config", ".gitmodules"], 0,
            ["Correct.", "Attributes like line endings.", "Repository settings.", "Submodules."]),
           ("Which command labels the current commit as v2.0?", ["git tag v2.0", "git branch v2.0", "git commit -m v2.0", "git log v2.0"], 0,
            ["Correct.", "Creates a branch.", "Creates a commit.", "Shows history."])]))

L6 = mk(M, 6, ["4.5"], "Using AI responsibly", SRC,
 head("AI as an assistant, not an authority", ["AI tools can draft scripts, regexes, playbooks and documentation quickly. They can also be confidently wrong or leak data if used carelessly."],
      ("Expect best-practice questions: review, verify, data governance.", ""),
      ["Identify good AI use cases for Linux admins", "Apply review and verification before use", "Protect data when using AI tools"],
      ("Classic: AI-written script = review and test before running; never paste secrets.", "")) + [
  S("concept", "Conceptual explanation", "Good uses", [
    UL("Drafting scripts, regexes and infrastructure-as-code.", "Explaining unfamiliar commands or errors.", "Writing documentation and comments.", "Suggesting compliance or security review points.", "Code optimisation and linting suggestions."),
    C("must", "You remain responsible for anything you run, commit or deploy.", "")], ""),
  S("technical", "Technical explanation", "Best practices", [
    T(["Practice", "Why"], ["Review before copy/paste", "AI output can be wrong or unsafe"], ["Test on non-production", "Catch destructive mistakes"], ["Data governance", "Don't paste secrets, keys, customer data or proprietary code into public tools"],
      ["Understand LLM training risks", "Inputs may be stored or used for training"], ["Human in the loop", "A person approves changes"]),
    C("tip", "Use approved enterprise AI tools with data protections where available.", "")], ""),
  S("example", "Real-world example", "The cleanup script", [
    LOG("# AI suggested:", "find / -name '*.log' -mtime +7 -delete", "# Review: '/' matches application data and system logs everywhere", "# Safer, tested on staging:", "find /var/log/app -name '*.log' -mtime +7 -print   # then -delete"),
    C("compare", "Review narrowed the scope; printing first verified the targets.", "")], ""),
  S("check1", "Knowledge checkpoint", "Checkpoint", [
    CHK("c1", "An AI assistant writes an Ansible playbook. What should happen before it runs in production?", ["Review it, run in check mode and test on staging", "Run it immediately to save time", "Ask the AI if it's safe and trust the answer", "Paste production secrets so it can be completed"], 0,
        ["Correct.", "Skips verification.", "The AI can't verify its own output reliably.", "Exposes secrets."], "Verify.",
        [("Which data is safe to paste into a public AI tool?", ["A generic error message with names removed", "The team's private SSH keys for review", "A customer database export for analysis", "The contents of /etc/shadow for a check"], 0,
          ["Correct.", "Secret.", "Sensitive.", "Secret hashes."])])], ""),
 ] + tail(["'AI output is tested.' It isn't; you test it.", "'Public AI tools are private.' Inputs may be stored.", "'AI replaces review.' It speeds drafting; review stays."],
          ("Keep a human approval step for AI-assisted changes.", ""), ["Use cases: code, regex, IaC, docs, review, linting.", "Review, verify, test.", "Protect data; human in the loop."],
          [("What should you do with an AI-suggested regular expression?", ["Test it against valid and invalid samples", "Use it directly in production", "Remove its anchors to make it flexible", "Ask a second AI and skip testing"], 0,
            ["Correct.", "Untested.", "Changes its meaning.", "Still untested."]),
           ("Why avoid pasting proprietary code into public AI tools?", ["It may be stored or used to train models", "AI tools can't read or parse source code", "Pasting it makes the compiled code slower", "Pasting it removes the code from the Git repo"], 0,
            ["Correct.", "They can.", "Not related.", "Not related."]),
           ("Who is accountable for an AI-drafted script that deletes data by mistake?", ["The admin who ran it", "The AI tool", "The AI vendor's support team", "Nobody"], 0,
            ["Correct.", "Tools aren't accountable.", "Not responsible for your actions.", "Someone always is."]),
           ("Which is a good AI use case for Linux admins?", ["Drafting documentation for a new service", "Approving production changes alone", "Storing root passwords", "Choosing which patches to skip without review"], 0,
            ["Correct.", "Needs a human.", "Never.", "Needs review."]),
           ("Which control helps when staff use AI at work?", ["Approved tools with data protections", "Banning staff from writing documentation", "Sharing one AI account and its password", "Disabling logging of how AI is used"], 0,
            ["Correct.", "Documentation isn't the risk and helps operations.", "Poor accountability.", "Removes oversight."])], "Module 13 complete."))

LESSONS = [L1, L2, L3, L4, L5, L6]
