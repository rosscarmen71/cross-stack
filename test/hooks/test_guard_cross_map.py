"""The cross-map guard hook keeps product code out of the chat that /cross-map was started in."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HOOK = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
    "agents", "hooks", "guard-cross-map.py",
)
IDENTITY = {
    "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.com",
    "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.com",
}


def clean_env(**extra):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_") and k != "CLAUDE_PROJECT_DIR"}
    env.update(IDENTITY)
    env.update(extra)
    return env


def git(folder, *args):
    subprocess.run(["git", "-C", folder, *args], check=True, capture_output=True, env=clean_env())


def write_file(path, text="x\n"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as handle:
        handle.write(text)


class HookCase(unittest.TestCase):
    def make_dir(self):
        folder = os.path.realpath(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, folder, True)
        return folder

    def setUp(self):
        self.root = self.make_dir()
        git(self.root, "init", "-q", "-b", "main")
        for rel in ("src/app.py", "plan/x.md", "README.md"):
            write_file(os.path.join(self.root, rel))
        git(self.root, "add", ".")
        git(self.root, "commit", "-q", "-m", "init")

    def run_hook(self, tool, tool_input, cwd=None, **env):
        payload = {"tool_name": tool, "tool_input": tool_input, "cwd": cwd or self.root}
        return subprocess.run(
            [sys.executable, HOOK], input=json.dumps(payload),
            capture_output=True, text=True, env=clean_env(**env),
        )

    def bash(self, command, cwd=None, **env):
        return self.run_hook("Bash", {"command": command}, cwd, **env)

    def assert_allowed(self, result, label=""):
        self.assertEqual((result.returncode, result.stdout, result.stderr), (0, "", ""), label)

    def assert_refused(self, result, label=""):
        self.assertEqual(result.returncode, 2, label + " " + result.stderr)
        self.assertEqual(len(result.stderr.strip().splitlines()), 1, label)

    def assert_product_refused(self, result, label=""):
        self.assert_refused(result, label)
        self.assertIn("new chat", result.stderr, label)

    def all_allowed(self, commands, cwd=None):
        for command in commands:
            with self.subTest(command=command):
                self.assert_allowed(self.bash(command, cwd), command)

    def all_product_refused(self, commands, cwd=None):
        for command in commands:
            with self.subTest(command=command):
                self.assert_product_refused(self.bash(command, cwd), command)

    def all_git_refused(self, commands, cwd=None):
        for command in commands:
            with self.subTest(command=command):
                result = self.bash(command, cwd)
                self.assert_refused(result, command)
                self.assertNotIn("new chat", result.stderr)


class FileWrites(HookCase):
    def write(self, rel, tool="Write", cwd=None, **env):
        key = "notebook_path" if tool == "NotebookEdit" else "file_path"
        path = rel if rel.startswith(("/", "~")) else os.path.join(self.root, rel)
        return self.run_hook(tool, {key: path}, cwd, **env)

    def test_allowed_paths_for_every_write_tool(self):
        allowed = [
            "maps/map.md", "plan/plan-1.md", "plan", "research/a/b.md", "survey/login.html",
            "prototype", "prototype/calendar/note.md", "prototype/calendar/pick.zip", "prototype/calendar-2/note.md",
            "GLOSSARY.md", "GLOSSARY-MAP.md", "docs/adr/0001-x.md",
            "contexts/billing/GLOSSARY.md", "contexts/billing/docs/adr/0002-y.md", "a/b/GLOSSARY-MAP.md",
        ]
        for tool in ("Write", "Edit", "MultiEdit", "NotebookEdit"):
            for rel in allowed:
                with self.subTest(tool=tool, rel=rel):
                    self.assert_allowed(self.write(rel, tool), rel)

    def test_everything_else_in_a_root_is_refused(self):
        refused = [
            "src/app.py", "README.md", "docs/guide.md", "docs/adrs/x.md", "docs/adr", "plan.md",
            "planning/x.md", "src/plan/x.md", "src/maps/m.md", "src/survey/s.html", "surveys/s.html", "GLOSSARY.md.bak", "NOT-GLOSSARY.md",
            "skills/x/SKILL.md", ".claude/settings.json", ".git/config", ".",
            "prototypes/p/index.html", "prototype.md", "prototyped/x.py", "src/prototype/x.py",
        ]
        for tool in ("Write", "Edit", "MultiEdit", "NotebookEdit"):
            for rel in refused:
                with self.subTest(tool=tool, rel=rel):
                    self.assert_product_refused(self.write(rel, tool), rel)

    def test_prototype_working_folder_is_allowed_under_a_home_repository(self):
        home = os.path.join(self.root, ".cache", "cross-prototype")
        self.assert_allowed(self.write(os.path.join(home, "p/versions/a/index.html"), HOME=self.root))
        self.assert_allowed(self.bash("mkdir -p x && echo y > " + os.path.join(home, "p/scratch/t.sh"), HOME=self.root))
        self.assert_product_refused(self.write(os.path.join(self.root, ".cache/other/x.py"), HOME=self.root))
        self.assert_product_refused(self.write(os.path.join(home + "-not", "x.py"), HOME=self.root))
        custom = os.path.join(self.root, "proto-home")
        self.assert_allowed(self.write(os.path.join(custom, "p/a.html"), CROSS_PROTOTYPE_HOME=custom))
        self.assert_product_refused(self.write(os.path.join(home, "p/a.html"), HOME=self.root, CROSS_PROTOTYPE_HOME=custom))

    def test_dot_dot_is_resolved_before_comparing(self):
        self.assert_product_refused(self.write("plan/../src/app.py"))
        self.assert_allowed(self.write("src/../plan/new.md"))

    def test_relative_paths_resolve_against_cwd(self):
        plan = os.path.join(self.root, "plan")
        src = os.path.join(self.root, "src")
        self.assert_allowed(self.run_hook("Write", {"file_path": "new.md"}, plan))
        self.assert_product_refused(self.run_hook("Write", {"file_path": "new.py"}, src))
        self.assert_allowed(self.run_hook("Write", {"file_path": "../plan/new.md"}, src))
        self.assert_product_refused(self.run_hook("Write", {"file_path": "../src/new.py"}, plan))

    def test_tilde_is_expanded(self):
        self.assert_product_refused(self.write("~/new.py", HOME=os.path.join(self.root, "src")))
        self.assert_allowed(self.write("~/new.md", HOME=os.path.join(self.root, "plan")))

    def test_symlink_inside_plan_to_src_is_refused(self):
        os.symlink(os.path.join(self.root, "src"), os.path.join(self.root, "plan", "linked"))
        os.symlink(os.path.join(self.root, "src", "app.py"), os.path.join(self.root, "plan", "app-link.py"))
        self.assert_product_refused(self.write("plan/linked/app.py"))
        self.assert_product_refused(self.write("plan/linked/new/deeper.py"))
        self.assert_product_refused(self.write("plan/app-link.py"))
        self.assert_allowed(self.write("plan/real.md"))

    def test_symlink_in_src_to_plan_is_allowed(self):
        os.symlink(os.path.join(self.root, "plan"), os.path.join(self.root, "src", "to-plan"))
        self.assert_allowed(self.write("src/to-plan/new.md"))

    def test_target_outside_any_project_is_allowed(self):
        outside = self.make_dir()
        self.assert_allowed(self.write(os.path.join(outside, "notes.py")))
        self.assert_allowed(self.write(os.path.join(outside, "deep", "notes.py")))

    def test_symlink_leaving_the_project_is_allowed(self):
        outside = self.make_dir()
        os.symlink(outside, os.path.join(self.root, "plan", "elsewhere"))
        self.assert_allowed(self.write("plan/elsewhere/a.py"))

    def test_project_that_is_not_a_git_repo(self):
        project = self.make_dir()
        outside = self.make_dir()
        env = {"CLAUDE_PROJECT_DIR": project}
        for rel, allowed in (("plan/a.md", True), ("maps/a.md", True), ("src/a.py", False), ("docs/adr/1.md", True)):
            with self.subTest(rel=rel):
                result = self.write(os.path.join(project, rel), cwd=project, **env)
                (self.assert_allowed if allowed else self.assert_product_refused)(result)
        self.assert_allowed(self.write(os.path.join(outside, "a.py"), cwd=project, **env))
        self.assert_allowed(self.write(os.path.join(project, "src", "a.py"), cwd=project))

    def test_git_root_wins_over_project_dir(self):
        self.assert_product_refused(self.write("src/app.py", CLAUDE_PROJECT_DIR=self.make_dir()))

    def test_worktree_is_its_own_root(self):
        worktree = os.path.join(self.root, ".cross-worktrees", "wt")
        git(self.root, "worktree", "add", "-q", "-b", "side", worktree)
        self.assert_product_refused(self.write(os.path.join(worktree, "src", "app.py")))
        self.assert_allowed(self.write(os.path.join(worktree, "plan", "p.md")))
        self.assert_allowed(self.write("plan/p.md", cwd=worktree))
        self.assert_product_refused(self.write("src/app.py", cwd=worktree))

    def test_missing_path_and_other_tools_are_allowed(self):
        self.assert_allowed(self.run_hook("Write", {}))
        self.assert_allowed(self.run_hook("Read", {"file_path": os.path.join(self.root, "src", "app.py")}))
        self.assert_allowed(self.run_hook("Grep", {"pattern": "x"}))

    def test_bad_input_is_allowed(self):
        result = subprocess.run([sys.executable, HOOK], input="not json", capture_output=True, text=True)
        self.assert_allowed(result)


class ShellWrites(HookCase):
    def test_redirections(self):
        self.all_product_refused([
            "echo hi > src/a.txt", "echo hi >> src/a.txt", "echo hi >| src/a.txt", "echo hi &> src/a.txt",
            "echo hi >src/a.txt", "echo hi 2> src/err.txt", "echo hi > plan/../src/a.txt",
            "echo hi > README.md", "cat a b >& src/out", "echo ok > plan/a.md > src/a.txt",
        ])
        self.all_allowed([
            "echo hi > plan/a.md", "echo hi >> maps/m.md", "echo hi > GLOSSARY.md", "echo hi > docs/adr/1.md",
            "echo hi > /dev/null", "ls 2>&1", "ls >&2", "ls 2>/dev/null", "ls > /dev/null 2>&1",
            "echo hi >$OUT", "echo hi > `mktemp`", "echo hi > $(mktemp)", "cat < src/app.py", "cat <<< 'a > b'",
            "rm plan/x.md 2>/dev/null",
        ])

    def test_redirection_into_a_temp_folder_is_allowed(self):
        outside = self.make_dir()
        self.all_allowed(["echo hi > " + os.path.join(outside, "a.py")])

    def test_tee(self):
        self.all_product_refused(["echo x | tee src/a.py", "echo x | tee -a src/a.py", "tee plan/a.md src/b.py"])
        self.all_allowed(["echo x | tee plan/a.md", "echo x | tee -a research/r.md", "echo x | tee"])

    def test_sed_in_place(self):
        self.all_product_refused([
            "sed -i 's/a/b/' src/app.py", "sed -i '' 's/a/b/' src/app.py", "sed -i.bak 's/a/b/' src/app.py",
            "sed -i -e 's/a/b/' src/app.py", "sed -ni 's/a/b/p' src/app.py", "sed --in-place 's/a/b/' src/app.py",
            "sed --in-place=.bak -e 's/a/b/' src/app.py", "sed -E -i 's/a/b/' README.md",
        ])
        self.all_allowed([
            "sed -i 's/a/b/' plan/x.md", "sed -i '' 's/a/b/' plan/x.md", "sed -n 's/a/b/p' src/app.py",
            "sed 's/a/b/' src/app.py > plan/out.md", "sed -e 's/a/b/' src/app.py",
        ])

    def test_cp_install_ln_and_mv(self):
        self.all_product_refused([
            "cp plan/x.md src/y.md", "cp -r plan src/", "cp -t src plan/x.md", "cp --target-directory=src plan/x.md",
            "install -m 755 plan/x.md src/y", "ln -s ../plan/x.md src/link", "ln plan/x.md src/hard",
            "mv plan/x.md src/", "mv src/app.py plan/app.py", "mv -f src/app.py plan/", "mv -t src plan/x.md",
        ])
        self.all_allowed([
            "cp src/app.py plan/app.py", "cp -r src plan/", "cp -t plan src/app.py", "cp src/app.py research/",
            "install -m 644 src/app.py plan/app.py", "ln -s ../src plan/s", "mv plan/x.md plan/y.md", "mv plan/x.md maps/",
        ])

    def test_rm_and_touch(self):
        self.all_product_refused([
            "rm src/app.py", "rm -rf src", "rm -f -- src/app.py", "touch src/new.py", "touch README.md",
            "rm plan/x.md src/app.py", "rm -rf .", "rm -rf plan/../src", "touch -- -weird/../src/x",
        ])
        self.all_allowed(["rm plan/x.md", "rm -rf plan", "touch plan/new.md", "touch maps/a research/b", "rm -f $TMP"])

    def test_shell_writes_into_the_prototype_folder(self):
        self.all_allowed([
            "echo x > prototype/calendar/note.md", "cp /tmp/pick.zip prototype/calendar/pick.zip",
            "mv prototype/calendar.tmp prototype/calendar", "cd prototype && touch calendar-2/note.md",
        ])
        self.all_product_refused([
            "echo x > prototypes/calendar/index.html", "cp /tmp/pick.zip src/prototype/pick.zip",
            "mv prototype/calendar src/calendar",
        ])

    def test_mkdir_is_allowed(self):
        self.all_allowed(["mkdir src/new", "mkdir -p plan/a/b"])

    def test_unresolvable_targets_are_allowed(self):
        self.all_allowed([
            "rm $TARGET", "rm src/$NAME", "touch `date`.txt", "cp plan/x.md $DEST", "echo x | tee ${OUT}",
            "rm \"$(pwd)/src/app.py\"",
        ])

    def test_cd_is_followed(self):
        src = os.path.join(self.root, "src")
        self.all_product_refused([
            "cd src && touch a.py", "cd src; touch a.py", "cd src\ntouch a.py", "cd ./src && rm app.py",
            "cd plan && cd ../src && touch a.py", "pushd src && touch a.py", "cd " + src + " && echo x > a.py",
            "cd ~ && touch a.py",
        ])
        self.all_allowed(["cd plan && touch a.md", "cd src && cd ../plan && touch a.md", "cd src; cd /; touch /tmp-not-a-project-file-zzz"])
        self.all_allowed(["cd $SOMEWHERE && touch a.py", "cd - && touch a.py"])
        self.all_product_refused(["cd .. && touch src/a.py"], cwd=os.path.join(self.root, "plan"))
        self.all_allowed(["touch a.md"], cwd=os.path.join(self.root, "plan"))
        self.all_product_refused(["touch a.py"], cwd=src)

    def test_hidden_behind_a_prefix_or_separator(self):
        self.all_product_refused([
            "FOO=bar touch src/a.py", "A=1 B=2 rm src/app.py", "command rm src/app.py", "env FOO=1 rm src/app.py",
            "env rm src/app.py", "/bin/rm src/app.py", "sudo rm src/app.py", "time touch src/a.py", "nohup touch src/a.py",
            "true && rm src/app.py", "false || rm src/app.py", "true; rm src/app.py", "echo a | tee src/a.py",
            "(rm src/app.py)", "echo $(rm src/app.py)", "{ rm src/app.py; }", "if true; then rm src/app.py; fi",
            "ls\nrm src/app.py", "ls \\\n && rm src/app.py", "bash -c 'rm src/app.py'", "sh -c \"touch src/a.py\"",
            "bash -lc 'cd src && touch a.py'", "eval 'rm src/app.py'", "eval rm src/app.py", "exec rm src/app.py",
            "echo ok # note\nrm src/app.py", "echo 'it''s' > src/a.py",
        ])
        self.all_allowed(["FOO=bar touch plan/a.md", "command rm plan/x.md", "bash -c 'touch plan/a.md'", "echo rm src/app.py"])

    def test_quoted_and_escaped_operators_are_not_syntax(self):
        self.all_allowed([
            "grep '>' src/app.py", "grep \">>\" src/app.py", "echo a \\> src/app.py", "grep -c '|' src/app.py",
            "echo \"a; rm src/app.py\"", "echo 'a && touch src/a.py'", "git log --grep='a > b'",
        ])
        self.all_product_refused(["echo '>' > src/a.py", "echo \"a > b\" > src/a.py", "grep '|' x ; rm src/app.py"])

    def test_comments_are_not_commands(self):
        self.all_allowed(["echo ok # rm src/app.py", "# rm src/app.py\nls", "echo a#b > plan/a.md", "git push origin cross/job-map-x # main"])
        self.all_product_refused(["echo ok # note\ntouch src/a.py", "echo '#' > src/a.py", "# plan\nrm src/app.py"])

    def test_wrapper_options_that_take_a_value(self):
        self.all_product_refused(["env -u FOO rm src/app.py", "sudo -u root rm src/app.py", "env -i -u A -u B touch src/a.py"])

    def test_commands_that_cannot_be_tokenised_are_allowed(self):
        self.all_allowed(["echo \"unterminated > src/a.py", "echo 'oops > src/a.py"])

    def test_other_commands_are_allowed(self):
        self.all_allowed([
            "ls src", "cat src/app.py", "grep -rn x src", "git status", "git log --oneline", "git diff", "git worktree list",
            "git worktree add ../x -b research/y", "git add -A", "git branch -D research/old", "git checkout -b research/z",
            "gh issue list", "gh issue create --title t --body b", "gh issue edit 3 --body-file plan/x.md",
            "gh label create map", "gh api repos/a/b/issues", "gh pr view 3", "gh pr list", "git merge-base main HEAD",
            "python3 -m unittest", "echo hi", "pwd", "mkdir -p src/new",
        ])


class Heredocs(HookCase):
    ISSUE = "gh issue create --title 'Map' --body-file - <<'EOF'\nIt's a map: a > b, c >> d, `x`, $(y)\nit's > src/app.py\nEOF"

    def test_heredoc_body_is_not_scanned(self):
        self.all_allowed([
            self.ISSUE,
            "cat <<'EOF' | gh issue create --body-file -\nWhat's > quoted\nrm src/app.py\nEOF",
            "gh issue create --body-file - <<EOF\nline > one\nEOF\ngh issue list",
            "cat <<-EOF > plan/a.md\n\tbody > x\n\tEOF",
            "cat > plan/a.md <<'EOF'\nbody's > src/x\nEOF",
            "gh issue comment 3 --body-file - <<'A' && gh issue comment 4 --body-file - <<'B'\none's > x\nA\ntwo's > y\nB",
        ])

    def test_commands_around_a_heredoc_are_checked(self):
        self.all_product_refused([
            "cat > src/a.py <<'EOF'\nbody\nEOF",
            "cat <<'EOF'\nbody\nEOF\nrm src/app.py",
            "touch src/a.py\ncat <<'EOF'\nbody\nEOF",
            "cat <<'EOF' | tee src/a.py\nbody\nEOF",
        ])

    def test_heredoc_with_no_end_is_not_hidden(self):
        self.all_product_refused(["echo '<<EOF'\nrm src/app.py", "echo $((1<<2))\nrm src/app.py"])


class GitCommit(HookCase):
    def setUp(self):
        super().setUp()
        self.map = self.make_dir()
        shutil.rmtree(self.map)
        git(self.root, "worktree", "add", "-q", "--orphan", "-b", "cross/job-map-x", self.map)
        self.prototype = os.path.join(self.root, ".cross-worktrees", "proto")
        git(self.root, "worktree", "add", "-q", "-b", "prototype/p", self.prototype)

    def test_commit_on_the_map_branch_is_allowed(self):
        self.all_allowed(["git commit -m x", "git commit -am 'it'\"'\"'s'", "FOO=bar git commit -m x"], cwd=self.map)

    def test_commit_on_a_prototype_branch_is_refused(self):
        self.all_git_refused(["git commit -m x", "git -C " + self.prototype + " commit -m x"], cwd=self.prototype)
        self.all_git_refused(["git -C " + self.prototype + " commit -m x", "cd " + self.prototype + " && git commit -m x"])

    def test_commit_message_heredoc_inside_command_substitution(self):
        message = "git commit -m \"$(cat <<'EOF'\nFix it's > broken; rm src/app.py\nEOF\n)\""
        self.all_allowed([message], cwd=self.map)
        self.all_git_refused([message])

    def test_commit_on_an_unborn_orphan_branch(self):
        branch = subprocess.run(
            ["git", "-C", self.map, "rev-parse", "--verify", "-q", "HEAD"], capture_output=True, env=clean_env(),
        )
        self.assertNotEqual(branch.returncode, 0)
        self.all_allowed(["git commit -m first"], cwd=self.map)

    def test_commit_on_any_other_branch_is_refused(self):
        self.all_git_refused([
            "git commit -m x", "git commit -a", "FOO=bar git commit -m x", "command git commit -m x",
            "env git commit -m x", "/usr/bin/git commit -m x", "git -c commit.gpgsign=false commit -m x",
            "git --no-pager commit -m x", "git add -A && git commit -m x",
        ])

    def test_git_dash_c_folder_decides(self):
        self.all_allowed(["git -C " + self.map + " commit -m x"])
        self.all_git_refused(["git -C " + self.root + " commit -m x"], cwd=self.map)
        self.all_git_refused(["git -C ../.cross-worktrees/proto commit -m x"], cwd=os.path.join(self.root, "plan"))
        self.all_allowed(["git -C " + self.root + " -C " + self.map + " commit -m x"])
        self.all_allowed(["git -c user.name=t -C " + self.map + " commit -m x"], cwd=self.root)

    def test_cd_before_commit_is_followed(self):
        self.all_allowed(["cd " + self.map + " && git commit -m x"])
        self.all_allowed(["cd " + self.map + "\ngit commit -m x"])
        self.all_git_refused(["cd " + self.root + " && git commit -m x"], cwd=self.map)
        self.all_git_refused(["cd plan && git commit -m x"], cwd=self.map)

    def test_unknown_folder_or_branch_is_refused_with_a_literal_path_hint(self):
        detached = self.make_dir()
        shutil.rmtree(detached)
        git(self.root, "worktree", "add", "-q", "--detach", detached)
        not_a_repo = self.make_dir()
        cases = [
            ("git -C $DIR commit -m x", self.map), ("cd $DIR && git commit -m x", self.map),
            ("git -C `pwd` commit -m x", self.map), ("git commit -m x", detached),
            ("git commit -m x", not_a_repo), ("git --git-dir=" + self.root + "/.git commit -m x", self.map),
            ("cd - && git commit -m x", self.map),
        ]
        for command, cwd in cases:
            with self.subTest(command=command):
                result = self.bash(command, cwd)
                self.assert_refused(result, command)
                self.assertIn("literal path", result.stderr)

    def test_fresh_unborn_repo_on_a_map_branch(self):
        fresh = self.make_dir()
        git(fresh, "init", "-q", "-b", "cross/job-map-fresh")
        self.all_allowed(["git commit -m x"], cwd=fresh)

    def test_branch_name_must_start_with_the_prefix(self):
        git(self.map, "checkout", "-q", "-b", "cross/job-mapx")
        self.all_git_refused(["git commit -m x"], cwd=self.map)
        git(self.map, "checkout", "-q", "-b", "feature/cross/job-map-x")
        self.all_git_refused(["git commit -m x"], cwd=self.map)


class GitPush(HookCase):
    def test_explicit_map_branches_are_allowed(self):
        self.all_allowed([
            "git push origin cross/job-map-x", "git push -u origin cross/job-map-y", "git push origin refs/heads/cross/job-map-x",
            "git push origin HEAD:cross/job-map-x", "git push origin main:refs/heads/cross/job-map-y",
            "git push origin cross/job-map-x cross/job-map-y", "git push -o ci.skip origin cross/job-map-x",
            "git push --set-upstream origin cross/job-map-a/b", "FOO=1 git push origin cross/job-map-x",
            "git -C plan push origin cross/job-map-x", "git push origin cross/job-map-x && git push origin cross/job-map-y",
        ])

    def test_anything_not_explicit_is_refused(self):
        self.all_git_refused([
            "git push", "git push origin", "git push -u origin", "git push origin main", "git push origin HEAD",
            "git push origin cross/job-map-x main", "git push origin refs/tags/v1", "git push origin refs/heads/main",
            "git push origin HEAD:main", "git push origin 'cross/job-map-*'", "git push origin cross/job-map-x:main",
            "git push origin cross/job-mapx", "git push origin refs/heads/*:refs/heads/*", "git push origin prototype",
            "git push origin prototype/y", "git push -u origin prototype/calendar", "git push origin main:refs/heads/prototype/y",
            "git push origin HEAD:prototype/y", "git push origin cross/job-map-x prototype/y",
        ])

    def test_deleting_the_maps_own_branch_is_allowed(self):
        self.all_allowed(["git push --delete origin cross/job-map-x", "git push -d origin cross/job-map-x"])

    def test_all_mirror_tags_delete_and_force_are_refused(self):
        self.all_git_refused([
            "git push --all origin", "git push --all origin cross/job-map-x", "git push --mirror origin", "git push --tags origin",
            "git push origin cross/job-map-x --tags", "git push --follow-tags origin cross/job-map-x", "git push --delete origin prototype/p", "git push -d origin research/x",
            "git push origin :cross/job-map-x", "git push origin main --delete", "git push -f origin cross/job-map-x",
            "git push --force origin cross/job-map-x", "git push origin cross/job-map-x --force",
            "git push --force-with-lease origin cross/job-map-x", "git push --force-with-lease=cross/job-map-x origin cross/job-map-x",
            "git push --force-if-includes origin cross/job-map-x", "git push origin +cross/job-map-x", "git push -uf origin cross/job-map-x",
            "git push origin cross/job-map-x:+cross/job-map-y", "git push origin --force cross/job-map-x",
        ])


class RefusedCommands(HookCase):
    def test_merging_and_pull_requests_are_refused(self):
        self.all_git_refused([
            "git merge main", "git rebase main", "git cherry-pick abc", "git revert abc", "git am x.patch", "git pull",
            "git pull origin main", "git -C src merge main", "FOO=1 git merge main", "command git rebase main",
            "env git pull", "git -c k=v --no-pager merge x", "gh pr create --title t", "gh pr merge 3",
            "gh pr create", "gh -R a/b pr create", "gh --repo a/b pr merge 3 --squash", "cd plan && git pull",
            "echo x && gh pr merge 3", "bash -c 'git merge main'",
        ])

    def test_lookalikes_are_allowed(self):
        self.all_allowed([
            "git merge-base a b", "git rebase-x", "git revert-x", "gh pr view 3", "gh pr list", "gh pr checks 3",
            "gh issue create --title 'pr create'", "echo git merge", "git log --merges",
        ])

    def test_reason_names_only_the_map_pr(self):
        result = self.bash("git merge main")
        self.assert_refused(result)
        self.assertIn("cross/job-map-", result.stderr)
        self.assertNotIn("prototype", result.stderr)

    def test_reason_for_product_code_names_the_prototype_folder(self):
        result = self.run_hook("Write", {"file_path": os.path.join(self.root, "src", "app.py")})
        self.assert_product_refused(result)
        self.assertIn("prototype/", result.stderr)
        self.assertNotIn("prototypes/", result.stderr)


class SubfolderProjectsAndFileCommands(HookCase):
    def test_project_in_a_subfolder_of_a_repo(self):
        project = os.path.join(self.root, "packages", "app")
        write_file(os.path.join(project, "src", "app.py"))
        for rel in ("plan/plan-1.md", "maps/m/map.md"):
            path = os.path.join(project, rel)
            self.assert_allowed(self.run_hook("Write", {"file_path": path}, project, CLAUDE_PROJECT_DIR=project), rel)
        path = os.path.join(project, "src", "app.py")
        self.assert_product_refused(self.run_hook("Write", {"file_path": path}, project, CLAUDE_PROJECT_DIR=project))

    def test_globs_and_git_file_commands_on_product_code(self):
        self.all_product_refused([
            "sed -i '' s/a/b/ src/*.py", "git rm src/app.py", "git mv src/app.py src/b.py", "git mv src/app.py plan/b.py",
        ])
        self.all_allowed(["sed -i '' s/a/b/ plan/*.md", "git rm plan/x.md", "git mv plan/x.md plan/y.md"])

    def test_git_commands_that_rewrite_files_or_history(self):
        self.all_git_refused(["git apply plan/fix.patch", "git restore src/app.py", "git reset --hard HEAD~1", "gh pr new --fill"])


if __name__ == "__main__":
    unittest.main()
