# Pixel Art Sprite Development

A single-agent skill for creating, refining, validating and exporting 2D game
pixel art. It is designed for people who can describe what they want visually
but may not know game-art or game-development terminology.

The agent must translate informal requests into clear, technically actionable
art briefs, show the rewritten brief, and then execute it. It must preserve the
user's intent, choose sensible defaults for non-blocking details, and ask a
clarifying question only when an ambiguity would materially change the result.

## Install

Extract the ZIP into `~/.agents/skills/` so that `SKILL.md` and `references/`
are directly inside `pixel-art-sprite-development/`. Back up any existing
folder first. Restart or reload your coding agent as appropriate.

## How to prompt the skill

You do not need to know terms such as *sprite sheet*, *silhouette*, *frame
timing*, *autotiling* or *pivot*. Describe the result you want, what it should
feel like, and where you plan to use it. The agent is responsible for mapping
that description to the right technical approach.

### Example 1: Create a character

**What you can say:**

> Make a small skeleton enemy for my pixel-art game. It should look creepy but
> kind of weak. Give it a simple idle animation and an attack that feels quick.
> I don't know what sprite size or animation settings to use, so choose what
> makes sense. Create the files and check that they work.

**What the agent should translate it into:**

- **Asset:** a single enemy character with transparent background.
- **Visual intent:** creepy, fragile and low-threat rather than imposing.
- **Design direction:** narrow frame, slightly hunched posture, readable skull
  and bone shapes, restrained dark palette, and a small contrasting accent.
- **Animation:** a subtle looping idle plus a quick, readable attack with
  anticipation, a decisive action pose and recovery.
- **Technical decisions:** choose a pixel resolution, frame count, frame timing,
  canvas bounds and pivot that preserve clarity at the game's display scale.
- **Deliverables:** source frames, an organized sprite sheet, animation/frame
  metadata when useful, and a preview.
- **Validation:** inspect the rendered frames, check alignment and transparency,
  verify the idle loop, and confirm that the attack reads clearly at actual
  game scale.

The agent should then create the assets, inspect the actual output, refine
problems it finds, and report what it verified. The translation is not the
final deliverable; implementation is part of the request.

### Example 2: Make an animation feel better

**What you can say:**

> My character's sword swing feels slow and weak. Make it feel fast and
> powerful, but don't change the character's design. Update the animation and
> show me what changed.

**What the agent should translate it into:**

- Preserve the existing character artwork, proportions and weapon design.
- Review the current animation before editing it.
- Improve pose contrast, anticipation, acceleration, impact emphasis and
  recovery timing as appropriate.
- Keep the motion readable and avoid adding unnecessary frames or effects.
- Compare the before/after animation and validate frame order, timing and
  alignment.

### Example 3: Create less repetitive ground

**What you can say:**

> The grass in my game looks like the same square repeated everywhere. Make it
> feel more natural, and make sure the edges connect properly with dirt.

**What the agent should translate it into:**

- Create a small, coordinated grass tile set with controlled visual variants.
- Design grass-to-dirt transitions and the required corner/edge pieces.
- Ensure tile boundaries align and avoid obvious repeated patterns.
- Use a consistent palette, lighting direction and pixel scale.
- Build a test arrangement showing repeated tiles and every transition; inspect
  it for seams, gaps and distracting repetition.

### Example 4: Create a game icon

**What you can say:**

> Create an icon for a powerful fire spell. It should be easy to recognize when
> it's tiny in a card-game interface. Make it look dangerous, not cute.

**What the agent should translate it into:**

- Create a compact, instantly recognizable fire-spell symbol.
- Prioritize a strong silhouette and one clear focal shape.
- Use a limited, high-contrast palette with a deliberate light-to-dark hierarchy.
- Avoid tiny details that disappear at the target UI size.
- Export with transparency and inspect it at the actual in-game display size.

## A reusable prompt

Copy this when you want the agent to take responsibility for the technical
art decisions:

> I want to create this for my game: **[describe what you imagine in everyday
> language]**.
>
> I am not familiar with game-art or game-development terminology. First,
> interpret what I mean and rewrite my request as a clear technical art brief.
> Explain any important assumptions in plain language. Choose appropriate
> resolution, pixel density, palette, dimensions, animation, file format and
> export settings based on the intended use and the existing project. Do not
> make me choose technical details unless a decision genuinely blocks progress.
>
> After presenting the rewritten brief, execute it. Inspect the actual assets,
> refine visual or technical problems, validate the exports and integrate them
> into the project when the project context allows. Do not stop after writing
> the brief, and do not claim checks you did not perform.

## What the agent should do

1. Understand the intended result, mood, use and constraints from ordinary
   language.
2. Inspect the existing project and assets before choosing technical settings.
3. Rewrite the request as a concise, executable art brief and explain important
   assumptions in plain language.
4. Read the relevant files in `references/` before doing specialized work.
5. Create the asset, inspect the real output and refine issues iteratively.
6. Validate visual quality, dimensions, transparency, animation and export
   compatibility as applicable.
7. Integrate the result when possible and summarize created files, decisions,
   and checks actually performed.

## Files

- `SKILL.md`: workflow, beginner-prompt translation and implementation rules.
- `references/pixel-art-principles.md`: visual fundamentals, silhouettes,
  clusters, palettes and shading.
- `references/sprite-animation.md`: motion, frame planning, timing and loops.
- `references/tilesets.md`: terrain, transitions, adjacency and autotiling.
- `references/asset-export.md`: export formats, transparency, pivots and
  integration.
- `references/quality-assurance.md`: visual inspection, technical checks and
  iterative validation.
