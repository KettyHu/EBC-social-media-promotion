# Short-video editing pipeline: raw classroom footage → vertical clips

> Scope: rough-cutting existing classroom footage into vertical short clips (Channels / Douyin / Xiaohongshu). Only cutting, ordering, beat-matching, scoring, subtitling and covers of existing material; no generative video. Companion connector: 剪映 MCP (`jianying-create`).

## 1. Inventory before starting

List the material before submitting any task:

| Item | Record |
|---|---|
| File | Name, local absolute path |
| Duration / orientation | Length, landscape or portrait, original audio present |
| Authorization | Recognisable people in frame are authorised; no unauthorised portrait |
| Purpose | Each source clip becomes one independent short clip; BGM differs across clips in the same batch |

- Format and platform: default 9:16 vertical for Channels / Douyin; 3:4 or 9:16 for Xiaohongshu; follow the user's platform if specified.
- Material must be local files handed over via `attachments:[{path:"absolute path"}]`; download web material locally first. At most 10 attachments per call; beyond that, serial batches in the same project and bound session.

## 2. Cut structure (15–40 seconds)

| Segment | Length | Requirement |
|---|---|---|
| Hook | 0–3 s | Open on the most striking frame: glow, colour change, boil, finished-product contrast; no black-field build-up |
| Body | Middle | Procedure in chronological order; cut empty shots, pauses and repeated actions |
| Landing | Last 3–5 s | One conclusion or an interactive question; no subtitle stacking |

- **Captions**: key actions and terms get captions synced to picture / lip movement; scientific terms match the courseware.
- **Cover**: use the clearest, most striking frame; swap the frame if the first one is blurry.
- **Attribution**: note "filmed during this course" in title or comments; 3–5 tags.
- **Safety**: clips involving hazardous operations carry "do not try yourself / professional supervision required" in frame or description.

## 3. Template and BGM selection

### 3.1 Template / beat matching
- Pick a short-video template or beat-cut format currently available in the editing client that matches the material's mood; cut points align to the music beat.
- Keep batch-wide account recognition: consistent filter, subtitle style and cover layout, but each clip keeps its own picture and track.

### 3.2 BGM
- Choose from the client's licensed music library; **each clip in the batch uses a different track**, no repeats.
- Mood tiers: atmospheric / suspenseful (dark-room glow, forensic scenario), lighthearted record (behind-the-scenes, teamwork), tutorial rhythm (step demo).
- Use licensed tracks only; no third-party IP music or commercial song fragments.

### 3.3 Honest wording
- "Trending" is judged from the client's current template / music list at runtime; the skill does not promise any track stays popular.
- Do not perform any platform-distribution manipulation; titles may be playful but must stay factual.

## 4. 剪映 MCP workflow

1. **Environment check**: the current task runs on the local computer; on a cloud environment, ask the user to switch back to local first — do not search the connector or switch environments automatically.
2. **Task handoff**: `kind:"editor"`; new project via `create_and_submit_task`, existing project via `open_and_submit_task`. Hand over in one pass: user's original words, goal, all attachments and their use, retained constraints, acceptance criteria; concrete steps are arranged by the editing agent.
3. **Session identity**: reuse a stable `hostConversationId` for the round; do not regenerate it each turn.
4. **Follow-up**: after acceptance, poll the same `kind/taskId` per the receipt `heartbeat`; do not resubmit or take over manually while running.
5. **Preview**: after `get_task` reaches `completed`, call `previewAction` first (or `preview_video({projectId})` if no snapshot) to show the preview card in the conversation, then report results and gaps.
6. **Export**: call `export_video` only when the user explicitly asks; on completion deliver the file by the receipt `videoPath` and the "open 剪映" entry.

Before the first task handed to 剪映, output the data-notice paragraph in plain text (see the `jianying-create` SKILL.md "first-task data notice"); once per host conversation.

## 5. Cut self-check

- [ ] First 3 seconds carry a visual hook, no black-field build-up
- [ ] Each source clip maps to one independent clip; count matches the source list
- [ ] BGM differs across the batch, all from the licensed library
- [ ] Captions synced, terms match courseware; no large courseware text exposed
- [ ] Cover clear; attribution "filmed during this course" in place
- [ ] No unauthorised portrait; hazardous operations carry a safety note
- [ ] Title factual; 3–5 tags
- [ ] Scientific picture and conclusion match courseware / lab records (loop back to `science-track.md` when needed)

## 6. Common gaps and handling

| Gap | Handling |
|---|---|
| Material missing a key shot | State the gap, ask for a reshoot; do not pass AIGC material off as a classroom record |
| Landscape source, vertical target | Keep the subject; add blurred sides or letterboxing; do not stretch |
| Original audio noisy | Lead with score + captions; keep necessary on-site sound |
| Editing agent cannot meet the expectation | State the alternative and impact within the task; confirm before changing expectations |
