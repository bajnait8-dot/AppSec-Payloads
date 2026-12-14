💞 AppSec Payloads

A community collection of application-security test inputs, wordlists, reference examples, and supporting tools for penetration testers and bug bounty researchers.

Start with the category directory that matches your assessment, or browse the [complete file catalogue](docs/CATALOG.md). Existing category names and file paths are retained so bookmarks and tooling remain usable.

For practical file selection and formats, read [the input guide](docs/WORDLIST_GUIDE.md). The [upstream review](docs/UPSTREAM_REVIEW.md) compares six established community projects, explains the latest focused additions, and records remaining coverage gaps.

The [complete file review](docs/FILE_REVIEW.md) records a status for every existing category file, including exact upstream matches, refreshed lists, preserved fixtures, and files whose origin still needs investigation. It distinguishes verified updates from unresolved provenance rather than assuming every file needs new content.

The [latest content update](docs/CONTENT_UPDATE.md) details 12,753 sourced additions across 39 existing lists, the forensics-helper fixes, and explicit reasons for preserving other files.

## Browse the collection

| Area | Categories |
| --- | --- |
| Application inputs | [Command injection](Command%20Injection/), [SQL injection](SQL%20Injection/), [NoSQL injection](NoSQL%20Injection/), [LDAP injection](LDAP%20Injection/), [GraphQL injection](GraphQL%20Injection/), [Template injection](Template%20Injection/), [HTML injection](HTML%20Injection/), [Insecure deserialization](Insecure%20Deserialization/), [Remote code execution](Remote%20Code%20Execution/) |
| Browser security | [Cross-site scripting](Cross%20Site%20Scripting/), [CSRF](Cross%20Site%20Request%20Forgery/), [CORS](Cross%20Origin%20Resource%20Sharing/), [Clickjacking](ClickJacking/), [Content sniffing](Content%20Sniffing/), [Open redirects](Open%20Redirect/) |
| APIs and application workflows | [API security](API%20Security%20Testing/), [JWT](JWT%20Attacks/), [OAuth and SSO](OAuth%20and%20SSO%20Attacks/), [WebSockets](WebSocket%20Attacks/), [Business logic](Business%20Logic%20Flaws/), [Race conditions](Race%20Condition/), [Prototype pollution](Prototype%20Pollution/) |
| HTTP and infrastructure | [CRLF](Carriage%20Return%20Line%20Feed/), [Host headers](Host%20Header%20Injection/), [Request smuggling](HTTP%20Request%20Smuggling/), [Web caching](Web%20Cache%20Deception/), [Path normalization](Path%20Normalization%20Bypass/), [SSRF](Server%20Side%20Request%20Forgery/), [Subdomain takeover](Subdomain%20Takeover/), [Management interfaces](Insecure%20Management%20Interface/) |
| Files and parsers | [File inclusion](File%20Inclusion/), [File upload](File%20Upload/), [XML external entities](XML%20External%20Entities/), [EXIF metadata](Exif-Metadata/) |
| Discovery and test data | [Discovery](Discovery/), [Fuzzing](Fuzzing/), [Default and common credentials](Default%20%26%20Common%20Credentials/), [Usernames](Usernames/), [User agents](User-Agents/), [Auxiliary data and tools](Auxiliary%20Data%20and%20Tools/) |
| Reference collections | [Source-code analysis](Source%20Code%20Analysis/), [Forensics](Forensics/), [Shellcode](Shellcode/), [Web shells](Web-Shells/) |

## Choose the right file

- **Flat wordlists** contain independent entries. Preserve their case, whitespace, encoding, and first-occurrence order.
- **Examples and request fixtures** can span multiple lines. Repeated headers, markup, or delimiters may be required parts of an example.
- **Paired and counted datasets** can rely on row alignment or occurrence counts. Do not independently sort or deduplicate their columns.
- **Imported collections and archives** retain their original paths and notices. Identical bytes do not necessarily mean interchangeable filenames or packages.

Review a file before using it, and use these materials only in systems and assessments you are authorised to test. Nothing in this repository needs to be executed to browse or maintain the collection.

## Maintain the collection

The maintenance commands require Python 3.9 or newer and only its standard library. Run them from the repository root:

```sh
python3 tools/maintain.py check
python3 tools/review_inventory.py --check
python3 tools/maintain.py audit
python3 -m unittest discover -s tests -v
```

`check` validates reviewed wordlists, catalogue freshness, documented identical-file groups, imported-data and licence hashes, and local file links in maintained documentation. `audit` reports byte-identical files without deleting them. To clean the explicitly reviewed lists and regenerate navigation:

```sh
python3 tools/maintain.py fix
python3 tools/maintain.py catalog
```

See [maintenance policy](docs/MAINTENANCE.md), the [deduplication record](docs/DEDUPLICATION.md), and [contribution guidelines](CONTRIBUTING.md). No maintenance command executes payloads, imports archived tools, or sends network requests.

The test suite checks maintenance logic and the forensics helper using synthetic input and stub commands; the helper tests require Bash. The included GitHub Actions workflow runs the same checks and synthetic tests on pull requests and pushes after it is committed. Newly imported datasets have immutable source revisions and retained licence notices in [the source registry](maintenance/upstreams.json).

## Contributing and attribution

Contributions are welcome. Reuse the closest existing category, explain the purpose of an addition, and include its upstream source and licence when known. Do not submit live credentials or personal data.

Thank you to the open-source projects and community members whose work forms this collection. The root [MIT licence](LICENSE) and any notices or licences shipped with imported material must be retained; this cleanup does not change upstream licensing.
