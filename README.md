# Taste Atlas · 人类之美品味图谱

[English](README.en.md) | 简体中文

> 一份开源、与平台解耦、为 AI Agent 原生设计的 **长周期审美与认知订阅图谱**。  
> 收录横跨 **7 大板块、21 个领域、105 个经典母题** 的人类巅峰之美，帮你通过日常微订阅、对话探索与成就点亮，长周期滋养品味与视野。

---

## 为什么做 Taste Atlas？

人类在数学、物理、建筑、绘画、音乐、文学、电影、设计、工艺、工程、生命、哲学、政治、历史、语言与心理学里，留下了无数令人震撼的美。但它们往往散落在厚重典籍和碎片信息里——我们「收藏过无数书单」，却很少真正走进它们。

**Taste Atlas** 换了一种方式：
- **先有地图，再慢慢走**：把跨领域的经典浓缩成结构化图谱（领域 → 母题 → 人物 → 概念 → 可立刻体验的经典入口 → 跨界连线）。
- **把认知变成可点亮的成就**：不靠重型 App，仅靠纯文本状态记录（`未解锁 → 已推送 → 讨论中 → 已点亮`），像集邮一样看着自己的认知版图从 `0 / 105` 一点点亮起来。
- **主线与惊喜并存**：你可以指定 1～3 个当前主攻领域（例如 70% 权重），再留出 30% 给随机跨界或「关联边游走」（比如刚聊完巴赫复调，下一期顺着对称性连线走进群论或罗马万神殿）。
- **完全解耦，交给你自己的 Agent 即可运行**：本仓库只包含图谱本体、数据协议、零依赖工具脚本与标准 Agent Skills，不绑定任何聊天软件、框架或云服务。无论你用 Claude Code、Codex、OpenClaw、Cursor，还是自己接在 Slack / Telegram / 飞书 / 邮件上的机器人，直接把仓库交给它就能跑起来。

---

## 快速开始（扔给你的 Agent 一句话即可）

把本仓库克隆到本地（或直接把 GitHub 仓库地址发给你的 Agent），然后对它说：

```text
请阅读这个 taste-atlas 仓库的 AGENTS.md 和 skills/ 目录，
按 taste-atlas-onboard 流程帮我初始化我的个人 Taste Atlas 学习订阅：
帮我定学习计划、初始化进度记录，并结合我当前的使用环境配置好定期推送。
```

如果你想在终端里先手动体验，本仓库自带零依赖 Python 3 CLI（无需 `pip install`）：

```bash
# 1. 校验图谱数据与跨界连线完整性
python3 scripts/atlas_cli.py validate

# 2. 初始化你的个人工作区（生成在被 .gitignore 忽略的 workspace/）
python3 scripts/atlas_cli.py init

# 3. 设定当前主攻领域与随机泛化比例（例如主攻政治与建筑，30% 随机跨界）
python3 scripts/atlas_cli.py plan --focus politics-law,architecture --serendipity 0.3

# 4. 抽取下一期条目（支持 auto / focus / serendipity / bridge 模式）
python3 scripts/atlas_cli.py pick

# 5. 查看某一条目的完整资料与跨界连线
python3 scripts/atlas_cli.py show pol-02

# 6. 记录状态与点亮成就
python3 scripts/atlas_cli.py status pol-02 --set sent
python3 scripts/atlas_cli.py status pol-02 --set unlocked --note "以野心对抗野心，把人性算进系统设计"

# 7. 查看总完成度、各领域进度条与已解锁徽章
python3 scripts/atlas_cli.py stats
```

---

## 图谱全景（7 大板块 · 21 个领域 · 105 个经典母题）

| 板块 | 包含领域 |
| :--- | :--- |
| **一、数理与信息** | `01` 数学 · `02` 物理学 · `03` 计算与信息 |
| **二、感官与空间** | `04` 绘画与摄影 · `05` 建筑与园林 · `06` 音乐 |
| **三、叙事与共情** | `07` 文学与诗歌 · `08` 电影与动画 |
| **四、设计与工艺** | `09` 工业与产品设计 · `10` 平面字体与书写 · `11` 传统器物与精密工艺 |
| **五、工程与系统** | `12` 大工程与太空探索 · `13` 软件与系统之美 |
| **六、生命与心智** | `14` 生命科学 · `15` 哲学与心智 · `21` 心理学 |
| **七、文明与秩序** | `16` 制度经济与博弈 · `17` 游戏与生活艺术 · `18` 政治与法理 · `19` 历史学 · `20` 语言学 |

完整索引见 [`atlas/index.json`](atlas/index.json)，每个领域独立成文件存放在 [`atlas/`](atlas/) 目录下，方便阅读和提交 PR。

---

## 仓库结构

```text
taste-atlas/
├── LICENSE                       # MIT 协议
├── README.md                     # 中文文档
├── README.en.md                  # 英文文档
├── AGENTS.md                     # 平台无关的 Agent 协作协议与入口
├── CLAUDE.md                     # Claude Code / 兼容 Agent 的快捷指引
├── atlas/                        # 图谱本体（index.json + 21 个领域 JSON，共 105 项）
├── skills/                       # 4 个标准 Agent Skills（遵循 SKILL.md 规范）
│   ├── taste-atlas-onboard/      # 冷启动：定计划、建工作区、适配触发方式
│   ├── taste-atlas-daily/        # 单期抽题与 5 分钟精读生成
│   ├── taste-atlas-checkin/      # 讨论沉淀、点亮成就、生成个人手账
│   └── taste-atlas-review/       # 周期复盘、进度可视化、调整订阅计划
├── scripts/
│   └── atlas_cli.py              # 纯 Python 3 标准库 CLI（校验、抽题、状态、统计、搜索）
├── templates/                    # 用户个人状态模板（plan / progress / note）
└── docs/
    ├── methodology.md            # 长周期审美与认知订阅学习法
    ├── deployment-patterns.md    # 通用部署模式（CLI / cron / 各类 Agent 与 IM）
    └── contributing.md           # 如何贡献新领域、新条目与跨界连线
```

---

## 上游内容与个人数据解耦

用户的个人计划、成就进度与学习手账默认保存在 `workspace/` 目录（已在 `.gitignore` 忽略），或者你也可以通过环境变量 `TASTE_ATLAS_WORKSPACE=/your/private/path` 指定到仓库外部的任意私有目录。

这样做的好处：
- 随时 `git pull` 获取社区新增的图谱条目，不会与个人进度产生合并冲突。
- 你可以把个人笔记和进度单独放进自己的私有仓库或 Obsidian 库里长期保存。

---

## 参与贡献 & 开源协议

欢迎补充新的经典母题、跨界连线、优质体验入口或多语言翻译！提交前请先阅读 [`docs/contributing.md`](docs/contributing.md) 并运行 `python3 scripts/atlas_cli.py validate`。

本项目采用 [MIT License](LICENSE) 开源。
