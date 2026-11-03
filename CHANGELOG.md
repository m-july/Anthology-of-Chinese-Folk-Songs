# Changelog

## Maintained main-repository layout — 2026-11-04

- Continued `m-july/Anthology-of-Chinese-Folk-Songs` as the maintained latest repository, preserving its existing commit history and the v260715 snapshot.
- Replaced the current tracked score tree with the v261103 metadata, tools and documentation. Existing local score files remain on disk and are ignored; old score blobs remain in historical commits.
- Retained all v261103 province ZIP URLs and manifests in `m-july/Anthology-of-Chinese-Folk-Songs-v261103`; no published attachment is rebuilt or relocated by this change.
- Kept metadata records, schemas, quality reports, query/verification tools and score inventories byte-identical to the version-repository source. Updated only repository-facing documentation, ignore-rule commentary, distribution provenance and repository checksums.
- Documented shallow cloning, the difference between current repository checksums and frozen Release checksums, and the maintainer's publish/archive steps. Future data Releases are planned for the maintained repository.

## Distribution layout update — 2026-11-04

- Kept the v261103 data version, score bytes, metadata values and stable IDs unchanged.
- Moved the publication layout to a metadata/tools repository plus 11 independently downloadable province score ZIPs; same-province upper/lower volumes share one ZIP.
- Added a metadata/tools ZIP, archive manifests and checksums, and a Chinese GitHub Releases publishing tutorial.
- Added metadata-only repository validation and optional full/partial score validation at a separate data root, plus a verified ZIP extractor that preserves existing changed files.
- The previously generated complete ZIP is a local acceptance snapshot with the earlier documentation; the new Release attachments are the intended public distribution.

## v261103 — 2026-11-03

This release adds metadata to the v260715 score collection. The 10,481 MusicXML files, 10,479 MIDI files and 10,481 debug PNG files are byte-identical to their counterparts in the archived v260715 distribution.

### Added

- Header metadata for the 10,479 nonempty score records, with unknown values retained where recognition did not produce a usable candidate.
- A metadata record for every release ID, including the empty-score placeholders `tianjin:582` and `tianjin:584`. Empty placeholders skip OCR; existing confirmed human information and catalogue associations are retained independently.
- Complete source-catalogue associations from 11 combined book catalogues, covering 14 release volumes: 423 hierarchy nodes and 352 source-number intervals. Jiangsu I and II share their source's combined catalogue.
- Original and simplified category labels, conservative analysis paths, contextual ethnicity/cultural-region/language fields, source evidence and explicit uncertainty states.
- Per-volume machine and curated JSONL views. Human decisions from 118 reviewed records are applied after inference, with field-level masks and source-absence states.
- Stable record IDs, portable asset paths, source and output hashes, data schema, lookup and verification tools, and acceptance/quality documentation.

### Preserved

- All score filenames, record identities and original score asset bytes from v260715. No MusicXML key/time signatures or MIDI notes are rewritten by this update.
- Historical place names, original source-category wording, special record suffixes and ambiguous catalogue associations.
- Separate predictions and human decisions. Coarse human genre labels do not replace the source's full category hierarchy.
- The existing score-quality limitations, including measure-duration errors and missing lyric characters in Shaanxi II.

### Interpretation changes

Use the new full source-catalogue paths for provenance-aware classification analysis. Earlier selected or rewritten spreadsheet classes are not the authoritative complete source hierarchy. Cross-volume genre and locality ontologies remain downstream research choices.

The count **10,481** describes release records and metadata rows; **10,479** describes nonempty score records. Neither count establishes that every entry is an independent lyrical song: attached parts, variants and at least one instrumental example have explicit source roles.

## v260715

10,479 nonempty score records from 14 volumes, with MusicXML, MIDI and debug visualization images. This is the score-source version used by v261103.

## Earlier releases

Earlier version links and collection counts are retained in [README.md](README.md).
