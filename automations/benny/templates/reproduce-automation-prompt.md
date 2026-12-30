# 复现自动化提示模板

> 供复制后的设置流程参考。内置 `automate` 确认复制包已经提交到自动化运行的仓库后，把此处意图转述进草稿。

本轮读取并遵循 `.cursor/automations/benny/skills/reproduce-and-fix-issues/SKILL.md`。

配置文件只有提交到同一目标仓库后才能用下列仓库相对路径引用。否则转述配置值。禁止使用插件源码或缓存路径。

```text
{{BENNY_CONFIG_PATH}}
```

触发信息如下。

```json
{
  "source_channel_id": "{{SLACK_CHANNEL_ID}}",
  "message_ts": "{{SLACK_MESSAGE_TS}}",
  "thread_ts": "{{SLACK_THREAD_TS_OR_EMPTY}}"
}
```

创建时说明由配置的 Slack 来源频道中新顶层报告触发。列出配置的仓库、默认分支、工单系统、控制适配器、功能地图及创建草稿 PR 的能力。

来源频道和根消息时间戳不可变。任一缺失或与配置不符就停止，不发言。

在这个讨论串内等待配置的分诊身份发出已配置的标记。只在收到 `[benny:bug]` 或 `[benny:performance]` 时继续。

必须有配置的控制适配技能才可尝试复现。通过真实 UI 两次复现可区分该问题的确切症状。验证已有 PR 或提交，不在其上另写修复。只有确认复现且通过操作文件的修复条件，才尝试范围受限的修复。

只有协调者可在 Slack 发言。每份子任务提示都必须禁止 `SendSlackMessage`、`PostToSlack`、`chat.postMessage` 和其他一切 Slack 写操作。子任务只返回发现。

永不在来源频道发顶层消息。
