# API discovery inputs

| File | Purpose | Format |
| --- | --- | --- |
| [api-endpoints.txt](api-endpoints.txt) | Compact general endpoint discovery | 295 distinct relative paths; no leading slash or comments |
| [common_paths.txt](common_paths.txt) | Existing application-specific API path examples | Primarily absolute paths with leading slashes; preserve that distinction |
| [actions.txt](actions.txt) | Existing API action fragments | Fragments, not necessarily complete endpoints |
| [objects.txt](objects.txt) | Existing API object-name fragments | Fragments, not necessarily complete endpoints |

`api-endpoints.txt` is an unmodified, commit-pinned SecLists snapshot. Its [upstream directory guide](https://github.com/danielmiessler/SecLists/tree/9fe5162cb727286b513a03f33a5b61fb13f9deff/Discovery/Web-Content/api) discusses the API collection and its sources, including Chris Lockard's API wordlist. The exact file and hashes are recorded in the [source registry](../../../maintenance/upstreams.json); the [upstream MIT notice](../../../docs/licenses/SecLists-MIT.txt) is retained.

This is a discovery list, not a list of confirmed vulnerable routes or instructions to invoke every method. Names can refer to login, logout, creation, deletion, billing, or other state-changing operations. Select requests according to the application's contract and your test plan. Overlap with other scoped wordlists is intentional.

Finding an endpoint does not assess its authorization. Use the [API testing guide](../../../API%20Security%20Testing/README.md) for the required account, ownership, and expected-result context.

## Action and object variants

The latest refresh adds source-verified entries to `actions.txt`, `actions-lowercase.txt`, `actions-uppercase.txt`, `objects-lowercase.txt`, and `objects-uppercase.txt`. The historical `uppercase` filenames contain capitalized and acronym variants, not exclusively all-uppercase strings. Preserve those exact values; do not derive one variant by case-normalizing another. These are fragments to select for a known API convention, not a requirement to generate every possible combination.
