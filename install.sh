#!/usr/bin/env bash
set -euo pipefail

root="$(cd -- "$(dirname -- "$0")" && pwd -P)"
preview=0
backup=0
conflicts=0
clients=()
for arg in "$@"; do
  case "$arg" in
    --dry-run) preview=1 ;;
    --backup) backup=1 ;;
    codex|claude|opencode) clients+=("$arg") ;;
    -h|--help)
      echo '用法：./install.sh [--dry-run] [--backup] [codex] [claude] [opencode]'
      echo '默认安装到三个客户端。--dry-run 只预览，--backup 先备份冲突项再链接。'
      exit 0 ;;
    *) echo "未知参数：$arg，使用 --help 查看用法" >&2; exit 2 ;;
  esac
done
if (( ${#clients[@]} == 0 )); then clients=(codex claude opencode); fi
: "${HOME:?未设置 HOME}"
[[ -f "$root/AGENTS.md" && -d "$root/skills" ]] || { echo '仓库缺少 AGENTS.md 或 skills/' >&2; exit 1; }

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
  link_entry "$root/AGENTS.md" "$base/$rules"
  for skill in "$root"/skills/*; do
    [[ -f "$skill/SKILL.md" ]] || continue
    link_entry "$skill" "$base/skills/${skill##*/}"
  done
done
if (( conflicts )); then
  echo "已跳过 $conflicts 个冲突项。请核对内容，确认要替换时使用 --backup。" >&2
  exit 1
fi
