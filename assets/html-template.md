# HTML 层 · 生成契约

参考实现：`examples/demo/round-1.html`（单文件、无外部依赖、可直接双击打开；**仅用于对话式教练模式**）。生成新一轮交互式 HTML 时，**复制参考实现，只替换 `course-data` JSON 与 `<title>`，保留引擎 CSS/JS**；不要从零改一套交互逻辑。

## 1. 什么时候生成 HTML

- **单轮静态模式（考前 2 小时 / 单轮 / 不足 30 分钟）**：默认生成**单文件静态知识库 HTML（唯一主交付）**，知识本体完整内嵌在页面正文可见；打印由同一 HTML 的 `@media print` 派生，**不输出配套 `.typ` 与 `handbook.pdf` 三件套**。详见 §7。
- 两轮以上：第一轮用 HTML 交互 + `state.json`；后续轮若仍需做题/自评/回传，继续 HTML。
- 这一轮结果不再作为下一轮输入（仅限多轮）：不要再用 HTML 做主载体，转 Typst 只读打印（且必须含完整知识本体）。
- Typst 不承担交互；HTML 不承担最终打印排版（浏览器直打只是兜底）。**对话式教练模式的正式纸质交付由 HTML 内嵌的 Typst 定版 PDF 承担**：生成 HTML 时一次性用 `scripts/build_pdf.py` 编译、用 `scripts/embed_print.py` 内嵌，用户点「打印 / 存 PDF」一步下载，不用来回交 `.typ`；浏览器 `window.print()` 的分页由引擎决定，容易断页，不得作为正式交付。

## 2. 必须实现的功能（验收清单，对话式教练模式）

- [ ] 单文件 HTML，内联 CSS/JS；无外部字体、CDN、接口请求、追踪。
- [ ] `course-data` 是 `<script type="application/json">` 区块，可整体替换；不把数据拼进 JS 字符串。
- [ ] 答案**默认收起**；点击“展开答案与采分点”后显示；打印媒体下**强制全部展开**。
- [ ] 自评三档 `pass / partial / fail`、信心 1–5、`note` 一句话错因；改完自动保存。
- [ ] `localStorage` 自动保存；`file://` / 无痕模式不可用时显示可见警告，并提示用导出备份。
- [ ] “导出进度 / 导入进度”按钮下载/读取 JSON 文件；**不要求用户复制粘贴 JSON**。
- [ ] 导出结构严格匹配 `assets/state.schema.json`；只含 `round` 与 `blocks` 字段，块字段为 `id/self_test/confidence/verify/note`；不含 `score/percentage/duration`。
- [ ] `unverified/disputed` 内容独立成“原文与存疑（不计分）”区，不出现在题目采分点，不提供自评按钮。
- [ ] 概览只显示“已自评 x / y、pass/partial/fail 计数”，不显示总分、百分比、排名。
- [ ] 桌面与手机均无横向溢出；键盘可操作；答案按钮有 `aria-expanded`。
- [ ] 打印版每块附“折叠/遮盖答案区”的提示，以及纸质红黄绿回补行。
- [ ] 同目录交付配套 `handbook.typ` 与定版 `handbook.pdf`；HTML 内嵌同源 Typst 源与定版 PDF 的 base64，主打印按钮「打印 / 存 PDF」一步下载内嵌 PDF，浏览器直打仅作临时兜底。
- [ ] 配套 `handbook.typ` 保留并按本轮内容改写 `#set document(title:, author:, description:, keywords:)`，导出 PDF 属性非空；内嵌 PDF 与同目录 `handbook.pdf` 逐字节一致。

## 3. 数据模型（`course-data`）

