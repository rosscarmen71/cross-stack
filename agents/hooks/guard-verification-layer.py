#!/usr/bin/env python3
"""PreToolUse hook for the cross-execute agents (ADR 0003, ADR 0005).

Usage, from an agent definition's frontmatter:
    python3 guard-verification-layer.py <agent name>

cross-execute-sub-chef  may not read, search or edit the Verification Layer, may not run
                        Checks, and may only edit files under .cross-worktrees/ that are
                        not plan files, except a plan file the entry's file list names. Inside
                        a worktree that has a file list, it may only edit the files on that list.
cross-runner-chef       every agent an Execution Sub-agent starts, other than its judge or Verification Handler.
                        Same rules as cross-execute-sub-chef. Claude Code does not apply
                        an agent's hook to the agents it starts, so these carry their own.
                        Neither may read, search or name in a shell command a plan's
                        layer/ folder (plan/*/layer/), where judges keep saved tricks and proofs.
cross-execute-chef      may not edit the Verification Layer and may not run Checks.
cross-verification-chef inside a worktree under .cross-worktrees/, may edit only the
                        Verification Layer. In the Plan Branch's worktree (cross-plan-<id>)
                        and elsewhere it is not limited, since it builds
                        the layer before the layer's paths are recorded.

Plan files are everything under plan/plan-*. Any other folder named plan is product code.

The Verification Layer's paths come from every plan/plan-*/verification-layer-paths.txt
in the project root, written by the Execution Agent after step 2: one path per line,
relative to the project root, and `command: <command>` lines for commands that run Checks. In a one-set
project the paths include coverage/, every Area folder and every Check file outside them.
A `builder-tests: <command>` line names the command that runs only the Builder Tests. A builder or a
runner may run a command that starts with it, on its own, when every path it names is outside the
layer. For the Execution Agent it counts as a `command:` line.

An entry's file list is plan/plan-*/file-scopes/<worktree folder>.txt, written by the
Execution Agent when it starts the entry: one path, folder or glob per line, relative to the
worktree. A worktree with no file list (such as a scratch folder) is not limited by one.

A refused call exits with code 2 and the reason on stderr, which Claude Code shows to the
agent. Shell commands are checked on a best-effort basis only.
"""
import fnmatch
import glob
import json
import os
import re
import sys

WORKTREES = ".cross-worktrees"
EXEMPT_NESTED = {"cross-judge-chef", "cross-verification-chef"}
SUB_AGENT_RULES = {"cross-execute-sub-chef", "cross-runner-chef"}
WRITE_TOOLS = {"Edit", "Write", "MultiEdit", "NotebookEdit"}
SEARCH_TOOLS = {"Grep", "Glob"}
NAME_ONLY_GREP_MODES = {None, "files_with_matches", "count"}
SHELL_JOINS = re.compile(r"[;&|`\n]|\$\(|[<>]\(")
HIDDEN_FROM_BUILDERS = ("plan", "*", "layer")
HIDDEN_REASON = "saved tricks and proofs under plan/*/layer/ are never opened by the agent doing the work."


def deny(reason):
    sys.stderr.write(reason + "\n")
    sys.exit(2)


def project_root(data):
    """The project the call is about: found from the path it touches, then from where it runs.

    Claude Code sets CLAUDE_PROJECT_DIR to the folder the session was started in, which may be
    a subfolder of the project or another project altogether, so it is only the last resort.
    """
    tool_input = data.get("tool_input") or {}
    cwd = data.get("cwd") or os.getcwd()
    hints = [tool_input.get(key) for key in ("file_path", "notebook_path", "path")]
    if data.get("tool_name") == "Bash":
        tokens = re.split(r"[\s=<>|;&()`\"']+", tool_input.get("command", ""))
        hints += [token for token in tokens if token.startswith(("/", "~"))]
    candidates = [absolute(hint, cwd) for hint in hints if hint]
    candidates += [cwd, os.environ.get("CLAUDE_PROJECT_DIR"), os.getcwd()]
    marker = os.sep + WORKTREES + os.sep
    for candidate in candidates:
        if not candidate:
            continue
        candidate = os.path.normpath(os.path.abspath(candidate))
        if marker in candidate + os.sep:
            return (candidate + os.sep).split(marker)[0]
        found = holds_plans(candidate)
        if found:
            return found
    return os.path.normpath(os.path.abspath(os.environ.get("CLAUDE_PROJECT_DIR") or cwd))


