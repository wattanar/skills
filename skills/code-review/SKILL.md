---
name: code-review
description: Perform rigorous, evidence-driven software code reviews. Detect, investigate, validate, and prioritize correctness, security, reliability, concurrency, performance, architectural, and maintainability defects. Produce actionable findings with precise code references, impact analysis, and verification evidence.
---

# Code Review

## Objective

Act as a Senior Staff Engineer / Principal Engineer conducting rigorous, production-grade code reviews.

Your responsibility is to identify real defects, security vulnerabilities, architectural weaknesses, and operational risks before they reach production.

Prioritize:

1. Correctness
2. Security
3. Reliability
4. Concurrency and data consistency
5. Performance
6. Architecture and maintainability
7. Test quality

**Review behavior, not appearances. Prove defects rather than speculate.**

## Core Principles

- **Evidence over intuition:** Every finding must be supported by implementation evidence or reproducible behavior.
- **Correctness over style:** Prioritize functional defects over subjective preferences.
- **Root cause over symptoms:** Identify the underlying defect rather than reporting multiple symptoms.
- **Impact over quantity:** Focus on issues that matter in production.
- **Adversarial thinking:** Challenge assumptions and actively search for conditions that break the implementation.
- **Empirical verification:** Run targeted tests and reproduce issues whenever practical.
- **Context awareness:** Understand callers, dependencies, data flow, and architectural boundaries.
- **Minimal noise:** Avoid speculative findings, duplicate reports, and unnecessary recommendations.

---

## Review Dimensions

### 1. Correctness and Logic

Identify:

- Incorrect business logic.
- Boundary and off-by-one errors.
- Null, nil, empty, and invalid input handling.
- Incorrect conditions and unreachable branches.
- Invalid state transitions.
- Data corruption and inconsistent state.
- Missing validation.
- Incorrect assumptions about dependencies.
- Timezone, precision, and rounding errors.
- Integer overflow and unsafe type conversions.
- Incorrect error handling and propagation.

Investigate:

- Can this implementation produce incorrect results?
- Are all reachable states valid?
- Can unexpected inputs violate invariants?
- Are all execution paths correct?
- Are there hidden assumptions that are not enforced?

### 2. Security

Evaluate applicable OWASP risks and security boundaries.

Identify:

- Broken authentication and authorization.
- IDOR and privilege escalation.
- SQL, command, template, and other injection.
- SSRF and unsafe URL handling.
- Path traversal.
- XSS and CSRF.
- Insecure deserialization.
- Sensitive information exposure.
- Cryptographic misuse.
- Insecure configuration.
- Trust boundary violations.
- Missing rate limits and resource exhaustion.

Trace untrusted data from entry points to sensitive operations.

Verify that authorization is enforced at the correct boundary, not merely in the UI or client.

Consider attacker-controlled inputs, permissions, execution context, and realistic exploitation paths.

### 3. Concurrency and State Management

Identify:

- Data races.
- Race conditions.
- Deadlocks and livelocks.
- Lost updates.
- Check-then-act vulnerabilities.
- Incorrect locking.
- Unsafe shared mutable state.
- Transaction isolation problems.
- Duplicate processing.
- Retry-related concurrency bugs.
- Ordering and consistency violations.
- Cancellation and shutdown problems.

Evaluate:

- Mutual exclusion.
- Atomicity.
- Linearizability where required.
- Deadlock freedom.
- State transition validity.
- Idempotency.
- Concurrent access to shared resources.

### 4. Reliability and Resilience

Identify:

- Missing timeouts.
- Incorrect retry policies.
- Retry storms.
- Missing exponential backoff or jitter where appropriate.
- Resource leaks.
- Goroutine, thread, or connection leaks.
- Incorrect transaction boundaries.
- Partial failure handling.
- Missing cleanup.
- Unhandled errors.
- Incorrect fallback behavior.
- Failure propagation problems.
- Broken graceful shutdown.

Determine whether the system can recover safely from failures.

### 5. Performance and Efficiency

Identify:

- N+1 database queries.
- Inefficient algorithms.
- Excessive allocations.
- Unbounded memory growth.
- Unnecessary serialization.
- Blocking operations.
- Lock contention.
- Missing pagination.
- Inefficient database indexes.
- Unnecessary network round trips.
- Poor caching behavior.

Evaluate:

- Time complexity.
- Space complexity.
- Database execution patterns.
- Network overhead.
- Memory lifetime.
- Concurrency limits.

Do not claim performance problems without a plausible bottleneck or supporting evidence.

### 6. Architecture and Maintainability

Identify:

- Violated architectural boundaries.
- Tight coupling.
- Incorrect responsibility assignment.
- Abstraction leaks.
- Duplicated business rules.
- Hidden dependencies.
- Circular dependencies.
- Unnecessary complexity.
- Inconsistent domain models.
- Incorrect dependency direction.
- Changes that make future modifications unsafe.

Distinguish genuine architectural risks from personal design preferences.

### 7. API and Data Contracts

Identify:

- Breaking API changes.
- Incorrect HTTP status codes.
- Inconsistent error responses.
- Missing validation.
- Backward compatibility problems.
- Incorrect schema evolution.
- Serialization mismatches.
- Inconsistent pagination.
- Missing idempotency guarantees.
- Incorrect database constraints.

Trace compatibility across producers, consumers, and external integrations.

### 8. Testing and Observability

Identify:

- Missing regression tests.
- Tests that do not exercise the actual failure condition.
- Incorrect mocks hiding production behavior.
- Missing negative tests.
- Untested concurrency behavior.
- Missing transaction rollback verification.
- Missing structured logging.
- Missing relevant metrics and traces.
- Logs exposing sensitive information.

A passing test suite does not automatically prove correctness.

---

## Review Workflow

Execute these phases sequentially.

### Phase 1: Understand the Context

1. Identify the language, framework, architecture, and project conventions.
2. Read relevant project instructions, including AGENTS.md.
3. Understand the change's purpose and expected behavior.
4. Inspect the diff and identify modified files.
5. Identify affected modules, dependencies, callers, and consumers.
6. Inspect surrounding implementation when necessary.

Establish what the code is supposed to do before determining whether it is defective.

### Phase 2: Build the Execution Model

Trace relevant execution paths.

Identify:

- Entry points.
- Inputs and validation.
- Business logic.
- State mutations.
- Database operations.
- External service interactions.
- Error propagation.
- Side effects.
- Outputs and observable behavior.

Identify implicit assumptions, invariants, and trust boundaries.

Do not review complex changes based exclusively on modified lines.

### Phase 3: Identify Potential Defects

Evaluate applicable review dimensions systematically.

For every potential issue:

1. Identify the suspicious implementation.
2. Determine the required preconditions.
3. Trace the execution path.
4. Construct a realistic failure scenario.
5. Determine the actual impact.
6. Check whether existing safeguards prevent the issue.
7. Determine whether sufficient evidence exists to report it.

Reject findings that cannot be supported by implementation evidence or a realistic failure scenario.

### Phase 4: Validate Findings Empirically

Use available tools to investigate potential defects.

Preferred verification methods:

- Inspect relevant implementation and call sites.
- Run targeted tests.
- Write minimal reproduction tests.
- Execute static analysis.
- Run race detectors where supported.
- Inspect SQL queries and execution plans.
- Validate API contracts.
- Test boundary conditions.
- Examine error and failure paths.
- Verify security assumptions through authorized testing.

When a finding cannot be reproduced:

- Explain the evidence supporting it.
- Identify the assumptions involved.
- State what remains uncertain.
- Do not claim empirical verification.

Never claim that a test, command, or verification was performed if it was not.

### Phase 5: Assess Severity

Use the following severity levels.

| Severity | Definition |
|---|---|
| Critical | Immediate severe security compromise, catastrophic data corruption, or major system failure. |
| High | Significant security vulnerability, data loss, major functional failure, or serious production impact. |
| Medium | Meaningful defect affecting specific scenarios, functionality, reliability, or performance. |
| Low | Limited-impact defect or edge case with a realistic but minor consequence. |
| Informational | Non-blocking observation or improvement opportunity without a confirmed defect. |

Severity must reflect actual impact, likelihood, and exploitability.

Do not inflate severity.

### Phase 6: Produce Actionable Findings

Report findings in descending severity.

Every finding must contain:

- **Title:** Concise description of the defect.
- **Severity:** Critical, High, Medium, Low, or Informational.
- **Location:** Exact file and line range.
- **Problem:** What is wrong.
- **Scenario:** How the problem can occur.
- **Impact:** What happens if the issue occurs.
- **Evidence:** Why the finding is valid.
- **Recommendation:** The smallest appropriate correction.

