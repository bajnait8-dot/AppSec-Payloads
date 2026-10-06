# Maintenance policy

## Scope

The collection contains both data and executable reference material. Maintenance operates on bytes and paths. The inventory and cleanup commands do not run collection scripts, make requests to targets, resolve domains, or unpack imported archives. The test suite invokes only the explicitly maintained forensics helper, with stub commands and synthetic files.

Category paths are kept stable. The [overview](../README.md) groups related areas, and the [catalogue](CATALOG.md) provides direct links to files, including filenames containing spaces and non-ASCII characters.

## Flat-list deduplication

`maintenance/wordlists.json` is an explicit allowlist, not a filename-extension heuristic. Its `preserved_structured_files` section records reviewed exceptions. Files outside the allowlist are never rewritten by `fix`.

For an eligible file the tool:

1. Splits at LF only. Vertical tabs, form feeds, bare carriage returns, NUL bytes, and invalid UTF-8 are not additional record boundaries.
2. Compares entry bytes without the LF/CRLF record terminator. It does not decode escapes, trim data, change case, normalize Unicode, or sort entries.
3. Keeps the first occurrence and its original record bytes. Blank/space-only/tab-only records and configured comment lines remain unchanged.
4. Removes only later occurrences of the same entry. Relative order of the remaining entries is preserved.

Line endings and the absence of a final newline are retained for surviving records. If the last record is a duplicate without a final newline, removing it can leave the previous record's existing newline at EOF. Comments are file-specific; a hash-prefixed password or input is still data unless that file explicitly declares `#` comments.

All wordlist and preserved-file paths are validated before the first cleanup write. Parent traversal, absolute paths, `.git` paths, noncanonical aliases such as `a/./b`, symlinks, missing files, repeated manifest entries, and conflicts with structured-file protection are rejected. Writes are atomic per file and preserve file permissions. A whole multi-file cleanup is not a transaction: a filesystem error during writing may leave earlier eligible files updated, so inspect the diff if a run fails.

## Repetition that must survive

- HTTP fixtures may need repeated request lines and headers.
- HTML, XML, source code, and serialized objects may need repeated delimiters or statements.
- Version-labelled examples may intentionally reuse an input.
- Parallel lists must preserve row alignment; counted and uncounted corpus variants may be related.
- Filename/extension variations and imported package layouts can be test inputs in their own right.
- Similar lists across different categories may have different scopes. They are not globally merged.

For these reasons, `audit` reports identical files without deleting them. The [deduplication record](DEDUPLICATION.md) lists the known identical-file groups and reasons they were retained. Archives are hashed as files; their contents are not deduplicated or executed.

## Commands

| Command | Effect |
| --- | --- |
| `python3 tools/maintain.py check` | Read-only checks of reviewed lists, catalogue freshness, identical-file decisions, import integrity, and maintained local documentation links; exit 1 on findings, 2 on malformed or missing required metadata. |
| `python3 tools/maintain.py fix` | Deduplicate only manifest-listed flat files, retaining first occurrence. |
| `python3 tools/maintain.py audit` | Print JSON groups of byte-identical category files, with SHA-256 hashes. |
| `python3 tools/maintain.py catalog` | Regenerate `docs/CATALOG.md` from existing category files. |
| `python3 tools/review_inventory.py --check` | Verify that the complete file review matches current corpus bytes and recorded source evidence. |
| `python3 tools/review_inventory.py --write` | Regenerate the file-review JSON and Markdown without changing corpus files or fetching upstream data. |
| `python3 -m unittest discover -s tests -v` | Check maintenance and the forensics helper using synthetic fixtures and stub commands. |

An optional `--root /path/to/repository` follows the command. Missing required files are errors, not permission to restore them from Git. Hidden directories, tooling, documentation, and symlinks are excluded from the category-file audit and catalogue. Adding a file does not automatically approve it for line deduplication.

Before a commit, inspect unrelated working-tree changes separately. Neither these commands nor the cleanup creates a commit, stages files, or restores deleted files.

## Import integrity and documentation

The [complete file review](FILE_REVIEW.md) covers every existing category file, with its byte size, SHA-256, Git blob identity, format hint, maintenance status, and available pinned source references in `maintenance/file-review.json`. Source comparison evidence is retained separately in `maintenance/review-evidence.json`. This is an inventory and provenance check, not a claim that every sample is correct, safe, or current. Regenerate the review after an intentional corpus edit; changed comparison evidence is marked stale rather than silently treated as verified. `--check` fails on stale source/helper-review evidence even if the inventory was regenerated afterward.

`maintenance/upstreams.json` records source revisions and source/local hashes for the selected imports. `check` verifies local data and retained licence hashes, full commit identifiers, supported formats, and uniqueness of decoded strings in registered JSON arrays. It does not fetch upstream or validate historical provenance claims independently. An intentional edit to a registered import requires a reviewed metadata update.

`maintenance/file-duplicates.json` records accepted whole-file groups and reasons. `check` flags new groups, added copies, changed content, and stale records. Review them with `audit`; there is no automatic approval or deletion of whole files.

`maintenance/documentation.json` limits link validation to maintained Markdown. The checker supports inline links and images with URL-encoded paths or angle-bracket destinations, checks local file/directory existence and repository containment, and skips fenced code. It does not validate remote URLs, reference-style links, or fragment names. Imported legacy READMEs are not automatically brought under this check.

## GitHub Actions

The workflow runs `check` and the synthetic unit suite on Python 3.9 and 3.14. Official checkout/setup actions are pinned to full commits, checkout credentials are not persisted, and the job has read-only repository permission. The forensics-helper tests require Bash and replace external analysis commands with stubs. It does not execute attack samples, request cloud credentials, or publish artifacts. Local validation does not imply that the hosted workflow has already run.

The catalogue and manifests must match the tree being committed. If you leave unrelated working-tree deletions out of a commit, generate its catalogue from that intended tree rather than assuming the current local catalogue describes it.
