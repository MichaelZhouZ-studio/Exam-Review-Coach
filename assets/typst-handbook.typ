// ============================================================
// exam-review-coach · Typst 固化层模板（纯只读打印）
// 结构参考本机 typst-writing 的 zh-exam-handbook.typ：
//   封面 → 动作指南 → 诊断/概念树 → 分块速记 + 自测（答案印题下）
//   → 主观题（采分点 + 三段式）→ 交错小样本 → 30 秒速查单页
// 用法：复制本文件 → 改“文档信息”和“正文数据” → 编译两遍 → 渲染 PNG 逐页检查。
// 依赖：无第三方包；方正字族语义版（个人自用，17 款方正字体按字位分工）：
//   大标宋 / 小标宋 / 雅宋 / 博雅宋 / 书宋 / 新书宋 / 仿宋 / 黑体 / 楷体 / 新楷 / 艺楷 /
//   兰亭纤黑 / 兰亭黑 / 兰亭准黑 / 兰亭中黑 / 兰亭粗黑 / 兰亭刊黑；
//   数字 Georgia、时间表 Consolas；仿宋字块西文由 Times New Roman 接管。
//   商用或换机无方正字体时，把 FONTSET 改为 "source" 并按字位表切换思源字族。
// 编译：typst compile typst-handbook.typ handbook.pdf
// 注意：本模板只承担只读打印，不承担交互；答案已展开，纸质用折页/卡纸遮盖。
// ============================================================

#let FONTSET = "founder" // 方正字族自用版标记：供 typst_lint.py 按 founder 分支校验
#let SHOW-ANSWERS = true // true＝打印/纸质强制展开；false＝闭卷练习变体（答案留白线）

// ============================================================
// 一、文档信息（复制后先改这里）
// ============================================================
#let DOC-TITLE = "学习科学导论 · 期末动作讲义（示例）"
#let DOC-AUTHOR = "exam-review-coach 示例"
#let DOC-DESC = "学习科学导论示例：动作指南、概念树、分块自测、答案印题下与 30 秒速查单页"
#let DOC-KEYWORDS = ("期末复习", "动作指南", "自测", "间隔调度", "示例")
#let DOC-SHORT = "学习科学导论 · 期末动作讲义"
#let DOC-DATE = "2026 年 12 月 · 示例"

#set document(title: DOC-TITLE, author: DOC-AUTHOR, description: DOC-DESC, keywords: DOC-KEYWORDS)

// ============================================================
// 二、主题色板
// ============================================================
#let T = (
  paper: rgb("#fbf7ee"),
  card: rgb("#fffdf8"),
  panel: rgb("#faf6ec"),
  ink: rgb("#221d17"),
  ink-strong: rgb("#211d18"),
  ink-soft: rgb("#3b342b"),
  accent: rgb("#b23a2b"),
  accent-strong: rgb("#9c2c1c"),
  accent-deep: rgb("#a03123"),
  gold: rgb("#a67c1a"),
  gold-deep: rgb("#8a6412"),
  gold-dark: rgb("#7a5a0c"),
  muted: rgb("#6b6252"),
  muted-2: rgb("#8a7f6c"),
  line: rgb("#cdbfa3"),
  border: rgb("#b9a77f"),
  hairline: rgb("#d9cdb4"),
  table-line: rgb("#d6cab2"),
  mnemonic-bg: rgb("#fbf4dc"),
  mnemonic-border: rgb("#e0cc8e"),
  mnemonic-bar: rgb("#c79a2a"),
  trap-bg: rgb("#fbefea"),
  trap-border: rgb("#ebc5ba"),
  write-line: rgb("#c9b793"),
  table-head: rgb("#f1e8d3"),          // 浅米表头，禁止裸黑表头
  table-head-text: rgb("#3b342b"),     // 深色表头文字，细边框
  mini-head: rgb("#f1e8d3"),
  chip-bg: rgb("#efe6d2"),
  chip-text: rgb("#4a4135"),
  blue: rgb("#3d6a8a"),
  blue-deep: rgb("#2f5a78"),
  blue-bg: rgb("#eef4f7"),
  blue-border: rgb("#b9d2e1"),
  green: rgb("#2f6b4f"),
  green-bg: rgb("#e9f3ec"),
  green-border: rgb("#a9cdb8"),
  stamp-text: rgb("#fff8ec"),
)

// ============================================================
// 三、字族与字位（方正版：按语义角色分工，换字族，不加粗不倾斜）
//   同一语义角色全篇一致，避免多字体变成随机混排。
// ============================================================
// 标题层：大标宋 → 小标宋 → 雅宋 → 博雅宋
#let F-DBS = "FZDaBiaoSong-B06"      // 封面主标题 / 章 opener 标题 / 巨型水印
#let F-XBS = "FZXiaoBiaoSong-B05"    // 封面副标题 / 印章 / 提示徽章
#let F-YAS = "FZYaSongS-DB-GB"       // 卡片题 / 自测区标题
#let F-BOYA = "FZBoYaSong"           // 小节题 / 概念节点题 / 速查卡题
// 正文层：书宋 / 新书宋 / 仿宋（规程）/ 楷体（导语提示）/ 新楷（速记）/ 艺楷（案例情境）
#let F-BODY = "FZShuSong-Z01"        // 正文叙述 / 表格内容 / 答案 / 采分点
#let F-NEW-SONG = "FZNewShuSong-Z10" // 新书宋：对照文本 / SQ3R 说明
#let TNR = (name: "Times New Roman", covers: "latin-in-cjk")
#let F-FANG = (TNR, "FZFangSong-Z02") // 仿宋：操作规程 / 计分闸门 / 答题框架 / 补丁
#let F-KAI = "FZKai-Z03"             // 楷体：导语 / 提示 / 别混 / 批改提示
#let F-NEW-KAI = "FZNewKai-Z03S"     // 新楷：速记口诀正文
#let F-YIKAI = "FZYiKaiS"            // 艺楷：锚定案例情境 / 例题题干
// 强调与标签层：黑体 / 兰亭家族（纤黑→黑→准黑→中黑→粗黑→刊黑）
#let F-HEI = "FZHei-B01"             // 黑体：strong 强调 / 判定结论
#let F-LT-EL = "FZLanTingHeiS-EL-GB" // 兰亭纤黑：封面巨型水印
#let F-LT-R = "FZLanTingHeiS-R-GB"   // 兰亭黑：页脚 / 辅助元数据 / 字段名
#let F-LT-M = "FZLanTingHeiS-M-GB"   // 兰亭准黑：kicker 中文标签 / chip / 题型标
#let F-LT-DB = "FZLanTingHeiS-DB-GB" // 兰亭中黑：badge / 表头 / 骨架条目
#let F-LT-B = "FZLanTingHei-B-GBK"   // 兰亭粗黑：步骤号 / PASS 等判定标签
#let F-LT-KAN = "FZLanTingKanHei-R-GBK" // 兰亭刊黑：英文栏目标签
// 西文与数字：有真实粗体，仅用于题号、时间列
#let F-NUM = "Georgia"
#let F-MONO = "Consolas"
#let W-NORMAL = "regular"
#let W-STRONG = "regular"            // 方正各体仅 400 一档，强调靠换字族

// 字位函数：组件内强调走字位，不写 weight: "bold"（见 typst-writing 03 §2.5）
#let hei(body) = text(font: F-HEI, weight: W-STRONG, body)
#let kai(body) = text(font: F-KAI, weight: W-NORMAL, body)
#let yikai(body) = text(font: F-YIKAI, weight: W-NORMAL, body)
#let fang(body) = text(font: F-FANG, weight: W-NORMAL, body)
#let xbs(body) = text(font: F-XBS, weight: W-NORMAL, body)
#let dbs(body) = text(font: F-DBS, weight: W-NORMAL, body)

// ============================================================
// 四、全局样式
// ============================================================
#set page(
  paper: "a4",
  margin: (top: 14mm, bottom: 16mm, left: 16mm, right: 16mm),
  header: context {
    set text(font: F-LT-R, size: 7pt, fill: T.muted-2, cjk-latin-spacing: none)
    grid(columns: (auto, 1fr), column-gutter: 2mm, align: (left + bottom, right + bottom))[
      #rect(width: 1.2mm, height: 3.2mm, fill: T.accent)
      #h(0.4em)#text(font: F-LT-M, size: 7.2pt, fill: T.accent-deep)[#DOC-SHORT]
    ][
      #text(font: F-LT-KAN, size: 6.6pt, fill: T.muted-2)[STATIC / READ-ONLY]
    ]
    line(length: 100%, stroke: 0.45pt + T.hairline)
  },
  footer: context {
    set text(font: F-LT-R, size: 7pt, fill: T.muted-2, cjk-latin-spacing: none)
    line(length: 100%, stroke: 0.45pt + T.line)
    v(0.35em)
    grid(columns: (1fr, auto), align: (left + bottom, right + bottom))[
      #DOC-SHORT
    ][
      第 #counter(page).display() 页 / 共 #counter(page).final().first() 页
    ]
  },
)
#set text(lang: "zh", region: "CN", font: F-BODY, size: 9.4pt, fill: T.ink, weight: W-NORMAL)
#set par(justify: true, leading: 0.9em, spacing: 0.85em, first-line-indent: 0em)
// 列表/编号条的 spacing 决定条目间行距：0.9em + 字身 ≈ 1.75 倍，与正文 leading 0.9em 同口径
#set list(marker: text(fill: T.accent)[•], indent: 0em, body-indent: 0.8em, spacing: 0.9em, tight: true)
#set enum(numbering: n => text(fill: T.accent)[#n.], indent: 0em, body-indent: 1.15em, spacing: 0.9em, tight: true)
#show strong: it => text(font: F-HEI, weight: W-STRONG, fill: T.accent-strong, it.body)
#show emph: it => text(font: F-YIKAI, weight: W-NORMAL, it.body)
#show link: set text(fill: T.accent)

// 书签用隐藏标题
#let _bm(level, title) = heading(level: level, outlined: false, bookmarked: true, title)
#show heading: it => none

