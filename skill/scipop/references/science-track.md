# Science track: compliance and literature citation for biology / chemistry / medicine

> This track handles factual claims that can be verified or falsified against papers, courseware or lab records. It sits beside `check_post.py` (can it be published) and `check_tone.py` (does it read like a person wrote it): **this track checks whether the science holds up and is traceable to a source.**

## 1. When to use the science track

Go through the draft sentence by sentence. Every sentence of the following kinds is a scientific claim and must pass this track:

| Claim type | Example |
|---|---|
| Mechanism / reaction path | Luminol is oxidized under alkaline conditions; the excited product emits light on relaxation |
| Numbers / units / conditions | Peak 425 nm, quantum yield ~1%, 10% H₂O₂, 20 mL final volume |
| Substances / names / terms | 3-aminophthalate (AP²⁻\*), potassium ferricyanide, horseradish peroxidase |
| Effect / causation | Iron ions catalyse H₂O₂ decomposition and accelerate oxidation |
| Detection method / sensitivity | Still detectable at one-in-a-million dilution; false-positive sources |
| Safety / health conclusions | NaOH is caustic, H₂O₂ is irritating, waste disposal |
| Historical cases / quotations | Trial rulings, historical references and their conclusions |

**Boundary**: the literature track (`literature-track.md`) falls back to this track for any scientific claim it touches. Rewriting lyrical passages never touches facts, numbers, terms or quotations.

**Coverage**: after courseware, lab notes or interviews are turned into social copy, every factual sentence passes this track; do not stop at obvious mechanism and number sentences. When unsure whether something is a claim, treat it as one.

## 2. Multi-round concept check (four rounds, no skipping)

### R1 · Extract claims
- List every scientific claim as a row: social-media sentence + claim type + location (article section / note number / video caption).
- When unsure whether something is a claim, treat it as one.

### R2 · Check against courseware and first-hand records
- Cross-check against slides, lab notes, interview records and classroom footage: reagents, concentrations, temperatures, times, observations and conclusions must have a source.
- Numbers, mechanisms or quotations absent from the records are marked `no source`; they must not stay as established facts — rewrite as an observation or delete.

### R3 · Literature check (PubMed)
- Search, match and record following §3. Every claim needing literature support maps to at least one traceable source.
- Record the query, date, hit count and inclusion / exclusion reasons in the reference manifest so it can be re-reviewed.

### R4 · Conflict and downgrade
| Check result | Handling |
|---|---|
| Directly supported | `verified`; attach the citation number in the text |
| Partially supported (same direction, details differ) | `partial`; rewrite to the source-supported wording, marked "indirect support" |
| No literature found or no match in the corpus | `unverified`; the author must confirm the source before publishing; must not look like a cited claim |
| Draft claim conflicts with the source | `conflict`; rewrite or delete before publishing |

## 3. PubMed literature search workflow

### 3.1 Prerequisites
- Use the `pubmed-medical-literature` MCP. **Re-read that skill's `SKILL.md` before calling**, and follow the real tool names and arguments returned; do not reconstruct parameters from memory.
- If the connector is unavailable, report "PubMed search tools are not available in this runtime"; do not substitute shell, HTTP or another source.

### 3.2 Tool selection (narrowest usable operation)
| Task | Tool |
|---|---|
| Subject / controlled vocabulary lookup | `pubmed_lookup_mesh` |
| Subject search (full syntax, filters, year range) | `pubmed_search_articles` |
| Full metadata by PMID | `pubmed_fetch_articles` |
| Open-access corpus search and full abstract | `pubmed_europepmc_search` / `pubmed_europepmc_fetch` |
| Related / citing / cited-by articles | `pubmed_find_related` |
| Identifier conversion (DOI / PMID / PMCID) | `pubmed_convert_ids` |
| Formatted citation (APA / Vancouver / BibTeX, etc.) | `pubmed_format_citations` |
| Look up PMID from a partial citation | `pubmed_lookup_citation` |
| Query spelling correction | `pubmed_spell_check` |

### 3.3 Search and inclusion criteria
1. Start broad with MeSH terms + free-text words, then narrow by year and publication type; record the query and hit count.
2. **Reviews first** for broad claims (mechanism overview, false-positive categories, detection boundaries); **primary studies** for specific numbers (sensitivity, yield, wavelength).
3. Prefer recent reviews plus classic primary studies; when the abstract is insufficient, fetch the PMC full text — do not guess conclusions from titles.
4. For each matched record keep: PMID / PMCID / DOI, title, authors, year, journal, accessible URL, and the original abstract / full-text sentence matching the social-media sentence.

### 3.4 Coverage boundaries (must be labelled honestly)
- PubMed focuses on biomedical literature; pure chemistry history and pre-1930s classics may be absent. Label such sources as courseware / textbook / historical literature; **never fabricate a PubMed match**.
- Citations and abstracts do not replace professional medical diagnosis; health, medication and diagnosis statements are not framed as treatment advice.
- An empty result must not be filled from another source; record "no match in corpus" and route to the `unverified` handling in R4.

## 4. Where citations go

