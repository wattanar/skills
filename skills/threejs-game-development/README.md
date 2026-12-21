# Three.js Game Development

A coding agent skill for implementing playable 3D games using Three.js, TypeScript, and existing procedural voxel assets.

The skill covers gameplay programming, asset integration, player controllers, combat, enemy AI, world generation, collision, animation, UI, testing, and performance optimization.

It works alongside the `procedural-voxel-assets` skill so the agent can build games using assets that have already been created.

## Installation

Place the skill in your coding agent's skills directory:

```text
~/.agents/skills/
├── threejs-game-development/
│   └── SKILL.md
└── procedural-voxel-assets/
    └── SKILL.md
```

Alternatively, install it within your project if your coding agent supports project-level skills:

```text
.agents/
└── skills/
    ├── threejs-game-development/
    │   └── SKILL.md
    └── procedural-voxel-assets/
        └── SKILL.md
```

## Usage

Explicitly reference the skill in your coding agent prompt:

```text
Use the threejs-game-development skill to implement a playable
voxel action RPG using my existing procedural assets.
```

The agent should:

1. Inspect the existing project and game architecture.
2. Discover available asset factories, animations, and collision metadata.
3. Define the core gameplay loop and acceptance criteria.
4. Implement gameplay systems using the existing architecture.
5. Integrate existing assets through their public APIs.
6. Test gameplay logic and state transitions.
7. Visually inspect the game when browser tools are available.
8. Measure performance under representative workloads.
9. Self-review, fix discovered issues, and report verification results.

## Related Skills

| Skill | Responsibility |
|---|---|
| `threejs-game-development` | Gameplay, game systems, asset integration, and testing |
| `procedural-voxel-assets` | Asset creation, geometry, animation, and asset optimization |

Use both skills when a gameplay feature requires new assets.

```text
Use threejs-game-development and procedural-voxel-assets
to implement a forest boss encounter.

Reuse existing assets wherever possible. Create missing
assets only when necessary.
```

The game development skill owns gameplay and integration. The voxel asset skill owns the creation and modification of visual assets.

## Prompt Template

Copy and customize this template for a new game or gameplay feature.

```markdown
Use the threejs-game-development skill.

# Objective

<Describe the game or feature to implement.>

# Game Design

- Genre: <action RPG | survival | platformer | sandbox>
- Camera: <third-person | isometric | first-person | top-down>
- Core gameplay loop: <describe>
- Player objective: <describe>

# Existing Assets

- <asset name or category>
- <asset name or category>

Discover and reuse existing asset factories.
Inspect their actual APIs before integrating them.

# Gameplay Requirements

- <requirement>
- <requirement>
- <requirement>

# Controls

- <input>: <action>

# Technical Requirements

- Use Three.js and TypeScript.
- Follow the existing project architecture.
- Separate gameplay simulation from rendering.
- Use frame-rate-independent movement.
- Preserve existing asset APIs.
- Avoid unnecessary dependencies.

# Performance

- Expected visible enemies: <number>
- Expected visible environment assets: <number>
- Target frame rate: <FPS>

# Verification

- Run available build and test commands.
- Test gameplay state transitions.
- Visually inspect the game when possible.
- Measure performance under representative workloads.
- Self-review and fix discovered issues.

Implement the feature, not just a plan.
```

Omit sections that do not apply. Use reasonable defaults for unspecified details.

## Examples

### 1. Build a Complete Voxel Action RPG

```markdown
Use the threejs-game-development skill.

# Objective

Implement a playable third-person voxel action RPG
using my existing procedural voxel assets.

# Core Gameplay Loop

1. Explore a forest.
2. Fight goblins.
3. Collect gold and health potions.
4. Open treasure chests.
5. Defeat the stone golem boss.
6. Reach the victory screen.

# Existing Assets

- Iron Vanguard warrior
- Forest goblin
- Giant stone golem
- Oak tree
- Pine tree
- Rock
- Treasure chest
- Torch
- Medieval cottage
- Health potion

Discover and reuse the actual asset factories.
Do not recreate existing assets.

# Player

- WASD movement
- Mouse-controlled camera
- Shift to sprint
- Space to dodge
- Left click to attack
- E to interact
- Q to use a health potion
- Escape to pause

# Combat

- Health and stamina
- Three-hit melee combo
- Attack anticipation and recovery
- Hitboxes and hurtboxes
- Dodge invulnerability
- Hitstop and knockback
- Death and respawn

# Enemies

## Forest Goblin

- Idle
- Patrol
- Detect player
- Chase
- Attack
- Recover
- Dead

## Stone Golem

- Boss health bar
- Heavy ground slam
- Melee attack
- Telegraph attacks before impact
- Victory condition

# World

- Small playable forest level
- Seeded procedural asset placement
- Cottage and treasure chests
- Boss arena
- Valid spawn positions
- World boundaries

# Inventory

- Gold
- Health potions
- Enemy loot
- Chest rewards

# UI

- Main menu
- Health and stamina bars
- Boss health bar
- Gold counter
- Potion count
- Interaction prompts
- Pause menu
- Game over screen
- Victory screen

# Verification

- Test movement and collision.
- Test combat and enemy state transitions.
- Test loot and chest interactions.
- Test victory, defeat, and restart.
- Measure rendering performance.
- Visually inspect the game when possible.
- Build, test, and self-review.

Implement a playable vertical slice first.
```

