# Quickstart · 十分钟从零到第一份发布包

## 0. Check the environment · 检查环境

```bash
git clone https://github.com/KettyHu/BeakerBeat.git
cd BeakerBeat

python cli/beakerbeat.py doctor
python cli/beakerbeat.py selftest
python cli/beakerbeat.py demo
```

`doctor` prints the Python version, the skill folder, the five scripts and any optional imports. `selftest` must end with `all green`. `demo` lints a bundled sample article and returns `0` unless a gate reports an error.

需要 `python-docx` 与 `Pillow` 才能出 Word；只有抽 PPTX 图才需要 `python-pptx`。两条门禁不需要任何第三方包。

## 1. Gather the raw material · 收齐原始素材

One class, three folders:

```
week-12/
├── courseware/       # PDF and/or PPTX of the lesson
├── photos/           # phone photos, any orientation
└── clip/             # optional: a short video of the procedure
```

No material yet? Write `notes.md` with the three facts you remember (what was demonstrated, what failed, what you changed next time) and start from that.

没有素材也可以：先写一份 `notes.md`，记下「演示了什么、哪里失败了、下次怎么改」，照样能走完整条流水线。

## 2. Extract media · 抽素材

```bash
python cli/beakerbeat.py media \
  --course week-12/courseware/lesson.pdf \
  --course week-12/courseware/lesson.pptx \
  --photos week-12/photos \
  --video week-12/clip/demo.mp4 \
  --out week-12/media
```

You get `week-12/media/` (page figures `p001-1.png`, photos `ph-01.jpg`, frames `vd-01f1.jpg`) and `media_manifest.json`. Open a few, then decide which ones carry theory, procedure, result and candid.

## 3. Draft the pack · 写源稿

Copy `skill/beakerbeat/assets/pack-template.md` to `week-12/pack.md` and fill the seven blocks. Two rules that matter more than prose quality:

- every figure you want embedded is written as `（图片：图注｜@p001-1）`;
- the `实验总结` block stays empty — you write it, not the model.

Image slots without a source stay as `（图片：要拍什么）` and the builder will list them at the end, so the photographer knows what is missing.

## 4. Run both gates · 过两道门禁

```bash
python cli/beakerbeat.py lint -p wechat -f week-12/wechat.md
python cli/beakerbeat.py lint -p xhs -f week-12/notes.md --collection
python cli/beakerbeat.py tone -p wechat -f week-12/wechat.md
python cli/beakerbeat.py tone -p xhs -f week-12/notes.md
```

Read exit codes, not vibes: `0` pass, `1` warnings (judge each and note the reason), `2` errors (do not deliver). `--json` gives machine-readable output if you want to wire this into a script.

看退出码，不看感觉：`0` 过、`1` 有 warn（逐条判断并写明保留理由）、`2` 有 error（不能交付）。

## 5. Build the Word pack · 出交付包

```bash
python cli/beakerbeat.py pack -f week-12/pack.md -o week-12/pack-week12.docx \
  --author "李老师" --manifest week-12/media/media_manifest.json \
  --require-media --lint week-12/lint.txt
```

`--require-media` makes the build fail if any `@id` has no file behind it. Without it, missing figures become grey placeholders and are listed in the appendix.

`--require-media` 会让缺图的构建直接失败；不加则留灰色提示位，并在附录列出缺了哪些。

## 6. Publish, then archive · 发布与归档

The `.docx` is the archive artifact: one file with the article, the note pack, prompts, schedule and gate report. Keep it with the manifest so a later editor can trace every figure back to its page.

发布之后把 docx 和 manifest 一起留着——三个月后有人问「这张图哪来的」，答案在 manifest 里。

## Troubleshooting · 常见问题

| Symptom | Cause | Fix |
|---|---|---|
| `skill/beakerbeat not found` | running `beakerbeat.py` from somewhere else | run from the repo root, or set `BEAKERBEAT_HOME` to the skill folder |
| `ModuleNotFoundError: docx` | builders need `python-docx` | `pip install python-docx Pillow` |
| pack built but figures missing | `@id` not in the manifest, or `--require-media` off | check `media_manifest.json`, rerun with `--require-media` |
| linter exits `1` on a clean draft | a `warn` rule matched | read the code, decide, and record the reason in the pack |

