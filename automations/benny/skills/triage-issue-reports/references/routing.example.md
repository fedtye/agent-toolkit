# 路由表示例

将本文件复制到 `.cursor/automations/benny/` 之外，例如 `.cursor/benny/routing.md`，替换所有占位符。将 `routing.map_path` 指向副本。刷新包时不得覆盖它。

分诊技能将此表视作数据。路由需要报告或原因追踪提供证据，仅凭关键词命中不够。

```yaml
routes:
  - name: "billing-example"
    match:
      product_areas:
        - "billing-area-placeholder"
      code_paths:
        - "billing-code-path-placeholder"
      error_signatures:
        - "billing-error-placeholder"
    destination:
      slack_channel: "billing-channel-placeholder"
      tracker_team: "billing-team-placeholder"
    owners:
      - "billing-owner-placeholder"
    allow_feature_owner_ping: false

  - name: "desktop-example"
    match:
      product_areas:
        - "desktop-area-placeholder"
      code_paths:
        - "desktop-code-path-placeholder"
      error_signatures:
        - "desktop-error-placeholder"
    destination:
      slack_channel: "desktop-channel-placeholder"
      tracker_team: "desktop-team-placeholder"
    owners:
      - "desktop-owner-placeholder"
    allow_feature_owner_ping: false

fallback:
  destination: ""
  owners: []
  allow_feature_owner_ping: false

ping_policy:
  default: "off"
  allow:
    - "configured-feature-owner"
    - "confirmed-regression-author"
  deny:
    - "broad-on-call-group"
    - "unverified-owner"
```

## 规则

- 除非有团队接受所有未匹配报告，否则 `fallback.destination` 留空。
- 使用稳定的产品区域、代码路径和错误特征。
- 公开副本不得包含私密数据。
- 待发布示例不能粘贴真实用户或频道 ID。
- 目标团队同意之前，关闭功能负责人提醒。
- 转交只告诉报告者去向，自动化绝不跨频道发帖。