// ============================================================
// 五、基础零件
// ============================================================
#let badge(label, kind: "must") = {
  if kind == "must" {
    box(fill: T.accent, inset: (x: 1.3mm, y: 0.22mm))[#text(font: F-LT-DB, size: 7pt, fill: white, tracking: 0.06em)[#label]]
  } else if kind == "blue" {
    box(fill: T.blue, inset: (x: 1.3mm, y: 0.22mm))[#text(font: F-LT-DB, size: 7pt, fill: white, tracking: 0.06em)[#label]]
  } else if kind == "green" {
    box(fill: T.green, inset: (x: 1.3mm, y: 0.22mm))[#text(font: F-LT-DB, size: 7pt, fill: white, tracking: 0.06em)[#label]]
  } else {
    box(fill: T.mnemonic-bg, stroke: 0.5pt + T.mnemonic-border, inset: (x: 1.25mm, y: 0.2mm))[#text(font: F-XBS, size: 7pt, fill: T.gold-dark, tracking: 0.04em)[#label]]
  }
}

#let chip(body) = box(fill: T.chip-bg, inset: (x: 0.7em, y: 0.16em))[
  #set text(font: F-LT-M, size: 7.4pt, fill: T.chip-text)
  #body
]
#let chips-row(items) = block(width: 100%, above: 0pt, below: 0pt)[
  #set par(leading: 0.9em, spacing: 0.85em, justify: false)
  #for it in items [#chip(it)#h(0.45em)]
]

#let fill-line(width: 4em) = box(width: width, baseline: 28%)[
  #box(width: 100%, stroke: (bottom: 0.5pt + T.muted-2))
]

#let kicker-bar(tag, en) = grid(
  columns: (auto, auto), column-gutter: 3mm, align: horizon,
  [#box(fill: T.accent, inset: (x: 2.2mm, y: 0.45mm))[#text(font: F-LT-M, size: 7.2pt, fill: white, tracking: 0.11em)[#tag]]],
  [#text(font: F-LT-KAN, size: 7pt, fill: T.gold, tracking: 0.16em)[#en]],
)

#let opener(tag, en, title, sub: none, chips: ()) = block(width: 100%, above: 0pt, below: 1.1em)[
  #kicker-bar(tag, en)
  #v(0.6em)
  #text(font: F-DBS, weight: W-STRONG, size: 21pt, fill: T.ink-strong, tracking: 0.01em)[#title]
  #if sub != none [
    #v(0.55em)
    #block(width: 100%)[
      #set par(leading: 0.9em, spacing: 0.85em, justify: true)
      #text(font: F-KAI, size: 9.6pt, fill: T.ink-soft)[#sub]
    ]
  ]
  #if chips.len() > 0 [
    #v(0.6em)
    #chips-row(chips)
  ]
  #v(0.8em)
  #line(length: 100%, stroke: 1.5pt + T.ink-strong)
]

#let subhead(title, note: none) = block(
  width: 100%, sticky: true, above: 1.7em, below: 0.95em,
  stroke: (left: 1.3mm + T.accent, rest: none),
  inset: (left: 2.4mm, top: 0pt, bottom: 0pt),
)[
  #set par(leading: 0.9em, justify: false)
  #text(font: F-BOYA, weight: W-STRONG, size: 12.5pt, fill: T.ink-strong)[#title]
  #if note != none [#h(0.6em)#text(font: F-LT-R, size: 7.3pt, fill: T.muted-2)[#note]]
]

// 封面印章
#let seal(body) = rotate(-4deg, block(width: 22mm, height: 22mm, fill: T.accent, inset: 2mm)[
  #block(width: 100%, height: 100%, stroke: 0.7pt + T.stamp-text, inset: 0pt)[
    #align(center + horizon)[
      #set par(leading: 0.28em, justify: false)
      #text(font: F-XBS, weight: W-STRONG, size: 15pt, fill: T.stamp-text)[#body]
    ]
  ]
])

// ============================================================
// 六、封面
// ============================================================
#let cover() = {
  _bm(1, "封面")
  page(
    margin: (top: 14mm, bottom: 16mm, left: 15mm, right: 15mm),
    footer: none, numbering: none, fill: white,
  )[
    #block(width: 100%, height: 265mm, fill: T.paper, stroke: 0.7pt + T.border, inset: 5mm, breakable: false)[
      #block(width: 100%, height: 100%, stroke: 0.5pt + T.accent, inset: (left: 11mm, right: 11mm, top: 10mm, bottom: 8mm), breakable: false)[
        #place(bottom + right, dx: -1mm, dy: -34mm)[
          #text(font: F-LT-EL, weight: W-STRONG, size: 82pt, fill: T.accent.transparentize(94%), tracking: 0.1em)[复习]
        ]
        #place(top + right, dx: 0mm, dy: 19mm)[#seal([示例#linebreak()讲义])]
        #grid(columns: (1fr, auto), align: (left + bottom, right + bottom))[
          #text(font: F-LT-KAN, size: 7.8pt, fill: T.accent, tracking: 0.15em)[#DOC-DATE]
        ][
          #text(font: F-LT-KAN, size: 7pt, fill: T.muted-2, tracking: 0.04em)[SOLIDIFY · READ-ONLY]
        ]
        #v(24mm)
        #block(width: 22mm, height: 1.8mm, fill: T.accent, above: 0pt, below: 5mm)
        #text(font: F-DBS, weight: W-STRONG, size: 44pt, fill: rgb("#1f1a14"), tracking: 0.02em)[学习科学导论]
        #v(1.5mm)
        #text(font: F-XBS, weight: W-STRONG, size: 22pt, fill: T.ink-strong, tracking: 0.03em)[
          期末#text(fill: T.accent)[动作讲义]
        ]
        #v(5mm)
        #block(width: 100%)[
          #set par(leading: 0.9em, spacing: 0.85em, justify: false)
          #text(font: F-KAI, size: 10.2pt, fill: T.ink-soft)[这不是资料书，也不是习题集。每个时段只回答三件事：做什么动作、做到什么算过、不过怎么办。]
        ]
        #v(1fr)
        #line(length: 100%, stroke: 0.8pt + T.ink-strong)
        #v(0.6em)
        #grid(
          columns: (20mm, 1fr), column-gutter: 2mm, row-gutter: 0.5em, align: left + top,
          text(font: F-LT-M, size: 7.2pt, fill: T.accent, tracking: 0.07em)[资料档位], text(font: F-FANG, size: 8.8pt)[只有课件 + 作业例题（示例）],
          text(font: F-LT-M, size: 7.2pt, fill: T.accent, tracking: 0.07em)[轮次形态], text(font: F-FANG, size: 8.8pt)[两轮以上 → 本轮 HTML 交互；本册为固化打印层（只读）],
          text(font: F-LT-M, size: 7.2pt, fill: T.accent, tracking: 0.07em)[核实口径], text(font: F-FANG, size: 8.8pt)[得分点只来自 multi-source / single-source；存疑原文不计分],
          text(font: F-LT-M, size: 7.2pt, fill: T.accent, tracking: 0.07em)[打印用法], text(font: F-FANG, size: 8.8pt)[答案已印题下；请沿答案区折叠或用卡纸遮盖后再自测],
        )
        #v(0.7em)
        #grid(columns: (1fr, auto), align: (left + bottom, right + bottom))[
          #text(font: F-LT-R, size: 7pt, fill: T.muted-2)[纯只读打印 · 不承担交互 · 建议 A4 双面]
        ][
          #text(font: F-LT-R, size: 7pt, fill: T.muted-2)[#DOC-AUTHOR]
        ]
      ]
    ]
  ]
}

// ============================================================
// 七、卡片 / 表格 / 题目组件
// ============================================================
#let card(title, body, tag: none, above: 1em, below: 1em, breakable: true) = block(
  width: 100%, breakable: breakable,
  fill: T.card, stroke: 0.5pt + T.line,
  inset: (left: 3.6mm, right: 3.6mm, top: 3mm, bottom: 3mm),
  above: above, below: below,
)[
  #block(width: 100%, sticky: true, above: 0pt, below: 0.8em)[
    #set par(leading: 0.9em, justify: false)
    #if tag != none [#badge(tag)#h(0.5em)]
    #text(font: F-YAS, weight: W-STRONG, size: 11pt, fill: T.ink-strong)[#title]
  ]
  #body
]

#let mnemonic-box(body, title: "速记", note: "先出声读两遍，再合上资料自测") = block(
  width: 100%, breakable: true,
  fill: T.mnemonic-bg,
  stroke: (left: 1.5mm + T.mnemonic-bar, rest: 0.5pt + T.mnemonic-border),
  inset: (left: 3.6mm, right: 3.6mm, top: 3mm, bottom: 3mm),
  above: 0.95em, below: 0.95em,
)[
  #block(width: 100%, sticky: true, above: 0pt, below: 0.8em)[
    #set par(leading: 0.9em, justify: false)
    #badge(title, kind: "under")#h(0.5em)
    #text(font: F-KAI, size: 9.6pt, fill: T.gold-dark)[#note]
  ]
  #set text(font: F-NEW-KAI, size: 9.3pt, fill: T.ink)
  #body
]

#let trap-box(body, title: "易错陷阱", note: "判断题最爱考的对调") = block(
  width: 100%, breakable: true,
  fill: T.trap-bg,
  stroke: (left: 1.5mm + T.accent, rest: 0.5pt + T.trap-border),
  inset: (left: 3.6mm, right: 3.6mm, top: 3mm, bottom: 3mm),
  above: 0.95em, below: 0.95em,
)[
  #block(width: 100%, sticky: true, above: 0pt, below: 0.8em)[
    #set par(leading: 0.9em, justify: false)
    #badge(title, kind: "must")#h(0.5em)
    #text(font: F-HEI, size: 9.8pt, fill: T.accent-deep)[#note]
  ]
  #set list(marker: text(fill: T.accent)[※], indent: 0em, body-indent: 1.15em, spacing: 0.9em, tight: true)
  #set text(font: F-BODY, size: 9.1pt)
  #body
]

#let patch-box(title, body) = block(
  width: 100%, breakable: true,
  fill: T.trap-bg, stroke: (left: 1.5mm + T.accent, rest: 0.5pt + T.trap-border),
  inset: (left: 3.6mm, right: 3.6mm, top: 2.6mm, bottom: 2.6mm),
  above: 0.95em, below: 0.95em,
)[
  #block(width: 100%, above: 0pt, below: 0.6em)[
    #set par(leading: 0.9em, justify: false)
    #badge(title, kind: "must")
  ]
  #set text(font: F-FANG, size: 9.1pt)
  #body
]

