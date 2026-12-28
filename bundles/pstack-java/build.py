#!/usr/bin/env python3
"""从公共源码组装三个独立的本地插件，不写入客户端配置。"""
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

bundle = Path(__file__).resolve().parent
root = bundle.parents[1]
output = root / "dist" / bundle.name
names = (bundle / "skills.txt").read_text().splitlines()
implicit_skills = {"setup-pstack"}
ignore = shutil.ignore_patterns("node_modules", ".DS_Store", "__pycache__", "*.log", ".env", ".env.*")


def build(client, target):
    source = root / "integrations" / client
    plugin = target / "plugins" / bundle.name
    manifest = Path("plugins") / bundle.name / f".{client}-plugin" / "plugin.json"
    files = [manifest]
    if client == "codex":
        files.append(Path(".agents/plugins/marketplace.json"))
        template = (source / "plugins" / bundle.name / "openai.yaml.template").read_text()
    elif client == "claude":
        files.append(Path(".claude-plugin/marketplace.json"))
    for file in files:
        json.loads((source / file).read_text())
        (target / file).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source / file, target / file)
    for name in names:
        src = root / "skills" / name
        if not name or Path(name).name != name or not (src / "SKILL.md").is_file():
            raise ValueError(f"无效的技能目录 {name!r}")
        dest = plugin / "skills" / name
        shutil.copytree(src, dest, ignore=ignore)
        if name in implicit_skills:
            continue
        path = dest / "SKILL.md"
        text = path.read_text()
        if client == "codex":
            heading = re.search(r"^# (.+)$", text, re.M)
            if not heading:
                raise ValueError(f"技能缺少一级标题 {name}")
            policy = dest / "agents/openai.yaml"
            policy.parent.mkdir(exist_ok=True)
            title = json.dumps(heading.group(1).strip(), ensure_ascii=False)
            policy.write_text(template.format(title=title))
        else:
            path.write_text(text.replace("---\n", "---\ndisable-model-invocation: true\n", 1))
    for role in ("comment-sicko", "poteto-agent"):
        body = (root / "agents" / f"{role}.md").read_text()
        if client == "cursor" and role == "poteto-agent":
            body = body.replace("---\n", "---\nis_background: true\n", 1)
        if client == "codex":
            # 角色说明随技能交付，不依赖客户端注册自定义角色。
            name = "no-comments" if role == "comment-sicko" else "poteto-mode"
            folder = plugin / "skills" / name
            (folder / f"{role}.md").write_text(body.replace("../skills/", "../"))
            with (folder / "SKILL.md").open("a") as handle:
                handle.write(f"\n需要独立执行者时，先读取[角色说明]({role}.md)，将职责交给已获授权的执行者。\n")
        else:
            (plugin / "agents").mkdir(exist_ok=True)
            (plugin / "agents" / f"{role}.md").write_text(body)
    shutil.copy2(bundle / "LICENSE", plugin)
    readme = (bundle / "README.md").read_text().replace("](../../skills/", "](skills/")
    (plugin / "README.md").write_text(readme)


def main():
    clients = ("codex", "claude", "cursor")
    selected = sys.argv[1:]
    if selected and (len(selected) != 1 or selected[0] not in clients):
        raise SystemExit("用法：build.py [codex|claude|cursor]")
    output.parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as temp:
        staged = Path(temp) / bundle.name
        for client in selected or clients:
            build(client, staged / client)
        marker = ".agent-toolkit-build"
        if output.is_symlink() or (output.exists() and not (output / marker).is_file()):
            raise FileExistsError(f"拒绝覆盖非构建目录 {output}")
        target = output
        if selected:
            output.mkdir(exist_ok=True)
            target = output / selected[0]
            staged = staged / selected[0]
            (output / marker).touch()
        else:
            (staged / marker).touch()
        old = Path(temp) / "previous"
        if target.exists():
            target.rename(old)
        try:
            staged.rename(target)
        except OSError:
            if old.exists():
                old.rename(target)
            raise
    print(f"插件构建完成  {target}")


if __name__ == "__main__":
    main()
