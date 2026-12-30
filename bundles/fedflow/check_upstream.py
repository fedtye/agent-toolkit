"""核对固定版本的上游清单、文件映射和未改写的工具。只读，不下载文件。"""
import argparse
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
MANIFEST = HERE / "upstream.sha256"
NAMES = {
    "poteto-agent.md": "fed-agent.md",
    "poteto-mode": "fed-mode",
    "poteto-help": "fed-help",
    "setup-pstack": "setup-fedflow",
    "typescript-best-practices": "java-best-practices",
    "02-poteto-mode.md": "02-fed-mode.md",
}
SPECIAL = {
    "LICENSE": "bundles/fedflow/LICENSE",
    "README.md": "docs/upstream.md",
    ".cursor-plugin/plugin.json": "integrations/cursor/plugins/fedflow/.cursor-plugin/plugin.json",
    "plugin.json": "integrations/cursor/plugins/fedflow/.cursor-plugin/plugin.json",
    ".gitignore": ".gitignore",
    "assets/logo.png": None,  # 上游品牌图标不作为 FedFlow 标识。
}


def target(name):
    if name in SPECIAL:
        return SPECIAL[name]
    return Path(*(NAMES.get(part, part) for part in Path(name).parts))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", nargs="?", type=Path, help="可选的上游 pstack 目录")
    args = parser.parse_args()
    expected = {}
    for row in MANIFEST.read_text().splitlines():
        sha, name = row.split("  ", 1)
        expected[name] = sha
    failures = []
    if args.source:
        if not (args.source / "skills/poteto-mode/SKILL.md").is_file():
            parser.error("请指定包含 skills/poteto-mode 的 pstack 目录")
        actual = {p.relative_to(args.source).as_posix(): digest(p)
                  for p in args.source.rglob("*") if p.is_file()
                  and not {".git", "node_modules"}.intersection(p.relative_to(args.source).parts)}
        for name in sorted(actual.keys() | expected.keys()):
            if actual.get(name) != expected.get(name):
                status = "新增" if name not in expected else "移除" if name not in actual else "变更"
                failures.append(f"上游{status}  {name}")
    for name, sha in expected.items():
        dest = target(name)
        if dest is None:
            continue
        path = ROOT / dest
        if not path.is_file():
            failures.append(f"缺少对应文件  {name} -> {dest}")
        elif "/scripts/" in name or name.startswith("docs/guide/images/") or name.endswith(".tsv"):
            if digest(path) != sha and hashlib.sha256(
                path.read_bytes().replace(b"fed-mode", b"poteto-mode")
            ).hexdigest() != sha:
                failures.append(f"工具或资源发生变化  {dest}")
        elif path.suffix == ".md" and not any("一" <= c <= "鿿" for c in path.read_text()):
            failures.append(f"未发现中文  {dest}")
    if failures:
        raise SystemExit("\n".join(failures))
    print(f"已核对上游 {len(expected)} 项映射，排除原品牌图标。文件检查不判断译文语义。")


if __name__ == "__main__":
    main()
