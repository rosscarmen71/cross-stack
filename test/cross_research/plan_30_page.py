"""Makes a Report Page from a sample report with make-page.py, and reads it back in headless Chrome.

The expected words come from the report text by plain rules (no code of make-page.py), so a page that drops,
adds or reorders text shows up."""
import os
import re
import subprocess
import sys
import tempfile

from test.helpers.base import path
from test.helpers.plan_30 import SAMPLES_DIR, SCRIPT

CHROME_LABELS = {'not saved · say "save that" in the chat to keep it', "saved in research/", "All sources"}
LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")

PAGE_TEXT = r"""(() => {
  const out = [];
  const w = document.createTreeWalker(document.getElementById('page'), NodeFilter.SHOW_TEXT);
  let n;
  while ((n = w.nextNode())) {
    if (!n.textContent.trim()) continue;
    out.push({text: n.textContent, label: !!n.parentElement.closest('[data-label]')});
  }
  return out;
})()"""


def norm(text):
    return " ".join(re.sub(r"[^0-9a-z]+", " ", text.lower()).split())


def make(name_or_text, out_dir, saved=False, name=None):
    """Write the page of a sample (by name) or of a report text, and return (report path, page path)."""
    if "\n" in name_or_text:
        report = os.path.join(out_dir, (name or "report") + ".md")
        with open(report, "w", encoding="utf-8") as handle:
            handle.write(name_or_text)
    else:
        report = os.path.join(SAMPLES_DIR, name_or_text + ".md")
    page = os.path.join(out_dir, os.path.basename(report)[:-3] + ".html")
    cmd = [sys.executable, path(SCRIPT), report, page] + (["--saved"] if saved else [])
    done = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    if done.returncode:
        raise RuntimeError(done.stderr)
    return report, page, done.stdout.strip()


def expected(text):
    """(lines, urls, headings) a page of this report must show: every line of text (frontmatter values, drawing
    items and Markdown marks reduced to their words), every link address, and the headings in order."""
    lines, urls, headings = [], [], []
    body = text
    fm = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    if fm:
        lines += [l.partition(":")[2].strip() for l in fm.group(1).splitlines()]
        body = text[fm.end():]
    in_fence = False
    for raw in body.splitlines():
        line = raw.strip()
        if line.startswith("```"):
            in_fence = not in_fence
            continue
        if not line:
            continue
        if in_fence:
            line = line.replace("->", " ").replace("[", " ").replace("]", " ")
        urls += [u for _, u in LINK.findall(line)]
        line = LINK.sub(r"\1", line)
        if line.startswith("## ") or line.startswith("#### "):
            headings.append(line.split(" ", 1)[1])
        elif re.fullmatch(r"\*\*[^*]+\*\*", line) and not line.startswith("**Map of"):
            headings.append(line.strip("*"))
        lines.append(line.lstrip("#").strip())
    return [l for l in lines if norm(l)], urls, headings


def read_page(b):
    nodes = b.eval(PAGE_TEXT)
    hrefs = b.eval("[...document.querySelectorAll('#page a[href]')].map(a => a.getAttribute('href'))")
    heads = b.eval("[...document.querySelectorAll('#page h2, #page h3, #page h4')].map(h => h.textContent)")
    return nodes, hrefs, heads


def scratch():
    return tempfile.mkdtemp(prefix="plan-30-page-")