- Mark each claim cluster in the text with `[R1]`, `[R2]`…; the reference list at the end matches the numbers.
- **WeChat article**: attach citations to mechanism, detection / false-positive and safety sections.
- **Xiaohongshu**: attach citations to factual sentences in each note; in short notes put the citation line before the tags.
- **Video**: attach citation numbers to key terms and conclusions in captions or the description.
- A claim without literature support must not be written as a settled conclusion; turn it into a classroom observation or delete it.

### 4.1 Claims without a citation

When a conclusion is introduced by phrases such as 研究表明 / 根据研究 / 文献显示 / 有证据 / 已知 / 证明 / 数据显示 / 报告指出 / 科学家发现 / 研究发现 / 据统计, and the sentence carries no `[R#]`, treat it as a **missing reference**:

1. Flag the spot in the draft: mark the sentence `[缺参考]` in the self-check block; do not present it as a cited conclusion.
2. Add an `unverified` row to `references.json`: `claim` is the sentence, `search_query` the query, `suggested_reference` the candidate direction.
3. Candidate references must come from a real search; when search is unavailable, leave only the query and direction — **never fabricate a record, link, identifier or quote**.

The gate reports such sentences as REF-008 warn: either attach a real source, or downgrade the sentence to a classroom observation.

## 5. Reference Excel deliverable

Every pack containing scientific claims ships a `reference-{topic}.xlsx` alongside the pack.

### 5.1 Columns
| Column | Content |
|---|---|
| `ref_id` | Citation number R1, R2…, matching the in-text mark |
| `platform` | WeChat / Xiaohongshu / Channels·Douyin / Bilibili |
| `post_title` | Corresponding article or note title |
| `claim` | Social-media sentence (the supported original) |
| `matched_paper` | Paper title |
| `authors` | Authors (first three + et al.) |
| `year` | Publication year |
| `journal` | Journal name |
| `pmid` / `pmcid` / `doi` | Identifiers (at least one) |
| `source_url` | PubMed / PMC / DOI accessible link |
| `original_sentence` | Original sentence matching the social-media sentence (direct quote, unchanged) |
| `match_note` | Support type: direct / indirect / background |
| `suggested_reference` | Candidate reference direction / search query (filled when a reference is missing; candidates must come from a real search, no fabricated record) |
| `verification_status` | `verified` / `partial` / `unverified` / `conflict` |

### 5.2 Build commands
Write the structured manifest `references.json` (fields above), then build the workbook:

```bash
python scripts/build_reference_excel.py -i references.json -o reference-topic.xlsx
# Without openpyxl, fall back to a single-sheet CSV
python scripts/build_reference_excel.py -i references.json -o reference-topic.csv --csv
```

### 5.3 Machine gate
```bash
python scripts/check_references.py -f draft.md -r references.json
python scripts/check_references.py -f draft.md -r references.json --json --strict
```

Checks: every in-text `[R#]` resolves to a row; each row has link, original sentence, social-media sentence and paper title; no duplicate numbers; `unverified` / `conflict` unresolved raises an error.

## 6. Mandatory pre-publish verification reminder (do not skip)

> **Reminder locations**: this file §6, `references/checklist.md`, `references/compliance.md`, `references/content-pack.md`, and the pack's self-check block — consistent in all five places.

A skill-side check does **not** mean the pack may be submitted: this track prepares lists, locates gaps and gives prompts; whether it can publish is decided only after the author's own review. Unreviewed, unresolved drafts must not tick originality or be published.

Before publishing, the author must complete the following before ticking the originality declaration:

1. Open `reference-{topic}.xlsx` and click each `source_url`.
2. Compare `original_sentence` against the social-media `claim` word by word: wording, numbers and conclusion agree.
3. Check numbers, links and identifiers (PMID / PMCID / DOI) are not mismatched or fabricated.
4. Resolve `unverified` by adding a source or rewriting; resolve `conflict` by rewriting; for `partial`, confirm the draft wording has been downgraded to what the source supports.
5. Only after all are handled, proceed to the publishing tick flow.

The skill prepares the citation list; **whether the original matches the draft is personally verified by the author before publishing.** The skill does not do this step for them.

## 7. High-risk biology checklist

The following statements are checked strictly and routed back to R2–R4:

- Disease diagnosis, treatment, cure or prevention claims; drugs, doses, indications.
- Toxins, allergens, pathogens, organism names and hazard statements.
- Enzymes, signalling pathways, molecular mechanisms and their direction / role.
- Detection sensitivity, false positives / negatives, method boundaries.
- Human experiments, health advice, skin / wound / medication handling.
- School lab safety: carry "do not try this yourself / professional supervision required"; a classroom demo must not read as medical advice.

## 8. Division with the other gates

| Gate | Checks | Does not check |
|---|---|---|
| `check_post.py` (73 rules) | Can it be published: length, structure, declarations, tags, units, format | Whether the scientific conclusion is correct |
| `check_tone.py` (20 rules) | Does it read human: clichés, grand words, elevation, even structure | Does not change facts |
| This track (science) | Source-backed facts, traceable literature, conflicts resolved | Does not replace compliance declarations or the tone gate |

Report the three conclusions side by side, e.g.: `Compliance PASS · Tone 92/100 · References 12 rows (verified 10 / partial 2)`.
