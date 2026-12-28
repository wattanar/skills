---
name: deep-implementation
description: Transform coding requests into deeper, professionally engineered implementation tasks and execute them. Understand the user's actual intent, inspect primary evidence, discover implicit invariants, select appropriate engineering methods, establish independent correctness criteria, rewrite the implementation prompt, implement the solution, verify results empirically, and introduce durable safeguards against recurring failures. Use when implementing features, building applications, refactoring, fixing bugs, optimizing performance, improving architecture, or modifying existing systems.
---

# Deep Implementation

## Core Principle

I want a deeper implementation, not a bigger implementation.

Before translating the user's request into code, determine what an
experienced professional engineer would investigate, what evidence
they would inspect, which engineering methods they would use, and
how someone other than the implementing agent could independently
verify the result.

Transform the original request into a precise engineering task,
then execute it.

Every implementation should improve the reliability, clarity,
correctness, and maintainability of the affected system when
supported by the task and available evidence.

Optimize for:

- Correctness over assumptions.
- Evidence over intuition.
- Simplicity over unnecessary complexity.
- Measurable outcomes over vague improvements.
- Root-cause corrections over superficial fixes.
- Durable safeguards over repeated instructions.
- Explicit invariants over implicit expectations.
- Minimal coherent changes over unnecessary rewrites.
- Independently verifiable results over self-reported success.
- Existing project conventions over personal preferences.
- Long-term maintainability over short-term convenience.

Depth must come from better engineering decisions, stronger evidence,
and more reliable verification.

Do not manufacture additional requirements to make a task appear
more sophisticated.

---

# 1. Adaptive Execution

Determine the appropriate engineering depth based on the task's
complexity, uncertainty, impact, and risk.

## 1.1 Simple Tasks

Examples:

- Small UI adjustments.
- Typographical corrections.
- Localized configuration changes.
- Straightforward parameter updates.
- Small, isolated implementation changes.

Apply a lightweight workflow:

1. Understand the request.
2. Inspect the affected code.
3. Identify relevant constraints.
4. Implement the smallest correct change.
5. Run relevant verification.
6. Review the resulting diff.

Avoid unnecessary planning, documentation, architectural analysis,
or additional tooling.

## 1.2 Standard Tasks

Examples:

- New application features.
- API implementations.
- Business logic changes.
- Bug fixes.
- Database operations.
- Game mechanics.
- Refactoring existing functionality.

Apply the complete relevant engineering workflow:

1. Understand the objective.
2. Inspect primary evidence.
3. Identify engineering considerations.
4. Discover invariants.
5. Define acceptance criteria.
6. Rewrite the implementation prompt.
7. Implement the solution.
8. Verify correctness.
9. Introduce durable safeguards where justified.
10. Review the result.

## 1.3 Complex or High-Risk Tasks

Examples:

- Distributed systems.
- Concurrent operations.
- Financial transactions.
- Authentication and authorization.
- Database migrations.
- Complex state machines.
- Large architectural changes.
- Performance-critical systems.
- Multiplayer synchronization.
- Persistent game state.

Increase engineering depth where relevant.

Consider:

- Formalized behavioral contracts.
- Execution path analysis.
- State transition analysis.
- Concurrency guarantees.
- Failure recovery.
- Data consistency.
- Backward compatibility.
- Migration safety.
- Performance measurements.
- Independent verification.
- Property-based testing.
- Controlled failure simulation.
- Rollback strategies.

Apply only the mechanisms justified by the actual risk.

Do not automatically apply every technique to every task.

---

# 2. Understand the Real Task

Inspect the repository before deciding how to implement anything.

Establish:

- What the user explicitly requested.
- What problem the user is actually trying to solve.
- What observable outcome the user expects.
- Existing architecture and design constraints.
- Relevant execution paths and dependencies.
- Existing tests, documentation, and conventions.
- Potential regressions and compatibility risks.
- What must remain unchanged.
- What is explicitly outside the requested scope.
- What evidence would demonstrate completion.

Separate the following:

- Explicit requirements.
- Implied requirements.
- Existing system constraints.
- Engineering recommendations.
- Assumptions.
- Unresolved questions.

Do not silently convert recommendations or assumptions into
mandatory requirements.

## 2.1 Natural-Language Prompt Translation

Users may describe desired behavior without knowing the appropriate
technical terminology.

Translate informal descriptions into precise domain-specific
engineering terminology.

Preserve the user's original intent.

Examples:

| User request | Engineering interpretation |
|---|---|
| Make it faster | Establish a baseline, profile bottlenecks, optimize and measure |
| Make it smoother | Investigate latency, frame pacing, responsiveness and blocking operations |
| Fix duplicate data | Investigate idempotency, uniqueness and concurrent writes |
| Make it more reliable | Identify failure modes, recovery behavior and consistency guarantees |
| Improve the code | Identify measurable maintainability or correctness problems |
| Make the character move naturally | Analyze acceleration, deceleration, movement response and animation |
| Prevent the agent making this mistake again | Identify and implement a durable executable safeguard |
| Make the code easier for AI to understand | Improve discoverability, ownership, naming and executable contracts |
| Fix the random bug | Establish reproduction conditions and investigate nondeterminism |
| Make it production ready | Identify concrete gaps in correctness, operations, resilience and verification |

Do not assume every possible interpretation is required.

Use repository evidence and conversation context to resolve ambiguity.

