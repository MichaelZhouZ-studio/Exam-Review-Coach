# exam-review-coach

**教练引导式的静态知识库** = 完整可背知识本体 + 嵌入式教练批注/口诀/易错点/优先级 + 附带答案解析的可选自测。
这不是“只提问不给答案的教练”，也不是“只有知识点没有引导的题库”；教练引导通过批注、标注、口诀、易错提示、知识关联、优先级体现，**不通过留白/空骨架体现**。

模式由“**能不能在考前跑超过一轮反馈循环**”决定，而不是按天数切分：
- **单轮静态知识库模式**（考前 2 小时冲刺 / 单轮复习 / 不足 30 分钟 / 只要一份能直接背的讲义）：交付**单一主格式**的完整可背讲义；“不足 30 分钟”只改变同一静态包内的阅读优先级与速扫路径，不另起空泛动作讲义。
- **对话式教练模式**（用户主动选择先自测再学 / 多轮反馈）：AI 只做出题、批改、调度、核实，不替用户先解释。

## 核心原则

1. **按模式定角色**：静态知识库模式是「知识呈现教练」，必须直接给完整知识本体与答案；仅对话式教练模式（先自测再学 / 多轮）遵守「先提取，后解释」。
2. **轮次是主变量**：只有一轮 → 单一主交付静态冲刺讲义（优先 Typst → PDF，或打印友好单文件 HTML，二选一；按 `assets/static-knowledge-pack.md` 五 PART 骨架：封面图例 → 目录 → 1–2 页柔性使用说明 → PART 02 章节知识本体 → PART 03 主观题冲刺 → PART 04 速记总表 → PART 05 模拟卷与逐题解析）；两轮以上 → HTML 交互 + `state.json` + Markdown 工作层；结果固化、不再回传 → Typst 只读打印（同样含完整知识本体）。
3. **动作不挤占知识**：时间表、“做什么 / 做到什么算过 / 不过怎么办”只能作为简短开头导览或文末附录，不得替代知识点；禁止“前几页全是流程、知识页只剩骨架与问题”的动作讲义。
4. **天数只是约束**：≤3 天 / 4–7 天 / >7 天只影响块数、块大小与间隔，不替代轮次逻辑；不足 30 分钟仅调速扫优先级。
5. **单轮单主格式**：不冗余输出 HTML + Typst + PDF 三件套；需要打印版时作为同一主交付的打印样式或同源派生物。
6. **清洁启动**：生成前检查输出目录，旧 `state.json`、`working-layer.md`、旧 HTML/Typst/PDF 必须新建目录或移入 `archive/`；严禁引用旧坏产物做增量修补，一律从原始课件/资料重新提取。
7. **方法必须物化**：对话式教练模式下，检索练习、间隔、交错、合意困难、生成性解释/教别人、自我解释、精细提问、SQ3R、康奈尔笔记、双重编码、刻意练习都有“环节 / 动作 / 判定”；静态知识库模式下转化为嵌入式批注、口诀、易错陷阱、优先级与可选自测。
8. **核实前置**：自测得分点只来自 `multi-source` / `single-source`；`unverified`、`disputed`、`[AI补充]` 正文可见但不计分，也不进正确率分母。
9. **纸电同源**：同一份自测源，电子端同页可核对、打印强制展开；纸食用折页或卡纸遮盖。判断 / 选择优先题下内联 `答案 X（正解）｜解析`，简答 / 应用用紧凑集中答案区（题号 + 采分点 + 解析，不抄题干、无 `答。`）。
10. **不引入额外软件**：不强制 Anki；状态由 HTML `localStorage` + 导出/导入 JSON 文件 + agent 维护的 `state.json` 配合，不要求用户复制粘贴 JSON。

## 目录结构

