import re

from test.helpers.base import read

FOLDER = "skills/cross-design"
SKILL = FOLDER + "/SKILL.md"
NEW = FOLDER + "/playbooks/new.md"
ONE = FOLDER + "/playbooks/one-question.md"
EXISTS = FOLDER + "/playbooks/exists.md"
AGENT = FOLDER + "/playbooks/when-an-agent-asks.md"
PAGE = FOLDER + "/templates/page.html"
PLAYBOOKS = (NEW, EXISTS, ONE, AGENT)
TEXT_FILES = (SKILL,) + PLAYBOOKS


def flat(text):
    return re.sub(r"\s+", " ", text or "")


def h2(text, title_regex):
    lines = (text or "").splitlines()
    out, inside = [], False
    for line in lines:
        if line.startswith("## "):
            if inside:
                break
            inside = bool(re.search(title_regex, line[3:], re.I))
            continue
        if inside:
            out.append(line)
    return "\n".join(out) if inside or out else None


def all_text():
    return {rel: read(rel) or "" for rel in TEXT_FILES}
