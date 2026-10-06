# GraphQL reference inputs

| File | Purpose | Important context |
| --- | --- | --- |
| [introspection.txt](introspection.txt) | Schema and type-introspection query examples | Several names are application-specific; use the observed schema |
| [payload.txt](payload.txt) | Existing GraphQL testing examples | Review each operation, variables, and expected authorization before use |

Endpoint discovery is separate: [the GraphQL path list](../Discovery/Web-Content/graphql.txt) contains route and resource names, not GraphQL operations.

Being able to introspect a schema is not automatically a vulnerability. Assess the application's intended schema exposure, field and object authorization, mutation permissions, and resource limits. Record the identity, operation, variables, expected policy, and observed result for each case. Schema discovery alone does not demonstrate those controls are correct.

For further context, consult the pinned [PayloadsAllTheThings GraphQL chapter](https://github.com/swisskyrepo/PayloadsAllTheThings/tree/3ac27901c711bdf3f5b65a7b1d1820a1f65bd09a/GraphQL%20Injection). The local examples remain unchanged in this refinement.