#let data-table(columns: auto, header: (), rows: (), size: 8.5pt) = {
  let ncols = header.len()
  let colspec = if type(columns) == array { columns } else { (1fr,) * ncols }
  let cells = ()
  for h in header {
    cells.push(table.cell(fill: T.table-head, inset: (x: 1.6mm, y: 1.9mm))[
      #text(font: F-LT-DB, size: 7.8pt, fill: T.table-head-text, tracking: 0.03em)[#h]
    ])
  }
  for (r, row) in rows.enumerate() {
    let bg = if calc.odd(r) { T.panel } else { white }
    for c in row {
      cells.push(table.cell(fill: bg, inset: (x: 1.6mm, y: 1.8mm))[#c])
    }
  }
  block(width: 100%, above: 0.9em, below: 0.8em)[
    #set text(size: size)
    #set par(leading: 0.9em, spacing: 0.85em, justify: false)
    #table(
      columns: colspec,
      stroke: 0.5pt + T.table-line,
      inset: (x: 1.6mm, y: 1.8mm), align: left + top,
      table.header(..cells.slice(0, ncols)),
      ..cells.slice(ncols),
    )
  ]
}

#let plan-table(rows) = {
  let header = ([时段], [做什么动作], [做到什么算过], [不过怎么办])
  let body = ()
  for r in rows {
    let (tm, action, ok, fail) = r
    body.push((
      [#text(font: F-MONO, weight: "bold", size: 8pt, fill: T.accent-deep)[#tm]],
      text(font: F-FANG)[#action], text(font: F-FANG, fill: T.ink-soft)[#ok], text(font: F-FANG, fill: T.accent-deep)[#fail],
    ))
  }
  data-table(columns: (16mm, 1.15fr, 1fr, 1fr), header: header, rows: body, size: 8.2pt)
}

#let _q-badge(typ) = {
  let c = if typ in ("案例判断", "判断") { T.blue }
    else if typ in ("因果链填空", "单选") { T.gold-deep }
    else if typ in ("为什么", "多选") { T.green }
    else if typ in ("应用", "简答") { T.accent-deep }
    else { T.accent }
  box(fill: c.transparentize(90%), stroke: 0.55pt + c, inset: (x: 0.95mm, y: 0.1mm))[
    #text(font: F-LT-DB, size: 6.8pt, fill: c, tracking: 0.03em)[#typ]
  ]
}

// 判断 / 选择题：题下内联答案（深红加粗），纸质可用卡纸遮盖该行
#let answer-inline(letter, analysis) = [#text(font: F-HEI, size: 8.9pt, fill: T.accent-strong)[答案 #letter（正解）｜]#text(font: F-BODY, size: 8.6pt, fill: T.ink-soft)[#analysis]]

// 选择题 2 列选项网格
#let choice-grid(options) = grid(
  columns: (1fr, 1fr), column-gutter: 2.4mm, row-gutter: 0.35em, align: left + top,
  ..options.map(o => block(width: 100%)[#o]),
)

// 自测题：方块题型标 → 题干（选项 2 列）→ 客观题内联答案 / 主观题虚线 + 采分点
#let q-item(no, q) = block(width: 100%, breakable: false, above: 0.9em, below: 0.6em)[
  #set par(leading: 0.9em, spacing: 0.85em, justify: true)
  #grid(columns: (1.65em, 1fr), column-gutter: 0.2em, align: (left + top, left + top))[
    #text(font: F-NUM, weight: "bold", size: 9.6pt, fill: T.accent)[#no.]
  ][
    #_q-badge(q.type)#h(0.35em)#q.stem
    #let opts = q.at("options", default: ())
    #if opts.len() > 0 [
      #v(0.35em)
      #choice-grid(opts)
    ]
    #v(0.35em)
    #let objective = q.type in ("判断", "单选", "多选")
    #if objective and SHOW-ANSWERS [
      #answer-inline(q.answer, q.at("analysis", default: []))
    ]
    #if objective and not SHOW-ANSWERS [
      #fill-line(6em)
    ]
    #if not objective [
      #line(length: 100%, stroke: (paint: T.border, thickness: 0.5pt, dash: "dashed"))
      #text(font: F-LT-DB, size: 6.8pt, fill: T.gold-deep, tracking: 0.06em)[答案 · 先遮住上方作答] #h(0.45em)#text(size: 8.8pt, fill: T.ink)[#q.answer]
      #let pts = q.at("points", default: ())
      #if pts.len() > 0 [
        #v(0.25em)
        #text(font: F-LT-R, size: 6.8pt, fill: T.muted)[采分点] #h(0.3em)#text(size: 8.3pt, fill: T.ink-soft)[#pts.enumerate().map(((i, p)) => [#(i + 1). #p]).join([　])]
      ]
      #if q.at("analysis", default: none) != none [
        #v(0.2em)
        #text(font: F-KAI, size: 8.1pt, fill: T.muted)[批改提示：#q.analysis]
      ]
    ]
  ]
]

#let quiz-section(title: "闭卷自测", note: "答案已展开；纸质用折页或卡纸遮盖答案区", questions: ()) = block(
  width: 100%, breakable: true, fill: T.card,
  stroke: (paint: T.border, thickness: 0.6pt, dash: "dashed"),
  inset: (left: 3.6mm, right: 3.6mm, top: 3mm, bottom: 3mm),
  above: 1.15em, below: 0.95em,
)[
  #block(width: 100%, sticky: true, above: 0pt, below: 0.8em)[
    #grid(columns: (1fr, auto), column-gutter: 2mm, align: (left + bottom, right + bottom))[
      #text(font: F-YAS, weight: W-STRONG, size: 11.5pt, fill: T.ink-strong)[#title]
      #h(0.35em)#text(font: F-LT-KAN, size: 7.2pt, fill: T.muted-2)[#questions.len() 题]
    ][
      #text(font: F-LT-DB, size: 6.8pt, fill: T.accent-deep)[自测记录栏：□ 全对　□ 部分　□ 不过]
    ]
    #v(0.25em)
    #text(font: F-LT-R, size: 7.1pt, fill: T.muted)[#note]
    #v(0.35em)
    #line(length: 100%, stroke: 0.9pt + T.ink-soft)
  ]
  #for (i, q) in questions.enumerate() { q-item(i + 1, q) }
]

#let criteria-row(pass-text, partial-text, fail-text) = grid(
  columns: (1fr, 1fr, 1fr), column-gutter: 2.5mm, align: top,
  block(width: 100%, fill: T.green-bg, stroke: 0.5pt + T.green-border, inset: 2mm)[
    #text(font: F-LT-B, size: 7pt, fill: T.green)[PASS · 通过] #text(size: 8.2pt)[#pass-text]
  ],
  block(width: 100%, fill: T.mnemonic-bg, stroke: 0.5pt + T.mnemonic-border, inset: 2mm)[
    #text(font: F-LT-B, size: 7pt, fill: T.gold-dark)[PARTIAL · 卡但能过] #text(size: 8.2pt)[#partial-text]
  ],
  block(width: 100%, fill: T.trap-bg, stroke: 0.5pt + T.trap-border, inset: 2mm)[
    #text(font: F-LT-B, size: 7pt, fill: T.accent-deep)[FAIL · 不过] #text(size: 8.2pt)[#fail-text]
  ],
)

// ============================================================
// 七之二、图 1–2 黄金视觉组件（静态知识卡片讲义强制复用）
// ============================================================

// 章节红条 + 胶囊信息（建议时间 / 原题库 / 速记卡数 / 自测数）
#let chapter-bar(title, capsules: ()) = block(width: 100%, above: 0pt, below: 1em)[
  #block(width: 100%, fill: T.accent, inset: (x: 2.6mm, y: 0.9mm), radius: 1mm)[
    #text(font: F-LT-DB, size: 9.2pt, fill: white, tracking: 0.04em)[#title]
  ]
  #if capsules.len() > 0 [
    #v(0.5em)
    #chips-row(capsules)
  ]
]

// 知识卡：圆角 + 细边框 + 左侧深红 / 金色徽章（必背 ★★★ / 理解 ★★ / 口诀 / 易错）
#let knowledge-card(title, body, badge-label: "必背 ★★★", badge-kind: "must", source: none) = block(
  width: 100%, breakable: true,
  fill: T.card, stroke: 0.6pt + T.line, radius: 2mm,
  inset: (left: 4.2mm, right: 3.6mm, top: 3mm, bottom: 3mm),
  above: 0.9em, below: 0.9em,
)[
  #block(width: 100%, above: 0pt, below: 0.75em)[
    #set par(leading: 0.9em, justify: false)
    #box(
      fill: if badge-kind == "gold" { T.gold-deep } else { T.accent },
      inset: (x: 2mm, y: 0.55mm), radius: 1mm,
    )[#text(font: F-LT-DB, size: 7.4pt, fill: white)[#badge-label]]
    #h(0.65em)
    #text(font: F-YAS, size: 11.2pt, fill: T.ink-strong)[#title]
    #if source != none [#h(0.5em)#text(font: F-KAI, size: 7.2pt, fill: T.muted)[#source]]
  ]
  #body
]

// 速记卡区：标题 + 数量；卡内加粗关键词由 #show strong 深红高亮；仅作索引/对比
#let summary-cards(title, count, cards) = block(
  width: 100%, breakable: true, fill: T.panel, stroke: 0.5pt + T.hairline, radius: 2mm,
  inset: (left: 3.6mm, right: 3.6mm, top: 3mm, bottom: 3mm),
  above: 0.95em, below: 0.95em,
)[
  #block(width: 100%, above: 0pt, below: 0.7em)[
    #set par(leading: 0.9em, justify: false)
    #text(font: F-YAS, size: 10.8pt, fill: T.ink-strong)[#title]
    #h(0.4em)#text(font: F-LT-KAN, size: 7.2pt, fill: T.muted-2)[#count 张 · 索引/对比]
  ]
  #for c in cards [
    #block(width: 100%, fill: T.card, stroke: 0.5pt + T.line, radius: 1.5mm, inset: 2.2mm, below: 0.5em)[
      #set par(leading: 0.9em, spacing: 0.85em, justify: false)
      #text(font: F-LT-DB, size: 7.2pt, fill: T.accent)[#c.label] #h(0.4em)#c.index
    ]
  ]
]

