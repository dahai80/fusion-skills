---
name: huawei-onepage-report
description: 华为红灰风格单页结果报告（A4 宽，长度 1～2 倍 A4；HTML → 单页 PDF + PNG）。用户要“总结报告”“汇报”“一页纸”“结果页”“调优结果”“PDF 报告”，或要对已完成工作出一份可发给别人看的结果时使用；默认不做多页 PDF，也不做 PPT。另含“技术讲解 PDF”多页版式，仅在用户明确要讲解/解释类 PDF 时使用。
---

# 华为风格一页纸报告

本文件单独即可使用。同目录有 `assets/onepage-template.html` 时以它为底稿复制改写（底稿是虚构的示例数据：7B 模型 GRPO 训练两轮调优对比，只演示版式，写报告时全部换成本次实测数据）；没有就用文末「内嵌底稿骨架」起稿。不从空白页自创版式。

## 默认交付

“总结报告 / 汇报”= 一页、不分页，不是多页 PDF，不是 PPTX。用户当次明确要别的形式时以当次为准。

页面长度：宽固定 A4（210mm）；内容放得下就是标准 A4，放不下时页面向下加长，**最长 2 倍 A4（594mm）**，仍是单页 PDF。不为凑长度加内容，重复信息照样先删。

## 版式（照底稿，不自创骨架）

自上而下：
1. 标题（结论式）+ 右上状态标签
2. 范围 / 对比对象 / 统计口径（meta 两列）
3. 红底白字论点条：一句话讲清改了什么、关键数字从多少到多少
4. 四个指标卡（大红数字 + 前后对比）
5. 表 1 关键数据对比：**本轮/改造后列红字浅红底**（`td.cur`）
6. 表 2 措施与效果：编号红字、效果列加粗红数
7. 细项分析：内联 SVG 图，旧=灰线、新=红线，图注“图 N　…”
8. 结论 / 下一步框（红色左边框）
9. 页脚：报告名 · 日期 ｜ 数据来源

配色只用底稿 `:root` 里的红灰：`--red #c7000b`、`--redbg #fbe9ea`、`--panel #f2f2f2`、`--ink`、`--muted`、`--soft`。直角细线，无阴影、圆角彩卡、动画。

## 内容规则

通用（所有一页纸）：

- **同一指标只出现一次**：顶部卡片有了，细项图就不再画。
- 没有实测数据的指标不用推算值硬画，先问用户。
- 必要的补充信息放图注或表内；不写“说明/补充”类填充句；语言跟随用户，时间写明时区。

调优结果类（训练、推理调优的结果汇报）：

- 对比对象是**上一次正式数据**，写清口径；单次运行不算结论。
- **内部目标值不进报告**，“未达项”也不写。
- 措施命名突出**泛化性**（如“对比去重”“均衡分卡”），原理写通用机制，不写本数据集的特定数字。
- 训练类写清**加权吞吐口径**（全程 token ÷ 卡数 ÷ 全程耗时）；其他主题选对应指标，不机械套 MFU。

## 小范围创新（每次使用都做）

- **骨架保持稳定**：上面的版式顺序、红灰配色、字号层级、直角细线和内容规则不动，不整体换风格。
- **每次挑 1～2 处做小范围创新**，例如：新的图形表达（拆解图、示意图、流程图）、指标卡或表格的新变体（验收列、勾选清单）、论点条/图注的新写法、新的信息组织方式。
- 交付时在回复里点明“这次试了什么”，请用户看效果；交付后把本次试的点追加到下方“试用中”，一行写清日期、成品位置、试了什么。
- 用户满意 → 移到“已认可”，以后保留并在此基础上继续创新；用户不满意 → 撤回，记进“不再用”；用户未表态 → 留在“试用中”，下次换别的点试，不重复同一项。

可借鉴的变体（来自实际使用）：
- 操作指南类：表 1 换成步骤表，末列“看到这个就成了”用浅红底做验收列；“✗ 别做”清单框；开工前 ☐ 勾选清单；网址或命令拆解图（大号等宽文本 + 下方括号标注各段来源）。
- 架构 / 拓扑类：红色画主链、灰色画回传线；内容多时把两类链路拆成两张图。
- 客户 / 名单类：表 1 换成分档名单（A/B/C 分组行，A 档浅红底），加一列 ●○ 信号点；“机会矩阵”散点图，目标象限浅红底，图名标注“定性判断”；明细放附表。
- 研究设计类：表 1 换成综述定位表，末行“本文”浅红底；2×2 实验矩阵，每格写假设，目标格红框浅红底；折线用浅红色带标出问题期、红虚线标出干预时间点。
- 多页成组（汇总页 + 每对象一页）：每页同一结构，用 flex 加 `space-between` 撑满 A4，避免底部空白。

