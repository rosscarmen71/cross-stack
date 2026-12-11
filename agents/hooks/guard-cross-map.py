#!/usr/bin/env python3
"""PreToolUse hook that keeps the chat /cross-map was started in from writing product code.

Usage, from the skill's frontmatter, with the matcher "Edit|Write|MultiEdit|NotebookEdit|Bash":
    python3 guard-cross-map.py

File writes. A target's roots are the nearest folder at or above it (after ~, .. and symlinks are
resolved) that holds a .git entry, and CLAUDE_PROJECT_DIR when the target is inside it: a project
can be a subfolder of a repository. A target outside any root is allowed. Inside a root only the
paths in ALLOWED_PATHS may change. The /cross-prototype working folder ($CROSS_PROTOTYPE_HOME, or
~/.cache/cross-prototype) is always allowed, also when a .git above it, such as one in the home folder,
makes it look like part of a project.

Shell commands. Checked on a best-effort basis only, so a determined command can get past them.
  - Plain writes to a refused path are refused: redirections, tee, sed -i, rm, touch, git rm, git mv, and the
    destination of cp, mv, install and ln (mv also its sources). Plain `cd` is followed. A path
    with an unexpanded $ or backtick cannot be resolved and is allowed.
  - git commit only on a branch named cross/job-map-... (the map's PR) or prototype/..., git push
    only to explicit cross/job-map-... or prototype/... branches with no force, and push --delete
    only of cross/job-map-... branches.
  - git merge only of origin/<the remote's default branch>, with only --no-edit or -m, while on a
    cross/job-map-... branch.
  - gh pr create or new only with --head cross/job-map-...; gh pr merge <n> --merge only when
    gh pr view <n> says its head is a cross/job-map-... branch.
  - git rebase, cherry-pick, revert, am, pull, apply, restore and reset are refused.
  - Everything else is allowed. A command that cannot be tokenised is allowed.

A refused call exits with code 2 and the reason on stderr, which Claude Code shows to the agent.
Claude Code does not apply a skill's hook to the agents the chat starts (tested on 2.1.197), so
those agents are not covered.
"""
import glob
import json
import os
import re
import shlex
import subprocess
import sys

ALLOWED_PATHS = (
    re.compile(r"(maps|plan|research|prototypes|survey)(/.*)?"),
    re.compile(r"(.*/)?GLOSSARY(-MAP)?\.md"),
    re.compile(r"(.*/)?docs/adr/.*"),
    re.compile(r"\.git/info/exclude"),
    re.compile(r"\.git/cross/job-pr-events\.md"),
    re.compile(r"\.cross-worktrees/scratch-cross-job-map-[^/]+/.*"),
)
WRITE_TOOLS = {"Edit", "Write", "MultiEdit", "NotebookEdit"}
FILE_WRITERS = {"rm": "all", "touch": "all", "tee": "all", "mv": "all", "cp": "last", "install": "last", "ln": "last"}
GIT_REFUSED = {"rebase", "cherry-pick", "revert", "am", "pull", "apply", "restore", "reset"}
GIT_VALUE_OPTIONS = {"-C", "-c", "--git-dir", "--work-tree", "--namespace", "--super-prefix", "--config-env"}
PUSH_VALUE_OPTIONS = {"-o", "--push-option", "--repo", "--receive-pack", "--exec"}
PUSH_REFUSED_FLAGS = {"--all", "--mirror", "--tags", "--delete", "--force", "--force-with-lease", "--force-if-includes", "--follow-tags"}
SHELLS = {"bash", "sh", "zsh", "dash"}
WRAPPERS = {"command", "builtin", "exec", "env", "sudo", "nohup", "time", "!", "{", "}",
            "if", "then", "else", "elif", "do", "while", "until"}
MAP_BRANCH = r"cross/job-map-[^*?\[\s]+"
COMMIT_BRANCH = re.compile(r"prototype/.+|" + MAP_BRANCH)
PUSH_TARGET = re.compile(r"prototype/[^*?\[\s]+|" + MAP_BRANCH)
OPERATOR = re.compile(r"[();<>|&]+")
WRAPPER_VALUE_OPTIONS = {"-u", "-g", "-C", "-U"}
SYNTAX = {char: chr(0xE000 + i) for i, char in enumerate(";<>|&()")}
UNMASK = str.maketrans({masked: char for char, masked in SYNTAX.items()})
ASSIGNMENT = re.compile(r"[A-Za-z_]\w*=")
HEREDOC = re.compile(r"(?<!<)<<(?!<)-?\s*(['\"]?)([\w.-]+)\1")

