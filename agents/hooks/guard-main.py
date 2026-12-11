#!/usr/bin/env python3
"""PreToolUse hook that keeps the agents of a /cross-execute run from merging into main (ADR 0039).

Usage, from the frontmatter of cross-execute-chef, cross-execute-sub-chef, cross-runner-chef,
cross-verification-chef and cross-mode-chef,
with the matcher "Bash":
    python3 guard-main.py <agent name>

Main is main, master, and the branch `git symbolic-ref refs/remotes/origin/HEAD` names in the
command's folder. Refused:
  - gh pr merge.
  - gh api with a path ending in /merge or /merges, a change to refs/heads/<main>, or a GraphQL
    mergePullRequest, mergeBranch or enablePullRequestAutoMerge.
  - git push whose refspec destination or --delete target is main, or that pushes --all or
    --mirror. With no refspec, or the refspec HEAD or @, the destination is the branch checked
    out in the command's folder, and the branch it pushes to when one is set.
Everything else is allowed. Task PRs are merged by moving the Plan Branch and pushing it, which
stays allowed.

Shell commands are checked on a best-effort basis only. Plain `cd`, `git -C`, wrappers such as
env and sudo, `sh -c` and eval are followed. A folder with an unexpanded $ or backtick cannot be
resolved, and a push from it with no refspec is allowed. A command that cannot be tokenised is
allowed.

A refused call exits with code 2 and the reason on stderr, which Claude Code shows to the agent.
"""
import fnmatch
import json
import os
import re
import shlex
import subprocess
import sys

REASON = "Only the user merges into main (ADR 0039). Task PRs are merged by moving the Plan Branch, never with gh pr merge."
MAIN_NAMES = ("main", "master")
GIT_VALUE_OPTIONS = {"-C", "-c", "--git-dir", "--work-tree", "--namespace", "--super-prefix", "--config-env"}
PUSH_VALUE_OPTIONS = {"-o", "--push-option", "--repo", "--receive-pack", "--exec"}
GH_API_VALUE_OPTIONS = {"-X", "--method", "-f", "--raw-field", "-F", "--field", "-H", "--header", "--input",
                        "-q", "--jq", "-t", "--template", "--hostname", "--cache", "-p", "--preview"}
GH_API_WRITES = {"-f", "--raw-field", "-F", "--field", "--input"}
GRAPHQL_MERGES = re.compile(r"\b(mergePullRequest|mergeBranch|enablePullRequestAutoMerge)\b")
SHELLS = {"bash", "sh", "zsh", "dash"}
WRAPPERS = {"command", "builtin", "exec", "env", "sudo", "nohup", "time", "!", "{", "}",
            "if", "then", "else", "elif", "do", "while", "until"}
WRAPPER_VALUE_OPTIONS = {"-u", "-g", "-C", "-U"}
OPERATOR = re.compile(r"[();<>|&]+")
SYNTAX = {char: chr(0xE000 + i) for i, char in enumerate(";<>|&()")}
UNMASK = str.maketrans({masked: char for char, masked in SYNTAX.items()})
ASSIGNMENT = re.compile(r"[A-Za-z_]\w*=")
HEREDOC = re.compile(r"(?<!<)<<(?!<)-?\s*(['\"]?)([\w.-]+)\1")


def deny():
    sys.stderr.write(REASON + "\n")
    sys.exit(2)


def unresolvable(path):
    return "$" in path or "`" in path


def resolve(path, cwd):
    if cwd is None or unresolvable(path):
        return None
    return os.path.realpath(os.path.join(cwd, os.path.expanduser(path)))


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
    """Drop comments, turn each unquoted newline and backtick into ; and hide quoted or escaped shell operators."""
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
        elif char in "\n`":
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


def commands(tokens):
    words, i = [], 0
    while i < len(tokens):
        token = tokens[i]
        i += 1
        if not OPERATOR.fullmatch(token):
            words.append(token.translate(UNMASK))
        elif "(" in token or ")" in token or not ("<" in token or ">" in token):
            yield words
            words = []
        else:
            i += 1
            if words and words[-1].isdigit():
                words.pop()
    yield words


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
    if path == "-":
        return None
    return resolve(path, cwd)


