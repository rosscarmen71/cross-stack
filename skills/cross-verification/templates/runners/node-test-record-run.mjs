// A node:test reporter that leaves a Run Record for a one-set Verification Layer.
//
//     node --test --test-reporter=<verification home>/record_run.mjs <the project's own test paths>
//
// Copied unchanged into a project as <verification home>/record_run.mjs. It only listens to the test events: no Check
// runs differently because of it, and node's own exit code stays node's. After the run it writes
// <evidence folder>/run-record.json and a copy in <evidence folder>/runs/, in the format of cross-verification's
// templates/run-record.md, and ends its output with the line `Run Record: <path>`.
//
// RUN_RECORD_PATH=<file> writes the record there only, for a caller that reads it (check-move does). A reporter cannot
// reorder or repeat the run, so a caller that wants two runs makes them itself. Catches: and Misses: are read from the
// comment lines right above the test. Node 20 or later, no dependency.

import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { existsSync, mkdirSync, readFileSync, readdirSync, renameSync, writeFileSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const START = path.dirname(fileURLToPath(import.meta.url));

function git(args, cwd = START) {
  try {
    return execFileSync("git", args, { cwd, encoding: "utf8", stdio: ["ignore", "pipe", "ignore"] });
  } catch {
    return null;
  }
}

const top = git(["rev-parse", "--show-toplevel"]);
const ROOT = top ? top.trim() : path.dirname(START);

const now = (date = new Date()) => {
  const pad = (n) => String(n).padStart(2, "0");
  const offset = -date.getTimezoneOffset();
  const sign = offset >= 0 ? "+" : "-";
  return (
    `${date.getFullYear()}-${pad(date.getMonth() + 1)}-${pad(date.getDate())}T${pad(date.getHours())}:` +
    `${pad(date.getMinutes())}:${pad(date.getSeconds())}${sign}${pad(Math.floor(Math.abs(offset) / 60))}:${pad(Math.abs(offset) % 60)}`
  );
};

function evidenceFolder() {
  const layer = path.join(START, "coverage", "layer.md");
  if (existsSync(layer)) {
    for (const line of readFileSync(layer, "utf8").split("\n")) {
      const hit = /^\*\*Evidence:\*\*\s*`?([^`]+?)`?\s*$/.exec(line.trim());
      if (hit) return path.join(ROOT, hit[1]);
    }
  }
  return path.join(START, "evidence");
}

function mapRows() {
  const rows = new Map();
  const folder = path.join(START, "coverage");
  if (!existsSync(folder)) return rows;
  for (const name of readdirSync(folder).sort()) {
    if (!name.endsWith(".md") || name === "layer.md") continue;
    let inside = false;
    let columns = null;
    for (const line of readFileSync(path.join(folder, name), "utf8").split("\n")) {
      if (line.startsWith("## ")) {
        inside = line.trim() === "## Checks";
        columns = null;
      } else if (inside && line.startsWith("|")) {
        const cells = line.trim().replace(/^\||\|$/g, "").split("|").map((c) => c.trim().replace(/`/g, "").trim());
        if (!columns) columns = cells;
        else if (!/^[-: ]*$/.test(cells.join(""))) {
          const row = Object.fromEntries(columns.map((c, i) => [c, cells[i] ?? ""]));
          if (!rows.has(row.Check)) rows.set(row.Check, row);
        }
      }
    }
  }
  return rows;
}

function fingerprint() {
  const staged = git(["ls-files", "-s"], ROOT);
  const status = git(["status", "--porcelain", "-z", "--untracked-files=all"], ROOT);
  if (staged === null || status === null) return { changed: [], digest: "" };
  const changed = [];
  const fields = status.split("\0");
  for (let i = 0; i < fields.length; i++) {
    if (!fields[i]) continue;
    changed.push(fields[i].slice(3));
    if (/[RC]/.test(fields[i].slice(0, 2))) i += 1;
  }
  changed.sort();
  const hash = createHash("sha256");
  for (const line of staged.split("\n").filter(Boolean).sort()) hash.update(line + "\n");
  for (const p of changed) {
    hash.update(p + "\n");
    const full = path.join(ROOT, p);
    if (existsSync(full)) {
      try {
        hash.update(readFileSync(full));
      } catch {
        // a folder or an unreadable file adds only its path
      }
    }
  }
  return { changed, digest: hash.digest("hex") };
}

function writeAtomic(file, text) {
  mkdirSync(path.dirname(file), { recursive: true });
  const temp = path.join(path.dirname(file), `.run-record-${process.pid}.tmp`);
  writeFileSync(temp, text);
  renameSync(temp, file);
}

function ignoreEvidence(folder) {
  mkdirSync(folder, { recursive: true });
  const ignore = path.join(folder, ".gitignore");
  if (existsSync(ignore)) return;
  try {
    execFileSync("git", ["check-ignore", "-q", path.join(folder, "run-record.json")], { cwd: ROOT, stdio: "ignore" });
  } catch (error) {
    if (error.status === 1) writeFileSync(ignore, "*\n");
  }
}

