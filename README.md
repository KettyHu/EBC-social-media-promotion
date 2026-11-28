# EBC 社媒创作技能 / EBC Social Media Skill

> 广州外国语学校 AP&AL · EBC 生化社（EcoBioChem Alliance）《社媒运营规范》的执行版  
> Executable edition of the social-media guideline of EBC (EcoBioChem Alliance), Guangzhou Foreign Language School AP&AL.

**公开仓库 · 可读可学，请勿直接冒名发布**  
**Public repository · Free to read and learn from; do not republish under your own club's name.**

> 仓库地址 / Repo: https://github.com/KettyHu/EBC-social-media-promotion
 
> 仓库里放的是「怎么写」的规则与脚本；课堂课件、学生正脸照片、实验原始数据不进仓库。

---

## 这是什么 / What this is

把一节课的课件、课堂照片和视频，一次做成能直接发的社媒内容：公众号长文、小红书笔记包、图片位与提示词、发布排期，以及「能不能发」和「像不像人写的」两道自检。

One lesson's slides, classroom photos and clips go in; publish-ready content comes out: a WeChat article, a Xiaohongshu note pack, image slots and prompts, a publishing schedule, plus two gates — compliance ("can we publish it?") and de-AI tone ("does it read like a person?").

| 中文 | English |
|---|---|
| 公众号按规范五段式成稿，实验总结留空给社长 | WeChat article in the club's five-part structure; the lab summary is left blank for the club president |
| 小红书拆 2–4 条独立笔记，8 风格标题各 1 条 | Xiaohongshu split into 2–4 standalone notes, with one title per style across 8 styles |
| 从 PDF/PPTX 课件逐页抽图，照片转正去重，视频抽帧 | Per-page image extraction from PDF/PPTX, photo rotation/dedup, video frame capture |
| 图片位写成 `（图片：图注｜@素材id）`，构建时直接嵌图 | Image slots written as `(caption | @asset-id)` and embedded at build time |
| 合规自检 73 条规则，去 AI 味 20 条规则 | 73 compliance rules and 20 de-AI-tone rules |
| 交付 `.docx`：七块发布包，或单篇整篇文章 | `.docx` delivery: a seven-part pack, or a single full article |

## 目录 / Layout

```
skill/
├── SKILL.md                     # 技能主文件 / skill entry
├── references/
│   ├── prompts.md               # 规范原文提示词逐字版 / verbatim prompt originals
│   ├── wechat.md                # 公众号流程 / WeChat workflow
│   ├── xiaohongshu.md           # 小红书流程 / Xiaohongshu workflow
│   ├── compliance.md            # 声明与评论模板 / declarations & replies
│   ├── checklist.md             # 发布前检查表 / pre-publish checklist
│   ├── content-pack.md          # 发布包规格 / pack spec
│   ├── media-pipeline.md        # 抽图与嵌图 / media pipeline
│   ├── human-signal.md          # 去 AI 味内嵌规范 / de-AI-tone rules
│   ├── platform-specs.md        # 四平台规范 / platform specs
│   └── check-post-api.md        # linter 调用契约 / linter API contract
├── scripts/
│   ├── check_post.py            # 合规自检 73 条 / compliance linter
│   ├── check_tone.py            # 去 AI 味自检 20 条 / de-AI-tone linter
│   ├── extract_media.py         # 课件抽图、照片转正、视频抽帧
│   ├── build_content_pack.py    # 七块发布包 → docx
│   └── build_article_docx.py    # 单篇文章 → docx
├── assets/pack-template.md      # 发布包源稿模板
└── agents/                      # 宿主 agent 配置
```

## 安装 / Install

把 `skill/` 整个目录放进宿主 agent 的技能目录，目录名保持 `ebc-social-media-writing`：

Copy `skill/` into your agent's skills directory, keeping the folder name `ebc-social-media-writing`:

```bash
# Doubao / 豆包桌面端
cp -r skill "$HOME/AppData/Local/Doubao/User Data/Default/.doubao/agent_mode/workspace/.user_skills/ebc-social-media-writing"

# Claude Code / 其他兼容 agentskills.io 的宿主
cp -r skill ~/.claude/skills/ebc-social-media-writing
```

只依赖 Python 标准库；`extract_media.py` 与 `build_*.py` 额外需要 `python-pptx`、`python-docx`、`pillow`、`imageio-ffmpeg`、`pymupdf`。

