"""Checks of plan/plan-32.md (one set of tests: Area Coverage Maps, the Layer File, check-coverage-maps).

The checker is run as a user runs it, as its own process, on the sample layers in test/fixtures/plan-32/layers/.
Each sample is a small project root: `checks.txt` (what `List all`, `cat checks.txt`, prints) and `test/coverage/`.
Every sample but `booking` is `booking` with one thing broken, so a Check copies `booking` into a scratch git repo
as the main branch, branches off and lays the sample over it, exactly as a Plan Branch would."""
import os
import shutil
import subprocess
import tempfile

from test.helpers.base import FIXTURES, Check, path

CHECKER = "skills/cross-verification/tools/check-coverage-maps"
MAP_TEMPLATE = "skills/cross-verification/templates/coverage-map.md"
LAYER_TEMPLATE = "skills/cross-verification/templates/layer.md"
LAYERS = os.path.join(FIXTURES, "plan-32", "layers")
GIT = ["git", "-c", "user.name=check", "-c", "user.email=check@example.invalid", "-c", "gc.auto=0",
       "-c", "maintenance.auto=false"]


def snapshot(root):
    """Every file under root with its size and modification time, to prove nothing was written."""
    out = {}
    for folder, _, files in os.walk(root):
        for name in files:
            full = os.path.join(folder, name)
            stat = os.stat(full)
            out[os.path.relpath(full, root)] = (stat.st_size, stat.st_mtime_ns)
    return out


class Plan32Check(Check):
    PLAN = "32"

    def project(self, sample, git=True, commit=False):
        """A scratch project holding `sample`; with git, `booking` is committed on main and `sample` laid over it on
        a branch (committed too when commit is true). Removed after the Check."""
        root = tempfile.mkdtemp(prefix="cross-check-plan-32-")
        self.addCleanup(shutil.rmtree, root, True)
        if git:
            shutil.copytree(os.path.join(LAYERS, "booking"), root, dirs_exist_ok=True)
            for cmd in (["init", "-q", "-b", "main"], ["add", "-A"], ["commit", "-qm", "booking"],
                        ["checkout", "-qb", "plan"]):
                subprocess.run(GIT + cmd, cwd=root, check=True)
            shutil.rmtree(os.path.join(root, "test"))
        shutil.copytree(os.path.join(LAYERS, sample), root, dirs_exist_ok=True)
        if commit:
            for cmd in (["add", "-A"], ["commit", "-qm", sample]):
                subprocess.run(GIT + cmd, cwd=root, check=True)
        return root

    def checker(self, root, *args):
        """(exit code, output) of `check-coverage-maps test <args>` run from root, saved as Evidence."""
        proc = subprocess.run([path(CHECKER), "test", *args], cwd=root, capture_output=True, text=True)
        out = proc.stdout + proc.stderr
        self.note("$ check-coverage-maps test %s\n%s\nexit %d" % (" ".join(args), out, proc.returncode))
        self.save("output.txt", out)
        return proc.returncode, out

    def problems(self, out):
        return [line for line in out.splitlines() if line.startswith("✗")]
