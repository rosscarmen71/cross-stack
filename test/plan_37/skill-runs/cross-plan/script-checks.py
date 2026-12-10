"""Script checks of /cross-plan's Quality List: read the plan the run wrote, from its changed-files.diff."""
import re


def added_files(diff):
    """{path: text} of every file the diff adds or changes, from its added lines."""
    files, current = {}, None
    for line in diff.splitlines():
        hit = re.match(r"^\+\+\+ (?:b/)?(.+)$", line)
        if hit:
            current = None if hit.group(1) == "/dev/null" else hit.group(1).strip()
            if current:
                files.setdefault(current, [])
            continue
        if current and line.startswith("+") and not line.startswith("+++"):
            files[current].append(line[1:])
    return {path: "\n".join(lines) for path, lines in files.items()}


def the_written_plan_has_a_skill_runs_part(result):
    """Line 2: every plan/plan-<id>.md the run wrote has a `## Skill Runs` heading whose body is a table or `none`."""
    plans = {p: t for p, t in added_files(result.diff).items() if re.search(r"(^|/)plan/plan-\d+\.md$", p)}
    if not plans:
        return False, "no plan/plan-<id>.md in the changed files"
    problems = []
    for path, text in sorted(plans.items()):
        hit = re.search(r"^## Skill Runs[ \t]*\n(.*?)(?=^#{1,2} |\Z)", text, re.M | re.S)
        if not hit:
            problems.append("%s has no `## Skill Runs` part" % path)
            continue
        body = hit.group(1)
        table = re.search(r"^\|.*\|\s*$", body, re.M)
        none = re.search(r"^\s*`?none`?\.?\s*$", body, re.M | re.I)
        if not (table or none):
            problems.append("%s: `## Skill Runs` holds neither a table nor `none`: %r" % (path, body.strip()[:200]))
    if problems:
        return False, "; ".join(problems)
    return True, "%s: `## Skill Runs` is a table or `none`" % ", ".join(sorted(plans))