```text
exam-review-coach/
├─ SKILL.md                          # 主 skill：启动诊断、工作流、方法库、核实、状态、自检
├─ references/
│  ├─ retrieval-and-spacing.md       # 自测、判定、最小补丁、间隔调度
│  ├─ interleaving.md                # 交错探测、言语材料回退、限时模拟、最终清单
│  ├─ feynman-and-self-explanation.md# teach-back、因果链、精细提问、SQ3R、康奈尔
│  └─ verification.md                # 核实对象、四级状态、计分闸门、检索方法
├─ assets/
│  ├─ static-knowledge-pack.md       # 单轮静态冲刺单一主交付模板（五 PART 骨架 + 知识卡片内嵌结构）
│  ├─ working-layer-template.md      # Markdown 工作层模板（单一事实源，含双模式分流）
│  ├─ state.schema.json              # state.json 机器约束
│  ├─ state.example.json             # 示例状态（与 demo 一致）
│  ├─ html-template.md               # HTML 层生成契约（含静态单主交付 §7）
│  ├─ typst-handbook.typ             # Typst 只读打印层模板（对话式教练模式）
│  └─ typst-handbook.md              # Typst 结构、两遍构建、页检契约
├─ scripts/
│  ├─ check_delivery.py              # 静态交付自检：封面图例 / 五 PART 目录 / 知识本体 / 柔性导引 / 模拟卷解析
│  ├─ schedule.py                    # 读 state.json → 优先回补 / 常规 / 拉长 / 核实排除
│  ├─ build_pdf.py                   # 配套 .typ → PDF 两遍编译 + 页检（对话式教练模式）
│  └─ embed_print.py                 # 把定版 PDF 与 .typ 内嵌进单文件 HTML（对话式教练模式）
├─ tests/
│  ├─ test_schedule.py               # 调度器单元测试（标准库 unittest）
│  ├─ test_demo_assets.py            # 示例 HTML/状态/文档静态契约测试
│  └─ test_static_rules.py           # 静态知识库模式规则与模板回归测试
├─ examples/demo/
│  ├─ source-pack.md                 # 虚构课程资料包（只有课件 + 作业例题）
│  ├─ working-layer.md               # 填充后的工作层（4 块 + 台账 + 回补清单）
│  ├─ state.json                     # Round 1 示例状态
│  ├─ schedule-output.txt            # 调度器实际输出
│  ├─ round-1.html                   # 单文件交互式示例（可直接打开）
│  ├─ handbook.typ                   # 与 round-1.html 配套的 Typst 打印源
│  └─ handbook.pdf                   # build_pdf.py 编译的 14 页只读打印示例
├─ LICENSE                           # MIT
├─ NOTICE                            # 参考项目与学术文献说明
└─ .gitignore
```

## 快速开始

### 作为用户使用

把本目录作为手动调用的 skill 安装（例如复制到 OpenCode 的 skills 目录），然后说：

- “考前 2 小时冲刺，资料在 `<路径>`，只要一份能直接背的讲义。”（单轮静态知识库模式，单一主交付）
- “离考试不足 30 分钟，按这份讲义帮我速扫重点。”（同一静态包内调速扫优先级，不另起动作讲义）
- “期末复习，资料在 `<路径>`，还有 5 天，每天 1 小时，能回传两轮。”（对话式教练模式）
- “只有课件和作业题，没有真题，帮我做一份能自测的复习讲义。”
- “背单词，这是词表。”

首次只会合并问一次缺失信息（考试时间、每天时长、资料路径、资料丰度、作业/例题、能否多轮、输出偏好），随后按模式输出静态知识库包或诊断卡；不会先讲一遍规则或资料总结。

### 作为 agent 使用

1. **先做 §0 清洁检查**：输出目录有旧 `state.json`、`working-layer.md`、旧 HTML/Typst/PDF → 新建目录或整体移入 `archive/`；知识只从原始课件/资料重新提取，禁止增量修补旧坏产物。
2. 读 `SKILL.md`；按第 0–2 节做一次诊断，不重复追问；先判模式。
3. **单轮静态知识库模式**：按 `assets/static-knowledge-pack.md` 五 PART 骨架交付——封面与图例体例页、目录页（PART 01–05，PART 02 列章标题/速记卡数/自测题数/页码，目录后附体例说明）、前置 1–2 页柔性使用说明与知识结构总览、PART 02 章节**知识卡片内嵌结构**（徽章 / 易错框 / 章内唯一口诀 / 顶部关联行，无独立【教练批注】段，无三重重复，自测附内联或集中答案解析 + 章末自查清单/过关标准）、PART 04 速记总表与 PART 05 全真模拟卷及逐题解析；Typst 强制复用 `assets/typst-handbook.typ` 图 1–2 黄金视觉组件；只交付单一主格式（优先 Typst → PDF，或打印友好 HTML）；动作指南不是排程表，不得挤占正文；交付前跑 `python scripts/check_delivery.py <路径> --mode static`。
4. **对话式教练模式**：建工作层（复制 `assets/working-layer-template.md` → `working-layer.md`），先完成核实台账、SQ3R、分块计划；逐块写“骨架 / 锚定案例 / 灵魂三问 / 闭卷自测 / 判定 / 不过分支”，答案与采分点只放在答案区。
5. 两轮以上：复制 `examples/demo/round-1.html`，只替换 `course-data` JSON 与标题，生成 `round-<N>.html`；把 `initialState` 设为 `null`；从空状态开始。
6. 收到用户导出的 JSON 后，按 `id` 合并进 `state.json`，再跑调度器：

   ```bash
   python scripts/schedule.py state.json
   python scripts/schedule.py state.json --json   # 机器可读
   ```

