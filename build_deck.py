#!/usr/bin/env python3
import pathlib

HDS = pathlib.Path("/Users/qinhao/Documents/critical_thinking/html-deck-studio")
OUT_DIR = pathlib.Path("/Users/qinhao/Documents/critical_thinking/jensen-huang-case")

base_css = (HDS / "assets" / "deck-base.css").read_text(encoding="utf-8")
runtime_js = (HDS / "assets" / "deck-runtime.js").read_text(encoding="utf-8")

# Integrate the shared runtime with the separate audience window, live preview,
# and silky-smooth 3D spatial camera / View Transition connections across all slides.
for old, new in (
    ("const isPreview = qs.has('preview');",
     "const isPreview = qs.has('preview') || qs.get('view') === 'preview';"),
    ("&& !isPreview ? new BroadcastChannel(KEY)",
     "&& !isPreview && !qs.has('view') ? new BroadcastChannel(KEY)"),
    ("if (!wasActive) { el.classList.remove('played');",
     """if (document.body.classList.contains('no-trans')) {
        el.classList.add('played'); runCounts(el);
      } else if (!wasActive) { el.classList.remove('played');"""),
    ("if (low || isPreview)",
     "if (low || isPreview || document.body.classList.contains('audience-view'))"),
    ("if (on && !low) inst.start();", "if (on && !low && !isPreview) inst.start();"),
    ("if (!remote && chan) chan.postMessage({ t: 'go', i: cur, s: step }); }",
     """if (!remote && chan && !document.body.classList.contains('audience-view')) chan.postMessage({ t: 'go', i: cur, s: step });
  window.dispatchEvent(new Event('deckchange'));
}"""),
    ("if (e.data && e.data.t === 'go')", "if (!document.body.classList.contains('audience-view') && e.data && e.data.t === 'go')"),
    ("render(Math.min(start, N - 1), 0);",
     """if (qs.get('view') === 'audience') document.body.classList.add('audience-view', 'no-trans');
render(Math.min(start, N - 1), Number(qs.get('beat')) || 0);"""),
    ("get cur() { return cur; }, maxStep:", "get cur() { return cur; }, get step() { return step; }, maxStep:"),
):
    if old not in runtime_js:
        raise ValueError(f"Shared deck runtime changed: {old}")
    runtime_js = runtime_js.replace(old, new)

custom_css = """
/* ============================================================================
   本 deck 专属高定视觉系统：
   1. 和谐不刺眼的博物馆级纸墨配色（淡底深浓墨字 ≥11:1，深底暖象牙与古金字 ≥9:1）
   2. 全局加粗高辨识度衬线字体（正文 700 + 微描边增粗，标题 900）
   3. 纯色蒙版渐变淡入淡出配图系统（.scrim-backdrop & .masked-photo）
   4. 《The Last Boring Slide》空间镜头衔接、叙事星轨与动态破框/网络视觉机关
   ============================================================================ */
:root,
[data-theme="editorial-paper"],
[data-theme="swiss-ikb"],
[data-theme="night-signal"],
[data-theme="blueprint"],
[data-theme="mint-lab"] {
  --font-display: "Noto Serif SC", "Source Han Serif SC", "Songti SC", "STSong", "SimSun", Georgia, serif;
  --font-body: "Noto Serif SC", "Source Han Serif SC", "Songti SC", "STSong", "SimSun", Georgia, serif;
  --font-mono: "Noto Serif SC", "Source Han Serif SC", "Songti SC", "IBM Plex Mono", serif;
  --display-weight: 900;
  --body-weight: 700;
  --dur: 0.82s;
  --ease: cubic-bezier(0.19, 1, 0.22, 1);

  /* 浅色画布：温暖博物馆档案纸色，彻底消除刺眼白光；文字采用深浓墨色确保极致对比度 */
  --bg: #eee9df;
  --bg-2: #e4dfd4;
  --fg: #110e0b;
  --fg-2: #1f1a14;
  --line: #1c1813;
  --accent: #7a1306;
  --accent-ink: #fbf8f1;
  --gold: #663c02;
  --coral: #991b0b;
  --card-surface: #f7f4ed;
  --card-surface-alt: #ece7dc;
  --dark-box: #141311;
  --dark-ink: #f5f1e8;
  --dark-gold: #ebb956;
  --bordeaux-box: #23100e;
}
/* 纸面颗粒纹理只作极淡纸感，不向画面叠加任何灰色蒙版 */
.grain::after{opacity:.035 !important}
.inv.grain::after,[data-theme="night-signal"] .grain::after{opacity:.035 !important;mix-blend-mode:screen !important}
.gap-10{gap:10px}.gap-12{gap:12px}.gap-14{gap:14px}.gap-18{gap:18px}.gap-20{gap:20px}.gap-22{gap:22px}.gap-28{gap:28px}

/* 深色画布（.slide.inv）：柔和深黑曜石底 + 暖象牙浅字 + 古金/暖珊点缀（绝不刺眼，绝不用暗红压黑底） */
.slide.inv {
  --bg: #131210;
  --bg-2: #1c1a17;
  --fg: #f5f1e8;
  --fg-2: #e5dfd3;
  --line: #6e675b;
  --accent: #ebb956;
  --accent-ink: #110e0b;
  --gold: #f2c66d;
  --coral: #f07d62;
  --card-surface: #1b1916;
  --card-surface-alt: #24201c;
  background: var(--bg);
  color: var(--fg) !important;
}

/* 高光戏剧画布（.slide.hot）：摒弃刺眼的大红满屏，改用深邃高级的波尔多暗酒红 + 暖白与古金字 */
.slide.hot {
  --bg: #23100e;
  --bg-2: #2f1613;
  --fg: #f7f3eb;
  --fg-2: #eadfcd;
  --line: #8c5a4c;
  --accent: #f0c265;
  --accent-ink: #110e0b;
  --gold: #f5cc78;
  --coral: #f07d62;
  --card-surface: #2d1512;
  --card-surface-alt: #381b17;
  background: var(--bg);
  color: var(--fg) !important;
}

body, .slide, .slide p, .slide li, .slide td, .slide th, .slide blockquote, .slide figcaption, .slide span, .slide div {
  font-family: var(--font-body);
  font-weight: 700;
}

/* 全局字体加粗与衬线笔画强化（远距投屏依旧棱角分明） */
.t-hero, .t-xl, .t-lg, .t-md, h1, h2, h3, h4, th, .stat .n {
  font-weight: 900 !important;
  -webkit-text-stroke: 0.28px currentColor;
}
.lead, .body, .body-sm, .label, .chip, td, li, p, .quote .q {
  font-weight: 700 !important;
  -webkit-text-stroke: 0.16px currentColor;
}

.slide {
  padding: 86px 104px 66px;
  perspective: 1600px;
  transform-style: preserve-3d;
  transition:
    opacity 0.82s cubic-bezier(0.19, 1, 0.22, 1),
    transform 0.88s cubic-bezier(0.19, 1, 0.22, 1),
    filter 0.82s cubic-bezier(0.19, 1, 0.22, 1),
    clip-path 0.88s cubic-bezier(0.19, 1, 0.22, 1),
    visibility 0s linear 0.88s;
}
.slide.active {
  transition-delay: 0s;
  filter: none;
}

/* ===== 纯色蒙版渐变淡入淡出配图系统（.scrim-backdrop & .masked-photo） ===== */
.scrim-backdrop {
  position: absolute;
  inset: 0;
  z-index: 0;
  pointer-events: none;
  overflow: hidden;
  opacity: 0;
  transform: scale(1.07);
  transition: opacity 1.25s cubic-bezier(0.16, 1, 0.3, 1), transform 1.45s cubic-bezier(0.16, 1, 0.3, 1);
}
.slide.active .scrim-backdrop,
.slide.played .scrim-backdrop {
  opacity: 1;
  transform: scale(1);
}
.slide.past .scrim-backdrop,
.slide.future .scrim-backdrop {
  opacity: 0;
  transform: scale(1.05);
}
.scrim-backdrop img {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
  filter: saturate(0.82) contrast(1.06);
}
.scrim-backdrop.pos-right img {
  left: 32%;
  width: 68%;
}
.scrim-backdrop.pos-left img {
  left: 0;
  width: 58%;
}
/* 纯色多层渐变蒙版：将配图边缘无缝融化进当前幻灯片的纯色背景 var(--bg)，同时保留丰富的配图细节与层次 */
.scrim-backdrop::after {
  content: "";
  position: absolute;
  inset: 0;
  background:
    linear-gradient(90deg, var(--bg) 0%, var(--bg) 34%, color-mix(in srgb, var(--bg) 78%, transparent) 62%, color-mix(in srgb, var(--bg) 38%, transparent) 86%, color-mix(in srgb, var(--bg) 58%, transparent) 100%),
    linear-gradient(180deg, var(--bg) 0%, color-mix(in srgb, var(--bg) 22%, transparent) 18%, color-mix(in srgb, var(--bg) 22%, transparent) 82%, var(--bg) 100%);
}
.scrim-backdrop.pos-left::after {
  background:
    linear-gradient(270deg, var(--bg) 0%, var(--bg) 36%, color-mix(in srgb, var(--bg) 76%, transparent) 66%, color-mix(in srgb, var(--bg) 42%, transparent) 100%),
    linear-gradient(180deg, var(--bg) 0%, transparent 18%, transparent 82%, var(--bg) 100%);
}
.scrim-backdrop.ambient-full::after {
  background:
    radial-gradient(circle at 78% 46%, color-mix(in srgb, var(--bg) 48%, transparent) 0%, color-mix(in srgb, var(--bg) 84%, transparent) 58%, var(--bg) 92%),
    linear-gradient(180deg, var(--bg) 0%, transparent 16%, transparent 84%, var(--bg) 100%);
}

/* 前景蒙版配图框：四周带纯色渐变柔和消融 + 底部高对比实心图注牌 */
.media.masked-photo {
  position: relative;
  border: 1.5px solid color-mix(in srgb, var(--line) 45%, transparent);
  background: var(--bg);
  overflow: hidden;
  box-shadow: 0 20px 48px rgba(0, 0, 0, 0.16);
}
.media.masked-photo > img {
  transition: transform 1.3s cubic-bezier(0.16, 1, 0.3, 1), opacity 0.95s ease;
}
.slide:not(.played) .media.masked-photo > img {
  transform: scale(1.08);
  opacity: 0.15;
}
.slide.played .media.masked-photo > img {
  transform: scale(1);
  opacity: 1;
}
.media.masked-photo::after {
  content: "";
  position: absolute;
  inset: 0;
  pointer-events: none;
  z-index: 1;
  background:
    linear-gradient(180deg, color-mix(in srgb, var(--bg) 28%, transparent) 0%, transparent 22%, transparent 62%, color-mix(in srgb, var(--bg) 82%, transparent) 100%),
    linear-gradient(90deg, color-mix(in srgb, var(--bg) 32%, transparent) 0%, transparent 18%, transparent 84%, color-mix(in srgb, var(--bg) 24%, transparent) 100%);
}
/* 图注采用高对比度深色实心底牌，彻底杜绝浅底白字 1.33:1 低对比度问题 */
.media .cap {
  background: #12100d !important;
  color: #f6f2e9 !important;
  font: 700 18px/1.42 var(--font-body) !important;
  padding: 12px 18px !important;
  border-top: 1.5px solid #ebb956;
  z-index: 3;
}

/* 顶部社论报头栏 */
.masthead {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  padding-bottom: 14px;
  margin-bottom: 24px;
  border-bottom: 2.5px solid var(--line);
}
.masthead .kicker {
  font: 900 22px/1.25 var(--font-body);
  color: var(--accent);
  letter-spacing: 0.04em;
}
.slide.inv .masthead .kicker,
.slide.hot .masthead .kicker {
  color: var(--accent) !important;
}
.masthead .sec-tag {
  font: 700 20px/1.25 var(--font-body);
  color: var(--fg-2) !important;
  opacity: 1 !important;
}

/* 衬线字号与高对比颜色阶梯 */
.t-hero { font-size: 98px; line-height: 1.1; font-weight: 900; letter-spacing: -0.015em; color: var(--fg); }
.t-xl   { font-size: 68px; line-height: 1.16; font-weight: 900; color: var(--fg); }
.t-lg   { font-size: 48px; line-height: 1.22; font-weight: 900; color: var(--fg); }
.t-md   { font-size: 33px; line-height: 1.3;  font-weight: 900; color: var(--fg) !important; }
.lead   { font-size: 30px; line-height: 1.52; font-weight: 700; color: var(--fg) !important; }
.body   { font-size: 25px; line-height: 1.58; font-weight: 700; color: var(--fg) !important; }
.body-sm{ font-size: 24px; line-height: 1.54; font-weight: 700; color: var(--fg) !important; opacity: 1 !important; }
.label  { font: 800 19px/1.35 var(--font-body); color: var(--fg-2) !important; letter-spacing: 0.02em; opacity: 1 !important; }

.accent { color: var(--accent) !important; }
.label-gold { color: var(--gold) !important; font-weight: 900 !important; opacity: 1 !important; }
.slide.inv .label-gold, .slide.hot .label-gold { color: #f2c66d !important; opacity: 1 !important; }

/* 正文内重点词高亮（与加粗正文拉开鲜明层次） */
.slide:not(.inv):not(.hot) :is(.body, .body-sm, td, li) b {
  color: #7d1507;
  font-weight: 900 !important;
  text-decoration: underline;
  text-decoration-color: rgba(143, 26, 11, 0.38);
  text-underline-offset: 4px;
}
.slide.inv :is(.body, .body-sm, td, li) b,
.slide.hot :is(.body, .body-sm, td, li) b,
.bento .cell.ink :is(.body, .body-sm, td, li) b {
  color: #f4c96b;
  font-weight: 900 !important;
}

mark.hl {
  background: linear-gradient(transparent 58%, color-mix(in srgb, var(--accent) 32%, transparent) 58%);
  color: inherit;
  padding: 0 0.1em;
  font-weight: 900;
}

/* 卡片与便当格：彻底保证底色与文字对比度 ≥ 9:1 */
.ed-card {
  padding: 24px 28px;
  border: 2px solid var(--line);
  background: var(--card-surface);
  color: var(--fg) !important;
  display: flex;
  flex-direction: column;
  gap: 10px;
  position: relative;
  box-shadow: 6px 6px 0 color-mix(in srgb, var(--line) 18%, transparent);
}
.slide.alt .ed-card { background: var(--card-surface); }
.slide.inv .ed-card {
  background: #1b1916;
  border-color: #6e675b;
  color: #f5f1e8;
  box-shadow: 6px 6px 0 rgba(0, 0, 0, 0.45);
}
.slide.hot .ed-card {
  background: #2f1613;
  border-color: #a3705c;
  color: #f7f3eb;
}
.ed-card.accent-border {
  border-left: 9px solid var(--accent);
}

.bento .cell {
  background: var(--card-surface) !important;
  border: 2px solid var(--line);
  color: var(--fg) !important;
  padding: 26px 30px;
}
.slide.inv .bento .cell {
  background: #1b1916 !important;
  border-color: #6e675b;
  color: #f5f1e8 !important;
}
.slide .bento .cell.ink {
  background: #141311 !important;
  color: #f5f1e8 !important;
  border-color: #141311;
  --fg: #f5f1e8;
  --fg-2: #e5dfd3;
  --accent: #ebb956;
  --accent-ink: #110e0b;
  --gold: #f2c66d;
}
.slide .bento .cell.ink :is(h3, h4, p, div, .body-sm, .label) {
  color: #f5f1e8 !important;
  opacity: 1 !important;
}
.slide .bento .cell.ink .accent,
.slide .bento .cell.ink .label-gold {
  color: #ebb956 !important;
}
.slide .bento .cell.hot {
  background: #2a120f !important;
  color: #f7f3eb !important;
  border-color: #ebb956;
  --accent: #ebb956;
  --accent-ink: #110e0b;
}

/* 标签药丸高对比度化 */
.chip {
  display: inline-flex;
  align-items: center;
  padding: 6px 16px;
  border: 2px solid var(--fg);
  background: var(--card-surface);
  color: var(--fg) !important;
  font: 800 18px/1.25 var(--font-body);
}
.slide.inv .chip:not(.solid), .slide.hot .chip:not(.solid), .cell.ink .chip:not(.solid) {
  background: #25221e;
  border-color: #d8d0c2;
  color: #f6f2e9 !important;
}
.chip.solid,
.slide.inv .chip.solid,
.slide.hot .chip.solid,
.cell.ink .chip.solid,
.cell.hot .chip.solid {
  background: var(--accent) !important;
  border-color: var(--accent) !important;
  color: var(--accent-ink) !important;
}

/* 社论对比表格：加粗、高对比 */
.ed-table {
  width: 100%;
  border-collapse: collapse;
  border-top: 3px solid var(--line);
  border-bottom: 3px solid var(--line);
  background: var(--card-surface);
}
.ed-table th, .ed-table td {
  padding: 15px 20px;
  text-align: left;
  vertical-align: top;
  border-bottom: 1.5px solid color-mix(in srgb, var(--line) 45%, transparent);
  font-size: 24px;
  line-height: 1.46;
  color: var(--fg) !important;
  font-weight: 700 !important;
}
.ed-table th {
  font-weight: 900 !important;
  font-size: 24px;
  background: var(--card-surface-alt);
  border-bottom: 2.5px solid var(--line);
}
.ed-table td.strong-col {
  font-weight: 900 !important;
  color: var(--accent) !important;
  background: color-mix(in srgb, var(--accent) 6%, var(--card-surface));
}

/* 4宫格与胶片拼贴 */
.frame-grid-4 {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 14px;
}

/* 流程/多米诺传导框 */
.diag-row {
  display: grid;
  grid-template-columns: 1fr 64px 1fr 64px 1fr;
  align-items: stretch;
  gap: 0;
  flex: 1;
}
.diag-box {
  padding: 26px 28px;
  border: 2px solid var(--line);
  background: var(--card-surface);
  color: var(--fg) !important;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  position: relative;
}
.slide.inv .diag-box {
  background: #1b1916;
  border-color: #787062;
  color: #f5f1e8;
}
.diag-box.highlight {
  border-color: var(--accent);
  border-width: 3.5px;
}
.diag-arrow {
  display: flex;
  align-items: center;
  justify-content: center;
}

/* 巨型装饰编号水印 */
.big-idx {
  font: 900 44px/1 var(--font-display);
  color: var(--accent);
  letter-spacing: -0.03em;
}

svg[data-anim="draw"] :is(path,line,polyline,circle,rect,ellipse) {
  transition-duration: 0.75s !important;
  transition-delay: calc(var(--i,0) * 45ms) !important;
}

/* ===== 独立放映屏全屏视频叠层 ===== */
body.blackout::after {
  content: "";
  position: fixed;
  inset: 0;
  background: #000;
  z-index: 9999;
}
body.audience-view .deck-ui {
  display: none !important;
}
#videoModal {
  position: fixed;
  inset: 0;
  z-index: 5000;
  background: rgba(12, 11, 10, 0.96);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 28px 40px;
}
#videoModal[hidden] {
  display: none !important;
}
#videoModal .vm-bar {
  width: min(1480px, 94vw);
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 14px;
  color: #f5f1e8;
}
#videoModal .vm-title {
  font: 800 22px/1.3 var(--font-body);
}
#videoModal .vm-close {
  background: #26231f;
  color: #f5f1e8;
  border: 1.5px solid #ebb956;
  padding: 8px 18px;
  font: 800 15px/1.2 var(--font-body);
  cursor: pointer;
}
#videoModal .vm-close:hover {
  background: #8f1a0b;
}
#videoModal video {
  width: min(1480px, 94vw);
  max-height: 82vh;
  background: #000;
  border: 2px solid #4a443b;
  box-shadow: 0 24px 72px rgba(0,0,0,0.75);
}
.audience-tools {
  position: fixed;
  top: 52px;
  right: 18px;
  z-index: 6000;
  display: flex;
  gap: 10px;
}
.audience-tools button {
  background: rgba(19, 18, 16, 0.92);
  color: #f5f1e8;
  border: 1.5px solid #ebb956;
  padding: 9px 18px;
  font: 800 14px/1.2 var(--font-body);
  cursor: pointer;
}
.audience-tools button:hover {
  background: #8f1a0b;
}
"""

