# Taste Atlas · 人类之美品味图谱

[English](README.en.md) | 简体中文 | **[在线浏览交互星图 →](https://richard5087.github.io/taste-atlas/)**

> 一份横跨 **7 大板块、21 个领域、81 个精选母题** 的人类之美图谱。  
> 在生成与执行日益廉价的时代，通过**并排对照、跨界呼应与长期亲身体验**，慢慢建立自己的判断力与审美坐标。

---

## 为什么 Taste（品味）越来越重要？

当 AI 可以在几秒钟内生成代码、图像、文案与方案，「把东西做出来」的门槛正在迅速归零。真正决定作品高度的，重新回到了一个古老而核心的能力——**Taste（品味）**。

本质上，品味是**分辨「好」与「平庸」的直觉与判断力**：
- 面对十个都能跑通的方案，一眼认出最精准、最经得起时间检验的答案；
- 面对一件器物、一段音乐、一个空间或一套规则，分辨出真正的克制与偷懒的简陋、高级的繁复与杂乱的堆砌；
- 在没有标准答案的创造里，心里握有一把足够高、也足够宽广的尺子。

史蒂夫·乔布斯曾说，培养品味最好的方式，是**把自己暴露在人类曾经创造过的最优秀的事物面前**（*exposing yourself to the best things that humans have done*），再把那些体验带进自己的工作与生活。

更进一步，**品味长在「并排对照」和「亲身体验」之中**。同一首《哥德堡变奏曲》，连着对比听古尔德 23 岁与 49 岁的两版录音；同一片华夏土壤，并排看北宋水墨的留白与盛唐敦煌的满壁浓彩；同样的空间光影，对照墨西哥巴拉干的炽烈粉墙与瑞士卒姆托的冷峻石泉——有了对照，眼睛和耳朵才会真正长出分辨率。

---

## 选题与策展原则

1. **按领域厚度自然取舍**  
   依据各领域的历史纵深与代表性分配篇幅（每领域 2～6 条不等），每个母题的体验入口与连线数量也随内容分量自然落定。
2. **兼顾审美两极与多元文明**  
   在克制与繁复、静默与狂喜、理性与直觉之间保持宽阔视野：同时呈现宋画、宋瓷、包豪斯与小津安二郎，以及伊斯兰 Girih 准晶体几何与阿尔罕布拉宫、印度拉格时间循环与零的发明、西非复节奏与贝宁青铜、巴洛克卡拉瓦乔与贝尼尼、敦煌盛唐壁画、墨西哥巴拉干色彩建筑与拉美魔幻现实。
3. **每条跨界连线皆有具体理由**  
   所有跨领域连接都附带具体的 `bridge` 说明——写清阿尔罕布拉宫瓷砖与二维对称群、巴赫卡农与群论变换、雅卡尔提花机与通用计算之间究竟如何呼应，让不同学科底层的共鸣清晰可见。
4. **以对照练习磨砺分辨力**  
   每个母题配备具体的并排比较样本（`contrast`）与低摩擦原典入口，引导你在看、听、读与亲手比较中形成自己的判断。
5. **多元归因与开放视角**  
   在哲学、历史与政治法理领域，明确归因于不同思想家与历史传统，完整呈现各自洞察与现实张力，留出独立思考的空间。

---

## 图谱全景（7 大板块 · 21 个领域 · 81 个母题）

| 板块 | 包含领域（括号内为条目数） |
| :--- | :--- |
| **一、数理与信息** | `01` 数学 (6) · `02` 物理学 (5) · `03` 计算与信息 (3) |
| **二、感官与空间** | `04` 绘画雕塑与摄影 (6) · `05` 建筑与园林 (6) · `06` 音乐 (6) |
| **三、叙事与共情** | `07` 文学与诗歌 (5) · `08` 电影与动画 (4) |
| **四、设计与工艺** | `09` 工业与产品设计 (3) · `10` 字体书法与可视化 (3) · `11` 传统器物与精密工艺 (3) |
| **五、工程与系统** | `12` 大工程与太空探索 (4) · `13` 软件与系统 (3) |
| **六、生命与心智** | `14` 生命科学 (3) · `15` 哲学与思想 (3) · `16` 心理学 (3) |
| **七、文明与秩序** | `17` 政治与法理 (4) · `18` 制度经济与博弈 (3) · `19` 历史学 (3) · `20` 语言学 (3) · `21` 棋道与风土 (2) |

完整索引见 [`atlas/index.json`](atlas/index.json)，21 个领域各自独立成文件存放在 [`atlas/`](atlas/) 目录下。

---

## 如何使用

直接打开 **[在线交互星图](https://richard5087.github.io/taste-atlas/)**（或克隆后在本地双击 `index.html`），即可在浏览器里以星图与索引表两种方式漫游全部 21 个领域、81 个母题与跨界连线。点击任意节点即可查看核心剖析、对照练习与每条连线的呼应理由，支持深浅色切换，也可拖入本地 `progress.json` 标记已亲验的条目。

### 交给你的 AI Agent 做长周期修习订阅

把仓库克隆到本地（或把仓库链接发给你的 Agent），对它说：

```text
请阅读这个 taste-atlas 仓库的 AGENTS.md 和 skills/ 目录，
按 taste-atlas-onboard 流程帮我制定个人修习计划（选定主攻领域、跨界比例与节奏），
并结合我当前的使用环境启动定期推送、对照讨论与个人评判笔记记录。
```

### 命令行工具（Python 3 标准库）

仓库自带轻量脚本 `scripts/atlas_cli.py` 与星图构建脚本 `scripts/build_graph.py`，无需安装第三方依赖：

```bash
# 校验全部 JSON、对照练习与跨界连线理由
python3 scripts/atlas_cli.py validate

# 初始化个人私有工作区（默认在 .gitignore 忽略的 workspace/，或通过 TASTE_ATLAS_WORKSPACE 指定外部路径）
python3 scripts/atlas_cli.py init

# 设定主攻领域、跨界连线比例与随机跨界比例
python3 scripts/atlas_cli.py plan --focus politics-law,architecture --bridge 0.2 --serendipity 0.3

# 抽取下一期条目（支持 auto / focus / bridge / serendipity）
python3 scripts/atlas_cli.py pick

# 查看某条目的完整剖析、对照练习与跨界连线理由
python3 scripts/atlas_cli.py show arch-02

# 记录修习状态（unseen -> glimpsed -> experienced -> internalized）并写入个人笔记
python3 scripts/atlas_cli.py status arch-02 --set experienced --note "对比普通方格砖，Girih 的五块母砖在无重复里维持严密十重对称"

# 查看各领域修习进度
python3 scripts/atlas_cli.py stats

# 更新 atlas/*.json 后重新生成单文件 index.html
python3 scripts/build_graph.py
```

> 更多修习方法与不同环境下的接入方式见 [`docs/methodology.md`](docs/methodology.md) 与 [`docs/deployment-patterns.md`](docs/deployment-patterns.md)。

---

## 仓库结构

```text
taste-atlas/
├── index.html      # 单文件交互星图与索引（宣纸浅色默认，支持深空暗色切换）
├── atlas/          # 图谱本体（index.json + 21 个领域 JSON，共 81 个母题）
├── skills/         # 4 个可复用 Agent 工作流（onboard / daily / checkin / review）
├── scripts/        # CLI 工具（atlas_cli.py）与星图构建脚本（build_graph.py）
├── templates/      # 个人学习计划、修习状态与笔记模板
├── docs/           # 修习方法论、通用部署模式与贡献指南
├── AGENTS.md       # Agent 协作说明
└── LICENSE         # MIT 协议
```

---

## 参与贡献 & 协议

欢迎补充跨越时间的经典作品、敏锐的 A/B 对照练习或有理有据的跨界连线，也欢迎对现有条目提出增删改进。提交前请阅读 [`docs/contributing.md`](docs/contributing.md) 并运行 `python3 scripts/atlas_cli.py validate` 与 `python3 scripts/build_graph.py`。

本项目采用 [MIT License](LICENSE) 开源。