def holds_plans(folder):
    """The nearest folder at or above this one that holds plan/plan-*, or None."""
    while True:
        if glob.glob(os.path.join(folder, "plan", "plan-*")):
            return folder
        parent = os.path.dirname(folder)
        if parent == folder:
            return None
        folder = parent


def load_layer(root):
    paths, commands = [], []
    for name in glob.glob(os.path.join(root, "plan", "*", "verification-layer-paths.txt")):
        with open(name) as handle:
            for line in handle:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                if line.startswith("command:"):
                    command = line[len("command:"):].strip()
                    if command:
                        commands.append(command)
                    continue
                if line.startswith("builder-tests:"):
                    continue
                if line.startswith("./"):
                    line = line[2:]
                line = line.rstrip("/")
                if line:
                    paths.append(line)
    return paths, commands


def load_builder_tests(root):
    """The `builder-tests:` commands of every paths file."""
    commands = []
    for name in glob.glob(os.path.join(root, "plan", "*", "verification-layer-paths.txt")):
        with open(name) as handle:
            for line in handle:
                line = line.strip()
                if line.startswith("builder-tests:"):
                    command = line[len("builder-tests:"):].strip()
                    if command:
                        commands.append(command)
    return commands


def own_tests_run(command, builder_tests, cwd):
    """The folder a builder-tests command runs in and the part after it, or None.

    The command is one of the `builder-tests:` commands, then only its arguments, optionally after
    one `cd <folder> &&`. Anything joined to it (; & | ` $( and the like) makes it an ordinary command.
    """
    command = command.strip()
    match = re.match(r"cd\s+(\S+)\s*&&\s*", command)
    if match:
        cwd = absolute(match.group(1).strip("\"'"), cwd)
        command = command[match.end():]
    for prefix in builder_tests:
        rest = command[len(prefix):]
        if command.startswith(prefix) and (not rest or rest[0].isspace()) and not SHELL_JOINS.search(rest):
            return cwd, rest
    return None


def load_file_list(root, worktree):
    """The entry's file list for a worktree folder, or None when it has none."""
    names = glob.glob(os.path.join(root, "plan", "*", "file-scopes", worktree + ".txt"))
    helper = re.match(r"^(.+)-h\d+$", worktree)
    if not names and helper:
        names = glob.glob(os.path.join(root, "plan", "*", "file-scopes", helper.group(1) + ".txt"))
    if not names:
        return None
    entries = []
    for name in names:
        with open(name) as handle:
            for line in handle:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                if line.startswith("./"):
                    line = line[2:]
                entries.append(line.rstrip("/"))
    return entries


def on_file_list(rel, entries):
    return any(under(rel, entry) or fnmatch.fnmatch(rel, entry) for entry in entries)


def on_worktree_file_list(root, worktrees, target):
    """True when target is in a worktree whose entry's file list names it."""
    if not target.startswith(worktrees):
        return False
    parts = target[len(worktrees):].split(os.sep, 1)
    entries = load_file_list(root, parts[0])
    return entries is not None and len(parts) == 2 and on_file_list(parts[1], entries)


def checkout_root(path):
    folder = path
    while True:
        if os.path.exists(os.path.join(folder, ".git")):
            return folder
        parent = os.path.dirname(folder)
        if parent == folder:
            return None
        folder = parent