// 概念树 / 先修链：真分支树或 styled box，禁止 |— 字符画
#let concept-tree(root, branches) = block(
  width: 100%, fill: T.panel, stroke: 0.5pt + T.hairline, radius: 2mm, inset: 3mm,
  above: 0.9em, below: 0.9em,
)[
  #set par(justify: false, leading: 0.9em, spacing: 0.85em)
  #align(center)[
    #box(fill: T.accent, inset: (x: 3mm, y: 1.1mm), radius: 1mm)[
      #text(font: F-LT-DB, size: 9pt, fill: white)[#root]
    ]
  ]
  #v(0.45em)
  #align(center)[#text(font: F-LT-B, fill: T.accent)[↓]]
  #v(0.35em)
  #grid(
    columns: (1fr,) * branches.len(), column-gutter: 2.2mm,
    ..branches.map(b => block(width: 100%, fill: T.card, stroke: 0.5pt + T.line, radius: 1.5mm, inset: 2mm)[
      #set par(justify: false, leading: 0.9em, spacing: 0.85em)
      #text(font: F-BOYA, size: 9.2pt, fill: T.ink-strong)[#b.title]
      #v(0.25em)
      #text(font: F-KAI, size: 8.1pt, fill: T.ink-soft)[#b.note]
    ]),
  )
]

// ============================================================
// 八、正文
// ============================================================
#cover()

// ---------- 使用说明 / 动作指南 ----------
#pagebreak()
#_bm(1, "动作指南")
#opener(
  "使用说明", "HOW TO USE · ACTION GUIDE", "先做，再对答案",
  sub: [本册是只读打印层，不承担交互。每块先读骨架、锚定案例与灵魂三问，合上资料闭卷作答，再沿答案区的虚线核对。答完后在文末的勾选表里标红/黄/绿，下一次先回补红、黄行。],
  chips: ("动作指南", "约 120 分钟", "先自测后看答案", "红黄绿回补"),
)

#plan-table((
  ("0–5′", [读诊断卡与先修链；确认本轮只做 4 块，先做提取练习。], [能说出先修顺序与本轮不做的事。], [回到诊断卡；不翻正文、不提前开新块。]),
  ("5–80′", [逐块：读骨架 / 锚定案例 / 灵魂三问 → 合上资料闭卷作答 → 核对答案 → 自评。], [每块都有 pass / partial / fail、信心 1–5 与一句具体错因。], [核心要点遗漏 ≥2 或案例错配 → 最小补丁，平行题重测；连续两次不过 → 降级。]),
  ("80–100′", [5 题跨章小样本（题面不提示章节）；“卡但能过”才扩大到 8–10 题。], [≥3/5，覆盖 2 章，用时不超过限时的 1.5 倍，错误集中在概念区分。], [退回同章变式 1–2 个循环；言语材料若因题干歧义失分，同样退回。]),
  ("100–120′", [对照答案自评；写“最终回补清单”，只列仍不稳的块。], [优先回补只含 fail / partial / 低信心块；高信心块进入可拉长间隔。], [先核实存疑条目；不把未核实原文计入得分，也不手抄 JSON。]),
))

#mnemonic-box([
  *一条主线：* 先修链 → 4 个核心块 → 自测判定 → 跨章小样本 → 回补清单。
  本册只做“动作指南”，不是把课件重排成资料书；每块只保留能触发回忆的最小骨架。
], title: "本册路线", note: "先看路线，再开块")

#trap-box([
  #set text(font: F-FANG)
  *未核实原文不计分：* 正文里保留“原文如此，未外部核实”的段落，但不出现在自测采分点里，也不计入正确率分母。
  *不押题：* 无真题时，所有“可能设问方式”都标“基于资料结构的推断”，不写成“预测题/必考题”。
  *AI 补充不混入：* 补充背景只作理解，不进入材料内得分点。
], title: "计分闸门", note: "三条闸门，先记清")

#card([打印与遮盖], [
  #set text(font: F-FANG)
  1. 沿每题答案区上方的虚线折叠，或用一张卡纸盖住“答案 · 先遮住上方作答”以下内容。
  2. 先闭卷写/说要点，再展开核对；红 = 遗漏 ≥2 点或案例错配，黄 = 卡但能过，绿 = 不提示仍能全对。
  3. 本册答案已强制展开，不依赖点击；如需交互与自动记录，使用同一份自测源的 HTML 交互层。
], tag: "纸质动作")

// ---------- 诊断与骨架 ----------
#pagebreak()
#_bm(1, "诊断与骨架")
#opener(
  "诊断", "DIAGNOSIS · CONCEPT TREE", "先修链与概念树",
  sub: [资料丰度为“有课件 + 作业例题（无往年题）”：按标题层级、内容展开度与例题密度推断权重，生成同类变式，不押原题。先修链按概念依赖排，不按教材页码排。],
  chips: ("先修链", "双重编码", "概念树 + 对比表"),
)

#grid(
  columns: (1fr, auto, 1fr, auto, 1fr, auto, 1fr),
  column-gutter: 1.6mm,
  align: horizon,
  block(width: 100%, fill: T.mnemonic-bg, stroke: 0.6pt + T.mnemonic-border, inset: (x: 2mm, y: 1.8mm), radius: 0pt)[
    #set par(justify: false)
    #text(font: F-LT-DB, size: 7pt, fill: T.gold-dark)[01 · 基础]
    #linebreak()
    #text(font: F-BOYA, size: 10pt)[提取练习]
  ],
  text(font: F-LT-B, fill: T.accent, size: 12pt)[→],
  block(width: 100%, fill: T.blue-bg, stroke: 0.6pt + T.blue-border, inset: (x: 2mm, y: 1.8mm))[
    #set par(justify: false)
    #text(font: F-LT-DB, size: 7pt, fill: T.blue-deep)[02 · 调度]
    #linebreak()
    #text(font: F-BOYA, size: 10pt)[间隔调度]
  ],
  text(font: F-LT-B, fill: T.accent, size: 12pt)[→],
  block(width: 100%, fill: T.trap-bg, stroke: 0.6pt + T.trap-border, inset: (x: 2mm, y: 1.8mm))[
    #set par(justify: false)
    #text(font: F-LT-DB, size: 7pt, fill: T.accent-deep)[03 · 辨析]
    #linebreak()
    #text(font: F-BOYA, size: 10pt)[交错练习]
  ],
  text(font: F-LT-B, fill: T.accent, size: 12pt)[→],
  block(width: 100%, fill: T.green-bg, stroke: 0.6pt + T.green-border, inset: (x: 2mm, y: 1.8mm))[
    #set par(justify: false)
    #text(font: F-LT-DB, size: 7pt, fill: T.green)[04 · 生成]
    #linebreak()
    #text(font: F-BOYA, size: 10pt)[自我解释]
  ],
)

#v(0.8em)
#text(size: 8.3pt, fill: T.muted)[先修关系：不会“先提取、再核对”，就不先攻交错；不先通过核心块，就不把混合卷当主线。]

#subhead("概念树：长期保持靠什么", note: "双重编码 · 先把关系画出来，再背细节")
#block(width: 100%, fill: T.panel, stroke: 0.5pt + T.hairline, inset: (x: 3mm, y: 2.4mm))[
  #set par(justify: false, leading: 0.9em, spacing: 0.85em)
  #align(center)[
    #box(fill: T.ink-strong, inset: (x: 4mm, y: 1.2mm))[#text(font: F-LT-B, size: 9pt, fill: white)[长期保持 ≠ 读过]]
  ]
  #v(0.5em)
  #align(center)[#text(font: F-LT-B, fill: T.accent)[↓]]
  #v(0.35em)
  #grid(
    columns: (1fr, 1fr, 1fr, 1fr), column-gutter: 2.2mm,
    block(width: 100%, fill: white, stroke: 0.5pt + T.line, inset: 2mm)[
      #set par(justify: false)
      #text(font: F-BOYA)[#[提取练习]]#linebreak()#text(font: F-KAI, size: 8.2pt, fill: T.ink-soft)[先回忆 → 再核对 → 反馈]
    ],
    block(width: 100%, fill: white, stroke: 0.5pt + T.line, inset: 2mm)[
      #set par(justify: false)
      #text(font: F-BOYA)[#[间隔调度]]#linebreak()#text(font: F-KAI, size: 8.2pt, fill: T.ink-soft)[分散多次 × 按自测调节]
    ],
    block(width: 100%, fill: white, stroke: 0.5pt + T.line, inset: 2mm)[
      #set par(justify: false)
      #text(font: F-BOYA)[#[交错练习]]#linebreak()#text(font: F-KAI, size: 8.2pt, fill: T.ink-soft)[跨章混合 × 不提示章节]
    ],
    block(width: 100%, fill: white, stroke: 0.5pt + T.line, inset: 2mm)[
      #set par(justify: false)
      #text(font: F-BOYA)[#[自我解释]]#linebreak()#text(font: F-KAI, size: 8.2pt, fill: T.ink-soft)[补因果链 × 找第一个断点]
    ],
  )
]

#subhead("四种练习，不要混用", note: "对比表 · 把“容易错在哪”一起记")
#data-table(
  columns: (19mm, 1fr, 1fr, 1fr),
  header: ([练习], [做什么], [最容易错在哪], [判定动作]),
  rows: (
    ([*提取练习*], [合上资料主动回忆/作答，再核对], [把“重读一遍”当自测；先看答案再回忆], [核心要点遗漏数；案例是否匹配]),
    ([*间隔调度*], [把练习分散到多次；按自测结果排回补], [说成固定天数；三次都只是重读], [看 self_test 与 confidence，不看固定天数]),
    ([*交错练习*], [跨章混排，题面不提示章节], [当成随机出题；以为对所有言语材料都有效], [5 题小样本：≥3/5 且覆盖 2 章才扩大]),
    ([*自我解释*], [看例子时自己补“为什么”，再找断点], [把“看懂解析”当成已经掌握], [因果链断点数；找第一个断点]),
  ),
  size: 8.5pt,
)

