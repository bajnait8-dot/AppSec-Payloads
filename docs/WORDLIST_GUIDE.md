# Choosing and interpreting inputs

Use the smallest relevant collection for a defined test objective. File counts measure collection size, not coverage or effectiveness. A catalogue entry does not mean a sample has been validated against your application.

| Objective | Start here | Input type and limit |
| --- | --- | --- |
| API endpoint discovery | [API path guide](../Discovery/Web-Content/api/README.md) | Relative paths; discovering a route does not test authorization |
| GraphQL endpoint discovery | [Web-content guide](../Discovery/Web-Content/README.md) | Paths and related resources; distinguish UI assets from query endpoints |
| GraphQL request testing | [GraphQL guide](../GraphQL%20Injection/README.md) | Operations require schema and identity context |
| API object and field permissions | [API testing guide](../API%20Security%20Testing/README.md) | Request examples require separately owned test objects and expected policies |
| Input parsing and Unicode | [General fuzzing guide](../Fuzzing/General-Fuzzing/README.md) | Parse JSON as JSON; keep decoded string values unchanged |
| Platform-specific paths | [CMS lists](../Discovery/Web-Content/CMS/) | Select an applicable product instead of merging unrelated products |
| File and parser behavior | [File inclusion](../File%20Inclusion/), [Upload examples](../File%20Upload/), [XML examples](../XML%20External%20Entities/) | Filename, encoding, or multi-line structure may be meaningful |
| Browser behavior | [XSS](../Cross%20Site%20Scripting/), [CORS](../Cross%20Origin%20Resource%20Sharing/), [CSRF](../Cross%20Site%20Request%20Forgery/) | Page origin, rendering context, and browser behavior matter |
| Workflow behavior | [Business logic](../Business%20Logic%20Flaws/), [Race conditions](../Race%20Condition/) | Requires application state, invariants, and before/after observations |
| Credential policy review | [Credential lists](../Default%20%26%20Common%20Credentials/) | Preserve paired rows and existing probability/count ordering |

## Input conventions

- **Flat list:** independent records separated by LF; leading/trailing whitespace, case, and encoded values may be significant.
- **JSON string array:** decode once with a JSON parser. Strings can contain escaped newlines, quotes, control characters, and Unicode.
- **Multi-line fixture:** keep the entire request, document, or program structure intact. File extensions alone do not determine whether line deduplication is safe.
- **Paired or counted dataset:** preserve alignment and counts; independent sorting can corrupt the dataset.
- **Executable reference:** read as source unless you explicitly intend to run it in an appropriate test environment. Inventory and cleanup commands never execute corpus content; the maintained forensics helper has isolated stub-based tests.

## Snapshot and ordering limits

The [latest content update](CONTENT_UPDATE.md) appends verified entries while retaining original order, case, whitespace, and path conventions. These combined lists are not reranked frequency tables. Fixed-size top-N snapshots and version-labelled lists are kept separate from broad additive refreshes. A library or filename appearing in a list does not imply it exists in every product version.

## Interpreting results

Keep a baseline and the expected application behavior alongside each test. Distinguish an exposed route from sensitive data exposure, an enabled feature from an authorization failure, and a rejected input from an exploitable flaw. A useful finding includes a reproducible case and its observed impact, not merely a wordlist match.

See [the upstream comparison](UPSTREAM_REVIEW.md) for remaining coverage gaps and [the category-note template](templates/CATEGORY.md) when documenting another area.
