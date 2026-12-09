#!/usr/bin/env python3
"""Copy plan 22's pstack 0.15.36 files into the stack, and check them against the plan's rules.

  pstack.py copy NAME [--force]   copy pristine pstack files for NAME into its destination
  pstack.py check [NAME ...]      run every check; exit 1 on any failure
  pstack.py diff NAME             unified diff of the destination against pstack
  pstack.py stats                 changed lines per adapted file
"""
import difflib
import pathlib
import re
import shutil
import sys

PSTACK = pathlib.Path.home() / ".claude/plugins/cache/cursor-plugins/pstack/0.15.36"
ROOT = pathlib.Path(__file__).resolve().parents[3]

USER = "user"            # only the user types it: disable-model-invocation: true
USER_OR_STEP = "step"    # the user or a skill's step: disable-model-invocation: true
ANY = "any"              # any agent when it fits: no disable-model-invocation
PRINCIPLE = "principle"  # read when pointed to: disable-model-invocation: true

PRINCIPLES = [
    "attack-the-premise", "boundary-discipline", "build-the-lever", "encode-lessons-in-structure",
    "exhaust-the-design-space", "experience-first", "explain-the-number", "fix-root-causes",
    "foundational-thinking", "guard-the-context-window", "laziness-protocol", "make-operations-idempotent",
    "migrate-callers-then-delete-legacy-apis", "minimize-reader-load", "model-the-domain",
    "never-block-on-the-human", "outcome-oriented-execution", "prove-it-works",
    "redesign-from-first-principles", "separate-before-serializing-shared-state",
    "sequence-verifiable-units", "subtract-before-you-add", "test-behavior-not-implementation",
    "type-system-discipline",
]

# name: (pstack source, destination, start class, task)
MAP = {
    "how": ("skills/how", "skills/how", USER_OR_STEP, 1),
    "why": ("skills/why", "skills/why", USER, 1),
    "correct": ("skills/correct", "skills/correct", USER, 2),
    "reflect": ("skills/reflect", "skills/reflect", USER, 2),
    "recall": ("skills/recall", "skills/recall", USER, 2),
    "bro": ("skills/bro", "skills/bro", USER, 3),
    "ketchup": ("skills/ketchup", "skills/ketchup", USER, 3),
    "teach": ("skills/teach", "skills/teach", USER, 3),
    "architect": ("skills/architect", "skills/architect", USER_OR_STEP, 4),
    "arena": ("skills/arena", "skills/arena", USER_OR_STEP, 4),
    "interrogate": ("skills/interrogate", "skills/interrogate", USER_OR_STEP, 4),
    "swarm": ("skills/swarm", "skills/swarm", USER_OR_STEP, 4),
    "figure-it-out": ("skills/figure-it-out", "skills/figure-it-out", USER_OR_STEP, 4),
    "show-me-your-work": ("skills/show-me-your-work", "skills/show-me-your-work", USER_OR_STEP, 4),
    "no-comments": ("skills/no-comments", "skills/no-comments", USER_OR_STEP, 5),
    "blast-radius": ("skills/blast-radius", "skills/blast-radius", USER_OR_STEP, 5),
    "unslop": ("skills/unslop", "skills/unslop", ANY, 5),
    "technical-writing": ("skills/technical-writing", "skills/technical-writing", ANY, 5),
    "benchmark-checklist": ("skills/benchmark-checklist", "skills/benchmark-checklist", ANY, 5),
    "comment-sicko": ("agents/comment-sicko.md", "agents/comment-sicko/AGENT.md", None, 5),
}
for p in PRINCIPLES:
    MAP[f"principle-{p}"] = (f"skills/principle-{p}", f"skills/principle-{p}", PRINCIPLE, 6)

TYPED_ONLY = [n for n, v in MAP.items() if v[2] == USER]
REMOVED = ["sharpen"]
LEFT_OUT = [
    "setup-pstack", "ketchup-video", "statechart", "create-formal-verification-skill",
    "maintain-formal-verification-skill", "poteto-help", "automate-me", "typescript-best-practices",
    "make-bot-ui", "poteto-mode", "poteto-agent", "control-ui", "control-cli", "deslop",
    "session-pickup", "cursor-team-kit",
]
CURSOR_ONLY = [
    r"\.mdc\b", r"generalPurpose", r"\breadonly\b", r"mcps/", r"\bAskQuestion\b", r"grok", r"composer-",
    r"~/\.cursor", r"\.cursor/", r"create-skill", r"bugbot", r"\bcursor\b", r"/pstack:", r"pstack:",
    r"docs/harness", r"environment: \"cloud\"", r"cloud (agent|machine|vm)", r"\bTask tool\b",
    r"`Task`", r"claude-(opus|sonnet|haiku)-\d", r"-xhigh-fast", r"agent-transcripts",
    r"fast or standard speed", r"/visualize", r"image-generation tool",
    r"\*\*(Opening a PR|Perf issue|Hillclimb|Babysit|Shipping|Session pickup)\*\* playbook",
]
# ketchup reads bro's file for its voice and never starts bro.
BORROWS = {("ketchup", "bro")}
ADAPTER_SENTENCE ="It maps the Cursor names in pstack skills to Claude Code."
FORBIDDEN_ACTIONS = [r"git push", r"gh pr (create|merge)", r"\bopen (a|the) (PR|pull request)", r"\bmerge (the|it|your) PR"]
# Files outside the map that this plan edits and must also hold to the text rules.
EXTRA = {
    "create-verification-skill": ("skills/create-verification-skill", 6),
    "maintain-verification-skill": ("skills/maintain-verification-skill", 6),
    "bug-fix-playbook": ("skills/cross-execute/playbooks/bug-fix.md", 1),
}