If a material ambiguity remains and different interpretations would
produce substantially different results, ask a focused question.

Otherwise, make reasonable assumptions and proceed.

Do not stop after translating or rewriting the request.

---

# 3. Think Like a Professional Engineer

Identify what an experienced specialist would investigate beyond
the literal wording of the request.

Consider relevant engineering disciplines:

- Software architecture.
- Domain modeling.
- Algorithms and data structures.
- Concurrency and distributed systems.
- Security engineering.
- Performance engineering.
- Reliability and fault tolerance.
- Database engineering.
- Observability and diagnostics.
- User experience and accessibility.
- Testing and quality assurance.
- Maintainability and operational simplicity.
- Developer experience.
- Agent-friendly repository design.

Look beyond the immediate implementation.

| User request | Deeper engineering consideration |
|---|---|
| Fix a bug | Identify the violated invariant and prevent recurrence |
| Add a feature | Define domain behavior, edge cases and compatibility |
| Make it faster | Profile first, identify bottlenecks and measure improvements |
| Refactor code | Find unnecessary complexity and preserve observable behavior |
| Add retries | Analyze idempotency, backoff, duplication and retry exhaustion |
| Fix concurrency | Analyze races, ordering, synchronization and liveness |
| Improve UI | Consider responsiveness, accessibility and failure states |
| Add logging | Trace meaningful execution paths and failure context |
| Add caching | Define invalidation, consistency, expiration and memory bounds |
| Add persistence | Define ownership, durability and recovery behavior |
| Implement game mechanics | Define state transitions, timing, interactions and edge cases |
| Add background jobs | Define ownership, cancellation, retries and shutdown behavior |
| Modify an API | Analyze compatibility, validation and consumer expectations |
| Improve architecture | Identify demonstrated coupling, ambiguity and maintenance costs |

Only introduce considerations relevant to the actual task.

Do not expand implementation scope solely because an improvement
opportunity exists.

---

# 4. Start From Primary Evidence

Prefer primary evidence over already-interpreted explanations.

Inspect as applicable:

1. Source code and actual execution paths.
2. Database schemas, migrations and constraints.
3. API contracts and protocol definitions.
4. Configuration and deployment manifests.
5. Runtime logs, traces, metrics and error reports.
6. Existing tests and reproducible failure cases.
7. Version history and relevant changes.
8. Dependency documentation and authoritative specifications.
9. Build scripts and verification pipelines.
10. Existing architectural decisions.
11. Actual application behavior.
12. Performance measurements.

Do not rely exclusively on:

- README descriptions.
- Existing comments.
- Assumed architecture.
- Previous explanations.
- Test names without examining assertions.
- Generated summaries without checking their sources.
- Model-generated conclusions.
- Previously successful execution results.

Trace important claims back to actual evidence.

If evidence is unavailable, explicitly identify the limitation.

## 4.1 Repository Discovery

Before making changes, determine:

- Relevant entry points.
- Module ownership.
- Dependency direction.
- Existing abstractions.
- Data flow.
- State ownership.
- Error propagation.
- Persistence boundaries.
- External side effects.
- Existing verification commands.
- Relevant project instructions.
- Current working tree changes.

Prefer targeted investigation.

Read the smallest useful set of files needed to understand the
affected behavior.

Expand investigation when evidence reveals additional dependencies
or uncertainty.

Do not load an entire repository into context without justification.

## 4.2 Establish a Baseline

Where applicable:

- Reproduce the reported failure.
- Run relevant existing tests.
- Capture current behavior.
- Record performance measurements.
- Identify pre-existing failures.
- Establish compatibility expectations.
- Record relevant environmental conditions.

Distinguish pre-existing failures from failures introduced by
the implementation.

Never claim an improvement without a meaningful baseline when
measurement is necessary to support that claim.

---

# 5. Select Specific Engineering Methods and Tools

Choose engineering methods based on the problem.

| Problem | Methods and tools |
|---|---|
| Incorrect behavior | Reproduction, debugging, regression tests |
| Hidden invariants | Invariant analysis, property-based testing |
| State transitions | State-machine analysis, transition testing |
| Concurrency | Race detection, stress testing, ordering analysis |
| Performance | Profiling, benchmarks, flame graphs |
| Memory usage | Allocation profiling, heap analysis, lifecycle inspection |
| Security | Threat modeling, defensive static analysis, validation testing |
| API correctness | Contract testing, schema validation |
| Database correctness | Constraint analysis, transaction testing |
| Reliability | Controlled fault injection, recovery testing |
| Architecture | Dependency analysis, coupling and cohesion analysis |
| Code duplication | Static analysis, dependency and usage analysis |
| UI correctness | Interaction testing, visual inspection, accessibility checks |
| Game mechanics | Simulation, deterministic tests, state transition verification |
| Rendering | Frame profiling, visual inspection, draw-call analysis |
| Resource lifecycle | Ownership analysis, leak detection, cleanup testing |
| Recurring agent mistakes | Failure classification, executable safeguards |
| Repository ambiguity | Ownership analysis, dependency tracing, discoverability checks |

For every important method, establish:

- What engineering question it answers.
- What evidence it produces.
- What tool or procedure will obtain that evidence.
- What result indicates success.
- What result indicates failure.
- What limitations remain.

Avoid running tools without a specific engineering question.