function describe(file, line) {
  if (!file || !line || !existsSync(file)) return ["", ""];
  const lines = readFileSync(file, "utf8").split("\n");
  const found = {};
  for (let at = line - 2; at >= 0 && /^\s*(\/\/|\/?\*)/.test(lines[at]); at--) {
    const text = lines[at].replace(/^\s*(\/\/+|\/?\*+\/?)\s?/, "").trim();
    for (const key of ["Catches", "Misses"]) {
      if (text.startsWith(key + ":") && !(key in found)) found[key] = text.slice(key.length + 1).trim();
    }
  }
  return [found.Catches ?? "", found.Misses ?? ""];
}

function failure(error) {
  const cause = error?.cause ?? error;
  const message = String(cause?.message ?? error?.message ?? "").trim();
  if (cause?.code === "ERR_ASSERTION" || cause?.name === "AssertionError") {
    if (message.startsWith("needs-human:")) return ["needs-human", "", message];
    return ["fail", "", message.slice(0, 300)];
  }
  if (error?.failureType === "cancelledByParent") return ["could-not-run", "crashed: cancelled by its parent", ""];
  const missing = cause?.code === "ENOENT" && cause?.syscall?.startsWith("spawn") && cause?.path && !String(cause.path).includes("/");
  if (missing) return ["could-not-run", `missing tool: ${cause.path}`, ""];
  const detail = (message.split("\n")[0] || "").trim();
  return ["could-not-run", `crashed: ${cause?.name ?? "Error"}: ${detail}`, ""];
}

function skipped(reason) {
  const text = typeof reason === "string" ? reason : "";
  const tool = /^could not run: (.+?) not found$/.exec(text);
  if (tool) return ["could-not-run", `missing tool: ${tool[1]}`, ""];
  return ["could-not-run", `skipped: ${text || "skipped"}`, ""];
}

export default async function* record(source) {
  const startedAt = new Date();
  const events = [];
  for await (const event of source) {
    if (event.type === "test:pass" || event.type === "test:fail") events.push(event.data);
    if (event.type === "test:pass") yield `ok ${event.data.name}\n`;
    else if (event.type === "test:fail") yield `not ok ${event.data.name}\n`;
    else if (event.type === "test:stderr" || event.type === "test:stdout") yield event.data.message;
  }

  const commit = (git(["rev-parse", "HEAD"], ROOT) ?? "").trim();
  const { changed, digest } = commit ? fingerprint() : { changed: [], digest: "" };
  const rows = mapRows();
  const checks = [];
  events.forEach((data, at) => {
    const previous = events[at - 1];
    const parent = at > 0 && previous.nesting > data.nesting;
    const suite = data.details?.type === "suite";
    if (parent || suite) return;
    const file = data.file ? (path.isAbsolute(data.file) ? data.file : path.join(ROOT, data.file)) : "";
    const id = `${path.relative(ROOT, file).split(path.sep).join("/")}::${data.name}`;
    let outcome = ["pass", "", ""];
    if (data.skip) outcome = skipped(data.skip);
    else if (data.details?.error && !data.todo) outcome = failure(data.details.error);
    const [catches, misses] = describe(file, data.line);
    const row = rows.get(id) ?? {};
    checks.push({
      id, result: outcome[0], reason: outcome[1], message: outcome[2], evidence: row.Evidence ?? "",
      seconds: Math.round((data.details?.duration_ms ?? 0)) / 1000, ran_at: now(startedAt), commit, catches, misses,
    });
  });

  const started = now(startedAt);
  const record = {
    format: 1, project: path.basename(ROOT), commit, files: { changed, fingerprint: digest },
    started, finished: now(), whole_run: started, command: `node ${process.argv.slice(2).join(" ")}`, checks,
  };
  const text = JSON.stringify(record, null, 2) + "\n";
  let recordPath;
  if (process.env.RUN_RECORD_PATH) {
    recordPath = process.env.RUN_RECORD_PATH;
    writeAtomic(recordPath, text);
  } else {
    const evidence = evidenceFolder();
    recordPath = path.join(evidence, "run-record.json");
    ignoreEvidence(evidence);
    writeAtomic(recordPath, text);
    const pad = (n) => String(n).padStart(2, "0");
    const stamp = `${startedAt.getFullYear()}${pad(startedAt.getMonth() + 1)}${pad(startedAt.getDate())}-` +
      `${pad(startedAt.getHours())}${pad(startedAt.getMinutes())}${pad(startedAt.getSeconds())}` + (commit ? `-${commit.slice(0, 7)}` : "");
    writeAtomic(path.join(evidence, "runs", `${stamp}.json`), text);
  }
  yield `Run Record: ${path.relative(ROOT, recordPath).split(path.sep).join("/")}\n`;
}