def files_of(rel):
    p = ROOT / rel
    return [p] if p.is_file() else sorted(f for f in p.rglob("*") if f.is_file())


def pairs(name):
    src, dst, _, _ = MAP[name]
    s = PSTACK / src
    if s.is_file():
        return [(s, ROOT / dst)]
    return [(f, ROOT / dst / f.relative_to(s)) for f in sorted(s.rglob("*")) if f.is_file()]


def copy(name, force):
    for s, d in pairs(name):
        if d.exists() and not force:
            print(f"keep {d.relative_to(ROOT)} (exists; --force to overwrite)")
            continue
        d.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(s, d)
        print(f"copied {s.relative_to(PSTACK)} -> {d.relative_to(ROOT)}")


def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return m.group(1) if m else ""


LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
SKILL_REF = re.compile(r"\*\*([a-z0-9-]+)\*\*(?: principle)? skill")
SLASH_REF = re.compile(r"(?<![\w/.~-])/([a-z][a-z0-9-]+)\b")


def text_checks(path, own, fails):
    rel = path.relative_to(ROOT)
    text = path.read_text(errors="replace")
    for i, line in enumerate(text.splitlines(), 1):
        where = f"{rel}:{i}"
        scan = line.replace(ADAPTER_SENTENCE, "").replace(ADAPTER_SENTENCE.replace("names", "names and paths"), "")
        for pat in CURSOR_ONLY:
            if re.search(pat, scan, re.I):
                fails.append(f"cursor-only /{pat}/ at {where}: {line.strip()[:140]}")
        for name in LEFT_OUT + REMOVED:
            if re.search(rf"(?<![\w-]){re.escape(name)}(?![\w-])", line):
                fails.append(f"left-out `{name}` at {where}: {line.strip()[:140]}")
        for pat in FORBIDDEN_ACTIONS:
            if re.search(pat, line, re.I):
                fails.append(f"push/PR/merge /{pat}/ at {where}: {line.strip()[:140]}")
        for t in TYPED_ONLY:
            if t == own or (own, t) in BORROWS:
                continue
            if re.search(rf"\*\*{t}\*\*|`{t}`|\.\./{t}/(?!references/)|(?<![\w/.-])/{t}\b|\b{t} skill\b", line):
                fails.append(f"names typed-only `{t}` at {where}: {line.strip()[:140]}")
        for target in LINK.findall(line):
            if re.match(r"[a-z]+:", target) or not re.search(r"[./]", target):
                continue
            if not (path.parent / target).exists():
                fails.append(f"broken link `{target}` at {where}")
        for ref in SKILL_REF.findall(line):
            cands = [ROOT / "skills" / ref, ROOT / "skills" / f"principle-{ref}", ROOT / "agents" / ref]
            if not any(c.exists() for c in cands):
                fails.append(f"unknown skill **{ref}** at {where}")


def check_frontmatter(name, fails):
    cls = MAP[name][2]
    if cls is None:
        return
    p = ROOT / MAP[name][1] / "SKILL.md"
    if not p.exists():
        return
    fm = frontmatter(p.read_text())
    dmi = re.search(r"^disable-model-invocation:\s*true\s*$", fm, re.M) is not None
    if cls == ANY and dmi:
        fails.append(f"{name}: must not have disable-model-invocation")
    if cls != ANY and not dmi:
        fails.append(f"{name}: needs disable-model-invocation: true")
    if re.search(r"^hooks:", fm, re.M) and cls == PRINCIPLE:
        fails.append(f"{name}: principle has a hooks: line")


def check(names):
    fails = []
    for name in names:
        if name in EXTRA:
            for f in files_of(EXTRA[name][0]):
                text_checks(f, name, fails)
            continue
        for s, d in pairs(name):
            if not d.exists():
                fails.append(f"{name}: missing {d.relative_to(ROOT)} (from {s.relative_to(PSTACK)})")
            elif d.suffix in (".md", ".sh", ".tsv"):
                text_checks(d, name, fails)
        check_frontmatter(name, fails)
    return fails


def stats():
    for name in MAP:
        for s, d in pairs(name):
            if not d.exists():
                print(f"{'missing':>8}  {d.relative_to(ROOT)}")
                continue
            a, b = s.read_text().splitlines(), d.read_text().splitlines()
            sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
            changed = sum(max(i2 - i1, j2 - j1) for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != "equal")
            print(f"{changed:>3}/{len(a):<4} {d.relative_to(ROOT)}")


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    cmd, rest = argv[0], argv[1:]
    if cmd == "copy":
        copy(rest[0], "--force" in rest)
        return 0
    if cmd == "diff":
        for s, d in pairs(rest[0]):
            a = s.read_text().splitlines(keepends=True)
            b = d.read_text().splitlines(keepends=True) if d.exists() else []
            sys.stdout.writelines(difflib.unified_diff(a, b, str(s.relative_to(PSTACK)), str(d.relative_to(ROOT))))
        return 0
    if cmd == "stats":
        stats()
        return 0
    if cmd == "check":
        names = rest or list(MAP) + list(EXTRA)
        unknown = [n for n in names if n not in MAP and n not in EXTRA]
        if unknown:
            print("unknown:", unknown)
            return 2
        fails = check(names)
        print("\n".join(fails) if fails else "ok")
        print(f"{len(fails)} failure(s) in {len(names)} name(s)")
        return 1 if fails else 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