7. 下一轮先回补 `priority_review`，再开新块；结果不再回传时，按 `assets/typst-handbook.md` 固化 Typst 并逐页页检（含完整知识本体，不留骨架）。
8. 生成 HTML 时一次性备好打印：复制 `.typ` 并保留/改写顶部 `#set document(title:, author:, description:, keywords:)`（否则 PDF 属性空白）→ `python scripts/build_pdf.py handbook.typ handbook.pdf` → `python scripts/embed_print.py round-1.html --typ handbook.typ --pdf handbook.pdf`。用户点「打印 / 存 PDF」直接下载内嵌定版 PDF，不用来回交 `.typ`；不要用浏览器 `window.print()` 当正式交付（易断页）。

## 示例演示

示例课程“学习科学导论（示例）”是**虚构数据**；只有核实依据中的公开文献是真实存在的，并已用 Crossref 核对 DOI。

```bash
# 1) 调度示例：优先回补 b3/interleaving、b2/spacing；stretch 为 b1/retrieval
python scripts/schedule.py examples/demo/state.json

# 2) 打开交互示例：答案默认收起；改自评自动存 localStorage；可导出/导入 JSON
#    直接双击 examples/demo/round-1.html

# 3) 重新生成 Typst 示例 PDF 并内嵌进 HTML（需要 Typst 0.13+；两遍编译 + 页脚/越界/空白页/属性检查）
python scripts/build_pdf.py examples/demo/handbook.typ examples/demo/handbook.pdf
# 可选：--png <目录> 逐页渲染检查；--json 输出机器可读结果
python scripts/embed_print.py examples/demo/round-1.html --typ examples/demo/handbook.typ --pdf examples/demo/handbook.pdf
```

演示状态（Round 1）：

| block | self_test | confidence | verify |
|---|---|---|---|
| b1-retrieval | pass | 4 | multi-source |
| b2-spacing | partial | 2 | multi-source |
| b3-interleaving | fail | 2 | multi-source |
| b4-self-explanation | pass | 3 | single-source |

调度结果：`priority_review` = b3-interleaving、b2-spacing；`hold` = b4-self-explanation；`stretch` = b1-retrieval；`excluded_unscored` = 0。原文存疑 c5 保留在 HTML“原文与存疑（不计分）”区与工作层台账中，不进入任何采分点。

`examples/demo/round-1.html` 的验收点（已用 Chromium 实测）：

- 单文件、无外部请求；初始 16 道题答案全部不可见；点击后展开、再次点击收起。
- 自评三档、信心 1–5、`note` 自动保存；刷新后恢复。
- 导出 JSON 含 `round` 与 `blocks[{id, self_test, confidence, verify, note}]`，无 `score/percentage/duration`。
- 顶部「打印 / 存 PDF」直接下载内嵌的 Typst 定版 PDF（与同目录 `handbook.pdf` 逐字节一致，打开即可打印，无需再过 Agent）；「浏览器直打」仅作临时快速打印。
- 打印媒体下答案全部可见、自测控件与顶栏隐藏；每块有“折叠/遮盖答案区”提示。
- 375px 移动端无横向滚动。

## state.json 最小结构

```json
{
  "round": 1,
  "blocks": [
    {
      "id": "block-id",
      "self_test": "pass",
      "confidence": 3,
      "verify": "multi-source",
      "note": "一句话错因或风险提示"
    }
  ]
}
```

