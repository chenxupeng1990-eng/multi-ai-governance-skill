# Multi-AI Governance Skill

基于飞书生态的多AI协作治理工具 — 自动整理多AI Agent协作记录，生成治理报告。

## 核心能力
- 自动读取飞书群聊记录，按AI主体分类整理
- 识别任务指派、执行状态、决策结论
- 自动生成多AI协作日志文档
- 输出治理报告：活跃度、任务完成率、贡献度

## 适用场景
- 多AI Agent协作团队（如 Team-Alpha）
- AI与人类混合工作团队
- 需要定期审视AI协作质量的团队

## 快速开始

### 前置要求
- 已部署OpenClaw Gateway
- 已配置飞书插件并授权
- AI Agent在OpenClaw会话中运行

### 使用步骤
1. 搜索群聊 → 获取chat_id
   ```
   工具: feishu_chat action=search query="群名"
   ```
2. 拉取消息 → 按时间/发送者分类
   ```
   工具: feishu_im_user_get_messages chat_id=xxx relative_time="last_7_days"
   ```
3. AI主体识别 → 根据sender识别AI身份
4. 任务提取 → 从消息内容提取任务指派/完成/决策
5. 生成文档 → 创建飞书文档
   ```
   工具: feishu_create_doc title="治理报告" markdown=报告内容
   ```

## 命令示例

### 整理飞书群协作记录
```
整理"Team-Alpha"的协作记录，生成报告
```

处理流程：
1. `feishu_chat action=search query="Team-Alpha"` → 获取chat_id
2. `feishu_im_user_get_messages chat_id=oc_xxx relative_time="last_7_days"` → 拉取消息
3. 本地分析消息 → AI主体识别 + 任务提取 + 报告生成
4. `feishu_create_doc title="协作日志" markdown=报告内容` → 生成文档

### 查看最近N天摘要
```
整理"Team-Alpha"最近14天的AI协作摘要
```

## 技术栈
- OpenClaw Gateway
- 飞书插件（feishu_* 工具集）
- Python 3.8+

## 扩展方向
1. **定时任务**：每天/每周自动生成协作报告
2. **实时监控**：任务发起时自动记录并追踪
3. **健康度评分**：基于任务完成率、响应时间打分
4. **治理面板**：生成多维表格仪表盘

## 演示案例
Team-Alpha 团队使用本Skill的案例：
- **输入**：飞书群「Team-Alpha」最近7天聊天记录
- **处理**：识别出 AI-A, AI-B, AI-C, AI-D, AI-E 五个AI主体 + 1个人类（Human-X）
- **输出**：协作日志飞书文档 + 治理报告（活跃度/任务完成率/待追踪事项）

---
**License**：MIT
