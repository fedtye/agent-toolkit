# 创建合并请求

供其他交付流程在结尾调用。先核实目标仓库、基线、分支归属和授权。只有获得推送、发布授权才执行相应外部操作，否则准备好本地差异和 PR 文案后交接。

从主干创建独立 Git 工作树，排除无关改动。经授权将本次提交变基整理成可独立合入的小提交。提交前对差异运行 <!-- fedflow:clean -->`cursor-team-kit` 的 `/deslop`<!-- /fedflow -->。工具不可用时，直接审查差异并清理冗余。

标题采用 `type(scope): subject`。若变更围绕一个具体符号，标题写出它的名称。正文控制在 40 行以内，一分钟能读完。按顺序使用 `## Why`、`## What changed`、`## Scope`、`## Tradeoffs`、`## Blast Radius`、`## Verification`，空节省略。取舍只写评审者很可能追问的落选方案。

按基准分支依次叠放后续 PR。先核对是否已有同分支请求。新 PR 直接置为可评审，使用当前任务的 PR 工具并设 `draft: false`。没有对应工具时用 `gh pr create`，不传 `--draft`。若 Origin CLI 能识别仓库，也可用 `origin pr create --status open`。回读链接、目标分支和提交号。开 PR 不会自动开始[跟踪](babysit.md)。