### 2. Integrate Existing Assets

```markdown
Use the threejs-game-development skill.

Integrate my existing procedural voxel assets into the game.

# Tasks

- Discover all available asset factories.
- Inspect their configuration and animation APIs.
- Replace placeholder player and enemy meshes.
- Connect player movement to warrior animations.
- Connect enemy AI to goblin animations.
- Integrate trees, rocks, and buildings.
- Use existing collision metadata.
- Verify resource ownership and cleanup.

# Constraints

- Do not regenerate existing assets.
- Preserve public asset APIs.
- Preserve existing gameplay behavior.
- Do not introduce a competing asset system.

Build, test, visually verify, and self-review.
```

### 3. Implement a Third-Person Player Controller

```markdown
Use the threejs-game-development skill.

Implement a third-person player controller.

# Requirements

- WASD movement relative to the camera.
- Smooth acceleration and deceleration.
- Smooth character rotation.
- Mouse-controlled camera.
- Sprint and dodge.
- Ground detection.
- Collision with trees, rocks, and buildings.
- Camera collision.
- Frame-rate-independent movement.

# Animation

Integrate the existing warrior asset.

- Idle
- Walk
- Run
- Dodge
- Hit
- Death

Inspect available animations before mapping states.

# Verification

- Test movement at different frame rates.
- Test diagonal movement speed.
- Test collision with world geometry.
- Test dodge and animation transitions.
- Verify input is cleared when focus is lost.

Implement, test, and self-review.
```

### 4. Implement a Melee Combat System

```markdown
Use the threejs-game-development skill.

Implement a melee combat system for my voxel action RPG.

# Requirements

- Three-hit attack combo.
- Stamina consumption.
- Attack anticipation, impact, and recovery.
- Hitboxes and hurtboxes.
- Dodge invulnerability.
- Hitstop and knockback.
- Damage feedback.
- Enemy stagger.
- Integrate existing character animations.

# Invariants

- A single attack cannot damage the same target twice.
- Dead entities cannot attack.
- Health cannot become negative.
- Attacks cannot bypass required recovery.
- Invulnerable entities cannot receive normal damage.

# Verification

- Add unit tests for combat timing.
- Test overlapping hitboxes.
- Test interrupted attacks.
- Test death during combat.
- Test frame-rate independence.

Implement, test, and self-review.
```

### 5. Implement Enemy AI

```markdown
Use the threejs-game-development skill.

Implement forest goblin enemy AI using an explicit
state machine.

# States

- Idle
- Patrol
- Chase
- Attack
- Recover
- Return
- Dead

# Requirements

- Use the existing goblin asset.
- Detect the player within a configurable radius.
- Chase the player while the target is valid.
- Attack only within attack range.
- Respect attack cooldowns.
- Return to the spawn area when the player escapes.
- Prevent enemies from attacking dead players.
- Make death a terminal state.
- Avoid unnecessary per-frame allocations.

# Performance

Support 100 simultaneously active enemies.

# Verification

- Test every valid state transition.
- Test invalid transitions.
- Test target loss during an attack.
- Test death during recovery.
- Measure AI update time.

Implement, test, measure, and self-review.
```

### 6. Generate a Procedural Forest

```markdown
Use the threejs-game-development skill.

Build a deterministic procedural forest level using
my existing voxel assets.

# World

- 500 trees
- 200 rocks
- 10 treasure chests
- 20 enemy spawn points
- One player spawn
- One cottage
- One boss arena

# Requirements

- Configurable world dimensions.
- Deterministic seed.
- Terrain-aware placement.
- Prevent invalid overlapping placements.
- Keep spawn points accessible.
- Preserve existing asset appearance.
- Use spatial partitioning where appropriate.
- Batch or instance repeated static assets.

# Verification

- Identical seeds reproduce identical placement.
- Spawn points are valid.
- Assets remain within world boundaries.
- Measure generation time.
- Measure draw calls and frame time.

Implement, test, and self-review.
```

