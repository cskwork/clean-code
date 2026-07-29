# Refactoring Heuristics

The objective is not code that looks abstract or theoretically extensible. The objective is code whose behavior is protected, whose intent is obvious, and whose likely next change requires less reasoning and fewer coordinated edits.

Treat every heuristic as context-dependent. Repository conventions and demonstrated behavior take precedence.

## Start with names

Naming usually produces the highest readability return for the lowest structural risk.

Use names that reveal:

- the domain concept;
- the unit or representation;
- the lifecycle state;
- whether a value is raw, normalized, validated, persisted, cached, or derived;
- whether a collection is ordered or keyed;
- the effect a command performs;
- the question a boolean answers.

Prefer:

- nouns for values and entities;
- verbs for actions;
- plural nouns for collections;
- `is`, `has`, `can`, `should`, or an equally clear predicate form for booleans;
- the same term for the same concept throughout a bounded context.

Be suspicious of context-free names such as `data`, `info`, `item`, `obj`, `temp`, `result`, `process`, `handle`, `manager`, `helper`, `util`, or `common`. Keep one only when the surrounding scope gives it a single precise meaning.

Do not rename merely for personal taste. A better name should reduce ambiguity for the next reader.

## Optimize locality, not method count

A reader should be able to understand a cohesive operation without unnecessary navigation.

### Extract a method when

- a block has a stable and informative domain name;
- the caller becomes a readable outline of the operation;
- the block isolates a complex branch, calculation, or side effect;
- the same behavior is genuinely duplicated;
- the extraction creates a useful test or substitution seam already required by the design.

### Keep logic inline when

- it is short, sequential, and cohesive;
- a new method name would merely restate the code;
- it is used once and extraction would force the reader to jump elsewhere;
- extraction requires passing most of the caller's local state;
- the result would be a thin delegating wrapper with no policy or invariant.

There is no universal maximum method length. Judge whether a method has one coherent purpose and whether its control flow can be understood without holding too much state in mind.

## Add a class, module, or file only when earned

A new boundary is justified when it provides at least one concrete benefit:

- independent ownership or change cadence;
- a cohesive domain concept with meaningful behavior;
- a small interface hiding substantial complexity;
- real reuse by multiple consumers;
- a necessary boundary around an external side effect;
- two or more actual implementations or policies that must vary independently.

Avoid:

- one-method classes that only rename a call;
- `Manager`, `Service`, `Helper`, or `Util` containers without a focused responsibility;
- interfaces with a single implementation added only for imagined future variation;
- chains of files that each contribute one trivial step;
- splitting code by technical layer when the feature must always change together.

Inline middlemen and shallow wrappers when removal makes behavior easier to follow and does not erase a meaningful boundary.

## Use the simplest refactoring ladder

Before adding structure, ask whether the problem can be solved by:

1. deleting unnecessary code;
2. reusing an existing repository abstraction;
3. using the language, platform, or standard library;
4. using an already-installed dependency;
5. writing a small, explicit local implementation;
6. only then introducing a new abstraction or pattern.

Be diligent in understanding the problem and conservative in adding machinery.

## Simplify control flow

Prefer transformations that reduce simultaneous mental state:

- replace deeply nested branches with clear guard clauses when exit conditions are independent;
- name complex predicates;
- calculate a value once rather than mutating it through distant branches;
- separate validation from execution when the phases are genuinely distinct;
- replace flag arguments with explicit operations when callers use meaningfully different behaviors;
- remove impossible, duplicate, or obsolete branches only after tests prove they are not required;
- keep error handling near the operation whose failure it interprets.

Do not flatten control flow in a way that changes ordering, transaction scope, cleanup, retry behavior, or exception mapping.

## Improve ownership and cohesion

Move behavior toward the data or concept whose invariant it enforces when this reduces knowledge spread.

Signals of misplaced behavior include:

- one module repeatedly reaching into another object's internals;
- the same field group moving through many parameter lists;
- changes to one concept requiring edits across unrelated layers;
- repeated switches on the same type or state;
- callers assembling an operation that the callee should own.

Do not move behavior merely to satisfy a rule such as “data and methods must always live together.” Preserve boundaries around persistence, network, security, transactions, and other operational concerns when they are meaningful.

## Treat smells as diagnostic prompts

Investigate, but do not automatically transform, these signals:

- mysterious names;
- duplicated code;
- long or deeply nested methods;
- feature envy;
- data clumps;
- primitive obsession;
- repeated conditionals or switches;
- divergent change;
- shotgun surgery;
- message chains;
- middlemen;
- speculative generality;
- inheritance that does not model a true substitutable relationship.

For each smell, identify the actual maintenance cost before changing structure.

## Apply design patterns only to a demonstrated force

Before applying a pattern, state:

1. the concrete recurring problem;
2. the variation that exists now;
3. the coupling or branching being reduced;
4. the interface readers will have to learn;
5. why a smaller local refactor is insufficient.

A pattern is useful when it gives a stable name and boundary to real variation. It is harmful when it replaces simple code with indirection for a hypothetical future.

Prefer the least powerful pattern that solves the current problem. Do not force code to match a pattern catalog.

## Preserve contracts beyond return values

Observable behavior may include:

- call ordering;
- transaction boundaries;
- retries and idempotency;
- logging or audit events;
- database write shape;
- emitted messages;
- cache invalidation;
- exception type and mapping;
- status codes and headers;
- serialization defaults and field omission;
- timing or memory characteristics when they are part of an operational contract.

A refactor that changes any of these is a behavior change unless explicitly approved.

## Use comments for reasons and constraints

Prefer code and names that explain what happens. Use comments for information the code cannot express clearly:

- why a non-obvious constraint exists;
- which external contract requires an odd behavior;
- why a tempting simplification is unsafe;
- a critical invariant, algorithmic trade-off, or compatibility rule.

Delete comments that merely narrate obvious syntax or no longer match the code.

## Run the change simulation

Before and after the refactor, name one realistic next change supported by evidence from the request, nearby history, tests, or current variations.

Ask:

- Which files and branches would the change touch before?
- Which would it touch after?
- Are the required concepts easier to find?
- Is the behavior still visible without excessive navigation?
- Did the refactor trade one form of coupling for another?

Skip or revise a structural change when it does not improve this simulation.

## Keep separate hats

During a refactoring batch, change structure while preserving behavior. During a feature or bug-fix batch, change behavior and update the specification tests. Do not wear both hats in the same unreviewable diff.
