# 更新记录 / Changelog

本文件按版本记录 EBC 社媒创作技能的每次改动，与 GitHub commit 一一对应。  
Every release is recorded here and mirrored by a GitHub commit.

## [仓库变更 / Repo] - 2026-11-28

- 仓库更名为 `EBC-social-media-promotion` 并转为公开 / Repository renamed to `EBC-social-media-promotion` and switched to public
  - 旧地址 `KettyHu/ebc-social-media-writing` 由 GitHub 自动重定向，无需改动已收藏的链接。  
    The old URL `KettyHu/ebc-social-media-writing` auto-redirects on GitHub, so saved links keep working.
  - README 的「私有 · 禁止外传」声明改为公开协作声明；`skill/` 内容未改动。  
    README visibility notice rewritten for public reading; `skill/` content unchanged.

## [3.1.0] - 2026-11-28

### 新增 / Added

- **去 AI 味内嵌 / de-AI-tone integration**
  - `skill/references/human-signal.md`：六层成因诊断、EBC 高危写法清单、三档改写强度、平台口径、五维准出与四项一票否决。  
    Six-layer diagnosis, EBC-specific AI-tell catalogue, three rewrite intensities, platform register rules, a five-dimension release rubric and four veto conditions.
  - `skill/scripts/check_tone.py`：20 条规则（T-001…T-020），查套话开场、抽象大词、假深刻、强行升华、装饰比喻、结构过匀、缺事实锚点等；只诊断不改写，支持 `--dir`、`--json`、`--strict`、`--selftest`。  
    20 rules (T-001…T-020) for boilerplate openers, buzzwords, fake depth, forced uplift, decorative metaphor, uniform structure and thin factual anchors. Diagnose-only; supports `--dir`, `--json`, `--strict`, `--selftest`.
- `skill/scripts/build_article_docx.py`：单篇公众号 md → 整篇文章 docx（`（图片：图注｜@id）` 嵌图、图注编号、按比例定宽、缺图拦截）。  
  Single WeChat article markdown → one `.docx` with embedded figures, numbered captions, aspect-ratio widths and missing-media failure.

### 变更 / Changed

- `SKILL.md`：新增「去 AI 味：只改说法，不改事实」章节；生成流程插入第 6 步，原第 8 步改为「机器双检」；发布包第五块改为「合规 + 人感」双检结论；硬约束速查补平台口径。  
  Added a de-AI-tone section, inserted it as workflow step 6, renamed the checker step to a dual gate, updated the delivery pack's fifth block, and added platform rows to the hard-limits table.
- `references/wechat.md`、`references/xiaohongshu.md`：各补一步去 AI 味与平台专属 AI 味硬伤。  
  Both platform workflows gained a de-AI-tone step and platform-specific AI-tell pitfalls.
- `references/checklist.md`：新增 12 项「去 AI 味」检查表。  
  Added a 12-item de-AI-tone checklist.
- `references/content-pack.md`、`references/prompts.md`：自检命令与运行协议改为双检。  
  Pack spec and prompt protocol now require both linters.

## [3.0.0] - 2026-11-28

### 新增 / Added

- `skill/scripts/extract_media.py`：PDF 逐页抽图、PPTX 逐片抽图、照片 EXIF 转正与去重、视频抽 3 帧，产出 `media/` + `media_manifest.json`。  
  Per-page PDF / per-slide PPTX extraction, EXIF rotation and dedup for photos, 3-frame video capture, emitting `media/` plus a manifest.
- `skill/references/media-pipeline.md`：抽图 → 配位 → 嵌图流程、缺图降级规则与版权自检。  
  Extraction → slotting → embedding pipeline, graceful missing-image fallback and copyright checks.

### 变更 / Changed

- `build_content_pack.py` 支持 `（图片：图注｜@素材id）` 直接嵌图、图注绑定、`--manifest` 与 `--require-media` 缺图拦截。  
  The pack builder now resolves `(caption | @asset-id)` slots, binds captions, and fails fast with `--manifest` / `--require-media`.

## [2.1.0] - 2026-11-25

### 新增 / Added

- `check_post.py` 扩到 73 条规则（TXT 24 · W 19 · X 18 · V 4 · COL 3）：不文明语言、化学式下标、数字单位空格、中英标点、日期格式、图片位过简、引号配对、数据口径、章节配图、封面与排期等。  
  Expanded to 73 rules covering civility, chemical subscripts, unit spacing, punctuation, date format, thin image captions, quote pairing, data provenance, per-section images, covers and scheduling.
- `--fix`（5 类机械替换）、`--out`、`--report`、`--ignore CODE`；自测 7 用例 28 断言。  
  Added `--fix` (five mechanical rewrites), `--out`, `--report`, `--ignore`; selftest grew to 7 cases and 28 assertions.
- `references/check-post-api.md`：给其他 AI / CI 的调用契约。  
  Machine-readable contract for other agents and CI.

## [1.0.0] - 2026-11-25

### 新增 / Added

- 第一版「课件 → Word 发布包」：`assets/pack-template.md` 七块结构、`references/content-pack.md` 规格、`scripts/build_content_pack.py`。  
  First release of the courseware → Word pack flow: seven-part template, pack spec and builder.

### 说明 / Notes

- `references/prompts.md` 收录规范原文提示词逐字版（公众号 W-01 12 条、小红书 X-01 一句、附件实例）。**改动原文即失效**。  
  Verbatim prompt originals (W-01 twelve clauses for WeChat, X-01 single line for Xiaohongshu, appendix examples). Rewriting them invalidates the guideline.
