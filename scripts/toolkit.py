"""统一管理仓库软链接与本地市场插件。"""
import argparse
import json
import os
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / "bundles/pstack-java"
PLUGIN = "pstack-java@agent-toolkit"
HOME = Path.home()
BASES = {
    "codex": Path(os.getenv("CODEX_HOME") or HOME / ".codex"),
    "claude": Path(os.getenv("CLAUDE_CONFIG_DIR") or HOME / ".claude"),
    "opencode": Path(os.getenv("XDG_CONFIG_HOME") or HOME / ".config") / "opencode",
}
STAMP = time.strftime("%Y%m%d-%H%M%S") + f"-{os.getpid()}"


def arguments():
    action = sys.argv[1]
    parser = argparse.ArgumentParser(prog=f"./{action}.sh", description={
        "install": "默认链接全局规则和个人技能。",
        "uninstall": "默认移除本仓库的规则和个人技能链接，自动恢复对应备份。",
        "status": "默认查看所有安装方式。",
        "update": "从当前工作树更新已安装的内容，不拉取远端代码。",
    }[action])
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--plugin", action="store_true", help="原生插件，仅 Codex、Claude Code")
    modes.add_argument("--pstack-java", action="store_true", help="仅 pstack 技能软链接")
    modes.add_argument("--links", action="store_true", help="仅全局规则和个人技能软链接")
    parser.add_argument("--dry-run", action="store_true", help="只预览，不执行变更")
    if action == "install":
        parser.add_argument("--backup", action="store_true", help="安装软链接时先备份冲突项")
    else:
        parser.set_defaults(backup=False)
    parser.add_argument("clients", nargs="*", metavar="客户端", help="codex、claude、opencode，可多选")
    args = parser.parse_intermixed_args(sys.argv[2:])
    args.action = action
    if args.backup and args.plugin:
        parser.error("--backup 仅用于安装软链接")
    if set(args.clients) - BASES.keys() or (args.plugin and "opencode" in args.clients):
        parser.error("请检查客户端名称，OpenCode 仅支持软链接")
    args.clients = list(dict.fromkeys(args.clients or (["codex", "claude"] if args.plugin else BASES)))
    args.all_modes = action in ("status", "update") and not (args.plugin or args.pstack_java or args.links)
    return args


def owned(dst, src):
    # 比较直接目标，既能识别失效链接，也不会删除经第三方目录间接指向本仓库的链接。
    return dst.is_symlink() and os.readlink(dst) == str(src)


def backups(base, dst):
    folder = base / "agent-toolkit-backups"
    if not folder.is_dir():
        return []
    matches = []
    for stamp in folder.iterdir():
        if not re.fullmatch(r"\d{8}-\d{6}-\d+", stamp.name) or stamp.is_symlink():
            continue
        saved = stamp / dst.relative_to(base)
        if not saved.parent.is_symlink() and os.path.lexists(saved):
            matches.append(saved)
    return sorted(matches, reverse=True)


def remove_link(base, dst, src, preview):
    saved = backups(base, dst)
    if len(saved) > 1:
        raise ValueError(f"{dst} 有多份备份，保留链接，请先核对 {saved}")
    print("移除链接", dst)
    if saved:
        print("恢复", saved[0], "->", dst)
    if preview:
        return
    if not owned(dst, src):
        raise ValueError(f"目标已变化，保留 {dst}")
    dst.unlink()
    if saved:
        try:
            saved[0].rename(dst)
        except OSError:
            dst.symlink_to(src)
            raise


def create_link(base, dst, src, args):
    saved = None
    if os.path.lexists(dst):
        if not args.backup or dst.resolve() == src.resolve():
            raise ValueError(f"跳过冲突 {dst}")
        saved = base / "agent-toolkit-backups" / STAMP / dst.relative_to(base)
        if backups(base, dst):
            raise ValueError(f"已有待恢复备份，保留 {dst}")
        print("备份", dst, "->", saved)
    print("链接", dst, "->", src)
    if args.dry_run:
        return
    dst.parent.mkdir(parents=True, exist_ok=True)
    if saved:
        saved.parent.mkdir(parents=True, exist_ok=True)
        dst.rename(saved)
    try:
        dst.symlink_to(src)
    except OSError:
        if saved and not os.path.lexists(dst):
            saved.rename(dst)
        raise


