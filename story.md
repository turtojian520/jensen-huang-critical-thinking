# Story（叙事弧 + 逐页角色 + 底色节奏）

叙事弧：**序幕·破冰钩子（01–04） → 第一幕·事实与信源审计（05–08） → 第二幕·英雄叙事与归因偏差（09–11） → 第三幕·公共问责与 11 天权力反转（12–15） → 第四幕·经济学人社论与地缘反讽（16–17） → 结语·留给明天的制度拷问（18）**

| # | data-id | 叙事角色 | 观众看到的（全衬线体中文） | 演讲者补充（英文讲稿/提词，Economist 风 + 地道播客表达 + 同学译稿） | 版式 `data-layout` | 底色 | 动效/素材 | 分钟 |
|---|---------|----------|-----------|-----------|------|------|-----------|-----|
| 1 | `cover` | hook | **当“大到不能倒”变成“大到不能管”**：黄仁勋 11 天辞职与复职风波中的批判性思维 | *The Economist*-style cold open on how a $4.2T chip empire turned corporate governance into theatre | `cover` | `inv` | `data-fx="flow"` + `split` + 斯坦福黑皮衣大图 | 0.6 |
| 2 | `prologue-billions` | hook | **华尔街神剧《亿万》的爽文剧本**：S01E06 办公柜集结反击 × S07E12 旗舰基金抄底夺权 | *Economist*-style intro to Bobby Axelrod: hoodie-clad founder ousted, striking a deal with prosecutors, revealing the Admirals Fund magnum opus | `split-media` | `base` | 内嵌 `billions-bobby-return-supercut.mp4` + 4 张带中字关键帧 | 1.5 |
| 3 | `prologue-reality` | shift | **六天前的硅谷现实对照**：三层中庭齐呼“JENSEN!”，但那件穿了三十年的黑皮衣脱下了 | *Economist*-style contrast: life imitates Showtime in Santa Clara, except the leather jacket is gone and S&P issues a CreditWatch Negative | `versus` | `alt` | 内嵌 `jensen-huang-return-hq.mp4` vs 剧照对照 | 1.0 |
| 4 | `prologue-rollercoaster` | evidence | **9,520 亿美元的单日市值奇迹与 11 天权力过山车**：25 天股价与事件全周期曲线 | Walk through the $4.22T peak → $3.18T trough → $952B single-day rebound → post-return pullback & 4 layers of disguise | `stat-hero` | `inv` | `data-count="9520"` + SVG 描线股价折线图（基于真实 CSV） | 0.8 |
| 5 | `act1-gate` | context | **第一幕 · 事实与信源审计**：把商业合规事实与华盛顿政治放料做“认识论切割” | Introduce the "Two Ops" epistemic separation: Op 1 (Megaspeed export compliance) vs. Op 2 (the coordinated midterm intelligence leak) | `statement` | `base` | `wipe` + `rule` | 0.7 |
| 6 | `act1-questions` | core | **击穿“枕边话泄密叛国论”的四个认识论追问**：机密泄露动机、防御性简报缺失、GDSII 技术壁垒、特工定性退缩 | Idiomatic podcast points: felony leak under NSA Rubio; lack of defensive briefing (Swalwell/Fang Fang); GDSII tape-out files vs pillow talk; House Intel Chair "useful idiot" walk-back | `steps-reveal` | `alt` | `data-step="1..4"` 逐步揭示 | 1.2 |
| 7 | `act1-nyt-drift` | core | **《纽约时报》跨越十三个月的四阶段框架漂移**：从贸易合规调查到“湖南兵工厂大院”出身有罪论 | Trace NYT framing drift from Oct 2025 trade story → Oct 29 "Spy Plot" → Nov 11 workplace pivot → biographical profiling after "no evidence" admission | `bento` | `base` | 4 格演进矩阵 + `data-stagger` | 1.0 |
| 8 | `act1-audit` | core | **认识论证据分级表**：严格区分“已核实事实”“待查争议区”与“已被证伪的舆论跳跃” | Epistemic audit separating verified facts (infidelity email, code breach, entity list) from debunked spy claims | `diagram` | `inv` | 三层证据漏斗 + SVG 描线 | 0.8 |
| 9 | `act2-babe-ruth` | shift | **第二幕 · 英雄叙事与归因偏差**：特朗普的“纽约扬基队不能没有贝比·鲁斯” | Trump's Nov 21 Babe Ruth analogy & Romantic Leadership Fallacy: how a 33-year track record warps causal attribution | `split-media` | `base` | Wikimedia 公有领域 Babe Ruth 签名历史原照 + 原话引述 | 1.0 |
| 10 | `act2-attribution` | core | **光环效应下的双重标准**：同一项制度违规，在“创始人神话”与“现代公司制度”下的两种面孔 | Contrast 60 direct reports, subordinate affair, Megaspeed ties, and "violation doesn't mean walking you out" under Halo Effect vs institutional rules | `versus` | `alt` | 左右对照表 + `left`/`right` 动效 | 0.9 |
| 11 | `act2-media-matrix` | core | **跨语境媒体框架四方对比**：《纽约时报》国安框架、《经济学人》法治框架、硅谷功利框架与中文舆论场 | Compare how four media ecosystems select facts and embed hidden value premises | `bento` | `base` | 四象限媒体框架矩阵 | 0.8 |
| 12 | `act3-redlines` | core | **第三幕 · 公共问责的边界**：高管私生活何时不再是私事？四条不可逾越的制度红线 | Classmate's English script (Act 3 Part 1): Four clear institutional red lines—conflicts of interest, boss-subordinate power, blackmail risk, quarterly disclosure | `bento` | `inv` | 四维公共问责判据卡片 + 圣克拉拉总部图 | 1.2 |
| 13 | `act3-board-cya` | core | **董事会前六天的“挥泪斩马谡”**：高管季度合规确认函、D&O 责任险免责条款与受托人自保 | Classmate's English script + Section 16 quarterly attestations & D&O insurance fraud exclusion driving the Nov 12–17 resignation acceptance | `diagram` | `base` | 法律责任传导链 SVG 描线图 | 0.9 |
| 14 | `act3-central-bank` | evidence | **后五天的极限反转：“AI 央行行长”的信贷紧缩恐慌与单点绑定帝国** | Classmate's English script (Act 3 Part 2): CoreWeave/Nscale 24% revenue, $500B credit guarantees, cautious interim CEO Colette Kress, 60 direct reports & HBM 20% discount | `stat-hero` | `alt` | 60 直报高管 + 24% Neocloud 营收 + 总统介入 | 1.1 |
| 15 | `act3-benchmark` | core | **横向对标：为什么普罗富莫、科再奇、麦当劳 CEO 永久出局，唯独黄仁勋 11 天复职？** | Compare Profumo (1963), Brian Krzanich (Intel), Steve Easterbrook (McDonald's), Sam Altman, and Jensen Huang | `steps-reveal` | `base` | 五案横向对比阶梯 | 0.8 |
| 16 | `act4-economist` | shift | **第四幕 · 《经济学人》三周社论交锋**：从“创始人模式”滑向“无赖模式”与“系统重要性老板（G-SIB）” | Classmate's English script (Act 4 Part 1): Three-layer risk concentration (US market → AI → Nvidia → one man), "savior-boss" bailout, and Sarah Guo's $26B open-source counterargument | `quote` | `hot` | 全场唯一 `hot` 朱红社论金句页 + `grain` | 1.1 |
| 17 | `act4-irony` | core | **《经济学人》的自相矛盾与两大地缘政治反讽**：“远程致命开关”与倒逼中国全栈国产算力替代 | Classmate's English script (Act 4 Part 2): Irony of free-market magazine demanding government kill switches; Washington hawks & Beijing self-reliance converging to accelerate China's domestic chip ecosystem | `split-media` | `inv` | 美国国会大厦夜景大图 + 雙重反讽拆解 | 1.0 |
| 18 | `closing` | takeaway | **结语 · 留给明天的国会听证会与四个批判性思维习惯**：他知不知道？他同不同意？ | Classmate's English script (Epilogue): Dec 1–3 Congressional hearings (Did he know? Did he allow it?) and 4 lasting Critical Thinking takeaways | `closing` | `base` | `data-fx="dots"` + 四条思辨带走清单 | 0.8 |

**底色节奏自检**：
`inv` → `base` → `alt` → `inv` → `base` → `alt` → `base` → `inv` → `base` → `alt` → `base` → `inv` → `base` → `alt` → `base` → `hot` → `inv` → `base`
- 没有任何连续 2 页相同底色（更无连续 3 页同底色）！
- `hot` 整页仅在第 16 页出现 1 次（≤2 次）！
- 每 3–4 页有 1 个 `inv` / `hot` 呼吸页（#1, #4, #8, #12, #16, #17）！
- 共使用 9 种不同 `data-layout`（`cover`, `split-media`, `versus`, `stat-hero`, `statement`, `steps-reveal`, `bento`, `diagram`, `quote`, `closing`）！
