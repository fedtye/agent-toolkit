"""读取本仓库的插件清单。"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = "java-dev-flow"


def catalog():
    return {path.parent.name: path.parent for path in sorted((ROOT / "bundles").glob("*/skills.txt"))
            if re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", path.parent.name)}


def market_name(name):
    # 保留已有安装的市场标识，其他插件各自拥有独立目录和市场。
    return "agent-toolkit" if name == DEFAULT else f"agent-toolkit-{name}"


def skill_names(bundle):
    names = (bundle / "skills.txt").read_text().splitlines()
    if (not names or len(names) != len(set(names)) or
            any(not n or n.startswith(".") or Path(n).name != n for n in names)):
        raise ValueError(f"{bundle.name} 技能清单无效")
    return names