#card([SQ3R 入口（只做一次）], [
  #grid(columns: (19mm, 1fr), column-gutter: 2mm, row-gutter: 0.4em)[
    #badge("Survey", kind: "under")
  ][
    #v(0.3em)
    #text(font: F-NEW-SONG, size: 8.6pt)[扫标题层级、图表、小结：2–5 分钟]
  ][
    #badge("Question", kind: "under")
  ][
    #v(0.3em)
    #text(font: F-NEW-SONG, size: 8.6pt)[把标题改写成 3–5 个“可能设问方式”，只作为基于资料结构的推断]
  ][
    #badge("Read", kind: "under")
  ][
    #v(0.3em)
    #text(font: F-NEW-SONG, size: 8.6pt)[只读能回答设问的段落，不逐字通读]
  ][
    #badge("Recite", kind: "under")
  ][
    #v(0.3em)
    #text(font: F-NEW-SONG, size: 8.6pt)[合上资料，闭卷写/说要点 → 进入自测]
  ][
    #badge("Review", kind: "under")
  ][
    #v(0.3em)
    #text(font: F-NEW-SONG, size: 8.6pt)[把结果交给调度：回补或拉长间隔；不靠重读]
  ]
], tag: "新资料入口")

#trap-box([
  *[unverified] 原文如此，未外部核实：* 某培训课件称“交错练习对所有言语材料都稳定有效”。（来源：示例课件第 12 页；检索日期 2026-12-29；以该绝对表述检索未找到一致的一手来源。）
  处理：保留原文，不计分；不进入任何自测采分点，也不计入正确率分母。
], title: "原文与存疑", note: "不计分")

// ---------- 分块 01 ----------
#pagebreak()
#_bm(1, "01 提取练习")
#opener(
  "CHAPTER 01", "BLOCK 01 · RETRIEVAL PRACTICE", "01 提取练习",
  sub: [核心：先尝试从记忆里提取，再核对；不是把资料再读一遍。],
  chips: ("建议 22 分钟", "[课件 §1]", "[作业例题 1]", "多源已核实"),
)
#card([骨架与锚定案例], [
  #grid(columns: (1fr, 1fr), column-gutter: 3mm)[
    #block(width: 100%)[
      #text(font: F-LT-R, size: 7pt, fill: T.muted)[骨架 · 不展开]
      #v(0.28em)
      #grid(columns: (auto, auto, auto, auto), column-gutter: 1.5mm, row-gutter: 0.8mm)[
        #box(fill: T.mnemonic-bg, stroke: 0.5pt + T.mnemonic-border, inset: (x: 2mm, y: 0.9mm))[#text(font: F-LT-DB, size: 8.8pt)[先提取，后核对]]
        #box(fill: T.mnemonic-bg, stroke: 0.5pt + T.mnemonic-border, inset: (x: 2mm, y: 0.9mm))[#text(font: F-LT-DB, size: 8.8pt)[努力提取]]
        #box(fill: T.mnemonic-bg, stroke: 0.5pt + T.mnemonic-border, inset: (x: 2mm, y: 0.9mm))[#text(font: F-LT-DB, size: 8.8pt)[反馈纠正]]
        #box(fill: T.mnemonic-bg, stroke: 0.5pt + T.mnemonic-border, inset: (x: 2mm, y: 0.9mm))[#text(font: F-LT-DB, size: 8.8pt)[长期保持]]
      ]
      #v(0.55em)
      #text(font: F-LT-M, size: 7pt, fill: T.muted)[灵魂三问]
      #v(0.22em)
      #set enum(numbering: n => [#text(fill: T.accent)[#n.]], indent: 0em, body-indent: 1.1em, spacing: 0.9em)
      + 为什么“读过”不等于“记得”？
      + 提取在什么条件下才有效？
      + 如果只是把书再读一遍，会发生什么？
    ]
    #block(width: 100%, fill: T.mnemonic-bg, stroke: 0.5pt + T.mnemonic-border, inset: 2.3mm)[
      #text(font: F-LT-DB, size: 7pt, fill: T.gold-dark)[锚定案例 · 只给情境]
      #v(0.32em)
      #set par(justify: true, leading: 0.9em)
      #text(font: F-YIKAI, size: 8.9pt)[一位同学把同一章连续重读三遍，合上书却只能说出零散词句。请判断：他缺的是哪个环节？给出一个不超过 10 分钟的替代动作。]
    ]
  ]
], tag: "先想再看")

#trap-box([
  把“多读几遍”当提取练习：提取必须先合上资料，主动从记忆里重建。
  把“感觉很熟”当“考试能想起”：熟悉感来自答案就在眼前，不等于能独立提取。
  把案例归因为“间隔不够/态度问题”：案例问的是“重读三遍仍说不出”，错配到间隔或态度就不算过。
], title: "易错陷阱", note: "三个对调，先看清")

// 每块分两页：骨架 + 易错陷阱 / 闭卷自测 + 判定与不过分支，换页不截断题目
#pagebreak()
#quiz-section(questions: (
  (
    type: "简答",
    stem: [合上书，写出提取练习的 3 个核心要点。不要先翻资料。],
    answer: [① 先尝试从记忆中提取，而不是重复阅读；② 提取要付出努力；③ 提取后用反馈纠正，再进入下一次提取。],
    points: ([先尝试提取，而非重复阅读], [提取需要付出努力], [提取后用反馈纠正]),
    analysis: [只写“多做题”不算，必须体现“先提取、再核对”。],
  ),
  (
    type: "案例判断",
    stem: [用锚定案例作答：问题出在哪？给一个不超过 10 分钟的替代动作。],
    answer: [问题在于只有重读、没有先提取。改法：合上书用 5 分钟回忆本章框架并写要点，再打开资料核对，把漏掉的点重新闭卷回忆一次。],
    points: ([缺的是提取练习，不是阅读遍数], [替代动作含“先回忆、再核对”], [改法含反馈：对照后纠正，再闭卷回忆]),
    analysis: [归因为“间隔不够”或“态度问题”判案例错配。],
  ),
  (
    type: "因果链填空",
    stem: [补全：因为提取时 ＿＿＿＿ → 所以记忆痕迹被 ＿＿＿＿ → 因此长期保持 ＿＿＿＿。],
    answer: [因为提取时需要主动重建 → 所以相关记忆通路被再次激活并修改 → 因此之后的提取更容易、长期保持更好。],
    points: ([提取需要主动重建], [记忆通路被再次激活/修改], [长期保持更可能加强]),
    analysis: [断点常在第二步：只写“记住了”而没有“重建/修改”。],
  ),
  (
    type: "为什么",
    stem: [为什么“重读三遍”会让人感觉很熟，却不一定在考试时想得起来？],
    answer: [重读时答案就在眼前，产生熟悉感；但考试要在没有资料时主动提取，重读没有训练这条提取通路。],
    points: ([熟悉感不等于独立提取], [考试要求在无资料时主动提取], [只重读缺少提取练习与反馈]),
    analysis: [要同时说清“熟悉感≠可提取”和“缺少提取练习”。],
  ),
))

// 判定与不过分支绑定为同页整体，避免只剩“不过分支”的孤页
#block(breakable: false)[
#criteria-row(
  [核心要点遗漏 0–1；案例与改法指向提取练习；因果链完整；confidence ≥3。],
  [要点遗漏 0–1 且案例匹配，但因果链第 2 步需提示，或 confidence ≤2。],
  [核心要点遗漏 ≥2；或把问题归为“间隔不够/态度问题”；或把重读当提取。],
)
#patch-box([不过分支], [
  *最小补丁：* 只补“提取需要努力重建”，给“合上书写 → 核对 → 漏点再回忆”的对照。
  *平行题：* 换“只看例题不动笔”的情境，重新判断并给改法。
  *连续两次不过：* 拆成“只回忆 1 个要点”的更小块，不加题量。
])
]

// ---------- 分块 02 ----------
#pagebreak()
#_bm(1, "02 间隔调度")
#opener(
  "CHAPTER 02", "BLOCK 02 · SPACING", "02 间隔调度",
  sub: [核心：分散练习通常优于集中；间隔长度与保持期匹配，并由自测结果调节，不固定天数。],
  chips: ("建议 20 分钟", "[课件 §2]", "[作业例题 2]", "多源已核实"),
)
#card([骨架与锚定案例], [
  #grid(columns: (1fr, 1fr), column-gutter: 3mm)[
    #block(width: 100%)[
      #text(font: F-LT-R, size: 7pt, fill: T.muted)[骨架 · 不展开]
      #v(0.28em)
      #grid(columns: (auto, auto, auto, auto), column-gutter: 1.5mm, row-gutter: 0.8mm)[
        #box(fill: T.mnemonic-bg, stroke: 0.5pt + T.mnemonic-border, inset: (x: 2mm, y: 0.9mm))[#text(font: F-LT-DB, size: 8.8pt)[分散 > 集中]]
        #box(fill: T.mnemonic-bg, stroke: 0.5pt + T.mnemonic-border, inset: (x: 2mm, y: 0.9mm))[#text(font: F-LT-DB, size: 8.8pt)[匹配保持期]]
        #box(fill: T.mnemonic-bg, stroke: 0.5pt + T.mnemonic-border, inset: (x: 2mm, y: 0.9mm))[#text(font: F-LT-DB, size: 8.8pt)[提取失败也有价值]]
        #box(fill: T.mnemonic-bg, stroke: 0.5pt + T.mnemonic-border, inset: (x: 2mm, y: 0.9mm))[#text(font: F-LT-DB, size: 8.8pt)[按自测调节]]
      ]
      #v(0.55em)
      #text(font: F-LT-M, size: 7pt, fill: T.muted)[灵魂三问]
      #v(0.22em)
      #set enum(numbering: n => [#text(fill: T.accent)[#n.]], indent: 0em, body-indent: 1.1em, spacing: 0.9em)
      + 为什么分散通常优于集中？
      + 间隔是越长越好吗？
      + 如果 B 同学三次都只是重读，会怎样？
    ]
    #block(width: 100%, fill: T.mnemonic-bg, stroke: 0.5pt + T.mnemonic-border, inset: 2.3mm)[
      #text(font: F-LT-DB, size: 7pt, fill: T.gold-dark)[锚定案例 · 只给情境]
      #v(0.32em)
      #set par(justify: true, leading: 0.9em)
      #text(font: F-YIKAI, size: 8.9pt)[两位同学都要在 7 天后考试：A 一次连练 3 小时；B 分 3 次、每次 1 小时，中间隔开。只能再改一个变量，你改什么？为什么？]
    ]
  ]
], tag: "先想再看")

