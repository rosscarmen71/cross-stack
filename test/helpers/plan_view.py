"""Starting and stopping the real Plan View server (skills/cross-plan/tools/serve-plan.py) for a Check."""
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import time

from test.helpers.base import FIXTURES, ROOT

SERVER = os.path.join(ROOT, "skills", "cross-plan", "tools", "serve-plan.py")
VIEW = os.path.join(ROOT, "skills", "cross-plan", "tools", "plan-view.html")
FIXTURE_ROOT = os.path.join(FIXTURES, "plan-2", "plan-view-root")


def free_port():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    return port


def scratch_project():
    """A throw-away project root holding a copy of the Plan View fixture plans (plan/plan-9...)."""
    folder = tempfile.mkdtemp(prefix="cross-check-project-")
    shutil.copytree(os.path.join(FIXTURE_ROOT, "plan"), os.path.join(folder, "plan"))
    return folder


class Server:
    """Runs `python3 serve-plan.py <root> --port <port>` and reads the URL it prints."""

    def __init__(self, project_root, port=None, python_flags=()):
        self.root = project_root
        self.port = port or free_port()
        self.flags = list(python_flags)
        self.proc = None
        self.output = ""

    def start(self, wait=10.0):
        env = dict(os.environ, PYTHONUNBUFFERED="1")
        self.proc = subprocess.Popen([sys.executable] + self.flags + [SERVER, self.root, "--port", str(self.port)],
                                     stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env)
        deadline = time.time() + wait
        os.set_blocking(self.proc.stdout.fileno(), False)
        while time.time() < deadline:
            chunk = self.proc.stdout.read()
            if chunk:
                self.output += chunk.decode("utf-8", "replace")
            if "http://" in self.output and self._listening():
                return self.output
            if self.proc.poll() is not None:
                rest = self.proc.stdout.read()
                if rest:
                    self.output += rest.decode("utf-8", "replace")
                return self.output
            time.sleep(0.05)
        return self.output

    def _listening(self):
        try:
            socket.create_connection(("127.0.0.1", self.port), timeout=0.5).close()
            return True
        except OSError:
            return False

    def stop(self):
        if self.proc and self.proc.poll() is None:
            self.proc.terminate()
            try:
                self.proc.wait(timeout=10)
            except subprocess.TimeoutExpired:
                self.proc.kill()

    @property
    def base(self):
        return "http://127.0.0.1:%d" % self.port