```json
{
  "meta": {
    "courseId": "demo-learning-science",
    "title": "课程名",
    "subtitle": "示例复习 · 动作指南",
    "kicker": "EXAM REVIEW COACH · ROUND 1",
    "lead": "一句话动作说明，不是资料简介。",
    "round": 1,
    "chips": ["资料档位：…", "轮次：…", "天数约束：…", "核实：…"],
    "printNote": "打印版：答案已强制展开；请折叠或遮盖答案区。",
    "footer": "由 exam-review-coach 生成 · …"
  },
  "diagnosis": {
    "abundance": "四档之一 + 证据",
    "roundPlan": "轮次 → 形态",
    "budget": "天数约束只决定块数/间隔",
    "verification": "得分点只来自 multi-source / single-source",
    "prereq": ["先修 1", "先修 2", "…"],
    "notThisRound": ["明确不做的事"]
  },
  "guide": [
    {"slot": "0–5 分钟", "action": "…", "pass": "做到什么算过", "fail": "不过怎么办"}
  ],
  "blocks": [
    {
      "id": "b1-xxx",
      "index": "01",
      "title": "块标题",
      "minutes": 20,
      "tags": ["[课件 §1]", "[作业/例题]"],
      "verify": "multi-source",
      "sources": ["作者 (年份), 期刊, 卷(期), 页. DOI: …"],
      "skeleton": ["关键词 1", "关键词 2", "关键词 3"],
      "anchor": "只给情境和任务，不给解析。",
      "soul": ["机制问", "条件问", "迁移问"],
      "test": [
        {
          "id": "b1-q1",
          "type": "简答",
          "prompt": "题干；不附答案；不泄露核心要点。",
          "points": ["采分点 1", "采分点 2", "采分点 3"],
          "answer": "参考答案。",
          "analysis": "批改提示：怎么判断点/错配。",
          "scorable": true,
          "core": true
        }
      ],
      "criteria": {
        "pass": "核心要点遗漏 0–1；案例匹配；因果链完整；confidence ≥3。",
        "partial": "要点遗漏 0–1 且案例匹配，但因果链 1 个断点 / 需提示 / confidence ≤2。",
        "fail": "核心要点遗漏 ≥2；或案例与理论错配。"
      },
      "failBranch": "最小补丁 → 平行题 → 连续两次不过的降级。"
    }
  ],
  "unscored": [
    {
      "id": "u1",
      "title": "原文存疑：…",
      "source": "资料名 + 页码（原文如此）",
      "verify": "unverified",
      "note": "检索未果说明；保留原文，不计分。"
    }
  ],
  "initialState": {
    "round": 1,
    "blocks": []
  }
}
```

### 字段规则

- `meta.round` 必须是整数，且与导入/导出的 `round` 一致；新轮次复制 HTML 后同时改 `meta.round`、标题和 `kicker`。
- `initialState`：**仅示例/演示用**。真实生成时设为 `null` 或删除，让页面从空进度开始；示例里保留它是为了展示已填写状态。
- `blocks[].verify` 只能是 `multi-source/single-source` 才渲染自评控件；`disputed/unverified` 放到 `unscored`。
- 每道 `test[].scorable` 为 `true` 时，必须满足：块可计分；`points` 非空；每个采分点都能在工作层台账里找到 `multi-source/single-source` 的 `claim_id`；`scorable:false` 的题不得出现“核心采分点”。
- `test` 中至少 1 道因果链填空、1 道“为什么/条件边界”变体；题干不出现答案。
- `note` 最长 160 字；`partial/fail` 必填；`pass` 可空。导出时若 `partial/fail` 未写错因，参考实现会用“未填写错因（导入后请补充）”兜底并提示，但生成时不应依赖这个兜底。
- 不设置 `score/percentage/duration`；`minutes` 只是块头的“建议时长”展示，不进状态。

## 4. 状态：保存、导出、导入、合并

### 4.1 localStorage

- 键：`exam-review-coach:<courseId>:round-<round>`（参考实现同，例如 `exam-review-coach:demo-learning-science:round-1`）。
- 只保存完整记录（`self_test` 与 `confidence` 都已选）的 `state`；`partial/fail` 的 `note` 为空时仍可暂存，但导出时会提示并兜底。
- 读不到/解析失败/被浏览器禁用时：显示顶部警告条，不静默失败；用户仍可用导出文件。
- 页面初始加载顺序：`localStorage` 已有合法状态 → 用它；否则若有 `initialState` → 用示例状态；否则空。
- 不要把状态写到 URL、cookie、IndexedDB 或外部接口。

### 4.2 导出

- 点击“导出进度 / 导出进度 JSON”下载 `exam-review-state-<courseId>-round-<round>.json`。
- 内容为 `{ "round": <n>, "blocks": [...] }`，按页面块顺序输出；只包含**当前页面有完整自评**的块。
- 不导出答案草稿、用时、分数、百分比。