已认可：（暂无）

试用中：（暂无）

不再用：（暂无）

## 渲染与验收

同目录有 `scripts/render-onepage.sh`（macOS + Google Chrome；Chrome 不在默认位置时用环境变量 `CHROME` 指定）时：

```bash
bash scripts/render-onepage.sh 输入.html 新输出目录   # 量内容高度，按 297～594mm 打印单页 PDF，出 2 倍清晰度 p1.png；输出目录必须不存在
```

其他机器用 Playwright（`pip install playwright && playwright install chromium`，已装则跳过）：

```python
# python3 render.py 输入.html 输出目录   → report.pdf + p1.png
import sys, math, pathlib
from playwright.sync_api import sync_playwright
src, out = pathlib.Path(sys.argv[1]).resolve(), pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=False)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 794, 'height': 1123}, device_scale_factor=2)
    pg.goto(src.as_uri()); pg.emulate_media(media='print'); pg.wait_for_timeout(800)
    px = pg.evaluate("()=>{const e=document.querySelector('.page');e.style.minHeight='0';e.style.height='auto';return e.scrollHeight}")
    mm = max(297, math.ceil(px * 25.4 / 96) + 1)
    if mm > 594: sys.exit(f'内容需要 {mm}mm，超过 2 倍 A4：先删重复信息、压缩图高，字号不低于 7pt')
    pg.add_style_tag(content=f'@page{{size:210mm {mm}mm;margin:0}}.page{{height:{mm}mm!important}}')
    pg.pdf(path=str(out / 'report.pdf'), width='210mm', height=f'{mm}mm', print_background=True)
    pg.locator('.page').screenshot(path=str(out / 'p1.png')); b.close()
print(f'页高 {mm}mm，A4 的 {mm/297:.2f} 倍')
```


HTML 主容器须为 `.page`。验收：PDF 确实 1 页；看 p1.png，关键数字清楚、无裁切、无孤字换行、页脚不被挤压。超长时先删重复信息、压缩图高，不缩字号到 7pt 以下。

交付：PDF 和 PNG 放到用户约定的交付目录（没有约定就放桌面），文件名用中文标题加日期；源 HTML 和渲染目录留在本次任务目录。回复里给绝对路径。

## 技术讲解 PDF（仅用户要“讲解/解释”时）

多页讲解用 `assets/explainer-template.html`（示例内容为虚构数字；没有就按下述结构起稿）：标题 + 数据截止时间 → 摘要框 → 一、二、三分节（先机制，再图，再数据表）→ 一句话总结框。图为 680 宽 viewBox 内联 SVG，图注“图 N　…”。配色以红灰为主，和一页纸一致；模板里的含义色（紫=处理，青=正常/结果好，橙=问题路径，琥珀=标记，灰=中性）在一张图要区分三类以上路径时用。渲染：有 `scripts/render.sh` 时 `bash scripts/render.sh in.html out.pdf [预览目录]`（逐页出 PNG 需 macOS 的 Swift/PDFKit）；否则用上面的 Playwright 去掉单页量高、按 A4 分页打印。逐页看 PNG 后再交付。

## 内嵌底稿骨架（没有 assets/onepage-template.html 时用）

样式取自已定稿底稿，类名不改；只替换文字、数字和图。

