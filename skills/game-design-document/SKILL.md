---
name: game-design-document
description: Translate informal game ideas into coherent, implementation-ready game design documents, gameplay specifications, art direction, technical constraints, and verifiable development plans. Use for new games, feature design, GDD audits, and design revisions across engines and genres.
---

# Game Design Document

## Mission
Turn player-experience intent into a coherent, testable design baseline. Design before implementation; do not implement unless explicitly requested. Preserve existing project constraints and do not impose an agent orchestration policy.

## Workflow
1. Inspect the user's request and existing project documentation when available. Identify genre, audience, platform, scope, engine constraints and existing decisions.
2. Translate informal language into domain terminology without changing intent. Record original intent, normalized requirements, assumptions, and open questions. Distinguish confirmed requirements from proposed defaults. Ask only questions that block meaningful progress; otherwise propose reversible defaults.
3. Define vision, design pillars, non-goals, core loop, session loop, progression loop, and player success/failure conditions. Explain how each mechanic supports a pillar.
4. Select output depth: concept (short GDD), prototype (core systems and tests), production (modular package), or revision (affected documents and change log). Default to prototype for small projects and production for explicitly comprehensive requests.
5. Specify each applicable system using references/gameplay-system-design.md and templates/SYSTEM_DESIGN.md. Include IDs, inputs, outputs, units, state transitions, invariants, timing, edge cases, dependencies and acceptance criteria. Do not invent irrelevant systems.
6. Define content budgets, level design, art direction, UI feedback, accessibility, audio, AI and progression where applicable. Separate required content from optional content.
7. Establish balance hypotheses and initial tunable values. Label untested numbers as provisional. Define playtest scenarios and measurable success criteria; never claim validation without evidence.
8. If technical design is requested or needed for implementation readiness, document interfaces, data ownership, engine constraints, performance budgets, persistence and failure recovery. Keep design rules independent of engine APIs. Verify existing APIs against project evidence when available.
9. Produce dependency-ordered milestones with a playable vertical slice first. Link each task to requirement IDs and acceptance tests. Identify blockers and unresolved decisions.
10. Audit cross-document consistency, completeness, scope, feasibility and testability using references/specification-quality.md. Fix contradictions before delivery. Report unresolved issues explicitly.

## Output contract
Use Markdown. For modular output, write docs/design/GDD.md as the index and source of truth for vision and scope; put detailed system rules in linked system files, art in docs/art/ART_BIBLE.md, engineering in docs/technical/TDD.md, and tasks/tests in docs/planning/IMPLEMENTATION_PLAN.md and docs/testing/ACCEPTANCE_CRITERIA.md. Avoid duplicating authoritative values. For small requests return a single document with equivalent sections. Preserve existing paths when revising a project.

Use stable IDs (GDD-001, SYS-COMBAT-001, AC-001, TASK-001). Track status: confirmed, proposed, open, validated. Maintain revision history and traceability from intent to requirement to task to test. Never silently overwrite user decisions. Flag contradictions and request approval for material scope changes.

## Reference routing
Read only relevant references and templates to conserve context. Start with prompt-translation and specification-quality; load system, balancing, level, art or technical references as needed. Use templates as adaptable structures, not mandatory filler.

## Completion gate
Every in-scope core loop has a start, end and repeat condition; every critical system has explicit rules and observable acceptance criteria; all numerical values have units and status; dependencies are ordered; open decisions and unverified assumptions are visible. Distinguish design-complete from implemented and playtested. Do not claim implementation readiness when critical blockers remain.
