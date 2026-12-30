# exam-review-coach

[![License: MITNC-1.1](https://img.shields.io/badge/License-MITNC--1.1-red.svg)](https://github.com/the-shop/mitnc/blob/v1.1/LICENSE)
![Python 3](https://img.shields.io/badge/Python-3.10%2B-blue.svg)
![Typst 0.13+](https://img.shields.io/badge/Typst-0.13%2B-6B4FBB.svg)
![Agent Skill](https://img.shields.io/badge/Agent-Skill-2E8B57.svg)

**通用期末复习教练 Agent Skill**：按「有没有时间跑超过一轮反馈循环」切分材料形态——
单轮静态冲刺交付**教练引导式的静态知识库**（完整可背知识本体 + 内嵌式教练引导 + 带答案解析的可选自测）；
多轮对话式教练模式下，AI 只做出题、批改、调度、核实，不替用户解释。

> **许可：MITNC-1.1（MIT + No Capture，[the-shop/mitnc](https://github.com/the-shop/mitnc)）** ·
> `NC` 指 **No Capture，不是 NonCommercial**：对非 Excluded Party，商业使用、fork 与转售完全自由；
> 仅保留对触发 §2(a)「不对称研究限制 / VIP 门控」行为的 AI 实验室及其受控集团的排除，并保留文本与数据挖掘权利（TDM）。
> SPDX 标识 `LicenseRef-MITNC-1.1`；属 Source-Available、**非 OSI 开源**，GitHub 显示为 `Other`，一切以仓库内 [`LICENSE`](LICENSE) 文本为准。

## 核心特性

- **轮次是主变量，不按天数切分**：能否跑超过一轮反馈循环决定模式；≤3 天 / 4–7 天 / >7 天、不足 30 分钟只作为块数、间隔与速扫优先级的约束变量，不另起一套材料。
- **四档资料丰度适配**：有真题 / 只有划重点 / 只有课件 / 什么都没有，各有来源标记、设问口径与核实策略；无真题时只写「可能设问方式（基于资料结构的推断）」，不写「预测题 / 必考题」。
- **方法库**：检索练习、间隔调度、交错练习、合意困难、费曼 teach-back、自我解释、精细提问、SQ3R、康奈尔笔记、双重编码、刻意练习；在对话式教练模式下落成「环节 / 动作 / 判定」，在静态模式下转化为嵌入式徽章、口诀、易错陷阱与可选自测。
- **主动核实四级状态**：`multi-source` / `single-source` / `disputed` / `unverified`；`unverified` 保留原文并标「原文如此，未外部核实」，不进入得分点；推断依据标签与核实状态分开。
- **输出分层**：HTML 交互层（仅多轮且有回传时）、Typst 固化层（最后一轮静态打印）、Markdown 工作层；**单轮单主格式**——单轮静态冲刺收敛为**单一主交付**（优先 Typst → PDF 或打印友好 HTML），不冗余产出三件套。
- **静态冲刺强制五 PART 骨架 + 黄金视觉组件 + 内嵌式教练引导**：封面与图例体例页 → 目录页（PART 01–05，含每章速记卡数 / 自测题数 / 页码）→ 1–2 页柔性使用说明与知识结构总览 → PART 02 章节知识卡 → PART 03 主观题冲刺 → PART 04 速记总表 → PART 05 全真模拟卷与逐题解析；知识卡是唯一可背载体，徽章 / 易错框 / 章内唯一口诀 / 顶部关联行全部内嵌，禁止独立【教练批注】段与三重重复，禁止机器标签、字面 `*...*`、字符树与裸黑表头。
- **纸电同源**：同一份自测源电子端同页可核对或答案默认收起，打印强制展开落到题下；纸食用折页 / 卡纸遮盖，不依赖点击；判断 / 选择优先题下内联 `答案 X（正解）｜解析`，简答 / 应用用紧凑集中答案区（不抄题干、无 `答。`）。
- **强制清洁启动**：输出目录存在旧 `state.json`、`working-layer.md`、旧 HTML / Typst / PDF 时，新建干净目录或整体移入 `archive/`；严禁引用旧坏产物增量修补，一律从原始资料重新提取知识本体。

## 工作流概览

1. **启动诊断**：一次合并询问缺失信息（考试时间、每天时长、资料路径与丰度、作业/例题、能否多轮、输出偏好），并做 §0 清洁检查。
2. **轮次 / 格式决策**：单轮无回传 → 单轮静态知识库包（单一主交付）；两轮以上且能回传 → 对话式教练模式（HTML 交互 + `state.json` + Markdown 工作层）。
3. **资料丰度信号**：按真题 / 划重点 / 课件 / 无真题四档定来源标记与设问口径，先做核实台账。
4. **分块循环「讲—测—判—决定」**：骨架 / 锚定案例 / 灵魂三问 / 闭卷自测 / 判定 / 不过分支；连续两次不过退回要点级自测，不加码。
5. **交错与终局**：交错探测、限时模拟、最终回补清单；结果固化后按 `assets/typst-handbook.md` 生成 Typst 只读打印层并逐页页检。

## 安装与调用

把整个目录放到 Agent 的 skills 路径下（例如 `.agents/skills/exam-review-coach/SKILL.md`，或对应平台的 skills 目录），保持 `SKILL.md` 与 `assets/`、`scripts/`、`references/` 同级。

**手动触发词**：期末复习、备考、考前冲刺、考前 2 小时、不足 30 分钟、复习安排、没有真题怎么复习、划重点怎么背、帮我自测、生成复习讲义、只要一份能直接背的讲义。

**启动指令示例**：

```text
期末复习，资料在 <资料路径>，还有 5 天，每天 1 小时，能回传两轮，输出偏好 HTML，帮我安排并自测。
```

```text
考前 2 小时冲刺，资料在 <资料路径>，只要一份能直接背的讲义（单轮静态，单一主交付）。
```

```text
离考试不足 30 分钟，按这份讲义帮我速扫重点（同一静态包内调速扫优先级，不另起动作讲义）。
```

```text
只有课件和作业题，没有真题，帮我做一份能自测的复习讲义。／背单词，这是词表。
```

## 目录结构

```text
exam-review-coach/
├─ SKILL.md                          # 主 skill：诊断、模式决策、方法库、核实、状态、自检
├─ PRD-exam-review-coach.md          # 产品需求、验收口径与参考项目落点
├─ README.md                         # 本文件
├─ LICENSE                           # MITNC-1.1（MIT + No Capture，LicenseRef-MITNC-1.1）
├─ NOTICE                            # 参考项目、学术文献与字体说明
├─ CHANGELOG.md                      # 版本与修复记录
├─ .gitignore
├─ references/                       # 检索与间隔、交错、费曼与自我解释、核实细则
├─ assets/
│  ├─ static-knowledge-pack.md       # 单轮静态冲刺单一主交付模板（五 PART + 知识卡内嵌）
│  ├─ working-layer-template.md      # Markdown 工作层模板（多轮模式）
│  ├─ state.schema.json / state.example.json
│  ├─ html-template.md               # HTML 交互层与打印样式契约
│  ├─ typst-handbook.typ             # Typst 只读打印层模板（黄金视觉组件）
│  └─ typst-handbook.md              # Typst 结构、两遍构建、页检契约
├─ scripts/
│  ├─ check_delivery.py              # 24 项静态交付自检
│  ├─ schedule.py                    # state.json 调度器
│  ├─ build_pdf.py                   # Typst 两遍编译 + 页检
│  └─ embed_print.py                 # 把定版 PDF 与 .typ 内嵌进单文件 HTML
├─ tests/
│  ├─ test_schedule.py
│  ├─ test_demo_assets.py
│  └─ test_static_rules.py
└─ examples/demo/                    # 虚构课程示例（通用/合成数据）
```

## 自检与测试命令

```bash
python -m unittest discover -s tests -q
python scripts/check_delivery.py <交付文件或目录> --mode static
```

- `tests/test_schedule.py`：空状态、分桶排序、核实闸门、单词 Leitner 盒、非法字段与 CLI 退出码。
- `tests/test_demo_assets.py`：示例文件、状态与 schema、HTML 单文件 / 无外链 / 答案默认隐藏 / 打印强制展开、Typst 同源打印链路、无隐私信息。
- `tests/test_static_rules.py`：规则与模板对齐、`check_delivery.py` 正反例（内嵌徽章、反模式拦截、五 PART 目录、目录数量同步、导引占比、核实四态、推断依据、答案格式等）。
- `check_delivery.py` 需要传入待检查的交付路径；合规小样例应 24/24 `OK`，任一反模式命中即 `[FAIL]` 并给出退出码 1。

Typst 示例编译（需 Typst 0.13+）：

```bash
python scripts/build_pdf.py examples/demo/handbook.typ examples/demo/handbook.pdf
python scripts/embed_print.py examples/demo/round-1.html --typ examples/demo/handbook.typ --pdf examples/demo/handbook.pdf
```

## 参考项目与致谢

以下公开项目在学习流程、版式结构与交互思路上给了启发；**取其思路，不复制代码或受版权保护的素材**：

- [course-review-pack](https://github.com/hanktwe21/course-review-pack)（exam-review-pack 同类复习包）、[coursebook](https://github.com/yunmyuki/coursebook)、[KatharinaMoel/examkit](https://github.com/KatharinaMoel/examkit)：来源信任层级、打印强制展开、本地优先学习空间；
- Zheye、[exam-revision-guide-kit](https://github.com/soham901/exam-revision-guide-kit)：折页 / 盖答案的纸质动作、易错陷阱框与 30 秒速查页；
- [NovaForge](https://github.com/caosbad/NovaForge)、concept-arbor：练习留白 / 答案后置、前置概念树与知识结构总览；
- typst-writing-zh_CN：Typst 中文版式复用与编译后逐页页检流程（写作技能中的 `zh-exam-handbook.typ` 版式骨架）；
- [study-assistant-skills](https://github.com/2362094903-ops/study-assistant-skills)、[Tissue-for-charlie/exam-kit](https://github.com/Tissue-for-charlie/exam-kit)：跨会话进度文件、teach-back 追问与离线自测设计。

> 未附链接的项目以名称与思路说明为准，不猜测仓库地址。学术文献的 DOI 与书目信息见 `NOTICE`，著作权归原作者与出版方所有。

## 使用边界与隐私声明

- 不押题；不把 AI 补充混入材料内得分点；不把 `unverified` / `disputed` 作为得分点；不承诺提分，也不替代课程教师给出的评分标准。
- 不强制额外软件（不引入 Anki）；状态由 HTML `localStorage` + 导出 / 导入 JSON 文件 + agent 维护的 `state.json` 配合，不要求用户复制大段 JSON 字符串。
- 公开仓库只含通用 / 合成示例（`examples/demo/` 为虚构课程数据），不含真实课程课件、课堂实录、扫描 PPT、考题原文、个人笔记、学校 / 地区 / 教师姓名或个人路径等可识别信息。
- `localStorage` 在无痕模式或受限 `file://` 环境下可能不可用；HTML 会给出警告并提示导出 JSON 备份。

## 许可证与贡献

本项目采用 [MITNC-1.1（MIT + No Capture License）](LICENSE)，正文来自 [the-shop/mitnc v1.1](https://github.com/the-shop/mitnc/blob/v1.1/LICENSE)，仅替换版权行为 `Copyright (c) 2026 exam-review-coach contributors`：
MIT 风格的复制、修改、合并、发布、分发、再许可与销售权利对所有**非 Excluded Party** 完全开放（含商业用途），须保留版权、SPDX 标识与许可全文；文本与数据挖掘权利依 §2 保留，排除触发「不对称研究限制 / 不对称 VIP 门控」的受控集团，并设安全港、善意与 30 天纠偏退出机制。本许可为 Source-Available、非 OSI 开源，GitHub 显示为 `Other`；以仓库内 `LICENSE` 为准。

欢迎通过 issue / PR 报告问题与改进规则、模板、自检；提交前请确认不包含真实课程版权材料或可识别个人信息，且所有测试通过。