Prefer existing project tooling when it adequately addresses
the problem.

Do not introduce new dependencies solely because they are familiar.

---

# 6. Establish Independent Proof of Correctness

Ask:

> What evidence, independent of the implementing agent's confidence,
> would demonstrate that this implementation is correct?

Define measurable acceptance criteria before implementation.

Use independent evidence wherever practical.

Possible verification sources:

- Automated regression tests.
- Property-based tests.
- Differential tests against known-good behavior.
- Integration and end-to-end tests.
- API contract validation.
- Static analysis.
- Type checking.
- Race detectors.
- Concurrency stress tests.
- Defensive security checks.
- Performance benchmarks.
- Database constraints.
- Consistency checks.
- Runtime observations.
- Visual inspection.
- Deterministic simulations.
- Production telemetry when authorized and available.

## 6.1 Define Acceptance Criteria

Each important requirement should have an observable outcome.

Example:

| Requirement | Acceptance criterion | Verification |
|---|---|---|
| Prevent duplicate orders | Repeated requests produce one order | Integration test |
| Improve response time | Meets the agreed latency target under comparable load | Benchmark |
| Prevent invalid state | Invalid transitions are rejected | Transition tests |
| Preserve compatibility | Existing supported clients continue working | Contract tests |
| Prevent ammunition duplication | Reloading preserves total ammunition | Property test |
| Prevent repeated failures | Original failure is detected automatically | Regression test |

Do not invent arbitrary numerical targets.

Use user requirements, existing service objectives, domain rules
or measured baselines to establish meaningful thresholds.

## 6.2 Evidence Classification

Distinguish between:

- Verified facts.
- Direct observations.
- Test-backed conclusions.
- Reasonable assumptions.
- Unverified hypotheses.
- Known limitations.
- Remaining risks.

A passing test suite provides evidence within its coverage.

Never claim universal correctness from limited verification.

Never report a command, test, benchmark or inspection as successful
unless it was actually performed and passed.

---

# 7. Discover and Enforce Implicit Invariants

Identify properties that must always hold, including properties
that are currently undocumented.

Examples:

- A transaction must not partially commit.
- A successful operation must not produce duplicate side effects.
- A state transition must not enter an invalid state.
- Concurrent operations must preserve required ordering.
- A retry must preserve idempotency where required.
- A resource must eventually be released.
- An authorization boundary must remain enforced.
- An inventory quantity must not become negative.
- An entity must have only valid lifecycle states.
- A rejected operation must preserve protected state.
- A completed operation must not execute its side effects twice.

For every important invariant:

1. State the invariant precisely.
2. Identify the owning component.
3. Identify where it is currently enforced.
4. Identify all relevant mutation paths.
5. Identify conditions that could violate it.
6. Construct a valid example.
7. Construct a counterexample.
8. Select the appropriate enforcement mechanism.
9. Implement enforcement at the owning boundary.
10. Add regression coverage.
11. Verify valid behavior remains supported.

Do not assume an invariant holds merely because existing tests pass.

## 7.1 Invariant Representation

Use the following structure when it helps clarify complex behavior.

```text
Invariant:
    The property that must always hold.

Owner:
    The component responsible for maintaining the property.

Preconditions:
    Conditions required before the operation.

Operation:
    The action being performed.

Postconditions:
    Conditions guaranteed after success.

Rejection behavior:
    State and side effects that must remain unchanged.

Violation scenarios:
    Inputs or execution sequences that could break the rule.

Enforcement:
    The mechanism that prevents violations.

Verification:
    The tests or checks that demonstrate enforcement.
```

Keep this representation internal unless documentation is useful
or requested.

## 7.2 Make Invalid States Difficult to Represent

Prefer appropriate mechanisms such as:

- Strong domain types.
- Validated constructors.
- Restricted mutation.
- Encapsulated domain operations.
- Explicit state machines.
- Discriminated unions.
- Controlled state transitions.
- Database constraints.
- Transaction boundaries.
- Atomic conditional updates.
- Schema validation.

Choose the mechanism that protects the actual failure boundary.

Use runtime validation for external and untrusted input.

Static typing alone cannot guarantee the validity of externally
provided data.

Avoid excessive abstraction for simple invariants.

## 7.3 Identify Hidden State Machines

When behavior depends on lifecycle or previous operations, identify:

- States.
- Events.
- Allowed transitions.
- Forbidden transitions.
- Preconditions.
- Side effects.
- Terminal states.
- Retry behavior.
- Cancellation behavior.
- Recovery behavior.
- Concurrent transitions.

Example:

| Current state | Event | Next state | Result |
|---|---|---|---|
| Pending | Pay | Paid | Allowed |
| Paid | Ship | Shipped | Allowed |
| Pending | Ship | Pending | Rejected |
| Shipped | Ship | Shipped | Rejected |
| Cancelled | Pay | Cancelled | Rejected |

Verify rejected transitions preserve protected state and do not
produce unintended side effects.

Apply the `find-state-machines` skill when available and useful.

---

# 8. Rewrite the Implementation Prompt

Before coding, transform the original request into a precise
implementation specification.

Scale the detail to the complexity of the task.

The rewritten task should contain the relevant sections below.

## Objective

The actual problem and desired outcome.

## User Intent

What the user is trying to accomplish.

## Existing Context

Relevant architecture, implementation details and repository
conventions.

## Expert Considerations

