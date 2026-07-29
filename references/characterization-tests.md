# Characterization Tests for Legacy Code

Use characterization tests to record the behavior the system currently exposes, including behavior that is awkward or surprising. These tests are a safety harness for refactoring, not a specification of an ideal redesign.

## Required sequence

1. Trace the real behavior and identify the most stable observable seam.
2. Run existing tests and record the baseline.
3. Add characterization tests without changing production code.
4. Run the new tests against the unchanged implementation until they pass.
5. Retain the tests throughout and after the refactor.

A test that requires a production behavior change before it can pass is not a valid pre-refactor characterization test.

## What to cover

Select cases according to actual risk rather than chasing a coverage percentage.

| Risk area | Characterize when relevant |
|---|---|
| Main behavior | Representative successful inputs and outputs |
| Boundaries | Empty, null, minimum, maximum, missing, malformed, duplicate, and out-of-order input |
| Errors | Exception type, status code, error body, message category, retries, and fallback behavior |
| State | Database writes, transactions, caches, counters, emitted events, files, and idempotency |
| Ordering | Sorting, stable ordering, call order, event order, and first/last-item behavior |
| Serialization | Field names, defaults, omitted versus null fields, number/date formats, and enum values |
| Environment | Time zone, locale, feature flags, configuration, and environment variables |
| Nondeterminism | Time, random values, generated IDs, network responses, and scheduling |
| Compatibility | Route, method, headers, parameters, signatures, return types, and public side effects |
| Concurrency | Locking, duplicate work, race-sensitive state, and at-least-once delivery when material |

## Test at observable seams

Prefer, in order:

1. An existing public endpoint, command, event, or library interface.
2. A service or domain boundary already used by production callers.
3. A stable module-level entry point.
4. A process-level or black-box test when internals are too entangled.

Avoid tests that call private methods, duplicate branch logic, or assert internal call sequences unless that sequence is itself an externally required effect.

## Naming and retention

Match repository conventions. When supported, make the purpose obvious with one of these forms:

- `tests/legacy/...`
- `tests/characterization/...`
- `*_legacy_characterization_test.*`
- a `legacy` or `characterization` test tag

Do not delete these tests simply because cleaner unit tests are added later. Retain them until the protected legacy contract is intentionally retired.

## Legacy quirks and apparent bugs

When the current implementation produces a surprising result:

1. Confirm it is reproducible.
2. Capture it in a narrowly named test, such as `preserves_legacy_rounding_for_negative_amounts`.
3. Mark it as intentionally preserved legacy behavior in the test name or comment.
4. Do not fix it during the refactor.
5. Treat changing it as a separate behavior-change request with its own expected outcome and tests.

This prevents an apparently helpful cleanup from becoming an undocumented breaking change.

## Golden masters and snapshots

Use a golden master only when many observable outputs make focused assertions impractical.

Rules:

- Capture only externally observable output.
- Normalize timestamps, generated IDs, paths, ordering, and other irrelevant nondeterminism.
- Keep fixtures small enough to review.
- Name why the fixture exists and what scope it protects.
- Review snapshot changes; never update them blindly to make a test pass.
- Prefer explicit assertions for contract-critical fields and errors.

## Existing failures

A legacy repository may already have failing tests.

- Record the exact failing commands and cases before editing production code.
- Require the new characterization tests for the target to pass.
- Compare final failures to the baseline and investigate every difference.
- Do not disable unrelated failures or claim the full suite passed.
- Escalate when a pre-existing failure prevents trustworthy isolation of the target behavior.

## Sensitivity checks for high-risk refactors

When practical, prove that the characterization suite can detect a meaningful regression:

1. Temporarily make a small local mutation that should violate the protected behavior.
2. Confirm at least one relevant test fails for the intended reason.
3. Revert the mutation completely.
4. Rerun the suite and confirm it is green.

Use an existing mutation-testing tool when the repository already has one. Do not introduce a large dependency solely for this check.

## When the code appears untestable

Do not edit production code first merely to create a convenient unit-test seam.

Try, in order:

1. Test through an existing higher-level API, CLI, job, or process boundary.
2. Capture database, event, filesystem, or protocol effects from outside the module.
3. Use existing test-only hooks or harnesses.
4. Isolate a narrowly scoped test fixture around current entry points.

If no behavior can be observed without a production change, explain the obstruction and separate the minimum seam-creating edit from the later refactor. Do not represent that edit as a behavior-proven refactor.

## Ready-to-refactor checklist

Proceed only when all applicable items are true:

- [ ] Existing baseline results are recorded.
- [ ] New characterization tests pass on unchanged production code.
- [ ] Main, boundary, error, and side-effect risks are covered.
- [ ] Nondeterminism is controlled without hiding behavior.
- [ ] Legacy quirks are named rather than silently corrected.
- [ ] Production code has not changed.
- [ ] The tests will remain after the refactor.
