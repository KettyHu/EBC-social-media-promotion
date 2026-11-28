# BeakerBeat

### Where a science lesson finds its beat.

**BeakerBeat turns any science class — slides, lab photos, a phone video, a department meeting — into publish-ready WeChat articles and Xiaohongshu notes, with two machine gates that decide whether it is safe to publish and whether it reads like a human wrote it.**

> **中文一句话**：把任何一节科学课（课件、实验照片、课堂录像、教研会议记录）变成可以直接发的公众号长文和小红书笔记包，并在发布前用两条机器门禁检查「能不能发」和「像不像人写的」。

BeakerBeat is not a prompt pack and not a text polisher. It is a small, auditable **pipeline**: extract media from courseware → draft in a fixed structure → map images to slots → run a 73-rule compliance linter and a 20-rule de-AI-tone linter → assemble a single Word delivery pack you can archive. Every step is a script with an exit code, so a teacher, a club officer or a CI job can all run the same thing and get the same verdict.

---

## Table of contents

- [Why this exists](#why-this-exists)
- [What you actually get](#what-you-actually-get)
- [Two ways to run it](#two-ways-to-run-it)
  - [A. As an AI skill](#a-as-an-ai-skill-recommended-for-teachers)
  - [B. As a command line tool](#b-as-a-command-line-tool)
- [The pipeline](#the-pipeline)
- [Works for every science subject](#works-for-every-science-subject)
- [The two gates](#the-two-gates)
- [Engineering notes](#engineering-notes)
- [How this differs from existing projects](#how-this-differs-from-existing-projects)
- [What it deliberately refuses to do](#what-it-deliberately-refuses-to-do)
- [Repository map](#repository-map)
- [Quickstart](#quickstart)
- [Releases and updates](#releases-and-updates)
- [About this README](#about-this-readme)
- [Credit and license](#credit-and-license)

---

## Why this exists

Science teachers already produce publishable material every week — a demo that worked, a titration that failed, a field trip, a journal club. Almost none of it gets published, because turning a 40-slide deck and 60 phone photos into a structured article is a second job.

Generic AI writing tools solve the wrong half of that problem. They will happily produce fluent paragraphs, and then:

- invent a concentration, a temperature, a success rate that was never measured;
- write the conclusion of an experiment the model never attended;
- flatten a lab session into five balanced paragraphs with a closing uplift;
- and leave the teacher to manually check compliance, image placement and declarations afterwards.

BeakerBeat was built the other way around. It started as the internal publishing standard of a real high-school biochemistry club (Guangzhou Foreign Language School, EBC · EcoBioChem Alliance, guideline by Hu Huixin, 2025–2026), where it ran for a full year of weekly posts. That is why the structure is opinionated: five fixed sections for a WeChat article, 2–4 standalone notes for Xiaohongshu, a mandatory lab-summary block left blank for the human who actually ran the experiment.

**中文**：科学老师每周都在产出可发布的内容，但把 40 页课件和 60 张手机照片变成一篇结构完整的文章是第二份工作。通用 AI 写作工具只解决了一半：它们会写出流畅的段落，然后编造没测过的浓度、温度和成功率，替没上过这节课的模型写实验结论，把所有实验压成几段平衡的排比，最后把合规、配图、声明的检查全丢回给老师。BeakerBeat 反过来做：先定结构，再定素材位，最后用两条机器门禁卡住「合规」和「人味」。

---

## What you actually get

One run produces **one Word delivery pack**, not a chat transcript:

| # | Section | Contents |
|---|---|---|
| 1 | WeChat article | Title options (≤64 chars), abstract, five-part body with inline `（图片：…）` slots, image-slot table, author + declaration block, publishing checklist |
| 2 | Xiaohongshu note pack | 2–4 standalone notes: recommended title + 8 style-variant titles (≤20 chars), body 200–800 chars, cover direction, image order, 3–6 topic tags, author + declarations |
| 3 | Image prompts | For every cover and key figure: how to shoot it for real, plus a generation prompt (subject, framing, light, palette, ratio, no text) |
| 4 | Publishing schedule | Date / platform / piece / time / note — one note per day, spread out |
| 5 | Gate report | Compliance verdict + tone verdict, with rule codes, evidence and fix suggestions |
| 6 | Manifest | Every embedded figure traced to its source (`p001-1`, `ph-02`, `vd-01f1`), so an editor can audit the pack later |

**中文**：一次运行产出**一份 Word 交付包**（而不是聊天记录）：公众号长文＋小红书笔记包＋图片提示词＋发布排期＋双门禁报告＋素材清单。第 6 项是关键——每张图的来源 ID 都记在 manifest 里，三个月后还能查这张图来自第几页课件。

Two extra delivery shapes exist: a single article as `.docx` with figures embedded and captions numbered (`build_article_docx.py`), and a plain Markdown draft for people who only want text.

---

## Two ways to run it

### A. As an AI skill (recommended for teachers)

The skill ships as a **release asset**, so every version hands you a ready-to-install folder.

1. Open [Releases](https://github.com/KettyHu/BeakerBeat/releases) and download `beakerbeat-skill-v<version>.zip`.
2. Unzip it. You get one folder: `beakerbeat/`, containing `SKILL.md` and everything it needs.
3. Drop that folder into your agent's skills directory and restart the agent.

| Runtime | Where the folder goes |
|---|---|
| Doubao / 豆包 office mode | `<User Data>\.doubao\agent_mode\workspace\.user_skills\beakerbeat` |
| Claude Code | `~/.claude/skills/beakerbeat` |
| Any runtime that reads `SKILL.md` folders | its `skills/` directory |

Then talk to the agent in plain language: *"这是我这节课的课件和照片，出一份公众号＋小红书的发布包。"* The skill triggers on courseware, classroom records, meeting notes, "出推文", "拆小红书", "过一下规范", "去AI味".

**中文**：技能以 **release 附件**形式发布。到 Releases 页下载 `beakerbeat-skill-v<版本>.zip`，解压得到一个 `beakerbeat/` 文件夹，整个丢进 agent 的技能目录（豆包 `.user_skills`、Claude Code `~/.claude/skills`）即可。之后直接说「这是这节课的课件，出一份发布包」。

### B. As a command line tool

No install, no API key, no `pip`. Requires Python 3.9+.

```bash
git clone https://github.com/KettyHu/BeakerBeat.git
cd BeakerBeat

python cli/beakerbeat.py doctor          # is everything in place?
python cli/beakerbeat.py demo            # lint a sample article, no files needed
python cli/beakerbeat.py selftest        # both linters self-test
```

Six steps behind one entry point:

```bash
# 1. pull images and text out of the courseware
python cli/beakerbeat.py media \
  --course slides.pdf --course slides.pptx \
  --photos ./class-photos --video ./lab-clip.mp4 --out ./media

# 2. draft the pack (structure in skill/beakerbeat/assets/pack-template.md)

# 3. compliance gate — 73 rules
python cli/beakerbeat.py lint -p wechat -f article.md
python cli/beakerbeat.py lint -p xhs -f notes.md --collection

# 4. tone gate — 20 rules
python cli/beakerbeat.py tone -p wechat -f article.md
python cli/beakerbeat.py tone -p xhs --dir ./notes

# 5. build the Word pack with embedded figures; fail on missing media
python cli/beakerbeat.py pack -f pack.md -o pack-week12.docx \
  --author "Dr. Li" --manifest media/media_manifest.json --require-media --lint lint.txt

# 6. or just one article
python cli/beakerbeat.py article -f article.md -o article.docx
```

Every subcommand forwards its remaining flags to the underlying script, so `python cli/beakerbeat.py lint --help` prints the full linter contract. Exit codes are uniform: `0` pass, `1` warnings, `2` errors.

---

## The pipeline

```
courseware (PDF/PPTX) ─┐
class photos          ─┼─► extract_media.py ─► media/ + media_manifest.json
phone video           ─┘        │
                                ▼
                    draft in fixed structure (pack-template.md)
                                │
                                ▼
        ┌─────────────► lint: 73 compliance rules ──► error≥1 ? stop
        │                       │
        │                       ▼
        │               tone: 20 de-AI rules ──► error≥1 ? rewrite (max 2 passes)
        │                       │
        │                       ▼
        └────────── build_content_pack.py ──► pack.docx (figures embedded, captions numbered)
```

The order is not decorative. Tone rewriting happens **after** compliance, because rewriting for style is exactly where declarations, author lines and image slots get accidentally deleted. The linters run again on the rewritten text, and the pack builder refuses to embed a figure whose ID is missing from the manifest.

**中文**：顺序不是装饰。去 AI 味放在合规之后，因为「为了不像模板」而改写时，最容易被误删的正是声明、作者身份和图片位；改写后重跑两条门禁；打包时 manifest 里查不到的图直接报错，而不是悄悄留空。

---

## Works for every science subject

BeakerBeat is subject-agnostic by construction. The structure comes from the *shape of a class*, not from biology:

| Input | Example | What BeakerBeat does with it |
|---|---|---|
| Courseware | PDF / PPTX, 10–80 pages | extracts figures per page, keeps page IDs, drafts the theory section from the deck |
| Lab photos | phone photos, mixed orientation | corrects EXIF rotation, de-duplicates near-identical frames, classifies into theory / procedure / result / candid |
| Video | lab clip, classroom recording | samples frames as stills; the video itself is referenced by filename, never embedded |
| Written records | meeting notes, teaching-research minutes, transcripts | condensed into a "what we did / what went wrong / what we changed" block — the record most departments never keep |
| Existing posts | past articles | reused as style reference; numbers are never copied without a source |

Validated across biology, chemistry, physics, earth science and STEM club content. Nothing in the rules assumes a wet lab: a physics error analysis or a field-survey write-up passes the same 73 rules.

**中文**：适用性来自「一节课的形状」，不来自学科。生物、化学、物理、地理、天文、环境、医学、工程社团的内容跑同一套规则；没有湿实验的课（物理误差分析、野外调查）同样能过 73 条门禁。会议记录、教研纪要会被整理成「做了什么／哪里没做好／下次怎么改」的记录块——这是多数教研组从来不留下的东西。

---

## The two gates

Both are plain Python, standard library only, deterministic, and callable from CI.

**Gate 1 · compliance — `check_post.py`, 73 rules**
Groups: `TXT` (24), `W` WeChat (19), `X` Xiaohongshu (18), `V` video (4), `COL` collection (3). Covers title/body length red lines, declaration blocks, author identity, image-slot density, chemistry subscripts and unit spacing, punctuation pairing, schedule collisions, tag duplication, and the platform's own editing limits. `--fix` repairs mechanical issues (subscripts, `mL`, punctuation, image brackets); `--report` writes a human-readable file; `--ignore CODE` suppresses one rule with a recorded reason.

**Gate 2 · tone — `check_tone.py`, 20 rules** `T-001…T-020`
Diagnose only, never rewrite. Flags boilerplate openers, abstract nouns used as content, fake depth, forced uplift, decorative metaphor, over-uniform paragraph structure, and drafts with no factual anchor. Reports a 0–100 human score plus AI-tell density, and understands that a teacher's genuine rhetorical question is not a template.

```
合规 · wechat · article.md
2297 字 / 6 段 / 图片位 9 / 声明 3 类
结论 PASS（error 0 / warn 2 / info 1）

人感 · wechat · article.md
人感分 96/100 · 模板句密度 0.4/100 字
结论 WARN（T-015 全篇无第一人称）
```

**中文**：两条门禁都是纯标准库、确定性、可在 CI 里跑。合规 73 条管「能不能发」——字数红线、声明、作者身份、图片位密度、化学式下标与单位空格、排期撞车、标签重复、平台自身的编辑限制；`--fix` 修机械错误，`--report` 出人读的报告。人感 20 条只诊断不改写——套话开场、抽象大词、假深刻、强行升华、装饰比喻、结构过匀、缺事实锚点，给出 0–100 的人感分与模板句密度，并且认得老师真会用的设问句。

---

## Engineering notes

- **Standard library only for the gates.** `check_post.py` and `check_tone.py` have zero third-party imports, so they run on a school laptop with a bare Python and inside any CI image.
- **Optional extras, clearly scoped.** Only the builders need `python-docx` / `Pillow`; only PPTX extraction needs `python-pptx`. A missing extra stops with a clear message instead of producing half a pack.
- **Stable rule codes.** Every finding carries an ID like `W-AUTH-001` or `T-013`, so a fix is auditable and an ignore is explicit.
- **Self-tests in the repo.** `check_post.py --selftest` runs 7 cases / 28 assertions; `check_tone.py --selftest` runs 13 assertions. CI runs both on every push, together with a packaging check and a repo-policy check.
- **Unified CLI.** `cli/beakerbeat.py` wraps six scripts behind one verb set and mirrors their exit codes, so shell scripts and GitHub Actions never need to know file names.
- **Release assets built by script.** `tools/package_skill.py` zips `skill/beakerbeat/` into `dist/beakerbeat-skill-v<version>.zip`; the release workflow attaches it to every tag.
- **Policy guard.** `tools/policy_check.py` fails the build if the skill shape breaks or if feed-manipulation wording enters shipped text. It is a lint on the project itself, not a promise in a README.

**中文**：两条门禁零第三方依赖，学校笔记本和任何 CI 镜像都能跑；只有出 Word 和抽课件图需要 `python-docx` / `Pillow` / `python-pptx`，缺了就明确报错而不是产出半成品；每条结论都有稳定 code，便于审计和定点忽略；仓库自带两套 selftest，CI 每次推送都跑，另外还跑打包检查和仓库政策检查；`cli/beakerbeat.py` 把六个脚本收成一个动词集；`tools/package_skill.py` 负责把技能打成 release 附件。

---

## How this differs from existing projects

Open-source work around Chinese social platforms splits into three families. We looked at each and built for the gap.

| Family | Representative projects | What they optimise | What they leave to you |
|---|---|---|---|
| One-line generators | `HisMax/RedInk` — one sentence in, Xiaohongshu text + images out (≈5.7k stars); `whotto/Video_note_generator` — video in, note out (≈1.8k stars) | speed from a single prompt; image aesthetics | factual accuracy of a science claim, declarations, teacher voice, archiving |
| Document converters | `hugohe3/ppt-master` — documents/topics → native PPTX (≈80k stars) | fidelity of layout and animation | it produces slides, not platform-ready copy |
| Agent-skill collections | `agency-agents`, `awesome-agent-skills`, `baoyu-skills` | breadth: thousands of skills | none of them owns a single vertical end to end |

BeakerBeat sits in a fourth position, and we could not find a project already occupying it:

1. **Education-first, not generic.** The unit of work is *one class*, with courseware page IDs, lab photos, and the experiment summary only the person who ran it can write.
2. **Two gates instead of one prompt.** Compliance and human-tone are separate rule engines with stable codes and exit codes — the same draft always gets the same verdict, and a reviewer can argue with a specific rule instead of a vibe.
3. **A pack, not a post.** Output is a multi-section Word file plus a manifest of figure provenance — something a department can archive, hand over, or defend.
4. **Distribution built in.** The same content ships twice: a CLI for power users and a versioned skill release for teachers who only talk to an agent.
5. **Refuses the growth layer.** No reach optimisation, no engagement-bait patterns, no commentary on how feeds rank content. Structure, facts and compliance only.

**中文**：现成的开源项目大致三类：一句话生成器（RedInk、Video_note_generator，快但不管科学事实与声明）、文档转换器（ppt-master，产出的是幻灯片不是平台文案）、技能合集（agency-agents 等，广度大但没有一个垂直闭环）。BeakerBeat 占第四类位置：以「一节课」为单位、两条独立规则引擎出可审计结论、产出可归档的 Word 包与素材清单、同一内容双形态分发（CLI＋release 技能）、明确不做增长层。

> Star counts are as observed on GitHub in November 2026 and will drift; they describe scale, not quality.

---

## What it deliberately refuses to do

These are rules in the scripts, not slogans:

1. **No invented facts.** Concentrations, temperatures, yields, success rates and quotations must come from the courseware or the teacher. A missing number is written as a gap, never estimated.
2. **No ghost-written lab summary.** The "实验总结" block is emitted empty with a placeholder. The model does not write what the class learned.
3. **No deletion of compliance furniture.** Greetings, declarations, author lines, image slots, tag lists and schedule rows survive every rewrite pass.
4. **No platform-growth tactics.** The project carries no advice on how content is ranked or distributed, and `tools/policy_check.py` fails the build if such wording appears.
5. **No silent degradation.** A missing figure, a missing manifest entry or a missing dependency stops the build with a message, instead of producing a pack with holes.

**中文**：五条硬规则，都写进脚本里：不编数据（缺就留空，不估算）；不代写实验总结；改写不删声明／作者／图片位／标签／排期；不加任何平台分发技巧，政策检查会拦；缺图缺依赖就明确失败，不产出带洞的交付包。

---

## Repository map

```
BeakerBeat/
├── cli/
│   └── beakerbeat.py            # one entry point for all six steps (stdlib only)
├── skill/
│   └── beakerbeat/              # ← this folder is what the release zip contains
│       ├── SKILL.md             # trigger words, structure rules, workflow
│       ├── references/          # 10 docs: platforms, compliance, tone, media, prompts
│       ├── scripts/             # 5 stdlib tools (2 linters + 3 builders)
│       ├── assets/              # pack template
│       └── agents/              # agent manifests
├── docs/
│   ├── quickstart.md            # 10-minute path from clone to first pack
│   ├── pipeline.md              # stage-by-stage contract and failure modes
│   └── comparison.md            # longer version of the table above
├── examples/
│   └── demo-lesson/             # a tiny sample article + expected verdicts
├── tools/
│   ├── package_skill.py         # builds the release zip
│   └── policy_check.py          # skill shape + content policy guard
├── .github/workflows/           # ci.yml (tests) and release.yml (asset on tag)
├── VERSION                      # single source of version truth
├── CHANGELOG.md
└── README.md                    # you are here
```

---

## Quickstart

```bash
git clone https://github.com/KettyHu/BeakerBeat.git && cd BeakerBeat
python cli/beakerbeat.py doctor
python cli/beakerbeat.py demo
```

Expected: `doctor` reports the skill folder and five scripts; `demo` prints a compliance verdict and a tone verdict for a bundled sample. Then follow `docs/quickstart.md` for the first full pack.

**中文**：三条命令验证环境——`doctor` 检查技能目录与五个脚本，`demo` 跑一篇内置样稿拿到两条门禁的结论，`selftest` 跑两套自测。之后按 `docs/quickstart.md` 走第一份发布包。

---

## Releases and updates

- Version lives in `VERSION`; `CHANGELOG.md` records every change in Chinese and English.
- Tag `vX.Y.Z` triggers `release.yml`, which rebuilds `beakerbeat-skill-vX.Y.Z.zip` from `skill/beakerbeat/` and attaches it to the release, so a download always matches the tagged source.
- Commit messages follow `type(scope): 中文摘要 / English summary`, with a body listing what changed and which files moved.
- The maintainer syncs local edits into `skill/beakerbeat/`, runs `selftest` + `policy_check` + `package_skill --check`, then tags.

**中文**：版本号在 `VERSION`，`CHANGELOG.md` 中英双语记录每次改动；打 `vX.Y.Z` 标签会自动重建技能 zip 并挂到 release，保证下载包与标签源码一致；commit 用「类型(scope): 中文 / English」格式，正文写清改了哪些文件。

---

## About this README

**This README was generated by an AI assistant (Doubao)**, working from the maintainer's product requirements, the repository's actual files, and live GitHub search results for comparable projects — then reviewed and corrected by the maintainer. The comparison table and star counts reflect what was observable on 2026-11-28; behaviour claims are checked against the scripts in this repo, and anything that could not be verified that way was left out rather than guessed.

**中文**：这份 README 由 AI 助手（豆包）根据维护者的需求、仓库真实文件、以及 GitHub 上同类项目的实时检索结果生成，再由维护者核对修改。对比表与 star 数为 2026-11-28 的可观测数据；所有功能描述都能在本仓库脚本里找到对应实现，无法核实的说法一律不写。

---

## Credit and license

- Original publishing standard and first-year deployment: **EBC · EcoBioChem Alliance (生化社), Guangzhou Foreign Language School AP&AL**, guideline by Hu Huixin (2026-11-05). BeakerBeat is the generalized public edition of that internal standard; the school's name is not part of the runtime content, and every institutional string is a `{机构}` placeholder you fill in.
- **Code** (`cli/`, `tools/`, `skill/beakerbeat/scripts/`): MIT — see [LICENSE](LICENSE).
- **Text and rules** (`skill/beakerbeat/references/`, `assets/`, `docs/`): CC BY 4.0 — reuse with attribution.
- Not affiliated with, endorsed by, or operated by ByteDance, Tencent or any platform named in the rules. Platform limits quoted here are the published, user-facing limits at the time of writing.

**中文**：规范原文与首年落地来自广州外国语学校 AP&AL EBC 生化社（胡慧心，2026-11-05），BeakerBeat 是该内部规范的公开通用版；运行时不带校名，机构名一律用 `{机构}` 占位。代码 MIT，文本与规则 CC BY 4.0。与任何平台无隶属关系。