### 4.3 导入

- 点击“导入进度”打开文件选择器（`<input type="file" accept="application/json,.json">`）；读取文件，不要求用户粘贴。
- 文件必须是合法 JSON：
  - 必填 `round`（整数 ≥1）与 `blocks`（数组）；`round` 必须等于当前页面轮次，不一致时明确报错，不默默合并。
  - 每条记录必须通过 `state.schema.json` 对应的校验（id、self_test、confidence、verify、note 等）。**任何一条校验失败 → 整个导入失败且不改动现有状态**，toast 给出可读原因（例如“导入失败：b3 的 confidence 必须是 1–5 整数”）。
  - 校验通过但属于未知块 id、`unverified/disputed` 记录：跳过并在 toast/日志里给出“跳过 N 条”的提示，不写入可计分状态。
  - 合法记录按 `id` **合并**（导入覆盖同 id，保留本页其他已有块），随后立即保存到 `localStorage`。
- 错误提示要可读：例如“导入失败：导入文件是 Round 2，与本页 Round 1 不一致”。

### 4.4 跨会话合并（agent 侧）

1. 用户把导出的 JSON 文件交给 agent（上传/放进项目目录）。
2. agent 读取 `state.json`（若不存在则新建 `{"round": 1, "blocks": []}`）。
3. 按 `id` 合并：同 id 以新导入为准；新 id 追加；旧 id 保留；`round = max(old.round, imported.round)`。
4. 合并后跑 `python scripts/schedule.py state.json`；下一轮先按输出“优先回补”出题，再开新块。
5. 不要把旧块丢掉，也不要要求用户回传完整历史 JSON 字符串。

## 5. 打印：HTML 内嵌定版 PDF，浏览器仅兜底

**生成时一次性备好（必须，用户无需再过 Agent）**：

1. HTML 同目录准备配套 `handbook.typ`（由 `assets/typst-handbook.typ` 复制并按本轮内容同步，顶部 `#set document(title:, author:, description:, keywords:)` 必须保留并改写，见 `assets/typst-handbook.md` §3.1，否则导出 PDF 属性为空白）。
2. agent 调用工具包编译定版 PDF：`python scripts/build_pdf.py handbook.typ handbook.pdf`。脚本自动发现 Typst CLI、两遍编译确保页脚总页数稳定，并检查空白页/文字越界/字体嵌入与 PDF 文档属性非空（`--png` 可逐页渲染，`--json` 输出结构化结果含 `metadata`）。
3. agent 调用 `python scripts/embed_print.py round-1.html --typ handbook.typ --pdf handbook.pdf`，把 PDF 的 base64 与同源 `.typ` 内嵌进单文件 HTML（`<script type="text/plain" id="handbook-pdf-base64">` / `id="handbook-typ"`）。HTML 保持单文件离线自包含；主按钮「打印 / 存 PDF」直接下载这份定版 PDF，打开后即可打印，不需要再把 `.typ` 交回 agent 转换。
4. 浏览器沙箱无法调用本机 CLI，因此「由 HTML 现场编译 Typst」不可行；改为生成时预编译内嵌，是兼顾「一次点击」与「按页排版不断页」的做法。

**`@media print` 兜底（仅临时快速打印）**：

- 必须隐藏顶栏、块导航、按钮、自评控件、toast、导入 file input、打印指引；
- `.answer-body` 强制 `display: block !important`；
- 保留每题的答案与采分点，位置在题干下方（“答案印题下”）；
- 保留打印提示：“答案已展开；请折叠或遮盖答案区”；
- 使用 `break-inside: avoid` 保护题目、答案、评分卡，避免跨页截断；表头允许跨页重复。
- 参考实现的 Typst 定版 PDF 为 14 页（4 块各两页 + 封面/指南/诊断/主观题/交错/速查）；无论哪条路径，PDF 生成后都要实际渲染检查，不只看 HTML。
- 纸质自测：答案印在题下，用纸折页/卡纸遮盖；红黄绿勾选在文末。不要假装纸质可点击。

## 6. 参考实现的改法（给 agent 的步骤）