#trap-box([
  把间隔说成固定天数：间隔由自测结果与信心调节，不是“第 3 天、第 7 天”写死。
  把“分散”本身当万能：B 同学只是分散重读，仍然缺提取；应把重读改成先提取。
  把间隔拉得越长越好：间隔必须与保持期/考试时间匹配；过长会大量遗忘。
], title: "易错陷阱", note: "固定天数、只分散不提取、越长越好")

// 每块分两页：骨架 + 易错陷阱 / 闭卷自测 + 判定与不过分支，换页不截断题目
#pagebreak()
#quiz-section(questions: (
  (
    type: "简答",
    stem: [写出间隔安排的 3 个核心要点。],
    answer: [① 分散到多次；② 间隔与保持期/考试时间匹配；③ 每次尽量用提取，并按自测结果调节下一次间隔。],
    points: ([分散到多次，而非一次集中], [间隔与保持期匹配], [结合提取，并按自测结果调节]),
    analysis: [只写“隔几天复习”不算，缺少“匹配保持期”和“按自测调节”。],
  ),
  (
    type: "案例判断",
    stem: [用锚定案例判断：B 的安排好在哪里？只能再改一个变量，你改什么？],
    answer: [B 把练习分散到三次，体现了分散练习。再改的变量是把三次重读都改成闭卷提取与核对；因为只分散、不提取，仍然缺少提取练习。间隔要匹配 7 天后的考试。],
    points: ([B 体现分散练习], [把重读改成闭卷提取/自测], [间隔与 7 天后考试匹配]),
    analysis: [只答“B 更轻松”或“间隔越长越好”判概念不清。],
  ),
  (
    type: "因果链填空",
    stem: [补全：因为每次分散练习之间 ＿＿＿＿ → 所以每次都需要 ＿＿＿＿ → 因此长期保持 ＿＿＿＿，但间隔要与 ＿＿＿＿ 匹配。],
    answer: [因为每次分散练习之间遗忘了一部分、需要重新提取 → 所以每次都要付出提取努力 → 因此长期保持比连续集中更稳固，但间隔要与目标保持时间匹配。],
    points: ([遗忘一部分，需要重新提取], [每次付出提取努力], [长期保持更稳固], [间隔匹配目标保持时间]),
    analysis: [断点常在最后一空：漏掉“与保持期/考试时间匹配”。],
  ),
  (
    type: "为什么",
    stem: [为什么“间隔越长越好”不成立？请给出至少一个条件。],
    answer: [间隔要与目标保持时间匹配。间隔过长会忘得太多，重新学习成本上升；过短又接近集中练习。还要受材料难度与每天可用时间约束。],
    points: ([间隔与保持期匹配], [过长导致遗忘/重新学习成本上升], [受材料难度与可用时间约束]),
    analysis: [只写“会忘”不够，要说出“与保持期匹配”这个条件。],
  ),
))

#block(breakable: false)[
#criteria-row(
  [要点遗漏 0–1；案例同时指出“分散”与“把重读改成提取”；因果链完整；confidence ≥3。],
  [要点遗漏 0–1 且案例匹配，但漏“按自测调节”或最后一空需提示，或 confidence ≤2。],
  [核心要点遗漏 ≥2；或认为“间隔固定越长越好”；或把三次重读当成完整间隔练习。],
)
#patch-box([不过分支], [
  *最小补丁：* 只补“间隔由自测结果调节，不固定天数”；对比“连练 3 小时 / 分 3 次各 1 小时 / 分 3 次提取”。
  *平行题：* 换“3 天后小测”的情境，重排三次练习并说明理由。
  *连续两次不过：* 退回先修“提取练习”，不继续攻间隔。
])
]

// ---------- 分块 03 ----------
#pagebreak()
#_bm(1, "03 交错练习")
#opener(
  "CHAPTER 03", "BLOCK 03 · INTERLEAVING", "03 交错练习",
  sub: [核心：跨章混合、不提示章节，训练“先辨别、再选方法”；效果受材料类型影响，不是对所有材料都稳定有效。],
  chips: ("建议 22 分钟", "[课件 §3]", "[作业例题 3]", "多源已核实"),
)
#card([骨架与锚定案例], [
  #grid(columns: (1fr, 1fr), column-gutter: 3mm)[
    #block(width: 100%)[
      #text(font: F-LT-R, size: 7pt, fill: T.muted)[骨架 · 不展开]
      #v(0.28em)
      #grid(columns: (auto, auto, auto, auto), column-gutter: 1.5mm, row-gutter: 0.8mm)[
        #box(fill: T.mnemonic-bg, stroke: 0.5pt + T.mnemonic-border, inset: (x: 2mm, y: 0.9mm))[#text(font: F-LT-DB, size: 8.8pt)[跨章混合]]
        #box(fill: T.mnemonic-bg, stroke: 0.5pt + T.mnemonic-border, inset: (x: 2mm, y: 0.9mm))[#text(font: F-LT-DB, size: 8.8pt)[不提示章节]]
        #box(fill: T.mnemonic-bg, stroke: 0.5pt + T.mnemonic-border, inset: (x: 2mm, y: 0.9mm))[#text(font: F-LT-DB, size: 8.8pt)[辨析相似概念]]
        #box(fill: T.mnemonic-bg, stroke: 0.5pt + T.mnemonic-border, inset: (x: 2mm, y: 0.9mm))[#text(font: F-LT-DB, size: 8.8pt)[材料有边界]]
      ]
      #v(0.55em)
      #text(font: F-LT-M, size: 7pt, fill: T.muted)[灵魂三问]
      #v(0.22em)
      #set enum(numbering: n => [#text(fill: T.accent)[#n.]], indent: 0em, body-indent: 1.1em, spacing: 0.9em)
      + 为什么“分块刷完”不等于“考试时会选方法”？
      + 交错练习在什么材料上更可能有效？
      + 如果混合后正确率骤降，是坏事吗？
    ]
    #block(width: 100%, fill: T.mnemonic-bg, stroke: 0.5pt + T.mnemonic-border, inset: 2.3mm)[
      #text(font: F-LT-DB, size: 7pt, fill: T.gold-dark)[锚定案例 · 只给情境]
      #v(0.32em)
      #set par(justify: true, leading: 0.9em)
      #text(font: F-YIKAI, size: 8.9pt)[甲同学按章节刷完 A 章 10 题再刷 B 章 10 题，刷题时正确率很高；一周后混合考试，却分不清该用 A 还是 B。请判断缺了什么，并设计一个更合适的练习顺序。]
    ]
  ]
], tag: "先想再看")

#trap-box([
  把交错练习当“随机出题/多刷综合卷”：关键是跨章混合且不提示章节，训练辨别线索。
  以为对所有言语材料都稳定有效：效果受材料相似性与阅读负担影响；先 5 题小样本探测。
  把“混合后正确率下降”当失败：短期更吃力但可能促进辨析；要看错误是否来自概念区分，而不是题干歧义。
], title: "易错陷阱", note: "随机出题、对所有材料都有效、怕短期下降")

// 每块分两页：骨架 + 易错陷阱 / 闭卷自测 + 判定与不过分支，换页不截断题目
#pagebreak()
#quiz-section(questions: (
  (
    type: "简答",
    stem: [写出交错练习的 3 个核心要点。],
    answer: [① 不同章节/题型混合安排；② 不提示章节或方法；③ 训练辨别与选择策略，但效果受材料类型影响。],
    points: ([不同章节/题型混合], [不提示章节或方法], [训练辨别选择；效果受材料影响]),
    analysis: [把交错说成“随机出题”或“多刷综合卷”都不准确。],
  ),
  (
    type: "案例判断",
    stem: [用锚定案例判断：甲的问题是什么？怎么改？],
    answer: [甲的问题是分块练习时不需要自己判断用 A 还是 B；改法是把 A、B 题混排，题面不标章节。若材料属于言语类，先做小样本测试，效果不好就退回同章变式。],
    points: ([分块刷题缺少“先判断用哪个”], [A/B 题混排且不标章节], [言语类先小样本，不行退回同章]),
    analysis: [只答“多做综合题”没有指出“不提示章节”与“辨析选择”。],
  ),
  (
    type: "因果链填空",
    stem: [补全：因为分块练习时 ＿＿＿＿ → 所以考试混合时 ＿＿＿＿ → 因此交错练习要 ＿＿＿＿。],
    answer: [因为分块练习时不需要先判断该用哪种方法 → 所以考试混合时需要自己选择，容易错配 → 因此交错练习要在混合题中训练辨别线索。],
    points: ([分块时不需要判断方法], [混合时需要自己选择，容易错配], [在混合题中训练辨别线索]),
    analysis: [断点常在第二步：没有说明“选择/辨别”才是被训练的能力。],
  ),
  (
    type: "为什么",
    stem: [为什么交错练习对某些言语材料可能失效？请给出一个条件。],
    answer: [交错效果取决于材料：如果言语材料阅读负担重、题干容易歧义，切换章节增加的是理解成本而不是概念辨析，收益就可能消失。这时先退回同章变式。],
    points: ([阅读负担/背景要求高，切换增加理解成本], [效果取决于材料相似性与任务类型], [错误来自题干歧义时退回同章变式]),
    analysis: [只说“文科不适合”是标签化；要给出条件。],
  ),
))

