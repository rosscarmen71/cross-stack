#!/usr/bin/env python3
"""NN7: run the README's install commands in an empty test home and list what they installed.

  install_test.py [TEST_HOME]   exit 1 when a mapped skill or agent is missing, or sharpen is present
"""
import os
import pathlib
import re
import subprocess
import sys
import tempfile

import pstack

readme = (pstack.ROOT / "README.md").read_text()
install = readme.split("## Install", 1)[1].split("\n## ", 1)[0]
blocks = re.findall(r"```sh\n(.*?)```", install, re.S)

home = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else tempfile.mkdtemp(prefix="plan22-home-"))
home.mkdir(parents=True, exist_ok=True)
env = {"HOME": str(home), "PATH": os.environ["PATH"]}
for block in blocks:
    subprocess.run(["sh", "-e", "-c", block], cwd=pstack.ROOT, env=env, check=True)

skills = {p.name for p in (home / ".claude/skills").iterdir()} if (home / ".claude/skills").exists() else set()
agents = {p.stem for p in (home / ".claude/agents").iterdir()} if (home / ".claude/agents").exists() else set()
fails = []
for name, (_src, dst, _cls, _task) in pstack.MAP.items():
    installed = agents if dst.startswith("agents/") else skills
    target = home / ".claude" / ("agents" if dst.startswith("agents/") else "skills") / (name + (".md" if dst.startswith("agents/") else ""))
    if name not in installed or not target.resolve().exists():
        fails.append(f"missing {name}")
for gone in pstack.REMOVED:
    if gone in skills:
        fails.append(f"present {gone}")
print(f"test home {home}")
print(f"{len(skills)} skills, {len(agents)} agents installed")
print("\n".join(fails) if fails else "ok")
sys.exit(1 if fails else 0)
