# Comparison · 同类项目对照

Written 2026-11-28, from GitHub search results plus each project's own README. Star counts move; they describe scale, not quality. Everything below is deliberately limited to what a reader can verify on those repositories.

## The three families

### 1. One-prompt generators

- `HisMax/RedInk` (≈5.7k stars, Python/Flask) — "one sentence, one image": a prompt becomes a Xiaohongshu post with text and generated pictures.
- `whotto/Video_note_generator` (≈1.8k stars, Python) — a video becomes a Xiaohongshu note, with content and images optimised.

**Strong at:** zero-to-one speed, visual polish, low setup.
**Not their job:** whether the chemistry is right, whether the declaration block exists, whether the note matches the teacher's actual class, and where the figures came from six months later.

### 2. Document converters

- `hugohe3/ppt-master` (≈80k stars) — documents or topics into native PowerPoint with animation and charts.

**Strong at:** layout fidelity, native shapes, template reuse.
**Not their job:** platform-specific copy structure, compliance, tone.

### 3. Agent-skill collections

- `agency-agents`, `awesome-agent-skills`, `baoyu-skills`, and similar catalogs (tens of thousands of stars combined).

**Strong at:** breadth and discovery.
**Not their job:** owning a vertical end to end. A skill in a catalog is a starting point, not a tested pipeline with gates.

## Where BeakerBeat sits

| Dimension | One-prompt generators | Document converters | Skill catalogs | BeakerBeat |
|---|---|---|---|---|
| Unit of work | a sentence / a video | a document | a request | **one class** (courseware + photos + notes) |
| Fact control | model memory | source layout | prompt-dependent | **courseware-bound; gaps left empty** |
| Compliance | none | none | prompt-dependent | **73 rule codes, exit codes** |
| Tone | model default | n/a | prompt-dependent | **20 rule codes, 0–100 score** |
| Output | post + images | slides | varies | **multi-section DOCX + manifest** |
| Auditability | low | medium | low | **manifest + stable codes + selftest** |
| Distribution | web app | CLI/app | install scripts | **CLI + versioned skill release** |

## Honest limits

- BeakerBeat does not generate images. It writes prompts and places real classroom photos; a teacher who wants illustrated posts still needs an image tool (RedInk-style projects are better at that).
- It does not publish. It prepares and checks; posting stays a human action with a human login.
- It does not model platform distribution, by policy. Two posts otherwise identical can perform very differently; the project has nothing to say about that and refuses to pretend otherwise.
- The rule set is tuned for Chinese-language education content on WeChat and Xiaohongshu. Other platforms work through the same structural rules, without platform-specific checks.

## What we could not find elsewhere

A pipeline that (a) extracts figures from courseware with traceable IDs, (b) enforces compliance and human-tone as two separate machine gates, (c) ships a single archival DOCX, and (d) distributes the same engine as both a CLI and a versioned AI skill. Any one of those exists somewhere; the four together did not, as of 2026-11-28.
