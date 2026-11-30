# direction-approved（方向确认与用户原话记录）

- **用户指定视觉与排版原话**：
  1. `"可以过关了，根据这些制作PPT，具体的前端效果严格根据新做的skill，在排版和托管上可以做一个html主页就跟https://github.com/turtojian520/art-of-communication.git 这个一样并且同样也吧视频还有index.html还有一些别的依赖文件都托管在GitHub pages上面"`
  2. `"注意我要求PPT的正文全部用衬线体中文，然后演讲者视图和演讲稿对应的内容为英文，因为是英文授课要求英文pre"`
  3. `"同学已经做出来了中英对照_第三幕至结语 (1).docx这个就在对应的部分用这个英语，然后前面没有用的部分就你自己恰当翻译一下"`
  4. `"特别是第一部分一些原来取自英语播客的内容，就尽量保持播客嘉宾的地道表达，不要从中文再翻译回去，boby前面的引入也用英语逻辑重新写，模仿经济学人社论的写作风格"`

- **选定方向与设计语法（Editorial Paper · 全衬线中文社论风 + 双屏英文提词系统）**：
  - **主题基底**：基于 `html-deck-studio` 的 `editorial-paper`（冷暖纸张色 `--bg:#efede8` / `--bg-2:#e2dfd7` + 深墨色 `--fg:#15130f` + 经济学人朱红强调色 `--accent:#c4301b`），并将 `--font-display` 与 `--font-body` **统一设为中文衬线体**（`"Noto Serif SC", "Source Han Serif SC", "Songti SC", "STSong", serif`），呈现《经济学人》与深度调查报刊的印刷社论质感。
  - **视觉母题（Visual Motif）**：
    - 报刊社论分栏线（1px/2px 墨线与朱红警示标记）、真实 25 天 NVDA 市值巨幅震荡曲线、四维制度红线与证据分级矩阵、《亿万》× 硅谷现实双视频同台对照。
  - **门户与托管架构**：
    - 参照 `turtojian520/art-of-communication`，提供主题门户首页 `index.html`（含章节筛选、18 页真实渲染缩略图网格、双视频一键播放、小组分工编辑、双屏/单屏启动器）、18 页演示主文件 `slides.html`、演讲者控制台入口 `presenter.html`、中英对照完整讲稿页 `script.html`、图片与信源页 `credits.html` 及静态备份 `static-backup.pdf`。
