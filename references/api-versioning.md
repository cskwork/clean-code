# API Versioning Gate

Use this guide after characterization tests pass on the unchanged legacy implementation.

## What counts as an API

Treat the target as an API when another independently deployed component or external consumer can depend on its contract, including:

- HTTP, REST, RPC, or GraphQL interfaces;
- published packages, libraries, or SDKs;
- public CLI commands and their output or exit codes;
- webhooks, events, queues, topics, and message schemas;
- file, import/export, or database contracts consumed outside the component;
- plugin or extension interfaces.

A private method is not automatically an API merely because it is callable in the language.

## Required decision question

When the user has not already chosen a strategy, ask:

> I found an externally consumed API. Should I **(A)** refactor its internals while preserving the existing v1 contract, or **(B)** leave the v1 production implementation untouched and add a side-by-side v2 implementation? I recommend **[A or B]** because **[one concrete repository-specific reason]**.

Ask only after the retained legacy characterization tests pass. Do not implement production changes until the user answers.

## Strategy A: preserve v1 in place

Use this when the contract is correct and the goal is internal maintainability.

Protect, as applicable:

- route, method, command, or exported signature;
- request parameters, defaults, required fields, and validation order;
- response type, field names, omission/null behavior, ordering, and serialization;
- status codes, headers, exit codes, error types, and error mapping;
- side effects, events, transactions, retries, and idempotency;
- authentication, authorization, rate limiting, and audit behavior;
- compatibility-relevant performance or resource limits.

Add contract tests around the public interface. Refactor only behind that interface. A cleaner internal model does not justify changing the v1 wire contract.

## Strategy B: add v2 beside untouched v1

Use this when the desired design requires a contract change, when v1 risk is high, or when the user explicitly wants isolation.

Rules:

1. Do not edit v1 production implementation files.
2. Add v2 through the repository's established mechanism, such as `/v2`, a versioned router, package namespace, command, media type, or schema version.
3. Give v2 its own explicit entry point and contract tests.
4. Keep v1 characterization and contract tests running.
5. Document the contract differences and a migration mapping for consumers.
6. Do not deprecate, redirect, or remove v1 unless the user requests it.
7. Do not modify v1 merely to share code with v2. Duplication may be temporarily safer than coupling the new implementation back into the frozen legacy path.
8. Reuse existing stable lower-level components only when doing so requires no v1 production edit and does not import legacy contract constraints into v2 accidentally.

“Untouched v1” applies to production code. Adding non-invasive tests or documentation around v1 is allowed and required for evidence.

## Choosing a recommendation

Recommend **A** when:

- the public contract should not change;
- tests can protect it adequately;
- internal restructuring can achieve the maintainability goal;
- maintaining two implementations would create unnecessary operational cost.

Recommend **B** when:

- the new design changes contract semantics or representation;
- unknown consumers make v1 modification unusually risky;
- v1 must remain frozen for regulatory, release, or support reasons;
- the repository already supports parallel versions cleanly;
- the user explicitly prioritizes isolation over shared implementation.

Base the recommendation on repository evidence, not a general preference for versioning.

## Record the decision

Before implementation, record:

```text
API target:
Known consumers:
Selected strategy: preserve v1 in place | side-by-side v2
Contract elements protected:
Reason for selection:
Migration/deprecation scope, if any:
```