#block(breakable: false)[
#criteria-row(
  [要点遗漏 0–1；案例指出“不提示章节 + 训练选择”；因果链完整；confidence ≥3。],
  [要点遗漏 0–1 且案例匹配，但漏材料边界或因果链需提示，或 confidence ≤2。],
  [核心要点遗漏 ≥2；或认为“交错=随机出题/刷综合卷”；或认为对所有材料都稳定有效。],
)
#patch-box([不过分支], [
  *最小补丁：* 只补“交错训练的是先辨别、再选方法；效果受材料影响”，用 A/B 混排小样本做 3 题。
  *平行题：* 换“按题型刷完再换”的情境，判断并重排。
  *连续两次不过：* 降级为同章内“题型交错”，暂不做跨章。
])
]

// ---------- 分块 04 ----------
#pagebreak()
#_bm(1, "04 自我解释")
#opener(
  "CHAPTER 04", "BLOCK 04 · SELF-EXPLANATION", "04 自我解释",
  sub: [核心：看例子/解析时，自己生成“为什么”的解释，再对照找断点；不是只阅读现成答案。本块为单源结论，标 [单源]。],
  chips: ("建议 20 分钟", "[课件 §4]", "[划重点]", "单源已核实"),
)
#card([骨架与锚定案例], [
  #grid(columns: (1fr, 1fr), column-gutter: 3mm)[
    #block(width: 100%)[
      #text(font: F-LT-R, size: 7pt, fill: T.muted)[骨架 · 不展开]
      #v(0.28em)
      #grid(columns: (auto, auto, auto, auto), column-gutter: 1.5mm, row-gutter: 0.8mm)[
        #box(fill: T.mnemonic-bg, stroke: 0.5pt + T.mnemonic-border, inset: (x: 2mm, y: 0.9mm))[#text(font: F-LT-DB, size: 8.8pt)[用自己的话]]
        #box(fill: T.mnemonic-bg, stroke: 0.5pt + T.mnemonic-border, inset: (x: 2mm, y: 0.9mm))[#text(font: F-LT-DB, size: 8.8pt)[补因果链]]
        #box(fill: T.mnemonic-bg, stroke: 0.5pt + T.mnemonic-border, inset: (x: 2mm, y: 0.9mm))[#text(font: F-LT-DB, size: 8.8pt)[找断点]]
        #box(fill: T.mnemonic-bg, stroke: 0.5pt + T.mnemonic-border, inset: (x: 2mm, y: 0.9mm))[#text(font: F-LT-DB, size: 8.8pt)[不先看范文]]
      ]
      #v(0.55em)
      #text(font: F-LT-M, size: 7pt, fill: T.muted)[灵魂三问]
      #v(0.22em)
      #set enum(numbering: n => [#text(fill: T.accent)[#n.]], indent: 0em, body-indent: 1.1em, spacing: 0.9em)
      + 为什么“能复述步骤”不等于“能解释为什么”？
      + 自我解释在前，还是看完范文后？
      + 一个 5 分钟的自我解释动作长什么样？
    ]
    #block(width: 100%, fill: T.mnemonic-bg, stroke: 0.5pt + T.mnemonic-border, inset: 2.3mm)[
      #text(font: F-LT-DB, size: 7pt, fill: T.gold-dark)[锚定案例 · 只给情境]
      #v(0.32em)
      #set par(justify: true, leading: 0.9em)
      #text(font: F-YIKAI, size: 8.9pt)[一位同学看完例题解析后点头说“懂了”，合上资料却写不出第二步为什么成立。请判断：他缺的是哪类生成？给一个 5 分钟的补救动作。]
    ]
  ]
], tag: "先想再看")

#trap-box([
  把“看懂解析”当“已经掌握”：阅读现成解释不需要生成，容易造成理解错觉。
  把“复述步骤”当“解释因果”：复述是记住顺序，解释要说明每一步为什么成立、在什么条件下成立。
  把自我解释放到最后：先自己生成，再对照范文找第一个断点；反过来效果大打折扣。
], title: "易错陷阱", note: "看懂=掌握、复述=解释、先看范文")

// 每块分两页：骨架 + 易错陷阱 / 闭卷自测 + 判定与不过分支，换页不截断题目
#pagebreak()
#quiz-section(questions: (
  (
    type: "简答",
    stem: [写出自我解释的 3 个核心要点。],
    answer: [① 自己生成解释，不只阅读；② 解释“为什么”和因果机制；③ 找断点并用反馈修正。],
    points: ([自己生成解释，不只阅读], [解释“为什么”与因果机制], [找断点并用反馈修正]),
    analysis: [只写“多想为什么”不够，要说出“生成 + 找断点”。],
  ),
  (
    type: "案例判断",
    stem: [用锚定案例判断：缺了什么？给一个 5 分钟动作。],
    answer: [缺的是自我解释：他只是在读现成解析。动作：合上解析，用 5 分钟写下“为什么第二步成立”，再对照原文找第一个断点并修正。],
    points: ([缺的是生成性解释/自我解释，不是没背熟], [合上解析，自己补“为什么”], [对照原文找第一个断点]),
    analysis: [把“点头懂了”当作已经掌握，判未抓住“生成”的缺口。],
  ),
  (
    type: "因果链填空",
    stem: [补全：因为只看解析时 ＿＿＿＿ → 所以学习者 ＿＿＿＿ → 因此更稳妥的做法是 ＿＿＿＿。],
    answer: [因为只看解析时信息是现成的、不需要生成 → 所以容易产生“已经理解”的错觉 → 因此更稳妥的做法是先自己解释，再对照原文找断点。],
    points: ([信息现成，不需要生成], [容易产生理解错觉], [先自己解释，再对照找断点]),
    analysis: [断点常在第二步：漏掉“理解错觉”这个机制。],
  ),
  (
    type: "为什么",
    stem: [为什么“能复述步骤”不等于“能解释为什么”？],
    answer: [复述只说明记住了顺序；解释要说明每一步为什么成立、在什么条件下成立。换新情境时，靠的是因果结构，而不是步骤顺序。],
    points: ([复述是提取步骤，不一定连接因果], [解释需要条件/机制], [新情境迁移依赖因果结构]),
    analysis: [只写“因为没理解”是循环解释；要说出复述与解释的差别。],
  ),
))

#block(breakable: false)[
#criteria-row(
  [要点遗漏 0–1；案例指出“缺生成、不是缺背诵”；因果链完整；confidence ≥3。],
  [要点遗漏 0–1 且案例匹配，但因果链第 2 步需提示，或漏“找断点”，或 confidence ≤2。],
  [核心要点遗漏 ≥2；或认为“看懂解析=已经掌握”；或把复述步骤当解释因果。],
)
#patch-box([不过分支], [
  *最小补丁：* 只补“生成 vs 阅读”的差别；用锚定案例当场做一次 5 分钟因果补全。
  *平行题：* 换“看老师演示就以为会了”的情境，写 2 步因果链。
  *连续两次不过：* 只保留“先自己解释一句，再对照”的极小动作。
])
]

// ---------- 主观题 ----------
#pagebreak()
#_bm(1, "主观题：采分点与三段式")
#opener(
  "主观题", "SUBJECTIVE · SCORING POINTS + FRAMEWORK", "主观题：先搭三段式，再填采分点",
  sub: [主观题不是“多写就多得”。先看采分点，再用“界定 → 机制 → 条件/案例落点”的三段式把点挂上去；不写空话。],
  chips: ("采分点", "三段式框架", "案例落点"),
)

#card([例题], [
  #text(font: F-YIKAI, size: 9.8pt)[*题目：* 用提取练习与间隔调度，说明为什么“连续重读三小时”不如“分三次、每次先提取再核对”。（12 分）]
], tag: "先自己写 3 分钟")

#subhead("采分点（答案区，先遮住）", note: "按点给分，不按字数")
#data-table(
  columns: (10mm, 1fr, 22mm),
  header: ([序], [采分点], [归属]),
  rows: (
    ([1], [提取优先于重读：合上资料主动回忆/作答，再核对。], [提取练习]),
    ([2], [提取需要付出努力；熟悉感不等于可提取。], [提取练习]),
    ([3], [提取后用反馈纠正错误，再进入下一次提取。], [提取练习]),
    ([4], [分散到多次通常优于一次集中；间隔要与保持期匹配。], [间隔调度]),
    ([5], [间隔中的练习应包含提取；只分散、仍重读，效果有限。], [间隔调度 × 提取]),
    ([6], [间隔由自测结果与信心调节，不固定天数。], [间隔调度]),
    ([7], [案例落点：把“连读三小时”与“分三次先提取再核对”对应到上述机制。], [案例匹配]),
  ),
  size: 8.4pt,
)

#subhead("三段式框架", note: "正方形步骤号；每一段先写一句骨架，再填采分点")
#grid(columns: (7mm, 1fr), column-gutter: 2mm, row-gutter: 2.2mm,
  box(fill: T.accent, inset: (x: 1.6mm, y: 0.9mm))[#text(font: F-LT-B, size: 8.6pt, fill: white)[1]],
  block(width: 100%, fill: T.panel, stroke: 0.5pt + T.line, inset: 2.2mm)[
    #set text(font: F-FANG)
    *界定：* 先给两个概念各一句定义：提取练习 = ＿＿＿＿；间隔调度 = ＿＿＿＿。不先写“我觉得”。
  ],
  box(fill: T.accent, inset: (x: 1.6mm, y: 0.9mm))[#text(font: F-LT-B, size: 8.6pt, fill: white)[2]],
  block(width: 100%, fill: T.panel, stroke: 0.5pt + T.line, inset: 2.2mm)[
    #set text(font: F-FANG)
    *机制：* 因为连续重读时 ＿＿＿＿ → 所以熟悉感 ＿＿＿＿、提取通路 ＿＿＿＿；分散后每次需要 ＿＿＿＿ → 因此长期保持 ＿＿＿＿。至少写出“努力提取”与“间隔匹配保持期”两条。
  ],
  box(fill: T.accent, inset: (x: 1.6mm, y: 0.9mm))[#text(font: F-LT-B, size: 8.6pt, fill: white)[3]],
  block(width: 100%, fill: T.panel, stroke: 0.5pt + T.line, inset: 2.2mm)[
    #set text(font: F-FANG)
    *条件与案例：* 不是“任何分散都更好”：若三次都只是重读，仍缺提取；间隔也不是越长越好，要匹配保持期。把案例中的“三小时”和“三次”分别对应到机制。
  ],
)

#card([参考答案（骨架版，不逐字背）], [
  #set text(font: F-NEW-SONG)
  连续重读三小时属于集中重读：答案一直在眼前，带来熟悉感，但没有训练在无资料时主动提取。分散成三次、每次先提取再核对，一方面让每次练习都需要努力重建，另一方面用反馈纠正错误；同时，间隔让部分遗忘发生，下一次提取需要更多努力，且间隔与保持期匹配。若三次仍只是重读，则分散本身不补提取缺口；间隔也非越长越好，需由自测结果调节。案例中的“三小时”对应集中重读，“三次”对应分散 + 提取 + 反馈。
], tag: "对照用")