- 字段约束见 `assets/state.schema.json`；`confidence` 是 1–5 整数；`self_test` 为 `pass|partial|fail`；`verify` 为 `multi-source|single-source|disputed|unverified`。
- `partial` / `fail` 必须有非空 `note`；`pass` 可留空（建议写风险提示）。
- 禁止 `score`、`percentage`、`duration` 等字段；`schedule.py` 与 HTML 导出都做了校验。
- 单词模块可选字段：`"item_type": "word"`，并带 `"box": 1–5`（Leitner 盒，答对升 1 盒、答错回 1 盒）；平时不加载。

调度不是“agent 记得要间隔”，而是脚本在跑：

- `priority_review`：`fail` / `partial` / `confidence ≤ 2`（单词模块另含 `box ≤ 2`），按优先级分数排序：`base + (5 - confidence) × 8`，`fail=100 / partial=60 / pass=20`；单词再加 `max(0, 4 - box) × 10`。
- `hold`：`pass` 且 `confidence = 3`（常规保持）。
- `stretch`：`pass` 且 `confidence ≥ 4`（单词模块需 `box ≥ 4`）。
- `excluded_unscored`：`verify` 为 `disputed` / `unverified` 的块；不进入得分与调度，并给出提醒。

## 核实与表述口径

- 四级状态：`multi-source`（≥2 个独立权威信源，各有 pin）、`single-source`（1 个权威信源，有 pin）、`disputed`（保留分歧）、`unverified`（检索未果）。
- **No pin, no claim**：没有 DOI / 稳定 URL / ISBN / 馆藏定位 + 访问日期，就不写确定性断言。
- 方法效应量只作**近似量级**的工作口径：检索练习 g≈0.37；间隔 g≈0.20；交错 g≈0.40（效果有条件，言语材料先小样本）；自我解释 d≈0.54；精细提问 d≈0.56；生成性解释/教别人策略 g≈0.46–0.55（费曼是操作化之一，**不写“费曼 g=0.55”**）；合意困难不配数字，只作“连续两次不过就降级”的判定门槛。
- 无真题时只写“可能设问方式（基于资料结构的推断）”，不写“预测题/必考题”。

详细规则见 `SKILL.md` 与 `references/`。

## 测试

```bash
python -m unittest discover -s tests -v
```

- `tests/test_schedule.py`：空状态、分桶排序、核实闸门、单词 Leitner 盒、非法字段、CLI 退出码、示例状态。
- `tests/test_demo_assets.py`：示例文件存在、状态与 schema 对齐、HTML 单文件/无外链/答案默认隐藏/打印强制展开/无分数与百分比展示、配套 `handbook.typ` 与 `build_pdf.py`/`embed_print.py` 打印链路（内嵌 PDF 逐字节一致）、Typst 模板关键结构与 `#set document(...)` 文档信息/PDF 属性校验、无学校/地区/个人可识别信息。
- `tests/test_static_rules.py`：静态知识库模式规则/模板对齐（角色边界、五 PART 骨架、单轮单主格式、知识卡片内嵌引导、黄金视觉组件、禁止事项、自检）、`scripts/check_delivery.py` 正反例（内嵌徽章、反模式拦截、五 PART 目录、知识本体、柔性导引、模拟卷解析、无旧产物引用）。

HTML 的浏览器端行为（点击展开、localStorage、导出/导入、打印媒体、移动端）在开发时用 Playwright + Chromium 实测，记录见 `assets/html-template.md` 与 `assets/typst-handbook.md`；仓库测试不依赖浏览器，便于在任意环境运行。

## 隐私与边界

- 本仓库所有文档、示例、PDF、HTML 与提交信息均不含学校名、院系名、地区、教师姓名、学号、邮箱等可识别信息。
- 示例课程和资料为虚构；公开学术文献引用仅用于演示核实口径。
- 不押题；不把 AI 补充混入材料内得分点；不把 `unverified` / `disputed` 作为得分点。
- `localStorage` 在无痕模式、清理数据或受限的 `file://` 环境下可能不可用；HTML 会显示警告并提示用导出 JSON 备份。agent 侧以项目目录的 `state.json` 为跨会话权威状态。
- 本 skill 是学习流程工具与静态知识库整理工具，不承诺提分，也不替代课程教师给出的评分标准。

## 许可

MIT，见 `LICENSE`。参考项目与学术文献说明见 `NOTICE`。
