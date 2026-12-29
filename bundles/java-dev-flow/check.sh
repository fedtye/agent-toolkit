#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
python3 bundles/java-dev-flow/build.py
python3 - <<'PY'
import json
import re
from pathlib import Path

bundle = Path("bundles/java-dev-flow")
expected = set((bundle / "skills.txt").read_text().splitlines())
assert len(expected) == 60
for name in expected:
    src = Path("skills") / name
    assert not (src / "agents/openai.yaml").exists(), src
    assert "disable-model-invocation:" not in (src / "SKILL.md").read_text().split("---", 2)[1], src
for client in ("codex", "claude", "cursor"):
    base = Path("dist/java-dev-flow") / client
    root = (base / "plugins/java-dev-flow").resolve()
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
    assert len(list((skills / "poteto-mode/playbooks").glob("*.md"))) == 22
    if client != "codex":
        assert {p.stem for p in (root / "agents").glob("*.md")} == {"poteto-agent", "comment-sicko"}
    else:
        assert (skills / "poteto-mode/poteto-agent.md").is_file()
        assert (skills / "no-comments/comment-sicko.md").is_file()
    for f in skills.glob("*/SKILL.md"):
        header = f.read_text().split("---", 2)[1]
        explicit = f.parent.name != "setup-pstack"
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
    for f in (root / "agents").glob("*.md"):
        visit(f)
    for f in skills.rglob("*.md"):
        if "scripts" not in f.parts:
            assert f.resolve() in seen, f
    print(client, "插件、技能、角色和文档链接检查通过")
PY
java --source 17 skills/java-best-practices/references/Order.java
node --test skills/statechart/scripts/test/chart.test.ts