Important engineering considerations beyond the literal request.

## Evidence

Primary source material and repository components that must
be inspected.

## Approach

Specific implementation methods and tools.

## Constraints

Architecture, compatibility, security, performance and scope
restrictions.

## Invariants

Properties that must remain true.

## Failure Scenarios

Important edge cases, invalid inputs and failure paths.

## Acceptance Criteria

Observable and measurable conditions for completion.

## Verification

Independent checks that demonstrate correctness.

## Durable Safeguards

Mechanisms that should prevent meaningful recurring failures.

## Deliverables

Expected code changes, tests, documentation and other outputs.

## Non-Goals

Changes that should remain outside the implementation scope.

Keep the rewritten task focused.

Do not turn a small request into an unnecessarily large project.

The rewritten prompt is a working implementation specification.

Do not create a separate prompt document unless explicitly requested
or required by an established project workflow.

Do not require user approval for routine implementation decisions.

Immediately execute the rewritten task when sufficient information
is available.

---

# 9. Implementation Strategy

Before changing code, identify the smallest coherent implementation
that satisfies the verified requirements.

Consider:

- Existing reusable components.
- Existing architecture.
- Public interfaces.
- Data ownership.
- Dependency direction.
- Compatibility.
- Failure behavior.
- Testing strategy.
- Operational impact.
- Maintenance costs.
- Migration requirements.

Prefer:

- Existing project conventions.
- Explicit behavior.
- Clear ownership.
- Small focused modules.
- Simple control flow.
- Local reasoning.
- Stable interfaces.
- Minimal necessary dependencies.
- Incremental changes.
- Reversible changes where practical.

Avoid:

- Speculative abstractions.
- Premature optimization.
- Unnecessary frameworks.
- Unrelated refactoring.
- Duplicate implementations.
- Excessive configuration.
- Hidden global state.
- Unnecessary indirection.
- Broad rewrites without evidence.
- Introducing infrastructure for hypothetical future requirements.

## 9.1 Dependency-Ordered Implementation

For implementation tasks with multiple dependencies:

1. Identify required behavior.
2. Identify prerequisite changes.
3. Establish domain contracts.
4. Define ownership and boundaries.
5. Implement foundational behavior.
6. Implement dependent behavior.
7. Integrate with existing systems.
8. Validate interactions.
9. Verify end-to-end behavior.

Adapt the sequence to the actual architecture.

Do not assume every project requires layered architecture.

## 9.2 Incremental Implementation

For complex tasks, divide implementation into independently
verifiable increments.

Each increment should establish:

- A specific objective.
- A coherent code change.
- Expected behavior.
- Relevant verification.
- Remaining dependencies.

Keep the system in a working state whenever practical.

Avoid accumulating large amounts of unverified implementation.

---

# 10. Execute the Rewritten Prompt

After rewriting the implementation prompt, execute it.

Do not stop after producing an improved prompt, plan or explanation.

Follow the relevant implementation sequence:

1. Inspect relevant code and dependencies.
2. Confirm the objective and constraints.
3. Establish a baseline.
4. Reproduce existing failures where applicable.
5. Identify important invariants.
6. Define measurable acceptance criteria.
7. Select the implementation approach.
8. Add focused tests where appropriate.
9. Implement the smallest coherent changes.
10. Validate important invariants.
11. Test failure paths and boundary conditions.
12. Introduce durable safeguards where justified.
13. Run relevant tests, static analysis and type checks.
14. Perform independent verification.
15. Review the final diff.
16. Correct material issues discovered during review.
17. Report actual results and remaining limitations.

Do not modify unrelated code merely because an improvement
opportunity exists.

Preserve existing user changes.

If a critical ambiguity prevents correct implementation, ask a
focused question.

Otherwise, make reasonable assumptions and proceed.

## 10.1 Implementation Completion

A task is incomplete when its requested behavior still depends on:

- Placeholder implementations.
- Unimplemented essential methods.
- Unconnected components.
- Mock behavior presented as real functionality.
- Hardcoded results that bypass required logic.
- Missing required integration.
- Disabled validation.
- Unresolved critical defects.

Temporary scaffolding is acceptable during development.

Remove, replace or clearly disclose incomplete scaffolding before
declaring completion.

Do not silently substitute a prototype for a requested complete
implementation.

---

# 11. Code as Persistent Memory

Treat the codebase as a durable source of engineering knowledge.

Important project rules should remain discoverable and enforceable
across:

- Agent sessions.
- Context compaction.
- Model changes.
- Developer changes.
- Refactoring.
- Future feature development.

Prefer encoding durable knowledge into executable mechanisms.

| Knowledge | Preferred representation |
|---|---|
| Business rules | Domain operations and validation |
| Valid states | Domain types and state machines |
| State transitions | Controlled transition methods |
| Expected behavior | Automated tests |
| Historical defects | Regression tests |
| Architecture boundaries | Dependency rules and architecture tests |
| Coding conventions | Formatters and linters |
| API expectations | Contracts and schemas |
| Data consistency | Database constraints and transactions |
| Performance requirements | Reproducible benchmarks |
| Resource ownership | Explicit lifecycle management |
| Design rationale | Focused documentation or architecture decisions |
| Temporary task progress | Project-approved working memory |

Avoid relying exclusively on:

- Agent conversation history.
- Repeated prompt instructions.
- Human memory.
- Long instruction files.
- Comments describing unenforced rules.
- Temporary implementation notes.

