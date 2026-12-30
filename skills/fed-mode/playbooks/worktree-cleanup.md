# 清理工作树和模拟器

1. 记录快照并审计。先运行 `df -h /`，再从本技能目录运行 `scripts/worktree-audit.sh [-b <pr-base-ref>] [repo-path]`，遵循[让验证可以重跑](../../principle-build-the-lever/SKILL.md)。不传 `-b` 时按 `origin/HEAD` 判定 `MERGED`，PR 指向其他分支时传 `-b origin/<branch>`。路径一律取自 `git worktree list`，不手写。<!-- fedflow:tree -->手写 `myrepo-worktrees/x` 会漏掉实际位于 `.cursor/worktrees/myrepo/x` 的副本<!-- /fedflow -->，见[把经验变成约束](../../principle-encode-lessons-in-structure/SKILL.md)。脚本按大小、使用时间、合并状态、未提交工作、PR 状态和最近触及它的会话分类并建议去向。<!-- fedflow:audit -->会话扫描慢，在允许读取的范围内放到后台。<!-- /fedflow -->
2. 分类只提供建议，不代表删除许可。按[用实际结果验收](../../principle-prove-it-works/SKILL.md)，以实际置顶和活跃会话为准。从用户或侧边栏获取清单，逐个交叉核对。工具曾将用户置顶的工作树标为 `safe`，冲突时以置顶清单为准。
3. 删除前核实使用情况。每条 `verify-recent-chat` 和其他存疑项都分派给获准使用的子智能体查阅相关会话记录，报告会话是否置顶、是否进行中、涉及哪些工作树。记录体积大，按[控制上下文用量](../../principle-guard-the-context-window/SKILL.md)处理。置顶会话可能通过后台子智能体在相邻工作树创建候选比较和复现环境，即使侧边栏从未显示其名称，也仍在使用。按主流程“子智能体”一节选择推理强度。
4. 不可恢复的损失必须暂停确认。`wip:N` 表示 N 项受跟踪的未提交修改。先展示差异并请用户决定。干净工作树可从分支恢复，未提交的内容一删就没了。`scratch:N` 表示 N 个未跟踪的临时文件，核实可丢弃后逐一列名。仅在明确获准时清理干净、已合并且未使用的工作树。`wip` 和使用中的工作树暂停处理。
5. 只清理确认过的集合。逐路径运行 `git worktree remove <path>`，确实需要且获准强制清理时才用 `git worktree remove --force <path>`。若目录仅因被忽略的构建产物而残留，重新核实绝对路径和剩余内容，获准后才对该目录用 `rm -rf`。随后运行 `git worktree prune`。保留分支引用，确保提交不丢。再次执行 `df -h /` 并重列工作树。
6. 模拟器及其他空间来源。模拟器通常是下一个大项。单独确认清理范围后，`xcrun simctl --set testing delete all` 删除 XCTestDevices 克隆，`xcrun simctl delete unavailable` 清理不可用设备，`xcrun simctl runtime list` 列出运行时，再用 `xcrun simctl runtime delete <id>` 删除选定的旧版本。仍有需要可检查 Xcode 的 `DerivedData` 和 `iOS DeviceSupport`<!-- fedflow:cache -->、`~/Library/Application Support/Cursor` 中的 `state.vscdb.backup` 与 `snapshots/roots/<root>`（曾作为工作区打开的文件夹所对应的 `<root>` 可能异常膨胀）<!-- /fedflow -->，以及 pnpm、uv、brew、yarn 缓存。只清理授权覆盖且用户未要求保留的缓存。

这一流程直接删除用户状态，没有代码评审替你发现失误。上述检查就是评审。

**回复**中给出 `df -h /` 前后结果、释放空间、清理的工作树，并逐个用一行解释保留原因，例如哪个会话在用，或存在哪些未提交工作。