NOT_CODE = (
    "cross-map never writes product code. It may change only maps/, plan/, research/, prototypes/, survey/, "
    "GLOSSARY.md, GLOSSARY-MAP.md, docs/adr/, .git/info/exclude and its map PR's scratch folder "
    "(.cross-worktrees/scratch-cross-job-map-.../). Open a new chat to build."
)
GIT_RULE = "cross-map commits only to its map's PR (cross/job-map-…) and to prototype/… branches."


def deny(reason):
    sys.stderr.write(reason + "\n")
    sys.exit(2)


def resolve(path, cwd):
    if cwd is None and not path.startswith(("/", "~")):
        return None
    return os.path.realpath(os.path.join(cwd or "/", os.path.expanduser(path)))


def unresolvable(path):
    return "$" in path or "`" in path


def project_roots(path):
    roots, folder = [], path
    while folder != os.path.dirname(folder):
        if os.path.exists(os.path.join(folder, ".git")):
            roots.append(folder)
            break
        folder = os.path.dirname(folder)
    project = os.environ.get("CLAUDE_PROJECT_DIR")
    if project:
        project = os.path.realpath(project)
        if path == project or path.startswith(project + os.sep):
            roots.append(project)
    return roots


def prototype_home():
    return os.path.realpath(os.environ.get("CROSS_PROTOTYPE_HOME") or os.path.expanduser("~/.cache/cross-prototype"))


def check_write(path, cwd):
    target = resolve(path, cwd)
    home = prototype_home()
    if target and (target == home or target.startswith(home + os.sep)):
        return
    roots = project_roots(target) if target else []
    inside = [os.path.relpath(target, root).replace(os.sep, "/") for root in roots]
    if inside and not any(allowed.fullmatch(rel) for allowed in ALLOWED_PATHS for rel in inside):
        deny(NOT_CODE)


def strip_heredocs(text):
    lines, kept, i = text.split("\n"), [], 0
    while i < len(lines):
        line = lines[i]
        kept.append(line)
        i += 1
        for marker in HEREDOC.finditer(line):
            end = next((j for j in range(i, len(lines)) if lines[j].strip() == marker.group(2)), None)
            if end is not None:
                i = end + 1
    return "\n".join(kept)


def separate_lines_and_mask_quoted_syntax(text):
    """Drop comments, turn each unquoted newline into ; and hide shell operators that are quoted or escaped."""
    out, quote, escaped, comment = [], None, False, False
    for char in re.sub(r"\\\n", " ", text):
        if comment and char != "\n":
            continue
        comment = False
        if escaped:
            escaped = False
            char = SYNTAX.get(char, char)
        elif char == "\\" and quote != "'":
            escaped = True
        elif quote:
            quote = None if char == quote else quote
            char = SYNTAX.get(char, char)
        elif char in "'\"":
            quote = char
        elif char == "#" and (not out or out[-1][-1].isspace()):
            comment = True
            continue
        elif char == "\n":
            char = " ; "
        out.append(char)
    return "".join(out)


def tokenise(command):
    lexer = shlex.shlex(separate_lines_and_mask_quoted_syntax(strip_heredocs(command)), posix=True, punctuation_chars=True)
    lexer.whitespace_split = True
    lexer.commenters = ""
    try:
        return list(lexer)
    except ValueError:
        return None


def segments(tokens):
    """Yield (words, redirect targets) for each command in the token list."""
    words, redirects, i = [], [], 0
    while i < len(tokens):
        token = tokens[i]
        i += 1
        if not OPERATOR.fullmatch(token):
            words.append(token.translate(UNMASK))
        elif "(" in token or ")" in token or not ("<" in token or ">" in token):
            yield words, redirects
            words, redirects = [], []
        else:
            target = tokens[i].translate(UNMASK) if i < len(tokens) else None
            i += 1
            duplicates_fd = token.endswith("&") and target is not None and re.fullmatch(r"\d+|-", target)
            if ">" in token and target is not None and not duplicates_fd:
                redirects.append(target)
            if words and words[-1].isdigit():
                words.pop()
    yield words, redirects