```html
<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><title>结论式标题</title><style>
@page{size:A4;margin:0}
:root{--ink:#1d1d1a;--muted:#666;--soft:#c5c5c5;--panel:#f2f2f2;--red:#c7000b;--redbg:#fbe9ea}
*{box-sizing:border-box}html,body{margin:0;padding:0}
body{font-family:Arial,"Microsoft YaHei","PingFang SC","Noto Sans SC",sans-serif;color:var(--ink);font-size:8.6pt;line-height:1.42;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:210mm;min-height:297mm;padding:8mm 14mm 10mm;position:relative;overflow:hidden}
.top{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:.8pt solid var(--ink);padding-bottom:1.6mm;margin-bottom:1.8mm}
h1{font-size:17pt;line-height:1.2;margin:0;font-weight:700}
.tag{font-size:7.8pt;color:var(--muted);white-space:nowrap;text-align:right}.tag b{color:var(--red)}
.meta{display:grid;grid-template-columns:auto 1fr;gap:.3mm 7pt;font-size:7.6pt;color:var(--muted);margin:0 0 2mm}.meta b{color:var(--ink);white-space:nowrap}
h3{font-size:9.6pt;margin:2.3mm 0 1.1mm;padding-left:7pt;border-left:3pt solid var(--red)}h3 span{font-weight:400;color:var(--muted);font-size:7.8pt;margin-left:6pt}
.thesis{background:var(--red);color:#fff;padding:4.5pt 9pt;font-size:9.3pt;font-weight:700;margin:0 0 2mm}
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:6pt}.kpi{background:var(--panel);padding:2.6pt 8pt}
.kpi .l{font-size:7.9pt}.kpi .v{font-size:15pt;font-weight:700;color:var(--red);line-height:1.2}.kpi .v small{font-size:8.8pt;font-weight:400;color:var(--ink);margin-left:2pt}.kpi .d{font-size:7.7pt}
table{border-collapse:collapse;width:100%;font-size:7.9pt;line-height:1.3}
th,td{border-bottom:.5pt solid var(--muted);padding:1.15pt 4.5pt;text-align:left;vertical-align:top}
thead th{border-top:.8pt solid var(--ink);border-bottom:.8pt solid var(--ink)}
td.n,th.n{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}td.k{font-weight:700}
td.cur,th.cur{background:var(--redbg);color:var(--red);font-weight:700}
td.no{font-weight:700;color:var(--red)}td.eff b{color:var(--red);font-size:9.4pt}
.cap{font-size:7.2pt;color:var(--muted);margin:.7mm 0 0}.cap b{color:var(--ink)}
.two{display:grid;grid-template-columns:1.1fr 1fr;gap:12pt;align-items:start}
.sum{border:.8pt solid var(--ink);border-left:4pt solid var(--red);padding:4pt 9pt;font-size:8.1pt;margin-top:2mm}.sum b.h{color:var(--red);margin-right:3pt}
.foot{position:absolute;left:14mm;right:14mm;bottom:6mm;display:flex;justify-content:space-between;font-size:7.4pt;color:var(--muted);border-top:.5pt solid var(--soft);padding-top:3pt}
svg{display:block;width:100%;height:auto}svg text{font-family:Arial,"Microsoft YaHei",sans-serif;fill:#1d1d1a}
</style></head><body><section class="page">
<div class="top"><h1>结论式标题：对象 + 变化 + 关键数字</h1><div class="tag">报告日期 YYYY-MM-DD<br>状态：<b>一句话状态</b></div></div>
<div class="meta"><b>范围</b><span>…</span><b>对比对象</b><span>上一次正式数据，写清时间与条件</span><b>统计口径</b><span>…</span></div>
<div class="thesis">一句话：改了什么，关键数字从多少到多少。</div>
<div class="kpis"><div class="kpi"><div class="l">指标名</div><div class="v">7,400<small>单位</small></div><div class="d">上一次 3,100，提高到 2.4 倍</div></div><!-- 共 4 个 --></div>
<h3>关键数据对比<span>表 1　口径</span></h3>
<div class="two"><table><thead><tr><th>指标</th><th class="n">上一次</th><th class="n cur">本次</th><th>变化</th></tr></thead>
<tbody><tr><td class="k">…</td><td class="n">…</td><td class="n cur">…</td><td>…</td></tr></tbody></table>
<div><svg viewBox="0 0 340 160"><!-- 旧 = 灰线 #999，新 = 红线 #c7000b --></svg><p class="cap"><b>图 1　图名。</b>一句读图结论。</p></div></div>
<h3>措施与效果<span>表 2</span></h3>
<table><thead><tr><th></th><th>措施</th><th>原理</th><th>实测效果</th></tr></thead>
<tbody><tr><td class="no">①</td><td class="k">泛化命名</td><td>通用机制</td><td class="eff"><b>前 → 后</b></td></tr></tbody></table>
<h3>细项分析<span>图 2</span></h3><svg viewBox="0 0 680 180"></svg><p class="cap"><b>图 2　…</b></p>
<div class="sum"><b class="h">结论</b>…<br><b class="h">下一步</b>(1) …；(2) …</div>
<div class="foot"><span>报告名 · 日期</span><span>数据来源：…</span></div>
</section></body></html>
```