def relative(path):
    """The path relative to the checkout (project root or worktree) that holds it."""
    root = checkout_root(path)
    if root is None:
        return None
    return os.path.relpath(path, root)


def under(rel, prefix):
    return rel == prefix or rel.startswith(prefix + "/")


def in_layer(path, layer):
    rel = relative(path)
    return rel is not None and any(under(rel, p) for p in layer)


def contains_layer(path, layer):
    """True when the folder holds part of the layer, so a search of it would reach the layer."""
    rel = relative(path)
    if rel is None:
        return False
    if rel == ".":
        return bool(layer)
    return any(under(p, rel) for p in layer)


def hidden(path):
    """True when the path is in plan/*/layer/ of its checkout. A wildcard in the path counts as reaching it."""
    rel = relative(path)
    if rel is None:
        return False
    parts = rel.split(os.sep)
    return len(parts) >= len(HIDDEN_FROM_BUILDERS) and all(
        fnmatch.fnmatch(part, want) or fnmatch.fnmatch(want, part) for part, want in zip(parts, HIDDEN_FROM_BUILDERS))


def holds_hidden(folder):
    """True when a plan/*/layer/ folder exists inside this folder, so a search of it would reach it."""
    rel = relative(folder)
    if rel is None:
        return False
    parts = [] if rel == "." else rel.split(os.sep)
    if len(parts) >= len(HIDDEN_FROM_BUILDERS):
        return hidden(folder)
    if not all(fnmatch.fnmatch(part, want) for part, want in zip(parts, HIDDEN_FROM_BUILDERS)):
        return False
    return bool(glob.glob(os.path.join(folder, *HIDDEN_FROM_BUILDERS[len(parts):])))


def absolute(path, cwd):
    path = os.path.expanduser(path)
    if not os.path.isabs(path):
        path = os.path.join(cwd, path)
    return os.path.normpath(path)


def before_wildcard(text):
    match = re.search(r"[*?\[{]", text)
    return text[: match.start()] if match else text


