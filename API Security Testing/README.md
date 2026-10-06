# API security test references

These files contain example requests or parameters. Adapt them to the application's actual routes, methods, schema, and authorization model; they are not standalone scanners.

| File | What it illustrates | Context needed to evaluate a result |
| --- | --- | --- |
| [bola-idor.txt](bola-idor.txt) | Object identifiers, API versions, methods, and header combinations | Two test users with separately owned objects; record the expected access policy |
| [mass-assignment.txt](mass-assignment.txt) | Fields that may need server-side ownership or role restrictions | An approved schema, permitted writable fields, and before/after object state |
| [rate-limit-bypass.txt](rate-limit-bypass.txt) | Request variations relevant to limit enforcement | The intended limit, identity key, observation window, and test traffic budget |

For each case, record the authenticated test identity, object owner, baseline request, expected result, observed result, and relevant application version. A route returning `200` or a changed response size does not by itself prove unauthorized access. Verify the allowed policy and actual object or field visibility.

`bola-idor.txt` mixes request lines and associated headers. Keep its grouping when constructing test requests; do not deduplicate its lines or send each line as a separate payload. Discovery inputs live separately in [the API wordlist directory](../Discovery/Web-Content/api/README.md).

Use the [OWASP Web Security Testing Guide v4.2](https://owasp.org/www-project-web-security-testing-guide/v42/) to structure authorization, session, input-validation, and business-logic coverage. These local examples cover only part of that scope.