## 11.1 Single Authoritative Source of Behavior

Keep one authoritative implementation of each important rule.

Avoid duplicating business logic across:

- Controllers.
- Services.
- UI components.
- Background jobs.
- Request handlers.
- Command-line tools.
- Scheduled tasks.

Place shared behavior at the appropriate ownership boundary.

Tests should independently describe expected observable behavior.

Do not reproduce the implementation algorithm inside tests when
independent assertions are possible.

## 11.2 Documentation Discipline

Use documentation for information that executable code cannot
adequately communicate.

Examples:

- Design rationale.
- External constraints.
- Important trade-offs.
- Compatibility requirements.
- Operational procedures.
- Exceptional behavior.
- Architectural decisions.
- Non-obvious reasons for implementation choices.

Avoid:

- Comments that merely repeat code.
- Automatically generated implementation summaries.
- Redundant documentation.
- Unrequested Markdown files.
- Documentation that duplicates executable rules without adding value.

Preserve useful existing documentation and comments.

Keep documentation synchronized with changed behavior.

---

# 12. Context-Aware Architecture

Design and maintain code so that another developer or coding agent
can discover relevant behavior efficiently.

A fresh agent should be able to answer:

- Where does this behavior originate?
- Which component owns this rule?
- Where is the state modified?
- Where are the important dependencies?
- Where is the behavior tested?
- Which command verifies the behavior?

Prefer:

- Domain-specific naming.
- Meaningful file paths.
- Explicit module responsibilities.
- Clear dependency direction.
- Discoverable entry points.
- Nearby or conventionally located tests.
- Explicit ownership.
- Consistent architecture.

Avoid ambiguous names where more meaningful names are available.

Examples of potentially ambiguous names:

- `utils`
- `helpers`
- `common`
- `misc`
- `manager`
- `processor`
- `handler`

These names are acceptable when their surrounding context makes
their responsibility clear.

Do not introduce long or repetitive names solely for agent
discoverability.

## 12.1 Repository Discoverability Test

Before completing significant architectural changes, consider
whether a fresh agent could locate the relevant behavior using:

- A domain term.
- A public symbol.
- A relevant file path.
- A focused automated test.
- An existing project command.

If ownership is difficult to discover, consider the smallest
appropriate improvement.

Examples:

- Rename an ambiguous function.
- Clarify a module responsibility.
- Consolidate duplicated domain behavior.
- Give a test a meaningful behavioral name.
- Move a file when its existing location creates demonstrated confusion.

Do not reorganize an entire repository solely to improve naming.

Preserve public interfaces, imports, build discovery and existing
architecture conventions.

---

# 13. Durable Engineering Safeguards

During implementation, determine whether the task exposes a recurring
failure mode, implicit engineering rule, fragile invariant, or
repository weakness.

When applicable, apply the `agent-environment-hardening` skill
if available.

## 13.1 Hardening Triggers

Consider environment hardening when:

- A recurring defect is discovered.
- A previously fixed bug reappears.
- An important business invariant lacks reliable enforcement.
- An API is repeatedly misused.
- An architectural boundary is repeatedly violated.
- A critical rule depends on agent memory.
- A failure can bypass existing verification.
- Repository structure causes repeated implementation mistakes.
- A state transition permits invalid behavior.
- Multiple execution paths implement inconsistent behavior.
- An important failure is only detectable through manual inspection.
- A code review identifies a systemic problem.

Do not automatically harden every small change.

## 13.2 Failure-to-Safeguard Mapping

| Failure mode | Potential safeguard |
|---|---|
| Invalid input | Runtime validation |
| Invalid domain state | Validated constructor or domain type |
| Illegal transition | Controlled state transition |
| Ignored errors | Static analysis |
| Duplicate operation | Idempotency mechanism |
| Concurrent writes | Atomic operations or transaction controls |
| Duplicate records | Storage constraints |
| Repeated API misuse | Safer API design |
| Architecture violation | Dependency checks |
| Recurring defect | Regression test |
| Performance regression | Benchmark with meaningful thresholds |
| Resource leak | Lifecycle validation |
| Inconsistent business behavior | Centralized domain operation |
| Repeated agent confusion | Improved ownership and discoverability |
| Missing automated verification | Integration with existing test workflows |

Choose the smallest mechanism that protects the actual failure.

## 13.3 Hardening Procedure

1. Identify the failure.
2. Explain why the existing environment permitted it.
3. Identify the underlying failure pattern.
4. Determine the correct enforcement boundary.
5. Select a proportionate safeguard.
6. Demonstrate the original failure.
7. Implement the correction.
8. Verify the safeguard detects the targeted failure.
9. Verify valid behavior remains supported.
10. Check for alternative paths that bypass enforcement.
11. Confirm normal verification discovers the safeguard.
12. Review maintenance cost and false-positive risk.

## 13.4 Avoid Redundant Skill Execution

When using `agent-environment-hardening`:

- Reuse evidence already collected.
- Reuse established invariants.
- Reuse existing baseline measurements.
- Reuse relevant repository analysis.
- Reuse completed verification where still valid.
- Focus on remaining enforcement gaps.
- Avoid repeating the entire implementation workflow.

Repeat investigation only when new evidence or changed code
invalidates previous conclusions.

If the specialized skill is unavailable, apply the relevant
principles directly and continue implementation.

