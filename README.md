# Skills

A curated collection of agent skills for software engineering. Each skill has a `SKILL.md` file and may include supporting references.

## Installation

Install all skills from this repository with the skills CLI:

```shell
npx skills add wattanar/skills
```

## Included Skills

| Skill | Description |
| --- | --- |
| [`deep-implementation`](skills/deep-implementation/SKILL.md) | Transforms coding requests into deeper, professionally engineered implementation tasks: understands the user's actual intent, inspects primary evidence, discovers implicit invariants, selects appropriate engineering methods, establishes independent correctness criteria, rewrites the implementation prompt, implements and empirically verifies the solution, and introduces durable safeguards against recurring failures. |
| [`find-state-machines`](skills/find-state-machines/SKILL.md) | Analyzes explicit and implicit application state machines, detects reachable invalid states and transitions, investigates retry and concurrency bugs, prioritizes fixes, visualizes state flows, implements corrections, and adds regression tests. |
| [`game-design-document`](skills/game-design-document/SKILL.md) | Translates informal game ideas into coherent, implementation-ready game design documents, gameplay specifications, art direction, technical constraints, and verifiable development plans — for new games, feature design, GDD audits, and design revisions across engines and genres. |
| [`meaningful-application-logging`](skills/meaningful-application-logging/SKILL.md) | Audits application logging and execution flows, identifies observability gaps, and implements structured, high-signal log events that support incident investigation. |
| [`systematic-debugging`](skills/systematic-debugging/SKILL.md) | Investigates software defects systematically: reproduces failures, traces execution, tests hypotheses, and identifies the root cause before applying minimal evidence-based fixes, verified with unit, integration, and end-to-end regression tests. |
| [`technical-lead-engineer`](skills/technical-lead-engineer/SKILL.md) | Acts as a Staff/Principal-level technical lead engineer, architect, mentor, and advisor: teaches and explains concepts with Socratic reasoning, designs and reviews systems across all engineering disciplines, and delivers verified, production-quality solutions with strong engineering judgment. |

## Recommended External Skills

The following third-party skills complement this repository:

| Skill | Installation command |
| --- | --- |
| [modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance) | `npx modern-web-guidance@latest install` |
| [pstack](https://github.com/backnotprop/pstack) | `npx skills add backnotprop/pstack` |
