# Anthology of Chinese Folk Songs

**Current Release: v261104 · Data version: v261103.** This is the maintained repository for the latest dataset metadata, documentation and tools.

This dataset contains **10,479 nonempty score records from 14 volumes** of the *Anthology of Chinese Folk Songs* (《中国民间歌曲集成》). The dataset is built with an automatic OMR pipeline, with metadata collected by human and OCR algorithms.

Version **v261103** adds song-level header metadata and source-catalogue hierarchies to the score files from **v260715**. MusicXML, MIDI and debug visualization files are preserved byte for byte.

The score dataset accompanies “The Renaissance of Expert Systems: Optical Recognition of Printed Chinese Jianpu Musical Scores with Lyrics” ([arXiv:2512.14758](https://arxiv.org/abs/2512.14758)). The OMR pipeline is available at [Renaissance of Expert Systems Jianpu OMR Pipeline](https://github.com/m-july/Renaissance-of-Expert-Systems-Jianpu-OMR-Pipeline). This repository maintains the latest metadata, tools and Release downloads.

## Download the data

This Git repository contains **metadata, documentation and tools**. Score files are distributed as **11 independent province ZIPs attached to the [v261104 Release](https://github.com/m-july/Anthology-of-Chinese-Folk-Songs/releases/tag/v261104)**. Same-province volumes are grouped together. Each ZIP can be downloaded independently; these are not multi-part archive segments.

Release tag **v261104** distributes the unchanged **v261103** dataset. Archive filenames and metadata records therefore retain `v261103`; this is a distribution update, not a new recognition run. Current and future downloads are hosted in this repository's Releases.

For a small checkout of the current files, omit the historical score blobs with a shallow clone:

```console
git clone --depth 1 https://github.com/m-july/Anthology-of-Chinese-Folk-Songs.git
```

Earlier commits in this repository still contain the v260715 score files. A full-history clone may therefore be much larger. Existing clones can be updated normally; downloading the old scores again is unnecessary.

- **Metadata only:** clone this repository, or download [ACFS-v261103-metadata.zip](https://github.com/m-july/Anthology-of-Chinese-Folk-Songs/releases/download/v261104/ACFS-v261103-metadata.zip).
- **Metadata + selected scores:** also download the province ZIPs needed below.
- **Complete dataset:** obtain the metadata and all 11 province ZIPs, then extract them to the **same data root**. Original paths and filenames are preserved, including the descriptive Shaanxi II directory name.
- **Download integrity:** the Release provides [SHA256SUMS](https://github.com/m-july/Anthology-of-Chinese-Folk-Songs/releases/download/v261104/SHA256SUMS) and [RELEASE_ASSETS.json](https://github.com/m-july/Anthology-of-Chinese-Folk-Songs/releases/download/v261104/RELEASE_ASSETS.json). Repository-root `SHA256SUMS` checks the repository files; the separate Release checksum file checks the downloadable archives.

| Province | Included volume IDs | Records | ZIP size | Download |
|---|---|---:|---:|---|
| 北京 / beijing | `beijing` | 516 | 68.3 MiB | [ZIP](https://github.com/m-july/Anthology-of-Chinese-Folk-Songs/releases/download/v261104/ACFS-v261103-scores-beijing.zip) |
| 广东 / guangdong | `guangdong` | 1,073 | 59.1 MiB | [ZIP](https://github.com/m-july/Anthology-of-Chinese-Folk-Songs/releases/download/v261104/ACFS-v261103-scores-guangdong.zip) |
| 海南 / hainan | `hainan` | 959 | 45.9 MiB | [ZIP](https://github.com/m-july/Anthology-of-Chinese-Folk-Songs/releases/download/v261104/ACFS-v261103-scores-hainan.zip) |
| 河北 / hebei | `hebei1`, `hebei2` | 1,200 | 81.0 MiB | [ZIP](https://github.com/m-july/Anthology-of-Chinese-Folk-Songs/releases/download/v261104/ACFS-v261103-scores-hebei.zip) |
| 河南 / henan | `henan` | 987 | 129.6 MiB | [ZIP](https://github.com/m-july/Anthology-of-Chinese-Folk-Songs/releases/download/v261104/ACFS-v261103-scores-henan.zip) |
| 江苏 / jiangsu | `jiangsu1`, `jiangsu2` | 1,424 | 76.0 MiB | [ZIP](https://github.com/m-july/Anthology-of-Chinese-Folk-Songs/releases/download/v261104/ACFS-v261103-scores-jiangsu.zip) |
| 吉林 / jilin | `jilin` | 865 | 56.0 MiB | [ZIP](https://github.com/m-july/Anthology-of-Chinese-Folk-Songs/releases/download/v261104/ACFS-v261103-scores-jilin.zip) |
| 陕西 / shaanxi | `shaanxi1`, `shaanxi2` | 1,309 | 107.0 MiB | [ZIP](https://github.com/m-july/Anthology-of-Chinese-Folk-Songs/releases/download/v261104/ACFS-v261103-scores-shaanxi.zip) |
| 上海 / shanghai | `shanghai` | 831 | 67.5 MiB | [ZIP](https://github.com/m-july/Anthology-of-Chinese-Folk-Songs/releases/download/v261104/ACFS-v261103-scores-shanghai.zip) |
| 四川 / sichuan | `sichuan1` | 707 | 57.2 MiB | [ZIP](https://github.com/m-july/Anthology-of-Chinese-Folk-Songs/releases/download/v261104/ACFS-v261103-scores-sichuan.zip) |
| 天津 / tianjin | `tianjin` | 610 | 54.8 MiB | [ZIP](https://github.com/m-july/Anthology-of-Chinese-Folk-Songs/releases/download/v261104/ACFS-v261103-scores-tianjin.zip) |

**GitHub's automatic source archives for the current main branch and the v261104 Release contain metadata and tools, not the scores.** Historical commits of this main repository still contain the old score payload. Use the explicitly attached `ACFS-v261103-scores-*.zip` files for MusicXML, MIDI and PNG assets. No original book scans are included.

The fixed v261103 metadata ZIP and uploaded manifest preserve their original packaging snapshot. For current download URLs, use the table above or [release-assets.json](release-assets.json). Metadata records are unchanged here, but maintenance documentation, distribution provenance and repository checksums can differ. Choose either a clone of this repository or the metadata ZIP as your metadata root; validate it with its own `SHA256SUMS`. Do not overlay the frozen metadata ZIP onto a newer checkout or overwrite its checksum file with the Release attachment checksum file.

## What is included

- MusicXML (`.musicxml`), MIDI (`.mid`) and debug visualization images (`.png`), available in the province Release ZIPs.
- One metadata record for each of the **10,481 release IDs**, including two inherited empty-score placeholders: `tianjin:582` and `tianjin:584`. These placeholders have no MIDI and should be excluded from experiments requiring a usable score.
- Header metadata: locality, subtitle or tune name, Jianpu pitch reference, opening meter or free meter, textual tempo/expression and metronome marking.
- The complete source-catalogue association for each release ID: original and normalized category paths, ethnicity/cultural-region context, evidence references and uncertainty flags.
- Separate machine and curated metadata views. The curated view applies available human decisions **field by field**; the entire dataset is not human-verified ground truth.

| Volume ID | Volume | Release records | Nonempty scores |
|---|---|---:|---:|
| `beijing` | Beijing / 北京 | 516 | 516 |
| `guangdong` | Guangdong / 广东 | 1,073 | 1,073 |
| `hainan` | Hainan / 海南 | 959 | 959 |
| `hebei1` | Hebei I / 河北上 | 513 | 513 |
| `hebei2` | Hebei II / 河北下 | 687 | 687 |
| `henan` | Henan / 河南 | 987 | 987 |
| `jiangsu1` | Jiangsu I / 江苏上 | 788 | 788 |
| `jiangsu2` | Jiangsu II / 江苏下 | 636 | 636 |
| `jilin` | Jilin / 吉林 | 865 | 865 |
| `shaanxi1` | Shaanxi I / 陕西上 | 594 | 594 |
| `shaanxi2` | Shaanxi II / 陕西下 | 715 | 715 |
| `shanghai` | Shanghai / 上海 | 831 | 831 |
| `sichuan1` | Sichuan I / 四川上 | 707 | 707 |
| `tianjin` | Tianjin / 天津 | 610 | 608 |
| **Total** | **14 volumes** | **10,481** | **10,479** |

## Files and quick start

```text
README.md / CHANGELOG.md / PUBLISHING.md / RELEASE_NOTES.md
metadata/
  index.json                    Version, counts and metadata file index
  schema.json                   Song-record JSON Schema
  curated/<volume>.jsonl        Recommended view; available human decisions applied
  model/<volume>.jsonl          Independent machine predictions
  catalog.json                  Source-catalogue tree and evidence
  category_intervals.jsonl       Inclusive source-number ranges
  assets.jsonl                  All score paths, sizes and SHA256 hashes
  provenance.json               Recognition and curation provenance
  quality.json / QUALITY.md     Acceptance statistics and limitations
  visual_audit.json             Separate agent findings, not human GT
  README.md                     Field definitions
tools/
  read_metadata.py              Look up a song by stable ID
  verify_release.py             Check metadata and optionally downloaded scores
  manage_assets.py              Verify/extract downloaded province ZIPs
release-assets.json             Province-to-archive mapping, URLs and SHA256 hashes
provenance.json                 Distribution-layout provenance
SHA256SUMS                     Repository-file checksums (not archive checksums)
```

Metadata is UTF-8 JSON Lines, one record per line and 14 files per view. The two views use the same stable IDs, such as `beijing:1`. The current tracked tree excludes score payloads; older commits retain them. Downloaded scores live under `lyrics-included/` at the selected data root. Existing local score directories can be retained as ignored files.

Python 3.10 or later and the standard library are sufficient. From the repository root:

```console
python tools/read_metadata.py --id beijing:1
python tools/read_metadata.py --id beijing:1 --view model
python tools/verify_release.py
```

The default verifier checks all metadata and repository checksums **without requiring score files**. To verify and safely extract a downloaded province:

```console
python tools/manage_assets.py verify --archives ../downloads --province beijing
python tools/manage_assets.py extract --archives ../downloads --province beijing --dest ../my-dataset
python tools/verify_release.py --assets present --data-root ../my-dataset
```

Omit `--province` to process all 11 archives. `--assets present` validates every expected file in each downloaded volume directory, so a missing file within a present directory fails verification. Use `--assets all` to require the entire collection:

```console
python tools/verify_release.py --assets all --data-root ../my-dataset
```

The extractor refuses to overwrite modified files. Standard ZIP tools also work: merge all `lyrics-included/` folders into one data root, retaining the internal layout. Scores and metadata may be kept separately:

```python
from pathlib import Path
from tools.read_metadata import get_record

metadata_root = Path(".")
data_root = Path("../my-dataset")
song = get_record(metadata_root, "beijing:1")
print(song["fields"]["tonic"]["value"])
print(song["catalogue"]["category_path_raw"])
score_path = data_root / song["assets"]["musicxml"]
```

Use the supplied asset paths rather than reconstructing filenames. Asset paths are relative to the **data root**, which is the repository root only if the ZIPs were extracted there. Metadata paths in `metadata/index.json` are relative to the metadata/repository root.

## Interpretation and limitations

The source catalogue contains **423 hierarchy nodes and 352 number intervals**, covering the 11 combined book catalogues associated with these 14 release volumes. All release records have an interval association. Original categories, simplified labels and conservative analysis paths are retained separately; they are not a unified cross-volume genre ontology. Some catalogue numbers refer to material outside this score release.

Human reviews cover **118 records with varying field coverage**. Use `human_supervision_mask` for confirmed nonempty labels and the explicit annotation states for source absence. An unreviewed value is a candidate, and an empty value does not establish that a real-world attribute is absent. Catalogue reconstruction was reviewed against source scans by agents; it is not user-provided human ground truth. See [metadata usage](metadata/README.md) and [quality and acceptance](metadata/QUALITY.md) before constructing learning targets.

A separate [agent visual spot check](metadata/visual_audit.json) of 14 additional records found four remaining header-field differences in two records. Suggested corrections are supplied separately by ID; they have not been silently applied to either metadata view or promoted to human GT. This mixed random/difficult sample is not a whole-library accuracy estimate. A missing risk flag does not guarantee a correct value.

The new metadata does **not** rewrite the MusicXML key/time signatures, transpose MIDI, repair measures or recover missing lyrics. The score dataset has not been fully cleaned: automatically recognized measures may have unexpected durations, and **some lyric characters are missing in Shaanxi II**. The opening meter field is not a complete sequence of meter changes. Original historical locality and source-book context should not be treated as validated modern administrative IDs or performer identities.

**Original scanned images are not distributed because they are copyrighted works.** The existing PNG files are OMR debug visualizations. This metadata update does not grant additional rights in the underlying publications; no new license is asserted by this release.

The repository's `.gitattributes` disables Git text/line-ending conversion so metadata and checksums remain consistent across clones. `.gitignore` excludes extracted score files, archives and generated caches. Score bytes are preserved independently inside the Release ZIPs. These settings do not replace file verification.

## Note

In this repo, `README.md` and other description texts are drafted by GPT-6 Astra and are human-reviewed.

## Versions

- **v261104** (2026-11-04): [Release](https://github.com/m-july/Anthology-of-Chinese-Folk-Songs/releases/tag/v261104); unchanged v261103 data, with downloads hosted in this maintained repository.
- **v261103** (2026-11-03): song-level header metadata, complete source-catalogue hierarchies, separate machine/curated views and validation artifacts; v260715 score assets retained. [Historical version repository](https://github.com/m-july/Anthology-of-Chinese-Folk-Songs-v261103).
- **v260715**: 10,479 nonempty scores from 14 volumes; [preserved main-repository snapshot](https://github.com/m-july/Anthology-of-Chinese-Folk-Songs/tree/9de9bbe30130a1373bee7ba64e357476320d7ece).
- **v251218**: 8,654 songs from 11 volumes, including four melody-only volumes.
- **v251103** (2025-11-03, CSMT2025): [version repository](https://github.com/m-july/Anthology-of-Chinese-Folk-Songs-v251103).
- **2025-09-01 reviewer subset**: [anonymized subset](https://github.com/m-july/Anonymized-Subset-of-Anthology-of-Chinese-Folk-Songs).

See [CHANGELOG.md](CHANGELOG.md) for the scope of this update. Version `v261103` is distinct from the 2025 conference version `v251103`.
