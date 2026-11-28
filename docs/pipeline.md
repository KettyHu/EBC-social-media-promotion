# Pipeline · 流水线契约

This document defines what each stage promises and how it fails. It is the contract between the scripts, the skill and any CI job.

## Stage 1 · Extract (`extract_media.py`)

**In:** `--course` (PDF/PPTX, repeatable), `--photos` (folder), `--video` (file), `--out`.
**Out:** `media/` populated with page figures, corrected photos, sampled frames; `media_manifest.json` mapping id → file → source → caption hint.

Rules:
- IDs are stable and derived from source (`p001-1` = page 1, figure 1; `ph-03` = third photo; `vd-01f1` = first frame of first clip).
- Photos get EXIF rotation applied and near-duplicates dropped (`--min-px` filters thumbnails).
- Text-only pages and vector charts produce **no** figure; the draft must describe what to shoot instead.
- Missing optional dependency (`python-pptx`, `Pillow`) → clear error, exit 2.

## Stage 2 · Draft (agent + `assets/pack-template.md`)

**In:** extracted media, courseware text, teacher notes.
**Out:** `pack.md` with seven blocks: cover, WeChat article, Xiaohongshu notes, image prompts, schedule, gate report placeholder, manifest appendix.

Rules:
- Theory content may be rewritten for readability but never re-derived: no new numbers, no new mechanism.
- `实验总结` stays empty with a placeholder.
- Every intended figure is `（图片：图注｜@id）`; every unshot figure is `（图片：要拍什么）`.

## Stage 3 · Compliance gate (`check_post.py`, 73 rules)

**In:** `-p wechat|xhs|video|auto`, `-f file|-` or `--title/--body`, `--collection`, `--dir`.
**Out:** findings with stable codes; exit `0/1/2`.

Failure behaviour:
- `error` findings mean the draft cannot be published as-is (missing declaration, over length red line, missing author identity, duplicated titles in a collection).
- `--fix` only touches mechanical classes (subscripts, `mL`, Chinese punctuation, image brackets) and writes a separate fixed file; it never edits prose.
- `--ignore CODE` requires a stated reason in the pack's gate report.

## Stage 4 · Tone gate (`check_tone.py`, 20 rules)

**In:** same targeting flags as stage 3, plus `--dir`, `--json`, `--strict`.
**Out:** `human_score` 0–100, `ai_density`, findings `T-001…T-020`; exit `0/1/2`.

Failure behaviour:
- Diagnose-only by design: the linter cannot rewrite, and the caller may run at most two rewrite passes.
- Rewrite intensity is chosen from 1 (light) to 2 (medium); 3 (heavy) is allowed only when the draft has no factual anchor at all.
- Protected content (greetings, declarations, author line, image slots, empty summary, tags, schedule) is never removed, even when a rule would score better without it.

## Stage 5 · Build (`build_content_pack.py` / `build_article_docx.py`)

**In:** `pack.md` or `article.md`, plus optional `--manifest`, `--require-media`, `--lint`, `--author`.
**Out:** `.docx` with cover, table of contents, page breaks, figure captions numbered `图 N｜…`, gate-report appendix, page numbers.

Failure behaviour:
- `--require-media` + unresolved `@id` → exit 2, no partial pack written.
- Caption without an id, or id without a caption → build warning listing the pair, so the editor fixes one of them.
- Figures keep aspect ratio, capped to the text column width; no upscaling of small frames.

## Stage 6 · Verify (`selftest`, `policy_check`, `package_skill --check`)

- `selftest`: 7 cases / 28 assertions (compliance) and 13 assertions (tone). Both must stay green after any rule change.
- `policy_check`: skill shape + content policy. Adding a rule means adding a case; adding a term means updating the policy list.
- `package_skill --check`: the release zip must contain `SKILL.md`, both linters and the reference set.

## Why this order

Rewriting for tone before checking compliance loses declarations; checking tone before facts exist produces "human-sounding" fiction. Extraction first, facts second, style third, packaging last — each stage can only consume what the previous stage proved.
