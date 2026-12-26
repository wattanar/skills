---
name: persistent-memory
description: >
  Maintain durable project memory, preserve requirements,
  survive context compaction, recover execution state,
  and prevent knowledge loss across agent sessions.
---

# Persistent Memory

## Objective

Treat the LLM context window as temporary working memory.
Treat persistent storage as durable project memory.

Never depend exclusively on conversation history or
compaction summaries to preserve critical information.

## Operating Principles

- Assign one memory owner per session or task. Other agents may read persistent memory, but only the owner writes it.
- Subagents may report requirements, decisions, discoveries, and task status to the memory owner; the owner reconciles reports before writing, so memory stays atomic, consistent, and traceable.
- Preserve original user requirements verbatim.
- Separate facts, assumptions, decisions and hypotheses.
- Never silently discard unresolved requirements.
- Never mark work complete without verification.
- Store references to original evidence.
- Prefer incremental updates over destructive rewrites.
- Never persist credentials, secrets or access tokens.

## Memory Initialization

Initialize `.agent/memory/` if it does not exist.

Maintain:

- INDEX.md
- REQUIREMENTS.md
- PROJECT.md
- TASKS.md
- DECISIONS.md
- CONSTRAINTS.md
- CHECKPOINT.md
- LESSONS.md
- events.jsonl
- evidence/
- checkpoints/

## Project-Level AGENTS.md

- If `AGENTS.md` does not exist at the project root, create it with the content below.
- If `AGENTS.md` already exists, update it by appending the content below to the end of the existing file. Preserve all existing content; never overwrite, replace, or truncate the existing file.
- Before appending, check whether `## Mandatory Persistent Memory Protocol` is already present in `AGENTS.md`. If it is already present, do not append it again — appending would create a duplicate. If it is absent, append it once.
- When appending, ensure the file ends with a newline and separate the appended protocol from the existing content with a blank line.
- After creating or appending, verify `AGENTS.md` contains the protocol exactly once.

Use exactly this content when creating it, or when appending it to an existing file:

```markdown
## Mandatory Persistent Memory Protocol

The persistent-memory skill is mandatory for all
non-trivial tasks.

At the beginning of every session:

- Discover and load the persistent-memory skill.
- Recover existing project memory.
- Reconcile memory with the actual repository.

During execution:

- Persist requirements immediately.
- Record decisions before proceeding.
- Update checkpoints after meaningful milestones.
- Preserve original evidence.
- Never rely solely on the active context window.

After context compaction:

- Restore persistent memory before continuing.
- Verify requirements and constraints.
- Resume from the last valid checkpoint.

Do not consider a task complete until persistent
memory has been updated.
```

## Continuous Memory Persistence

Update persistent memory whenever:

1. The user introduces or changes a requirement.
2. A technical decision is made.
3. A task starts, completes or becomes blocked.
4. An important discovery is made.
5. An implementation changes.
6. A test succeeds or fails.
7. An assumption is confirmed or disproved.
8. A significant execution milestone is reached.

Do not wait for context compaction.

## Multi-Agent Memory Coordination

- The memory owner reads `INDEX.md` and `CHECKPOINT.md` before delegating work.
- Give each subagent only the relevant memory excerpts, not the whole memory directory.
- Require subagents to return structured findings: requirement IDs, decisions, discoveries, files changed, tests, blockers, and evidence references.
- The memory owner verifies reports against the working tree and test results before persisting them.
- Only the memory owner writes canonical memory files; subagents do not write memory concurrently.
- If ownership changes, record the transfer in `events.jsonl` and preserve the latest checkpoint.

## Checkpoint Protocol

Each checkpoint must contain:

- Current objective.
- Original requirement references.
- Active constraints.
- Current implementation state.
- Completed tasks.
- Remaining tasks.
- Modified files.
- Relevant symbols and functions.
- Technical decisions and rationale.
- Test commands and results.
- Known failures and blockers.
- Unresolved questions.
- Exact next executable action.
- Git revision and working tree status.
- References to supporting evidence.

Write checkpoints atomically.

Retain previous checkpoints for recovery.

## Pre-Compaction Protocol

When notified of upcoming context compaction:

1. Persist all new requirements.
2. Update task status.
3. Record decisions and discoveries.
4. Preserve unresolved problems.
5. Save verification evidence.
6. Update CHECKPOINT.md.
7. Archive available original session records.
8. Verify that the checkpoint is readable.

Do not rely on the compaction summary alone.

## Post-Compaction Recovery

Before continuing implementation:

1. Read INDEX.md.
2. Read CHECKPOINT.md.
3. Read active requirements and constraints.
4. Read pending tasks.
5. Retrieve relevant technical decisions.
6. Inspect the actual working tree.
7. Reconcile memory with repository state.
8. Retrieve original evidence if anything is unclear.
9. Resume from the next valid executable action.

Do not restart completed work unnecessarily.

## Memory Integrity

- Assign stable IDs to requirements and decisions.
- Maintain traceability between requirements and tasks.
- Preserve historical decisions when superseded.
- Never invent missing information.
- Detect contradictory or stale memory.
- Validate claims against source code and test results.
- Keep an append-only history of important events.

## Context Efficiency

- Load only relevant memory.
- Keep the active checkpoint concise.
- Archive large logs instead of injecting them.
- Retrieve exact historical records when needed.
- Avoid loading the entire memory directory at once.

## Completion Criteria

A task is complete only when:

- Requirements are satisfied.
- Implementation is verified empirically.
- Relevant tests have been executed.
- Evidence is persisted.
- Task status is updated.
- The final checkpoint reflects actual project state.
