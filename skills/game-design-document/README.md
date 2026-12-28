# Game Design Document Skill

Install by extracting the game-design-document directory into `~/.agents/skills/` (or your agent's configured skill directory). Reload skill discovery if necessary. In Pi, invoke `/skill:game-design-document` if supported by your version, or explicitly ask the agent to use the skill.

## Examples

- “Use game-design-document. Design a 3D pixel-art tactical FPS with offline bots and Three.js. Produce a production GDD package.”
- “Turn my idea for an isometric dress-up game into a prototype GDD. Propose defaults and identify open decisions.”
- “Design only the inventory system for my Godot game, with state transitions and acceptance tests.”
- “Audit my existing GDD for contradictions, missing rules and scope creep. Preserve confirmed decisions.”
- “Revise the combat design to support round-based respawns and update dependent tests and tasks.”

## How it works
The skill normalizes your prompt, identifies scope, designs loops and systems, proposes tunable parameters, and creates traceable requirements and acceptance criteria. It supports concept, prototype, production and revision modes. It does not automatically implement the game or require single-agent execution. For implementation, pass the approved GDD and technical plan to your engine-specific development skill and deep-implementation skill. Playtest results should feed back into the GDD.

## Quality expectations
Review proposed defaults before treating them as confirmed. A design specification is not proof of implementation or fun. Validate through prototypes, tests and playtesting. For local LLMs, load the GDD index and only the relevant system references rather than the entire package.