def operands(args, value_options=()):
    found, options, i = [], True, 0
    while i < len(args):
        arg = args[i]
        i += 1
        if options and arg == "--":
            options = False
        elif options and arg in value_options:
            i += 1
        elif not options or arg == "-" or not arg.startswith("-"):
            found.append(arg)
    return found


def option_value(args, short, long):
    for i, arg in enumerate(args):
        if arg in (short, long) and i + 1 < len(args):
            return args[i + 1]
        if arg.startswith(long + "="):
            return arg.split("=", 1)[1]
    return None


def strip_wrappers(words):
    wrapped = False
    while words:
        if ASSIGNMENT.match(words[0]) or words[0] in WRAPPERS:
            wrapped, skip = True, 1
        elif wrapped and words[0].startswith("-"):
            skip = 2 if words[0] in WRAPPER_VALUE_OPTIONS else 1
        else:
            break
        words = words[skip:]
    return words


def change_dir(args, cwd):
    found = operands(args)
    path = found[0] if found else "~"
    if cwd is None or unresolvable(path) or path == "-":
        return None
    return resolve(path, cwd)


def current_branch(folder):
    if folder is None:
        return None
    try:
        result = subprocess.run(
            ["git", "-C", folder, "symbolic-ref", "--short", "HEAD"],
            capture_output=True, text=True, timeout=10,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    return result.stdout.strip() if result.returncode == 0 else None


def check_commit(folder):
    branch = current_branch(folder)
    if branch is None:
        deny("cross-map cannot tell which folder and branch this commit is on. Use a literal path, as in git -C <path> commit. " + GIT_RULE)
    if not COMMIT_BRANCH.fullmatch(branch):
        deny(GIT_RULE + " This folder is on branch " + branch + ".")


def refused_push_flag(arg):
    if arg.split("=")[0] in PUSH_REFUSED_FLAGS:
        return True
    return re.fullmatch(r"-[A-Za-z]+", arg) is not None and bool(set(arg[1:]) & {"f", "d"})


def check_delete_push(args):
    for arg in args:
        if arg not in ("--delete", "-d") and refused_push_flag(arg):
            deny(GIT_RULE + " " + arg + " is not allowed: no force, --all, --mirror or --tags.")
    found = operands(args, PUSH_VALUE_OPTIONS)
    if len(found) < 2 or not all(re.fullmatch(MAP_BRANCH, re.sub(r"^refs/heads/", "", ref)) for ref in found[1:]):
        deny(GIT_RULE + " It deletes only its map's merged branches (cross/job-map-…).")


def check_push(args):
    if "--delete" in args or "-d" in args:
        check_delete_push(args)
        return
    for arg in args:
        if refused_push_flag(arg):
            deny(GIT_RULE + " " + arg + " is not allowed: no force, delete, --all, --mirror or --tags.")
    found = operands(args, PUSH_VALUE_OPTIONS)
    if len(found) < 2:
        deny(GIT_RULE + " Push with an explicit remote and branch.")
    for refspec in found[1:]:
        destination = re.sub(r"^refs/heads/", "", refspec.split(":")[-1])
        if refspec.startswith(("+", ":")) or not PUSH_TARGET.fullmatch(destination):
            deny(GIT_RULE + " Cannot push " + refspec + ".")


def git_output(folder, *args):
    if folder is None:
        return None
    try:
        result = subprocess.run(["git", "-C", folder, *args], capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return result.stdout.strip() if result.returncode == 0 else None


def check_merge(args, folder):
    branch = current_branch(folder)
    if branch is None or not re.fullmatch(MAP_BRANCH, branch):
        deny(GIT_RULE + " git merge is allowed only on its map's branch (cross/job-map-…).")
    default = git_output(folder, "symbolic-ref", "refs/remotes/origin/HEAD")
    expected = "origin/" + default.split("/")[-1] if default else None
    found = operands(args, {"-m"})
    if expected is None or found != [expected] or any(a.startswith("-") and a not in ("--no-edit", "-m") for a in args):
        deny(GIT_RULE + " git merge takes in only " + (expected or "origin/<default branch>") + ", with --no-edit or -m.")


def check_git(args, cwd):
    folder, i = cwd, 0
    while i < len(args) and args[i].startswith("-"):
        option = args[i].split("=")[0]
        if option in ("--git-dir", "--work-tree"):
            folder = None
        if option == "-C":
            path = args[i + 1] if i + 1 < len(args) else None
            folder = None if folder is None or path is None or unresolvable(path) else resolve(path, folder)
        i += 2 if option in GIT_VALUE_OPTIONS and "=" not in args[i] else 1
    if i >= len(args):
        return
    subcommand, rest = args[i], args[i + 1:]
    if subcommand in GIT_REFUSED:
        deny(GIT_RULE + " git " + subcommand + " is not allowed.")
    if subcommand in ("rm", "mv"):
        for path in operands(rest):
            if not unresolvable(path):
                check_write(path, folder)
    if subcommand == "commit":
        check_commit(folder)
    if subcommand == "merge":
        check_merge(rest, folder)
    if subcommand == "push":
        check_push(rest)


def check_gh(args):
    action = operands(args, {"-R", "--repo"})[:2]
    if action in (["pr", "create"], ["pr", "new"]):
        head = option_value(args, "-H", "--head")
        if head is None or not re.fullmatch(MAP_BRANCH, head):
            deny(GIT_RULE + " It opens a pull request only with --head cross/job-map-….")
    if action == ["pr", "merge"]:
        check_pr_merge(args)


def check_pr_merge(args):
    found = operands(args, {"-R", "--repo", "-b", "--body", "-F", "--body-file", "-t", "--subject",
                            "-A", "--author-email", "--match-head-commit"})[2:]
    number = found[0].lstrip("#") if len(found) == 1 else ""
    flags = {a.split("=")[0] for a in args if a.startswith("-")}
    if not number.isdigit() or not flags & {"--merge", "-m"} or flags & {"--squash", "-s", "--rebase", "-r", "--admin", "--auto"}:
        deny(GIT_RULE + " It merges only its map's PR, by number, with --merge, on the user's \"merge it\".")
    repo = option_value(args, "-R", "--repo")
    command = ["gh", "pr", "view", number, "--json", "headRefName", "-q", ".headRefName"] + (["--repo", repo] if repo else [])
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=20)
    except (OSError, subprocess.TimeoutExpired):
        result = None
    if result is None or result.returncode != 0 or not re.fullmatch(MAP_BRANCH, result.stdout.strip()):
        deny(GIT_RULE + " It merges only its map's PR (cross/job-map-…), and #" + number + " is not one, or gh could not say.")


def written_paths(name, args):
    if FILE_WRITERS[name] == "all":
        return operands(args)
    directory = option_value(args, "-t", "--target-directory")
    return [directory] if directory else operands(args)[-1:]


def sed_in_place_files(args, cwd):
    in_place = any(arg.startswith("--in-place") or re.fullmatch(r"-[A-Za-z]*i.*", arg) for arg in args)
    if not in_place:
        return []
    return [arg for arg in operands(args) if arg and not unresolvable(arg) and glob.glob(resolve(arg, cwd) or "")]


def check_bash(command, cwd):
    tokens = tokenise(command)
    if tokens is None:
        return
    for words, redirects in segments(tokens):
        for target in redirects:
            if not unresolvable(target):
                check_write(target, cwd)
        words = strip_wrappers(words)
        if not words:
            continue
        name, args = os.path.basename(words[0]), words[1:]
        paths = []
        if name in ("cd", "pushd"):
            cwd = change_dir(args, cwd)
        elif name == "popd":
            cwd = None
        elif name in FILE_WRITERS:
            paths = written_paths(name, args)
        elif name == "sed":
            paths = sed_in_place_files(args, cwd)
        elif name == "git":
            check_git(args, cwd)
        elif name == "gh":
            check_gh(args)
        elif name == "eval":
            check_bash(" ".join(args), cwd)
        elif name in SHELLS:
            for i, arg in enumerate(args[:-1]):
                if re.fullmatch(r"-[A-Za-z]*c[A-Za-z]*", arg):
                    check_bash(args[i + 1], cwd)
                    break
        for path in paths:
            if not unresolvable(path):
                check_write(path, cwd)


def main():
    try:
        data = json.load(sys.stdin)
    except ValueError:
        return
    tool_input = data.get("tool_input") or {}
    cwd = data.get("cwd") or os.getcwd()
    if data.get("tool_name") in WRITE_TOOLS:
        path = tool_input.get("file_path") or tool_input.get("notebook_path")
        if path:
            check_write(path, cwd)
    elif data.get("tool_name") == "Bash":
        check_bash(tool_input.get("command") or "", cwd)


if __name__ == "__main__":
    main()
