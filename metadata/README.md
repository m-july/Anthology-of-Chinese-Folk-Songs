# Song metadata: format and interpretation

Version `v261103` provides UTF-8 JSON Lines files in `curated/` and `model/`. Each line is a complete record conforming to [schema.json](schema.json), with schema identifier `folkmeta-release-song/1`. Both views contain the same 10,481 stable IDs. File names and counts are listed in [index.json](index.json).

## Choose a view

| View | Content | Intended use |
|---|---|---|
| `curated` | Machine candidates with available explicit human confirmations/corrections applied after inference | Lookup, analysis and constructing field-level supervised or weakly supervised datasets |
| `model` | Independent header predictions and source-catalogue context, without human corrections | Auditing automatic predictions and comparison with independent references |

“Curated” does not mean every record or field has been checked by a person. Only 118 records have human annotations, and some of their fields remain pending. Evaluate automatic recognition from the `model` view, never from corrected `curated` values.

Human reviews were used during method development and active review. These examples are not an unseen, random test set. The source catalogue was reconstructed and checked against source images by agents, independently of the human labels; agent review is not human ground truth.

## Identity and score links

| Field | Meaning |
|---|---|
| `id` | Stable `volume_id:song_id`, for example `beijing:1` or an ID containing an underscore/suffix |
| `song_id` | String release identifier; preserve all suffixes and do not coerce to an integer |
| `dataset_version` | `v261103`, the metadata-equipped distribution |
| `score_source_version` | `v260715`, the unchanged score asset version |
| `title` | Existing release title; catalogue title discrepancies are retained in evidence |
| `assets` | `musicxml`, `midi`, `preview`: data-root-relative paths, or `null` when unavailable |
| `empty_score` | Original empty-score placeholder flag; exclude these records from experiments requiring usable scores |
| `ocr_skipped` | Whether this record skipped header OCR; both empty placeholders skip OCR |
| `collection_province` | Scope of the source volume, not an inferred precise song locality |

Use the supplied asset paths, not a path constructed from `volume_id` and title. The historical Shaanxi II folder name contains a warning about missing lyric characters. Paths use `/` and remain usable after moving the dataset to another computer.

The placeholders `tianjin:582` and `tianjin:584` retain their IDs, MusicXML/debug assets and catalogue associations. A placeholder may also retain separately confirmed human metadata; this does not make its score usable.

## Metadata fields

`fields` contains the following nine entries. Each entry includes `value`, `source`, `review_status`, `presence` and `human_label_available`. An unconfirmed nonempty value has `presence=model_candidate`; a missing candidate has `presence=unknown` and JSON `value=null`, not a generated negative class.

| Key | Meaning | Important scope |
|---|---|---|
| `locality` | 地域：locality text printed near the heading | Original historical wording; no automatic modern administrative ID or ethnicity inference |
| `subtitle` | 副标题／曲调名 | Conservatively cleaned heading text; annotation markers are not part of the tune name |
| `tonic` | 简谱调号／音高参照, e.g. `1=♭E`, `6=♯F` | Accidental before note name; not an inferred major/minor key or mode |
| `meter` | Opening meter, e.g. `2/4`, or `散板` | Header or opening score marking; not the full sequence of later meter changes |
| `tempo_text` | 文字速度／表情 | May include descriptive expression or rhythmic-cycle terms, not necessarily a speed category |
| `metronome` | 节拍器标记 | Preserve printed notation; do not assume every value is a scalar quarter-note BPM |
| `category` | 类别 label from source hierarchy, or the available human target | A single field value does not replace the full hierarchy in `catalogue` |
| `ethnicity` | 民族 context | Source-book context or human annotation; not a verified performer identity |
| `cultural_region` | 文化／方言地区 context | Source classification, distinct from administrative geography |

Pitch-reference normalization accepts common sharp/flat forms and orders, while retaining the musical spelling. It does not collapse enharmonic note names or infer mode. `散板` is an explicit free-meter value, distinct from an absent or unreadable time signature. Human notes may mention later meter changes; this release does not supply a complete timed meter-event sequence.

Terms such as `长短` can describe rhythmic cycles. Retained semantic diagnostics should be consulted before converting textual tempo/expression fields into numeric or ordinal targets.

### Human supervision and missingness

`human_supervision_labels` and `human_supervision_mask` are per-field maps. Use a value as a confirmed nonempty human label only when its mask is `true`.

| Review situation | Curated value | Nonempty-value supervision mask |
|---|---|---|
| Explicitly confirmed/corrected nonempty value | Human value | `true` |
| Explicit source absence (`absent`) | `null`; `presence=source_metadata_absent` | `false` |
| Pending, unreviewed or unreadable | Available model candidate is retained; otherwise `null` | `false` |

`human_annotation_states` preserves annotation status and explicit source absence. `human_review` retains sparse original/normalized decisions, revision, notes and provenance hashes where available. In the machine view there is no human review and all human value masks are false.

Source absence means “this metadata was not stated in the checked source.” It does not mean the song has no geographical origin, no ethnic context or no genre. The `presence` field is a metadata/annotation state, not a statement about the world. Unreadable or pending fields must not be silently upgraded to ground truth.

