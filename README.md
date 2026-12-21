# Skills

A curated collection of agent skills for software engineering workflows. Each skill is a self-contained `SKILL.md` file that extends an agent's capabilities with a focused engineering practice.

## Installation

Install all skills from this repository with the skills CLI:

```shell
npx skills add wattanar/skills
```

## Included Skills

| Skill | Description |
| --- | --- |
| [`application-security`](skills/application-security/SKILL.md) | Acts as a senior application security engineer and authorized penetration tester: assess applications across programming languages, frameworks, platforms, APIs, infrastructure, and deployment environments, discover attack surfaces, validate vulnerabilities empirically using OWASP and established security standards, and deliver prioritized remediations verified by security regression, integration, and end-to-end testing. |
| [`code-review`](skills/code-review/SKILL.md) | Performs rigorous, evidence-driven code reviews: detects, investigates, validates, and prioritizes correctness, security, reliability, concurrency, performance, architectural, and maintainability defects, and produces actionable findings with precise code references, impact analysis, and verification evidence. |
| [`deep-implementation`](skills/deep-implementation/SKILL.md) | Transforms coding requests into deeper, professionally engineered implementation tasks by identifying expert considerations, examining primary evidence, selecting appropriate methods and tools, establishing independent correctness criteria, and executing the implementation. |
| [`find-state-machines`](skills/find-state-machines/SKILL.md) | Identifies explicit and implicit state machines in application code, detects invalid states and transitions that the code can actually reach, and implements prioritized fixes with regression tests. |
| [`meaningful-application-logging`](skills/meaningful-application-logging/SKILL.md) | Audits application logging and execution flows, identifies observability gaps, and implements structured, high-signal log events that support incident investigation. |
| [`blender-modeling`](skills/blender-modeling/SKILL.md) | Creates, modifies, inspects, optimizes, and exports professional 3D models using Blender and its Python API: procedural modeling, hard-surface and organic modeling, characters, environments, voxel assets, realistic and stylized styles, materials, UV mapping, lighting, rendering, and game-ready asset pipelines for real-time engines such as Three.js, Unity, and Unreal Engine. |
| [`procedural-voxel-assets`](skills/procedural-voxel-assets/SKILL.md) | Designs, generates, animates, optimizes, and validates detailed procedural voxel assets for Three.js games: creates voxel characters, creatures, weapons, armor, props, furniture, buildings, vegetation, terrain, and reusable game asset libraries. |
| [`threejs-game-development`](skills/threejs-game-development/SKILL.md) | Builds complete, production-quality 3D games using Three.js as the rendering and game-engine foundation: game architecture, gameplay programming, asset integration from Blender, voxel tools, and external asset libraries, procedural generation, animation, physics, combat, AI, environments, UI, audio, optimization, testing, and game-ready delivery. |
| [`single-agent-execution`](skills/single-agent-execution/SKILL.md) | Enforces a strictly single-agent engineering workflow: no subagents, delegation, or parallel execution, with sequential implementation, self-review, and evidence-based verification. |
| [`systematic-debugging`](skills/systematic-debugging/SKILL.md) | Investigates software defects systematically: reproduces failures, traces execution, tests hypotheses, and identifies the root cause before applying minimal evidence-based fixes, verified with unit, integration, and end-to-end regression tests. |
| [`technical-lead-engineer`](skills/technical-lead-engineer/SKILL.md) | Acts as a Staff/Principal-level technical lead engineer, architect, mentor, and advisor: teaches and explains concepts with Socratic reasoning, designs and reviews systems across all engineering disciplines, and delivers verified, production-quality solutions with strong engineering judgment. |

## Recommended External Skills

The following third-party skills complement this repository:

| Skill | Installation command |
| --- | --- |
| [modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance) | `npx modern-web-guidance@latest install` |
| [pstack](https://github.com/backnotprop/pstack) | `npx skills add backnotprop/pstack` |