1. 复制 `examples/demo/round-1.html` 到项目目录 `round-<N>.html`。
2. 改 `<title>`；把 `<script type="application/json" id="course-data">` 内的 JSON 整体替换为工作层派生的数据。
3. 把 `meta.round` 改成 N，`initialState` 设为 `null`（或删除）；`meta.courseId` 用稳定的课程短 id。
4. 确保 JSON 中不含 `</script>`（参考实现把 `<` 转成 `\u003c`；替换数据时同样处理）。
5. 用浏览器打开测试：
   - 控制台零错误；初始答案全部不可见；
   - 点开一题答案可见、再点收起；
   - 改自评/信心后刷新，进度仍在；
   - 导出 JSON 可被 `scripts/schedule.py` 读取；
   - 清空后导入刚才导出的 JSON 可恢复；
   - `@media print` 下答案全部可见、控件隐藏；
   - 375px 宽度无横向滚动；
   - 点「打印 / 存 PDF」下载的内嵌 PDF 与同目录 `handbook.pdf` 逐字节一致。
6. 复制 `assets/typst-handbook.typ` 为同目录 `handbook.typ` 并按本轮内容改写；依次执行 `python scripts/build_pdf.py handbook.typ handbook.pdf` 与 `python scripts/embed_print.py round-<N>.html --typ handbook.typ --pdf handbook.pdf`，把定版 PDF 与同源 `.typ` 内嵌进 HTML。
7. 把生成物路径写回工作层第 8 节；若本轮结果不再进入下一轮，改用 Typst 固化。

## 7. 单轮静态知识库 HTML（唯一主交付）

适用于「考前 2 小时冲刺 / 单轮复习 / 不足 30 分钟 / 只要一份能直接背的讲义」。与上面交互层**互斥**，不要套用自评与 `state.json` 机制。

- **单一主交付**：只产出一个 HTML 文件；不额外生成 `handbook.typ`、`handbook.pdf`、`state.json` 或第二份内容不一致的讲义。打印样式由本 HTML 的 `@media print` 提供，是同一主交付的派生物。
- **强制五 PART 骨架**：按 `assets/static-knowledge-pack.md` 输出「封面与图例体例页 → 目录页（PART 01–05，PART 02 列出章标题/速记卡数/自测题数/页码，目录后附图例与体例说明）→ 前置 1–2 页柔性使用说明 → PART 02 章节正文 → PART 03 主观题冲刺 → PART 04 速记总表 → PART 05 全真模拟卷与逐题解析」；不得以纯时间表/动作排程表替代目录与正文。
- **知识本体完整内嵌**：每章以**知识卡片**为唯一可背载体，卡内一次写全定义、结论、因果链、分类/对比、案例解析、采分点 + 章末「自查清单 / 过关标准」，直出可见 HTML 正文；不得折叠、不得留白、不得只放骨架关键词或问题，不得设独立 `【教练批注】` 段与「知识本体 + 批注 + 速记卡表」三重重复。
- **纸电同源 · 打印强制展开**：同一份自测源，电子端同页可核对（知识本体始终可见），`@media print` 中强制展开；判断 / 选择选项完整并题下内联 `答案 X（正解）｜解析`，简答 / 应用在紧凑集中答案区列题号 + 采分点 + 解析（不抄题干、无 `答。`），中间隔「注意点提示 / 遮挡线」；使用说明写明打印后折页 / 卡纸遮盖动作，不依赖点击。PART 05 附答案速查表与逐题解析。
- **教练引导内嵌**：优先级徽章（`必背 ★★★` / `理解 ★★`）、易错框、章内唯一口诀、模块顶部知识关联 / 先修链、加粗关键词与标星全部嵌在知识卡与题目中；速记卡汇总表仅作索引 / 易混对比；不足 30 分钟只提供页内速扫路径/锚点，不另写动作讲义。
- **导引柔性**：使用说明只写「先修链 → 核心块 → 交错对比 → 模拟 → 速查」整体路线与优先级，禁止「超时 3 分钟立即进下一块」类卡死分钟时间表与「做什么动作 / 做到什么算过 / 不过怎么办」动作三栏排程。
- **清洁启动**：输出目录有旧 `state.json`、`working-layer.md`、旧 HTML/Typst/PDF 时，先新建目录或移入 `archive/`；知识从原始课件/资料重新提取，不引用旧产物。
- **静态自检**：`python scripts/check_delivery.py <交付目录或文件> --mode static`。