### 7. Implement an Interactive Treasure Chest

```markdown
Use the threejs-game-development skill.

Integrate the existing treasure chest asset into gameplay.

# Requirements

- Detect player proximity.
- Display an interaction prompt.
- Press E to open.
- Play the existing opening animation.
- Generate rewards from a configurable loot table.
- Prevent duplicate rewards.
- Persist the opened state.
- Update the player's inventory.
- Display reward feedback.

# Verification

- Test interaction outside the allowed range.
- Test repeated interaction.
- Test inventory updates.
- Test opened-state persistence.
- Test game restart.

Implement, test, and self-review.
```

### 8. Implement a Giant Stone Golem Boss

```markdown
Use the threejs-game-development skill.

Implement a complete stone golem boss encounter.

# Existing Assets

- Giant stone golem
- Iron Vanguard warrior
- Forest environment
- Treasure chest

# Boss Mechanics

- Idle and player detection.
- Chase and reposition.
- Heavy melee attack.
- Ground slam with an area of effect.
- Clearly telegraphed attacks.
- Recovery windows.
- Phase two below 50% health.
- Death and victory rewards.

# UI

- Boss health bar.
- Attack telegraph indicators.
- Victory screen.

# Requirements

- Integrate existing boss animations.
- Use explicit attack timing.
- Prevent duplicate damage per attack.
- Allow the player to dodge telegraphed attacks.
- Reset the encounter on restart.

# Verification

- Test phase transitions.
- Test attack timing.
- Test dodge invulnerability.
- Test boss death and victory.
- Test encounter restart.

Implement, test, visually verify, and self-review.
```

### 9. Implement a Diablo-Style Controller

```markdown
Use the threejs-game-development skill.

Implement an isometric action RPG controller.

# Camera

- Isometric perspective.
- Smooth player following.
- Mouse wheel zoom.
- Configurable camera distance.
- Prevent camera obstruction.

# Controls

- Right click to move.
- Left click to attack.
- Shift to hold position.
- Q to use a health potion.

# Requirements

- Raycast mouse input onto the world.
- Move toward valid ground positions.
- Avoid world obstacles.
- Rotate toward the movement or attack target.
- Integrate existing character animations.
- Show a movement destination indicator.

# Verification

- Test invalid movement destinations.
- Test obstacle collision.
- Test movement cancellation.
- Test camera behavior.
- Test animation transitions.

Implement, test, and self-review.
```

### 10. Implement Inventory and Equipment

```markdown
Use the threejs-game-development skill.

Implement an inventory and equipment system.

# Items

- Health potion
- Gold
- Sword
- Shield
- Helmet
- Armor

# Requirements

- Configurable item definitions.
- Inventory capacity.
- Stackable consumables.
- Equipment slots.
- Equip and unequip actions.
- Apply equipment stat modifiers.
- Consume health potions.
- Inventory UI.
- Persist inventory state.

# Existing Assets

Reuse existing item models and inventory icons
when available.

# Verification

- Test stack limits.
- Test inventory capacity.
- Test equipment replacement.
- Test stat modifier removal.
- Test consumable use.
- Test save and load.

Implement, test, and self-review.
```

### 11. Implement Save and Load

```markdown
Use the threejs-game-development skill.

Implement a local save and load system.

# Save Data

- Player position.
- Player health.
- Player progression.
- Inventory and equipment.
- Gold.
- World generation seed.
- Opened treasure chests.
- Defeated bosses.

# Requirements

- Use the existing persistence system if available.
- Otherwise, use browser-local persistence.
- Include a save format version.
- Validate loaded data.
- Handle corrupted or missing saves.
- Support new game and continue game.
- Avoid saving transient rendering objects.

# Verification

- Test save and load round trips.
- Test missing saves.
- Test corrupted data.
- Test unsupported save versions.
- Test world state restoration.

Implement, test, and self-review.
```

### 12. Build a Game HUD

```markdown
Use the threejs-game-development skill.

Implement a responsive HUD for my voxel action RPG.

# HUD

- Player health bar.
- Stamina bar.
- Boss health bar.
- Gold counter.
- Potion count.
- Ability cooldowns.
- Interaction prompts.
- Damage numbers.
- Objective tracker.

# Requirements

- Use HTML and CSS overlays.
- Match the existing voxel art direction.
- Keep the gameplay area readable.
- Avoid unnecessary DOM updates.
- Synchronize UI with authoritative game state.
- Support different viewport sizes.

# Verification

- Test health and stamina updates.
- Test cooldown display.
- Test interaction prompts.
- Test viewport resizing.
- Visually inspect the HUD when possible.

Implement, test, and self-review.
```