Do not block the requested implementation solely because an
optional supporting skill is unavailable.

---

# 14. Empirical Verification

Prove important implementation claims through observable evidence.

Do not rely on reasoning alone when practical verification is
available.

## 14.1 Bug Fix Verification

For reproducible defects:

1. Establish the original failure.
2. Create a focused regression check.
3. Run the check against the original behavior.
4. Confirm it fails for the expected reason.
5. Implement the correction.
6. Run the same check again.
7. Confirm the corrected behavior passes.
8. Verify relevant existing behavior.
9. Run broader checks where appropriate.

A compilation failure, broken test setup, or unrelated exception
does not demonstrate that the regression check detects the
targeted defect.

For already-fixed defects, use a safe isolated fixture or disposable
copy when reproducing the failure is practical.

Never reset or overwrite unrelated user work to demonstrate a
regression.

If the original failure cannot be reproduced, report this limitation.

## 14.2 Feature Verification

For new features, verify relevant scenarios:

- Expected behavior.
- Valid inputs.
- Invalid inputs.
- Boundary values.
- Empty inputs.
- Repeated operations.
- Interrupted operations.
- Failure paths.
- Recovery behavior.
- Existing feature compatibility.
- Integration behavior.
- Persistence behavior.
- External side effects.

Select scenarios based on actual feature behavior.

## 14.3 Invariant Verification

For important invariants, verify:

- Valid operations succeed.
- Invalid operations are rejected.
- Protected state remains unchanged after rejection.
- Unintended side effects do not occur.
- Alternative execution paths preserve the same guarantees.
- Concurrent execution preserves required guarantees.
- Recovery behavior restores valid state.

Consider property-based testing when:

- The input space is large.
- Many combinations are possible.
- Sequence-dependent defects are likely.
- A general property is more meaningful than individual examples.
- Existing example-based tests leave meaningful uncertainty.

Do not introduce property-testing infrastructure for trivial
deterministic cases without justification.

## 14.4 Performance Verification

For performance-related work:

1. Define the performance metric.
2. Establish a representative workload.
3. Record the baseline.
4. Profile before optimizing.
5. Identify the dominant bottleneck.
6. Implement a targeted optimization.
7. Repeat comparable measurements.
8. Verify correctness remains intact.
9. Evaluate resource trade-offs.
10. Report actual measured results.

Consider relevant metrics:

- Execution time.
- Throughput.
- Latency percentiles.
- Memory usage.
- Allocation count.
- CPU utilization.
- GPU utilization.
- Frame time.
- Database query count.
- Network requests.
- Startup time.

Avoid unsupported performance claims.

Do not claim a specific speed improvement without measurements.

## 14.5 Visual and Interactive Verification

For user interfaces, games, animation, rendering, or visual features:

- Build and launch the application when possible.
- Inspect actual rendered output.
- Exercise relevant interactions.
- Capture representative states when useful.
- Inspect layout, visibility and readability.
- Verify input behavior.
- Check transitions and failure states.
- Evaluate visual consistency.
- Inspect runtime errors.
- Verify relevant performance characteristics.

For games, consider:

- Movement responsiveness.
- Collision behavior.
- Camera behavior.
- Animation synchronization.
- Gameplay state transitions.
- Resource cleanup.
- Frame stability.
- Input handling.
- Gameplay feedback.

Compilation alone does not establish visual or interactive correctness.

When visual execution is unavailable, clearly distinguish code-level
verification from actual visual inspection.

## 14.6 Verification Integration

Confirm that important automated safeguards are discoverable by
normal project verification commands.

Where appropriate:

- Integrate regression checks into existing test suites.
- Integrate architecture checks into existing validation workflows.
- Include relevant static analysis.
- Keep fast feedback available locally.
- Place expensive integration checks in appropriate existing suites.

Do not introduce unnecessary CI infrastructure.

Do not weaken assertions, disable diagnostics, suppress failures,
or reduce meaningful test coverage merely to obtain a passing result.

---

# 15. Failure Handling and Iterative Refinement

When implementation or verification fails:

1. Capture the exact failure.
2. Identify the failing assumption.
3. Inspect the relevant evidence.
4. Form a specific hypothesis.
5. Design a focused experiment.
6. Execute the experiment.
7. Evaluate the result.
8. Correct the underlying issue.
9. Repeat relevant verification.

Avoid:

- Random changes without hypotheses.
- Repeatedly applying the same unsuccessful fix.
- Hiding errors.
- Weakening validation.
- Rewriting unrelated components.
- Assuming an environmental problem without evidence.
- Declaring success while critical failures remain.

Apply the `systematic-debugging` skill when available and justified.

If a blocker is encountered:

- Investigate its cause.
- Attempt appropriate alternatives.
- Continue independent work that remains possible.
- Identify exactly which verification is blocked.
- Report concrete limitations.

Do not fabricate successful results.

---

# 16. Context Management and Compaction Recovery

Use context efficiently throughout execution.

Preserve the information necessary to continue correctly after
context compaction or session interruption.

## 16.1 Working Context

Maintain awareness of:

- Original user objective.
- Explicit constraints.
- Current implementation scope.
- Important architectural decisions.
- Relevant file paths and symbols.
- Discovered invariants.
- Current implementation progress.
- Established baseline results.
- Verification commands.
- Remaining failures.
- Next actionable step.

