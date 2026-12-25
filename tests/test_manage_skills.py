import os
import runpy
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent
SCRIPT = REPO / "home/bin/gremlins/executable_manage-skills"


class Home:
    """Throwaway home folder, with some agents installed"""

    def __init__(self, path, capsys):
        self.path = path
        self.capsys = capsys
        self.root = path / ".local/share/skills"
        self.claude = path / ".claude/skills"
        self.agents = path / ".agents/skills"
        self.main = runpy.run_path(str(SCRIPT))["main"]

    def install(self, *agents):
        for agent in agents:
            path = self.path / "bin" / agent
            path.parent.mkdir(exist_ok=True)
            path.touch(mode=0o755)

    def configure(self, *folders):
        self.root.mkdir(parents=True, exist_ok=True)
        lines = "".join(f"    ~/.local/share/skills/{folder}\n" for folder in folders)
        (self.root / "config.ini").write_text(f"# Some comment\n[skills]\nfolders =\n{lines}")

    def skill(self, path, text=None):
        folder = self.root / path
        folder.mkdir(parents=True)
        (folder / "SKILL.md").write_text(text or f"---\nname: {folder.name}\ndescription: Some skill\n---\n\n# Title\n")
        return folder

    def run(self, *args):
        code = self.main([str(arg) for arg in args])
        captured = self.capsys.readouterr()
        return code, captured.out + captured.err


