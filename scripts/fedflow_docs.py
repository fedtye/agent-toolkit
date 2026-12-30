"""只渲染 FedFlow 的文档。普通 Markdown 保持不变，标记内为源码阅读版。"""
import re
import shutil

from catalog import ROOT, skill_names

SLOT = re.compile(r"<!-- fedflow:([a-z-]+) -->(.*?)<!-- /fedflow -->", re.S)
PREFIX = {"claude": "/fedflow:", "codex": "$", "cursor": "/"}


def sections(path):
    parts = re.split(r"^<!-- section:([a-z-]+) -->$", path.read_text(), flags=re.M)
    result = {}
    for name, body in zip(parts[1::2], parts[2::2]):
        if name in result:
            raise ValueError(f"{path} 重复段落 {name}")
        result[name] = body.strip()
    return result


def render_docs(bundle, client, plugin):
    source = ROOT / "integrations" / client / "plugins" / bundle.name
    overrides = sections(bundle / "common.md.in")
    if client != "cursor":
        overrides.update(sections(bundle / "portable.md.in"))
    overrides.update(sections(source / "sections.md.in"))
    used = set()

    def expand(match):
        name, original = match.groups()
        used.add(name)
        return overrides.get(name, original.strip("\n"))

    # 只处理命令位置的已注册技能名，不能匹配目录、URL 和项目自己的 /verify-*。
    names = "|".join(map(re.escape, skill_names(bundle)))
    command = re.compile(r"(?<![A-Za-z0-9_./:-])/(" + names + r")(?![A-Za-z0-9_./-])")
    guide = ROOT / "docs/guide"
    target = plugin / "docs/guide"
    target.mkdir(parents=True)
    for page in guide.glob("*.md"):
        shutil.copy2(page, target / page.name)
    # 插图上印有原客户端命令时，其他客户端不分发该插图。
    images = target / "images"
    images.mkdir()
    for image in (guide / "images").glob("*.jpg"):
        if client != "cursor" and image.stem in {"recipes", "understanding", "design"}:
            continue
        shutil.copy2(image, images / image.name)
    terms = {}
    if client != "cursor":
        terms = portable_terms(client)
        isolate_audit(plugin)
    for path in plugin.rglob("*.md"):
        if "scripts" in path.relative_to(plugin).parts:
            continue
        body = SLOT.sub(expand, path.read_text())
        if "<!-- fedflow:" in body or "<!-- /fedflow -->" in body:
            raise ValueError(f"未闭合的客户端文档标记 {path}")
        body = command.sub(lambda m: PREFIX[client] + m[1], body)
        for old, new in terms.items():
            body = body.replace(old, new)
        path.write_text(body.rstrip() + "\n")
    unused = overrides.keys() - used
    if unused:
        raise ValueError(f"{client} 存在未使用的文档段落 {sorted(unused)}")


def portable_terms(client):
    """映射跨多份工作流重复出现的路径、工具和命令。"""
    claude = client == "claude"
    author = "当前会话的技能创作工具" if claude else "`skill-creator`"
    return {
        "~/.cursor/skills/": "~/.claude/skills/" if claude else "~/.agents/skills/",
        ".cursor/skills/": ".claude/skills/" if claude else ".agents/skills/",
        " `~/.cursor/projects/*/`": "其他项目目录",
        " `agent-transcripts/` 路径": "的会话记录路径",
        " `agent-transcripts/` 目录下": "会话目录下",
        " `agent-transcripts/` ": "的会话目录",
        "`create-skill`": author,
        "使用 `generalPurpose` 类型": "使用 `general-purpose` 类型" if claude else "以通用只读任务执行",
        "`AskQuestion`": "`AskUserQuestion`" if claude else "交互提问工具",
        "Grok Bot 用户可用": "具有可用 webhook 时可用",
        "Grok Bot": "机器人",
        "`/deslop`": "冗余代码检查",
        "`/loop 1h`": "每小时定时检查",
        "/loop 持续运行": "持续运行",
        "`/loop`": "循环检查",
        "用 /loop 运行": "循环运行",
        "`/visualize`": "可用的可视化工具",
        "用 /verify-<": "用 /verify-<" if claude else "用 $verify-<",
    }


def isolate_audit(plugin):
    """非原生环境仅扫描显式传入的本项目记录目录，不自动访问其他应用数据。"""
    path = plugin / "skills/fed-mode/scripts/worktree-audit.sh"
    text = path.read_text()
    start = text.index("# Transcripts dir:")
    end = text.index("now=$(date", start)
    text = text[:start] + 'transcripts="${FEDFLOW_TRANSCRIPTS_DIR:-}"\n' + text[end:]
    # 缺少会话记录时不能仅依据合并结果建议清理。
    condition = 'elif [ "$merged" = YES ] || [ "$pr" != "-" ]; then bucket=safe'
    if text.count(condition) != 1:
        raise ValueError("工作树分类规则已变化，请重新核对会话隔离方式")
    path.write_text(text.replace(condition, 'elif [ "$last" = "-" ]; then bucket=review\n\t\t\t' + condition))