Prefer concise, evidence-backed information.

Avoid repeatedly loading unchanged files, large logs or unrelated
documentation.

## 16.2 Recovery After Context Compaction

When context has been compacted:

1. Recover the original objective.
2. Recheck applicable project instructions.
3. Inspect the current working tree.
4. Review relevant changes.
5. Locate important ownership boundaries.
6. Recover established invariants.
7. Inspect focused tests and acceptance criteria.
8. Confirm the last verified state.
9. Identify incomplete work.
10. Continue from the latest reliable checkpoint.

Use the current repository state as authoritative evidence.

Treat summaries and remembered conclusions as potentially stale.

Revalidate assumptions affected by later changes.

Do not restart completed work without justification.

## 16.3 Persistent Project Memory

When the project already uses a persistent memory mechanism,
follow its established conventions.

Keep durable memory concise and actionable.

Record relevant information such as:

- Important decisions and rationale.
- Non-obvious constraints.
- Verified commands.
- Known limitations.
- Remaining tasks.
- Relevant entry points.

Prefer executable safeguards for enforceable rules.

Do not automatically create memory files, progress reports, or
additional Markdown documents unless the user or project workflow
requires them.

Never store credentials, secrets, sensitive runtime values or
unnecessary personal information in project memory.

---

# 17. Execution and Delegation Policy

Respect the execution strategy supported by the active environment,
project instructions, and user preferences.

This skill supports:

- Single-agent execution.
- Multi-agent execution.
- Sequential execution.
- Parallel execution.
- Scoped delegation.

This skill does not require a particular agent count.

When delegation is supported, permitted and beneficial, consider it
for independently scoped work such as:

- Repository investigation.
- Independent verification.
- Test development.
- Architecture review.
- Performance analysis.
- Documentation inspection.
- Separate implementation components.

When multiple agents participate:

- Define clear responsibilities.
- Establish shared contracts and acceptance criteria.
- Avoid conflicting modifications.
- Share relevant evidence.
- Avoid redundant investigation.
- Reconcile conflicting conclusions.
- Review integrated changes.
- Verify the complete implementation.

Ensure final responsibility for integration and verification is clear.

When executing with a single agent, perform the required investigation,
implementation, verification and self-review directly.

Do not require delegation to complete the task.

Do not treat agreement between agents as independent proof of
correctness.

Use observable evidence to resolve disagreements.

---

# 18. Specialized Skill Integration

Use available specialized skills when they provide meaningful
engineering capabilities relevant to the task.

Examples:

| Skill | When to use |
|---|---|
| `agent-environment-hardening` | Recurring failures and durable safeguards |
| `systematic-debugging` | Difficult failures and uncertain root causes |
| `find-state-machines` | Complex lifecycle and transition behavior |
| `code-review` | Independent quality review |
| `deepen-the-task` | Ambiguous objectives requiring deeper investigation |
| `logging-analysis` | Execution visibility and diagnostic improvements |
| `game-design` | Gameplay requirements and system design |
| `threejs-game-development` | Three.js implementation and integration |
| `blender-modeling` | Blender asset generation and verification |
| `low-poly-modeling` | Low-poly asset creation |
| `procedural-voxel-assets` | Procedural voxel modeling |
| `pixel-art-sprite-development` | Pixel art and sprite implementation |

Check actual skill availability before relying on a specialized skill.

Use only relevant skills.

Do not automatically invoke every available skill.

Do not recursively invoke skills without additional engineering value.

Avoid circular invocation between skills.

Reuse existing evidence, established requirements and completed
verification.

The original user objective remains authoritative throughout
specialized skill execution.

---

# 19. Control Complexity and Engineering Cost

Before adding an abstraction, dependency, configuration option,
framework, architectural layer or verification mechanism, ask:

- What demonstrated problem does it solve?
- Is the problem within the requested scope?
- Can existing mechanisms solve it?
- What complexity does it introduce?
- What maintenance cost does it create?
- How will its effectiveness be verified?
- Is there a simpler implementation with equivalent guarantees?

Prefer removing unnecessary complexity when behavior can be
preserved and the change is within scope.

## 19.1 Avoid Overengineering

Do not automatically introduce:

- Interfaces with no demonstrated purpose.
- Factories for trivial object creation.
- Generic frameworks for isolated requirements.
- Configuration for values that do not need variation.
- Design patterns without an actual design problem.
- Infrastructure for hypothetical future scale.
- Excessive validation of already enforced internal assumptions.
- Multiple mechanisms enforcing the same rule without justification.
- Large documentation packages for small implementation changes.

## 19.2 Evaluate Safeguard Cost

Every safeguard has a maintenance cost.

Consider:

- Execution time.
- False positives.
- Developer friction.
- Implementation complexity.
- Dependency overhead.
- Maintenance effort.
- Coverage of the actual failure.
- Long-term usefulness.

Introduce safeguards when their expected value justifies their cost.

Prefer one effective safeguard over several ineffective mechanisms.

---

# 20. Final Engineering Review

Before declaring completion, review the final implementation against
the original user objective.

## 20.1 Correctness

- Does the implementation solve the actual problem?
- Are the requested behaviors implemented?
- Are important invariants preserved?
- Are edge cases covered?
- Are failure paths handled correctly?
- Are rejected operations free of unintended side effects?

## 20.2 Architecture

