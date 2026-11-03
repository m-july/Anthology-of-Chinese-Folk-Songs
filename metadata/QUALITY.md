# Quality and acceptance — v261103

The release contains **10,481 metadata records across 14 volumes**, corresponding to 10,479 nonempty scores and two inherited empty-score placeholders. The full metadata run completed at **2026-11-03 23:03:56 Asia/Shanghai**; its final machine/curated aggregates were written at **23:04:09**. No processing errors were reported.

The checks below establish completeness, source association and correct application of human decisions. They do not establish that every automatically extracted value is correct. Machine-readable statistics are provided in [quality.json](quality.json); source versions and hashes are in [provenance.json](provenance.json).

## Integrity and asset preservation

The post-run audit reread all 10,481 completed receipts, full machine predictions, machine metadata and curated metadata. It checked prediction hashes, record/input/run identities, exact catalogue assignments, human-field application and separation of machine predictions from human labels. All 64 frozen configuration/code/model/GT inputs passed SHA256 checks. Both final aggregate hashes and exact ID sets passed, with no duplicate IDs, missing records or integrity errors.

The archived v260715 ZIP passed CRC verification for all 31,442 files, including its README. Its 31,441 score assets were matched against the renamed v261103 directory by exact relative path, size and SHA256. All 10,481 MusicXML hashes also matched the frozen song manifest. The unchanged asset counts are:

| Asset | Files |
|---|---:|
| MusicXML | 10,481 |
| MIDI | 10,479 |
| Debug visualization PNG | 10,481 |

The original README was preserved in the local acceptance archive before the release documentation was updated. The empty placeholders are `tianjin:582` and `tianjin:584`; they are retained as records and are excluded from usable-score counts and OCR evaluation.

## Field coverage

These counts describe **nonempty metadata values**, with 10,481 release records as the scope. They are not accuracy or recall estimates. A missing value can reflect an unstated source field, an unreadable marking or a missed candidate. Human counts below are confirmed **nonempty** labels, excluding explicit absence.

| Field | Machine nonempty | Curated nonempty | Human nonempty labels |
|---|---:|---:|---:|
| Locality | 10,436 | 10,437 | 115 |
| Subtitle/tune name | 4,079 | 4,081 | 69 |
| Jianpu pitch reference | 10,407 | 10,410 | 115 |
| Opening meter/free meter | 10,259 | 10,264 | 117 |
| Textual tempo/expression | 8,618 | 8,620 | 105 |
| Metronome marking | 2,622 | 2,624 | 25 |
| Category | 10,394 | 10,394 | 93 |
| Ethnicity context | 4,804 | 4,804 | 40 |
| Cultural-region context | 2,251 | 2,251 | 16 |

The machine view contains **761** `散板` values; the curated view contains **763** after available human corrections. These refer to the opening meter and do not enumerate later meter changes.

Header conventions vary substantially by volume. Henan, Jilin and Shanghai contain many metronome markings, whereas other volumes predominantly use text. Differences in field coverage between books are not by themselves evidence of recognition degradation.

## Agreement with the available human references

Human decisions were applied to **118 records**, with different fields reviewed on different records. For the six header fields, excluding empty scores and pending/unreadable annotations, **700 field decisions** were eligible for comparison. Explicit source absence is included as a comparable annotation state, without creating a nonempty supervised label.

The machine predictions match **669/700 (95.57%)** after the established field normalization, or **675/700 (96.43%)** when whitespace is additionally ignored.

**This is a development/active-review agreement measurement, not independent test accuracy or estimated whole-library accuracy.** The examples were previously used in development or selected as difficult cases. Both sampling and prior use prevent a representative generalization claim.

| Header field | Comparable | Exact match | Match ignoring whitespace | References stating source absence |
|---|---:|---:|---:|---:|
| Locality | 117 | 113 | 113 | 3 |
| Subtitle/tune name | 116 | 108 | 108 | 47 |
| Jianpu pitch reference | 117 | 114 | 114 | 3 |
| Opening meter/free meter | 117 | 113 | 113 | 1 |
| Textual tempo/expression | 116 | 107 | 113 | 12 |
| Metronome marking | 117 | 114 | 114 | 92 |

Remaining differences include difficult characters or missing subtitle text, truncated locality text, occasional accidentals and missed free-meter/time-signature markings, dotted metronome units, and six whitespace-only tempo-text differences. Confirmed human corrections are applied in the curated view; the machine view retains the independent predictions.

Catalogue context is assessed separately from header OCR. Human annotations may intentionally simplify source labels: for example, `汉族民歌` versus `汉族`, `陕北民歌` versus `陕北`, or a specific leaf category versus a broader human genre label. Exact-string differences in these cases are not a standalone measure of catalogue errors. The full original path and the human target are both retained.

## Additional agent visual spot check

After the full run, 14 records were checked against their header images, one per release volume, excluding all 118 human-reference records. The selection was frozen before viewing with seed `261103`: eight were randomly selected within their volumes and six were selected for difficult markings or risk indicators. Predictions were visible during comparison, so this was not a blind evaluation. The observations are **agent references, not human GT**.

