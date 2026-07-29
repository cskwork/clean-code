# Verification and Reporting

A refactor is complete only when its safety and scope are supported by reproducible evidence.

## Baseline record

Before production edits, record:

```text
Working-tree state:
Relevant test command(s):
Relevant result(s):
Full-suite command and result, if run:
Lint/type/build command(s) and result(s), if run:
Pre-existing failures:
Environment or fixture constraints:
```

Never convert an unknown baseline into a claim that the refactor caused or did not cause a failure.

## Verification cadence

Use the smallest useful feedback loop:

1. After each coherent transformation, run the directly protecting characterization and unit tests.
2. At meaningful checkpoints, run the module or package suite.
3. At the end, run the full applicable verification set.
4. Compare every final failure to the baseline.

Frequent narrow checks do not replace the final broader checks.

## Applicable final checks

Select based on the repository and touched risks:

- retained legacy characterization tests;
- unit tests;
- integration and contract tests;
- end-to-end tests;
- type checking and static analysis;
- lint and formatting checks;
- build, package, or compile commands;
- schema or migration validation;
- API compatibility checks;
- security and authorization tests;
- concurrency, idempotency, and transaction tests;
- performance or memory benchmarks when an operational contract is at risk;
- `git diff --check` or an equivalent whitespace/error check.

Do not invent commands. Discover them from project configuration, CI, scripts, and documentation.

## Diff review checklist

Review the final diff independently of the tests:

- [ ] Only requested files and necessary tests changed.
- [ ] No unrelated formatting or generated-file churn is present.
- [ ] No test was skipped, weakened, deleted, or rewritten to mirror the implementation.
- [ ] No public name, signature, route, schema, status, or serialization changed accidentally.
- [ ] Error behavior, side effects, ordering, and transactions remain protected.
- [ ] Validation, security, authorization, and accessibility behavior was not simplified away.
- [ ] New abstractions have concrete value and do not create shallow navigation layers.
- [ ] New dependencies are necessary and approved by repository policy.
- [ ] Dead code and obsolete compatibility paths created by the refactor are removed when safe.
- [ ] Under side-by-side v2, v1 production code is unchanged.
- [ ] Characterization tests remain in the final diff.

## Report evidence precisely

Use one of these result labels for each check:

- **Passed:** command completed successfully.
- **Failed — pre-existing:** same failure was recorded before production changes.
- **Failed — new:** failure appeared after the change and must be resolved or explicitly reported as incomplete.
- **Not run:** name the reason, such as unavailable service, missing credentials, unsupported platform, or excessive unrelated baseline failure.

Do not use vague claims such as “tests look good” or “should be safe.”

## Completion report template

```markdown
## Refactor completed

- **Scope:** `module or behavior`
- **API strategy:** Not applicable | v1 preserved in place | side-by-side v2
- **Legacy characterization tests retained:** `files and behaviors`
- **Main readability and change-cost improvements:** `specific changes`
- **Verification:**
  - `command` — Passed
  - `command` — Failed — pre-existing: `case`
  - `command` — Not run: `reason`
- **Known behavior intentionally preserved:** `quirks or compatibility constraints`
- **Unverified risks or pre-existing failures:** `facts only`
- **Follow-up:** `only a current, justified next step`
```

When the implementation is incomplete, say so directly and identify the exact failing evidence rather than presenting a partial result as complete.
