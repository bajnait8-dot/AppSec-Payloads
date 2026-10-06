# Contributing

## Place an addition

1. Browse [README.md](README.md) and [the catalogue](docs/CATALOG.md) for the closest existing category.
2. Search for the same content before adding another copy. Use descriptive filenames; avoid names such as `new.txt` or `latest.txt` without context.
3. Keep independent one-line inputs separate from multi-line requests, executable source, and explanatory notes.
4. Document the upstream project, source URL, licence, and relevant version when known. Preserve existing authorship and licence notices.
5. Explain meaningful variations, such as case, encoding, filename extension, protocol framing, or affected version. These are not duplicates merely because they look similar.

For a new category or undocumented format, use the [category-note template](docs/templates/CATEGORY.md). Include the intended use, prerequisites, and evidence needed to interpret a result. Add maintained Markdown files to `maintenance/documentation.json` for local link validation. Prefer small, evidenced additions; large unreviewed generated lists are difficult to assess and may add noise.

## Import an upstream dataset

Select a specific file and immutable commit, read its licence and associated notices, and compare it with the closest local list. Keep original authorship and the required notice. Add a record to `maintenance/upstreams.json` containing the upstream repository, full commit, source path, original SHA-256, local SHA-256, licence file and hash, format, and precise transformation. Never use a branch name as an immutable version.

Preserve first-occurrence ordering when deduplicating independent entries. For a JSON array, compare decoded string values rather than physical lines. Do not trim, case-fold, normalize Unicode, or decode URL escapes to remove apparent duplicates. Record any deliberate format transformation explicitly. If the upstream format has contextual repetition, retain it and document why.

The checker validates the local file against the recorded hashes; it does not contact upstream or prove the truth of a provenance claim. Review source evidence before updating a hash. A source refresh is a deliberate contribution, not an automatic download during tests. Large changing datasets can remain linked external resources when vendoring adds little value.

## Review duplicates

```sh
python3 tools/maintain.py audit
python3 tools/maintain.py check
```

The audit compares file bytes; it does not determine whether two filenames serve the same purpose. Check [the retention decisions](docs/DEDUPLICATION.md) before removing an identical file. Preserve links, imported package layout, and file-extension test cases.

Only add a file to `maintenance/wordlists.json` after verifying that each non-comment line is an independent entry. Specify comment prefixes per file: `#` can itself be a test input, so it is not treated as a comment globally. Do not add multi-line examples, licence files, paired datasets, or frequency records to the flat-list manifest.

`check` also compares whole-file duplicate groups with `maintenance/file-duplicates.json`. For a new or changed group, review the paths and purpose, then either remove a redundant addition or update the retention record and explanation. Do not refresh that manifest blindly to make the check pass. A file cannot be registered both for flat-list cleanup and structured preservation.

If a reviewed list gains multi-line examples, remove it from the manifest first or move the examples to an appropriate separate file. Retain distinct encodings and leading/trailing whitespace; do not run a repository-wide `sort -u` or whitespace normalizer.

## Validate a change

```sh
python3 tools/maintain.py fix
python3 tools/maintain.py catalog
python3 tools/review_inventory.py --write
python3 tools/maintain.py check
python3 tools/review_inventory.py --check
python3 -m unittest discover -s tests -v
git diff --stat
```

Review the actual diff before committing. The tests use synthetic fixtures and do not execute collection payloads. If files are missing from your working tree, resolve that separately before generating a catalogue intended for a different tree.

## Pull request checklist

- Describe the change, its category, and why it is useful.
- Include source/provenance where available; never invent attribution.
- Preserve distinct inputs and meaningful filename variants.
- Include no active secrets or personal records.
- Update the catalogue when files are added, removed, or renamed.
- Regenerate the complete file review after corpus changes; review any stale source comparisons.
- Include the maintenance-check and test results.