`model_diagnostics` retains machine status, uncalibrated confidence, alternatives, normalization/semantic information and available review signals. Repeated OCR token evidence is summarized by its count, with the full local prediction identified by hash. Record-level `risk_flags` preserve additional localization and review indicators. High recognizer confidence is not a calibrated probability of correctness. Multiple image perturbations and OCR routes have correlated errors. Diagnostics remain model diagnostics when the corresponding curated value has been corrected by a human.

[visual_audit.json](visual_audit.json) contains a separate post-run agent inspection of 14 records excluded from the 118 human references. Its `records` entries can be joined using `id`; `suggested_corrections` lists proposed field changes. These suggestions have `human_verified=false` and remain separate from both published metadata views. They are not human supervision labels. Review them before applying them in a downstream copy, and record any applied overlay explicitly. The inspection found errors with and without prior `risk_flags`; filtering flagged rows alone does not establish correctness.

## Complete source-catalogue hierarchy

Each record's `catalogue` preserves its independent source association. The shared [catalog.json](catalog.json) contains the tree, book descriptions, evidence and exceptions. [category_intervals.jsonl](category_intervals.jsonl) gives inclusive source-number ranges.

| Catalogue field | Meaning |
|---|---|
| `raw_path`, `path_kinds` | Full original path and each level's role: category, ethnicity, cultural region, language or structure |
| `display_path`, `path_normalization` | Conservative display normalization, retaining the original words and applied rules |
| `category_path_raw`, `category_path_display` | Category levels only, preserving original hierarchy depth |
| `analysis_category_path_raw`, `analysis_category_path_display` | Conservative category path for analysis when a finer semantic assignment is unresolved |
| `assignment_node_id`, `section_id`, `book_id`, `toc_number` | Stable catalogue node, interval and source-number association |
| `ethnicity_context_raw`, `cultural_region_context_raw`, `language_context_raw`, `structural_context_raw` | Context separated from genre |
| `catalogue_status`, `semantic_status` | Source-location review and musical-semantic status, assessed separately |
| `identity_review_required` | The release-to-source title/identity needs further confirmation |
| `genre_state` | Distinguishes a source category from a source that has no genre child |
| `source_role`, `catalogue_membership_role` | Song/part, attachment or instrumental-example role |

The assigned node is the deepest applicable source heading; it need not be a leaf. Some headings contain direct song entries as well as subheadings. No artificial “other” child is introduced to equalize depth.

Examples of conservative display normalization include `号子类 → 号子` and `吞喀（山歌） → 山歌`. Original labels and normalization rules remain available. These display changes do not merge nodes or define a cross-volume genre ontology. Human categories can be intentionally coarser; `category_human_relation` records the available relation to the machine/source path rather than replacing that path.

All 10,481 records have a source interval association. Of these, 87 lie under source headings without a genre child; these are not automatically OCR omissions. There are 408 retained identity-review flags and 25 records with unresolved fine-grained category semantics. See [QUALITY.md](QUALITY.md). The full catalogue also retains source-number ranges outside the current score release, including an unresolved Sichuan heading with no released song assigned to it.

`catalogue_status=agent_visual_verified` describes source-layout checking, not independent human ground truth or independently verified musicological semantics. `semantic_status=not_separately_assessed` should be interpreted literally.

## Provenance, pages and related records

`source` preserves the prediction run, machine-result hash, catalogue build ID, source scan number and printed-page candidate/mapping where available. Scan numbers identify ordered source-image files; they are **not** automatically printed page numbers or PDF indices. Local drive paths and private workspace locations are omitted from this portable distribution. Original source images and full OCR/debug caches remain outside the release.

`parent_relation` and `effective_metadata_candidates` preserve possible links to parent songs or related parts. An inherited candidate is not a directly observed header value and is not human-confirmed merely because a relationship exists. It must not silently overwrite an explicit value in the current record.

`suggested_split_group` is a starting point for keeping supported parent/variant relations together. It does not detect every cross-volume duplicate or related melody. For representation learning, additional melody/lyric similarity grouping and collection-level evaluation may be necessary. The instrumental example `tianjin:410_a` and attached parts should be filtered according to the task, using their recorded source roles.

Create downstream genre or geographic prototypes in a separate, versioned mapping. Retain source node IDs, original wording, uncertainty and the mapping rationale. Keep model-derived weak labels, catalogue context and explicit human supervision distinguishable.

## Reading and checking

From the repository root:

```console
python tools/read_metadata.py --id beijing:1
python tools/read_metadata.py --id beijing:1 --view model
python tools/verify_release.py
```

The included tools require Python 3.10 or later and only the standard library. No OCR framework or model weights are required to read the release. The metadata schema, file index, asset inventory, [provenance.json](provenance.json) and root [SHA256SUMS](../SHA256SUMS) support integrity checks. Checksums establish file consistency; they do not establish recognition accuracy.

## Split-distribution layout (2026-11-04)

The Git repository contains metadata and tools. Scores are downloaded separately from the province Release ZIPs. The JSON/JSONL records, source index hashes and stable asset paths remain unchanged. `assets.*` paths are relative to the selected score data root; `metadata/index.json` paths are relative to the metadata root. These roots can be separate directories.

`python tools/verify_release.py` checks the metadata-only repository. Add `--assets present --data-root PATH` to verify all files in downloaded volume directories, or `--assets all --data-root PATH` to require all scores. A successful metadata-only check makes no claim that scores have been downloaded. Details and download links are in the root README.
