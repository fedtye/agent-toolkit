#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
python3 bundles/fedflow/check_upstream.py
python3 bundles/fedflow/build.py
python3 - <<'PY'
import json
import re
from pathlib import Path

bundle = Path("bundles/fedflow")
expected = set((bundle / "skills.txt").read_text().splitlines())
assert len(expected) == 60
for name in expected:
    src = Path("skills") / name
    assert not (src / "agents/openai.yaml").exists(), src
    assert "disable-model-invocation:" not in (src / "SKILL.md").read_text().split("---", 2)[1], src
for client in ("codex", "claude", "cursor"):
    base = Path("dist/fedflow") / client
    root = (base / "plugins/fedflow").resolve()
    manifest = json.loads((root / f".{client}-plugin/plugin.json").read_text())
    assert manifest["name"] == root.name
    if client != "cursor":
        market = ".agents/plugins" if client == "codex" else ".claude-plugin"
        entry = json.loads((base / market / "marketplace.json").read_text())["plugins"][0]
        source = entry["source"]
        assert entry["name"] == root.name
        assert (base / (source if client == "claude" else source["path"])).resolve() == root
    skills = root / "skills"
    assert {p.parent.name for p in skills.glob("*/SKILL.md")} == expected
    assert len(list((skills / "fed-mode/playbooks").glob("*.md"))) == 22
    if client != "codex":
        assert {p.stem for p in (root / "agents").glob("*.md")} == {"fed-agent", "comment-sicko"}
    else:
        assert (skills / "fed-mode/fed-agent.md").is_file()
        assert (skills / "no-comments/comment-sicko.md").is_file()
    for f in skills.glob("*/SKILL.md"):
        header = f.read_text().split("---", 2)[1]
        explicit = f.parent.name != "setup-fedflow"
        policy = f.parent / "agents/openai.yaml"
        assert policy.exists() == (client == "codex" and explicit), f
        if policy.exists():
            title = re.search(r"^# (.+)$", f.read_text(), re.M).group(1).strip()
            assert "display_name: " + json.dumps(title, ensure_ascii=False) in policy.read_text(), f
            assert "allow_implicit_invocation: false" in policy.read_text(), f
        assert ("disable-model-invocation: true" in header) == (client != "codex" and explicit), f
        assert f"name: {f.parent.name}\n" in header, f
        assert re.search(r"^description: .*?[一-鿿]", header, re.M), f
    seen = set()
    def visit(f):
        f = f.resolve()
        if f in seen:
            return
        seen.add(f)
        assert f.is_relative_to(root) and f.is_file(), f
        if f.suffix == ".md":
            for url in re.findall(r"\]\(([^)]+)\)", f.read_text()):
                if "://" not in url:
                    visit(f.parent / url.split("#")[0])
    visit(root / "README.md")
    assert len(list((root / "docs/guide").glob("[0-9][0-9]-*.md"))) == 10
    assert not (root / "automations").exists()
    assert not (root / "docs/harness").exists()
    assert len(list(root.rglob("SKILL.md"))) == 60
    for f in (root / "docs").rglob("*.md"):
        visit(f)
    prefix = {"codex": "$", "claude": "/fedflow:", "cursor": "/"}[client]
    for f in (root / "README.md", root / "docs/guide/01-setup.md", skills / "fed-help/SKILL.md"):
        assert prefix + "fed-mode" in f.read_text(), f
    forbidden = {
        "codex": r"claude|cursor|/fedflow:|subagent_type|AskUserQuestion",
        "claude": r"codex|cursor|\$fed-mode|generalPurpose",
        "cursor": r"codex|claude code|\.claude|claude\.md|/fedflow:|\$fed-mode",
    }[client]
    if client != "cursor":
        forbidden += r"|/loop\b|/deslop\b|/in-cloud|/add-plugin|update_state|SendToUser|agent-transcripts"
    commands = "|".join(map(re.escape, expected))
    for f in root.rglob("*.md"):
        body = f.read_text()
        hit = re.search(forbidden + r"|benny|opencode|<!-- fedflow:", body, re.I)
        assert not hit, (f, hit)
        for token in re.findall(r"(?<![a-zA-Z0-9_./:-])(/fedflow:|/|\$)(?:" + commands + r")(?![a-zA-Z0-9_./-])", body):
            assert token == prefix, (f, token)
    directory = {"codex": ".agents", "claude": ".claude", "cursor": ".cursor"}[client]
    verify = (skills / "create-verification-skill/SKILL.md").read_text()
    assert directory + "/skills/verify-<app>/SKILL.md" in verify, client
    audit = (skills / "fed-mode/scripts/worktree-audit.sh").read_text()
    assert (".cursor/projects/" in audit) == (client == "cursor")
    assert ("FEDFLOW_TRANSCRIPTS_DIR" in audit) == (client != "cursor")
    for f in (root / "agents").glob("*.md"):
        visit(f)
    for f in skills.rglob("*.md"):
        if "scripts" not in f.parts:
            assert f.resolve() in seen, f
    print(client, "插件、技能、角色和文档链接检查通过")
PY
java --source 17 skills/java-best-practices/references/Order.java
node --test skills/statechart/scripts/test/chart.test.ts