def links(client, args, pstack):
    base = BASES[client]
    skills = base / "skills"
    bundle = set((BUNDLE / "skills.txt").read_text().splitlines())
    if not bundle or any(not n or n.startswith(".") or Path(n).name != n for n in bundle):
        raise ValueError("pstack 技能清单无效")
    personal = {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")} - bundle
    entries = {}
    if not pstack:
        entries[base / ("CLAUDE.md" if client == "claude" else "AGENTS.md")] = ROOT / "AGENTS.md"
    for name in sorted(bundle if pstack else personal):
        entries[skills / name] = ROOT / "skills" / name
    if not pstack and skills.is_dir():
        for dst in skills.iterdir():
            if dst.name.startswith("."):
                continue
            src = ROOT / "skills" / dst.name
            if dst.name not in bundle and owned(dst, src):
                entries[dst] = src
    label = "pstack 技能" if pstack else "规则和个人技能"
    managed = {dst for dst, src in entries.items() if owned(dst, src)}
    if args.action == "update" and not managed:
        print(client, label, "未链接，跳过")
        return
    bad = []
    count = 0
    for dst, src in entries.items():
        valid = (src / "SKILL.md").is_file() if dst.parent == skills else src.is_file()
        try:
            stale = dst.parent == skills and not src.exists() and not pstack
            if args.action == "update" and stale and dst in managed:
                remove_link(base, dst, src, args.dry_run)
            elif args.action == "uninstall":
                if dst in managed:
                    remove_link(base, dst, src, args.dry_run)
                    count += 1
                elif backups(base, dst):
                    raise ValueError(f"链接已被替换，保留 {dst} 和备份 {backups(base, dst)}")
            elif not valid:
                raise ValueError(f"源文件缺失 {src}")
            elif dst in managed:
                count += 1
            elif args.action == "status":
                if os.path.lexists(dst):
                    print("非本仓库链接", dst)
            else:
                create_link(base, dst, src, args)
                count += 1
        except (OSError, ValueError) as exc:
            bad.append(str(exc))
    print(client, label, "移除" if args.action == "uninstall" else "链接", f"{count}/{len(entries)}")
    if bad:
        raise ValueError("\n".join(bad))


def query(client, *args):
    data = subprocess.check_output([client, "plugin", *args, "--json"], text=True)
    return json.loads(data)


def installed(client):
    if client == "codex":
        items = query(client, "list", "-m", "agent-toolkit")["installed"]
        return next((x for x in items if x["pluginId"] == PLUGIN), None)
    return next((x for x in query(client, "list") if x["id"] == PLUGIN and x["scope"] == "user"), None)


def native(client, args):
    def run(*command):
        if args.dry_run:
            print(shlex.join(map(str, command)))
        else:
            subprocess.run(command, check=True)

    if not shutil.which(client):
        if args.all_modes:
            print(client, "未找到命令，跳过原生插件")
            return
        raise ValueError(f"未找到命令 {client}")
    market = ROOT / "dist/pstack-java" / client
    current = installed(client)
    if current:
        print(client, PLUGIN, current.get("version", ""), "已启用" if current["enabled"] else "已禁用")
    else:
        print(client, PLUGIN, "未安装")
    if args.action == "status" or (not current and args.action != "install"):
        return
    sources = query(client, "marketplace", "list")
    if client == "codex":
        sources = sources["marketplaces"]
    existing = next((x for x in sources if x["name"] == "agent-toolkit"), None)
    if existing:
        path = existing.get("root" if client == "codex" else "path")
        if not path or Path(path).resolve() != market.resolve():
            raise ValueError(f"同名市场来自其他位置，跳过 {client}")
    elif current:
        raise ValueError("无法核对安装来源，保留原插件")
    if args.action == "uninstall":
        if client == "codex":
            run(client, "plugin", "remove", PLUGIN)
        else:
            run(client, "plugin", "uninstall", PLUGIN, "--scope", "user", "--keep-data")
    else:
        if args.action == "update" and not current["enabled"]:
            print(client, "跳过已禁用插件")
            return
        run(sys.executable, BUNDLE / "build.py", client)
        if not existing:
            run(client, "plugin", "marketplace", "add", market)
        if client == "codex":
            run(client, "plugin", "add", PLUGIN)
        else:
            run(client, "plugin", "update" if current else "install", PLUGIN, "--scope", "user")
    if not args.dry_run and bool(installed(client)) != (args.action != "uninstall"):
        raise ValueError(f"{client} 插件状态与预期不符")


def main():
    sys.stdout.reconfigure(line_buffering=True)
    args = arguments()
    failed = False
    if args.dry_run:
        print("仅预览，不执行变更")
    for client in args.clients:
        modes = ["plugin", "links", "pstack"] if args.all_modes else [
            "plugin" if args.plugin else "pstack" if args.pstack_java else "links"]
        for mode in modes:
            try:
                if mode == "plugin":
                    if client != "opencode":
                        native(client, args)
                else:
                    links(client, args, mode == "pstack")
            except (ValueError, OSError, subprocess.CalledProcessError, KeyError) as exc:
                print(f"{client}  {exc}", file=sys.stderr)
                failed = True
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
