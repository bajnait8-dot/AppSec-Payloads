# Content update — 2026-10-06

Added **12,753 distinct entries across 39 existing lists**, preserving each original file as a byte-for-byte prefix. Fixed the local forensics helper and extended validation. No original file was deleted, renamed, or globally normalized.

All 1,027 category files present before this pass were read as data for hashes and format observations. The updated collection has 1,028 category files, including the new forensics guide. **A review entry is not a content change:** many files already match pinned sources, depend on their exact bytes, or lack sufficient source evidence for a reliable refresh. This pass does not claim every sample is current or has been tested.

## Data additions

All additions below come from the pinned [SecLists snapshot](https://github.com/danielmiessler/SecLists/tree/9fe5162cb727286b513a03f33a5b61fb13f9deff). The [source registry](../maintenance/upstreams.json) records source/local hashes and the transformation for each file. The [MIT notice](licenses/SecLists-MIT.txt) is retained. Additions follow source order and do not replace older entries.

| Existing file | Entries added |
| --- | ---: |
| [Auxiliary Data and Tools/curl-protocols.txt](../Auxiliary%20Data%20and%20Tools/curl-protocols.txt) | 4 |
| [Auxiliary Data and Tools/html-tags.txt](../Auxiliary%20Data%20and%20Tools/html-tags.txt) | 7 |
| [Auxiliary Data and Tools/http-request-headers/http-request-headers-common-non-standard-fields.txt](../Auxiliary%20Data%20and%20Tools/http-request-headers/http-request-headers-common-non-standard-fields.txt) | 12 |
| [Auxiliary Data and Tools/http-request-headers/http-request-headers-fields-large.txt](../Auxiliary%20Data%20and%20Tools/http-request-headers/http-request-headers-fields-large.txt) | 20 |
| [Default & Common Credentials/Default-Credentials/mssql-betterdefaultpasslist.txt](../Default%20%26%20Common%20Credentials/Default-Credentials/mssql-betterdefaultpasslist.txt) | 1 |
| [Default & Common Credentials/Default-Credentials/ssh-betterdefaultpasslist.txt](../Default%20%26%20Common%20Credentials/Default-Credentials/ssh-betterdefaultpasslist.txt) | 5 |
| [Default & Common Credentials/Default-Credentials/telnet-betterdefaultpasslist.txt](../Default%20%26%20Common%20Credentials/Default-Credentials/telnet-betterdefaultpasslist.txt) | 2 |
| [Discovery/Infrastructure/common-http-ports.txt](../Discovery/Infrastructure/common-http-ports.txt) | 2 |
| [Discovery/Web-Content/CMS/wordpress.fuzz.txt](../Discovery/Web-Content/CMS/wordpress.fuzz.txt) | 701 |
| [Discovery/Web-Content/CMS/wp-plugins.fuzz.txt](../Discovery/Web-Content/CMS/wp-plugins.fuzz.txt) | 4 |
| [Discovery/Web-Content/Common-DB-Backups.txt](../Discovery/Web-Content/Common-DB-Backups.txt) | 10 |
| [Discovery/Web-Content/CommonBackdoors-PHP.fuzz.txt](../Discovery/Web-Content/CommonBackdoors-PHP.fuzz.txt) | 275 |
| [Discovery/Web-Content/Jenkins-Hudson.txt](../Discovery/Web-Content/Jenkins-Hudson.txt) | 29 |
| [Discovery/Web-Content/Logins.fuzz.txt](../Discovery/Web-Content/Logins.fuzz.txt) | 3 |
| [Discovery/Web-Content/SVNDigger/cat/Language/js.txt](../Discovery/Web-Content/SVNDigger/cat/Language/js.txt) | 3 |
| [Discovery/Web-Content/URLs/urls-SAP.txt](../Discovery/Web-Content/URLs/urls-SAP.txt) | 1 |
| [Discovery/Web-Content/api/actions-lowercase.txt](../Discovery/Web-Content/api/actions-lowercase.txt) | 3 |
| [Discovery/Web-Content/api/actions-uppercase.txt](../Discovery/Web-Content/api/actions-uppercase.txt) | 3 |
| [Discovery/Web-Content/api/actions.txt](../Discovery/Web-Content/api/actions.txt) | 2 |
| [Discovery/Web-Content/api/objects-lowercase.txt](../Discovery/Web-Content/api/objects-lowercase.txt) | 16 |
| [Discovery/Web-Content/api/objects-uppercase.txt](../Discovery/Web-Content/api/objects-uppercase.txt) | 16 |
| [Discovery/Web-Content/big.txt](../Discovery/Web-Content/big.txt) | 8 |
| [Discovery/Web-Content/burp-parameter-names.txt](../Discovery/Web-Content/burp-parameter-names.txt) | 3,865 |
| [Discovery/Web-Content/common.txt](../Discovery/Web-Content/common.txt) | 93 |
| [Discovery/Web-Content/nginx.txt](../Discovery/Web-Content/nginx.txt) | 18 |
| [Discovery/Web-Content/quickhits.txt](../Discovery/Web-Content/quickhits.txt) | 132 |
| [Discovery/Web-Content/raft-medium-directories-lowercase.txt](../Discovery/Web-Content/raft-medium-directories-lowercase.txt) | 1 |
| [Discovery/Web-Content/raft-medium-directories.txt](../Discovery/Web-Content/raft-medium-directories.txt) | 1 |
| [Discovery/Web-Content/ror.txt](../Discovery/Web-Content/ror.txt) | 20 |
| [Discovery/Web-Content/web-all-content-types.txt](../Discovery/Web-Content/web-all-content-types.txt) | 1,696 |
| [Discovery/Web-Content/web-extensions.txt](../Discovery/Web-Content/web-extensions.txt) | 4 |
| [Fuzzing/Encoding-Characters/special-chars.txt](../Fuzzing/Encoding-Characters/special-chars.txt) | 1 |
| [Fuzzing/Passwords/Cracked-Hashes/milw0rm-dictionary.txt](../Fuzzing/Passwords/Cracked-Hashes/milw0rm-dictionary.txt) | 3 |
| [Fuzzing/Passwords/Keyboard-Combinations.txt](../Fuzzing/Passwords/Keyboard-Combinations.txt) | 4 |
| [Fuzzing/Passwords/twitter-banned.txt](../Fuzzing/Passwords/twitter-banned.txt) | 2 |
| [Usernames/CommonAdminBase64.txt](../Usernames/CommonAdminBase64.txt) | 56 |
| [Usernames/Honeypot-Captures/multiplesources-users-fabian-fingerle.de.txt](../Usernames/Honeypot-Captures/multiplesources-users-fabian-fingerle.de.txt) | 5,157 |
| [Usernames/Names/names.txt](../Usernames/Names/names.txt) | 572 |
| [Usernames/cirt-default-usernames.txt](../Usernames/cirt-default-usernames.txt) | 1 |

## Format and scope decisions

- The backup, Jenkins, login, SAP, and quick-hit lists retain their existing leading slash. Only appended source paths receive that prefix; existing slash sequences are unchanged.
- The media-type list gains 1,696 entries. The bare upstream label `haptics` was excluded: it is a category label, not a `type/subtype` value.
- Existing RAFT order and whitespace-bearing entries remain intact. The unpadded `besalu` entry is added separately. Appended lists are combined historical/current snapshots, not newly computed frequency rankings.
- Fixed-size and ranked DNS/password snapshots remain unchanged. Replacing their ranking or growing a top-N list needs a separate, documented snapshot decision.
- The `urls-wordpress-3.3.1.txt` list is preserved. An extra upstream site-health path was not verified against that historical release.
- The extra PSU-prefixed examples in upstream's standard-header file were not imported blindly into that category. Their classification requires separate review.
- `frontpage.txt` and `tomcat.txt` had same-name candidates with different scopes; those candidates were not merged. Other path-convention differences are recorded without claiming that altered slashes have identical request semantics.
- Protocols, HTML tags, media types, credentials, usernames, and CMS paths are test dictionaries. Inclusion does not assert current standardization, support, a valid credential, or a vulnerability.

### Results for the 94 additional source candidates

| Decision | Files |
| --- | ---: |
| different-content-same-name | 2 |
| dns-snapshot-preserved | 3 |
| equivalent-upstream-entries | 17 |
| path-convention-preserved | 20 |
| ranked-snapshot-preserved | 8 |
| refreshed-wordlist | 39 |
| reviewed-source-difference | 3 |
| schema-difference-preserved | 1 |
| versioned-snapshot-preserved | 1 |

Each decision and its local hash are recorded in [review evidence](../maintenance/review-evidence.json), with the complete live-file inventory in [FILE_REVIEW.md](FILE_REVIEW.md). “Preserved” records observations and a reason for no edit; it does not certify freshness.

## Forensics helper

The [helper and usage guide](../Forensics/README.md) now support quoted filenames, an explicit report path, dependency checks, useful error statuses, and append-only reports. The helper rejects input/report collisions and report symlinks, handles filenames beginning with a dash, and reports the actual `Result.txt` destination. Automatic package installation was removed; optional missing tools are recorded as skipped.

Nine synthetic tests use stub executables to check these behaviors. No forensic parser or attack sample is run by those tests. Inventory tests also ensure regenerated reports cannot silently validate stale helper/source-review evidence.

## Preservation and validation

- All 39 refreshed data files retain their complete original byte prefix; only distinct new entries are appended.
- Format inspection found no empty files, Git LFS pointer placeholders, or obvious merge-conflict markers in the original 1,027 category files. This is a structural check, not proof that every example is valid.
- Central directories of 27 ZIP-family archives were readable. Archives were not extracted, executed, or CRC-validated. Eleven UTF-8 byte-order marks were retained in source samples.
- Previously modified files and existing Git deletions are preserved. No files are staged, committed, or pushed by this update.

Run the maintenance and inventory checks plus the synthetic test suite using the commands in [MAINTENANCE.md](MAINTENANCE.md). Tests require Bash for the maintained forensics helper; Python tooling requires Python 3.9 or newer. No model downloads or cloud changes are involved.
