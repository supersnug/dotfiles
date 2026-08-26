# External Research

Use this guide when the answer depends on facts outside the current repository.

## Source Ownership

Match each claim to the source that owns it:

- API behavior and limits: official API documentation, schemas, or provider source.
- Standards and protocols: the governing specification or standards body.
- Library behavior: official documentation, release notes, and upstream source at the relevant version.
- Product availability and pricing: the provider's current product and pricing pages.
- Privacy, retention, training use, or legal terms: the provider's governing policy, terms, DPA, or subprocessors list.
- Security claims: official security documentation, attestations, advisories, or source evidence.

Secondary sources may identify terminology or point to primary material. Do not use a comparison blog or search snippet as final authority when the owner publishes the fact.

## Process

1. Record the product, model, API, library, or standard identity precisely.
2. Establish relevant version, plan, region, jurisdiction, and date boundaries.
3. Fetch primary pages directly and follow references to the owning document.
4. Test first-party APIs only when safe, authorized, and needed to answer a fact not established by documentation.
5. Preserve the distinction between documented support, observed support, marketing claims, and inference.
6. Recheck mutable facts immediately before finalizing the artifact.

## Citations

Link the exact page or source location supporting the nearby claim. Record retrieval dates for mutable pages. Cite section anchors, source paths, release tags, or commit hashes where available. If a source requires authentication or cannot be linked, describe how another authorized researcher can retrieve it.

## Failure Modes

- Do not rely on search-result snippets as evidence.
- Do not project one plan, region, endpoint, or model's behavior onto another.
- Do not treat silence in documentation as support.
- Do not merge policy language with technical capability claims.
- Do not hide an inaccessible or contradictory source behind a confident summary.
