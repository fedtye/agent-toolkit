# 分诊自动化提示模板

> 供复制后的设置流程参考。内置 `automate` 确认复制包已经提交到自动化运行的仓库后，把此处意图转述进草稿。

本轮读取并遵循 `.cursor/automations/benny/skills/triage-issue-reports/SKILL.md`。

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

创建时说明由配置的 Slack 来源频道中新顶层报告触发。

来源频道和根消息时间戳不可变。任一缺失或与配置不符就停止，不发言，不写工单。

分类、附件审查、原因追踪、路由、查重、工单写入和最终判定均由已提交的操作文件规定。禁止发布进度消息或在来源频道发顶层消息。

只有协调者可在 Slack 发言。所有受委派执行者都只读，只返回发现，并明确禁止执行任何 Slack 写入。

只发一条判定，结尾恰好包含下列配置标记之一。

```text
[benny:bug]
[benny:performance]
[benny:other]
```

缺陷或性能标记可以添加 `tracker=<URL>`。