def git_output(folder, *args):
    try:
        result = subprocess.run(["git", "-C", folder, *args], capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return result.stdout.strip() if result.returncode == 0 and result.stdout.strip() else None


def main_branches(folder):
    names = set(MAIN_NAMES)
    if folder is not None:
        origin_head = git_output(folder, "symbolic-ref", "--short", "refs/remotes/origin/HEAD")
        if origin_head:
            names.add(origin_head.split("/", 1)[-1])
    return names


def branches_pushed_from_head(folder):
    if folder is None:
        return set()
    found = set()
    current = git_output(folder, "symbolic-ref", "--short", "HEAD")
    if current:
        found.add(current)
    target = git_output(folder, "rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{push}")
    if target and "/" in target:
        found.add(target.split("/", 1)[1])
    return found


def destination(refspec):
    target = refspec.lstrip("+").split(":")[-1]
    for prefix in ("refs/heads/", "heads/"):
        if target.startswith(prefix):
            return target[len(prefix):]
    return target


def check_push(args, folder):
    deleting = False
    for arg in args:
        name = arg.split("=")[0]
        if name in ("--all", "--mirror") or name == "--branches":
            deny()
        if name == "--delete" or re.fullmatch(r"-[A-Za-z]*d[A-Za-z]*", arg):
            deleting = True
    found = operands(args, PUSH_VALUE_OPTIONS)
    refspecs = found[1:]
    mains = main_branches(folder)
    targets = set()
    if not refspecs and not deleting:
        targets |= branches_pushed_from_head(folder)
    for refspec in refspecs:
        target = destination(refspec)
        if target in ("HEAD", "@"):
            targets |= branches_pushed_from_head(folder)
        else:
            targets.add(target)
    if any(fnmatch.fnmatchcase(main, target) for target in targets for main in mains):
        deny()


def check_git(args, cwd):
    folder, i = cwd, 0
    while i < len(args) and args[i].startswith("-"):
        option = args[i].split("=")[0]
        if option in ("--git-dir", "--work-tree"):
            folder = None
        if option == "-C":
            path = args[i + 1] if i + 1 < len(args) else None
            folder = None if folder is None or path is None else resolve(path, folder)
        i += 2 if option in GIT_VALUE_OPTIONS and "=" not in args[i] else 1
    if i < len(args) and args[i] == "push":
        check_push(args[i + 1:], folder)


def check_gh_api(args, folder):
    found = operands(args, GH_API_VALUE_OPTIONS)
    if not found:
        return
    path = found[0].split("?")[0].rstrip("/")
    if path == "graphql":
        if any(GRAPHQL_MERGES.search(arg) for arg in args):
            deny()
        return
    if re.search(r"/merges?$", path):
        deny()
    method = next((args[j + 1] for j, arg in enumerate(args[:-1]) if arg in ("-X", "--method")), None)
    method = method or next((arg.split("=", 1)[1] for arg in args if arg.startswith("--method=")), None)
    writes = (method or "").upper() not in ("", "GET") or any(arg.split("=")[0] in GH_API_WRITES for arg in args)
    ref = re.search(r"/git/refs/heads/(.+)$", path)
    if writes and ref and ref.group(1) in main_branches(folder):
        deny()


def check_gh(args, cwd):
    found = operands(args, {"-R", "--repo"})
    if found[:2] == ["pr", "merge"]:
        deny()
    if found[:1] == ["api"]:
        check_gh_api(args[args.index("api") + 1:], cwd)


def check_bash(command, cwd):
    tokens = tokenise(command)
    if tokens is None:
        return
    for words in commands(tokens):
        words = strip_wrappers(words)
        if not words:
            continue
        name, args = os.path.basename(words[0]), words[1:]
        if name in ("cd", "pushd"):
            cwd = change_dir(args, cwd)
        elif name == "popd":
            cwd = None
        elif name == "git":
            check_git(args, cwd)
        elif name == "gh":
            check_gh(args, cwd)
        elif name == "eval":
            check_bash(" ".join(args), cwd)
        elif name in SHELLS:
            for i, arg in enumerate(args[:-1]):
                if re.fullmatch(r"-[A-Za-z]*c[A-Za-z]*", arg):
                    check_bash(args[i + 1], cwd)
                    break


def main():
    try:
        data = json.load(sys.stdin)
    except ValueError:
        return
    if not isinstance(data, dict) or data.get("tool_name") != "Bash":
        return
    tool_input = data.get("tool_input") or {}
    check_bash(tool_input.get("command") or "", data.get("cwd") or os.getcwd())


if __name__ == "__main__":
    main()