### 13. Optimize Game Performance

```markdown
Use the threejs-game-development skill.

Optimize my existing Three.js game.

# Target Workload

- 100 visible enemies.
- 1,000 environment assets.
- 60 FPS on the target hardware.

# Measure the Baseline

- Frame time.
- Draw calls.
- Triangle count.
- Animation update time.
- AI update time.
- Collision processing time.
- Geometry and texture counts.
- Memory growth.

# Optimization Candidates

- InstancedMesh.
- Geometry and material sharing.
- Spatial partitioning.
- Frustum culling.
- Level of detail.
- Object pooling.
- Distance-based AI updates.
- Reduced shadow cost.
- Reduced per-frame allocations.

# Constraints

- Preserve gameplay behavior.
- Preserve visual quality.
- Optimize measured bottlenecks.
- Do not introduce unnecessary complexity.

# Verification

- Compare before and after using the same workload.
- Report actual measurements.
- Run regression tests.
- Identify remaining bottlenecks.

Implement, measure, and self-review.
```

### 14. Fix a Gameplay Bug

```markdown
Use the threejs-game-development skill.

# Bug

The player occasionally passes through rocks when
dodging at high speed.

# Tasks

1. Reproduce the bug.
2. Identify the root cause.
3. Add a regression test.
4. Fix collision handling.
5. Verify normal movement remains correct.
6. Test different frame rates and movement speeds.
7. Check for tunneling and invalid player positions.
8. Self-review the implementation.

Prove the fix empirically.
```

### 15. Implement End-to-End Gameplay Tests

```markdown
Use the threejs-game-development skill.

Implement end-to-end tests for the playable game.

# Scenarios

- Start a new game.
- Move the player.
- Encounter a goblin.
- Attack and defeat the goblin.
- Collect its loot.
- Open a treasure chest.
- Use a health potion.
- Pause and resume.
- Defeat the boss.
- Reach the victory screen.
- Restart the game.

# Requirements

- Reuse existing browser test infrastructure.
- Prefer deterministic seeds.
- Avoid arbitrary sleep delays.
- Assert observable gameplay outcomes.
- Keep tests independent.
- Verify restart does not duplicate game loops
  or event listeners.

Run the tests and report the actual results.
```

### 16. Improve Game Feel

```markdown
Use the threejs-game-development skill.

Improve the game feel of my existing action RPG.

# Combat Feedback

- Attack anticipation.
- Hitstop.
- Impact frames.
- Camera shake.
- Damage numbers.
- Enemy stagger.
- Knockback.
- Dodge feedback.

# Movement Feedback

- Smooth acceleration.
- Responsive rotation.
- Landing feedback.
- Sprint feedback.

# Constraints

- Keep effects configurable.
- Preserve input responsiveness.
- Avoid excessive visual noise.
- Respect reduced-motion preferences.
- Do not change combat balance unintentionally.

Measure performance and visually verify the result.
```

## Quick Prompts

Once the game architecture is established, use shorter prompts for everyday development.

### New Game

```text
Use threejs-game-development to build a playable
voxel action RPG using all existing game assets.
```

### Player Movement

```text
Use threejs-game-development to implement a smooth
third-person controller with sprint and dodge.
```

### Camera

```text
Use threejs-game-development to implement an
isometric camera with smooth follow and zoom.
```

### Combat

```text
Use threejs-game-development to implement a
three-hit melee combo using existing animations.
```

### Enemy AI

```text
Use threejs-game-development to implement a
state-machine-based goblin enemy.
```

### World Generation

```text
Use threejs-game-development to generate a
deterministic forest using existing voxel assets.
```

### Interaction

```text
Use threejs-game-development to integrate
interactive doors and treasure chests.
```

### Inventory

```text
Use threejs-game-development to implement
stackable items and equipment slots.
```

### Boss Encounter

```text
Use threejs-game-development to implement a
two-phase stone golem boss encounter.
```

### Bug Fix

```text
Use threejs-game-development to reproduce and fix
the player collision bug. Add a regression test.
```

### Performance

```text
Use threejs-game-development to measure and optimize
rendering for 100 enemies and 1,000 environment assets.
```

### Self-Review

```text
Use threejs-game-development to review the entire
game, identify gameplay bugs, fix them, and verify
the fixes empirically.
```

## Recommended Development Sequence

Build the game in small, playable increments rather than implementing every system at once.