Twelve records agreed on all six header fields. Two records had four differences, leaving 80 of 84 field comparisons in agreement after ignoring the stated text-format variations (tempo whitespace and outer subtitle parentheses/annotation markers). This mixed, very small sample is a sanity check and does not estimate whole-library accuracy.

| Record ID | Field | Published model/curated value | Agent's proposed correction |
|---|---|---|---|
| `hebei1:125` | `locality` | `花` | `保定市` |
| `hebei1:125` | `subtitle` | `碱号` | `硪号` |
| `shaanxi1:158` | `subtitle` | `null` | `山曲` |
| `shaanxi1:158` | `tempo_text` | `中速稍慢` | `中速稍慢 悲切地` |

The Hebei fields already had review flags. The Shaanxi omissions did not, demonstrating that an empty risk list does not prove correctness. Other inspected cases included free meter, accidentals, dotted metronome units, Jiangsu headings without manual title boxes, subtitle annotation-marker removal, and a later first-line meter change that should not replace the opening meter.

[visual_audit.json](visual_audit.json) retains the frozen sample identity, observations, prediction values, crop hashes and suggested corrections by record ID. These suggestions are kept separate; the frozen predictions, human references and published model/curated views were not changed. They may support a reviewed downstream correction overlay, but must not be relabeled as human-confirmed annotations. Source-image crops used for this check are not distributed.

## Cross-volume counts

| Volume | Records | Nonempty scores | Records with human annotations | Curated pitch references | Curated opening meters | Curated free meters | Identity review flags |
|---|---:|---:|---:|---:|---:|---:|---:|
| beijing | 516 | 516 | 8 | 515 | 505 | 108 | 18 |
| guangdong | 1,073 | 1,073 | 9 | 1,071 | 1,039 | 91 | 70 |
| hainan | 959 | 959 | 7 | 954 | 952 | 61 | 59 |
| hebei1 | 513 | 513 | 8 | 512 | 506 | 18 | 17 |
| hebei2 | 687 | 687 | 10 | 679 | 684 | 7 | 37 |
| henan | 987 | 987 | 7 | 984 | 974 | 39 | 27 |
| jiangsu1 | 788 | 788 | 12 | 783 | 758 | 55 | 66 |
| jiangsu2 | 636 | 636 | 13 | 612 | 623 | 2 | 27 |
| jilin | 865 | 865 | 10 | 857 | 851 | 38 | 13 |
| shaanxi1 | 594 | 594 | 7 | 590 | 592 | 15 | 11 |
| shaanxi2 | 715 | 715 | 6 | 713 | 709 | 16 | 12 |
| shanghai | 831 | 831 | 8 | 829 | 783 | 264 | 25 |
| sichuan1 | 707 | 707 | 7 | 704 | 685 | 17 | 14 |
| tianjin | 610 | 608 | 6 | 607 | 603 | 32 | 12 |

## Catalogue limitations

The shared catalogue contains 423 nodes and 352 source-number intervals, reconstructed from the 305 relevant TOC pages and additional source context. It describes 11 combined book catalogues corresponding to these 14 release volumes. Source catalogues retain entries outside the released scores; this is a scope difference, not missing OCR output.

- All 10,481 release records have an interval association. The 29 compound IDs use explicit source-supported relations rather than blindly removing suffixes.
- **87 records** lie under source headings with no genre child. The release preserves this state rather than inventing a genre.
- **408 records** retain `identity_review_required=true`. Their interval placement follows the released identity/number mapping, but title-identity evidence still needs further checking.
- **25 Tianjin records** retain `semantic_status=unresolved`. Their formal catalogue position is preserved; a conservative analysis path falls back to a supported parent category.
- One Sichuan interval for source number 845 has unresolved hierarchy. It is retained in the full catalogue with candidate paths and has no score record in this release.

Agent source-image checking and OCR title agreement are separate evidence layers. Neither turns the catalogue into user-verified human GT. `semantic_status=not_separately_assessed` does not assert that musical semantics have been independently validated.

## Remaining score and metadata risks

The metadata run combines local OCR routes and image variants with specialized musical-marking recognition and catalogue association. Shared detectors, models and perturbations can produce correlated errors. Recognizer confidence is uncalibrated. Record-level `risk_flags` and field-level `model_diagnostics` retain available uncertainty signals; the absence of a flag does not prove correctness.

The asset-preservation checks do not reassess the original OMR score accuracy. Measure durations may require correction, some Shaanxi II lyric characters remain missing, and this release does not repair the score files. Attached parts, variants and the instrumental example `tianjin:410_a` may require task-specific filtering.

The source images, full OCR tokens/crops and local working caches are not included. The portable distribution retains logical source references and hashes. Reproducing the original recognition requires the separately held inputs and pipeline; the included reader and verifier operate on the delivered dataset without those inputs.

For downstream experiments, report the selected view, version, filtering rules and supervision masks. Keep weak machine labels, source-catalogue context and human-confirmed fields distinct. A new independent random human sample would be needed to estimate whole-library accuracy.
