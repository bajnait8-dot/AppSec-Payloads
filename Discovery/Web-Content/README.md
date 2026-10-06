# Web-content discovery

These lists describe possible paths, filenames, and technology-specific resources. An HTTP success status alone does not establish a vulnerability: compare the response with an intentionally missing path and account for redirects, authentication, and catch-all routes.

## Choose a list

| File or directory | Purpose | Input format |
| --- | --- | --- |
| [graphql.txt](graphql.txt) | GraphQL endpoints, consoles, and related static resources | 106 relative paths, no leading slash; no comments |
| [api/](api/) | API endpoint paths and separate action/object fragments | See the API directory guide before combining inputs |
| [swagger.txt](swagger.txt) | Existing Swagger and API documentation paths | Historical list with mixed leading-slash conventions; preserved as-is |
| [CMS/](CMS/) | Product-specific content discovery | Pick the product that is actually in scope |
| [raft-large-directories.txt](raft-large-directories.txt) | Broad directory discovery | Larger input list; avoid treating it as a short smoke test |

## GraphQL source and changes

`graphql.txt` retains the 12 original entries first, then appends 94 new exact entries from the pinned SecLists snapshot. Existing spelling, case, and order are preserved. Generic entries such as `api` or static GraphiQL assets are discovery hints, not proof that a GraphQL query endpoint exists.

The [source registry](../../maintenance/upstreams.json) records the upstream commit, source and local SHA-256 hashes, and transformation. The imported entries are covered by the retained [SecLists MIT notice](../../docs/licenses/SecLists-MIT.txt). See the [upstream review](../../docs/UPSTREAM_REVIEW.md).

Some lists overlap intentionally because they serve different scopes. Choose a suitable list rather than concatenating every list indiscriminately. Keep existing leading-slash and trailing-slash variants intact; the HTTP client's URL-joining behavior determines their meaning.

## Additional refreshed lists

The [2026-10-06 content update](../../docs/CONTENT_UPDATE.md) expands common and product-specific paths, parameter names, media types, API fragments, and filename extensions. Original entries remain first; appending source entries does not produce a newly ranked frequency list. Leading slashes are preserved where the local list already uses them.

Product lists can include administrative and state-changing routes such as logout or shutdown. Discovering a name does not authorize invoking that operation; select methods and paths according to the application contract and assessment scope.
