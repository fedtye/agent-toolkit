# Benny

Benny 提供两项处理 Slack 问题报告的 Cursor 自动化。一项分诊每份报告，另一项复现已确认的缺陷，并可准备小范围修复草稿。

本目录只是未启用的配置和自动化源文件，不会注册为斜杠技能。

## 设置方法

1. 请 Cursor 阅读 [FOR_AGENTS.md](./FOR_AGENTS.md)，指定目标仓库。
2. 让设置流程把本目录整体合入目标仓库的 `.cursor/automations/benny/`。保留仅在目标中存在的文件，有冲突先审查，不覆盖本地修改。
3. 在目标仓库的 `.cursor/settings.json` 中启用 FedFlow，提供共享依赖。

```json
{
  "plugins": {
    "fedflow": { "enabled": true }
  }
}
```

4. 用户自有配置放在复制包之外，例如 `.cursor/benny/`。按需调整 [配置示例](./templates/configuration.example.yaml) 和 [功能地图示例](./skills/reproduce-and-fix-issues/references/feature-map.example.md) 的副本。
5. 启用任一自动化前先提交 `.cursor/settings.json`、`.cursor/automations/benny/` 和不含秘密的配置。
6. 审查新自动化草稿，或在编辑器里更新已有自动化。获准后发送无害测试报告，核验来源频道里的所有发言都留在原讨论串内。
