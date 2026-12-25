# Game Design Skill

An engine-agnostic game design skill for turning ideas expressed in ordinary language into clear, professional, testable, implementation-ready game designs.

You do **not** need to know game-development terminology to use it.

The skill acts as a game designer and translator: it interprets what you want players to experience, maps that intention to game-design concepts, defines rules and edge cases, and produces a design or implementation handoff.

---

## Contents

- [1. What this skill does](#1-what-this-skill-does)
- [2. Package contents](#2-package-contents)
- [3. Installation](#3-installation)
- [4. How to invoke the skill](#4-how-to-invoke-the-skill)
- [5. The translation workflow](#5-the-translation-workflow)
- [6. Prompt templates](#6-prompt-templates)
- [7. Examples](#7-examples)
- [8. Choosing the right deliverable](#8-choosing-the-right-deliverable)
- [9. Working with other skills](#9-working-with-other-skills)
- [10. Recommended end-to-end workflow](#10-recommended-end-to-end-workflow)
- [11. How to get better results](#11-how-to-get-better-results)
- [12. Common mistakes to avoid](#12-common-mistakes-to-avoid)
- [13. Quality checklist](#13-quality-checklist)
- [14. Troubleshooting](#14-troubleshooting)

---

## 1. What this skill does

Use `game-design` when you want to:

- Create a new game concept.
- Turn a rough idea into a structured Game Design Document (GDD).
- Design gameplay mechanics and player interactions.
- Design combat, enemies, bosses, and abilities.
- Design progression, skills, equipment, loot, and rewards.
- Design levels, worlds, exploration, and encounters.
- Design game loops and player motivation.
- Balance systems and economy.
- Improve an existing game design.
- Convert a design into an implementation-ready specification.
- Explain an idea to a coding agent without knowing the technical vocabulary.

### The key capability: natural-language translation

You can say:

> I want the character to swing a huge hammer. When it hits an enemy, everything should pause for a tiny moment so the impact feels powerful.

You do not need to know terms such as `hitstop`, `hit reaction`, `attack active frames`, or `impact feedback`.

The skill identifies the relevant concepts and turns your idea into precise rules that a developer can implement.

### What this skill does not do

This is primarily a **design** skill, not a game engine or asset generator. It does not replace:

- A game-engine implementation skill.
- A 3D modeling or asset-generation skill.
- A pixel-art or animation production skill.
- Actual playtesting.

It can prepare the specifications and handoffs those workflows need.

---

## 2. Package contents

```text
game-design/
├── SKILL.md
└── README.md
```

- `SKILL.md` contains the agent's operating instructions, translation process, design disciplines, documentation standards, validation rules, and implementation handoff requirements.
- `README.md` explains installation, usage, prompt patterns, examples, workflows, and troubleshooting.

The skill is engine-agnostic. It can be used for games built with Three.js, Godot, Unity, Unreal Engine, or other technologies.

---

## 3. Installation

### Option A: Install for your user account

Copy the `game-design` folder into:

```text
~/.agents/skills/game-design/
```

Expected result:

```text
~/.agents/skills/
└── game-design/
    ├── SKILL.md
    └── README.md
```

On Linux, you can extract the ZIP and install it with:

```bash
mkdir -p ~/.agents/skills
unzip game-design.zip -d /tmp
cp -r /tmp/game-design ~/.agents/skills/
```

If the ZIP is in your Downloads directory:

```bash
mkdir -p ~/.agents/skills
unzip ~/Downloads/game-design.zip -d /tmp
cp -r /tmp/game-design ~/.agents/skills/
```

If the folder already exists, back it up before replacing it.

### Option B: Install for one project

Some agents support project-local skills. If yours does, put the folder in the project's configured skills directory.

For example:

```text
my-game/
└── .agents/
    └── skills/
        └── game-design/
            ├── SKILL.md
            └── README.md
```

Use the directory convention supported by your coding agent.

### Verify installation

Check that the file exists:

```bash
test -f ~/.agents/skills/game-design/SKILL.md \
  && echo "game-design skill installed"
```

Then restart or reload your coding agent if it does not discover new skills automatically.

**Important:** Skill discovery and invocation differ between agents. Follow your agent's skill-loading convention. Do not assume that merely copying the folder automatically activates it.

---

## 4. How to invoke the skill

If your agent supports explicit skill invocation, use its normal syntax. For example, an agent may support a command resembling:

```text
/game-design
```

The exact command depends on the agent.

If explicit invocation is unavailable, ask the agent:

```text
Read and follow the game-design skill at
~/.agents/skills/game-design/SKILL.md.

Use it to translate my idea into a game design specification,
then complete the requested design task.
```

You can also tell your agent to use the skill automatically for game-design tasks, if its configuration supports automatic skill selection.

### Recommended default instruction

```text
Whenever I describe a new game, gameplay mechanic, system,
level, combat feature, progression feature, or player experience,
use the game-design skill.

I may not know professional game-development terminology.
Interpret my intent, translate it into proper game-design concepts,
clarify only important ambiguities, and complete the requested task.

Do not stop after rewriting my prompt unless I explicitly ask
for translation only.
```

---

## 5. The translation workflow

The skill follows this sequence:

```text
Your idea in ordinary language
             |
             v
     Understand intent
             |
             v
  Identify player experience
             |
             v
 Translate into design concepts
             |
             v
 Define mechanics and rules
             |
             v
 Identify assumptions and gaps
             |
             v
 Produce design specification
             |
             v
 Validate and define acceptance criteria
             |
             v
 Execute or hand off for implementation
```

### Step 1 — Understand your intention

The agent identifies what you want to happen and what experience you want the player to have.

For example:

> I want dodging to feel quick, but I don't want players to spam it forever.

This communicates two goals:

- Dodging should be responsive.
- Repeated dodging should have a meaningful limitation.

### Step 2 — Translate the terminology

Possible concepts include:

- Dodge responsiveness.
- Invulnerability frames (i-frames).
- Dodge startup and recovery.
- Stamina or cooldown constraints.
- Input buffering.
- Repeated-action limitations.

The agent should select only the concepts needed to express your intended design.

### Step 3 — Define behavior

The agent turns the idea into rules:

- What input activates the dodge?
- How does movement work?
- Is the player temporarily invulnerable?
- Can the player dodge during an attack?
- What limits repeated dodges?
- When can the player act again?

### Step 4 — Resolve ambiguity

The agent separates confirmed requirements from assumptions.

It should ask a question only if the answer would materially change the design.

### Step 5 — Produce the specification

The output describes behavior, rules, interactions, edge cases, and acceptance criteria.

### Step 6 — Execute or hand off

If you requested a design, the agent produces it.

If you requested implementation, the agent passes the specification to the appropriate development skill or implementation workflow.

---

## 6. Prompt templates

You can copy any of these prompts and replace the example text.

### A. Create a complete game concept

```text
Use the game-design skill.

I want to create a game.

My idea:
[Describe the game in ordinary language.]

Please:
1. Understand and translate my idea.
2. Define the game vision and design pillars.
3. Design the core gameplay loop.
4. Define the major gameplay systems.
5. Propose an appropriate MVP.
6. Identify assumptions and unresolved decisions.
7. Create a complete Game Design Document.

I am not familiar with game-development terminology.
Explain important concepts in simple language.
Preserve my original idea.
```

### B. Design a gameplay mechanic

```text
Use the game-design skill.

I want this feature:
[Describe what you imagine.]

Explain what this means in game-design terminology.
Then create a feature specification containing:

- Design objective
- Player experience
- Mechanics and rules
- Inputs and triggers
- System behavior
- Feedback and presentation
- Interactions with other systems
- Edge cases
- Balancing considerations
- Acceptance criteria

After translating the idea, complete the specification.
```

### C. Improve an existing design

```text
Use the game-design skill.

Analyze this existing game design:

[Paste the design or describe the current system.]

Identify:
1. What already works.
2. Problems and contradictions.
3. Missing gameplay rules.
4. Unnecessary complexity.
5. Potential exploits or balance problems.
6. Opportunities to improve player experience.

Propose improvements while preserving the original design intention.

Separate necessary fixes from optional enhancements.
```

### D. Design combat

```text
Use the game-design skill.

I want to design combat for my game.

My idea:
[Describe the combat experience.]

Design:
- Player attack behavior
- Enemy behavior
- Attack and recovery timing
- Damage and defense
- Hit reactions and feedback
- Defensive mechanics
- Combat pacing
- Difficulty and counterplay
- Combat progression

Explain the relevant terminology.
Provide concrete rules and test scenarios.
```

### E. Design a progression system

```text
Use the game-design skill.

I want players to become stronger over time.

My idea:
[Describe how progression should feel.]

Design:
- Character progression
- Attributes and statistics
- Skills and unlocks
- Equipment and upgrades
- Rewards
- Power progression curve
- Player choices
- Balance risks

Explain how the systems interact.
Identify possible dominant strategies and exploits.
```

### F. Translate only, do not execute

```text
Use the game-design skill.

Translate my idea into professional game-design terminology.

My idea:
[Describe your idea.]

Return:
1. Original intention.
2. Professional terminology.
3. Interpreted requirements.
4. Proposed specification.
5. Assumptions.
6. Missing information.

Do not implement or expand the design yet.
```

### G. Design and implement

```text
Use the game-design skill first.

My idea:
[Describe what I want.]

First:
1. Translate my idea.
2. Define gameplay rules.
3. Produce an implementation-ready specification.
4. Identify dependencies and edge cases.

Then use the appropriate game-development skill
to implement the feature.

Preserve the intended player experience.
Test the implementation against the acceptance criteria.
```

---

## 7. Examples

### Example 1 — Heavy weapon impact

**Your prompt:**

> I want a character that swings a giant hammer. When it hits an enemy, the enemy should stop for a tiny moment. The attack should feel extremely powerful.

**Possible translation:**

| Design term | Meaning |
|---|---|
| Hitstop | Briefly freezes or pauses motion at impact |
| Hit reaction | Enemy response to being hit |
| Impact feedback | Visual, audio, and motion cues that communicate impact |
| Attack commitment | The player commits to the attack and cannot freely cancel it |
| Recovery frames | Time after the attack before another action is available |

**Example behavior:**

```text
Player starts heavy attack
        |
        v
Hammer startup
        |
        v
Active hit window
        |
        v
Enemy collision confirmed
        |
        v
Impact feedback + hitstop
        |
        v
Enemy hit reaction
        |
        v
Attack recovery
        |
        v
Player can act again
```

**Example acceptance criteria:**

- A successful hit triggers impact feedback.
- A missed attack does not trigger hit feedback.
- Hitstop duration can be tuned.
- Multiple targets do not cause inconsistent reactions.
- The attack remains readable and responsive.

The exact timing and behavior should be tuned through testing, not treated as universal values.

### Example 2 — More interesting exploration

**Your prompt:**

> I want players to explore the map instead of just following the main path. There should be interesting things hidden around the world.

**Possible translation:**

- Optional exploration routes.
- Points of interest.
- Environmental storytelling.
- Secrets and discovery rewards.
- Landmark-based navigation.
- Risk/reward exploration incentives.

The specification should define what players discover, how discoveries are communicated, and why exploring is worthwhile.

### Example 3 — Random equipment

**Your prompt:**

> I want enemies to drop random weapons and armor. Some items should be very rare and powerful.

**Possible translation:**

- Loot generation.
- Drop tables.
- Item rarity tiers.
- Weighted random selection.
- Affix generation.
- Reward pacing.
- Item power budget.

The design should specify how drops are selected, how rarity works, how power is controlled, and how duplicate or undesirable rewards are handled.

### Example 4 — Challenging bosses

**Your prompt:**

> I want bosses to be difficult, but I don't want them to feel unfair. Players should be able to learn their attacks.

**Possible translation:**

- Telegraphing.
- Attack patterns.
- Counterplay windows.
- Encounter readability.
- Learnable behavior.
- Phase transitions.
- Difficulty tuning.

The design should define how attacks communicate danger and what responses are available to the player.

---

## 8. Choosing the right deliverable

Do not request a full GDD for every task. Choose a deliverable that matches the amount of work.

| Your goal | Recommended deliverable |
|---|---|
| Explore a rough idea | Concept brief |
| Define an entire game | Game Design Document |
| Add one gameplay feature | Feature Design Specification |
| Define several connected systems | System Design Specification |
| Design a boss encounter | Boss/Encounter Specification |
| Plan a world or stage | Level Design Specification |
| Define item drops | Loot and Economy Specification |
| Prepare development work | Implementation Handoff |
| Check whether a mechanic works | Prototype and Validation Plan |

### What makes a good specification?

A developer should be able to determine:

- What the feature does.
- Why it exists.
- How the player interacts with it.
- What rules govern it.
- How it interacts with other systems.
- What happens in edge cases.
- How to test whether it works.

If the developer still has to guess about important behavior, the specification needs more detail.

---

## 9. Working with other skills

Keep game design separate from engine implementation and asset creation.

`game-design` works on its own. Asset creation is handled by an installed asset/modeling skill or the project's asset workflow when one is available; if none is installed, `game-design` still specifies the required assets and constraints in the implementation handoff.

### Responsibility boundaries

| Skill or workflow | Main responsibility |
|---|---|
| `game-design` | Define what the game should do and why. |
| Asset / modeling skill or workflow (if installed) | Build and verify game assets for the target engine (for example Blender Python, Three.js, Godot, Unity, or Unreal Engine). |
| Project development workflow | Implement gameplay, integrate assets, and test the game in the target engine. |

### Example workflow

You say:

> I want an isometric action RPG where the player explores a ruined kingdom, fights monsters, collects equipment, and builds a character around different weapon types.

**Stage 1 — Game design**

Use `game-design` to define:

- Game vision.
- Core gameplay loop.
- Combat.
- Character progression.
- Equipment.
- World structure.
- MVP.

**Stage 2 — Asset production**

Give an installed asset/modeling skill or the project's asset workflow the isometric camera angle and distance, character scale, visual style, and any triangle/performance limits. Ask for player and enemy models, weapons, and ruined buildings. If no such skill or workflow is installed, record these requirements in the handoff instead. Check that players can distinguish the weapon types at gameplay distance.

**Stage 3 — Game implementation**

Use the project's development workflow or an installed skill for the chosen engine to:

- Set up the game architecture.
- Implement movement and combat.
- Integrate assets.
- Implement enemies and progression.
- Build UI.
- Test gameplay.

**Stage 4 — Iterate**

Use the design specification and actual gameplay observations to identify problems and improve the game.

Keep the design independent of engine architecture. If implementation constraints require a gameplay change, document it and confirm it with the user.

---

## 10. Recommended end-to-end workflow

For a new game, use this process.

### Phase 1 — Concept

Describe your idea without worrying about terminology.

Ask the agent to create a concept brief and identify important unknowns.

### Phase 2 — Core gameplay

Design the core loop and the most important player interactions.

Prioritize the feature that makes the game worth playing.

### Phase 3 — Systems

Design the supporting systems:

- Combat.
- Progression.
- Enemies.
- Items.
- Economy.
- World and levels.
- UI/UX.

Only add systems that support the core experience.

### Phase 4 — MVP

Define the smallest playable version that can validate the core gameplay.

Separate essential work from future features.

### Phase 5 — Assets and implementation

Create required assets and implement the game using the appropriate skills.

Use explicit handoffs and acceptance criteria.

### Phase 6 — Playtest and validation

Test the actual game.

Look for:

- Confusing controls.
- Unclear feedback.
- Boring or repetitive loops.
- Unfair encounters.
- Unintended exploits.
- Progression problems.
- Performance problems.

### Phase 7 — Improve

Use observed evidence to revise the design and implementation.

Avoid adding features as a substitute for fixing fundamental gameplay problems.

---

## 11. How to get better results

### Describe the experience, not the technical solution

Instead of:

> Add hitstop of 100 milliseconds.

Try:

> I want heavy attacks to have a noticeable impact, but light attacks should remain fast and responsive.

The agent can propose a design and tuning parameters. If you already know the exact technical behavior, state it directly.

### Use comparisons to existing games

You can say:

> I want combat to have the deliberate feeling of a Soulslike, but I want character progression to have more build variety.

Explain which part of the reference you like. A game reference is not a complete specification, and the agent should not copy unrelated systems automatically.

### Explain what you dislike

Negative examples are useful:

- I don't want enemies to become damage sponges.
- I don't want players to wait through long animations.
- I don't want exploration to feel empty.
- I don't want too many complicated menus.

These constraints help the agent avoid the wrong interpretation.

### Give project constraints when known

Useful context includes:

- Game genre.
- Engine.
- 2D or 3D.
- Camera perspective.
- Target platform.
- Single-player or multiplayer.
- Art direction.
- Development scope.
- Existing mechanics or assets.

You do not need to provide everything. The agent should ask only when a missing detail matters.

### Work incrementally

Do not design every system in detail before validating the core gameplay.

A useful order is:

1. Core fantasy.
2. Core loop.
3. Main mechanic.
4. Supporting systems.
5. Progression.
6. Content expansion.

### Ask for explanations

Useful prompts:

```text
Explain the design terms you used in simple language.
```

```text
Show me the gameplay loop as a diagram.
```

```text
Give me a concrete example of how this mechanic works.
```

```text
Explain why you recommend this design instead of the alternative.
```

```text
Separate what is required from what is optional.
```

---

## 12. Common mistakes to avoid

### Mistake 1 — Asking for implementation before defining behavior

"Make combat better" is not a complete implementation request.

First define what better means: responsiveness, readability, depth, pacing, feedback, or difficulty.

### Mistake 2 — Designing too many systems at once

A large feature list does not guarantee a good game.

Validate the core gameplay loop before expanding scope.

### Mistake 3 — Treating assumptions as requirements

If the agent assumes a stamina system, that does not mean you requested stamina.

Ask it to separate confirmed requirements from recommendations.

### Mistake 4 — Using numbers without validation

A damage value or cooldown may look reasonable but interact badly with the rest of the game.

Use initial tuning values, then test.

### Mistake 5 — Letting implementation change the design silently

If a mechanic is difficult to implement, ask for alternatives and their trade-offs. Do not accept an unrelated replacement without reviewing it.

### Mistake 6 — Confusing visual polish with gameplay quality

A beautiful model, animation, or effect does not prove that the mechanic is enjoyable. Test the interaction itself.

---

## 13. Quality checklist

Before approving a substantial design, check:

- [ ] The original player intention is preserved.
- [ ] The design goal is clear.
- [ ] Important terminology is explained.
- [ ] Confirmed requirements and assumptions are separated.
- [ ] Gameplay rules are unambiguous.
- [ ] Inputs, triggers, and outcomes are defined.
- [ ] Important state transitions are documented.
- [ ] Interactions with existing systems are considered.
- [ ] Edge cases and failure conditions are addressed.
- [ ] Scope is appropriate.
- [ ] Acceptance criteria are testable.
- [ ] Unvalidated hypotheses are identified.
- [ ] Implementation handoff contains enough detail.

Not every checklist item applies to every small task. Use judgment.

---

## 14. Troubleshooting

### The agent only rewrites my prompt and does not do the work

Tell it:

```text
Translation is only the first step.
Continue and complete the requested design task.
Do not stop after presenting the interpreted prompt.
```

### The agent asks too many questions

Tell it:

```text
Make reasonable assumptions for noncritical missing details.
Label them clearly.
Ask only one focused question when the answer materially
changes the design or implementation.
```

### The agent uses terminology I do not understand

Tell it:

```text
Explain each important game-design term in plain language
and provide a concrete gameplay example.
```

### The agent invents features I did not request

Tell it:

```text
Separate confirmed requirements from recommendations.
Do not add optional features to the required scope.
Preserve my original design intention.
```

### The design is too vague for implementation

Tell it:

```text
Expand this into an implementation-ready feature specification.
Define exact rules, inputs, triggers, state transitions,
edge cases, dependencies, and acceptance criteria.
```

### The implementation does not feel like the intended game

Tell the agent to compare the implementation against:

1. The original player intention.
2. The design specification.
3. The acceptance criteria.
4. Actual observed gameplay.

Fix the underlying behavior before adding more visual polish.

---

## Final recommendation

Use `game-design` as the starting point whenever you have a new game idea or want to change how a game plays.

You do not need to know the professional vocabulary. Describe what you imagine, what you want the player to experience, and what you want to avoid.

The skill's job is to translate that into a clear design. The implementation skill's job is to build it. Testing determines whether the result actually delivers the intended experience.
