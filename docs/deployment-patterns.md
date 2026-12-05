# 通用部署与定时触发指南（Deployment Patterns）

**Taste Atlas** 本身是一个纯内容与协议仓库，刻意不耦合任何聊天软件、Agent 运行时或云平台。不同用户可以根据自己手头的工具，用最顺手的方式把它跑起来。

---

## 核心原则：把「上游图谱」与「个人部署」拆开

建议采用两种目录方式之一：

1. **同目录隔离（最省事）**：直接 `git clone` 本仓库，把个人状态放在仓库内的 `workspace/`（已写入 `.gitignore`，不会污染 git 状态）。
2. **双目录解耦（最推荐）**：
   - 上游只读仓库：`~/repos/taste-atlas`（随时 `git pull` 更新社区新增条目）
   - 个人私有状态与部署胶水：`~/my-taste-atlas/`（通过环境变量 `TASTE_ATLAS_WORKSPACE=~/my-taste-atlas` 指定）

---

## 常见部署模式

### 模式 A：本地 Coding Agent（Claude Code / Codex / Cursor 等）
适合习惯直接在终端或 IDE 里与 Agent 对话的用户。
- 打开仓库目录，直接运行 `taste-atlas-onboard` 完成初始化。
- 需要每日自动提醒时，可用 Agent 自带的循环/定时能力（例如 Claude Code `/loop`），或用系统 `crontab` / `launchd` 定时调用 `atlas_cli.py pick` 输出到终端/通知/日志文件。

### 模式 B：个人聊天机器人 / IM 话题群（Slack / Telegram / Discord / 飞书 / 微信等）
适合希望在手机上碎片时间接收每日推送、并按主题分线程讨论的用户。
- **最佳实践**：使用支持「话题 / Thread」的群或频道，每次定时任务为新条目单独开一个话题（例如 `【政治 · 02】三权分立`），这样哪天有空都可以点回旧话题继续聊，互不串台。
- **定时任务只需做一件事**：在指定时间唤醒你的 Agent，执行 `skills/taste-atlas-daily/SKILL.md` 的指令并将结果发送到你的聊天频道。
- **日常回复**：你在对应话题下直接回复感悟或提问，Agent 执行 `skills/taste-atlas-checkin/SKILL.md` 陪你聊并在你确认后点亮成就。

### 模式 C：邮件 / RSS / Obsidian 每日手账
- 用系统 cron 或 GitHub Actions（私有 fork）每日调用 `atlas_cli.py pick` + 任意 LLM API 生成当日精读，发到个人邮箱，或写入 Obsidian Daily Note。
- 把 `TASTE_ATLAS_WORKSPACE` 直接指向你的 Obsidian Vault 里的某个子文件夹，`notes/` 里的 Markdown 笔记会自动成为你知识库的一部分。

---

## 示例：通用系统 Crontab 触发脚本思路

如果你用 headless CLI Agent（如 `claude -p`、`codex exec` 或任意自定义脚本），可以这样写一条每天早上 09:00 触发的任务：

```cron
0 9 * * * TASTE_ATLAS_WORKSPACE=$HOME/my-taste-atlas /path/to/your-agent-runner --cwd $HOME/repos/taste-atlas --prompt "按 skills/taste-atlas-daily/SKILL.md 抽取今日 Taste Atlas 条目并发送给用户"
```

每周日 20:00 触发周度复盘：

```cron
0 20 * * 0 TASTE_ATLAS_WORKSPACE=$HOME/my-taste-atlas /path/to/your-agent-runner --cwd $HOME/repos/taste-atlas --prompt "按 skills/taste-atlas-review/SKILL.md 生成本周 Taste Atlas 成就复盘并询问是否调整下周计划"
```