@pytest.fixture
def home(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("PATH", str(tmp_path / "bin"))
    return Home(tmp_path, capsys)


def links(folder):
    return {path.name: os.readlink(path) for path in folder.iterdir() if path.is_symlink()}


def test_our_skills(home):
    source = REPO / "home/dot_local/share/skills"
    code, output = home.run("verify-layout", source)
    assert output.startswith("personal skills OK")
    assert code == 0
    for path in source.rglob("SKILL.md"):
        home.skill(str(path.parent.relative_to(source)).replace("exact_", ""), path.read_text())
    code, output = home.run("check", *home.root.iterdir())
    assert "skills OK" in output
    assert code == 0


def test_verify_layout(home):
    source = home.path / "source"

    def verify():
        code, output = home.run("verify-layout", source)
        assert code == (0 if " OK" in output else 1)
        return [line.replace("manage-skills: ~/source", "") for line in output.splitlines()]

    either = ": must have either exact_personal or exact_work"
    assert verify() == [either]
    (source / "exact_shared/exact_one/references").mkdir(parents=True)
    (source / "exact_shared/exact_one/__pycache__").mkdir()
    (source / "exact_shared/two").mkdir()
    assert verify() == [
        "/exact_shared/exact_one/references: must be named exact_references",
        "/exact_shared/two: must be named exact_two",
        either,
    ]

    # Personal
    (source / "exact_shared/exact_one/references").rmdir()
    (source / "exact_shared/two").rmdir()
    (source / "exact_personal").mkdir()
    (source / "exact_shared/.keep").touch()
    assert verify() == ["/exact_personal: .keep is missing", ": config.ini is missing"]
    (source / "exact_personal/.keep").touch()
    (source / "config.ini.tmpl").touch()
    assert verify() == ["personal skills OK, 3 folders"]
    (source / "exact_typo").mkdir()
    (source / "exact_typo/.keep").touch()
    assert verify() == [": 'typo' can't be in the personal repo"]
    (source / "exact_typo").rename(source / "exact_work")
    assert verify() == [either]

    # Work
    (source / "exact_personal/.keep").unlink()
    (source / "exact_personal").rmdir()
    assert verify() == [": 'shared' can't be in the work repo", ": config.ini must come from the personal repo only"]
    (source / "config.ini.tmpl").unlink()
    (source / "exact_shared").rename(source / "exact_work/exact_shared")
    assert verify() == ["work skills OK, 3 folders"]


def test_checksum(home):
    def checksum():
        code, output = home.run("checksum")
        assert code == 0
        assert len(output.strip()) == 64
        return output

    seen = [checksum()]  # New machine, `chezmoi diff` must work before the first apply
    one = home.skill("shared/one")
    code, output = home.run("checksum")
    assert code == 1  # Fail early, chezmoi stops there
    assert "config.ini" in output
    home.configure("shared", "gone")
    seen.append(checksum())
    home.install("pi", "claude")
    assert home.run("installed-agents") == (0, "claude\npi\n")
    seen.append(checksum())
    (one / "more.md").write_text("foo")
    seen.append(checksum())
    (one / "more.md").write_text("bar")
    seen.append(checksum())
    (one / "more.md").rename(one / "other.md")
    seen.append(checksum())
    one.rename(home.root / "shared/two")
    seen.append(checksum())
    assert len(set(seen)) == len(seen)

    home.skill("personal/inactive")
    home.run("sync")
    assert checksum() == seen[-1]


def test_sync(home):
    one = home.skill("shared/one")
    two = home.skill("personal/two")
    home.skill("work/three")
    home.configure("shared", "personal")
    home.install("claude")
    code, output = home.run("sync", "-n")
    assert code == 0
    assert output.splitlines() == [
        "~/.claude/skills: would link one -> ~/.local/share/skills/shared/one",
        "~/.claude/skills: would link two -> ~/.local/share/skills/personal/two",
    ]
    assert not home.claude.exists()

    assert home.run("sync")[0] == 0
    assert links(home.claude) == {"one": str(one), "two": str(two)}
    assert not home.agents.exists()  # Only for agents that are installed
    assert home.run("sync") == (0, "no changes\n")

    home.install("codex")
    assert home.run("sync")[0] == 0
    assert links(home.agents) == {"one": str(one), "two": str(two)}

    # A skill that moved, one that's not wanted here anymore, and a folder that's not there
    two.rename(home.root / "shared/two")
    one.rename(home.root / "personal/one")
    home.configure("shared", "gone")
    code, output = home.run("sync")
    assert code == 0
    assert "skipped ~/.local/share/skills/gone: no such folder" in output
    assert "~/.claude/skills: remove one\n" in output
    assert links(home.claude) == links(home.agents) == {"two": str(home.root / "shared/two")}


def test_leaves_others_alone(home):
    home.skill("shared/one")
    home.skill("shared/two")
    home.configure("shared")
    home.install("claude")
    (home.claude / "one").mkdir(parents=True)
    (home.claude / "elsewhere").symlink_to(home.path / "elsewhere")
    code, output = home.run("sync")
    assert code == 1
    assert "~/.claude/skills/one is in the way, it's not ours" in output
    assert links(home.claude) == {"elsewhere": str(home.path / "elsewhere")}  # All or nothing

    (home.claude / "one").rename(home.claude / "other")
    assert home.run("sync")[0] == 0
    assert (home.claude / "other").is_dir()
    assert sorted(links(home.claude)) == ["elsewhere", "one", "two"]


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("# Title", "must start with a frontmatter"),
        ("---\nname: bad\n", "must start with a frontmatter"),
        ("---\nname: other\ndescription: foo\n---\n", "name 'other' must be the same as its folder"),
        ("---\ndescription: foo\n---\n", "name '' must be the same as its folder"),
        ("---\nname: bad\n---\n", "description must have 1 to 1024 characters, not 0"),
        (f"---\nname: bad\ndescription: >-\n  {'x' * 600}\n  {'x' * 600}\n---\n", "characters, not 1201"),
        ("---\nname: bad\ndescription: foo\nwhen: now\n---\n", "unknown keys: when"),
        ("---\nname: bad\ndescription: use it: often\n---\n", "'description' must be quoted"),
        ("---\nname: bad\ndescription: foo\ndescription: bar\n---\n", "'description' is given twice"),
        ("---\nname: bad\ndescription: foo\n- bar\n---\n", "can't parse line: - bar"),
        ("---\nname: bad\ndescription: foo\ndisable-model-invocation: maybe\n---\n", "must be true or false"),
    ],
)
def test_malformed(home, text, expected):
    home.skill("shared/bad", text)
    home.skill("shared/good")
    home.configure("shared")
    home.install("claude")
    code, output = home.run("check")
    assert code == 1
    assert expected in output
    assert home.run("sync") == (1, output)
    assert not home.claude.exists()


def test_other_problems(home):
    code, output = home.run("sync")
    assert code == 1
    assert "config.ini" in output

    home.skill("shared/Bad_Name")
    home.skill("shared/one", '---\nname: one\ndescription: "quoted: fine"\nmetadata:\n  foo: bar\n---\n')
    home.skill("personal/one")
    (home.root / "shared/empty").mkdir()
    home.configure("shared", "personal", "gone")
    code, output = home.run("check")
    assert code == 1
    assert output.splitlines() == [
        "manage-skills: ~/.local/share/skills/gone: no such folder",
        "manage-skills: ~/.local/share/skills/shared/Bad_Name: folder name must be lowercase words separated by '-', at most 64 characters",
        "manage-skills: ~/.local/share/skills/shared/empty: no SKILL.md",
        "manage-skills: ~/.local/share/skills/personal/one: same name as ~/.local/share/skills/shared/one",
    ]
