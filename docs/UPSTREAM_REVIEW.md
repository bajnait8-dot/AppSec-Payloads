# Upstream review and refinement

Initial review on 2026-10-05; content follow-up on 2026-10-06. See [the latest content update](CONTENT_UPDATE.md) for 39 further list refreshes and helper fixes. Initial scope: documentation and category inventories from six established public projects, plus selected files for import. This is a representative comparison, not an audit of every payload in those projects or of every public security repository. References below pin the revisions inspected; they do not claim the newest upstream version forever.

## Projects and applied decisions

| Project snapshot | Useful practice | Local decision |
| --- | --- | --- |
| [danielmiessler/SecLists](https://github.com/danielmiessler/SecLists/tree/9fe5162cb727286b513a03f33a5b61fb13f9deff) | Scoped wordlists, usage notes, attribution, and evidence for additions. | Expanded GraphQL paths; imported the compact API endpoint list; preserved original ordering and path conventions. |
| [swisskyrepo/PayloadsAllTheThings](https://github.com/swisskyrepo/PayloadsAllTheThings/tree/3ac27901c711bdf3f5b65a7b1d1820a1f65bd09a) | Category documentation with prerequisites and references. | Added API and GraphQL category guides plus a reusable documentation template; did not bulk-copy exploit chapters. |
| [fuzzdb-project/fuzzdb](https://github.com/fuzzdb-project/fuzzdb/tree/5656ab25dc6bb43bae32236fab775658a90d7380) | Separate input dictionaries from discovery and response interpretation; retain upstream notices. | Documented file formats and result interpretation; existing imported reference layouts remain intact. |
| [assetnote/wordlists](https://github.com/assetnote/wordlists/tree/6dea231f4cbd356a637851b1c13b83de4da00adb) | Technology-focused datasets with a documented generation process. | Kept as an external source for large or frequently changing discovery lists; no scheduled downloads or additional cloud services. |
| [minimaxir/big-list-of-naughty-strings](https://github.com/minimaxir/big-list-of-naughty-strings/tree/db33ec7b1d5d9616a88c76394b7d0897bd0b97eb) | Machine-readable input edge cases alongside an annotated format. | Added 511 exact-distinct decoded strings as JSON, with pinned provenance and licence; the historical text remains separate. |
| [OWASP/wstg](https://github.com/OWASP/wstg/tree/41825236dfaebda3f605f47963c5640bafd1355d) | Testing scope and versioned references, beyond individual payloads. | Added a coverage-gap review and links to v4.2; no claim that a payload collection implements the whole guide. |

The [source registry](../maintenance/upstreams.json) records all six repository revisions and the exact origin, hashes, transformations, and notices for the imported or expanded files. The initial refinement registered three files; the first full inventory review registered seven further discovery-list refreshes; the latest content pass registered 39 additional list refreshes. Existing files are not attributed to an upstream project based only on their names. Some legacy provenance remains unverified.

## Concrete data changes

| Local file | Change | Preservation and validation |
| --- | --- | --- |
| [graphql.txt](../Discovery/Web-Content/graphql.txt) | 12 to 106 entries: 94 new paths | Original entries and bytes remain first; upstream-only entries appended in their original order |
| [api-endpoints.txt](../Discovery/Web-Content/api/api-endpoints.txt) | Added 295 distinct paths | Exact upstream snapshot; context overlap with other lists is documented |
| [blns.json](../Fuzzing/General-Fuzzing/blns.json) | Added 511 distinct strings | Four repeated decoded strings removed from 515; order and string values retained; JSON escapes preserve Unicode and control characters |

No performance, vulnerability-detection, or complete-bypass claim follows from those counts. Upstream changes require review rather than automatic replacement of local data.

## What was left untouched in the first cleanup

Of 1,022 existing tracked files, the first pass changed 81 flat lists and the root README. The other **940 existing tracked files** were unchanged by that pass: 939 category files and the root licence. Five additional approved flat lists needed no entry removal. The 728 already deleted files were not restored, and four already modified files were preserved.

The [deduplication record](DEDUPLICATION.md) explains the 25 retained identical-file groups. Repetition in request fixtures, versioned examples, paired datasets, imported packages, and extension test cases is not interchangeable with a repeated independent wordlist entry. Files outside the explicit allowlist remain outside automatic line cleanup.

The initial refinement changed one additional existing corpus file, `Discovery/Web-Content/graphql.txt`; the new API and JSON datasets were separate additions. The first complete file review recorded 1,027 category files and 548 upstream blob matches, and added 29 verified entries to seven existing discovery lists. The current [complete file review](FILE_REVIEW.md) includes the later content pass and new forensics guide. Attack samples and previously deleted files remain untouched; the maintained forensics helper has the explicit changes documented in the latest update.

## Coverage assessment and remaining work

These are gaps in documented, reproducible coverage, not assertions that every related string is absent from the corpus.

| Area | Local observation | Next useful contribution |
| --- | --- | --- |
| API authorization and business logic | Example inputs exist, but strings alone do not express ownership, roles, or state | Add small reproducible fixtures with identities, expected outcomes, and application-version context |
| Sessions, recovery, and account lifecycle | No dedicated top-level collection for the full lifecycle | Add reviewed test scenarios and state diagrams before accumulating generic strings |
| HTTP parameter pollution, DOM clobbering, and XS-Leaks | These have dedicated chapters upstream; local material is not clearly indexed by these concepts | Classify existing examples first, then add sourced, documented cases for verified gaps |
| Modern technology discovery | Broad historical lists coexist with product-specific files | Keep optional dated upstream datasets separate; evaluate usefulness and overlap before importing large lists |
| Unicode and parser edge cases | Existing annotated text is hard to consume consistently in automation | The JSON addition provides a defined format; use application assertions to measure its value |
| CSV injection | The local directory currently has no files because of pre-existing deletions | Resolve the intended deletion separately; do not silently restore historical files |
| Legacy attribution | Many existing files do not carry a verified immutable source record | Trace sources incrementally; preserve embedded notices; do not blanket-relicense imported material |

The [OWASP WSTG v4.2](https://owasp.org/www-project-web-security-testing-guide/v42/) is a useful versioned reference for broader testing scope. The upstream [referencing guidance](https://github.com/OWASP/wstg/blob/41825236dfaebda3f605f47963c5640bafd1355d/README.md) explains why versioned links matter.

## Maintenance improvements

- Added focused file-selection and category documentation.
- Extended `check` to detect new or stale identical-file retention decisions, protected-file conflicts, import or licence hash changes, invalid/repeated JSON strings, and broken local file links in maintained documentation.
- Added synthetic regression tests for those checks.
- Added a GitHub Actions workflow with commit-pinned official actions, read-only repository permission, and no persisted checkout credentials. It runs maintenance code and synthetic tests. The maintained forensics helper is invoked only with synthetic input and stub tools; attack samples are not executed.

The workflow is a local addition until this work is committed and pushed. The generated catalogue describes the current working tree; a commit that omits its existing deletions will have a different inventory and must regenerate the catalogue for that intended tree.

The full inventory also checked the [tennc/webshell source inventory](https://github.com/tennc/webshell/tree/6b17eae4a0bc792f996a38ce32772e4db9c7c799) using Git blob metadata. This established matching upstream references for 192 further existing files; it did not download, replace, or execute those samples. The seven source revisions used for inventory matching are in [the review evidence](../maintenance/review-evidence.json).