slides_html = """<!DOCTYPE html>
<html lang="zh-CN" data-theme="editorial-paper" data-themes="editorial-paper,swiss-ikb,night-signal,blueprint,mint-lab" data-transition="slide">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>当“大到不能倒”变成“大到不能管” —— 黄仁勋 11 天辞职与复职风波中的批判性思维</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@400;500;600;700;900&display=swap" rel="stylesheet">
<style>
/*@@BASE_CSS@@*/
/*@@CUSTOM_CSS@@*/
</style>
</head>
<body>
<div class="deck-viewport"><main class="deck-stage" id="stage">

<!-- ==================== 01 · 01封面 COVER (inv) ==================== -->
<section class="slide inv grain" data-id="cover" data-layout="cover" data-role="hook">
  <canvas class="fx" data-fx="flow" data-count="280"></canvas>
  <div class="masthead">
    <span class="kicker" data-anim="fade">批判性思维课程深度案例汇报　2026年11月30日</span>
  </div>
  <div class="split" style="grid-template-columns:7.2fr 4.8fr;gap:64px;align-items:center">
    <div class="stack gap-32">
      <h1 class="t-hero" data-anim="split" style="font-size:100px">当“大到不能倒”<br>变成“大到不能管”</h1>
      <p class="lead" data-anim="fade-up" data-d="350" style="color:var(--bg)">黄仁勋十一天辞职与复职风波中的批判性思维：<br>国安爆料、英雄光环、公司治理与地缘算力博弈的四层伪装</p>
      <div class="row gap-24" data-anim="fade-up" data-d="550" style="flex-wrap:wrap">
        <span class="chip solid">第一幕：事实与信源审计</span>
        <span class="chip">第二幕：英雄叙事与归因偏差</span>
        <span class="chip">第三幕：公共问责与十一天反转</span>
        <span class="chip">第四幕：经济学人社论与地缘反讽</span>
      </div>
    </div>
    <figure class="media" style="--ratio:4/3;border:2px solid var(--line)" data-anim="scale" data-d="250">
      <img src="ppt-images/01-jensen-huang-leather-jacket-stanford-2026.jpg" alt="2026年黄仁勋身穿标志性黑皮衣在斯坦福大学被学生簇拥">
      <figcaption class="cap">美国加州圣克拉拉英伟达（NVIDIA）全球总部（Wikimedia Commons, CC BY-SA 4.0）</figcaption>
    </figure>
  </div>
  <div class="row a-end" style="margin-top:24px">
    <span class="label" data-anim="fade-up" data-d="650">小组成员　冯文婷　马晨曦　庞岚心　俞林君　袁宇涵　秦翰</span>
  </div>
  <aside class="notes">
    <span class="cue-tag">导语 · 开场：一句话交代今天要做什么</span><br>
    <span style="opacity:.72">导语 · 开场，约 20 秒。不铺陈，直接说今天要回答什么。</span><br><br>
    <p>Good morning, everyone. Today our group will use critical thinking to look at the resignation and return of Jensen Huang, the CEO of Nvidia. We will look at it from four angles.</p>
    <details class="cue-zh" style="margin-top:12px"><summary>本页中文对照（点击展开）</summary><span style="display:block">大家早上好。今天，我们小组就用批判性思维，从四个角度拆开这件事：黄仁勋 11 天辞职与复职的风波。</span></details>
  </aside>
</section>

<!-- ==================== 02 · 02序幕一：美剧《亿万》混剪 (base) ==================== -->
<section class="slide" data-id="prologue-billions" data-layout="split-media" data-role="hook">
  <div class="masthead">
    <span class="kicker">序幕 · 戏剧与现实的镜像（上）</span>
    <span class="sec-tag label">华尔街神剧《亿万》：第一季办公柜反击演讲 × 第七季大结局旗舰基金绝地翻盘</span>
  </div>
  <div class="split" style="grid-template-columns:5.2fr 6.8fr;gap:56px;align-items:start">
    <div class="stack gap-24">
      <h2 class="t-lg" data-anim="fade-up">好莱坞编剧笔下的<br>“超级创始人不死神话”</h2>
      <p class="body" data-anim="fade-up" data-d="150">在美剧《亿万》（Billions）中，不穿西装、只穿连帽衫的创始人鲍比·阿克塞尔罗德（Bobby Axelrod）贡献了两段首尾呼应的名场面：</p>
      <div class="ed-card accent-border" data-anim="fade-up" data-d="250">
        <p class="body"><b>第一部分（00:00–01:25 · S01E06）</b>：面对联邦检察官逼宫退位，鲍比站上办公柜顶集结全员：<i>“任何企图搞垮我们房子的人，都会眼睁睁看着他们自己的房子先塌！”</i></p>
      </div>
      <div class="ed-card" data-anim="fade-up" data-d="350">
        <p class="body"><b>第二部分（01:25–05:00 · S07E12 大结局）</b>：被篡位者 Mike Prince 挤走后，鲍比联手总检察官杀回交易大厅将 Prince 清零。面对老部下 Dollar Bill 愤怒质问<i>“我们的钱全都跟着陪葬了”</i>，他亮出提前把全员资金转入<b>“旗舰基金（Admirals Fund）”</b>底部抄底翻三倍的底牌，再次跃上办公桌宣布 <b>Axe Global</b> 重夺王座！</p>
      </div>
    </div>
    <div class="stack gap-16" data-anim="scale" data-d="200">
      <div class="frame-grid-4" style="gap:18px">
        <figure class="media" style="--ratio:16/9;border:2px solid var(--line)">
          <img src="ppt-images/06-billions-s1e6-bobby-on-cabinet.jpg" alt="亿万第一季第六集鲍比站在办公柜顶上集结全员反击">
        </figure>
        <figure class="media" style="--ratio:16/9;border:2px solid var(--line)">
          <img src="ppt-images/07-billions-s7e12-takedown-mike-prince.jpg" alt="亿万第七季大结局鲍比联手检察官当众清算篡位者普林斯">
        </figure>
        <figure class="media" style="--ratio:16/9;border:2px solid var(--line)">
          <img src="ppt-images/08-billions-s7e12-dollar-bill-confronts-bobby.jpg" alt="一美元比尔愤怒质问鲍比员工资金灰飞烟灭">
        </figure>
        <figure class="media" style="--ratio:16/9;border:2px solid var(--line)">
          <img src="ppt-images/11-billions-s7e12-bobby-on-desk-axe-global.jpg" alt="鲍比再次站上办公桌宣布阿克斯资本全球新总部重启">
        </figure>
      </div>
      <p class="label">▲ 华尔街商战剧《亿万》（Billions）第一季第六集与第七季大结局跨季首尾呼应四幕剧照</p>
    </div>
  </div>
  <aside class="notes">
    <span class="cue-tag">导语 · 视频 1：美剧《亿万》Bobby 重返公司（约 95 秒）</span><br>
    <span style="opacity:.72">先在外接放映屏播放视频 1，播完再讲这一段。</span><br><br>
    <p>What you just watched is a scene from <i>Billions</i>. The main character, Bobby Axelrod, founded a financial firm, and he always wears a hoodie. Prosecutors and public pressure first force him out. Later, thanks to his money-making power and his political connections, he fights his way back. He removes the man who replaced him, and then he stands on a desk and shouts at his cheering employees: anyone who tries to bring us down will fall first.</p>
    <details class="cue-zh" style="margin-top:12px"><summary>本页中文对照（点击展开）</summary><span style="display:block">大家刚才看到的，是美剧《亿万》（Billions）里的片段。主角 Bobby Axelrod 是一家金融公司的创始人，平时只穿连帽衫。他先被检察官和舆论逼得离开公司，后来靠着强大的赚钱能力和高层政治关系杀了回来，把接替他的人赶走，还站在桌子上对欢呼的员工喊：谁想搞垮我们，我们就让他自己先倒下。</span></details>
  </aside>
</section>

<!-- ==================== 03 · 03序幕二：硅谷现实对照 (alt) ==================== -->
<section class="slide alt" data-id="prologue-reality" data-layout="versus" data-role="shift">
  <div class="masthead">
    <span class="kicker">序幕 · 戏剧与现实的镜像（下）</span>
    <span class="sec-tag label">2026年11月30日英伟达圣克拉拉总部中庭：好莱坞爽文与制度现实的裂缝</span>
  </div>
  <div class="split" style="grid-template-columns:3.8fr 8.2fr;gap:48px;align-items:start">
    <div class="stack gap-12" data-anim="left">
      <figure class="media" style="--ratio:9/14;height:690px;width:440px;border:2px solid var(--line)">
        <img src="ppt-images/12-jensen-huang-return-nvidia-lobby.jpg" alt="2026年11月30日黄仁勋重返英伟达总部三层中庭与员工拥抱">
      </figure>
      <p class="label">▲ 辞职 11 天后重返英伟达总部三层中庭现场纪实</p>
    </div>
    <div class="stack gap-16" data-anim="right" data-d="150">
      <h2 class="t-lg" style="font-size:48px">人回来了，三层中庭齐呼“JENSEN!”<br>但那件穿了三十年的<mark class="hl">黑色皮衣脱下了</mark></h2>
      <p class="body-sm" style="color:var(--fg)">硅谷把《亿万》的爽文分镜复刻了一遍。直到看清画面里的反常细节：</p>
      <div class="cols-2" style="gap:22px">
        <div class="ed-card" style="padding:20px 24px">
          <span class="label">表层 · 爽文复刻</span>
          <h3 class="t-md" style="font-size:32px">白宫背书与全票复职</h3>
          <p class="body-sm">因多段未披露关系于 11月12日辞职、11月17日被宣布“绝不复职”的黄仁勋，在特朗普总统亲自致电董事会后于 11月23日全票复职。重返总部当天，数百名员工围满三层中庭高呼“JENSEN!”，他拥抱员工，高喊 JENSEN 和一句“Let's get to work!”。</p>
        </div>
        <div class="ed-card accent-border" style="padding:20px 24px">
          <span class="label accent">深层 · 反常细节</span>
          <h3 class="t-md" style="font-size:32px">脱下皮衣与标普负面预警</h3>
          <p class="body-sm">黄仁勋脱下了象征“创始人无所不能”的黑皮衣，换上深蓝低调开衫，在全员大会承认正接受<b>每日心理治疗（daily therapy）</b>；48 小时后，标普全球（S&P Global）将英伟达列入<b>负面信用观察名单</b>，股价回吐 11%。</p>
        </div>
      </div>
      <figure class="media" style="--ratio:16/4.2;max-height:200px;border:1.5px solid var(--line)">
        <img src="ppt-images/03-nvidia-headquarters-santa-clara.jpg" alt="加州圣克拉拉英伟达全球总部大楼外景">
        <figcaption class="cap">风暴中心：美国加州圣克拉拉英伟达（NVIDIA）全球总部（Wikimedia Commons, CC BY-SA 4.0）</figcaption>
      </figure>
    </div>
  </div>
  <aside class="notes">
    <span class="cue-tag">导语 · 视频 2：黄仁勋重返英伟达总部（约 45 秒）</span><br>
    <span style="opacity:.72">播放视频 2。讲的时候点出皮衣不见了这个细节，这是全场最直观的一个伏笔。</span><br><br>
    <p>When we watch a story like this, we often think the writers are exaggerating. In a modern, strictly regulated business world, how could someone rise above company rules just because he makes money and knows powerful people? But please watch this next clip, which lasts less than a minute. It is not a movie. It happened six days ago, on November 24, 2026, at Nvidia's headquarters in Santa Clara.</p>
    <details class="cue-zh" style="margin-top:12px"><summary>本页中文对照（点击展开）</summary><span style="display:block">以前看这样的剧情，我们常常觉得编剧太夸张：在受严格监管的现代商业社会，怎么可能有人只因为能赚钱、有政治关系，就凌驾于公司规则之上？但请再看下面这一段，不到一分钟。它不是电影，就发生在 6 天前，2026 年 11 月 24 日，美国圣克拉拉的英伟达总部。</span></details>
  </aside>
</section>

<!-- ==================== 04 · 04序幕三：25天万亿过山车数据页 (inv) ==================== -->
<section class="slide inv" data-id="prologue-rollercoaster" data-layout="stat-hero" data-role="evidence">
  <div class="masthead">
    <span class="kicker">序幕 · 资本市场的极端震荡</span>
    <span class="sec-tag label">2026年10月28日 — 11月27日：人类商业史上最昂贵的“十一天人事实验”</span>
  </div>
  <div class="split" style="grid-template-columns:4.6fr 7.4fr;gap:56px;align-items:center">
    <div class="stack gap-24">
      <span class="label">11月23日复职当天单日市值暴涨（美元）</span>
      <div class="stat"><div class="n accent" style="font-size:172px">+$<span data-count="952" data-dur="550" data-suffix="B">952B</span></div></div>
      <h3 class="t-md" data-anim="fade-up">单日拉升 9,520 亿美元（+28.7%）。<br>制度性余震随即而来</h3>
      <p class="body-sm" data-anim="fade-up" data-d="150">从 4.22 万亿峰值跌至 3.18 万亿谷底（蒸发逾 1 万亿美元），再到总统干预后单日暴涨近万亿、随后三天再度回撤 11%。好莱坞式王者归来到了现实制度层面，掀起的却是一场更大的风暴。</p>
    </div>
    <div class="stack gap-16" data-anim="fade-up" data-d="200">
      <div class="ed-card" style="padding:24px 28px">
        <div class="row between" style="margin-bottom:10px">
          <span class="label">英伟达（NASDAQ: NVDA）25 天收盘价与重大事件拐点（单位：美元/股）</span>
          <span class="label">峰值 $175.40 / 谷底 $131.05</span>
        </div>
        <svg data-anim="draw" viewBox="0 0 920 390" style="width:100%;height:350px;overflow:visible" aria-label="英伟达2026年10月28日至11月27日股价走势图">
          <!-- 网格线 -->
          <line x1="60" y1="40" x2="880" y2="40" stroke="currentColor" stroke-opacity="0.18" stroke-width="1"/>
          <line x1="60" y1="130" x2="880" y2="130" stroke="currentColor" stroke-opacity="0.18" stroke-width="1"/>
          <line x1="60" y1="220" x2="880" y2="220" stroke="currentColor" stroke-opacity="0.18" stroke-width="1"/>
          <line x1="60" y1="310" x2="880" y2="310" stroke="currentColor" stroke-opacity="0.35" stroke-width="1.5"/>
          <!-- Y轴刻度 -->
          <text x="10" y="46" fill="currentColor" font-size="18" opacity="0.75">$175</text>
          <text x="10" y="136" fill="currentColor" font-size="18" opacity="0.75">$160</text>
          <text x="10" y="226" fill="currentColor" font-size="18" opacity="0.75">$145</text>
          <text x="10" y="316" fill="currentColor" font-size="18" opacity="0.75">$130</text>
          <!-- 股价折线: 10/28(173.5) -> 10/29(158.65) -> 11/11(145.80) -> 11/12(142.10) -> 11/17(135.40) -> 11/19(131.05) -> 11/20(136.28) -> 11/23(175.40) -> 11/25(163.50) -> 11/27(156.10) -->
          <polyline fill="none" stroke="var(--accent)" stroke-width="5"
            points="70,49 160,138 260,215 350,237 450,278 540,304 620,272 710,38 800,109 875,153"/>
          <!-- 关键节点圆点与标注 -->
          <circle cx="70" cy="49" r="6" fill="currentColor"/>
          <text x="55" y="26" fill="currentColor" font-size="17">10.28 基准 $173.5 ($4.22T)</text>
          <circle cx="160" cy="138" r="6" fill="var(--accent)"/>
          <text x="125" y="170" fill="currentColor" font-size="17">10.29 纽时首爆 (-8.6%)</text>
          <circle cx="350" cy="237" r="7" fill="var(--accent)"/>
          <text x="270" y="266" fill="currentColor" font-size="17">11.12 宣布辞职 ($142.1)</text>
          <circle cx="540" cy="304" r="8" fill="var(--accent)"/>
          <text x="455" y="342" fill="currentColor" font-size="18" font-weight="bold">11.19 谷底 $131.05 (市值 $3.18T)</text>
          <circle cx="710" cy="38" r="9" fill="var(--accent)"/>
          <text x="615" y="22" fill="currentColor" font-size="18" font-weight="bold">11.23 全票复职 $175.4 (+28.7%)</text>
          <circle cx="875" cy="153" r="7" fill="currentColor"/>
          <text x="745" y="188" fill="currentColor" font-size="17">11.25–27 标普预警回落 $156.1</text>
        </svg>
      </div>
      <p class="label">数据来源：NASDAQ: NVDA 2026年10月28日—11月27日历史逐日收盘价与 SEC Form 8-K 公告记录（见本地 nvda-stock-nov2026.csv）</p>
    </div>
  </div>
  <aside class="notes">
    <span class="cue-tag">导语 · 回顾 11 天与 25 天市值过山车</span><br>
    <span style="opacity:.72">这一页把时间线和数字一次讲完，讲完直接抛问题，交给第一幕。</span><br><br>
    <p>Let us quickly review these 11 days. On October 29, the New York Times reported that Jensen Huang had an affair with Huang Le, an executive at the Singapore computing company Megaspeed, and that she was under US counterintelligence watch. On November 11, new reports said he also had a long-undisclosed relationship with Kimberly Powell, a vice-president who reports directly to him. On November 12, Huang, who had led Nvidia for 33 years, resigned. On November 17, the new board chair said at the earnings call that the board would not bring him back.</p><p>But during those days Nvidia lost more than one trillion dollars in market value, people in Silicon Valley launched a petition, and President Trump and Vice President Vance phoned the board over the weekend. On November 23, before the independent investigation had finished, the board voted unanimously to bring Huang back. That day Nvidia's stock rose 31.48 percent, adding about 952 billion dollars in a single day, a record one-day gain for any stock market.</p><p>If the story ended here, it would be a Silicon Valley version of Billions. But real life is less neat. In the four days after his return, the stock fell back by almost 9 percent, and S&P Global put Nvidia on a negative credit watch. Tomorrow, December 1, the US Congress begins several days of hearings. Why does an ending that looks like a victory look, in terms of rules and institutions, more like the start of another storm? Today our group will use critical thinking to look at this case from four angles.</p>
    <details class="cue-zh" style="margin-top:12px"><summary>本页中文对照（点击展开）</summary><span style="display:block">我们先快速回顾这 11 天。10 月 29 日，《纽约时报》报道，黄仁勋与新加坡算力公司 Megaspeed 的高管黄乐有婚外情，而黄乐正被美国反情报部门监控。11 月 11 日，又有报道称，他与直接向他汇报的医疗业务副总裁 Kimberly Powell 有长期未披露的关系。11 月 12 日，执掌英伟达 33 年的黄仁勋辞职。11 月 17 日，新任董事长在财报会上表示，董事会不会让他回来。</p><p>可是在这期间，英伟达市值蒸发了超过 1 万亿美元，硅谷人士发起联署，特朗普总统和万斯副总统也在周末打电话给董事会。11 月 23 日，独立调查还没有结束，董事会就一致通过，让黄仁勋复职。复职当天，英伟达股价上涨 31.48%，一天增加约 9,520 亿美元市值，创下全球股市单日涨幅纪录。</p><p>如果故事到这里结束，这就是一出硅谷版《亿万》。但现实没有这么顺利：复职后的四天里，股价回落了将近 9%，标普全球还把英伟达列入“负面信用观察名单”。而明天，也就是 12 月 1 日，美国国会将开始连续几天的听证。为什么大家眼中的“大结局”，在制度层面却更像另一场风暴的开始？今天，我们小组就用批判性思维，从四个角度拆开这件事。</span></details>
  </aside>
</section>

<!-- ==================== 05 · 05第一幕幕封：认识论切割 Two Ops (base) ==================== -->
<section class="slide" data-id="act1-gate" data-layout="statement" data-role="context">
  <div class="masthead">
    <span class="kicker">第一幕 · 事实与信源审计（Epistemic Audit）</span>
    <span class="sec-tag label">批判性思维的第一刀：拒绝把商业合规调查与政治情报放料混为一谈</span>
  </div>
  <div class="stack fill" style="justify-content:center;gap:36px">
    <span class="label" data-anim="fade">核心方法：切开两条平行行动线（The "Two Ops" Framework）</span>
    <h2 class="t-xl" data-anim="wipe" style="max-width:1620px">把<mark class="hl">“东南亚芯片合规事实”</mark>与<mark class="hl">“华盛顿中期选举后的机密放料”</mark>严格剥离。</h2>
    <hr class="hr" data-anim="rule">
    <div class="cols-2" style="gap:48px" data-anim="fade-up" data-d="250">
      <div class="ed-card">
        <span class="label">第一条线（Op 1 · 商业合规与公司内控事实线）</span>
        <h3 class="t-md">实证审计与利益冲突核查</h3>
        <p class="body-sm">新加坡 Megaspeed 自 2023 年以来采购的 75 亿美元芯片是否存在违规转运或远程算力租赁？黄仁勋与客户高管黄乐、以及内部直属医疗业务副总裁 Kimberly Powell 的未披露关系是否违反《商业行为准则》？这些只能靠物流审计、邮件与独立律所的取证来定。</p>
      </div>
      <div class="ed-card accent-border">
        <span class="label accent">第二条线（Op 2 · 华盛顿政治与舆论操作线）</span>
        <h3 class="t-md">唯一坐实的联邦重罪是非法泄密</h3>
        <p class="body-sm">为什么一份由国务卿兼国安顾问卢比奥（Marco Rubio）体系掌握的<b>机密反情报监控备忘录</b>，会恰巧在 2026 年 11 月中期选举前后的政治洗牌窗口被精准泄露给《纽约时报》，紧接着连环抛出内部职场绯闻？截至今日，整起事件中<b>唯一确凿无疑的联邦重罪，是有人把国家机密非法泄露给了媒体</b>。</p>
      </div>
    </div>
  </div>
  <aside class="notes">
    <span class="cue-tag">第一幕 · 两条行动线（这里起，采用小组新稿）</span><br>
    <span style="opacity:.72">第一幕从这里开始采用小组新稿。先讲最容易被混在一起的两条线。</span><br><br>
    <p>This story mixes an affair, spies, a trillion-dollar market value and the White House, so the information is very tangled. The first mistake ordinary readers make is to throw everything together: either they believe that Huang fell into a honey trap and leaked state secrets, or, after his return, they believe it was all a political plot against a tech hero. The first step of critical thinking is to separate two things that happened at the same time. We call them two tracks.</p><p><b>Track one</b> is business compliance and internal control. Did Megaspeed illegally move restricted chips or provide improper remote computing power? Did Huang's undisclosed relationships with Huang Le and with his subordinate Kimberly Powell break conflict-of-interest rules? These questions need evidence from shipment audits and independent investigations.</p><p><b>Track two</b> is political and media maneuvering in Washington. Why was a classified counterintelligence document leaked to the New York Times just around the US midterm elections? As of today, the only federal crime in this whole affair that has been firmly established is the illegal leaking of classified intelligence to the press.</p>
    <details class="cue-zh" style="margin-top:12px"><summary>本页中文对照（点击展开）</summary><span style="display:block">这件事里有婚外情、间谍、万亿市值和白宫，信息非常混杂。普通人最容易犯的第一个错误，就是把所有消息混在一起：要么全信“黄仁勋中了美人计，泄露了国家机密”，要么在他复职之后，又全信“这只是政治势力在陷害科技英雄”。批判性思维的第一步，是把同时发生的两件事分开来看，也就是“两条行动线”：</p><p>第一条是商业合规和公司内控。Megaspeed 有没有违规转运受限芯片，或者提供违规的远程算力？黄仁勋与黄乐、与下属 Kimberly Powell 的未披露关系，有没有违反利益冲突规定？这些问题需要物流审计和独立调查的证据来回答。</p><p>第二条是华盛顿的政治和舆论操作。为什么一份机密的反情报材料，恰好在美国中期选举前后被泄露给《纽约时报》？截至今天，整件事里唯一已经确认的联邦重罪，恰恰是向媒体非法泄露国家机密情报。</span></details>
  </aside>
</section>

<!-- ==================== 06 · 06第一幕：四个认识论追问 (alt) ==================== -->
<section class="slide alt" data-id="act1-questions" data-layout="steps-reveal" data-role="core">
  <div class="masthead">
    <span class="kicker">第一幕 · 事实与信源审计</span>
    <span class="sec-tag label">四个常识追问，击穿最初刷屏的“枕边话泄密叛国论”</span>
  </div>
  <div class="stack gap-16">
    <h2 class="t-lg" data-anim="fade-up">“美人计出卖芯片机密”为何在技术与反情报程序上都站不住脚</h2>
  </div>
  <div class="stack fill" style="justify-content:center">
    <div class="steps" style="gap:24px">
      <div class="st ed-card" data-step="1" style="padding:26px 24px">
        <div class="k label accent">追问一 · 泄密动机</div>
        <h3 class="t-md">谁冒着坐牢风险泄密？为何选在此时？</h3>
        <p class="body-sm">《纽约时报》明确写出信源是“听取了监控简报的人（people briefed on the surveillance）”。在中期选举刚结束、国会控制权易手的敏感窗口精准放料，表面是反间谍，实质是华盛顿对华鹰派与反算力扩张派系的<b>议程劫持（Agenda Hijacking）</b>。</p>
      </div>
      <div class="st ed-card" data-step="2" style="padding:26px 24px">
        <div class="k label accent">追问二 · 程序反常</div>
        <h3 class="t-md">为何没有标准的“防御性简报”？</h3>
        <p class="body-sm">按 FBI 反情报标准作业程序（SOP），当本国政商要人被怀疑成为外国特工目标时，常规做法是私下提供<b>防御性简报（Defensive Briefing）</b>提醒其切断联系。当年加州众议员 Eric Swalwell 卷入方芳案时即获私下简报，甚至未被移出众议院情报委员会。美国最重要的芯片掌门人反而跳过了这一步，直接在头版被公开处刑。</p>
      </div>
      <div class="st ed-card" data-step="3" style="padding:26px 24px">
        <div class="k label accent">追问三 · 技术常识</div>
        <h3 class="t-md">芯片核心机密怎么可能靠“枕边话”泄露？</h3>
        <p class="body-sm">黄仁勋是商业公司 CEO，不是掌握核密码的国防部长。两千亿晶体管的先进 GPU 壁垒绝不可能靠口头聊天（Pillow Talk）或拿走几块晶圆逆向工程；真正的芯片知识产权是 <b>GDSII 光刻版图与流片文件（Tape-out Files）</b>。情报机构若要窃取，找的是带 U 盘的一线工程师，或者直接攻进系统，不会绕去一个买芯片的客户高管。</p>
      </div>
      <div class="st ed-card" data-step="4" style="padding:26px 24px">
        <div class="k label accent">追问四 · 情报退缩</div>
        <h3 class="t-md">女方究竟是“受命特工”还是“套利商人”？</h3>
        <p class="body-sm">11 月下旬，即将接任众议院情报委员会主席的民主党议员走出机密简报室后向《Politico》坦言：现有情报甚至无法确定黄乐是不是特工，她更可能只是被利用的<b>“有用傻瓜（Useful Idiot）”</b>或在算力紧缺时代追逐暴利的灰色渠道套利商人。</p>
      </div>
    </div>
  </div>
  <aside class="notes">
    <span class="cue-tag">第一幕 · 四个追问：防御性简报 / 枕边话 / 特工还是商人</span><br>
    <span style="opacity:.72">点击逐步揭示四问，每问一句就停一下，让听众跟上。</span><br><br>
    <p>Once the two tracks are separated, we can check the original "spy and treason" story with four questions. It turns out to have four weak points.</p><p><b>First, why was there no defensive briefing?</b> In normal US counterintelligence practice, when a public figure may be targeted by foreign agents, the FBI usually warns that person in private and tells him to cut contact. This is how California congressman Eric Swalwell was handled, and he was not even removed from the intelligence committee. Why, this time, was the information given to the press instead of being passed on quietly?</p><p><b>Second, can chip secrets really leak through pillow talk?</b> Huang is the CEO of a chip company, not a defense minister who holds nuclear codes. The core secrets of an advanced GPU are huge design and manufacturing files, and nobody can pass them on in conversation. Stealing them would take hackers or bribed engineers. Turning "a customer may have illegally resold hardware" into "the CEO sold technology secrets" is a switch of concepts.</p><p><b>Third, is the woman a spy, or a businesswoman in a gray market?</b> In late November, the Democratic lawmaker about to chair the House intelligence committee said after a classified briefing that the intelligence could not show whether Huang Le was an agent. She might simply be a gray-market dealer chasing quick profits while computing power is scarce. Later, in a closed briefing to Congress, intelligence officials confirmed there was no solid evidence that Beijing had assigned her to target Huang, and no evidence that sensitive technology had leaked.</p>
    <details class="cue-zh" style="margin-top:12px"><summary>本页中文对照（点击展开）</summary><span style="display:block">把两条线分开之后，我们再用四个问题检查最早传开的“间谍叛国”说法，就会发现它有四个漏洞：</p><p>第一，为什么没有“防御性简报”？按照美国反情报的常规做法，如果政商要人可能被外国情报人员盯上，FBI 通常会私下提醒本人，让他断绝联系。加州众议员 Eric Swalwell 以前就是这样处理的，他甚至没有被移出情报委员会。为什么这一次不是私下提醒，而是把消息交给媒体公开报道？</p><p>第二，芯片机密真的会通过“枕边话”泄露吗？黄仁勋是芯片公司的 CEO，不是掌握核密码的国防部长。先进 GPU 的核心机密是庞大的设计版图和流片文件，不可能靠聊天说出来。要偷这类文件，只能靠黑客入侵或收买一线工程师。把“下游客户可能违规转卖硬件”说成“CEO 出卖技术机密”，是在偷换概念。</p><p>第三，女方到底是特工，还是做灰色生意的商人？11 月下旬，即将出任众议院情报委员会主席的民主党议员在听完机密简报后说，现有情报无法确定黄乐是不是特工，她也可能只是在算力紧缺时赚快钱的灰色渠道商人。情报官员随后在国会闭门简报中也确认，没有实质证据显示她受北京指派，也没有证据显示敏感技术外泄。</span></details>
  </aside>
</section>

<!-- ==================== 07 · 07第一幕：《纽约时报》四阶段框架漂移 (base) ==================== -->
<section class="slide" data-id="act1-nyt-drift" data-layout="bento" data-role="core">
  <div class="masthead">
    <span class="kicker">第一幕 · 媒介素养与框架分析</span>
    <span class="sec-tag label">复盘《纽约时报》（含中文网）跨越 13 个月的四波报道：“框架漂移（Framing Drift）”的教科书样本</span>
  </div>
  <h2 class="t-lg" data-anim="fade-up" style="margin-bottom:24px">间谍阴谋迟迟拿不出实锤，媒体如何在移动叙事锚点时保住道德审判？</h2>
  <div class="bento" data-stagger style="grid-template-columns:repeat(4,1fr);gap:22px">
    <div class="cell">
      <div>
        <span class="label">阶段零 · 2025年10月（13个月前）</span>
        <h3 class="t-md" style="margin:12px 0">常规贸易合规调查</h3>
        <p class="body-sm">首次调查新加坡 Megaspeed 自 2023 年起采购 75 亿美元英伟达芯片涉嫌规避出口管制，当时仅顺带提及高管黄乐“交游广阔，能把黄仁勋叫出来去酒吧”。</p>
      </div>
      <p class="label" style="border-top:1px solid var(--line);padding-top:12px">媒介审视：尚无“间谍”标签，黄乐只是灰色渠道出身的商人。</p>
    </div>
    <div class="cell ink">
      <div>
        <span class="label" style="color:inherit;opacity:0.75">阶段一 · 2026年10月29日（首爆）</span>
        <h3 class="t-md" style="margin:12px 0;color:var(--bg)">《英伟达掌门成为中国间谍阴谋目标》</h3>
        <p class="body-sm" style="color:var(--bg);opacity:0.88">依托匿名情报信源（people briefed on the surveillance），把十三个月前的旧商业线索与婚外情监控重新包装为“国家安全惊悚片”。</p>
      </div>
      <p class="label" style="color:var(--accent);border-top:1px solid rgba(255,255,255,0.25);padding-top:12px">媒介审视：标题通胀。标题先把性质定死，“不知是否泄密”到正文第 12 段才承认。</p>
    </div>
    <div class="cell">
      <div>
        <span class="label">阶段二 · 2026年11月11日（转向）</span>
        <h3 class="t-md" style="margin:12px 0">转向内部职场伦理与利益冲突</h3>
        <p class="body-sm">间谍线拿不出“泄露技术机密”的实锤，报道重心迅速转向公司治理：黄仁勋与直属医疗副总裁 Kimberly Powell 的长期未披露恋情曝光，法务随即介入调查。</p>
      </div>
      <p class="label" style="border-top:1px solid var(--line);padding-top:12px">媒介审视：国安指控难以证伪，内控违规却事实确凿。这一跳直接触发了次日辞职。</p>
    </div>
    <div class="cell accent-border">
      <div>
        <span class="label accent">阶段三 · 2026年11月中下旬（退缩与渲染）</span>
        <h3 class="t-md" style="margin:12px 0">“无证据”承认 vs. 兵工厂出身渲染</h3>
        <p class="body-sm">一方面在报道尾段悄悄承认国会闭门简报确认<b>“无证据（no evidence）”</b>显示黄乐受北京指派或传递敏感技术；另一方面在中文网长篇渲染其“湖南湘潭楠竹山兵工厂大院”成长背景。</p>
      </div>
      <p class="label accent" style="border-top:1px solid var(--line);padding-top:12px">媒介审视：实锤落空以后，版面转向“出身有罪论（Guilt by Background）”，拿成长轨迹顶替犯罪证据。</p>
    </div>
  </div>
  <aside class="notes">
    <span class="cue-tag">第一幕 · 第四问：《纽约时报》的框架漂移</span><br>
    <span style="opacity:.72">四个阶段一边点一边讲，强调“标题走在证据前面”这一句。</span><br><br>
    <p><b>Fourth, the way the New York Times framed the story kept changing.</b> Looking at its reports over the past thirteen months, we see the focus shifting again and again. This is called "framing drift".</p><p><b>October 2025:</b> This was an ordinary export-control investigation about Megaspeed buying billions of dollars of chips and possibly avoiding the rules. Huang Le was only a side character, with no "spy" label at all.</p><p><b>October 29, 2026:</b> The headline became "Nvidia chief seen as target of Chinese spy plot." Relying on anonymous intelligence sources, it tied an affair to national security. The article itself admitted it did not know whether anything had leaked, but the headline had already decided what the story was.</p><p><b>November 11, 2026:</b> When no proof of spying appeared, the reporting turned to Huang's relationship with a direct subordinate and to the general counsel's contacts with the Commerce Department. The focus moved from outside national security to an inside conflict of interest at work, and he resigned the next day.</p><p><b>Mid to late November 2026:</b> One long feature described how Huang Le grew up in a weapons-factory compound in Xiangtan, Hunan, and once worked at state television CCTV. Meanwhile, the report on Huang's return quietly admitted that intelligence officials had no evidence she was sent by anyone. When direct proof is missing, using background and résumé to keep readers suspicious is called "guilt by upbringing".</p>
    <details class="cue-zh" style="margin-top:12px"><summary>本页中文对照（点击展开）</summary><span style="display:block">第四，是《纽约时报》报道框架的变化。把过去十三个月的几轮报道放在一起看，会发现报道的重点一直在变，这叫“框架漂移”：</p><p>2025 年 10 月：这只是一篇常规的出口管制调查，写 Megaspeed 涉嫌规避管制、采购数十亿美元芯片。黄乐只是顺带提到的背景人物，没有任何“间谍”标签。</p><p>2026 年 10 月 29 日：标题变成“英伟达掌门被视为中国间谍阴谋目标”，依靠匿名情报信源，把婚外情和国家安全绑在一起。正文承认并不知道是否有泄密，标题却已经先给事件定了性。</p><p>2026 年 11 月 11 日：当“间谍窃密”拿不出证据时，报道转向黄仁勋与直属下属的关系，以及总法律顾问介入商务部调查。重点从外部的国家安全，换成了内部的职场利益冲突，第二天他就辞职了。</p><p>2026 年 11 月中下旬：一边发长篇报道，写黄乐在湖南湘潭兵工厂大院长大、曾在央视工作；一边在报道复职时低调承认，情报界没有证据显示她受人指派。直接证据不足时，靠“出身”和“履历”继续让读者怀疑，这就是“出身有罪论”。</span></details>
  </aside>
</section>

<!-- ==================== 08 · 08第一幕：认识论证据分级表 (inv) ==================== -->
<section class="slide inv" data-id="act1-audit" data-layout="diagram" data-role="core">
  <div class="masthead">
    <span class="kicker">第一幕 · 认识论审计总结</span>
    <span class="sec-tag label">批判性思维的基本功：不把所有爆料一锅炖，也不因间谍指控落空就洗白真实的内控违规</span>
  </div>
  <h2 class="t-lg" data-anim="fade-up" style="margin-bottom:28px">证据分三级：确凿事实、待查争议、舆论跳跃</h2>
  <div class="diag-row" data-anim="fade-up" data-d="150">
    <div class="diag-box">
      <div>
        <span class="label" style="color:var(--bg);opacity:0.8">第一级 · 已核实确凿事实（Verified Facts）</span>
        <h3 class="t-md" style="margin:14px 0;color:var(--bg)">三项板上钉钉的违规与政令</h3>
        <ul class="body-sm" style="padding-left:1.1em;color:var(--bg);opacity:0.9">
          <li><b>婚姻与职场内控违规</b>。11月8日内部信承认对妻子不忠，董事会与本人均承认与直属 VP Kimberly Powell 及客户高管黄乐存在未按规定披露的亲密关系，违反《商业行为准则》。</li>
          <li><b>贸易制裁落地</b>。美国商务部 11月16日出台东南亚五国远程算力限制令，11月23日把新加坡 Megaspeed 列入实体清单。</li>
          <li><b>程序摇摆</b>。董事会确在 Wachtell 独立调查结案前先后做出“接受辞职”与“全票复职”两次极端决定。</li>
        </ul>
      </div>
      <span class="chip" style="align-self:flex-start">判定 · 公司治理违规完全坐实</span>
    </div>
    <div class="diag-arrow">
      <svg data-anim="draw" viewBox="0 0 64 24" width="64" height="24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M4 12 H56 M44 4 L56 12 L44 20"/></svg>
    </div>
    <div class="diag-box">
      <div>
        <span class="label" style="color:var(--bg);opacity:0.8">第二级 · 待查与争议区（Contested / Ongoing）</span>
        <h3 class="t-md" style="margin:14px 0;color:var(--bg)">两项关乎法律定性的悬念</h3>
        <ul class="body-sm" style="padding-left:1.1em;color:var(--bg);opacity:0.9">
          <li><b>知情与批准（Knowledge &amp; Consent）</b>：黄仁勋在交往期间对 Megaspeed 可能存在的违规转运究竟是“毫不知情”、“知情但书面明令禁止”，还是“知情并默许放行”？</li>
          <li><b>证券欺诈与受托义务</b>：高管季度合规确认函（Section 16 Attestations）未申报及 10 月公开淡化关系，是否构成误导投资者的证券欺诈（<i>Vanegas v. Huang</i> 集体诉讼及加州总检察长传票仍在推进）？</li>
        </ul>
      </div>
      <span class="chip" style="align-self:flex-start">待判 · 取决于 12月国会听证与律所终报</span>
    </div>
    <div class="diag-arrow">
      <svg data-anim="draw" viewBox="0 0 64 24" width="64" height="24" fill="none" stroke="var(--accent)" stroke-width="2.5"><path d="M4 12 H56 M44 4 L56 12 L44 20"/></svg>
    </div>
    <div class="diag-box highlight">
      <div>
        <span class="label accent">第三级 · 已被证伪或偷换的舆论跳跃（Debunked）</span>
        <h3 class="t-md" style="margin:14px 0;color:var(--bg)">两个相反方向的稻草人谬误</h3>
        <ul class="body-sm" style="padding-left:1.1em;color:var(--bg);opacity:0.9">
          <li><b>谬误 A（间谍叛国论）</b>。“坐实美人计间谍窃取芯片机密”。美方情报官员在国会闭门简报中已确认<b>无证据</b>显示黄乐受北京指派或传递敏感技术，司法部长亦确认无犯罪证据。</li>
          <li><b>谬误 B（私事无关论）</b>。“纯粹是成年人你情我愿的私生活，外人无权置喙”。这句话把涉及 75 亿美元客户配额与直属上下级汇报线的利益冲突偷换成了单纯的婚姻道德问题。</li>
        </ul>
      </div>
      <span class="chip solid" style="align-self:flex-start">警示 · 警惕极端叙事掩盖真问题</span>
    </div>
  </div>
  <aside class="notes">
    <span class="cue-tag">第一幕 · 小结，转入第二幕</span><br>
    <span style="opacity:.72">一句话收束第一幕，然后转到第二幕的极端：英雄叙事。</span><br><br>
    <p>So the lesson of Act 1 is this: separate the factual track from the political track, ask what motives a source may have, and check whether a headline has run ahead of the evidence. But once Huang returned, public opinion swung to the opposite extreme.</p>
    <details class="cue-zh" style="margin-top:12px"><summary>本页中文对照（点击展开）</summary><span style="display:block">所以第一幕的结论是：先分清事实线和政治线，再看信源有什么动机，最后留意标题有没有走在证据前面。可是，当黄仁勋复职之后，舆论又走向了另一个极端。</span></details>
  </aside>
</section>

<!-- ==================== 09 · 09第二幕：特朗普“贝比·鲁斯”与英雄归因偏差 (base) ==================== -->
<section class="slide" data-id="act2-babe-ruth" data-layout="split-media" data-role="shift">
  <div class="masthead">
    <span class="kicker">第二幕 · 英雄叙事与归因偏差（Heroic Attribution Bias）</span>
    <span class="sec-tag label">从国安恐慌荡向另一个极端：总统拿“棒球之神贝比·鲁斯”给科技巨头 CEO 发豁免</span>
  </div>
  <div class="split" style="grid-template-columns:7.3fr 4.7fr;gap:56px;align-items:center">
    <div class="stack gap-24">
      <h2 class="t-lg" data-anim="fade-up">“把黄仁勋赶走，<br>就像把<mark class="hl">贝比·鲁斯</mark>踢出纽约扬基队”</h2>
      <div class="ed-card accent-border" data-anim="fade-up" data-d="150">
        <p class="body" style="font-style:italic">“He's a brilliant guy. It's like taking Babe Ruth off the Yankees. How would the Yankees have done? They won all those World Series — without Babe Ruth? We want Babe Ruth on our side... We have to protect our geniuses.”</p>
        <p class="label" style="margin-top:8px">美国总统唐纳德·特朗普，2026年11月21日白宫记者会。他随后在 CNBC 专访中说：“I spoke to them... And I convinced them. I made the deal.”</p>
      </div>
      <div class="stack gap-16" data-anim="fade-up" data-d="300">
        <h3 class="t-md">批判性拆解 · 浪漫领导力谬误（Romantic Leadership Fallacy）</h3>
        <p class="body-sm">黄仁勋过去 33 年四次押注公司生死（2006 年力排众议投入 CUDA、2012 年押注深度学习、2019 年收购 Mellanox、2022 年后构建全栈生态）确实塑造了伟大的商业传奇。但<b>“浪漫领导力谬误”</b>将英伟达 3.6 万名顶尖工程师、台积电与 SK 海力士庞大供应链以及全球 AI 算力爆发的系统性成果，100% 归因于一位“不可替代的半神”，进而推导出<b>“天才应当享有法外豁免权”</b>的危险结论。</p>
      </div>
    </div>
    <figure class="media" style="--ratio:3/4;max-height:780px;border:2px solid var(--line)" data-anim="scale" data-d="200">
      <img src="ppt-images/04-babe-ruth-yankees-1920s.jpg" alt="1920年代纽约扬基队传奇棒球巨星贝比·鲁斯亲笔签名历史原照">
      <figcaption class="cap">纽约扬基队传奇球星贝比·鲁斯（Babe Ruth）1920年代签名原照（Wikimedia Commons, 公有领域）</figcaption>
    </figure>
  </div>
  <aside class="notes">
    <span class="cue-tag">第二幕 · “棒球之神”贝比·鲁斯与英雄叙事</span><br>
    <span style="opacity:.72">背景是照片，自己讲特朗普的比方，不要逐字念英文引语。</span><br><br>
    <p>If, in Act 1, the "national-security panic" story exaggerated the facts, then after the return on November 23, public opinion jumped to the other extreme: a "hero story" that drowned out every question about rules and institutions.</p><p>The clearest example is the comparison President Trump made at a White House press event. He called Huang a brilliant man and said it was like taking Babe Ruth off the Yankees: how would the Yankees have won all those World Series without him? We want Babe Ruth on our side, he said, and we have to protect our geniuses. He then posted an AI-made picture on social media that replaced himself in his famous raised-fist photo with Huang, who holds up a red bra in a victory pose. On Chinese social media, the phrases were "the king returns" and "the leather-jacket swordsman survives his trial".</p><p>Why Babe Ruth in particular? He was not only the home-run king who led the Yankees to titles. He is also one of the best-known symbols of privilege in American sports: he played so well that nobody dared to punish him for breaking team rules.</p><p><b>More on Act 2.</b> In organizational psychology this hero story is called the Romantic Leadership Fallacy. Over 33 years Jensen Huang made four existential bets, from CUDA in 2006 to Mellanox and Blackwell. The problem starts when 36,000 engineers, TSMC and the whole supply chain are written off and the output is credited to one "Babe Ruth". Trump went further on CNBC: "I spoke to them... And I convinced them. I made the deal. It's touch. It's feel. It's like a great golfer around the green."</p>
    <details class="cue-zh" style="margin-top:12px"><summary>本页中文对照（点击展开）</summary><span style="display:block">如果说第一幕里，“国安恐慌”的说法夸大了事实，那么 11 月 23 日复职之后，舆论一下子走到另一个极端：用“英雄叙事”盖过所有对制度的追问。</p><p>最典型的，是特朗普总统在白宫记者会上打的比方。他说，黄仁勋是个绝顶聪明的人，这就像把贝比·鲁斯从扬基队赶走，没有他，扬基队怎么赢得那些世界大赛？我们要让贝比·鲁斯站在我们这一边，我们必须保护我们的天才。随后，他还在社交媒体上发了一张 AI 合成图，把自己那张著名的挥拳照换成了黄仁勋，图里黄仁勋举着一件红色胸罩，做出胜利的手势。在中文网络上，则到处是“王者归来”“皮衣刀客渡劫成功”。</p><p>为什么偏偏是贝比·鲁斯？他不只是带领扬基队夺冠的本垒打之王，也是美国体育史上最有名的特权象征：因为球打得太好，所以违反队规，也没有人敢管。</p><p>补充：从组织心理学看，这叫“浪漫领导力谬误”。黄仁勋过去 33 年确实四次押注公司生死（2006 年 CUDA、2012 年深度学习、2019 年收购 Mellanox、2022 年后构建全栈生态）。但把英伟达 3.6 万名工程师、台积电与 SK 海力士供应链以及全球 AI 算力爆发的系统性成果记在一位“贝比·鲁斯”头上，推出的就是“不可或缺的天才可以凌驾于公司法之上”。特朗普在 CNBC 专访里说得很直白：I spoke to them... And I convinced them. I made the deal.</span></details>
  </aside>
</section>

<!-- ==================== 10 · 10第二幕：光环效应下的归因双标表 (alt) ==================== -->
<section class="slide alt" data-id="act2-attribution" data-layout="versus" data-role="core">
  <div class="masthead">
    <span class="kicker">第二幕 · 认知偏差剖析</span>
    <span class="sec-tag label">基本归因错误（Fundamental Attribution Error）与光环效应（Halo Effect）：结果如何扭曲性质判断</span>
  </div>
  <h2 class="t-lg" data-anim="fade-up" style="margin-bottom:24px">同一项制度行为，成功者光环和现代公司制度看到的是两副面孔</h2>
  <table class="ed-table" data-anim="fade-up" data-d="150">
    <thead>
      <tr>
        <th style="width:26%">具体行为与制度事实</th>
        <th style="width:37%">英雄叙事 / 创始人光环下的美化</th>
        <th style="width:37%">普通经理人 / 现代公司法下的定性</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><b>60 名高管直接向一人汇报，33 年不设二号接班人</b></td>
        <td>极致的扁平化管理、深入一线的创始人模式（Founder Mode）、亲力亲为的超级工作狂</td>
        <td class="strong-col">极端的关键人单点故障风险（Key-Person Risk），缺乏权力制衡，一旦缺位即引发诸侯割据的治理失职</td>
      </tr>
      <tr>
        <td><b>与直属汇报下属（医疗业务副总裁）发生长期未披露关系</b></td>
        <td>科技大佬的个人魅力与荷尔蒙插曲；成年人你情我愿，硅谷不该搞清教徒式道德审判</td>
        <td class="strong-col">教科书级的上下级权力不对称寻租风险，破坏其余 60 名高管的考核与预算分配公平，触犯《行为准则》红线</td>
      </tr>
      <tr>
        <td><b>与受调查海外大客户高管交往并在季度合规函中隐瞒</b></td>
        <td>为了帮公司卖芯片、拓展东南亚算力渠道而不拘小节的商业开拓精神</td>
        <td class="strong-col">严重的商业利益冲突（Conflict of Interest），让 4 万亿巨头暴露在外部敲诈勒索与出口管制连带调查之下</td>
      </tr>
      <tr>
        <td><b>复职大会宣称“违反行为准则不代表立刻把你扫地出门”</b></td>
        <td>浪子回头金不换的坦诚；接受每日心理治疗、富有人情味的大家长式领导</td>
        <td class="strong-col">典型的特殊辩护谬误（Special Pleading）。刑不上大夫，顶层权力者可以公开架空企业合规基石</td>
      </tr>
    </tbody>
  </table>
  <p class="label" style="margin-top:18px">心理学机制：成功者违规，被归因为天才的独特个性；普通人做同样的事，被归因为失职与腐败。</p>
  <aside class="notes">
    <span class="cue-tag">第二幕 · 光环效应与归因偏差（四个例子）</span><br>
    <span style="opacity:.72">四个例子都按“光环下是什么 / 制度上看是什么”两步说，不要一口气念完。</span><br><br>
    <p>Psychology has a concept called the "halo effect": when someone is very successful, people tend to explain his other behavior in a favorable way. This leads to "attribution bias". The same act is described as personality and boldness when a successful person does it, and as a violation or failure of duty when an ordinary person does it. Let us look at some examples.</p><p><b>Sixty executives report directly to one person, and for 33 years there has been no successor.</b> Under the halo, this is "flat management" and "founder mode". Seen through the rules of good governance, it is key-person risk with no balance of power.</p><p><b>An undisclosed relationship with a direct subordinate.</b> Under the halo, it is a "romantic episode" by a man who "does not sweat the small stuff". Seen through the rules, it is an imbalance of power between boss and subordinate, it can affect other employees' reviews and promotions, and it breaks the code of conduct.</p><p><b>Contact with an executive of a major client under investigation, left out of the compliance statements.</b> Under the halo, he is "loyal to friends" and an "innocent genius who was set up". Seen through the rules, it is a business conflict of interest and may mislead shareholders.</p><p><b>At an all-hands meeting he said that breaking the code of conduct does not mean someone is shown the door the next second.</b> Under the halo, he is a "caring leader". Seen through the rules, it is a double standard: an ordinary employee who made the same mistake would be fired at once, while the founder is let off.</p><p><b>More on the halo.</b> S&amp;P Global reads the same 60 direct reports and zero succession plan as single-point-of-failure governance. The relationship with Healthcare VP Kimberly Powell sits among 60 competing VPs, so the power gap is structural. Secret ties with a scrutinized $7.5B customer executive would normally trigger the quarterly compliance attestation. At the return all-hands Jensen said: "It does not mean, the moment you violate a code of conduct, we walk you out the door."</p>
    <details class="cue-zh" style="margin-top:12px"><summary>本页中文对照（点击展开）</summary><span style="display:block">心理学里有一个概念叫“光环效应”：一个人因为很成功，别人就倾向于把他的其他行为也往好处解释。由此产生的就是“归因偏差”：同样一件事，发生在成功者身上，被说成个性和魄力；发生在普通人身上，就成了违规和失职。我们来看几个例子：</p><p>60 名高管直接向一个人汇报，33 年没有接班人。在光环下，这是“扁平化管理”“创始人模式”；用制度的眼光看，这是“关键人依赖风险”，权力缺少制衡。</p><p>与直属下属发生未披露的关系。在光环下，这是“风流小插曲”“不拘小节”；用制度的眼光看，这是上下级之间的权力不对称，会影响其他员工的考核和晋升，也违反了行为准则。</p><p>与正在受调查的大客户高管来往，还在合规确认中没有披露。在光环下，这是“重情重义”，他是“被人做局的无辜天才”；用制度的眼光看，这是商业利益冲突，还可能误导股东。</p><p>在全员大会上说，违反准则不代表下一秒就要被扫地出门。在光环下，这是“有人情味的大家长”；用制度的眼光看，这是双重标准：普通员工犯同样的错会立刻被开除，创始人却被网开一面。</p><p>补充：标普全球对同一组事实的定性是单点故障治理风险。与医疗业务副总裁 Kimberly Powell 的关系发生在其余 60 名同级直报高管的竞争中，权力落差是结构性的。与受调查的 75 亿美元大客户高管往来，本该触发季度合规确认函。复职全员大会上他说：“It does not mean, the moment you violate a code of conduct, we walk you out the door.”</span></details>
  </aside>
</section>

<!-- ==================== 11 · 11第二幕：跨语境媒体框架四方矩阵 (base) ==================== -->
<section class="slide" data-id="act2-media-matrix" data-layout="bento" data-role="core">
  <div class="masthead">
    <span class="kicker">第二幕 · 跨语境媒介对比</span>
    <span class="sec-tag label">各家媒体都没有撒谎，只是在用选择性高亮（Selective Salience）引导读者站队</span>
  </div>
  <h2 class="t-lg" data-anim="fade-up" style="margin-bottom:24px">同一场十一天风波，四个舆论场的叙事框架与盲区</h2>
  <div class="bento" data-stagger style="grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:22px">
    <div class="cell">
      <div class="row between"><span class="label">英文调查与建制派媒体 · 《纽约时报》</span><span class="chip">国安恐慌 + 职场合规框架</span></div>
      <h3 class="t-md" style="margin:8px 0">“Nvidia Chief Seen as Target of Chinese Spy Plot”</h3>
      <p class="body-sm"><b>立论预设与盲区</b>初期把“涉华社交关系”放进间谍嫌疑滤镜，追求最大政治轰动效应。后期扎实揭露了内部上下级违规关系，但在国安线上留下了明显的未审先判和出身背景渲染。</p>
    </div>
    <div class="cell ink">
      <div class="row between"><span class="label" style="color:inherit;opacity:0.75">英文自由市场制度派 · 《经济学人》/《金融时报》</span><span class="chip solid">法治与反特权框架</span></div>
      <h3 class="t-md" style="margin:8px 0;color:var(--bg)">“Jensen Huang and the Age of Impunity / From Founder Mode to Bounder Mode”</h3>
      <p class="body-sm" style="color:var(--bg);opacity:0.9"><b>立论预设与盲区</b>坚守“无人可凌驾于公司治理与法治之上”，痛批硅谷技术寡头与特朗普行政干预合流，开启“不受惩罚的时代”。不足之处是有时低估了算力冲刺期创始人在亚洲供应链中的独特私人信用。</p>
    </div>
    <div class="cell accent-border">
      <div class="row between"><span class="label accent">硅谷技术加速主义阵营 · 马斯克 / 顶级风投</span><span class="chip">技术功利主义框架</span></div>
      <h3 class="t-md" style="margin:8px 0">“The mistake has been corrected.” / “Some people really are exceptional.”</h3>
      <p class="body-sm"><b>立论预设与盲区</b>把 AI 技术迭代速度（Ampere → Hopper → Blackwell → Rubin）当成最高道德，合规审查被贬为阻碍创新的官僚主义，单点绑定对企业长期制度韧性的侵蚀则被回避。</p>
    </div>
    <div class="cell">
      <div class="row between"><span class="label">中文舆论场 · 科技财经媒体 vs. 自媒体</span><span class="chip">宫斗爽文 + 算力断供焦虑</span></div>
      <h3 class="t-md" style="margin:8px 0">“黄仁勋回来了，但皮衣没回来” / “华盛顿剪除裙边与算力大封锁”</h3>
      <p class="body-sm"><b>立论预设与盲区</b>自媒体热衷渲染美人计、宫斗爽文。深度产业观察者盯的是另一组事实：四个层次出口管制、香港 60 万张卡滞留、国内 B300 服务器从 400 万炒到 2000 万。</p>
    </div>
  </div>
  <aside class="notes">
    <span class="cue-tag">第二幕 · 中英文媒体的四种框架</span><br>
    <span style="opacity:.72">四格按顺序点，每一格只说一个动词方向：它夸大了什么，又漏掉了什么。</span><br><br>
    <p>We can also see how framing shapes our judgment by looking at the words that Chinese and English media used during these 25 days.</p><p><b>English investigative media (the New York Times):</b> headlines such as "Nvidia chief seen as target of Chinese spy plot" use a frame of national-security panic plus workplace compliance. The paper did expose real internal-control problems, but on the security side it judged before the evidence was in.</p><p><b>English free-market, rule-of-law voices (The Economist, FT):</b> headlines such as "Jensen Huang must go" and "From founder mode to bounder mode" stress that nobody is above the rules, and criticize founder privilege and presidential interference. But they may underestimate how much a founder's personal credit holds the supply chain together during a technology sprint.</p><p><b>Silicon Valley and the venture-capital world:</b> slogans such as "Stand with Jensen" and "The mistake has been corrected" follow a frame of the indispensable great man. The company's market value, AI financing and the open-source ecosystem are all tied to one person, and good results are used to excuse unfair process.</p><p><b>Chinese finance and popular media:</b> headlines such as "Epic reversal! Huang returns as king in 11 days" and "The leather-jacket swordsman survives his trial" use the frame of a wish-fulfilling web novel plus a palace-intrigue conspiracy. They tend to treat a rising stock price as proof of being right, which dissolves questions of corporate accountability, or they turn a complex institutional struggle into a palace drama.</p><p><b>More on the matrix.</b> Act 1 already showed news reporting drifting step by step from an export-control audit to a spy plot. Act 2 shows the same slide, read from four sides: a security frame, a rule-of-law frame, a great-man frame, and a wish-fulfilment frame. None of them is lying. Each one decides in advance what counts as a fact.</p>
    <details class="cue-zh" style="margin-top:12px"><summary>本页中文对照（点击展开）</summary><span style="display:block">再看这 25 天里，中英文媒体是怎么用词的，也能看出框架如何影响我们的判断：</p><p>英文调查类媒体（《纽约时报》）：标题如“英伟达掌门被视为中国间谍阴谋目标”，用的是“国家安全恐慌”加“职场合规”的框架。它确实揭露了真实存在的内控问题，但在国安这条线上，有些未审先判。</p><p>英文自由市场制度派（《经济学人》、FT）：标题如“Jensen Huang must go”“From founder mode to bounder mode”，强调没有人可以凌驾于规则之上，批评创始人特权和总统干预。但它可能低估了创始人在技术冲刺期对供应链信用的作用。</p><p>硅谷科技圈和风投界：口号是“Stand with Jensen”“The mistake has been corrected”，用的是“伟人不可或缺”的框架。公司市值、AI 融资和开源生态都系在一个人身上，用结果来豁免程序是否公正这个问题。</p><p>中文财经和大众舆论：标题如《史诗级反转！黄仁勋11天王者归来》《皮衣刀客渡劫成功》，用的是“爽文”加“宫斗阴谋论”的框架。它习惯用“涨了就是对”来化解公司治理的问责，或者把复杂的制度博弈变成一个宫斗剧本。</p><p>补充：第一幕看到的是同一家媒体的报道一步步从出口管制审计漂向间谍阴谋；第二幕看到的是同一件事被四个舆论场各读一遍：安全框架、法治框架、伟人框架、爽文框架。没有哪一家在撒谎，每一家都提前决定了什么算事实。</span></details>
  </aside>
</section>

<!-- ==================== 12 · 12第三幕：四维公共问责判据 (inv) ==================== -->
<section class="slide inv" data-id="act3-redlines" data-layout="bento" data-role="core">
  <div class="masthead">
    <span class="kicker">第三幕 · 公共问责的边界（Where Does Public Accountability End?）</span>
    <span class="sec-tag label">避开八卦审判与私事无关论的假两难：高管私生活是否触发公共问责，看四条制度红线</span>
  </div>
  <h2 class="t-lg" data-anim="fade-up" style="margin-bottom:24px">企业家的私生活何时不再是私事：四维公共问责判据</h2>
  <div class="bento" data-stagger style="grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:22px">
    <div class="cell" style="background:rgba(255,255,255,0.06);border:1.5px solid rgba(255,255,255,0.28)">
      <div class="row between"><span class="label" style="color:var(--accent)">红线一 · Conflicts of Business Interest</span><span class="chip">商业利益冲突</span></div>
      <h3 class="t-md" style="margin:8px 0;color:var(--bg)">核心客户与稀缺配额如何分配</h3>
      <p class="body-sm" style="color:var(--bg);opacity:0.9">Megaspeed 是短时间内采购数十亿美元紧俏芯片的东南亚大客户。算力极度稀缺，拿到配额就是巨额暴利。CEO 与核心客户高管保持未公开的亲密关系，而总法律顾问 Tim Teter 曾于 2025 年就这家客户与美国商务部交涉，商业交易的公正性因此受到直接威胁。</p>
    </div>
    <div class="cell" style="background:rgba(255,255,255,0.06);border:1.5px solid rgba(255,255,255,0.28)">
      <div class="row between"><span class="label" style="color:var(--accent)">红线二 · Boss-Subordinate Power Asymmetry</span><span class="chip">上下级权力不对称</span></div>
      <h3 class="t-md" style="margin:8px 0;color:var(--bg)">双方之间有没有直接汇报与考核关系</h3>
      <p class="body-sm" style="color:var(--bg);opacity:0.9">另一位当事人 Kimberly Powell 是直接向黄仁勋汇报的医疗业务副总裁。要求披露上下级恋情，公司争的从来是薪酬、预算与晋升上的生杀大权。上司握着这些权力，隐秘关系就让其余 60 名同级直报高管处在结构性不公之中；“道德警察”的说法并不成立。</p>
    </div>
    <div class="cell" style="background:rgba(255,255,255,0.06);border:1.5px solid rgba(255,255,255,0.28)">
      <div class="row between"><span class="label" style="color:var(--accent)">红线三 · Blackmail &amp; National Security Risk</span><span class="chip">要挟与国安合规脆弱性</span></div>
      <h3 class="t-md" style="margin:8px 0;color:var(--bg)">有没有被外部势力敲诈或利用的把柄</h3>
      <p class="body-sm" style="color:var(--bg);opacity:0.9">参议员 Kevin Cramer 点破了一件事。英伟达握着受国家管制的 4 万亿美元战略算力资产，CEO 又与正接受反情报和出口管制调查的机构高管保持隐秘往来。芯片机密有没有泄露另说，这个身份组合本身就是一碰就疼的合规软肋，轻易就能被拿来施压。</p>
    </div>
    <div class="cell" style="background:rgba(196,48,27,0.22);border:2px solid var(--accent)">
      <div class="row between"><span class="label" class="label label-gold">红线四 · Truthful Disclosure Obligations</span><span class="chip solid">信息披露与合规确认违约</span></div>
      <h3 class="t-md" style="margin:8px 0;color:var(--bg)">季度合规申报与诚实披露义务是否守住了</h3>
      <p class="body-sm" style="color:var(--bg);opacity:0.95">后果最严重的一条。美国上市公司高管每季度都要签署合规确认函，承诺没有隐瞒利益冲突。黄仁勋长期未申报，10 月还公开称与黄乐的往来完全正常、毫无特殊。公司由此直接暴露在证券欺诈诉讼和高管责任险免责危机之中。</p>
    </div>
  </div>
  <aside class="notes">
    <span class="cue-tag">第二幕 · 收尾问题，交给第三幕</span><br>
    <span style="opacity:.72">用“换成普通部门经理，结论还一样吗”这句话收尾，然后交给第三幕。</span><br><br>
    <p>So a halo, like a headline, draws our conclusions for us in advance. Critical thinking asks us one question: if Jensen Huang were replaced by an ordinary department manager, would our conclusion still be the same?</p>
    <details class="cue-zh" style="margin-top:12px"><summary>本页中文对照（点击展开）</summary><span style="display:block">所以，光环和标题一样，都在替我们提前下结论。批判性思维要我们问的是：如果把黄仁勋换成一位普通的部门经理，我们的结论还会一样吗？</span></details>
  </aside>
</section>

<!-- ==================== 13 · 13第三幕：董事会前6天的法律自保机制 (base) ==================== -->
<section class="slide" data-id="act3-board-cya" data-layout="diagram" data-role="core">
  <div class="masthead">
    <span class="kicker">第三幕 · 董事会为何在 11天内前后打脸？（上）</span>
    <span class="sec-tag label">11月12日接受辞职 → 11月17日公开宣称“绝不复职”：董事会真正在意的是高管责任险与受托自保</span>
  </div>
  <h2 class="t-lg" data-anim="fade-up" style="margin-bottom:28px">前六天的“未审先斩”：Section 16 合规确认函与 D&amp;O 免责条款的传导链</h2>
  <div class="diag-row" data-anim="fade-up" data-d="150">
    <div class="diag-box">
      <div>
        <span class="label accent">第一环 · 合规函虚假陈述</span>
        <h3 class="t-md" style="margin:12px 0">Section 16 高管季度确认</h3>
        <p class="body-sm">美国上市公司审计规范要求，Section 16 核心高管每季度签署合规确认函（Quarterly Attestations），书面确认不存在与下属或重大客户/合作伙伴的未披露利益冲突。连续几个季度隐瞒多段关系，又公开淡化，构成了书面的<b>合规虚假陈述（Misrepresentation）</b>。</p>
      </div>
      <span class="label">触发点：11月11日第二段内部直属 VP 关系曝光</span>
    </div>
    <div class="diag-arrow">
      <svg data-anim="draw" viewBox="0 0 64 24" width="64" height="24" fill="none" stroke="var(--fg)" stroke-width="2.5"><path d="M4 12 H56 M44 4 L56 12 L44 20"/></svg>
    </div>
    <div class="diag-box">
      <div>
        <span class="label accent">第二环 · 保险失效与天价索赔</span>
        <h3 class="t-md" style="margin:12px 0">D&amp;O 责任险欺诈免责条款</h3>
        <p class="body-sm">高管若在季度合规函中故意隐瞒，<b>董事及高管责任险（D&amp;O Liability Insurance）的欺诈免责条款（Fraud Exclusion）</b>就可能被触发。英伟达市值蒸发逾 1 万亿美元，华尔街原告律所又发起目标数千亿美元的股东集体诉讼，这种局面下保险公司可以拒绝赔付。</p>
      </div>
      <span class="label">风险敞口：1.04 万亿美元市值蒸发与集体诉讼</span>
    </div>
    <div class="diag-arrow">
      <svg data-anim="draw" viewBox="0 0 64 24" width="64" height="24" fill="none" stroke="var(--accent)" stroke-width="2.5"><path d="M4 12 H56 M44 4 L56 12 L44 20"/></svg>
    </div>
    <div class="diag-box highlight">
      <div>
        <span class="label accent">第三环 · 独立董事的受托自保</span>
        <h3 class="t-md" style="margin:12px 0">调查完结前的迅速切割</h3>
        <p class="body-sm">独立董事个人持股极少，知情之后若不迅速行动，就要面对特拉华州公司法下的个人连带赔偿责任。于是 Wachtell 律所调查还没结案，董事会就在 11月12日火速接受辞职，11月17日再由董事长 Harvey Jones 宣布“无意让黄仁勋回任”，先把自己的法律责任切割干净。</p>
      </div>
      <span class="chip solid" style="align-self:flex-start">动因 · 受托人法律自保（Fiduciary Self-Protection）</span>
    </div>
  </div>
  <aside class="notes">
    <span class="cue-tag">ACT 3 · WHY THE BOARD ACCEPTED HIS RESIGNATION FIRST</span><br>
    "With these four standards, we can understand the board's sudden shift within 11 days.<br><br>
    On November 12, Jensen Huang stepped down. On November 17, at the Q3 earnings call, Chairman Harvey Jones publicly stated that the board unanimously accepted his resignation and had no intention of bringing him back. Why? Not because the board suddenly became puritanical moral police, but because board members worried about huge, immediate legal and financial risks for the company.<br><br>
    Specifically, under US corporate law, <b>Section 16 officers</b> must sign quarterly audit attestations confirming no undisclosed conflicts of interest. Falsifying those attestations can void <b>Directors and Officers (D&amp;O) liability insurance covenants</b>. With over $1 trillion in market cap wiped out and class-action lawyers lining up, independent directors—who hold negligible stock compared to the founder—acted out of fiduciary self-protection to sever the company's liability from the CEO's."
  </aside>
</section>

<!-- ==================== 14 · 14第三幕：后5天反转——AI央行行长与单点绑定 (alt) ==================== -->
<section class="slide alt" data-id="act3-central-bank" data-layout="stat-hero" data-role="evidence">
  <div class="masthead">
    <span class="kicker">第三幕 · 董事会为何在 11天内前后打脸？（下）</span>
    <span class="sec-tag label">11月17日 — 11月23日：“鸽派 AI 央行行长”换成“鹰派保守 CFO”，算力信贷链濒临断链</span>
  </div>
  <div class="split" style="grid-template-columns:4.8fr 7.2fr;gap:56px;align-items:center">
    <div class="stack gap-24">
      <span class="label">直接向黄仁勋一人汇报的高管人数（无二号接班人）</span>
      <div class="stat"><div class="n accent" style="font-size:190px"><span data-count="60" data-dur="550" data-suffix="人">60人</span></div></div>
      <h3 class="t-md" data-anim="fade-up">33 年不设二号人物，还握着算力信贷的阀门</h3>
      <p class="body-sm" data-anim="fade-up" data-d="150">白宫与司法部长亲自致电董事会，承诺“政府认为黄仁勋没有犯罪、不会起诉他”，董事会对国安连带责任的恐惧就此解除。一边是市值暴跌 1 万亿美元的股东怒火，一边是白宫的承诺，董事会不再等调查结案，11月23日全票请他回朝。</p>
    </div>
    <div class="stack gap-20" data-anim="fade-up" data-d="200">
      <div class="ed-card accent-border">
        <span class="label accent">机制一 · “AI 央行行长”离场引发的信贷紧缩恐慌</span>
        <h3 class="t-md">临时 CEO 的第一把火是严格审查</h3>
        <p class="body-sm">过去三年，英伟达千亿现金流被黄仁勋当成了整个 AI 产业的<b>“宽松央行行长”</b>：高负债的新兴算力云（CoreWeave、Nscale 等，贡献英伟达近 <b>24%</b> 营收）拿到芯片抵押与订单担保，OpenAI 千亿美元数据中心与华尔街 <b>5,000 亿美元</b>算力融资。临时 CEO 首席财务官 Colette Kress 作风极其谨慎，上任即宣布“严格审查未来交易”，市场又传出要重新评估 OpenAI 担保。五家上市算力云股价当日暴跌 <b>20%</b>，AI 资本开支螺旋走到去杠杆崩盘的边上。</p>
      </div>
      <div class="ed-card">
        <span class="label">机制二 · 亚洲供应链的私人信任折价与组织真空</span>
        <h3 class="t-md">台积电与 SK 海力士 20% 的 HBM 信任折价</h3>
        <p class="body-sm">台积电与 SK 海力士给英伟达的 HBM 供应价比给 AMD 低 <b>20%</b>，这份折价拴在黄仁勋三十年建立的供应链私人信用上：跟着老黄扩产，人人赚钱。公司内部，60 名副总裁平行直报一人，二号接班人空缺，一旦他不在，决策立刻陷入群龙无首的瘫痪。</p>
      </div>
    </div>
  </div>
  <aside class="notes">
    <span class="cue-tag">ACT 3 · THE "CENTRAL BANKER OF AI" &amp; THE NOV 23 REVERSAL (CLASSMATE'S SCRIPT)</span><br>
    "But by November 23, before investigations finished, the board voted unanimously to bring him back. Why?<br><br>
    Wall Street and the White House feared big damage to America's AI industry if he left. For years, Jensen Huang acted like the <b>central banker of AI</b>, supporting many cloud-computing firms—such as CoreWeave and Nscale—and large-scale AI projects like OpenAI's data centers and $500 billion in Wall Street compute financing. These neocloud businesses make up nearly a quarter (24%) of Nvidia's income. Without him, markets panicked. Nvidia's temporary CEO, CFO Colette Kress, was very cautious and signaled strict review of deals; investors feared the 'Bank of Nvidia' would suddenly tighten its money, sending five listed neocloud stocks plunging 20%.<br><br>
    Nvidia also lacks a clear second-in-command, with 60 executives reporting directly to Jensen. Long-term personal trust built by Jensen Huang keeps good partnerships with key chip suppliers like TSMC and SK Hynix, securing a 20% HBM price advantage over AMD. Experts warned Nvidia could lose one trillion dollars in market value if he departed. The US President, along with the Attorney General and Director of National Intelligence, contacted the board and said the government would not charge Jensen. Facing market pressure and government signals, the board reversed its earlier decision."
  </aside>
</section>

<!-- ==================== 15 · 15第三幕：五案横向对标 (base) ==================== -->
<section class="slide" data-id="act3-benchmark" data-layout="steps-reveal" data-role="core">
  <div class="masthead">
    <span class="kicker">第三幕 · 历史与同业横向对标</span>
    <span class="sec-tag label">别人踩中红线就永久出局，奥特曼与黄仁勋为何都能闪电复职？</span>
  </div>
  <h2 class="t-lg" data-anim="fade-up" style="margin-bottom:20px">决定命运的是不可替代性筹码与外部权力干预，违规轻重反而排在后面</h2>
  <table class="ed-table" data-anim="fade-up" data-d="150">
    <thead>
      <tr>
        <th style="width:18%">案例人物与时间</th>
        <th style="width:28%">触发事件与违规性质</th>
        <th style="width:18%">最终结局</th>
        <th style="width:36%">决定命运的核心变量对比</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><b>John Profumo</b><br>英国陆军大臣（1963）</td>
        <td>与同时结交苏联海军武官的模特发生婚外情，并在下议院撒谎隐瞒</td>
        <td><b>永久辞职退出政坛</b></td>
        <td>官方调查已经证实他<b>没有泄露任何国家机密</b>，但向议会撒谎加上潜在的国安把柄，足以终结政治生命。这也是《经济学人》拿来对标黄仁勋案的先例。</td>
      </tr>
      <tr>
        <td><b>Brian Krzanich</b><br>英特尔 CEO（2018）</td>
        <td>与下属发生过往双方自愿但违反公司“禁止上下级恋情”规定的关系</td>
        <td><b>永久辞职出局</b></td>
        <td>英特尔是传统职业经理人架构，CEO 可替代性强，董事会执行零容忍的合规准则，没有商量余地。</td>
      </tr>
      <tr>
        <td><b>Steve Easterbrook</b><br>麦当劳 CEO（2019）</td>
        <td>与员工存在未披露亲密关系，后续调查查出向董事会隐瞒多段关系</td>
        <td><b>永久解雇并追回逾亿美元遣散费，遭 SEC 处罚</b></td>
        <td>消费品巨头把品牌声誉放在最前面。后来的调查查实，他<b>向董事会虚假陈述</b>，这一条成了不可饶恕的致命一击。</td>
      </tr>
      <tr>
        <td><b>Sam Altman</b><br>OpenAI CEO（2023.11）</td>
        <td>非营利董事会指责其沟通“不总是坦诚”突发解雇</td>
        <td><b>5 天闪电复职并重组董事会</b></td>
        <td>95% 员工联署，以集体跳槽相逼，微软等核心资方同时施压。非营利董事会手里没有商业筹码。</td>
      </tr>
      <tr>
        <td><b>Jensen Huang</b><br>英伟达 CEO（2026.11）</td>
        <td>与受查客户高管及内部直属 VP 多段未披露关系，叠加出口管制调查疑云</td>
        <td class="strong-col">11 天闪电复职（背负独立国安委员会监管与标普负面观察）</td>
        <td class="strong-col">4 万亿美元市值单点绑定 + “AI 央行行长”信贷枢纽 + 台湾供应链私人信用 + 总统级直接干预（G-SIB 伟人救助）。</td>
      </tr>
    </tbody>
  </table>
  <aside class="notes">
    <span class="cue-tag">ACT 3 · HISTORICAL &amp; CORPORATE BENCHMARK COMPARISON</span><br>
    "Look at this five-case benchmark table. In 1963, British War Secretary John Profumo resigned permanently over an affair involving a model linked to a Soviet naval attaché—even though the official inquiry proved zero state secrets were leaked—because lying to Parliament and creating blackmail risk crossed an absolute line.<br><br>
    In corporate America, Intel CEO Brian Krzanich in 2018 and McDonald's CEO Steve Easterbrook in 2019 were both permanently ousted for consensual workplace relationships and misleading their boards. Why did Jensen Huang survive what killed Krzanich and Easterbrook? Not because his governance breach was smaller—it was arguably larger—but because he held a $4 trillion single-point-of-failure monopoly backed by presidential intervention."
  </aside>
</section>

<!-- ==================== 16 · 16第四幕：《经济学人》社论与“伟人救助”悖论 (hot) ==================== -->
<section class="slide hot" data-id="act4-economist" data-layout="quote" data-role="shift">
  <div class="masthead">
    <span class="kicker">第四幕 · 《经济学人》连续三周社论交锋与道德风险悖论</span>
    <span class="sec-tag label" style="color:var(--accent-ink);opacity:0.85">2026年11月14日《他必须走》→ 11月21日《严肃对待芯片间谍》→ 11月28日《黄仁勋与不受惩罚的时代》</span>
  </div>
  <div class="stack fill" style="justify-content:center;gap:28px">
    <span class="label" style="color:var(--accent-ink);opacity:0.9">《经济学人》2026年11月28日封面社论与 Schumpeter 专栏核心诊断</span>
    <p class="q" data-anim="fade-up" style="font-size:54px;line-height:1.26;max-width:1660px">“2008年政府救助的是以伟人名字命名的银行；2026年政府救助的是一个‘大到不能倒’的科技老板。从创始人模式滑向无赖模式，三层风险正坍缩于一人之身：整个美国股市依赖人工智能，人工智能依赖英伟达，而英伟达依赖黄仁勋一个人。”</p>
    <div class="cols-2" style="gap:36px;margin-top:8px" data-anim="fade-up" data-d="400">
      <div class="ed-card" style="background:rgba(0,0,0,0.22);border-color:rgba(255,255,255,0.4);color:var(--accent-ink)">
        <span class="label label-gold">正方 · 《经济学人》的制度主义警告（伟人救助的道德风险）</span>
        <p class="body-sm" style="color:var(--accent-ink)">一个 CEO 只要发现自己离开就会引发万亿崩盘，还能逼得总统和董事会来挽留，他就拿到了<b>最恶劣的逆向激励</b>。接班人可以不培养，管理权可以不分散，供应链只认个人、不认制度。公司和这个国家，就这样成了他手里的人质。</p>
      </div>
      <div class="ed-card" style="background:rgba(0,0,0,0.22);border-color:rgba(255,255,255,0.4);color:var(--accent-ink)">
        <span class="label label-gold">反方 · 风投家 Sarah Guo 在同刊撰文反驳（从技术周期与开源制衡出发）</span>
        <p class="body-sm" style="color:var(--accent-ink)">同一期《经济学人》也刊登了 Sarah Guo 的反驳。她承认英伟达应尽早规划继任，但<b>“不能借着规划继任的名义，在事实尚未查清时强行逼宫换帅”</b>。她还提到，黄仁勋承诺 5 年投入 <b>260 亿美元</b>支持开源 AI 模型，这股力量对少数闭源巨头的算力垄断形成关键制衡。</p>
      </div>
    </div>
  </div>
  <aside class="notes">
    <span class="cue-tag">ACT 4 · THE ECONOMIST'S THREE WEEKS OF COMMENTARIES (CLASSMATE'S SCRIPT)</span><br>
    "What does government intervention in a corporate board case mean for business rules and global AI competition? We can look at three sets of ideas from <i>The Economist</i>'s recent articles.<br><br>
    <b>First</b>, huge risks pile up in one place: US stock markets rely heavily on AI; AI depends mostly on Nvidia; and Nvidia depends heavily on Jensen Huang alone. Media call this <b>'savior-boss' logic</b> (or a Great-Man bailout, like 2008's G-SIB bank bailouts applied to a single human being). If a CEO knows the whole industry will suffer without him, he has little motivation to train future leaders or build stable systems. The firm and even the country may become too dependent on one single person.<br><br>
    <b>Second</b>, we need to think critically about <i>The Economist</i>'s own views. Its articles—titled <i>'Jensen Huang and the Age of Impunity'</i> and <i>'From Founder Mode to Bounder Mode'</i>—criticized this 'founder-gets-a-pass' culture in Silicon Valley and blamed presidential interference in corporate decisions. Yet other investors, such as venture capitalist Sarah Guo writing in the same issue, hold different opinions: they say we should not force a succession in the name of planning one before facts come out, noting Jensen's $26 billion commitment to open-source AI."
  </aside>
</section>

<!-- ==================== 17 · 17第四幕：《经济学人》的自相矛盾与两大地缘反讽 (inv) ==================== -->
<section class="slide inv" data-id="act4-irony" data-layout="split-media" data-role="core">
  <div class="masthead">
    <span class="kicker">第四幕 · 批判性反审视与地缘政治反讽（Geopolitical Ironies）</span>
    <span class="sec-tag label">这场十一天风波谁真正赢了？（Cui Bono?）华盛顿拿到“芯片致命开关”，北京被逼着“自主替代加速”</span>
  </div>
  <div class="split" style="grid-template-columns:6.8fr 5.2fr;gap:52px;align-items:center">
    <div class="stack gap-20">
      <div class="ed-card accent-border" data-anim="fade-up">
        <span class="label accent">思辨盲区 · 《经济学人》自身的自由市场逻辑悖论</span>
        <h3 class="t-md" style="color:var(--bg)">痛批总统电话干预董事会，同时呼吁政府在芯片里植入远程关闭开关</h3>
        <p class="body-sm" style="color:var(--bg);opacity:0.9">一篇社论里，《经济学人》站在自由市场与法治立场痛批特朗普干预企业董事会。另一篇社论里，它呼吁美国政府强制所有先进 AI 芯片安装<b>定位追踪（Telemetry）与远程关闭功能（Remote Kill Switch）</b>。让国家机器握有一键远程关停全球商业算力的权力，对自由市场的杀伤比电话干预更彻底，等于行政接管。</p>
      </div>
      <div class="ed-card" data-anim="fade-up" data-d="150">
        <span class="label" class="label label-gold">反讽一 · 华盛顿内部：保住了王位，交出了创始人自治权</span>
        <p class="body-sm" style="color:var(--bg);opacity:0.9">复职的代价，是董事会设立完全由独立董事组成的<b>国家安全与出口管制委员会</b>，另行增设直接向董事会汇报的首席合规官（CCO）。国会两党也借机加速推进《芯片安全法案（Chip Security Act）》，准备把硬件远程监控与关闭功能写进法律。</p>
      </div>
      <div class="ed-card" data-anim="fade-up" data-d="300">
        <span class="label" class="label label-gold">反讽二 · 全球算力博弈：堵不如疏的破产，与全栈国产替代的倒逼</span>
        <p class="body-sm" style="color:var(--bg);opacity:0.9">华盛顿对华强硬派与推动国产自主的力量，在这场风波里促成了同一个结果：东南亚远程算力租用与灰色转运渠道被彻底切断（Megaspeed 被列入实体清单）。海外云租用的退路一断，中国科技企业的侥幸心理反倒被消除，华为昇腾（CloudMatrix 集群）与本土软件栈（如北大团队研发、获 DeepSeek 采用的 CUDA 替代方案 TileLang）加速从推理走向全栈自主训练。</p>
      </div>
    </div>
    <div class="stack gap-20" data-anim="scale" data-d="200">
      <figure class="media" style="--ratio:16/10;border:2px solid var(--line)">
        <img src="ppt-images/05-us-capitol-congress-dusk.jpg" alt="黄昏时分的美国国会大厦全景">
        <figcaption class="cap">美国国会大厦：12月1日至3日参众两院将就黄仁勋案与《芯片安全法案》举行连环听证（CC BY-SA 3.0）</figcaption>
      </figure>
      <div class="ed-card">
        <span class="label" style="color:var(--bg)">四层出口管制封堵引出的连锁反应</span>
        <p class="body-sm" style="color:var(--bg);opacity:0.88">• 管制链条：目的地管制 → 穿透最终母公司（2026.5.31 新规）→ 终端用途知情原则 → 外国直接产品规则（FDPR）<br>• 限制每严一档，外部灰色缓冲带就窄一分，本土算力生态替代的经济与战略动力也就加码一分，这条路一旦走上去就难以回头。</p>
      </div>
    </div>
  </div>
  <aside class="notes">
    <span class="cue-tag">ACT 4 · EDITORIAL CONTRADICTION &amp; TWO GEOPOLITICAL IRONIES (CLASSMATE'S SCRIPT)</span><br>
    "There is also a striking irony inside <i>The Economist</i>'s own pages: while criticizing government meddling in business when Trump called the board, the very same magazine called for government power to mandate GPS telemetry and <b>remotely shut down commercial chips</b> via hardware kill switches.<br><br>
    <b>Third, let us see who actually benefited from this whole incident (Cui Bono?)</b>:<br>
    • <b>In the US</b>, even though Jensen Huang kept his job, stricter rules are coming. Nvidia must add new independent national-security oversight committees and a top Chief Compliance Officer answering directly to the board. And bipartisan lawmakers are pushing the <i>Chip Security Act</i> to block chip access through Southeast-Asian cloud platforms.<br>
    • <b>For global tech competition, here is the big irony</b>: Washington China-hawks and Beijing's self-reliance advocates ended up pushing the exact same outcome. These new restrictions make it much harder for Chinese companies to rent or acquire Nvidia chips via overseas cloud services like Megaspeed. This pushes Chinese tech firms to speed up development of home-grown chips (like Huawei Ascend clusters) and open-source CUDA alternatives (like TileLang), so they no longer rely on foreign tech. More limits create stronger motivation for local innovation."
  </aside>
</section>

<!-- ==================== 18 · 18结语：明日国会听证与四条思辨收获 (base) ==================== -->
<section class="slide" data-id="closing" data-layout="closing" data-role="takeaway">
  <canvas class="fx" data-fx="dots" data-gap="64"></canvas>
  <div class="masthead">
    <span class="kicker">结语 · 留给明天的问题（Epilogue &amp; Takeaways）</span>
    <span class="sec-tag label">2026年12月1日—3日国会连环听证会开启：复职只是开局，制度重构从听证会开始</span>
  </div>
  <div class="stack fill" style="justify-content:center;gap:32px">
    <div class="ed-card accent-border" data-anim="fade-up" style="background:var(--bg-2)">
      <span class="label accent">12月1日—3日国会听证会的两个核心追问，将决定黄仁勋最终的法律命运</span>
      <h2 class="t-lg" style="margin-top:6px">第一，对违规芯片流向，他当时<mark class="hl">知不知道（Did he know）</mark>？<br>第二，他有没有<mark class="hl">默许或批准（Did he allow them to happen）</mark>？</h2>
      <p class="body-sm">不知情的，不担刑事责任。知晓灰色需求、又有书面邮件明令下属禁止违规的，只算管理失察。只有在既知情又默许放行的情况下，才会触发出口管制的严重刑事追责。</p>
    </div>
    <h3 class="t-md" data-anim="fade-up" data-d="200">回看这二十五天的权力与舆论风暴，批判性思维留给我们的四个习惯：</h3>
    <div class="cols-4" data-stagger style="gap:24px">
      <div class="ed-card">
        <span class="label accent">习惯一 · 审视信源动机</span>
        <h4 class="t-md" style="font-size:30px">警惕匿名放料</h4>
        <p class="body-sm">爆炸性的匿名国安爆料来了，先问两件事：谁在此时泄密，谁从中获益。事实核查和政治操作要切开看。</p>
      </div>
      <div class="ed-card">
        <span class="label accent">习惯二 · 剥离英雄光环</span>
        <h4 class="t-md" style="font-size:30px">警惕归因偏差</h4>
        <p class="body-sm">“贝比·鲁斯”式的伟人叙事登场时，提防它把庞大工程体系的功劳记在一人头上，给这人凌驾于规则之上铺路。</p>
      </div>
      <div class="ed-card">
        <span class="label accent">习惯三 · 厘清公私边界</span>
        <h4 class="t-md" style="font-size:30px">坚守四条红线</h4>
        <p class="body-sm">谈到公众人物的私生活，猎奇式道德审判不必做，“私事无关论”也别拿来糊弄人。尺子只有一把：利益冲突与披露红线。</p>
      </div>
      <div class="ed-card">
        <span class="label accent">习惯四 · 看清制度代价</span>
        <h4 class="t-md" style="font-size:30px">拒绝单点绑架</h4>
        <p class="body-sm">万亿市值反弹的欢呼声里，把一家企业乃至一个国家的产业命脉系在一个人身上的代价，值得算清楚。</p>
      </div>
    </div>
  </div>
  <div class="row between a-end" style="margin-top:16px">
    <span class="label">Critical Thinking Group Presentation · Thank You &amp; Questions Welcome</span>
  </div>
  <aside class="notes">
    <span class="cue-tag">EPILOGUE · QUESTIONS FOR TOMORROW &amp; TAKEAWAYS (CLASSMATE'S SCRIPT)</span><br>
    "Jensen Huang's return after 11 days is not the end of the story. Tomorrow, from December 1 to 3, the US Congress will hold multi-day hearings. Lawmakers will ask two core legal questions: <b>First, did Jensen Huang know about improper chip transfers? Second, did he allow them to happen?</b><br><br>
    From this 25-day event, we learn four lasting critical-thinking lessons:<br>
    1. <b>Treat anonymous online and intelligence reports with caution</b>—always ask who leaked it and why now.<br>
    2. <b>Do not over-glorify one single hero</b> or let the Halo Effect excuse governance failures.<br>
    3. <b>Separate private life from public duties</b> using clear institutional rules on conflict of interest and disclosure.<br>
    4. <b>Remember the high institutional price</b> when an entire company and a multi-trillion-dollar industry lean too much on one single person.<br><br>
    Thank you very much! We welcome your questions."
  </aside>
</section>

</main></div>
<script>
/*@@RUNTIME@@*/
/* ===== 双屏窗口联动与远控视频叠层 ===== */
(() => {
  'use strict';
  const bridgeApp = 'jh-critical-thinking-v1';
  const qs = new URLSearchParams(location.search);
  let viewerMode = qs.get('view') || (qs.has('preview') ? 'preview' : 'standalone');
  let sessionToken = qs.get('session') || 'default-session';
  let bridgeHost = viewerMode === 'preview' ? window.parent : window.opener;
  const messageOrigin = location.protocol === 'file:' ? '*' : location.origin;
  const sameOrigin = val => val === location.origin || (location.protocol === 'file:' && (val === 'null' || val === 'file://'));
  const bcast = viewerMode !== 'preview' && 'BroadcastChannel' in window ? new BroadcastChannel(bridgeApp) : null;

  // 注入隐藏的全屏视频播放叠层（不在幻灯片页面上占位，仅当演讲者控制台点击播放视频时在放映屏全屏弹出）
  const vm = document.createElement('div');
  vm.id = 'videoModal';
  vm.hidden = true;
  vm.innerHTML = `
    <div class="vm-bar">
      <span class="vm-title" id="vmTitle">课堂破冰视频</span>
      <button type="button" class="vm-close" id="vmCloseBtn">✕ 关闭视频回到幻灯片 (Esc)</button>
    </div>
    <video id="remoteVideo" controls playsinline preload="metadata"></video>
  `;
  document.body.appendChild(vm);

  const video = document.getElementById('remoteVideo');
  const vmTitle = document.getElementById('vmTitle');
  const vmCloseBtn = document.getElementById('vmCloseBtn');
  let videoURL = null, currentVideoName = '', mediaBlocked = false, lastMediaNotice = 0;
  let navigationRevision = null, playRequest = 0;

  // 解析 URL 中携带的目标外接显示器几何坐标
  const requestedScreen = (() => {
    if (qs.get('screenLeft') === null) return null;
    const left = Number(qs.get('screenLeft')), top = Number(qs.get('screenTop'));
    if (!Number.isFinite(left) || !Number.isFinite(top)) return null;
    return {
      left, top,
      width: Number(qs.get('screenWidth')) || 1280,
      height: Number(qs.get('screenHeight')) || 720,
      label: qs.get('screenLabel') || ''
    };
  })();
  let screenTarget = requestedScreen;

  function statePacket() {
    const { cur, step } = window.__deck;
    return {
      index: cur,
      beat: step,
      blackout: document.body.classList.contains('blackout'),
      media: {
        loaded: !!video.getAttribute('src'),
        name: currentVideoName,
        open: !vm.hidden,
        playing: !vm.hidden && !video.paused,
        time: video.currentTime || 0,
        duration: Number.isFinite(video.duration) ? video.duration : 0,
        blocked: mediaBlocked
      }
    };
  }

  function sendPresenter(type = 'state') {
    if (viewerMode !== 'audience') return;
    const pkt = { app: bridgeApp, session: sessionToken, type, role: viewerMode, revision: navigationRevision, state: statePacket() };
    if (bridgeHost && !bridgeHost.closed) bridgeHost.postMessage(pkt, messageOrigin);
    else bcast?.postMessage(pkt);
  }

  window.addEventListener('deckchange', () => sendPresenter());
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && !vm.hidden) {
      e.preventDefault();
      e.stopImmediatePropagation();
      closeVideoModal();
    }
  }, true);

  // 当在主 PPT 页面按 P 键时：打开独立的演讲者控制台窗口，并把当前窗口转为放映屏（两个独立浏览器窗口！）
  window.addEventListener('keydown', e => {
    if (viewerMode === 'standalone' && e.key.toLowerCase() === 'p' && !e.metaKey && !e.ctrlKey && !e.altKey) {
      e.preventDefault();
      e.stopImmediatePropagation();
      launchSeparatePresenter();
    }
  }, true);

  function launchSeparatePresenter() {
    const d = window.__deck || { cur: 0 };
    const token = crypto.randomUUID ? crypto.randomUUID() : String(Date.now());
    const url = new URL('index.html', location.href);
    url.search = new URLSearchParams({
      view: 'presenter',
      start: String((d.cur || 0) + 1),
      beat: String(d.step || 0),
      session: token,
      fromDeck: '1'
    });
    const controller = window.open(url.href, 'jh-presenter-' + token, 'popup,width=1380,height=900');
    if (!controller) {
      location.href = url.href;
      return;
    }
    sessionToken = token;
    bridgeHost = controller;
    viewerMode = 'audience';
    document.body.classList.add('audience-view', 'no-trans');
    const audienceUrl = new URL(location.href);
    audienceUrl.searchParams.set('view', 'audience');
    audienceUrl.searchParams.set('session', token);
    history.replaceState(null, '', audienceUrl);
    updateAudienceTools();
    startAudienceSync();
  }

  // 视频载入与播放控制
  function loadVideoSource(srcUrl, titleText, posterUrl) {
    video.pause();
    if (videoURL) URL.revokeObjectURL(videoURL);
    videoURL = null;
    video.removeAttribute('poster');
    if (posterUrl) video.poster = posterUrl;
    else if (srcUrl.includes('billions')) video.poster = 'ppt-images/06-billions-s1e6-bobby-on-cabinet.jpg';
    else if (srcUrl.includes('jensen')) video.poster = 'ppt-images/12-jensen-huang-return-nvidia-lobby.jpg';
    video.src = srcUrl;
    video.load();
    currentVideoName = titleText || srcUrl.split('/').pop();
    vmTitle.textContent = currentVideoName;
  }

  function assignVideoBlob(file) {
    if (!file) return;
    video.pause();
    if (videoURL) URL.revokeObjectURL(videoURL);
    videoURL = URL.createObjectURL(file);
    video.removeAttribute('poster');
    video.src = videoURL;
    video.load();
    currentVideoName = file.name;
    vmTitle.textContent = currentVideoName;
  }

  async function playRemoteVideo(srcUrl, titleText) {
    const request = ++playRequest;
    if (srcUrl) loadVideoSource(srcUrl, titleText);
    if (!video.getAttribute('src')) return;
    vm.hidden = false;
    mediaBlocked = false;
    video.muted = false;
    try {
      await video.play();
    } catch (error) {
      if (request !== playRequest) return;
      mediaBlocked = error.name === 'NotAllowedError';
      if (mediaBlocked) {
        video.muted = true;
        await video.play().catch(() => {});
      }
    }
    if (request !== playRequest) return;
    updateAudienceTools();
    sendPresenter();
  }

  function closeVideoModal(announce = true) {
    ++playRequest;
    video.pause();
    vm.hidden = true;
    mediaBlocked = false;
    updateAudienceTools();
    if (announce) sendPresenter();
  }
  vmCloseBtn.onclick = () => closeVideoModal();

  function placeAudience(screen) {
    if (!screen) return;
    screenTarget = screen;
    try {
      window.moveTo(Math.round(screen.left), Math.round(screen.top));
      window.resizeTo(Math.round(screen.width), Math.round(screen.height));
    } catch (_) {}
  }

  function enterFullscreen() {
    if (document.fullscreenElement) return;
    document.documentElement.requestFullscreen?.().catch(() => {});
  }

  function updateAudienceTools() {
    let tools = document.getElementById('audienceTools');
    if (viewerMode !== 'audience') { if (tools) tools.remove(); return; }
    if (!tools) {
      tools = document.createElement('div');
      tools.id = 'audienceTools';
      tools.className = 'audience-tools';
      tools.innerHTML = '<button type="button" id="audFsBtn">⛶ 全屏放映</button><button type="button" id="audPlayBtn" hidden>🔊 点击开启视频声音</button>';
      document.body.appendChild(tools);
      document.getElementById('audFsBtn').onclick = () => enterFullscreen();
      document.getElementById('audPlayBtn').onclick = () => playRemoteVideo();
    }
    document.getElementById('audFsBtn').hidden = !!document.fullscreenElement;
    document.getElementById('audPlayBtn').hidden = !mediaBlocked;
  }

  function handleCommand(m, srcWin) {
    if (!m || m.app !== bridgeApp || m.session !== sessionToken || viewerMode === 'standalone') return;
    if (srcWin && bridgeHost && srcWin !== bridgeHost) return;
    if (viewerMode === 'preview') {
      if (srcWin === window.parent && m.action === 'set' && Number.isInteger(m.index)) {
        window.__deck.go(m.index, m.beat);
      }
      return;
    }
    if (srcWin) bridgeHost = srcWin;
    if (m.type === 'hello') { sendPresenter('ready'); return; }
    if (m.type !== 'command') return;

    const d = window.__deck;
    if (m.action === 'set' && Number.isInteger(m.index)) {
      navigationRevision = m.revision;
      if (!vm.hidden && m.index !== d.cur) closeVideoModal(false);
      document.body.classList.toggle('blackout', !!m.blackout);
      if (m.index !== d.cur || m.beat !== d.step) {
        d.go(m.index, m.beat);
        return; // deckchange reports the new position immediately.
      }
    } else if (m.action === 'blackout') {
      navigationRevision = m.revision;
      document.body.classList.toggle('blackout', !!m.value);
    } else if (m.action === 'place' || m.action === 'fill') {
      placeAudience(m.screen || screenTarget);
    } else if (m.action === 'video-play') {
      if (m.file instanceof Blob) assignVideoBlob(m.file);
      playRemoteVideo(m.url, m.title);
    } else if (m.action === 'video-pause') {
      ++playRequest;
      video.pause();
    } else if (m.action === 'video-close') {
      closeVideoModal(false);
    } else if (m.action === 'video-seek' && Number.isFinite(m.time)) {
      video.currentTime = Math.max(0, Math.min(m.time, video.duration || 0));
    } else if (m.action === 'close') {
      closeVideoModal(false);
      sendPresenter('closed');
      window.close();
      return;
    }
    sendPresenter();
  }

  window.addEventListener('message', e => {
    if (sameOrigin(e.origin)) handleCommand(e.data, e.source);
  });
  bcast?.addEventListener('message', e => handleCommand(e.data, null));

  ['loadedmetadata', 'play', 'pause', 'ended', 'error'].forEach(ev => video.addEventListener(ev, () => sendPresenter()));
  video.addEventListener('timeupdate', () => {
    if (Date.now() - lastMediaNotice > 500) { lastMediaNotice = Date.now(); sendPresenter(); }
  });
  document.addEventListener('fullscreenchange', updateAudienceTools);

  function startAudienceSync() {
    sendPresenter('ready');
    setInterval(() => sendPresenter(), 1000);
  }

  if (viewerMode === 'audience') {
    placeAudience(requestedScreen);
    updateAudienceTools();
    startAudienceSync();
  }
})();
</script>
</body>
</html>
"""

final_html = (
    slides_html
    .replace("/*@@BASE_CSS@@*/", base_css)
    .replace("/*@@CUSTOM_CSS@@*/", custom_css)
    .replace("/*@@RUNTIME@@*/", runtime_js)
)

out_file = OUT_DIR / "slides.html"
out_file.write_text(final_html, encoding="utf-8")
print(f"Generated {out_file} ({len(final_html)//1024} KB)")
