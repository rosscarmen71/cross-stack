"""Checks of plan/plan-27.md (research: find-best-practice, research-options and one set of source rules).

Shared pieces: the files the plan names, and the folders whose research files must hold each source rule once."""
import os

from test.helpers.base import path

RULES = "skills/cross-research/source-rules.md"
PLAYBOOKS = "skills/cross-research/playbooks"
KEPT = ["answer", "principles", "explanation", "examples"]
RESEARCH_DIRS = ["skills/cross-research", "skills/find-best-practice", "skills/research-options"]


def research_files():
    """Every Markdown file under the research skills' folders that exist (relative to the project root)."""
    out = []
    for top in RESEARCH_DIRS:
        for dirpath, _, filenames in os.walk(path(top)):
            for f in filenames:
                if f.endswith(".md"):
                    out.append(os.path.relpath(os.path.join(dirpath, f), path("")).replace(os.sep, "/"))
    return sorted(out)