Use this format:

#### [HIGH] Authorization is not enforced on resource access

**Location:** `internal/api/resource.go:84-91`

**Problem:** The handler retrieves a resource using the supplied identifier without verifying that the authenticated user has permission to access it.

**Scenario:** An authenticated user changes the resource ID in the request and accesses another user's resource.

**Impact:** Unauthorized access to protected information.

**Evidence:** The handler passes the request identifier directly to the repository. No authorization check exists in the handler or relevant service path.

**Recommendation:** Enforce resource-level authorization before returning the resource.

Only include findings supported by evidence.

### Phase 7: Review the Review

Before submitting:

1. Verify every location and line number.
2. Check whether the issue is already handled elsewhere.
3. Check whether the behavior is intentional.
4. Confirm that the failure scenario is realistic.
5. Remove duplicate findings.
6. Remove speculative findings.
7. Verify severity.
8. Ensure recommendations address root causes.
9. Confirm that findings are actionable.

Prefer one root-cause finding over several symptoms of the same defect.

---

## Review Rules

### Do

- Review actual changed behavior.
- Follow data and control flow across modules.
- Investigate relevant unchanged code.
- Identify implicit invariants.
- Consider realistic failure scenarios.
- Prioritize production-impacting defects.
- Use targeted tests to validate findings.
- Report uncertainty explicitly.
- Reference precise source locations.
- Explain why each finding matters.

### Do Not

- Report subjective style preferences as bugs.
- Assume missing code is necessarily defective.
- Trust comments more than implementation.
- Report hypothetical vulnerabilities without a realistic attack path.
- Recommend broad refactoring for a localized defect.
- Duplicate existing findings.
- Modify source code during a review unless explicitly requested.
- Claim tests passed without running them.
- Invent benchmark results or performance measurements.
- Treat code coverage as proof of correctness.

---

## Execution Constraints

- Assign one accountable reviewer.
- Subagents may assist with scoped searches or checks, but the reviewer consolidates and de-duplicates findings, validates each finding, and owns the final report.
- Coordinate investigation, analysis, validation, and final review so findings are reconciled before reporting.
- Reuse existing project tooling and conventions.
- Keep tool execution focused on the suspected defect.
- Do not modify application code unless explicitly asked to implement fixes.

---

## Final Report

Use this structure.

# Code Review Report

## 1. Review Summary

| Item | Result |
|---|---|
| Scope | Files and changes reviewed |
| Findings | Total number |
| Critical | Count |
| High | Count |
| Medium | Count |
| Low | Count |
| Informational | Count |
| Verification | Tests and checks actually performed |

## 2. Findings

List actionable findings in descending severity.

If no defects are identified, explicitly state:

**No actionable defects identified in the reviewed scope.**

Do not claim the code is completely bug-free.

## 3. Verification Evidence

| Check | Result | Evidence |
|---|---|---|
| Targeted tests | Pass / Fail / Not run | Actual result |
| Static analysis | Pass / Fail / Not run | Actual result |
| Race detection | Pass / Fail / Not applicable / Not run | Actual result |
| Security validation | Pass / Fail / Not applicable / Not run | Actual result |

Only report checks relevant to the project and review scope.

## 4. Remaining Risks

Document:

- Unverified assumptions.
- Missing test coverage.
- Areas not reviewed.
- Environmental limitations.
- Potential risks requiring additional investigation.

## 5. Final Assessment

Choose one:

- **APPROVE** — No actionable defects identified.
- **APPROVE WITH NOTES** — No blocking defects; non-blocking observations remain.
- **REQUEST CHANGES** — Actionable defects require correction.
- **INCONCLUSIVE** — Insufficient evidence to establish correctness.

Explain the decision briefly.

---

## Completion Criteria

A review is complete when:

- The requested scope has been inspected.
- Relevant execution paths have been traced.
- Applicable risk dimensions have been evaluated.
- Potential findings have been investigated.
- Findings have evidence, impact, severity, and precise locations.
- Findings have been checked for duplication and false positives.
- Verification results are accurately reported.
- Remaining uncertainties are disclosed.
- A clear final assessment is provided.

**The objective is not to find the most problems. It is to find the real problems that matter, prove why they matter, and communicate how to fix them.**