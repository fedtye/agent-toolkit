#!/usr/bin/env bash
set -euo pipefail

root="$(cd -- "$(dirname -- "$0")" && pwd -P)"
preview=0
backup=0
pstack=0
native=0
conflicts=0
clients=()
for arg in "$@"; do
  case "$arg" in
    --dry-run) preview=1 ;;
    --backup) backup=1 ;;
    --pstack-java) pstack=1 ;;
    --plugin) native=1 ;;
    codex|claude|opencode) clients+=("$arg") ;;
    -h|--help)
      echo '用法：./install.sh [--dry-run] [--backup] [--pstack-java] [codex] [claude] [opencode]'
      echo '--pstack-java 仅链接 pstack 中文版的 Skill，不改全局规则。'
      echo '--plugin 构建并安装 pstack-java 原生插件，支持 codex、claude，默认两端。'
      echo '默认安装到三个客户端。--dry-run 只预览，--backup 先备份冲突项再链接。'
      exit 0 ;;
    *) echo "未知参数：$arg，使用 --help 查看用法" >&2; exit 2 ;;
  esac
done
if (( native )); then
  if (( pstack || backup )); then echo '--plugin 不与软链接选项混用' >&2; exit 2; fi
  if (( ${#clients[@]} == 0 )); then clients=(codex claude); fi
  for client in "${clients[@]}"; do
    if [[ "$client" == opencode ]]; then echo 'OpenCode 请使用 --pstack-java' >&2; exit 2; fi
  done
  run_plugin_command() {
    if (( preview )); then printf '%q ' "$@"; printf '\n'; else "$@"; fi
  }
  run_plugin_command python3 "$root/bundles/pstack-java/build.py"
  for client in "${clients[@]}"; do
    run_plugin_command "$client" plugin marketplace add "$root/dist/pstack-java/$client"
    case "$client" in
      codex) run_plugin_command codex plugin add pstack-java@agent-toolkit ;;
      claude) run_plugin_command claude plugin install pstack-java@agent-toolkit ;;
    esac
  done
  exit 0
fi
if (( ${#clients[@]} == 0 )); then clients=(codex claude opencode); fi
: "${HOME:?未设置 HOME}"
source_skills="$root/skills"
list="$root/bundles/pstack-java/skills.txt"
[[ -s "$list" ]] || { echo '缺少 pstack 技能清单' >&2; exit 1; }
if (( pstack )); then
  while IFS= read -r name; do
    [[ -f "$source_skills/$name/SKILL.md" ]] || { echo "缺少技能 $name" >&2; exit 1; }
  done < "$list"
else
  [[ -f "$root/AGENTS.md" && -d "$source_skills" ]] || { echo '仓库缺少 AGENTS.md 或 skills/' >&2; exit 1; }
fi

link_entry() {
  local src="$1" dst="$2" saved
  if [[ -L "$dst" && "$dst" -ef "$src" ]]; then
    echo "已链接  $dst"
    return
  fi
  if [[ -e "$dst" || -L "$dst" ]]; then
    if (( ! backup )) || [[ "$dst" -ef "$src" ]]; then
      echo "跳过冲突  $dst" >&2
      conflicts=$((conflicts + 1))
      return
    fi
    saved="$backup_dir/${dst#"$base"/}"
    echo "备份  $dst -> $saved"
    if (( ! preview )); then
      mkdir -p "$(dirname "$saved")"
      mv "$dst" "$saved"
    fi
  fi
  echo "链接  $dst -> $src"
  if (( ! preview )); then
    mkdir -p "$(dirname "$dst")"
    ln -s "$src" "$dst"
  fi
}

stamp="$(date +%Y%m%d-%H%M%S)-$$"
for client in "${clients[@]}"; do
  rules=AGENTS.md
  case "$client" in
    codex) base="${CODEX_HOME:-$HOME/.codex}" ;;
    claude) base="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"; rules=CLAUDE.md ;;
    opencode) base="${XDG_CONFIG_HOME:-$HOME/.config}/opencode" ;;
  esac
  backup_dir="$base/agent-toolkit-backups/$stamp"
  if (( ! pstack )); then link_entry "$root/AGENTS.md" "$base/$rules"; fi
  for skill in "$source_skills"/*; do
    [[ -f "$skill/SKILL.md" ]] || continue
    if grep -Fxq -- "${skill##*/}" "$list"; then
      if (( ! pstack )); then continue; fi
    elif (( pstack )); then
      continue
    fi
    link_entry "$skill" "$base/skills/${skill##*/}"
  done
done
if (( conflicts )); then
  echo "已跳过 $conflicts 个冲突项。请核对内容，确认要替换时使用 --backup。" >&2
  exit 1
fi
