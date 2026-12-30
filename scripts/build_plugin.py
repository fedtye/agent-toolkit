#!/usr/bin/env python3
"""从公共源码组装三个独立的本地插件，不写入客户端配置。"""
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

from fedflow_docs import render_docs
from catalog import ROOT as root, DEFAULT, catalog, market_name, skill_names

ignore = shutil.ignore_patterns("node_modules", ".DS_Store", "__pycache__", "*.log", ".env", ".env.*")


def write_json(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(content, ensure_ascii=False, indent=2) + "\n")


def build(bundle, client, target):
    source = root / "integrations" / client
    plugin = target / "plugins" / bundle.name
    manifest = Path("plugins") / bundle.name / f".{client}-plugin" / "plugin.json"
    config = source / manifest
    if not config.exists():
        config = bundle / "plugin.json"
    metadata = json.loads(config.read_text())
    if metadata.get("name") != bundle.name:
        raise ValueError(f"插件名称与目录不一致 {config}")
    if client == "codex":
        metadata.setdefault("skills", "./skills/")
    write_json(target / manifest, metadata)
    if client in ("codex", "claude"):
        path = Path(".agents/plugins" if client == "codex" else ".claude-plugin") / "marketplace.json"
        market = json.loads((source / path).read_text())
        market["name"] = market_name(bundle.name)
        entry, = market["plugins"]
        entry["name"] = bundle.name
        location = f"./plugins/{bundle.name}"
        if client == "codex":
            entry["source"]["path"] = location
        else:
            entry["source"] = location
            market["metadata"]["description"] = metadata["description"]
        write_json(target / path, market)
    if client == "codex" and bundle.name == DEFAULT:
        template = (source / "plugins" / bundle.name / "openai.yaml.template").read_text()
    for name in skill_names(bundle):
        src = root / "skills" / name
        if not (src / "SKILL.md").is_file():
            raise ValueError(f"无效的技能目录 {name!r}")
        dest = plugin / "skills" / name
        shutil.copytree(src, dest, ignore=ignore)
        if bundle.name != DEFAULT or name == "setup-fedflow":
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
    if (bundle / "LICENSE").is_file():
        shutil.copy2(bundle / "LICENSE", plugin)
    if (bundle / "README.md").is_file():
        readme = (bundle / "README.md").read_text().replace("](../../skills/", "](skills/")
        if bundle.name == DEFAULT:
            readme = readme.replace("](../../docs/", "](docs/")
        (plugin / "README.md").write_text(readme)
    if bundle.name == DEFAULT:
        add_roles(client, plugin)
        render_docs(bundle, client, plugin)


def add_roles(client, plugin):
    for role in ("comment-sicko", "fed-agent"):
        body = (root / "agents" / f"{role}.md").read_text()
        if client == "cursor" and role == "fed-agent":
            body = body.replace("---\n", "---\nis_background: true\n", 1)
        if client == "codex":
            # 角色说明随技能交付，不依赖客户端注册自定义角色。
            name = "no-comments" if role == "comment-sicko" else "fed-mode"
            folder = plugin / "skills" / name
            (folder / f"{role}.md").write_text(body.replace("../skills/", "../"))
            with (folder / "SKILL.md").open("a") as handle:
                handle.write(f"\n需要独立执行者时，先读取[角色说明]({role}.md)，将职责交给已获授权的执行者。\n")
        else:
            (plugin / "agents").mkdir(exist_ok=True)
            (plugin / "agents" / f"{role}.md").write_text(body)


def main():
    bundles = catalog()
    if len(sys.argv) < 2 or sys.argv[1] not in bundles:
        raise SystemExit("请指定已登记的插件名称")
    bundle = bundles[sys.argv[1]]
    output = root / "dist" / bundle.name
    clients = ("codex", "claude", "cursor")
    selected = sys.argv[2:]
    if selected and (len(selected) != 1 or selected[0] not in clients):
        raise SystemExit("用法：build_plugin.py 插件名 [codex|claude|cursor]")
    output.parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as temp:
        staged = Path(temp) / bundle.name
        for client in selected or clients:
            build(bundle, client, staged / client)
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