Standard library only for the linters. The media and Word builders additionally need `python-pptx`, `python-docx`, `pillow`, `imageio-ffmpeg`, `pymupdf`.

## 快速开始 / Quick start

```bash
# 1. 合规自检：字数、结构、声明、标签、单位、图片位
python skill/scripts/check_post.py -p wechat -f 推文.md
python skill/scripts/check_post.py -p xhs -f 笔记.md
python skill/scripts/check_post.py -p xhs -f 笔记包.md --collection

# 2. 去 AI 味自检：套话、大词、假深刻、强行升华、结构过匀
python skill/scripts/check_tone.py -p wechat -f 推文.md
python skill/scripts/check_tone.py -p xhs --dir ./小红书图文-文案 --strict

# 3. 课件抽图 → 配位 → 嵌图
python skill/scripts/extract_media.py --course 课件.pptx --photos ./课堂照片 --video ./课堂视频 --out ./media

# 4. 出 Word：七块发布包 / 单篇文章
python skill/scripts/build_content_pack.py -f pack.md -o EBC发布包-主题.docx \
  --author "EBC 社团社长 胡慧心" --manifest media/media_manifest.json --require-media --lint lint.txt
python skill/scripts/build_article_docx.py -f 公众号.md -o 公众号文章.docx \
  --manifest media/media_manifest.json --require-media
```

两个脚本都支持 `--json`、`--strict`、`--selftest`，退出码统一：`0` 通过，`1` 有 error（`--strict` 时含 warn），`2` 参数或 IO 错误。

Both linters support `--json`, `--strict` and `--selftest`; exit codes are uniform: `0` pass, `1` error (`--strict`: warnings too), `2` bad arguments or IO.

## 两道门 / Two gates

| 脚本 / Script | 回答的问题 / Question | 规则 / Rules |
|---|---|---|
| `check_post.py` | 能不能发 / can we publish it | 73（TXT 24 · W 19 · X 18 · V 4 · COL 3） |
| `check_tone.py` | 像不像人写的 / does it read human | 20（T-001…T-020） |

交付时并列报结论 / Report both at delivery:

```
合规 PASS（error 0 / warn 2）· 人感 92/100（error 0 / warn 1 / info 1）
```

## 硬指标 / Hard limits

| 项 / Item | 微信公众号 / WeChat | 小红书 / Xiaohongshu |
|---|---|---|
| 标题 / title | ≤64 字（建议 20 字内） | ≤20 字（含 emoji） |
| 正文 / body | 1000–2500 字，上限 5000 | 200–800 字，硬顶 1000 |
| 图片位 / images | ≥4 处 | ≤15 张 |
| 原创 / originality | 发布时勾选，首次漏勾不可补 | 正文写作者身份，发布勾原创 |
| 节奏 / cadence | 周更，配合群发通知 | 每天 1 条，19:00–23:00 或 8:00–9:30 |

## 维护约定 / Maintenance

1. 每次改动先改 `skill/`，再更新 `CHANGELOG.md`。
2. commit message 中英双语：`feat/fix/docs(scope): 中文摘要 / English summary`，正文列出改了什么、影响哪些文件。
3. 每次提交推送 `main`，并在 README 或 CHANGELOG 里留可追溯记录。
4. 不把课堂原图、学生正脸、未授权素材、实验原始数据放进仓库。

1. Change `skill/` first, then update `CHANGELOG.md`.
2. Commit messages are bilingual: `feat/fix/docs(scope): 中文摘要 / English summary`, with a body listing what changed and which files were touched.
3. Push to `main` on every update, and keep a traceable record in `CHANGELOG.md`.
4. Never commit classroom originals, identifiable student faces, unlicensed material, or raw experimental data.

## 版本 / Version

当前 / Current: **v3.1.0**（2026-11-28）— 详见 `CHANGELOG.md`。

## 许可与声明 / License & notice

仓库公开可读，欢迎参考改动自用；但《社媒运营规范》原文、EBC 品牌物料与课件内容版权归广州外国语学校 EBC 生化社（EcoBioChem Alliance）所有，转载或二次发布请注明来源，引用 `references/prompts.md` 的规范原文提示词时不得改写。

Publicly readable; feel free to fork and adapt. The guideline text, EBC branding assets and courseware remain the property of EBC (EcoBioChem Alliance), Guangzhou Foreign Language School — credit the source when republishing, and do not rewrite the verbatim prompt originals in `references/prompts.md`.