#trap-box([
  只答“分散更好”不解释机制：没有“努力提取/间隔匹配”的因果链，最多给到一半分。
  把间隔说成固定天数：与“由自测与信心调节”冲突。
  案例与理论错配：把“连续重读”归因于“间隔不够”，漏掉“缺少提取”这个主因。
], title: "主观题易错陷阱", note: "先看采分点，再写骨架")

// ---------- 交错小样本 ----------
#pagebreak()
#_bm(1, "交错小样本")
#opener(
  "交错", "INTERLEAVING · 5-ITEM PROBE", "5 题跨章小样本（不提示章节）",
  sub: [规则：合上资料、限时 8 分钟；题面故意不标章节。先做完再核对答案。答对 ≥3/5、覆盖两章、用时 ≤1.5 倍限时，才算“卡但能过”，可扩大到 8–10 题；否则退回同章变式。],
  chips: ("5 题", "限时 8 分钟", "不提示章节", "答案印题下"),
)

#quiz-section(title: "小样本（答案印题下，先遮盖）", note: "错题映射回块 ID；不回填整张卷子的总分", questions: (
  (
    type: "案例判断",
    stem: [某同学每天把同一章连续读三遍，考前觉得“很熟”，一周后却回忆不出要点。请指出最可能缺失的练习环节，并给一个不超过 10 分钟的替代动作。],
    answer: [缺提取练习。替代：合上资料用 5 分钟回忆并写要点 → 打开资料核对 → 漏点再闭卷回忆一次。],
    points: ([缺提取，不是阅读遍数], [先回忆再核对], [含反馈纠正]),
    analysis: [映射 b1-retrieval；若答“间隔不够”判错配。],
  ),
  (
    type: "案例判断",
    stem: [另一位同学把同一主题分成三次、每次间隔一段再练，但每次只是重读。他的安排体现了哪个原则？还缺什么？为什么？],
    answer: [体现分散练习；缺提取练习与反馈。因为只分散、不提取，仍然没有训练无资料时的主动重建。],
    points: ([体现分散], [缺提取与反馈], [解释“只分散不提取”仍不够]),
    analysis: [映射 b2-spacing；只答“间隔好”得一半。],
  ),
  (
    type: "简答",
    stem: [以下两种安排：① AAA-BBB-CCC；② ABC-ABC-ABC。哪一种更可能促进概念辨析？在什么材料条件下，这种优势可能消失？],
    answer: [② 更可能促进辨析，因为跨章混合且不提示章节。若言语材料阅读负担重、题干易歧义，切换增加的是理解成本而非概念辨析，优势可能消失；此时先退回同章变式。],
    points: ([选 ② 并说出混合/不提示], [效果受材料类型影响], [退回同章变式的条件]),
    analysis: [映射 b3-interleaving；说“对所有材料都有效”判错。],
  ),
  (
    type: "因果链填空",
    stem: [补全：因为只看解析时 ＿＿＿＿ → 所以学习者 ＿＿＿＿ → 因此更稳妥的做法是 ＿＿＿＿。],
    answer: [信息现成、不需要生成 → 容易产生“已经理解”的错觉 → 先自己解释，再对照找断点。],
    points: ([信息现成，不需生成], [理解错觉], [先解释再对照]),
    analysis: [映射 b4-self-explanation；断在“理解错觉”说明机制没连上。],
  ),
  (
    type: "为什么",
    stem: [为什么“读三遍感觉熟”不能替代“合上书能说出核心要点”？],
    answer: [熟悉感来自答案在眼前；考试/应用要求在无资料时主动提取。重读没有训练提取通路，也没有反馈纠正。],
    points: ([熟悉感≠可提取], [考试要求无资料提取], [重读缺提取与反馈]),
    analysis: [映射 b1-retrieval + b4-self-explanation；只写“会忘”不够。],
  ),
))

#card([判定与处理（不写总分）], [
  #set text(font: F-FANG)
  #grid(columns: (1fr, 1fr, 1fr), column-gutter: 2mm,
    block(width: 100%, fill: T.green-bg, stroke: 0.5pt + T.green-border, inset: 2mm)[*ready：* ≥3/5、覆盖 2 章、用时 ≤12 分钟、错误集中在概念区分 → 扩大到 8–10 题。],
    block(width: 100%, fill: T.mnemonic-bg, stroke: 0.5pt + T.mnemonic-border, inset: 2mm)[*fragile：* 正确率达标但超时/某章 0 正确 → 先做 1 组同章变式，再重测错题（换情境）。],
    block(width: 100%, fill: T.trap-bg, stroke: 0.5pt + T.trap-border, inset: 2mm)[*not ready：* 少于 3/5，或错误主要来自题干理解/术语混淆 → 退回同章变式 1–2 个循环。],
  )
], tag: "小样本判定")

// ---------- 30 秒速查单页 ----------
#pagebreak()
#_bm(1, "30 秒速查单页")
#opener(
  "速查", "30-SECOND QUICK SHEET", "30 秒速查单页",
  sub: [考前最后 30 分钟只看这一页；先盖住右侧解释，只看左侧关键词，能说出“机制 + 条件”才算过。],
  chips: ("一页速查", "红黄绿回补", "不写总分"),
)

#grid(
  columns: (1fr, 1fr), column-gutter: 3.5mm, row-gutter: 4.5mm,
  block(width: 100%, fill: T.card, stroke: 0.6pt + T.line, inset: 2.6mm)[
    #badge("01 提取", kind: "must")#h(0.4em)#text(font: F-LT-KAN, size: 7pt, fill: T.muted)[RETRIEVAL]
    #v(0.5em)
    #text(font: F-BOYA, size: 13pt)[先回忆，再核对]
    #v(0.4em)
    #text(font: F-BODY, size: 8.6pt)[*一句：* 合上资料主动提取，错了用反馈纠正，再提取。]#linebreak()
    #text(font: F-KAI, size: 8.6pt)[*别混：* 重读 ≠ 提取；熟悉感 ≠ 可提取。]
  ],
  block(width: 100%, fill: T.card, stroke: 0.6pt + T.line, inset: 2.6mm)[
    #badge("02 间隔", kind: "blue")#h(0.4em)#text(font: F-LT-KAN, size: 7pt, fill: T.muted)[SPACING]
    #v(0.5em)
    #text(font: F-BOYA, size: 13pt)[分散 × 匹配保持期]
    #v(0.4em)
    #text(font: F-BODY, size: 8.6pt)[*一句：* 分多次练，间隔与考试时间匹配，由自测与信心调节。]#linebreak()
    #text(font: F-KAI, size: 8.6pt)[*别混：* 不是固定天数；只分散不提取仍不够。]
  ],
  block(width: 100%, fill: T.card, stroke: 0.6pt + T.line, inset: 2.6mm)[
    #badge("03 交错", kind: "must")#h(0.4em)#text(font: F-LT-KAN, size: 7pt, fill: T.muted)[INTERLEAVING]
    #v(0.5em)
    #text(font: F-BOYA, size: 13pt)[跨章混，不提示]
    #v(0.4em)
    #text(font: F-BODY, size: 8.6pt)[*一句：* 混合不同章节、题面不标章节，训练先辨别再选方法。]#linebreak()
    #text(font: F-KAI, size: 8.6pt)[*别混：* 随机出题 ≠ 交错；言语材料先小样本。]
  ],
  block(width: 100%, fill: T.card, stroke: 0.6pt + T.line, inset: 2.6mm)[
    #badge("04 自释", kind: "green")#h(0.4em)#text(font: F-LT-KAN, size: 7pt, fill: T.muted)[SELF-EXPLANATION]
    #v(0.5em)
    #text(font: F-BOYA, size: 13pt)[补因果，找断点]
    #v(0.4em)
    #text(font: F-BODY, size: 8.6pt)[*一句：* 看例子时自己补“为什么”，再对照找第一个断点。]#linebreak()
    #text(font: F-KAI, size: 8.6pt)[*别混：* 看懂解析 ≠ 掌握；复述步骤 ≠ 解释因果。]
  ],
)

#v(1em)
#subhead("最后 30 分钟：只回补仍不稳的块", note: "红 → 黄 → 绿；绿色只在交错里抽测")
#data-table(
  columns: (8mm, 1fr, 44mm, 35mm),
  header: ([序], [块], [自评（涂/勾）], [一句话错因 / 回补动作]),
  rows: (
    ([1], [b1-retrieval 提取练习], [□ 绿　□ 黄　□ 红], [ ]),
    ([2], [b2-spacing 间隔调度], [□ 绿　□ 黄　□ 红], [ ]),
    ([3], [b3-interleaving 交错练习], [□ 绿　□ 黄　□ 红], [ ]),
    ([4], [b4-self-explanation 自我解释], [□ 绿　□ 黄　□ 红], [ ]),
  ),
  size: 8.6pt,
)

#v(0.8em)
#trap-box([
  *红（漏 ≥2 点 / 案例错配）：* 先做最小补丁 + 平行题；连续两次不过就降级（拆小块 / 换具体案例 / 退先修）。
  *黄（卡但能过）：* 先做 1 道平行题；过了升级为绿，不过按红处理。
  *绿（不提示仍能全对）：* 换题型抽 1 题；通过则拉长间隔，不再加量刷同类题。
], title: "回补规则", note: "只回补不稳的块，不从头再读")

#v(0.6em)
#text(size: 7.8pt, fill: T.muted)[说明：本页为只读速查页，不承担交互。答案与采分点只来自 multi-source / single-source；原文存疑（unverified / disputed）不计分、不进正确率分母。示例数据均为虚构；文献书目已用 Crossref 核对 DOI，效应量口径见 SKILL.md。]
