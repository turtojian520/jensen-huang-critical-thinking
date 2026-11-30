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
     "if (low || isPreview)"),
    ("if (on && !low) inst.start();", "if (on && !low && !isPreview) inst.start();"),
    ("if (!remote && chan) chan.postMessage({ t: 'go', i: cur, s: step }); }",
     """if (!remote && chan && !document.body.classList.contains('audience-view')) chan.postMessage({ t: 'go', i: cur, s: step });
  window.dispatchEvent(new Event('deckchange'));
}"""),
    ("if (e.data && e.data.t === 'go')", "if (!document.body.classList.contains('audience-view') && e.data && e.data.t === 'go')"),
    ("render(Math.min(start, N - 1), 0);",
     """if (qs.get('view') === 'audience') document.body.classList.add('audience-view');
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
  --pyramid-tier3: #5c1f17;
}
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
  color: var(--fg);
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
  color: var(--fg);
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

/* ===== 《The Last Boring Slide》非传统丝滑空间运镜转场（按每页 data-cam 定制 3D 镜头轨迹） ===== */
[data-transition] .slide.past {
  opacity: 0;
  transform: translate3d(-4.5%, -1.5%, -140px) scale(0.95) rotateY(3.5deg);
}
[data-transition] .slide.future {
  opacity: 0;
  transform: translate3d(5.5%, 1.8%, 90px) scale(1.04) rotateY(-3.5deg);
}
[data-transition] .slide[data-cam="depth-dive"].past {
  transform: translate3d(0, -3%, 180px) scale(1.09);
}
[data-transition] .slide[data-cam="depth-dive"].future {
  transform: translate3d(0, 4%, -220px) scale(0.89);
}
[data-transition] .slide[data-cam="vertical-lift"].past {
  transform: translate3d(0, -8%, -100px) scale(0.96);
}
[data-transition] .slide[data-cam="vertical-lift"].future {
  transform: translate3d(0, 8%, -60px) scale(0.96);
}
[data-transition] .slide[data-cam="zoom-pullout"].past {
  transform: translate3d(-3%, 0, -240px) scale(0.88);
}
[data-transition] .slide[data-cam="zoom-pullout"].future {
  transform: translate3d(3%, 0, 160px) scale(1.08);
}

/* 跨页纯色渐变呼吸帷幕（让浅底与深底切换如电影叠化般柔和，绝无闪白刺眼） */
.slide::before {
  content: "";
  position: absolute;
  inset: 0;
  z-index: 0;
  pointer-events: none;
  background: radial-gradient(120% 95% at 18% 15%, color-mix(in srgb, var(--accent) 7%, transparent), transparent 68%);
  opacity: 0;
  transition: opacity 1.1s var(--ease);
}
.slide.active::before {
  opacity: 1;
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

/* ===== 顶部连续叙事星轨（#narrativeThread：把 18 页串联为一条连续演进的电影时间轴） ===== */
.narrative-thread {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  height: 44px;
  z-index: 45;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 42px;
  background: rgba(18, 16, 13, 0.88);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid rgba(235, 185, 86, 0.32);
  color: #f4efe6;
  font: 700 13.5px/1 var(--font-body);
  pointer-events: none;
}
body.preview .narrative-thread {
  display: none !important;
}
.nt-acts {
  display: flex;
  align-items: center;
  gap: 28px;
}
.nt-act {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  color: #b7b0a2;
  transition: color 0.4s ease, transform 0.4s ease;
}
.nt-act i {
  display: inline-block;
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: #5e584d;
  transition: background 0.4s ease, box-shadow 0.4s ease, transform 0.4s ease;
}
.nt-act.active {
  color: #f7f3eb;
  transform: translateY(-0.5px);
}
.nt-act.active i {
  background: #ebb956;
  box-shadow: 0 0 10px #ebb956;
  transform: scale(1.3);
}
.nt-act.done {
  color: #d6cfc2;
}
.nt-act.done i {
  background: #c4513d;
}
.nt-laser {
  position: absolute;
  left: 0;
  bottom: -1px;
  height: 2.5px;
  width: calc(var(--prog, 0) * 100%);
  background: linear-gradient(90deg, #8f1a0b, #ebb956);
  transition: width 0.65s cubic-bezier(0.19, 1, 0.22, 1);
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
.t-md   { font-size: 33px; line-height: 1.3;  font-weight: 900; color: var(--fg); }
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
  color: var(--fg);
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
  color: var(--fg);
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
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@600;700;900&display=swap" rel="stylesheet">
<style>
/*@@BASE_CSS@@*/
/*@@CUSTOM_CSS@@*/
</style>
</head>
<body>

<!-- 顶部连续叙事星轨：贯穿全部 18 页的视觉脊梁，随翻页丝滑推进 -->
<header class="narrative-thread" id="narrativeThread" aria-hidden="true">
  <div class="nt-acts">
    <span class="nt-act active" data-part="1"><i></i>序幕 · 镜像与万亿过山车 (01–04)</span>
    <span class="nt-act" data-part="2"><i></i>第一幕 · 认识论分光与信源审计 (05–08)</span>
    <span class="nt-act" data-part="3"><i></i>第二幕 · 贝比·鲁斯与光环双标 (09–11)</span>
    <span class="nt-act" data-part="4"><i></i>第三幕 · 四条红线与 AI 央行行长 (12–15)</span>
    <span class="nt-act" data-part="5"><i></i>第四幕 · 经济学人悖论与国会听证 (16–18)</span>
  </div>
  <span id="ntSceneTag" style="color:var(--dark-gold);font-weight:900">SCENE 01 / 18 · THE SOVEREIGN PARADOX</span>
  <div class="nt-laser"></div>
</header>

<div class="deck-viewport"><main class="deck-stage" id="stage">

<!-- ==================== 01 · 封面 COVER (inv · 破壁深空 + 纯色渐变蒙版肖像) ==================== -->
<section class="slide inv grain" data-id="cover" data-layout="cover" data-role="hook" data-cam="depth-dive" data-part="1">
  <div class="scrim-backdrop pos-right">
    <img src="ppt-images/01-jensen-huang-leather-jacket-stanford-2026.jpg" alt="2026年黄仁勋身穿黑皮衣在斯坦福大学">
  </div>
  <canvas class="fx" data-fx="flow" data-count="260"></canvas>
  <div class="masthead">
    <span class="kicker" data-anim="fade">批判性思维课程深度案例汇报 · 2026年11月30日</span>
    <span class="sec-tag label" data-anim="fade" data-d="120">英文授课展示 · 高定视觉重构版</span>
  </div>
  <div class="split" style="grid-template-columns:7.3fr 4.7fr;gap:56px;align-items:center">
    <div class="stack gap-24">
      <div class="row gap-16" data-anim="fade-up">
        <span class="chip solid">4.2 万亿美元算力帝国</span>
        <span class="chip">11 天辞职与全票复职风暴</span>
      </div>
      <h1 class="t-hero" data-anim="split" style="font-size:96px">当“大到不能倒”<br>变成“大到不能管”</h1>
      <p class="lead" data-anim="fade-up" data-d="280">黄仁勋十一天去留风暴的批判性解构：剥开国安爆料与英雄光环，直击公司治理危机和地缘算力博弈。</p>
      <div class="cols-2" style="gap:18px;margin-top:6px" data-anim="fade-up" data-d="420">
        <div class="ed-card accent-border" style="padding:18px 22px">
          <span class="label label-gold">第一幕 &amp; 第二幕</span>
          <p class="body-sm">切开商业合规与机密泄密两条平行线，审视《纽约时报》框架漂移与“贝比·鲁斯”光环双标。</p>
        </div>
        <div class="ed-card" style="padding:18px 22px">
          <span class="label label-gold">第三幕 &amp; 第四幕</span>
          <p class="body-sm">拆解高管私生活四条制度红线与“AI 央行行长”单点绑定，复盘《经济学人》三周社论交锋。</p>
        </div>
      </div>
    </div>
    <figure class="media masked-photo" style="--ratio:4/3" data-anim="scale" data-d="200">
      <img src="ppt-images/01-jensen-huang-leather-jacket-stanford-2026.jpg" alt="2026年4月黄仁勋身穿标志性黑皮衣在斯坦福大学被学生簇拥">
      <figcaption class="cap">2026年4月斯坦福大学：身穿黑皮衣的“硅谷算力教主”黄仁勋（CC BY 4.0）</figcaption>
    </figure>
  </div>
  <div class="row between a-end" style="margin-top:18px">
    <span class="label">时间坐标：2026年10月28日 — 11月30日（美国国会参众两院连环听证会前夜）</span>
    <span class="label label-gold">按 P 键开启主屏英文控制台与双视频远控 · 按 O 键总览 18 幕</span>
  </div>
  <aside class="notes">
    <span class="cue-tag">PROLOGUE · COLD OPEN (THE ECONOMIST EDITORIAL STYLE)</span><br>
    <b>Key Thesis</b>: When "too big to fail" mutates into "too central to govern."<br><br>
    "In the morality plays of modern capitalism, no institution is supposed to be larger than the law, and no chief executive more indispensable than the board that employs him. Yet over eleven feverish days in November 2026, Nvidia—the $4.2 trillion sovereign of artificial intelligence—staged a drama that turned both propositions on their head.<br><br>
    When 'too big to fail' mutates into 'too central to govern,' corporate governance ceases to be a system of rules and becomes a game of chicken. Good morning, everyone. Today our group will apply Critical Thinking to dissect the eleven-day resignation and reinstatement of Jensen Huang."
  </aside>
</section>

<!-- ==================== 02 · 序幕一：美剧《亿万》混剪剧场 (base · 蒙版胶片画廊) ==================== -->
<section class="slide" data-id="prologue-billions" data-layout="split-media" data-role="hook" data-cam="lateral-pan" data-part="1">
  <div class="scrim-backdrop pos-right">
    <img src="ppt-images/11-billions-s7e12-bobby-on-desk-axe-global.jpg" alt="阿克斯资本全球重启背景蒙版">
  </div>
  <div class="masthead">
    <span class="kicker">序幕 · 戏剧与现实的镜像（上）</span>
    <span class="sec-tag label">华尔街商战剧《亿万》：第一季办公柜反击 × 第七季大结局旗舰基金绝地翻盘</span>
  </div>
  <div class="split" style="grid-template-columns:5.1fr 6.9fr;gap:48px;align-items:center">
    <div class="stack gap-20">
      <span class="chip solid" style="align-self:flex-start">课堂破冰视频 1 · 演讲者控制台一键投放</span>
      <h2 class="t-lg" data-anim="fade-up">好莱坞编剧笔下的<br>“超级创始人不死神话”</h2>
      <div class="ed-card accent-border" data-anim="fade-up" data-d="150">
        <div class="row between"><span class="label accent">第一幕高潮 · S01E06 (00:00–01:25)</span><span class="label">办公柜顶宣战</span></div>
        <p class="body-sm">面对联邦检察官逼宫退位，只穿连帽衫的创始人鲍比（Bobby Axelrod）跃上办公柜顶集结全员：<i>“任何企图搞垮我们房子的人，都会眼睁睁看着他们自己的房子先塌！”</i></p>
      </div>
      <div class="ed-card" data-anim="fade-up" data-d="280">
        <div class="row between"><span class="label accent">终局神反转 · S07E12 (01:25–05:00)</span><span class="label">旗舰基金抄底翻三倍</span></div>
        <p class="body-sm">被继任者 Mike Prince 挤走后，鲍比联手总检察官杀回交易大厅将篡位者清零。面对老部下 Dollar Bill 质问<i>“我们的钱全跟着陪葬了”</i>，他亮出提前把员工资金转入<b>“旗舰基金（Admirals Fund）”</b>底部抄底翻三倍的底牌，再度跃上办公桌宣布 <b>Axe Global</b> 重夺王座。</p>
      </div>
    </div>
    <div class="stack gap-14" data-anim="scale" data-d="180">
      <div class="frame-grid-4" style="gap:16px">
        <figure class="media masked-photo" style="--ratio:16/9">
          <img src="ppt-images/06-billions-s1e6-bobby-on-cabinet.jpg" alt="亿万第一季第六集鲍比站在办公柜顶上集结全员反击">
          <figcaption class="cap">S01E06 · 跃上办公柜集结反击</figcaption>
        </figure>
        <figure class="media masked-photo" style="--ratio:16/9">
          <img src="ppt-images/07-billions-s7e12-takedown-mike-prince.jpg" alt="亿万第七季大结局鲍比联手检察官当众清算篡位者普林斯">
          <figcaption class="cap">S07E12 · 杀回大厅清算篡位者</figcaption>
        </figure>
        <figure class="media masked-photo" style="--ratio:16/9">
          <img src="ppt-images/09-billions-s7e12-admirals-fund-magnum-opus.jpg" alt="鲍比揭晓旗舰基金暗度陈仓抄底神操作">
          <figcaption class="cap">S07E12 · 旗舰基金抄底巅峰之作</figcaption>
        </figure>
        <figure class="media masked-photo" style="--ratio:16/9">
          <img src="ppt-images/11-billions-s7e12-bobby-on-desk-axe-global.jpg" alt="鲍比再次站上办公桌宣布阿克斯资本全球新总部重启">
          <figcaption class="cap">S07E12 · 重返办公桌宣布王者归来</figcaption>
        </figure>
      </div>
      <p class="label">▲ 《亿万》（Billions）第一季与第七季大结局跨季首尾呼应四幕剧照（带中英双语字幕）</p>
    </div>
  </div>
  <aside class="notes">
    <span class="cue-tag">PROLOGUE · VIDEO 1 INTRO &amp; COMMENTARY (ECONOMIST STYLE)</span><br>
    <b>Action</b>: Play Video 1 (<code>billions-bobby-return-supercut.mp4</code>). After playback, deliver:<br><br>
    "Consider first what you just watched from <i>Billions</i>, television's sharpest satire of Wall Street hubris. Its protagonist, Bobby Axelrod, is the archetype of the buccaneer founder: clad in a concert T-shirt and hoodie rather than a suit. In Season 1, besieged by federal prosecutors demanding his resignation, he climbs atop an office cabinet to rally his troops into a war machine.<br><br>
    By the Season 7 finale, having been exiled from his own firm by a sanctimonious successor, Mike Prince, Axelrod pulls off what television writers love and corporate compliance officers dread. Striking a quiet alliance with the US Attorney, he marches back onto his trading floor, wipes out his rival, and confronts his furious lieutenant, Dollar Bill, who complains that the employees' capital was obliterated in the crash. With a thin smile, Axelrod reveals his 'magnum opus': three days earlier, he had siphoned every dollar of employee money into the Admirals Fund to buy the bottom, tripling their wealth overnight before climbing back onto a desk to proclaim the rebirth of Axe Global."
  </aside>
</section>

<!-- ==================== 03 · 序幕二：硅谷现实对照 (alt · 双重视觉蒙版对撞) ==================== -->
<section class="slide alt" data-id="prologue-reality" data-layout="versus" data-role="shift" data-cam="vertical-lift" data-part="1">
  <div class="scrim-backdrop ambient-full">
    <img src="ppt-images/03-nvidia-headquarters-santa-clara.jpg" alt="加州圣克拉拉英伟达全球总部背景蒙版">
  </div>
  <div class="masthead">
    <span class="kicker">序幕 · 戏剧与现实的镜像（下）</span>
    <span class="sec-tag label">2026年11月30日英伟达圣克拉拉总部中庭：好莱坞爽文与制度现实的裂缝</span>
  </div>
  <div class="split" style="grid-template-columns:4.3fr 7.7fr;gap:42px;align-items:center">
    <div class="cols-2" style="gap:16px" data-anim="left">
      <figure class="media masked-photo" style="width:100%;height:590px;aspect-ratio:auto">
        <img src="ppt-images/12-jensen-huang-return-nvidia-lobby.jpg" alt="2026年11月30日黄仁勋重返英伟达总部三层中庭与员工拥抱">
        <figcaption class="cap">三层中庭齐呼“JENSEN!”</figcaption>
      </figure>
      <figure class="media masked-photo" style="width:100%;height:590px;aspect-ratio:auto">
        <img src="ppt-images/14-jensen-navy-cardigan-speech.jpg" alt="黄仁勋脱下黑皮衣换上深蓝开衫在中庭致辞">
        <figcaption class="cap">脱下黑皮衣换上深蓝开衫</figcaption>
      </figure>
    </div>
    <div class="stack gap-18" data-anim="right" data-d="140">
      <span class="chip solid" style="align-self:flex-start">课堂破冰视频 2 · 35 秒重返总部现场纪实</span>
      <h2 class="t-lg" style="font-size:46px">人回来了，三层中庭欢呼震天<br>但那件穿了三十年的<mark class="hl">黑色皮衣脱下了</mark></h2>
      <div class="cols-2" style="gap:20px">
        <div class="ed-card">
          <span class="label">表层叙事 · 逐帧复刻《亿万》爽文</span>
          <h3 class="t-md" style="font-size:31px">总统致电与全票归位</h3>
          <p class="body-sm">因多段未披露关系于 11月12日辞职、11月17日被董事会宣布“绝不复职”的黄仁勋，在特朗普总统亲自致电董事会后于 11月23日全票复职。重返总部当天，数百名员工围满三层中庭高呼其名，他拥抱下属高喊“Let's get to work!”。</p>
        </div>
        <div class="ed-card accent-border">
          <span class="label accent">深层裂缝 · 爽文背后的制度创伤</span>
          <h3 class="t-md" style="font-size:31px">心理治疗与标普负面预警</h3>
          <p class="body-sm">黄仁勋脱下象征“创始人无所不能”的黑皮衣，换上低调深蓝开衫，在全员大会坦言正接受<b>每日心理治疗（daily therapy）</b>。48 小时后，标普全球（S&amp;P Global）将英伟达列入<b>负面信用观察名单</b>，股价随后三天回吐 11%。</p>
        </div>
      </div>
      <figure class="media masked-photo" style="--ratio:16/3.8;max-height:175px">
        <img src="ppt-images/03-nvidia-headquarters-santa-clara.jpg" alt="加州圣克拉拉英伟达全球总部大楼外景">
        <figcaption class="cap">风暴中心：美国加州圣克拉拉英伟达（NVIDIA）全球总部（Wikimedia Commons, CC BY-SA 4.0）</figcaption>
      </figure>
    </div>
  </div>
  <aside class="notes">
    <span class="cue-tag">PROLOGUE · VIDEO 2 REALITY CHECK (ECONOMIST STYLE)</span><br>
    <b>Action</b>: Play Video 2 (<code>jensen-huang-return-hq.mp4</code>, 35s). Then deliver:<br><br>
    "When <i>Billions</i> aired, critics dismissed it as pure Hollywood fantasy—an entertaining fable of founder impunity that could never survive the compliance apparatus of a public mega-cap. Then came reality in Santa Clara.<br><br>
    Just eleven days after resigning over undisclosed personal entanglements—and six days after his chairman solemnly assured Wall Street he would never return—Jensen Huang walked back into Nvidia's three-storey atrium after President Trump personally telephoned the board. Hundreds of engineers lined the balconies chanting his name; Mr Huang hugged his staff and shouted, 'Let's get to work!' Life had imitated Showtime almost frame for frame—save for one telling visual clue.<br><br>
    Look closely at what Mr Huang is wearing. The black leather jacket he had worn for three decades as the armour of Silicon Valley's 'Founder Mode' was gone, replaced by a penitent navy cardigan. At the company all-hands, he confessed to undergoing daily therapy. Within forty-eight hours, S&P Global placed Nvidia on CreditWatch Negative, and the stock gave back 11%."
  </aside>
</section>

<!-- ==================== 04 · 序幕三：25天万亿过山车数据破框 (inv · The Last Boring Slide 数据破框机关) ==================== -->
<section class="slide inv" data-id="prologue-rollercoaster" data-layout="stat-hero" data-role="evidence" data-cam="depth-dive" data-part="1">
  <div class="scrim-backdrop pos-right">
    <img src="ppt-images/03-nvidia-headquarters-santa-clara.jpg" alt="英伟达总部夜色蒙版">
  </div>
  <div class="masthead">
    <span class="kicker">序幕 · 数据破框与万亿市值震荡（Chart Escape）</span>
    <span class="sec-tag label">2026年10月28日 — 11月27日：人类商业史上最昂贵的“十一天人事实验”</span>
  </div>
  <div class="split" style="grid-template-columns:4.5fr 7.5fr;gap:48px;align-items:center">
    <div class="stack gap-20">
      <span class="label label-gold">11月23日复职当天单日市值暴涨（美元）</span>
      <div class="stat"><div class="n accent" style="font-size:158px">+$<span data-count="952" data-dur="600" data-suffix="B">952B</span></div></div>
      <h3 class="t-md" data-anim="fade-up">单日拉升 9,520 亿美元（+28.7%）<br>刺穿常规坐标框的极端波动</h3>
      <p class="body-sm" data-anim="fade-up" data-d="140">短短 25 天内，英伟达市值先从 4.22 万亿峰值砸穿底线至 3.18 万亿（蒸发 <b>1.04 万亿美元</b>），又在总统电话干预当天暴涨 <b>9,520 亿美元</b>冲破画框顶界，随后三天因评级预警再度回撤 <b>11%</b>。</p>
      <div class="row gap-16" data-anim="fade-up" data-d="240">
        <span class="chip solid">最大回撤 -24.5% (-$1.04T)</span>
        <span class="chip">复职余震 -11.0% (-$470B)</span>
      </div>
    </div>
    <div class="stack gap-14" data-anim="fade-up" data-d="180">
      <div class="ed-card" style="padding:26px 28px;overflow:visible">
        <div class="row between" style="margin-bottom:8px">
          <span class="label label-gold">NVDA 25天股价破框轨迹（虚线框为传统蓝筹股 ±5% 常规波动框）</span>
          <span class="label">峰值 $175.40 / 谷底 $131.05</span>
        </div>
        <svg class="hero-graphic" data-anim="draw" viewBox="0 0 920 420" style="width:100%;height:375px;overflow:visible" aria-label="英伟达股价破框走势图">
          <!-- 传统常规波动小坐标框（被暴跌与暴涨双向刺穿） -->
          <rect x="65" y="95" width="820" height="125" fill="rgba(235,185,86,0.06)" stroke="var(--line)" stroke-width="2" stroke-dasharray="10 8"/>
          <text x="82" y="122" fill="var(--fg-2)" font-size="18" font-weight="bold">传统万亿巨头常规波动框 (±5% 正常治理区间)</text>
          <!-- 破框警示带 -->
          <line x1="65" y1="325" x2="885" y2="325" stroke="var(--coral)" stroke-opacity="0.45" stroke-width="1.5" stroke-dasharray="6 6"/>
          <text x="12" y="102" fill="var(--fg-2)" font-size="18" font-weight="bold">$168</text>
          <text x="12" y="218" fill="var(--fg-2)" font-size="18" font-weight="bold">$152</text>
          <text x="12" y="330" fill="var(--coral)" font-size="18" font-weight="bold">$131</text>
          <!-- 破框暴跌阴影与破框暴涨轨迹 -->
          <path d="M 75,68 L 165,152 L 265,228 L 355,254 L 455,296 L 545,325 L 625,290 L 715,28 L 805,112 L 875,158" fill="none" stroke="var(--dark-gold)" stroke-width="6.5"/>
          <!-- 关键拐点 -->
          <circle cx="75" cy="68" r="7" fill="var(--dark-ink)"/>
          <text x="55" y="42" fill="var(--dark-ink)" font-size="18" font-weight="bold">10.28 基准 $173.5 ($4.22T)</text>
          <circle cx="165" cy="152" r="7" fill="var(--coral)"/>
          <text x="125" y="185" fill="var(--dark-ink)" font-size="18" font-weight="bold">10.29 纽时首爆 (-8.6%)</text>
          <circle cx="355" cy="254" r="8" fill="var(--coral)"/>
          <text x="255" y="284" fill="var(--coral)" font-size="18" font-weight="bold">▼ 11.12 宣布辞职 跌破常规框 ($142.1)</text>
          <circle cx="545" cy="325" r="10" fill="var(--coral)"/>
          <text x="415" y="366" fill="var(--coral)" font-size="20" font-weight="bold">▼ 11.19 击穿底界 $131.05 (蒸发 -$1.04T)</text>
          <circle cx="715" cy="28" r="11" fill="var(--dark-gold)"/>
          <text x="555" y="12" fill="var(--dark-gold)" font-size="20" font-weight="bold">▲ 11.23 总统干预全票复职 刺穿顶界 $175.4 (+28.7%)</text>
          <circle cx="875" cy="158" r="8" fill="var(--dark-ink)"/>
          <text x="720" y="194" fill="var(--fg-2)" font-size="18" font-weight="bold">11.25–27 标普负面预警回吐 -11% ($156.1)</text>
        </svg>
      </div>
      <p class="label">数据核验：NASDAQ: NVDA 2026年10月28日—11月27日逐日收盘价与 SEC Form 8-K 记录（nvda-stock-nov2026.csv）</p>
    </div>
  </div>
  <aside class="notes">
    <span class="cue-tag">PROLOGUE · THE $1 TRILLION ROLLERCOASTER</span><br>
    "The market numbers tell a story even more volatile than the video clips. Between October 29th—when <i>The New York Times</i> broke its initial story—and November 19th, Nvidia shed $1.04 trillion in market capitalisation, plunging nearly 25% to a trough of $131.05 a share.<br><br>
    Then, on November 23rd, after the White House intervened to bless Mr Huang's return, the stock surged 28.7% in a single session, adding $952 billion—the largest single-day market-cap gain in human history—only to slide back 11% over the next three trading days as ratings agencies and lawmakers revolted.<br><br>
    Why did a Hollywood-style happy ending trigger an institutional crisis in the real world? Using the toolkit of Critical Thinking, our group will peel back four layers of disguise behind this eleven-day rollercoaster."
  </aside>
</section>

<!-- ==================== 05 · 第一幕：认识论切割分光棱镜 (base · The Last Boring Slide 分光棱镜图解) ==================== -->
<section class="slide" data-id="act1-gate" data-layout="statement" data-role="context" data-cam="lateral-pan" data-part="2">
  <div class="scrim-backdrop pos-right">
    <img src="ppt-images/02-jensen-huang-computex-keynote.jpg" alt="黄仁勋主题演讲背景纯色渐变蒙版">
  </div>
  <div class="masthead">
    <span class="kicker">第一幕 · 事实与信源审计（Epistemic Audit）</span>
    <span class="sec-tag label">批判性思维的第一刀：用“认识论分光棱镜”拆解混杂的舆论风暴</span>
  </div>
  <div class="stack fill" style="justify-content:space-between;gap:18px">
    <div>
      <span class="label accent">核心方法论 · 两条平行行动线的切割（The "Two Ops" Framework）</span>
      <h2 class="t-xl" data-anim="wipe" style="font-size:60px;margin-top:6px">把<mark class="hl">“东南亚芯片合规事实”</mark>与<mark class="hl">“华盛顿中期选举后的机密放料”</mark>严格剥离</h2>
    </div>

    <!-- 《The Last Boring Slide》物理隐喻：认识论分光棱镜 SVG -->
    <div class="ed-card" data-anim="scale" data-d="150" style="padding:18px 26px">
      <svg class="hero-graphic prism-diagram" viewBox="0 0 1620 215" style="width:100%;height:195px" aria-label="认识论分光棱镜图解">
        <!-- 左侧混杂噪音束 -->
        <rect x="16" y="54" width="350" height="106" fill="var(--fg-2)" stroke="var(--fg)" stroke-width="2"/>
        <text x="34" y="96" fill="var(--dark-gold)" font-size="21" font-weight="bold">原始舆论风暴（混为一谈）</text>
        <text x="34" y="132" fill="var(--dark-ink)" font-size="18.5" font-weight="bold">绯闻 + 间谍指控 + 万亿暴跌 + 白宫干预</text>
        <line x1="366" y1="107" x2="485" y2="107" stroke="var(--fg)" stroke-width="7"/>
        <!-- 中央认识论三棱镜 -->
        <polygon points="485,175 590,25 695,175" fill="var(--bg-2)" stroke="var(--fg)" stroke-width="4"/>
        <text x="530" y="142" fill="var(--fg)" font-size="21" font-weight="bold">认识论分光</text>
        <text x="542" y="166" fill="var(--accent)" font-size="17" font-weight="bold">TWO OPS</text>
        <!-- 右侧折射出的两条独立平行轨道 -->
        <path d="M 650,78 L 790,48 L 1600,48" fill="none" stroke="var(--fg)" stroke-width="5"/>
        <rect x="790" y="12" width="810" height="76" fill="var(--card-surface)" stroke="var(--fg)" stroke-width="2.5"/>
        <text x="812" y="43" fill="var(--fg)" font-size="20.5" font-weight="bold">轨道一（Op 1 · 商业合规与内控线）：靠物流审计、邮件与独立律所裁定</text>
        <text x="812" y="72" fill="var(--fg-2)" font-size="18.5" font-weight="bold">Megaspeed 75亿美元芯片流向 + 直属副总裁 Kimberly Powell 未披露恋情</text>

        <path d="M 650,136 L 790,164 L 1600,164" fill="none" stroke="var(--accent)" stroke-width="6"/>
        <rect x="790" y="124" width="810" height="78" fill="var(--bordeaux-box)" stroke="var(--accent)" stroke-width="3"/>
        <text x="812" y="156" fill="var(--dark-gold)" font-size="20.5" font-weight="bold">轨道二（Op 2 · 华盛顿政治放料线）：唯一已被坐实的联邦重罪是非法泄密</text>
        <text x="812" y="186" fill="var(--dark-ink)" font-size="18.5" font-weight="bold">中期选举洗牌期将卢比奥体系掌握的机密反情报备忘录精准泄露给《纽约时报》</text>
      </svg>
    </div>

    <div class="cols-2" style="gap:32px" data-anim="fade-up" data-d="260">
      <div class="ed-card">
        <span class="label">第一条线（Op 1 · 商业合规与公司内控事实线）</span>
        <h3 class="t-md">实证审计与利益冲突核查</h3>
        <p class="body-sm">新加坡 Megaspeed 自 2023 年以来采购的 75 亿美元芯片是否存在违规转运或远程算力租赁？黄仁勋与客户高管黄乐、内部直属医疗业务副总裁 Kimberly Powell 的未披露关系是否违反《商业行为准则》？这必须交由审计证据裁定。</p>
      </div>
      <div class="ed-card accent-border">
        <span class="label accent">第二条线（Op 2 · 华盛顿政治与舆论操作线）</span>
        <h3 class="t-md">唯一已被坐实的联邦重罪：非法泄密</h3>
        <p class="body-sm">为什么一份由国务卿兼国安顾问卢比奥（Marco Rubio）体系掌握的<b>机密反情报监控备忘录</b>，会恰巧在 2026 年 11 月中期选举洗牌窗口被精准泄露给媒体，随后连环爆出内部绯闻？整起事件中<b>唯一确凿无疑的联邦重罪，恰恰是向媒体非法泄露国家机密情报本身</b>。</p>
      </div>
    </div>
  </div>
  <aside class="notes">
    <span class="cue-tag">ACT 1 · EPISTEMIC SEPARATION ("TWO OPS")</span><br>
    <b>Idiomatic Podcast Argument</b>: Separate the "Two Ops" running in parallel.<br><br>
    "When a scandal fuses tabloid infidelity, Chinese espionage allegations, a $4 trillion stock, and Oval Office intervention, the first casualty is epistemic clarity. Observers fall into a binary trap: either Jensen Huang was compromised by a Beijing honeytrap, or he was the innocent victim of a Washington political hit job.<br><br>
    Critical thinking begins by separating <b>two distinct ops</b> running in parallel. <b>Op One</b> is whatever Alice Huang and Megaspeed were actually doing in Southeast Asia—potential export-control evasion or grey-channel compute routing—plus whether Jensen's undisclosed personal relationships violated corporate conflict-of-interest rules. That must be judged strictly on audit evidence.<br><br>
    <b>Op Two</b> is a coordinated political and media operation to take Jensen down: leaking a classified counterintelligence surveillance memo briefed under Secretary of State and National Security Advisor Marco Rubio's apparatus to <i>The New York Times</i> right in the political maelstrom of the November 2026 midterms, followed by synchronized drops of internal workplace affairs. And notice the central irony: to date, the <b>only proven federal felony</b> in this entire saga is the illegal leaking of classified intelligence to the press."
  </aside>
</section>

<!-- ==================== 06 · 第一幕：四个认识论追问电路链 (alt · 4步递进揭示) ==================== -->
<section class="slide alt" data-id="act1-questions" data-layout="steps-reveal" data-role="core" data-cam="vertical-lift" data-part="2">
  <div class="scrim-backdrop pos-right">
    <img src="ppt-images/05-us-capitol-congress-dusk.jpg" alt="美国国会与华盛顿政治博弈背景蒙版">
  </div>
  <div class="masthead">
    <span class="kicker">第一幕 · 事实与信源审计</span>
    <span class="sec-tag label">按四次 → 逐步点亮四个常识性追问，击穿最初刷屏的“枕边话泄密叛国论”</span>
  </div>
  <h2 class="t-lg" data-anim="fade-up" style="margin-bottom:20px">为什么“美人计出卖芯片机密”在技术与反情报程序上站不住脚？</h2>
  <div class="stack fill" style="justify-content:center">
    <div class="steps circuit-steps" style="gap:22px">
      <div class="st ed-card accent-border" data-step="1" style="padding:24px 24px">
        <div class="row between"><span class="big-idx">壹</span><span class="chip solid">泄密时机</span></div>
        <h3 class="t-md">谁冒坐牢风险泄密？为何选在此时？</h3>
        <p class="body-sm">《纽约时报》明确写出信源是“听取了监控简报的人（people briefed on the surveillance）”。在中期选举刚结束、国会控制权易手的敏感窗口精准放料，意在借反间谍之名，行华盛顿对华鹰派与反算力扩张派系的<b>议程劫持（Agenda Hijacking）</b>。</p>
      </div>
      <div class="st ed-card accent-border" data-step="2" style="padding:24px 24px">
        <div class="row between"><span class="big-idx">贰</span><span class="chip solid">程序反常</span></div>
        <h3 class="t-md">为何跳过标准的“防御性简报”？</h3>
        <p class="body-sm">按 FBI 反情报标准作业程序（SOP），本国政商要人若被怀疑成为外国特工目标，常规做法是私下提供<b>防御性简报（Defensive Briefing）</b>提醒其切断联系。当年加州众议员 Eric Swalwell 卷入方芳案时即获私下简报，甚至未被移出众院情报委员会。为何对芯片掌门人却直接在头版公开处刑？</p>
      </div>
      <div class="st ed-card accent-border" data-step="3" style="padding:24px 24px">
        <div class="row between"><span class="big-idx">叁</span><span class="chip solid">技术壁垒</span></div>
        <h3 class="t-md">两千亿晶体管怎可能靠“枕边话”泄露？</h3>
        <p class="body-sm">身为商业公司 CEO，黄仁勋并不掌握国防核密码。先进 GPU 壁垒绝不可能靠口头聊天（Pillow Talk）或拿走几块晶圆逆向工程；真正的芯片核心产权是 <b>GDSII 光刻版图与流片文件（Tape-out Files）</b>，情报机构若要窃取找的是带 U 盘的一线工程师或黑客，绝不会找买芯片的客户高管。</p>
      </div>
      <div class="st ed-card accent-border" data-step="4" style="padding:24px 24px">
        <div class="row between"><span class="big-idx">肆</span><span class="chip solid">情报退缩</span></div>
        <h3 class="t-md">女方究竟是“受命特工”还是“套利商人”？</h3>
        <p class="body-sm">11 月下旬，即将接任众议院情报委员会主席的民主党议员走出机密简报室后向《Politico》坦言，现有情报甚至无法确定黄乐是不是特工，她更可能只是被利用的<b>“有用傻瓜（Useful Idiot）”</b>，或在算力紧缺时代追逐暴利的灰色渠道套利商人。</p>
      </div>
    </div>
  </div>
  <aside class="notes">
    <span class="cue-tag">ACT 1 · FOUR EPISTEMIC QUESTIONS (IDIOMATIC PODCAST EXPRESSIONS)</span><br>
    <b>Click → 4 times</b> to reveal each epistemic question:<br><br>
    "Once we separate the two ops, four basic epistemic questions dismantle the sensational 'treason-by-pillow-talk' narrative:<br>
    <b>Step 1 — Motive of the illegal leak</b>: Who risked federal prison to leak a classified surveillance memo to <i>The New York Times</i> ('people briefed on the surveillance'), and why drop it right after the midterms?<br>
    <b>Step 2 — The glaring absence of a defensive briefing</b>: Standard FBI counterintelligence SOP when a US leader or politician is targeted by a suspected foreign agent is a private <b>defensive briefing</b>. Remember Congressman Eric Swalwell and Fang Fang: Swalwell was privately briefed by counterintelligence, cut off contact, and wasn't even removed from the House Intelligence Committee. Why was America's most important tech CEO publicly ambushed in the press instead of given a defensive briefing?<br>
    <b>Step 3 — What 'national-security secrets' could Jensen even leak via pillow talk?</b> Jensen is a private CEO, not a government official. Chip IP cannot be passed via <b>pillow talk</b> or reverse-engineered from physical wafers—it requires <b>GDSII tape-out design files</b>, which intelligence agencies steal via cyberattacks or line engineers with thumb drives, not via a customer executive. Selling export-controlled hardware is a trade compliance issue, not 'leaking state secrets.'<br>
    <b>Step 4 — Is Alice Huang even a spy?</b> After walking out of a classified briefing, the incoming Democratic Chair of the House Intelligence Committee told <i>Politico</i> he wasn't even sure she was a Chinese spy—she might just be a <b>'useful idiot'</b> or a businesswoman trying to make money in a compute shortage."
  </aside>
</section>

<!-- ==================== 07 · 第一幕：《纽约时报》四阶段框架漂移 (base · 阶梯漂移矩阵) ==================== -->
<section class="slide" data-id="act1-nyt-drift" data-layout="bento" data-role="core" data-cam="lateral-pan" data-part="2">
  <div class="scrim-backdrop pos-left">
    <img src="ppt-images/01-jensen-huang-leather-jacket-stanford-2026.jpg" alt="斯坦福黄仁勋背景蒙版">
  </div>
  <div class="masthead">
    <span class="kicker">第一幕 · 媒介素养与框架分析</span>
    <span class="sec-tag label">复盘《纽约时报》（含中文网）跨越 13 个月的四波报道：一条教科书级的“框架漂移（Framing Drift）”轨迹</span>
  </div>
  <h2 class="t-lg" data-anim="fade-up" style="margin-bottom:14px">“间谍阴谋”缺乏实锤后，媒体如何转换叙事锚点维持道德审判？</h2>
  <!-- 《The Last Boring Slide》视觉图解：标题耸动度 vs 实质间谍证据的剪刀差漂移轨 -->
  <div class="ed-card" data-anim="fade-up" data-d="100" style="padding:12px 24px;margin-bottom:14px">
    <svg class="hero-graphic" viewBox="0 0 1620 112" style="width:100%;height:92px" aria-label="纽约时报四阶段叙事剪刀差轨迹">
      <line x1="40" y1="56" x2="1580" y2="56" stroke="var(--line)" stroke-opacity="0.22" stroke-width="1.5" stroke-dasharray="6 6"/>
      <polyline fill="none" stroke="var(--accent)" stroke-width="4.5" points="90,54 500,32 950,36 1380,32"/>
      <polyline fill="none" stroke="var(--fg)" stroke-width="3.5" stroke-dasharray="10 6" points="90,62 500,64 950,76 1380,82"/>
      <circle cx="90" cy="58" r="6" fill="var(--fg)"/><text x="70" y="24" fill="var(--fg)" font-size="17.5" font-weight="bold">2025.10 常规贸易调查基线</text>
      <circle cx="500" cy="32" r="8" fill="var(--accent)"/><text x="415" y="18" fill="var(--accent)" font-size="18" font-weight="bold">▲ 10.29 标题耸动度飙至峰值（匿名间谍指控）</text>
      <circle cx="950" cy="36" r="7" fill="var(--accent)"/><text x="875" y="18" fill="var(--fg)" font-size="17.5" font-weight="bold">11.11 转向直属 VP 职场违规</text>
      <circle cx="1380" cy="82" r="7" fill="var(--fg)"/><text x="1065" y="106" fill="var(--accent)" font-size="18" font-weight="bold">▼ 11月下旬 闭门简报确认“间谍实锤归零”，改用兵工厂出身渲染</text>
    </svg>
  </div>
  <div class="bento" data-stagger style="grid-template-columns:repeat(4,1fr);gap:20px">
    <div class="cell">
      <div>
        <div class="row between"><span class="label">阶段零 · 2025年10月</span><span class="chip">13个月前</span></div>
        <h3 class="t-md" style="margin:12px 0">常规贸易合规调查</h3>
        <p class="body-sm">首次调查新加坡 Megaspeed 自 2023 年起采购 75 亿美元英伟达芯片涉嫌规避出口管制，文中仅顺带提及高管黄乐“交游广阔，能把黄仁勋叫出来去酒吧”。</p>
      </div>
      <p class="label" style="border-top:2px solid var(--line);padding-top:12px">媒介审视 · 此时毫无“间谍”标签，黄乐仅作为灰色渠道商人出现。</p>
    </div>
    <div class="cell ink">
      <div>
        <div class="row between"><span class="label label-gold">阶段一 · 2026年10月29日</span><span class="chip solid">首爆定调</span></div>
        <h3 class="t-md" style="margin:12px 0">《英伟达掌门成为中国间谍阴谋目标》</h3>
        <p class="body-sm">依托匿名情报信源（people briefed on the surveillance），把十三个月前的旧商业线索与婚外情监控重新包装为“国家安全惊悚片”。</p>
      </div>
      <p class="label label-gold" style="border-top:1.5px solid rgba(235,185,86,0.45);padding-top:12px">媒介审视 · 典型的“标题通胀”，正文第12段才承认不知是否泄密，标题已先入为主定罪。</p>
    </div>
    <div class="cell">
      <div>
        <div class="row between"><span class="label">阶段二 · 2026年11月11日</span><span class="chip">治理转向</span></div>
        <h3 class="t-md" style="margin:12px 0">转向内部职场伦理与利益冲突</h3>
        <p class="body-sm">间谍线迟迟拿不出“泄露技术机密”实锤，报道重心随即切换到公司治理，揭露黄仁勋与直属医疗副总裁 Kimberly Powell 的长期未披露恋情及法务调查。</p>
      </div>
      <p class="label" style="border-top:2px solid var(--line);padding-top:12px">媒介审视 · 从“难以证伪的国安指控”无缝切换到“事实确凿的内控违规”，直接触发次日辞职。</p>
    </div>
    <div class="cell accent-border">
      <div>
        <div class="row between"><span class="label accent">阶段三 · 2026年11月中下旬</span><span class="chip solid">出身渲染</span></div>
        <h3 class="t-md" style="margin:12px 0">“无证据”承认 vs. 兵工厂出身渲染</h3>
        <p class="body-sm">报道尾段悄悄承认国会闭门简报确认<b>“无证据（no evidence）”</b>显示黄乐受北京指派或传递敏感技术，同时却在中文网长篇渲染其“湖南湘潭楠竹山兵工厂大院”成长背景。</p>
      </div>
      <p class="label accent" style="border-top:2px solid var(--line);padding-top:12px">媒介审视 · 实锤落空后诉诸“出身有罪论（Guilt by Background）”，用成长轨迹替代犯罪证据。</p>
    </div>
  </div>
  <aside class="notes">
    <span class="cue-tag">ACT 1 · NEW YORK TIMES 4-STAGE FRAMING DRIFT</span><br>
    "If we audit <i>The New York Times</i>'s own reporting across thirteen months, we see a textbook trajectory of <b>framing drift</b>:<br>
    • <b>Phase Zero (October 2025)</b>: Thirteen months ago, the <i>Times</i> already reported on Megaspeed buying $7.5 billion in chips, mentioning Alice Huang only in passing as a well-connected executive who could summon Jensen to a bar.<br>
    • <b>Phase One (October 29, 2026)</b>: Armed with the leaked surveillance memo, the story was reframed under the blockbuster headline <i>'Nvidia Chief Seen as Target of Chinese Spy Plot'</i>—classic headline inflation where anonymous intelligence sourcing does the convicting up top while caveats are buried deep in the text.<br>
    • <b>Phase Two (November 11)</b>: When the espionage angle failed to yield a smoking gun, the <i>Times</i> pivoted to corporate governance, exposing Jensen's undisclosed relationship with direct report Kimberly Powell, VP of Healthcare—the actual trigger that forced his resignation.<br>
    • <b>Phase Three (Late November)</b>: Forced to quietly concede after closed-door congressional briefings that US intelligence found <b>'no evidence'</b> Beijing directed Ms Huang or obtained chip technology, coverage pivoted again to circumstantial biographical profiling—tracing her childhood to a Hunan military-industrial compound. In logic, that is <b>guilt by association and background</b>."
  </aside>
</section>

<!-- ==================== 08 · 第一幕：认识论证据三级分流 (inv · 三级过滤漏斗) ==================== -->
<section class="slide inv" data-id="act1-audit" data-layout="diagram" data-role="core" data-cam="depth-dive" data-part="2">
  <div class="scrim-backdrop pos-right">
    <img src="ppt-images/02-jensen-huang-computex-keynote.jpg" alt="黄仁勋演讲深色渐变蒙版">
  </div>
  <div class="masthead">
    <span class="kicker">第一幕 · 认识论审计总结</span>
    <span class="sec-tag label">批判性思维的基本功：既不把所有爆料一锅炖，也不因间谍指控落空就洗白真实的内控违规</span>
  </div>
  <h2 class="t-lg" data-anim="fade-up" style="margin-bottom:24px">证据三级分流：什么是确凿事实？什么是待查争议？什么是舆论跳跃？</h2>
  <div class="diag-row" data-anim="fade-up" data-d="150">
    <div class="diag-box">
      <div>
        <div class="row between"><span class="label label-gold">第一级 · Verified Facts</span><span class="chip">100% 坐实</span></div>
        <h3 class="t-md" style="margin:14px 0">三项板上钉钉的违规与政令</h3>
        <ul class="body-sm" style="padding-left:1.1em">
          <li><b>婚姻与职场内控违规</b>：11月8日内部信承认对妻子不忠。董事会与本人均承认与直属 VP Kimberly Powell 及客户高管黄乐存在未披露亲密关系，违反《商业行为准则》。</li>
          <li><b>贸易制裁落地</b>：美国商务部 11月16日出台东南亚五国远程算力限制令，11月23日正式将新加坡 Megaspeed 列入实体清单。</li>
          <li><b>程序摇摆</b>：董事会确在 Wachtell 独立调查结案前先后做出“接受辞职”与“全票复职”两次极端决定。</li>
        </ul>
      </div>
      <span class="chip solid" style="align-self:flex-start">公司治理违规完全坐实</span>
    </div>
    <div class="diag-arrow">
      <svg data-anim="draw" viewBox="0 0 64 24" width="64" height="24" fill="none" stroke="var(--dark-gold)" stroke-width="3"><path d="M4 12 H56 M44 4 L56 12 L44 20"/></svg>
    </div>
    <div class="diag-box">
      <div>
        <div class="row between"><span class="label label-gold">第二级 · Contested / Ongoing</span><span class="chip">听证待查</span></div>
        <h3 class="t-md" style="margin:14px 0">两项关乎法律定性的悬念</h3>
        <ul class="body-sm" style="padding-left:1.1em">
          <li><b>知情与批准（Knowledge &amp; Consent）</b>：黄仁勋在交往期间对 Megaspeed 可能存在的违规转运究竟是“毫不知情”，还是“知情但书面禁止”，抑或“知情并默许放行”？</li>
          <li><b>证券欺诈与受托义务</b>：高管季度合规确认函（Section 16 Attestations）未申报及 10 月公开淡化关系，是否构成误导投资者的证券欺诈（<i>Vanegas v. Huang</i> 集体诉讼及加州总检察长传票仍在推进）？</li>
        </ul>
      </div>
      <span class="chip" style="align-self:flex-start">定性取决于 12月国会听证与律所终报</span>
    </div>
    <div class="diag-arrow">
      <svg data-anim="draw" viewBox="0 0 64 24" width="64" height="24" fill="none" stroke="var(--dark-gold)" stroke-width="3"><path d="M4 12 H56 M44 4 L56 12 L44 20"/></svg>
    </div>
    <div class="diag-box highlight">
      <div>
        <div class="row between"><span class="label label-gold">第三级 · Debunked Leaps</span><span class="chip solid">证伪谬误</span></div>
        <h3 class="t-md" style="margin:14px 0">两个相反方向的稻草人谬误</h3>
        <ul class="body-sm" style="padding-left:1.1em">
          <li><b>谬误 A（间谍叛国论）</b>：宣称“坐实美人计窃取芯片机密”。美方情报官员在国会闭门简报中已确认<b>无证据</b>显示黄乐受北京指派或传递敏感技术，司法部长亦确认无犯罪证据。</li>
          <li><b>谬误 B（私事无关论）</b>：宣称“纯属成年人你情我愿的私生活”。这种辩护只谈私德，却抹去了 75 亿美元客户配额与直属汇报线背后的利益冲突。</li>
        </ul>
      </div>
      <span class="chip solid" style="align-self:flex-start">警惕极端叙事掩盖真问题</span>
    </div>
  </div>
  <aside class="notes">
    <span class="cue-tag">ACT 1 · THREE-TIER EPISTEMIC AUDIT</span><br>
    "To sum up Act One, critical thinking requires a three-tier epistemic audit:<br>
    • <b>Tier 1 (Verified Facts)</b>: The Code of Conduct breaches—undisclosed relationships with a direct report and a major customer executive—and Megaspeed's addition to the Commerce Department Entity List are 100% real.<br>
    • <b>Tier 2 (Contested &amp; Ongoing)</b>: Whether Jensen personally <b>knew of and approved</b> any illicit chip diversion, and whether his quarterly officer attestations triggered securities fraud liability under pending class-action lawsuits and California AG subpoenas.<br>
    • <b>Tier 3 (Debunked Narrative Leaps)</b>: Both extremes fail the test. The 'treasonous spy plot' collapsed in classified congressional briefings, while Silicon Valley's 'consensual private affair' defense is a classic straw-man fallacy that erases corporate conflict-of-interest rules."
  </aside>
</section>

<!-- ==================== 09 · 第二幕：特朗普“贝比·鲁斯”与英雄归因偏差 (base · 历史档案渐变蒙版) ==================== -->
<section class="slide" data-id="act2-babe-ruth" data-layout="split-media" data-role="shift" data-cam="zoom-pullout" data-part="3">
  <div class="scrim-backdrop pos-right">
    <img src="ppt-images/04-babe-ruth-yankees-1920s.jpg" alt="贝比鲁斯背景纯色渐变蒙版">
  </div>
  <div class="masthead">
    <span class="kicker">第二幕 · 英雄叙事与归因偏差（Heroic Attribution Bias）</span>
    <span class="sec-tag label">从国安恐慌荡向另一个极端：总统用“棒球之神贝比·鲁斯”为科技巨头 CEO 赋予豁免权</span>
  </div>
  <div class="split" style="grid-template-columns:7.3fr 4.7fr;gap:52px;align-items:center">
    <div class="stack gap-20">
      <h2 class="t-lg" data-anim="fade-up">“把黄仁勋赶走，<br>就像把<mark class="hl">贝比·鲁斯</mark>踢出纽约扬基队”</h2>
      <div class="ed-card accent-border" data-anim="fade-up" data-d="140">
        <p class="body" style="font-style:italic">“He's a brilliant guy. It's like taking Babe Ruth off the Yankees. How would the Yankees have done? They won all those World Series — without Babe Ruth? We want Babe Ruth on our side... We have to protect our geniuses.”</p>
        <p class="label" style="margin-top:6px">美国总统唐纳德·特朗普（2026年11月21日白宫记者会；随后在 CNBC 直言：“I spoke to them... And I convinced them. I made the deal.”）</p>
      </div>
      <div class="ed-card" data-anim="fade-up" data-d="260">
        <div class="row between">
          <span class="label accent">组织心理学拆解 · 浪漫领导力谬误（Romantic Leadership Fallacy）</span>
          <span class="chip solid">1 人神话 vs. 36,000 人体系</span>
        </div>
        <p class="body-sm">从 2006 年力推 CUDA 到押注深度学习，再到收购 Mellanox 与构建全栈生态，黄仁勋过去 33 年四次豪赌确实塑造了商业传奇。然而<b>“浪漫领导力谬误”</b>将英伟达 <b>3.6 万名顶尖工程师</b>以及台积电与 SK 海力士庞大供应链的系统性成果，100% 归因于一位“不可替代的半神”，进而推导出<b>“天才应当享有法外豁免权”</b>的危险结论。</p>
      </div>
    </div>
    <figure class="media masked-photo" style="--ratio:3/4;max-height:760px" data-anim="scale" data-d="180">
      <img src="ppt-images/04-babe-ruth-yankees-1920s.jpg" alt="1920年代纽约扬基队传奇棒球巨星贝比·鲁斯亲笔签名历史原照">
      <figcaption class="cap">纽约扬基队传奇球星贝比·鲁斯（Babe Ruth）1920年代签名原照（Wikimedia Commons, 公有领域）</figcaption>
    </figure>
  </div>
  <aside class="notes">
    <span class="cue-tag">ACT 2 · TRUMP'S "BABE RUTH" ANALOGY &amp; ATTRIBUTION BIAS</span><br>
    "If Act One showed how national-security panic distorts the truth, Act Two examines what happened when the pendulum swung to the opposite extreme: using <b>heroic narrative</b> to silence institutional accountability.<br><br>
    Nothing captures this better than President Donald Trump's analogy at the White House press briefing: <i>'He's a brilliant guy. It's like taking Babe Ruth off the Yankees. How would the Yankees have done? They won all those World Series—without Babe Ruth? We want Babe Ruth on our side... We have to protect our geniuses.'</i> And on CNBC, the President boasted of personally calling the board: <i>'I spoke to them... And I convinced them. I made the deal. It's touch. It's feel. It's like a great golfer around the green.'</i><br><br>
    In organizational psychology, this is the <b>Romantic Leadership Fallacy</b>. Yes, Jensen Huang made four existential bets over 33 years—from CUDA in 2006 to Mellanox and Blackwell. But attributing the systemic output of 36,000 engineers and the entire Taiwanese semiconductor ecosystem solely to one 'Babe Ruth' creates a dangerous syllogism: that indispensable geniuses are above corporate law."
  </aside>
</section>

<!-- ==================== 10 · 第二幕：光环效应下的归因双标表 (alt · 双透镜对撞) ==================== -->
<section class="slide alt" data-id="act2-attribution" data-layout="versus" data-role="core" data-cam="lateral-pan" data-part="3">
  <div class="scrim-backdrop pos-right">
    <img src="ppt-images/02-jensen-huang-computex-keynote.jpg" alt="黄仁勋主题演讲光环效应背景蒙版">
  </div>
  <div class="masthead">
    <span class="kicker">第二幕 · 认知偏差剖析</span>
    <span class="sec-tag label">基本归因错误（Fundamental Attribution Error）与光环效应（Halo Effect）：结果如何扭曲性质判断</span>
  </div>
  <h2 class="t-lg" data-anim="fade-up" style="margin-bottom:20px">同一项制度行为，为何在“成功者光环”与“现代公司制度”下呈现出两副面孔？</h2>
  <table class="ed-table" data-anim="fade-up" data-d="140">
    <thead>
      <tr>
        <th style="width:26%">具体行为与制度事实</th>
        <th style="width:37%">在“英雄叙事 / 创始人光环”下的美化归因</th>
        <th style="width:37%">在“普通经理人 / 现代公司法”下的客观定性</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><b>60 名高管直接向一人汇报，33 年不设二号接班人</b></td>
        <td>“极致的扁平化管理”与“深入一线的创始人模式（Founder Mode）”，被赞为亲力亲为的超级工作狂</td>
        <td class="strong-col">极端的“关键人单点故障风险（Key-Person Risk）”。权力缺乏制衡，一旦缺位即引发诸侯割据的治理失职</td>
      </tr>
      <tr>
        <td><b>与直属汇报下属（医疗业务副总裁）发生长期未披露关系</b></td>
        <td>“科技大佬的个人魅力与荷尔蒙插曲”，“成年人你情我愿，硅谷不该搞清教徒式道德审判”</td>
        <td class="strong-col">教科书级的“上下级权力不对称寻租风险”，直接破坏其余 60 名高管考核与预算分配公平，触犯《行为准则》红线</td>
      </tr>
      <tr>
        <td><b>与受调查海外大客户高管交往并在季度合规函中隐瞒</b></td>
        <td>“为了帮公司卖芯片、拓展东南亚算力渠道而不拘小节的商业开拓精神”</td>
        <td class="strong-col">严重的商业利益冲突（Conflict of Interest），使 4 万亿巨头暴露于外部敲诈勒索与出口管制连带调查风险</td>
      </tr>
      <tr>
        <td><b>复职大会宣称“违反行为准则不代表立刻把你扫地出门”</b></td>
        <td>“浪子回头金不换的坦诚”，以及“接受每日心理治疗的大家长式温情”</td>
        <td class="strong-col">典型的“特殊辩护谬误（Special Pleading）”，刑不上大夫，为顶层权力者公开架空企业合规基石</td>
      </tr>
    </tbody>
  </table>
  <p class="label" style="margin-top:16px">认知机制 · 人们倾向于将成功者的违规归因为“天才的独特个性”，却将普通人同样的行为归因为“失职与腐败”。</p>
  <aside class="notes">
    <span class="cue-tag">ACT 2 · HALO EFFECT &amp; FUNDAMENTAL ATTRIBUTION ERROR</span><br>
    "Look at how the <b>Halo Effect</b> and <b>Fundamental Attribution Error</b> invert our judgment of the exact same facts:<br>
    • Having <b>60 direct reports and zero succession plan</b> after 33 years is romanticized as 'Founder Mode agility,' when S&P Global rightly flags it as reckless single-point-of-failure governance.<br>
    • An undisclosed relationship with a direct report (Healthcare VP Kimberly Powell) is excused as 'private adult romance,' ignoring workplace power asymmetry across 60 competing VPs.<br>
    • Secret ties with a scrutinized $7.5B customer executive are framed as 'hustling for sales,' ignoring quarterly compliance attestation fraud.<br>
    • And when Jensen told employees at his return all-hands that violating the Code of Conduct <i>'does not mean, the moment you violate a code of conduct, we walk you out the door,'</i> that is textbook <b>Special Pleading</b>—rewriting the rulebook for the king while keeping it strict for everyone else."
  </aside>
</section>

<!-- ==================== 11 · 第二幕：跨语境媒体框架四方罗盘 (base · 四象限罗盘矩阵) ==================== -->
<section class="slide" data-id="act2-media-matrix" data-layout="bento" data-role="core" data-cam="vertical-lift" data-part="3">
  <div class="scrim-backdrop ambient-full">
    <img src="ppt-images/05-us-capitol-congress-dusk.jpg" alt="跨语境舆论场背景纯色渐变蒙版">
  </div>
  <div class="masthead">
    <span class="kicker">第二幕 · 跨语境媒介对比</span>
    <span class="sec-tag label">没有哪家媒体在凭空捏造，但每一方都在通过选择性高亮（Selective Salience）引导读者站队</span>
  </div>
  <h2 class="t-lg" data-anim="fade-up" style="margin-bottom:22px">同一场十一天风波，在四大舆论场中的叙事框架与隐含盲区</h2>
  <div class="bento" data-stagger style="grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:22px">
    <div class="cell">
      <div class="row between"><span class="label">英文调查与建制派媒体 · 《纽约时报》</span><span class="chip">国安恐慌 + 职场合规框架</span></div>
      <h3 class="t-md" style="margin:8px 0">“Nvidia Chief Seen as Target of Chinese Spy Plot”</h3>
      <p class="body-sm"><b>立论预设与盲区</b>：初期将“涉华社交关系”置于间谍嫌疑滤镜下以获取最大政治轰动效应。后期虽扎实揭露了内部上下级违规关系，但在国安线上存在明显的“未审先判”与出身背景渲染。</p>
    </div>
    <div class="cell ink">
      <div class="row between"><span class="label label-gold">英文自由市场制度派 · 《经济学人》/《金融时报》</span><span class="chip solid">法治与反特权框架</span></div>
      <h3 class="t-md" style="margin:8px 0">“Jensen Huang and the Age of Impunity / Bounder Mode”</h3>
      <p class="body-sm"><b>立论预设与盲区</b>：坚守“无人可凌驾于公司治理与法治之上”，痛批硅谷技术寡头与特朗普行政干预合流开启“不受惩罚的时代”，但相对低估了算力冲刺期创始人在亚洲供应链中的独特私人信用。</p>
    </div>
    <div class="cell accent-border">
      <div class="row between"><span class="label accent">硅谷技术加速主义阵营 · 马斯克 / 顶级风投</span><span class="chip">技术功利主义框架</span></div>
      <h3 class="t-md" style="margin:8px 0">“The mistake has been corrected.” / “Some people are exceptional.”</h3>
      <p class="body-sm"><b>立论预设与盲区</b>：将“AI 芯片年度迭代节奏（Ampere → Hopper → Blackwell → Rubin）”奉为最高道德，把合规审查贬为阻碍创新的官僚主义，却回避了“单点绑定”对企业长期制度韧性的侵蚀。</p>
    </div>
    <div class="cell">
      <div class="row between"><span class="label">中文舆论场 · 科技财经媒体 vs. 自媒体</span><span class="chip">宫斗爽文 + 算力断供焦虑</span></div>
      <h3 class="t-md" style="margin:8px 0">“人回来了但皮衣没回来” / “华盛顿剪除裙边与算力大封锁”</h3>
      <p class="body-sm"><b>立论预设与盲区</b>：大众自媒体热衷渲染“美人计与宫斗爽文”；深度产业观察者则聚焦“四个层次出口管制”、“香港 60 万张卡滞留”与“国内 B300 服务器从 400 万炒到 2000 万”的算力博弈。</p>
    </div>
  </div>
  <aside class="notes">
    <span class="cue-tag">ACT 2 · CROSS-LINGUISTIC MEDIA FRAMING MATRIX</span><br>
    "Before handing over to Act Three, look at how four media ecosystems framed the same 25 days:<br>
    1. <b>US Investigative Press (<i>The New York Times</i>)</b>: Used a <i>National-Security &amp; Workplace Compliance</i> frame—strong on internal governance facts, flawed on anonymous spy-plot headline inflation.<br>
    2. <b>Liberal-Market Institutionalists (<i>The Economist</i> / <i>FT</i>)</b>: Used a <i>Rule-of-Law &amp; Anti-Impunity</i> frame—coining 'From Founder Mode to Bounder Mode' and warning against presidential bailouts.<br>
    3. <b>Silicon Valley Accelerationists (Elon Musk / VCs)</b>: Used a <i>Technological Utilitarian</i> frame—arguing annual chip tempo outweighs governance rules.<br>
    4. <b>Chinese Media Ecosystem</b>: Split between viral palace-intrigue storytelling and deep industrial anxiety over Southeast Asian cloud cutoffs and domestic GPU shortages."
  </aside>
</section>

<!-- ==================== 12 · 第三幕：四维公共问责判据 (inv · 同学英文稿 Part 1) ==================== -->
<section class="slide inv" data-id="act3-redlines" data-layout="bento" data-role="core" data-cam="depth-dive" data-part="4">
  <div class="scrim-backdrop pos-right">
    <img src="ppt-images/03-nvidia-headquarters-santa-clara.jpg" alt="英伟达总部深色纯色渐变蒙版">
  </div>
  <div class="masthead">
    <span class="kicker">第三幕 · 公共问责的边界（Where Does Public Accountability End?）</span>
    <span class="sec-tag label">跳出“八卦审判”与“私事无关论”的假两难：判断高管私生活是否触发公共问责的四条制度红线</span>
  </div>
  <h2 class="t-lg" data-anim="fade-up" style="margin-bottom:22px">企业家的私生活何时不再是私事？ · 四维公共问责判据</h2>
  <div class="bento" data-stagger style="grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:22px">
    <div class="cell">
      <div class="row between"><span class="label label-gold">红线一 · Conflicts of Business Interest</span><span class="chip">商业利益冲突</span></div>
      <h3 class="t-md" style="margin:8px 0">是否涉及核心客户与稀缺配额分配？</h3>
      <p class="body-sm">Megaspeed 是短时间内采购数十亿美元紧俏芯片的东南亚大客户。在算力极度稀缺、拿到配额即意味着巨额暴利的时代，CEO 与核心客户高管存在未公开亲密关系，且总法律顾问 Tim Teter 曾于 2025 年就该客户与商务部交涉，直接危及商业交易公正性。</p>
    </div>
    <div class="cell">
      <div class="row between"><span class="label label-gold">红线二 · Boss-Subordinate Power Asymmetry</span><span class="chip">上下级权力不对称</span></div>
      <h3 class="t-md" style="margin:8px 0">双方是否存在直接汇报与考核从属关系？</h3>
      <p class="body-sm">另一位当事人 Kimberly Powell 是直接向黄仁勋汇报的医疗业务副总裁。公司要求披露上下级恋情，源于上司掌握薪酬、预算与晋升生杀大权，隐秘关系对其他 60 名同级直报高管构成了结构性不公。</p>
    </div>
    <div class="cell">
      <div class="row between"><span class="label label-gold">红线三 · Blackmail &amp; National Security Risk</span><span class="chip">要挟与国安合规脆弱性</span></div>
      <h3 class="t-md" style="margin:8px 0">是否带来被外部势力敲诈或利用的把柄？</h3>
      <p class="body-sm">正如参议员 Kevin Cramer 所指出，即便没有泄露芯片机密，英伟达掌握着受国家管制的 4 万亿美元战略算力资产，CEO 与正接受反情报和出口管制调查的机构高管保持隐秘往来，其本身就构成了极易被施压或敲诈的合规软肋。</p>
    </div>
    <div class="cell hot">
      <div class="row between"><span class="label label-gold">红线四 · Truthful Disclosure Obligations</span><span class="chip solid">信息披露与合规确认违约</span></div>
      <h3 class="t-md" style="margin:8px 0">是否违反上市公司季度合规申报与诚实披露义务？</h3>
      <p class="body-sm">这是后果最严重的一条。美国上市公司高管每季度须签署合规确认函承诺无隐瞒利益冲突。黄仁勋不仅长期未申报，还在 10 月公开声称与黄乐往来“完全正常、毫无特殊”，直接使公司暴露于证券欺诈诉讼与高管责任险免责危机之中。</p>
    </div>
  </div>
  <aside class="notes">
    <span class="cue-tag">ACT 3 · FOUR INSTITUTIONAL RED LINES (CLASSMATE'S BILINGUAL SCRIPT)</span><br>
    "After hearing the first two parts, you may ask a key question: <b>When should a CEO's private life become a public concern?</b> Two common opinions circulate online. Some only focus on gossip about personal life. Others argue that private adult relationships are nobody's business and people should not judge a tech CEO over moral issues.<br><br>
    Neither answer hits the real point. We should focus on <b>four clear rules</b> to tell whether a CEO's personal life harms company management:<br>
    • <b>First: Are there conflicts of business interest?</b> Jensen is Nvidia's top leader. Megaspeed, a major Southeast-Asian client, bought billions-worth of rare chips from Nvidia. If Jensen Huang had an undisclosed close personal tie with executives from this key client, fair business deals would be put at risk.<br>
    • <b>Besides: Is there a direct boss-subordinate relationship?</b> One party in this case was Kimberly Powell, a vice-president reporting straight to Jensen. Companies require staff to report romantic ties between supervisors and subordinates. A boss holds power over pay, promotions and evaluations. Secret relationships may create unfairness for other workers.<br>
    • <b>Third: Could this relationship bring risks of blackmail or foreign intelligence threats?</b> Nvidia manages strategically-important chips worth trillions of dollars. Hidden personal connections might create national-security-related risks, even if no secret data gets leaked.<br>
    • <b>Last: Did he break legal rules for truthful disclosure?</b> This carries the most serious consequences. Public-company executives must truthfully report potential conflicts of interest every quarter. If Jensen hid relevant connections and gave misleading public statements, Nvidia could face huge lawsuits."
  </aside>
</section>

<!-- ==================== 13 · 第三幕：董事会前6天的法律自保机制 (base · 骨牌传导链) ==================== -->
<section class="slide" data-id="act3-board-cya" data-layout="diagram" data-role="core" data-cam="lateral-pan" data-part="4">
  <div class="scrim-backdrop pos-right">
    <img src="ppt-images/07-billions-s7e12-takedown-mike-prince.jpg" alt="董事会法律切割背景纯色渐变蒙版">
  </div>
  <div class="masthead">
    <span class="kicker">第三幕 · 董事会为何在 11天内前后打脸？（上）</span>
    <span class="sec-tag label">11月12日接受辞职 → 11月17日公开宣称“绝不复职”：出于高管责任险与受托人法律自保</span>
  </div>
  <h2 class="t-lg" data-anim="fade-up" style="margin-bottom:24px">前六天的“未审先斩”：Section 16 季度合规确认函与 D&amp;O 责任险免责传导链</h2>
  <div class="diag-row" data-anim="fade-up" data-d="150">
    <div class="diag-box">
      <div>
        <div class="row between"><span class="big-idx">壹</span><span class="chip">第一块骨牌 · 合规函失实</span></div>
        <h3 class="t-md" style="margin:12px 0">Section 16 高管季度确认</h3>
        <p class="body-sm">根据美国上市公司审计规范，Section 16 核心高管每季度必须签署合规确认函（Quarterly Attestations），书面确认不存在与下属或重大客户/合作伙伴的未披露利益冲突。连续多季度隐瞒多段关系并公开淡化，构成了书面的<b>合规虚假陈述（Misrepresentation）</b>。</p>
      </div>
      <span class="label accent">导火索 · 11月11日第二段内部直属 VP 关系曝光</span>
    </div>
    <div class="diag-arrow">
      <svg data-anim="draw" viewBox="0 0 64 24" width="64" height="24" fill="none" stroke="var(--fg)" stroke-width="3"><path d="M4 12 H56 M44 4 L56 12 L44 20"/></svg>
    </div>
    <div class="diag-box">
      <div>
        <div class="row between"><span class="big-idx">贰</span><span class="chip">第二块骨牌 · 保险拒赔风险</span></div>
        <h3 class="t-md" style="margin:12px 0">D&amp;O 责任险欺诈免责条款</h3>
        <p class="body-sm">一旦高管在季度合规函中存在故意隐瞒，可能触发<b>董事及高管责任险（D&amp;O Liability Insurance）的欺诈免责条款（Fraud Exclusion）</b>。面对逾 1 万亿美元市值蒸发以及华尔街原告律所发起的数千亿美元股东集体诉讼，保险公司有权拒绝赔付。</p>
      </div>
      <span class="label accent">风险敞口 · 1.04 万亿美元市值蒸发与集体诉讼</span>
    </div>
    <div class="diag-arrow">
      <svg data-anim="draw" viewBox="0 0 64 24" width="64" height="24" fill="none" stroke="var(--accent)" stroke-width="3"><path d="M4 12 H56 M44 4 L56 12 L44 20"/></svg>
    </div>
    <div class="diag-box highlight">
      <div>
        <div class="row between"><span class="big-idx">叁</span><span class="chip solid">第三块骨牌 · 董事切割自保</span></div>
        <h3 class="t-md" style="margin:12px 0">调查完结前的迅速切割</h3>
        <p class="body-sm">独立董事个人持股极少，但若在知情后不迅速采取行动，将面临特拉华州公司法下的个人连带赔偿责任。因此董事会在 Wachtell 律所调查尚未结案前，于 11月12日火速接受辞职，并于 11月17日由董事长 Harvey Jones 宣布“无意让黄仁勋回任”。</p>
      </div>
      <span class="chip solid" style="align-self:flex-start">受托人法律自保（Fiduciary Self-Protection）</span>
    </div>
  </div>
  <aside class="notes">
    <span class="cue-tag">ACT 3 · WHY THE BOARD ACCEPTED HIS RESIGNATION FIRST</span><br>
    "With these four standards, we can understand the board's sudden shift within 11 days.<br><br>
    On November 12, Jensen Huang stepped down. On November 17, at the Q3 earnings call, Chairman Harvey Jones publicly stated that the board unanimously accepted his resignation and had no intention of bringing him back. Why? Not because the board suddenly became puritanical moral police, but because board members worried about huge, immediate legal and financial risks for the company.<br><br>
    Specifically, under US corporate law, <b>Section 16 officers</b> must sign quarterly audit attestations confirming no undisclosed conflicts of interest. Falsifying those attestations can void <b>Directors and Officers (D&amp;O) liability insurance covenants</b>. With over $1 trillion in market cap wiped out and class-action lawyers lining up, independent directors—who hold negligible stock compared to the founder—acted out of fiduciary self-protection to sever the company's liability from the CEO's."
  </aside>
</section>

<!-- ==================== 14 · 第三幕：后5天反转——AI央行行长与60人单点星型网 (alt · The Last Boring Slide 60节点单点引力网) ==================== -->
<section class="slide alt" data-id="act3-central-bank" data-layout="stat-hero" data-role="evidence" data-cam="zoom-pullout" data-part="4">
  <div class="scrim-backdrop pos-right">
    <img src="ppt-images/10-billions-s7e12-dollar-bill-admirals-fund-cheers.jpg" alt="资本市场狂欢背景纯色渐变蒙版">
  </div>
  <div class="masthead">
    <span class="kicker">第三幕 · 董事会为何在 11天内前后打脸？（下）</span>
    <span class="sec-tag label">11月17日 — 11月23日：“鸽派 AI 央行行长”换成“鹰派保守 CFO”，整个硅谷算力信贷链条濒临断链</span>
  </div>
  <div class="split" style="grid-template-columns:5.1fr 6.9fr;gap:48px;align-items:center">
    <div class="stack gap-16">
      <div class="row between a-end">
        <div>
          <span class="label">直接向黄仁勋一人汇报的高管（无二号接班人）</span>
          <div class="stat"><div class="n accent" style="font-size:132px"><span data-count="60" data-dur="550" data-suffix="人">60人</span></div></div>
        </div>
        <span class="chip solid" style="margin-bottom:18px">单点故障拓扑图</span>
      </div>
      <!-- 《The Last Boring Slide》物理隐喻：60人直报 + 算力云 + 亚洲供应链单点星型拓扑网 -->
      <div class="ed-card" style="padding:14px 16px">
        <svg class="hero-graphic network-viz" viewBox="0 0 660 270" style="width:100%;height:230px" aria-label="60人单点星型绑定网络图">
          <!-- 外圈辐射连线 -->
          <g stroke="var(--accent)" stroke-opacity="0.45" stroke-width="2">
            <line x1="330" y1="135" x2="115" y2="44"/><line x1="330" y1="135" x2="115" y2="135"/><line x1="330" y1="135" x2="115" y2="225"/>
            <line x1="330" y1="135" x2="545" y2="44"/><line x1="330" y1="135" x2="545" y2="135"/><line x1="330" y1="135" x2="545" y2="225"/>
            <line x1="330" y1="135" x2="235" y2="26"/><line x1="330" y1="135" x2="425" y2="26"/><line x1="330" y1="135" x2="235" y2="244"/><line x1="330" y1="135" x2="425" y2="244"/>
          </g>
          <circle cx="330" cy="135" r="88" fill="none" stroke="var(--line)" stroke-opacity="0.28" stroke-width="1.5" stroke-dasharray="5 5"/>
          <!-- 周围卫星节点（宽度 214px 确保文字完整居中不裁切） -->
          <rect x="6" y="22" width="214" height="44" fill="var(--dark-box)" stroke="var(--dark-box)"/>
          <text x="18" y="50" fill="var(--dark-ink)" font-size="16.5" font-weight="bold">CoreWeave / Nscale 担保</text>
          <rect x="6" y="113" width="214" height="44" fill="var(--dark-box)" stroke="var(--dark-box)"/>
          <text x="18" y="141" fill="var(--dark-ink)" font-size="16.5" font-weight="bold">24% 算力云营收 (暴跌20%)</text>
          <rect x="6" y="203" width="214" height="44" fill="var(--dark-box)" stroke="var(--dark-box)"/>
          <text x="18" y="231" fill="var(--dark-ink)" font-size="16.5" font-weight="bold">$500B 华尔街算力融资链</text>

          <rect x="440" y="22" width="214" height="44" fill="var(--dark-box)" stroke="var(--dark-box)"/>
          <text x="452" y="50" fill="var(--dark-ink)" font-size="16.5" font-weight="bold">台积电 CoWoS 优先产能</text>
          <rect x="440" y="113" width="214" height="44" fill="var(--dark-box)" stroke="var(--dark-box)"/>
          <text x="452" y="141" fill="var(--dark-ink)" font-size="16.5" font-weight="bold">SK海力士 -20% HBM 折价</text>
          <rect x="440" y="203" width="214" height="44" fill="var(--dark-box)" stroke="var(--dark-box)"/>
          <text x="452" y="231" fill="var(--dark-ink)" font-size="16.5" font-weight="bold">60名平级VP直报无二号</text>

          <!-- 中心唯一枢纽节点 -->
          <circle cx="330" cy="135" r="54" fill="var(--accent)" stroke="var(--fg)" stroke-width="3.5"/>
          <text x="287" y="131" fill="var(--accent-ink)" font-size="20" font-weight="bold">JENSEN</text>
          <text x="284" y="154" fill="var(--dark-gold)" font-size="15" font-weight="bold">唯一信用中枢</text>
        </svg>
      </div>
      <p class="body-sm">白宫与司法部长亲自致电董事会承诺“政府认为黄仁勋没有犯罪、不会起诉他”，叠加万亿市值蒸发压力，董事会于 11月23日全票请他回朝。</p>
    </div>
    <div class="stack gap-18" data-anim="fade-up" data-d="180">
      <div class="ed-card accent-border">
        <span class="label accent">机制一 · “AI 央行行长”与新兴算力云（Neoclouds）信贷紧缩恐慌</span>
        <h3 class="t-md">从激进放贷扩张到临时 CEO 的“严格审查”</h3>
        <p class="body-sm">过去三年，黄仁勋利用英伟达千亿现金流充当整个 AI 产业的<b>“宽松央行行长”</b>，为高负债新兴算力云（CoreWeave、Nscale 等，贡献英伟达近 <b>24%</b> 营收）提供芯片抵押与订单担保，并牵头支持 OpenAI 千亿美元数据中心与华尔街 <b>5,000 亿美元</b>算力融资。接任临时 CEO 的首席财务官 Colette Kress 作风极其谨慎，一上任即宣布“严格审查未来交易”并传出重新评估 OpenAI 担保，导致五家上市算力云股价单日暴跌 <b>20%</b>。</p>
      </div>
      <div class="ed-card">
        <span class="label">机制二 · 亚洲供应链私人信任折价与内部组织真空</span>
        <h3 class="t-md">台积电与 SK 海力士 20% 的 HBM 信任折价</h3>
        <p class="body-sm">台积电与 SK 海力士给英伟达的 HBM 内存供应价格比给 AMD 低 <b>20%</b>，这高度绑定于黄仁勋三十年建立的“跟着老黄扩产人人赚钱”的供应链私人信用。而在公司内部，60 名副总裁平行直报一人，缺乏二号接班人使公司瞬间陷入群龙无首的决策瘫痪。</p>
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

<!-- ==================== 15 · 第三幕：五案横向对标 (base · 司法天平对标账本) ==================== -->
<section class="slide" data-id="act3-benchmark" data-layout="steps-reveal" data-role="core" data-cam="lateral-pan" data-part="4">
  <div class="scrim-backdrop pos-right">
    <img src="ppt-images/12-jensen-huang-return-nvidia-lobby.jpg" alt="黄仁勋重返中庭背景纯色渐变蒙版">
  </div>
  <div class="masthead">
    <span class="kicker">第三幕 · 历史与同业横向对标</span>
    <span class="sec-tag label">为什么别人一旦踩中红线就永久出局，唯独奥特曼与黄仁勋能够上演闪电复职？</span>
  </div>
  <h2 class="t-lg" data-anim="fade-up" style="margin-bottom:18px">决定命运的核心变量：“不可替代性筹码”与“外部权力干预”</h2>
  <table class="ed-table" data-anim="fade-up" data-d="140">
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
        <td>即便官方调查证实<b>未泄露任何国家机密</b>，“向议会撒谎 + 潜在国安把柄”足以终结政治生命（《经济学人》直接以此对标黄案）。</td>
      </tr>
      <tr>
        <td><b>Brian Krzanich</b><br>英特尔 CEO（2018）</td>
        <td>与下属发生过往双方自愿但违反公司“禁止上下级恋情”规定的关系</td>
        <td><b>永久辞职出局</b></td>
        <td>英特尔为传统职业经理人架构，CEO 可替代性强，董事会严格执行零容忍合规准则。</td>
      </tr>
      <tr>
        <td><b>Steve Easterbrook</b><br>麦当劳 CEO（2019）</td>
        <td>与员工存在未披露亲密关系，后续调查查出向董事会隐瞒多段关系</td>
        <td><b>永久解雇并追回逾亿美元遣散费，遭 SEC 处罚</b></td>
        <td>消费品巨头品牌声誉优先；后续查明<b>向董事会虚假陈述</b>成为不可饶恕的致命一击。</td>
      </tr>
      <tr>
        <td><b>Sam Altman</b><br>OpenAI CEO（2023.11）</td>
        <td>非营利董事会指责其沟通“不总是坦诚”突发解雇</td>
        <td><b>5 天闪电复职并重组董事会</b></td>
        <td>95% 员工联署以跳槽相逼 + 微软等核心资方施压；非营利董事会缺乏商业筹码。</td>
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

<!-- ==================== 16 · 第四幕：《经济学人》社论与“三层风险倒金字塔” (hot · 深波尔多暗酒红 + 倒金字塔图解) ==================== -->
<section class="slide hot grain" data-id="act4-economist" data-layout="quote" data-role="shift" data-cam="depth-dive" data-part="5">
  <div class="scrim-backdrop pos-right">
    <img src="ppt-images/01-jensen-huang-leather-jacket-stanford-2026.jpg" alt="黄仁勋斯坦福肖像暗酒红纯色渐变蒙版">
  </div>
  <div class="masthead">
    <span class="kicker">第四幕 · 《经济学人》连续三周社论交锋与道德风险悖论</span>
    <span class="sec-tag label">2026年11月14日《他必须走》→ 11月21日《严肃对待芯片间谍》→ 11月28日《黄仁勋与不受惩罚的时代》</span>
  </div>
  <div class="split" style="grid-template-columns:7.3fr 4.7fr;gap:42px;align-items:center">
    <div class="stack gap-20">
      <span class="label label-gold">《经济学人》2026年11月28日封面社论与 Schumpeter 专栏核心诊断</span>
      <p class="q" data-anim="fade-up" style="font-size:44px;line-height:1.28">“2008年政府救助的是以伟人名字命名的银行；2026年政府救助的是一个‘大到不能倒’的科技老板。从创始人模式滑向无赖模式，三层风险正坍缩于一人之身。”</p>
      <div class="cols-2" style="gap:20px" data-anim="fade-up" data-d="220">
        <div class="ed-card">
          <span class="label label-gold">正方 · 《经济学人》制度主义警告</span>
          <p class="body-sm">如果 CEO 发现只要自己离开就会引发万亿崩盘、迫使总统与董事会挽留，那么所有巨头创始人都将获得<b>最恶劣的逆向激励</b>：刻意悬空接班人并拢住管理权，让整条供应链只认个人不认制度，将公司与国家劫持为人质。</p>
        </div>
        <div class="ed-card">
          <span class="label label-gold">反方 · 风投家 Sarah Guo 特邀撰文反驳</span>
          <p class="body-sm">《经济学人》同刊亦刊登了 Sarah Guo 的反驳：英伟达确实应尽早规划继任，但<b>“不能借着规划继任的名义，在事实尚未查清时强行逼宫换帅”</b>；且黄仁勋承诺 5 年投入 <b>260 亿美元</b>支持开源 AI 模型，是制衡闭源巨头垄断的关键力量。</p>
        </div>
      </div>
    </div>
    <!-- 《The Last Boring Slide》物理隐喻：三层万亿风险倒金字塔压于一人之身 -->
    <div class="ed-card" data-anim="scale" data-d="180" style="padding:24px 24px">
      <span class="label label-gold" style="text-align:center">三层系统性风险坍缩倒金字塔（The Inverted Risk Pyramid）</span>
      <svg class="hero-graphic pyramid-viz" viewBox="0 0 560 440" style="width:100%;height:380px" aria-label="三层风险倒金字塔图">
        <!-- 第一层：美国股市 -->
        <polygon points="16,24 544,24 492,134 68,134" fill="var(--card-surface)" stroke="var(--accent)" stroke-width="2.5"/>
        <text x="135" y="72" fill="var(--fg)" font-size="24" font-weight="bold">整个美国股市与养老金财富</text>
        <text x="150" y="106" fill="var(--fg-2)" font-size="18" font-weight="bold">S&amp;P 500 增长高度依赖 AI 叙事</text>
        <!-- 第二层：全球 AI 产业 -->
        <polygon points="72,146 488,146 440,256 120,256" fill="var(--card-surface-alt)" stroke="var(--accent)" stroke-width="2.5"/>
        <text x="155" y="194" fill="var(--fg)" font-size="23" font-weight="bold">全球 AI 算力与云信贷链条</text>
        <text x="158" y="228" fill="var(--fg-2)" font-size="18" font-weight="bold">高度依赖英伟达 GPU 与融资担保</text>
        <!-- 第三层：英伟达帝国 -->
        <polygon points="124,268 436,268 386,366 174,366" fill="var(--pyramid-tier3)" stroke="var(--accent)" stroke-width="3"/>
        <text x="184" y="310" fill="var(--fg)" font-size="21.5" font-weight="bold">4.2 万亿美元英伟达</text>
        <text x="194" y="342" fill="var(--gold)" font-size="16.5" font-weight="bold">60人直报 · 零二号接班人</text>
        <!-- 底部唯一支点：黄仁勋 1 人 -->
        <polygon points="280,418 242,374 318,374" fill="var(--accent)"/>
        <rect x="155" y="396" width="250" height="40" fill="var(--dark-box)" stroke="var(--accent)" stroke-width="2.5"/>
        <text x="182" y="423" fill="var(--accent)" font-size="20" font-weight="bold">唯一支点：黄仁勋 1 人</text>
      </svg>
    </div>
  </div>
  <aside class="notes">
    <span class="cue-tag">ACT 4 · THE ECONOMIST'S THREE WEEKS OF COMMENTARIES (CLASSMATE'S SCRIPT)</span><br>
    "What does government intervention in a corporate board case mean for business rules and global AI competition? We can look at three sets of ideas from <i>The Economist</i>'s recent articles.<br><br>
    <b>First</b>, huge risks pile up in one place: US stock markets rely heavily on AI; AI depends mostly on Nvidia; and Nvidia depends heavily on Jensen Huang alone. Media call this <b>'savior-boss' logic</b> (or a Great-Man bailout, like 2008's G-SIB bank bailouts applied to a single human being). If a CEO knows the whole industry will suffer without him, he has little motivation to train future leaders or build stable systems. The firm and even the country may become too dependent on one single person.<br><br>
    <b>Second</b>, we need to think critically about <i>The Economist</i>'s own views. Its articles—titled <i>'Jensen Huang and the Age of Impunity'</i> and <i>'From Founder Mode to Bounder Mode'</i>—criticized this 'founder-gets-a-pass' culture in Silicon Valley and blamed presidential interference in corporate decisions. Yet other investors, such as venture capitalist Sarah Guo writing in the same issue, hold different opinions: they say we should not force a succession in the name of planning one before facts come out, noting Jensen's $26 billion commitment to open-source AI."
  </aside>
</section>

<!-- ==================== 17 · 第四幕：《经济学人》的自相矛盾与两大地缘反讽 (inv · 国会夜色渐变蒙版) ==================== -->
<section class="slide inv" data-id="act4-irony" data-layout="split-media" data-role="core" data-cam="lateral-pan" data-part="5">
  <div class="scrim-backdrop pos-right">
    <img src="ppt-images/05-us-capitol-congress-dusk.jpg" alt="黄昏时分的美国国会大厦全景纯色渐变蒙版">
  </div>
  <div class="masthead">
    <span class="kicker">第四幕 · 批判性反审视与地缘政治反讽（Geopolitical Ironies）</span>
    <span class="sec-tag label">谁是这场十一天风波真正的赢家？（Cui Bono?）· 华盛顿的“芯片致命开关”与北京的“自主替代加速”</span>
  </div>
  <div class="split" style="grid-template-columns:6.8fr 5.2fr;gap:48px;align-items:center">
    <div class="stack gap-18">
      <div class="ed-card accent-border" data-anim="fade-up">
        <span class="label label-gold">思辨盲区 · 《经济学人》自身的自由市场逻辑悖论</span>
        <h3 class="t-md">既痛批总统电话干预董事会，又呼吁政府在芯片植入“远程关闭开关”</h3>
        <p class="body-sm">《经济学人》一方面站在自由市场与法治立场痛批特朗普干预企业董事会，另一方面却在另一篇社论中呼吁美国政府强制要求所有先进 AI 芯片安装<b>定位追踪（Telemetry）与远程关闭功能（Remote Kill Switch）</b>。让国家机器拥有一键远程关停全球商业算力的权力，是对自由市场更彻底的行政接管。</p>
      </div>
      <div class="ed-card" data-anim="fade-up" data-d="140">
        <span class="label label-gold">反讽一 · 华盛顿内部：黄仁勋保住了王位，却交出了“创始人自治权”</span>
        <p class="body-sm">为了换取复职，董事会不得不设立完全由独立董事组成的<b>国家安全与出口管制委员会</b>，并增设直接向董事会汇报的首席合规官（CCO）；国会两党更借机加速推进《芯片安全法案（Chip Security Act）》，把硬件远程监控与关闭功能写入法律。</p>
      </div>
      <div class="ed-card" data-anim="fade-up" data-d="280">
        <span class="label label-gold">反讽二 · 全球算力博弈：“堵不如疏”的破产与倒逼中国全栈国产替代</span>
        <p class="body-sm">华盛顿对华强硬派与推动国产自主的力量实际上促成了同一个结果：彻底切断东南亚远程算力租用与灰色转运渠道（Megaspeed 被列入实体清单）。海外云租用退路被堵死后，反而消除了中国科技企业的侥幸心理，全力倒逼华为昇腾（CloudMatrix 集群）及本土软件栈（如北大团队研发并获 DeepSeek 采用的 CUDA 替代方案 TileLang）加速走向全栈自主训练。</p>
      </div>
    </div>
    <div class="stack gap-18" data-anim="scale" data-d="200">
      <figure class="media masked-photo" style="--ratio:16/10">
        <img src="ppt-images/05-us-capitol-congress-dusk.jpg" alt="黄昏时分的美国国会大厦全景">
        <figcaption class="cap">美国国会大厦：12月1日至3日参众两院将就黄仁勋案与《芯片安全法案》举行连环听证（CC BY-SA 3.0）</figcaption>
      </figure>
      <div class="ed-card">
        <span class="label label-gold">四个层次出口管制封堵后的连锁反应</span>
        <p class="body-sm">• 目的地管制 → 穿透最终母公司（2026.5.31 新规）→ 终端用途知情原则 → 外国直接产品规则（FDPR）<br>• 限制越严苛，外部灰色缓冲带越归零，本土算力生态替代的经济与战略动力就越不可逆。</p>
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

<!-- ==================== 18 · 结语：明日国会听证与四条思辨收获 (base · 听证裁决树 + 四大思辨柱) ==================== -->
<section class="slide" data-id="closing" data-layout="closing" data-role="takeaway" data-cam="zoom-pullout" data-part="5">
  <div class="scrim-backdrop pos-right">
    <img src="ppt-images/05-us-capitol-congress-dusk.jpg" alt="美国国会听证会背景纯色渐变蒙版">
  </div>
  <canvas class="fx" data-fx="dots" data-gap="64"></canvas>
  <div class="masthead">
    <span class="kicker">结语 · 留给明天的问题（Epilogue &amp; Takeaways）</span>
    <span class="sec-tag label">2026年12月1日—3日美国国会连环听证会开启：十一天复职只是序章，制度重构刚刚开始</span>
  </div>
  <div class="stack fill" style="justify-content:center;gap:24px">
    <div class="ed-card accent-border" data-anim="fade-up">
      <div class="row between">
        <span class="label accent">明日（12月1日—3日）美国国会参众两院听证会决定黄仁勋最终法律命运的两个核心追问</span>
        <span class="chip solid">刑事免责 vs. 出口管制追责分水岭</span>
      </div>
      <div class="cols-2" style="gap:28px;margin-top:4px">
        <div>
          <h2 class="t-lg" style="font-size:40px">第一问：对违规芯片流向，<br>他当时<mark class="hl">知不知道（Did he know）</mark>？</h2>
          <p class="body-sm" style="margin-top:6px">若完全不知情，则仅属客户单方面规避监管，CEO 无个人刑事责任。</p>
        </div>
        <div style="border-left:2.5px solid var(--line);padding-left:28px">
          <h2 class="t-lg" style="font-size:40px">第二问：他有没有<br><mark class="hl">默许或放行（Did he allow it）</mark>？</h2>
          <p class="body-sm" style="margin-top:6px">若有书面邮件明令下属禁止违规转运，则属管理失察；唯有既知情又默许放行，才会触发刑事追责。</p>
        </div>
      </div>
    </div>

    <h3 class="t-md" data-anim="fade-up" data-d="160">回看这二十五天的权力与舆论风暴，批判性思维留给我们的四个习惯：</h3>
    <div class="cols-4" data-stagger style="gap:20px">
      <div class="ed-card">
        <div class="row between"><span class="big-idx">壹</span><span class="label accent">审视信源动机</span></div>
        <h4 class="t-md" style="font-size:30px">警惕匿名放料</h4>
        <p class="body-sm">看到爆炸性匿名国安爆料时，先追问“谁在此时泄密、谁从中获益”，把事实核查与政治操作切开。</p>
      </div>
      <div class="ed-card">
        <div class="row between"><span class="big-idx">贰</span><span class="label accent">剥离英雄光环</span></div>
        <h4 class="t-md" style="font-size:30px">警惕归因偏差</h4>
        <p class="body-sm">看到“贝比·鲁斯”式的伟人叙事时，警惕把庞大工程体系的功劳归于一人，从而纵容其凌驾于规则之上。</p>
      </div>
      <div class="ed-card">
        <div class="row between"><span class="big-idx">叁</span><span class="label accent">厘清公私边界</span></div>
        <h4 class="t-md" style="font-size:30px">坚守四条红线</h4>
        <p class="body-sm">讨论公众人物私生活时，既不做猎奇道德审判，也不被“私事无关论”糊弄，用利益冲突与披露红线做标尺。</p>
      </div>
      <div class="ed-card">
        <div class="row between"><span class="big-idx">肆</span><span class="label accent">看清制度代价</span></div>
        <h4 class="t-md" style="font-size:30px">拒绝单点绑架</h4>
        <p class="body-sm">在欢呼万亿市值反弹时，看清把一家企业乃至一个国家的产业命脉系于一人之身的长期制度代价。</p>
      </div>
    </div>
  </div>
  <div class="row between a-end" style="margin-top:12px">
    <span class="label">Critical Thinking Group Presentation · Thank You &amp; Questions Welcome</span>
    <span class="label">返回门户主页：index.html · 中英对照完整讲稿：script.html</span>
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
/* ===== 顶部连续叙事星轨同步 + 双屏窗口联动 + 远控视频叠层 ===== */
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

  const sceneLabels = [
    'SCENE 01 / 18 · THE SOVEREIGN PARADOX',
    'SCENE 02 / 18 · SHOWTIME BILLIONS MIRROR',
    'SCENE 03 / 18 · THE MISSING LEATHER JACKET',
    'SCENE 04 / 18 · +$952B CHART ESCAPE',
    'SCENE 05 / 18 · THE TWO OPS PRISM',
    'SCENE 06 / 18 · 4 EPISTEMIC INTERROGATIONS',
    'SCENE 07 / 18 · NYT 13-MONTH FRAMING DRIFT',
    'SCENE 08 / 18 · 3-TIER EVIDENCE AUDIT',
    'SCENE 09 / 18 · BABE RUTH & HEROIC BIAS',
    'SCENE 10 / 18 · HALO EFFECT DOUBLE STANDARD',
    'SCENE 11 / 18 · 4-ECOSYSTEM MEDIA COMPASS',
    'SCENE 12 / 18 · 4 ACCOUNTABILITY REDLINES',
    'SCENE 13 / 18 · SECTION 16 & D&O DOMINOES',
    'SCENE 14 / 18 · 60-NODE AI CENTRAL BANKER HUB',
    'SCENE 15 / 18 · 5-CASE HISTORICAL BENCHMARK',
    'SCENE 16 / 18 · THE ECONOMIST INVERTED PYRAMID',
    'SCENE 17 / 18 · KILL SWITCH & GEOPOLITICAL IRONY',
    'SCENE 18 / 18 · CONGRESSIONAL HEARING & TAKEAWAYS'
  ];

  function updateNarrativeThread() {
    const d = window.__deck;
    if (!d) return;
    const slides = [...document.querySelectorAll('.slide')];
    const activeSlide = slides[d.cur];
    const part = activeSlide ? Number(activeSlide.dataset.part || 1) : 1;
    document.querySelectorAll('#narrativeThread .nt-act').forEach(el => {
      const p = Number(el.dataset.part);
      el.classList.toggle('active', p === part);
      el.classList.toggle('done', p < part);
    });
    const tag = document.getElementById('ntSceneTag');
    if (tag) tag.textContent = sceneLabels[d.cur] || `SCENE ${d.cur + 1} / 18`;
  }
  window.addEventListener('deckchange', updateNarrativeThread);
  setTimeout(updateNarrativeThread, 30);

  // 注入隐藏的全屏视频播放叠层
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
    document.body.classList.add('audience-view');
    const audienceUrl = new URL(location.href);
    audienceUrl.searchParams.set('view', 'audience');
    audienceUrl.searchParams.set('session', token);
    history.replaceState(null, '', audienceUrl);
    updateAudienceTools();
    startAudienceSync();
  }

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
        return;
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