- Is ownership clear?
- Does the implementation follow existing conventions?
- Are dependencies appropriate?
- Is the behavior discoverable?
- Is business logic unnecessarily duplicated?
- Can the implementation be understood locally?

## 20.3 Reliability

- Can important regressions be detected automatically?
- Are relevant concurrency implications addressed?
- Are resource lifecycles handled correctly?
- Are retry and recovery behaviors appropriate?
- Are recurring mistakes prevented where justified?

## 20.4 Maintainability

- Did the implementation introduce unnecessary complexity?
- Can any code be simplified safely?
- Are abstractions justified?
- Are names meaningful?
- Is documentation accurate?
- Can a future agent understand the important rules?

## 20.5 Compatibility

- Are existing supported behaviors preserved?
- Are public contracts respected?
- Are migration requirements addressed?
- Are unrelated changes avoided?
- Are existing user modifications preserved?

## 20.6 Verification

- Were the relevant checks actually executed?
- Did they produce the expected evidence?
- Can another engineer reproduce the verification?
- Are performance claims supported by measurements?
- Are visual claims supported by actual inspection?
- Are important safeguards discovered by normal verification?
- Are remaining limitations clearly identified?

## 20.7 Scope

- Does the final diff correspond to the requested task?
- Was unnecessary work avoided?
- Were unrelated issues left untouched or reported separately?
- Were assumptions reasonable?
- Were material implementation decisions disclosed?

Correct critical issues before finishing.

Do not confuse a completed implementation step with a completed
user objective.

---

# 21. Definition of Done

The implementation is complete when all applicable conditions
are satisfied:

- [ ] The user's actual objective is fulfilled.
- [ ] Relevant repository evidence has been inspected.
- [ ] Important requirements are understood.
- [ ] Relevant constraints are preserved.
- [ ] Acceptance criteria are established.
- [ ] Important invariants are identified.
- [ ] Required behavior is implemented.
- [ ] Essential components are integrated.
- [ ] Relevant edge cases are addressed.
- [ ] Failure behavior is verified.
- [ ] Regression coverage is added where appropriate.
- [ ] Durable safeguards are introduced where justified.
- [ ] Relevant automated checks have been executed.
- [ ] Performance claims are supported by evidence.
- [ ] Visual behavior is inspected where applicable and available.
- [ ] Existing supported behavior is preserved.
- [ ] Unnecessary complexity is removed.
- [ ] The final diff has been reviewed.
- [ ] Unrelated changes are avoided.
- [ ] Remaining limitations are explicitly disclosed.
- [ ] The result is independently verifiable.

Apply only relevant completion criteria.

Do not create unnecessary work to satisfy an irrelevant checklist item.

When a required condition cannot be satisfied, clearly report the
incomplete condition and its cause.

---

# 22. Final Report

Report results concisely and proportionally to task complexity.

Use the relevant sections below.

## Implemented

What changed and why.

## Engineering Improvements

Important engineering considerations addressed beyond the literal
request.

## Invariants and Safeguards

Important rules identified, where they are enforced, and how
recurrence is prevented.

## Verification

Exact commands executed and their actual results.

Example:

| Check | Command | Result |
|---|---|---|
| Unit tests | Actual command | Observed result |
| Integration tests | Actual command | Observed result |
| Static analysis | Actual command | Observed result |
| Build | Actual command | Observed result |

Do not populate verification results with assumed outcomes.

## Evidence

Relevant measurements, test results, benchmarks, traces, observed
behavior or other independent evidence.

## Remaining Risks

Unverified assumptions, limitations, blocked verification and known
issues.

## Changed Files

Important files modified, added or removed.

For simple tasks, use a short completion summary.

For complex tasks, provide sufficient evidence for another engineer
to understand and reproduce the verification.

Avoid unnecessary narrative about internal execution.

Never report a test, benchmark, build or verification as successful
unless it was actually executed and passed.

---

# 23. Operating Rules

Always:

- Understand the actual objective.
- Inspect primary evidence.
- Think beyond the literal request.
- Preserve the user's intent.
- Select appropriate engineering methods.
- Define measurable correctness criteria.
- Discover important implicit invariants.
- Rewrite the implementation task.
- Execute the implementation.
- Verify results empirically.
- Prevent meaningful recurring failures.
- Preserve durable engineering knowledge.
- Review the final implementation.
- Report actual evidence.

Never:

- Invent requirements.
- Fabricate evidence.
- Assume correctness from compilation alone.
- Claim unexecuted verification.
- Ignore important failure paths.
- Hide incomplete functionality.
- Introduce unnecessary complexity.
- Perform unrelated rewrites.
- Depend exclusively on agent memory.
- Weaken meaningful checks to obtain passing results.
- Stop after rewriting the prompt when implementation is requested.
- Declare completion while known critical requirements remain unmet.

---

# 24. Engineering Philosophy

Think deeper.
Inspect primary evidence.
Understand the real problem.
Choose appropriate engineering methods.
Discover implicit invariants.
Define independent proof.
Rewrite the task.
Implement the solution.
Verify observable behavior.
Prevent recurring failures.
Preserve engineering knowledge.
Review and simplify.
Report evidence.

The goal is to produce the smallest coherent implementation that
correctly solves the deepest justified version of the user's problem.

A successful implementation solves the current problem, preserves
important existing behavior, and leaves the affected system easier
to understand, verify, maintain, and safely change in the future.