def main():
    if len(sys.argv) < 2:
        return
    agent = sys.argv[1]
    data = json.load(sys.stdin)
    nested = data.get("agent_type")
    if nested and nested != agent:
        # A judge or a Verification Handler is governed by its own definition. So is anything
        # the Execution Agent starts. Any other agent an Execution Sub-agent starts, such as
        # an arena runner, is held to the Execution Sub-agent's rules.
        if agent not in SUB_AGENT_RULES or nested in EXEMPT_NESTED:
            return
    tool = data.get("tool_name", "")
    tool_input = data.get("tool_input") or {}
    cwd = data.get("cwd") or os.getcwd()
    root = project_root(data)
    layer, commands = load_layer(root)
    sub_agent = agent in SUB_AGENT_RULES
    refused = "Refused by the cross-execute guard (ADR 0005): "

    if agent == "cross-verification-chef":
        target = tool_input.get("file_path") or tool_input.get("notebook_path") or ""
        if tool in WRITE_TOOLS and target and layer:
            target = absolute(target, cwd)
            worktrees = os.path.join(root, WORKTREES) + os.sep
            plan_worktree = re.match(r"cross-plan-\d+$", target[len(worktrees):].split(os.sep, 1)[0])
            if target.startswith(worktrees) and not plan_worktree and not in_layer(target, layer):
                deny(refused + "a Verification Handler changes only the Verification Layer, never product code.")
        return

    if tool == "Bash":
        command = tool_input.get("command", "")
        builder_tests = load_builder_tests(root)
        own_tests = own_tests_run(command, builder_tests, cwd) if sub_agent else None
        if not sub_agent:
            commands = commands + builder_tests
        # With a builder-tests command known, a builder is told first which path of its command is
        # in the layer. Without one, every answer is as before.
        paths_first = sub_agent and bool(builder_tests)
        for check_command in commands:
            if check_command in command and not own_tests and not paths_first:
                deny(refused + "only a judge runs Checks. Ask for a verification instead.")
        if sub_agent:
            for raw in re.split(r"[\s=<>|;&()`\"']+", command):
                token = before_wildcard(raw)
                if not token or token.startswith("-") or ("/" not in token and not token.startswith("~")):
                    continue
                if in_layer(absolute(token, cwd), layer):
                    deny(refused + token + " is part of the Verification Layer, which you never open.")
                if hidden(absolute(raw, cwd)):
                    deny(refused + raw + ": " + HIDDEN_REASON)
        for check_command in commands:
            if check_command in command and not own_tests:
                deny(refused + "only a judge runs Checks. Ask for a verification instead.")
        if own_tests:
            # The runner collects tests from every folder it is given, so a folder that holds part of
            # the layer is refused too, and a bare name such as `test` is a path to it.
            run_in, rest = own_tests
            if in_layer(run_in, layer) or (relative(run_in) not in (None, ".") and contains_layer(run_in, layer)):
                deny(refused + run_in + " holds part of the Verification Layer, which you never open.")
            for token in re.split(r"[\s=<>|;&()`\"']+", rest):
                token = before_wildcard(token)
                path = absolute(token, run_in)
                if token and not token.startswith("-") and (in_layer(path, layer) or contains_layer(path, layer)):
                    deny(refused + token + " is part of the Verification Layer, which you never open.")
        return

    if tool in WRITE_TOOLS:
        target = tool_input.get("file_path") or tool_input.get("notebook_path") or ""
        if not target:
            return
        target = absolute(target, cwd)
        if in_layer(target, layer):
            deny(refused + "only a Verification Handler changes the Verification Layer.")
        if sub_agent:
            rel = relative(target) or ""
            worktrees = os.path.join(root, WORKTREES) + os.sep
            if rel.startswith("plan/plan-") and not on_worktree_file_list(root, worktrees, target):
                deny(refused + "only the Execution Agent writes the plan files, except those on your entry's file list. Put it in your report.")
            if not target.startswith(worktrees):
                deny(refused + "work only inside your worktree under " + WORKTREES + "/.")
            parts = target[len(worktrees):].split(os.sep, 1)
            entries = load_file_list(root, parts[0])
            if entries is not None and (len(parts) < 2 or not on_file_list(parts[1], entries)):
                deny(refused + "this file is not on your entry's file list. Do not edit it: report that the work needs it.")
        return

    if not sub_agent:
        return

    if tool == "Read":
        target = tool_input.get("file_path", "")
        if target and in_layer(absolute(target, cwd), layer):
            deny(refused + "the Verification Layer, its Coverage Maps and the Evidence are never opened by the agent doing the work.")
        if target and hidden(absolute(target, cwd)):
            deny(refused + HIDDEN_REASON)
        return

    if tool in SEARCH_TOOLS:
        base = absolute(tool_input.get("path") or cwd, cwd)
        pattern = tool_input.get("pattern", "") if tool == "Glob" else tool_input.get("glob", "")
        prefix = before_wildcard(pattern or "")
        if in_layer(base, layer) or (prefix and in_layer(absolute(prefix, base), layer)):
            deny(refused + "do not search the Verification Layer.")
        if hidden(base) or (pattern and hidden(absolute(pattern, base))):
            deny(refused + HIDDEN_REASON)
        if tool == "Grep" and holds_hidden(base) and tool_input.get("output_mode") not in NAME_ONLY_GREP_MODES:
            deny(refused + "this search would show lines of saved tricks or proofs under plan/*/layer/. Search a narrower folder, or list matching files only.")
        if tool == "Grep" and contains_layer(base, layer) and tool_input.get("output_mode") not in NAME_ONLY_GREP_MODES:
            deny(refused + "this search would show lines of the Verification Layer. Search a narrower folder, or list matching files only.")
        return


if __name__ == "__main__":
    main()
