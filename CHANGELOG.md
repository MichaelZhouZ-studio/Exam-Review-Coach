# Changelog

本文件记录 `exam-review-coach` 的版本变化。版本号同步于 `SKILL.md` 的 `metadata.version`。
许可为 **MITNC-1.1（MIT + No Capture License，[the-shop/mitnc](https://github.com/the-shop/mitnc)）**，详见 `LICENSE`。

## [1.3.1] - 2026-12-30

### Fixed / 修复

- **更正许可误读**：v1.3.0 将 `MITNC` 误读为 Non-Commercial 并自拟非商业条款；现改为直接采用 [the-shop/mitnc v1.1](https://github.com/the-shop/mitnc/blob/v1.1/LICENSE) 的 **MIT + No Capture License (MITNC-1.1)** 正文（仅把版权行替换为 `Copyright (c) 2026 exam-review-coach contributors`）。`NC` 指 No Capture 而非 NonCommercial：商业使用、fork 与转售对非 Excluded Party 完全自由，§2 仅排除触发不对称研究限制 / VIP 门控行为的受控集团并保留 TDM 权利；同步修正 `README.md`、`NOTICE`、`SKILL.md` 元数据与 GitHub Description/Topics 口径。

## [1.3.0] - 2026-12-30

> 注：本版本初版中的许可表述已于 1.3.1 更正，详见上节。

### Added / 新增

- **公开仓库配套**：新增 `CHANGELOG.md`、补全 `.gitignore`、更新 `README.md` 与 `NOTICE` 的公开说明；许可文本见 1.3.1 更正。
- **目录数量交叉校验 `toc_counts_sync`**：解析目录中每章「速记卡 N 张 / 自测 M 题」，与正文实际知识卡数、声明数、题数比对，不一致即 FAIL。
- **使用说明占比断言 `guide_ratio_check`**：使用说明 / 动作导引 ≤ 2 页或 ≤ 总页数 10%，目录 + 章节正文 + 速记总表 + 模拟卷 ≥ 80%。
- **知识结构总览**：前置概念树 / 导图骨架，可选结构填空自测；连续两次不过退回要点级自测，不加码。
- **推断依据与核实四态分离**：PART 03 / PART 05 推断题必带「推断依据：基于资料结构的推断」，禁止「预测题 / 必考题」；`multi-source` / `single-source` / `disputed` / `unverified` 与推断依据分开，`unverified` 保留原文并标「原文如此，未外部核实」，不进得分点。
- **按需词表模块**：触发词「背单词 / 词汇 / 单词表」或词汇表结构；单词级 Leitner 盒 + 默写自测；`state.json` 可选 `item_type: "word"`，平时不加载，不引入 Anki。
- **纸电同源**：电子端答案默认收起或同页可核对，`@media print` 与 Typst `SHOW-ANSWERS` 打印强制展开；纸质折页 / 卡纸遮盖，不依赖点击。

### Changed / 变更

- **知识卡为唯一可背载体**：删除强制独立【教练批注】段，取消「知识本体 + 教练批注 + 章末速记表」三重重复；优先级徽章、卡内红色易错框、章内唯一口诀、模块顶部先修链 / 关联行、加粗标星全部内嵌在知识卡与题目中。
- **黄金视觉组件落地 Typst**：`knowledge-card` / `summary-cards` / `chapter-bar` / `answer-inline` / `choice-grid` / `concept-tree`；浅米表头 + 细边框、真分支树、页眉红条与胶囊信息、自测记录栏、2 列选项网格；禁用 `|—` 字符树、裸黑表头、字面 `*...*` 与机器标签外露（`S1`、`GAP-2`、`PART 02·01`、`multi-source`、`unverified` 不作正文大标题）。
- **答案格式统一**：判断 / 选择优先题下内联 `答案 X（正解）｜解析`，选项完整；简答 / 应用给采分点 + 解析，集中答案区紧凑列题号 + 答案要点 + 解析，不抄题干、禁 `答。`。
- **Typst 字族与行距修正**：方正字族语义字位、正文行距段距 ≥ 0.75em，禁用中文假粗；西文按行保留真粗，消除未知字体告警；示例 `.typ/.pdf/HTML` 与模板同源。
- **自检脚本升至 24 项**：`coach_annotations` 改为内嵌检查，新增 `anti_literal_markup`、`anti_ascii_tree`、`anti_bare_black_table_header`、`anti_triple_duplication`、`anti_machine_labels`、`answer_format_grammar`、`typst_visual_grammar`，保留五 PART、目录同步、导引占比、核实四态与推断依据校验。
- **公开前隐私审计**：清理测试夹具中的个人姓名正则片段与具体课程名注释；示例保持虚构；提交信息不含学校 / 地区 / 教师姓名 / 个人路径。

### Fixed / 修复

- 单轮静态冲刺不再退化为纯时间表 / 动作排程表：强制封面图例、目录、前置 1–2 页柔性导引与完整章节知识本体。
- 角色边界澄清：静态知识库模式为「知识呈现教练」，直接给完整知识本体与答案；「先提取后解释 / 不得先给完整解释」仅适用于多轮对话式教练模式分块自测前的剧透控制。
- 单轮静态只交付单一主格式，禁止 HTML + Typst + PDF 三件套；不足 30 分钟仅调整同一包内速扫优先级。
- 强制清洁启动：检测旧 `state.json`、`working-layer.md`、旧 HTML / Typst / PDF，新建目录或移入 `archive/`，禁止引用旧坏产物做增量修补。

## [1.2.0] - 2026-12-29

- 产品定位升级为「教练引导式的静态知识库」，写入角色边界、单一主交付、§0 清洁检查与五 PART 静态讲义骨架。
- 自检脚本由 7 项扩至 11 项，补封面图例、目录、速记总表、模拟卷、柔性导引与「非纯时间表」校验。
- 后续增量扩展至 17 项（目录同步、导引占比、结构总览、推断依据、打印展开、核实四态）与 18 项（Typst 视觉与纸质排版硬约束）。

## [1.1.0] - 2026-12-29

- 初版静态知识库模式规则：静态模式例外、单一主格式、三层模块模板（知识本体 → 教练批注 → 自测含解析）、禁止事项与交付自检。
- 新增 `assets/static-knowledge-pack.md`、`scripts/check_delivery.py`、`tests/test_static_rules.py`。

## [1.0.0] - 2026-12-29

- 初始版本：按轮次切分的复习教练流程、四档资料丰度、方法库、核实四级状态、Markdown 工作层、HTML 交互层、Typst 打印层、调度器与虚构示例。