| Phase | Focus | Deliverable |
|---|---|---|
| 1 | Asset integration | Render existing assets in a playable scene |
| 2 | Player controller | Movement, camera, input, and collision |
| 3 | Combat | Attacks, health, stamina, and damage |
| 4 | Enemy AI | Enemies that detect, chase, and attack |
| 5 | World generation | Forest, structures, and spawn points |
| 6 | Interaction | Chests, doors, pickups, and loot |
| 7 | Inventory | Items, equipment, and consumables |
| 8 | Boss encounter | Boss mechanics and victory condition |
| 9 | Game lifecycle | Menus, pause, save, load, and restart |
| 10 | Polish | Game feel, UI, testing, and optimization |

Each phase should leave the game in a working, playable state.

## Suggested Project Structure

The agent should adapt this structure to the existing project rather than imposing it unnecessarily.

```text
src/
├── main.ts
├── game/
│   ├── Game.ts
│   ├── GameLoop.ts
│   ├── GameState.ts
│   └── GameConfig.ts
├── assets/
│   ├── AssetRegistry.ts
│   ├── characters/
│   ├── environment/
│   ├── objects/
│   └── items/
├── entities/
│   ├── Player.ts
│   ├── Goblin.ts
│   └── StoneGolem.ts
├── systems/
│   ├── InputSystem.ts
│   ├── MovementSystem.ts
│   ├── CollisionSystem.ts
│   ├── AnimationSystem.ts
│   ├── CombatSystem.ts
│   ├── EnemySystem.ts
│   ├── InteractionSystem.ts
│   └── InventorySystem.ts
├── world/
│   ├── World.ts
│   ├── WorldGenerator.ts
│   └── SpawnManager.ts
├── camera/
│   └── CameraController.ts
├── persistence/
│   └── SaveManager.ts
├── ui/
│   ├── HUD.ts
│   ├── MainMenu.ts
│   └── PauseMenu.ts
└── tests/
```

## Asset Integration Contract

The game development skill should inspect the actual asset API before integrating it.

Assets created by `procedural-voxel-assets` may expose an interface similar to:

```typescript
import type { Group } from "three";

export interface GameAsset {
  root: Group;
  update(deltaTime: number): void;
  dispose(): void;
}

export interface AnimatedAsset extends GameAsset {
  playAnimation(name: string): void;
}
```

Example integration:

```typescript
const warrior = createWarrior({
  height: 2,
  armorColor: 0x64748b,
  scarfColor: 0xb91c1c,
});

scene.add(warrior.root);

warrior.playAnimation("idle");

// Inside the game loop:
warrior.update(deltaTime);

// When removing the entity:
scene.remove(warrior.root);
warrior.dispose();
```

This is an illustrative API. Use the actual factory signatures, animation names, and resource ownership rules in the project.

## Best Practices

- Reuse existing assets before creating new ones.
- Implement gameplay before building elaborate infrastructure.
- Keep simulation separate from rendering.
- Use delta-time-based movement.
- Use fixed simulation timesteps where appropriate.
- Use explicit state machines for complex behavior.
- Keep collision geometry separate from visual geometry.
- Use deterministic seeds for procedural worlds.
- Test gameplay invariants and invalid state transitions.
- Add regression tests for every reproducible bug.
- Measure performance before and after optimization.
- Verify gameplay end to end when browser automation is available.
- Inspect the rendered game visually when possible.
- Never claim tests or visual checks passed without performing them.
- Work as a single agent from investigation through self-review.

## Completion Checklist

- [ ] Requested gameplay is implemented.
- [ ] Existing assets are integrated correctly.
- [ ] Player controls work.
- [ ] Animation states are synchronized with gameplay.
- [ ] Collision and interaction behavior are correct.
- [ ] Game lifecycle and restart work.
- [ ] Build and type-check commands pass.
- [ ] Relevant automated tests pass.
- [ ] Visual verification is completed when available.
- [ ] Performance is measured under a representative workload.
- [ ] Discovered issues are fixed.
- [ ] Remaining limitations are documented.

## Recommended Starting Prompt

If you already have your procedural voxel assets, start with this prompt:

```markdown
Use the threejs-game-development skill.

Build a playable voxel action RPG using my existing
Three.js procedural assets.

Inspect the project and discover all available assets.
Do not recreate assets that already exist.

Start with a playable vertical slice containing:

- One playable warrior.
- One forest level.
- Third-person movement and camera.
- One goblin enemy.
- Melee combat.
- Health and stamina.
- One interactive treasure chest.
- Loot collection.
- Victory and defeat conditions.
- Pause and restart.

Reuse existing asset factories, animations, and
collision metadata.

Keep the architecture simple and extensible.

Implement the game, run the available tests,
visually verify it when possible, measure performance,
and self-review.

Do not stop at a plan.
```