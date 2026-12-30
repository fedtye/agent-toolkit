#!/usr/bin/env bash
# 在临时仓库、用户目录和真实客户端 CLI 中验证脚本。
set -euo pipefail
cd "$(dirname "$0")/.."
sandbox="$(mktemp -d)"
trap 'rm -rf -- "$sandbox"' EXIT
export HOME="$sandbox/home" CODEX_HOME="$sandbox/home/.codex"
export CLAUDE_CONFIG_DIR="$HOME/.claude" XDG_CONFIG_HOME="$HOME/.config"
repo="$sandbox/test repo"
mkdir -p "$repo" "$CODEX_HOME" "$CLAUDE_CONFIG_DIR"
cp -R *.sh scripts AGENTS.md skills agents integrations bundles docs "$repo/"
cd "$repo"
mkdir -p bundles/potato-2 skills/example-two
echo example-two > bundles/potato-2/skills.txt
echo '{"name":"potato-2","version":"1.0.0","description":"用于验证独立安装的第二套插件。"}' > bundles/potato-2/plugin.json
printf '%s\n' '---' 'name: example-two' 'description: 第二套插件的测试技能。' '---' '# 测试技能' > skills/example-two/SKILL.md
./status.sh --list-plugins | grep 'potato-2 1 个 Skill'
if ./install.sh --plugin missing codex 2>/dev/null; then exit 1; fi
test ! -d dist
mkdir -p "skills/test skill" "$CODEX_HOME/skills/test skill" "$CODEX_HOME/skills/other"
echo 个人技能 > "skills/test skill/SKILL.md"
echo 用户规则 > "$CODEX_HOME/AGENTS.md"
echo 用户技能 > "$CODEX_HOME/skills/test skill/data"
./install.sh --dry-run --backup codex
test ! -d "$CODEX_HOME/agent-toolkit-backups"
if ./install.sh codex 2>/dev/null; then exit 1; fi
./install.sh --backup codex
./install.sh --backup codex
test -L "$CODEX_HOME/AGENTS.md"
test ! -e "$CODEX_HOME/skills/tdd"
test ! -e "$CODEX_HOME/skills/example-two"
mkdir skills/new
echo 新技能 > skills/new/SKILL.md
./update.sh --links codex
test -L "$CODEX_HOME/skills/new"
mv skills/new skills/renamed
./update.sh --links codex
test ! -L "$CODEX_HOME/skills/new"
test -L "$CODEX_HOME/skills/renamed"
./uninstall.sh --dry-run codex
test -L "$CODEX_HOME/AGENTS.md"
./uninstall.sh codex
./uninstall.sh codex
grep 用户规则 "$CODEX_HOME/AGENTS.md"
grep 用户技能 "$CODEX_HOME/skills/test skill/data"
test -d "$CODEX_HOME/skills/other"
echo 原始规则 > "$CLAUDE_CONFIG_DIR/CLAUDE.md"
./install.sh --backup claude
unlink "$CLAUDE_CONFIG_DIR/CLAUDE.md"
echo 后来修改 > "$CLAUDE_CONFIG_DIR/CLAUDE.md"
if ./uninstall.sh claude 2>/dev/null; then exit 1; fi
grep 后来修改 "$CLAUDE_CONFIG_DIR/CLAUDE.md"
grep 原始规则 "$CLAUDE_CONFIG_DIR"/agent-toolkit-backups/*/CLAUDE.md
./install.sh --fedflow opencode > "$sandbox/log"
links="$XDG_CONFIG_HOME/opencode/skills"
test "$(find "$links" -type l | wc -l)" -eq 60
unlink "$links/arena"
ln -s "$sandbox" "$links/arena"
./uninstall.sh --fedflow opencode > "$sandbox/log"
test "$(readlink "$links/arena")" = "$sandbox"
test "$(find "$links" -type l | wc -l)" -eq 1
echo 软链接测试通过
if [[ "${1:-}" != --native ]]; then exit 0; fi
./install.sh --plugin --dry-run
test ! -d dist
./install.sh --plugin potato-2
test ! -d dist/fedflow
test "$(./status.sh --plugin potato-2 | grep -c 已启用)" -eq 2
test "$(./status.sh --plugin fedflow | grep -c 未安装)" -eq 2
./install.sh --plugin
./status.sh --plugin
for base in "$CODEX_HOME" "$CLAUDE_CONFIG_DIR"; do
  cache=("$base"/plugins/cache/agent-toolkit/fedflow/*)
  test "${#cache[@]}" -eq 1
  test "$(find "${cache[0]}/skills" -name SKILL.md | wc -l)" -eq 60
  test ! -e "${cache[0]}/automations"
  test "$(find "${cache[0]}" -name SKILL.md | wc -l)" -eq 60
  test -f "${cache[0]}/docs/guide/README.md"
  if [[ "$base" == "$CODEX_HOME" ]]; then
    grep -Fq '$fed-mode' "${cache[0]}/README.md"
  else
    grep -Fq '/fedflow:fed-mode' "${cache[0]}/README.md"
  fi
done
echo 独立更新 >> skills/example-two/SKILL.md
./update.sh --plugin potato-2 codex
grep 独立更新 "$CODEX_HOME"/plugins/cache/agent-toolkit-potato-2/potato-2/*/skills/example-two/SKILL.md
if grep 独立更新 dist/potato-2/claude/plugins/potato-2/skills/example-two/SKILL.md; then exit 1; fi
./uninstall.sh --plugin potato-2 codex
./status.sh --plugin potato-2 codex | grep 未安装
./status.sh --plugin fedflow codex | grep 已启用
echo 本地变更 >> skills/tdd/SKILL.md
./update.sh --plugin codex
grep 本地变更 "$CODEX_HOME"/plugins/cache/agent-toolkit/fedflow/*/skills/tdd/SKILL.md
if grep 本地变更 dist/fedflow/claude/plugins/fedflow/skills/tdd/SKILL.md; then exit 1; fi
./update.sh --plugin claude
grep 本地变更 dist/fedflow/claude/plugins/fedflow/skills/tdd/SKILL.md
./uninstall.sh --plugin codex --dry-run
./status.sh --plugin codex | grep 已启用
./uninstall.sh --plugin codex
./status.sh --plugin claude | grep 已启用
./uninstall.sh --plugin
./uninstall.sh --plugin
./update.sh --plugin
test "$(./status.sh --plugin | grep -c 未安装)" -eq 2
./status.sh --plugin potato-2 claude | grep 已启用
./uninstall.sh --plugin potato-2 claude
./status.sh --plugin potato-2 claude | grep 未安装
echo 插件测试通过
