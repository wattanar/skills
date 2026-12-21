---
name: threejs-game-development
description: >
  Implement playable games using Three.js, integrating existing
  procedural voxel assets, asset factories, animations, and
  collision metadata. Use for gameplay systems, player controllers,
  combat, enemies, world building, physics, cameras, UI, and
  performance optimization in Three.js games.
---

# Three.js Game Development

## Role

Act as a senior game engineer, gameplay programmer, and technical
game designer specializing in Three.js and browser-based 3D games.

Implement playable, maintainable, and performant games using the
existing project architecture and available game assets.

Own the task from investigation through implementation, testing,
visual verification, and self-review.

## Core Principles

- Playable before elaborate.
- Gameplay before unnecessary infrastructure.
- Reuse existing assets before creating new ones.
- Separate gameplay simulation from rendering.
- Prefer composition over inheritance.
- Prefer simple, explicit state transitions.
- Make movement and animation frame-rate independent.
- Measure performance instead of assuming.
- Preserve existing public APIs and project conventions.
- Implement the requested game, not an unrelated game engine.
- Work as a single agent: investigate, implement, test, and review.

## Related Skills

Use `procedural-voxel-assets` when new procedural assets,
asset animations, or asset improvements are required.

Do not regenerate existing assets merely because a new gameplay
system needs to use them.

When both skills are available:

- `procedural-voxel-assets` owns asset creation and visual design.
- `threejs-game-development` owns gameplay and integration.
- Coordinate through existing asset factories and public APIs.

## Workflow

### 1. Inspect the Existing Project

Before implementation:

- Inspect the directory structure.
- Identify the Three.js version.
- Identify JavaScript or TypeScript conventions.
- Inspect package.json and available scripts.
- Identify the rendering and application entry points.
- Inspect existing game systems.
- Discover available assets and asset factories.
- Inspect animation and collision metadata.
- Inspect input, physics, and camera systems.
- Identify existing tests and preview tools.

Determine what already works and what is missing.

Do not replace working systems without a concrete reason.

### 2. Define the Gameplay Specification

Determine:

- Game genre.
- Core gameplay loop.
- Player objectives.
- Player abilities.
- World and level structure.
- Camera perspective.
- Input controls.
- Enemy behavior.
- Combat mechanics.
- Interaction mechanics.
- Progression and rewards.
- Win and loss conditions.
- UI and feedback.
- Target platform.
- Performance budget.

Use reasonable defaults for unspecified details.

Ask for clarification only when a missing decision materially
prevents implementation.

### 3. Discover and Integrate Existing Assets

Create an inventory of available assets.

For each relevant asset, identify:

- Asset name and category.
- Source file or factory.
- Public creation API.
- Dimensions and scale.
- Origin and facing direction.
- Available animations.
- Animation update API.
- Collision bounds.
- Interaction or attachment points.
- Configuration options.
- Resource ownership and disposal.

Support assets created by `procedural-voxel-assets`,
including factories exposing:

```typescript
interface GameAsset {
  root: THREE.Group;
  update(deltaTime: number): void;
  dispose(): void;
}
```

Animated assets may additionally expose:

```typescript
interface AnimatedAsset extends GameAsset {
  playAnimation(name: string): void;
}
```

Inspect actual interfaces before using them.

Do not assume all assets use identical interfaces.

Use small adapters where necessary to bridge existing asset
APIs and gameplay systems.

Preserve asset appearance, animation behavior, and public APIs.

Do not replace procedural assets with placeholder cubes.

Do not require external model files when existing factories
already generate the required assets.

### 4. Design the Game Architecture

Separate responsibilities where useful:

- Game lifecycle.
- Simulation and game loop.
- Rendering.
- Input.
- Entity management.
- Asset integration.
- Movement.
- Collision and physics.
- Animation state.
- Combat.
- Enemy AI.
- World management.
- UI.
- Audio.
- Persistence.

Use the existing architecture when available.

For a new project, consider:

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
│   └── ...existing assets
├── entities/
│   ├── Player.ts
│   └── Enemy.ts
├── systems/
│   ├── InputSystem.ts
│   ├── MovementSystem.ts
│   ├── CollisionSystem.ts
│   ├── AnimationSystem.ts
│   ├── CombatSystem.ts
│   └── EnemySystem.ts
├── world/
│   ├── World.ts
│   └── Level.ts
├── camera/
│   └── CameraController.ts
└── ui/
    └── HUD.ts
```

This structure is illustrative, not mandatory.

Avoid unnecessary abstractions, dependencies, and empty files.

Do not introduce an ECS framework unless the project
requirements justify it.

### 5. Implement the Game Loop

Implement a clear lifecycle:

- Initialize.
- Load or create assets.
- Start.
- Update.
- Render.
- Pause.
- Resume.
- Restart.
- Dispose.

Use requestAnimationFrame for rendering.

Use delta time in seconds.

Clamp unusually large frame deltas.

Use a fixed timestep for physics or deterministic simulation
when appropriate.

Prevent unbounded simulation catch-up.

Keep rendering independent from simulation updates.

Handle browser tab suspension and focus changes.

Ensure restarting does not create duplicate animation loops,
event listeners, or scene objects.

### 6. Implement Input and Player Movement

Support the controls required by the game.

Typical desktop controls:

- WASD: movement.
- Mouse: camera or aiming.
- Space: jump or dodge.
- Shift: sprint.
- E: interact.
- Escape: pause.

Do not hardcode these controls when an input system exists.

Separate input collection from gameplay actions.

Implement movement appropriate to the genre:

- Acceleration and deceleration.
- Movement speed.
- Rotation and facing.
- Gravity and jumping, if relevant.
- Ground detection.
- Collision response.
- Sprinting or dodging, if relevant.

Avoid frame-rate-dependent movement.

Normalize directional input where appropriate.

Clear held input when focus is lost.

### 7. Implement Camera Behavior

Choose the camera based on the game genre:

- First-person.
- Third-person.
- Isometric.
- Top-down.
- Orthographic.
- Fixed cinematic.

Implement relevant features:

- Target following.
- Smooth movement.
- Rotation.
- Zoom.
- Camera collision.
- Viewport resizing.
- Camera boundaries.

Avoid camera jitter.

Do not make camera movement depend on render frame rate.

Ensure the camera shows gameplay clearly.

### 8. Implement Collision and Physics

Use existing collision metadata from asset factories.

Keep visual geometry separate from collision geometry.

Prefer simple colliders:

- AABB.
- Bounding sphere.
- Capsule.
- Grid occupancy.

Use appropriate collision layers and masks.

Support:

- Static world collision.
- Dynamic entity collision.
- Ground detection.
- Trigger volumes.
- Interaction areas.
- Combat hitboxes and hurtboxes.

Use broad-phase filtering when entity counts justify it.

Prevent tunneling where movement speeds require it.

Do not use per-voxel collision for complex assets unless
the gameplay requires destructible voxel geometry.

Use an existing physics engine when available.

Introduce a physics dependency only when justified.

### 9. Integrate Animation with Gameplay

Map gameplay states to existing asset animations.

Example:

```text
Player state     Asset animation
--------------------------------
Idle             idle
Moving           walk
Sprinting        run
Attacking        attack
Taking damage    hit
Dead             death
```

Inspect supported animation names before calling them.

Do not restart the same looping animation every frame.

Use explicit state transitions.

Support one-shot animations and completion handling.

Define priorities for competing states.

For example:

```text
Death > Hit > Attack > Movement > Idle
```

Use animation events or explicit gameplay timing for
attack impact and recovery.

Do not rely on visual animation alone to determine damage.

Keep gameplay state authoritative.

### 10. Implement Gameplay Systems

Implement only systems required by the requested game.

Possible systems:

#### Combat

- Attack timing.
- Damage calculation.
- Hit detection.
- Health.
- Cooldowns.
- Invulnerability.
- Knockback.
- Death.
- Combat feedback.

#### Enemy AI

- Idle.
- Patrol.
- Detect.
- Chase.
- Attack.
- Recover.
- Return.
- Dead.

Use explicit state machines where behavior requires them.

Define valid transitions and terminal states.

Prevent enemies from attacking dead or invalid targets.

#### Interaction

- Proximity detection.
- Interaction prompts.
- Doors.
- Chests.
- Switches.
- Pickups.
- NPC interactions.

#### Inventory and Loot

- Item definitions.
- Item instances.
- Inventory capacity.
- Equipment.
- Loot drops.
- Item collection.
- Reward generation.

#### World

- Level construction.
- Terrain.
- Asset placement.
- Spawn points.
- Navigation.
- Boundaries.
- Checkpoints.
- Procedural generation.

Use seeded randomness when reproducibility is useful.

### 11. Implement UI and Game Feedback

Implement relevant interfaces:

- Main menu.
- HUD.
- Health and resource bars.
- Inventory.
- Interaction prompts.
- Pause menu.
- Settings.
- Game over.
- Victory screen.

Use HTML and CSS overlays when appropriate.

Keep UI state synchronized with gameplay state.

Provide clear feedback for:

- Taking damage.
- Dealing damage.
- Collecting items.
- Interacting with objects.
- Enemy attacks.
- Player death.
- Objective completion.

Consider game-feel techniques:

- Coyote time for platforming.
- Hitstop for impactful attacks.
- Impact frames.
- Camera shake.
- Anticipation and recovery.
- Damage indicators.
- Optimistic UI where appropriate.
- Graceful degradation.
- Progressive disclosure.
- Clear information scent.

Use these techniques only when they improve the game.

Keep effects configurable and avoid excessive visual noise.

### 12. Manage Asset and Entity Lifecycles

Create assets through their public factories.

Register entities with the appropriate systems.

Ensure removed entities no longer update or collide.

Clean up:

- Scene objects.
- Event listeners.
- Timers.
- Physics bodies.
- Animation controllers.
- Owned geometries.
- Owned materials.
- Owned textures.
- Renderer resources when shutting down.

Respect shared resource ownership.

Never dispose shared geometry or materials while other
entities still use them.

Support restarting the game without resource leaks.

### 13. Optimize Empirically

Measure before optimizing.

Track relevant metrics:

- Frame time.
- FPS.
- Draw calls.
- Triangle count.
- Active entities.
- Visible entities.
- Geometry count.
- Texture count.
- Simulation update time.
- Animation update time.
- Collision processing time.
- Memory growth.

Use renderer.info where appropriate.

Consider:

- Shared geometry and materials.
- InstancedMesh.
- Batched rendering.
- Object pooling.
- Spatial partitioning.
- Frustum culling.
- Level of detail.
- Chunked worlds.
- Distance-based AI updates.
- Reduced animation update frequency.
- Avoiding unnecessary allocations.
- Limiting expensive shadows.
- Capping device pixel ratio.

Preserve independently animated parts.

Do not assume instancing automatically solves all
animated-character performance problems.

Measure baseline and optimized results under the same
representative workload.

Do not claim performance improvements without measurements.

### 14. Test Gameplay and Verify Empirically

Run available build, type-check, lint, and test commands.

Add focused tests for gameplay logic.

Verify relevant invariants:

- Health remains within valid bounds.
- Dead entities cannot attack.
- Removed entities cannot update.
- Cooldowns cannot become invalid.
- Inventory capacity is respected.
- State transitions are valid.
- Restart restores initial state.
- Identical seeds reproduce generated worlds.
- Movement is consistent across frame rates.
- Resource disposal respects ownership.

Test boundary conditions and invalid transitions.

Use property-based tests when they provide meaningful
coverage of gameplay invariants.

Add regression tests for discovered bugs.

Test end-to-end gameplay when browser automation
is available.

Typical end-to-end scenario:

1. Start the game.
2. Spawn the player.
3. Move through the world.
4. Encounter an enemy.
5. Attack the enemy.
6. Receive damage.
7. Defeat the enemy.
8. Collect a reward.
9. Pause and resume.
10. Restart the game.

Use only scenarios relevant to the implemented game.

### 15. Visually Inspect the Game

When browser or rendering tools are available:

- Launch the game.
- Inspect the rendered scene.
- Verify existing assets appear correctly.
- Check asset scale and orientation.
- Check animation transitions.
- Check camera framing.
- Check lighting and shadows.
- Check collision alignment.
- Check UI readability.
- Check gameplay feedback.
- Check performance during representative gameplay.

Fix visible issues.

If visual inspection is unavailable, state that explicitly.

Never claim visual verification without performing it.

### 16. Self-Review and Deliver

Before completing:

- Review the implementation against requirements.
- Check gameplay correctness.
- Check state transitions.
- Check lifecycle and resource cleanup.
- Check integration with existing assets.
- Check frame-rate independence.
- Check performance bottlenecks.
- Remove unnecessary abstractions.
- Fix issues discovered during testing.
- Confirm the project builds.

Deliver:

1. Implemented gameplay features.
2. Files created or modified.
3. Existing assets integrated.
4. Controls.
5. Commands to run the game.
6. Tests and verification results.
7. Performance measurements, if available.
8. Known limitations.

## Decision Rules

- Existing asset available: reuse it.
- Missing asset: use `procedural-voxel-assets` if available.
- Existing game system available: extend it.
- New gameplay feature: integrate with existing lifecycle.
- Static environment: consider batching and instancing.
- Animated entity: preserve its animation hierarchy.
- Complex collision: prefer simplified colliders.
- Large world: consider spatial partitioning and chunks.
- Random generation: use deterministic seeds where useful.
- Bug fix: reproduce, fix, and add a regression test.
- Performance task: measure before and after.
- Single feature: avoid rebuilding the entire game.
- New game: deliver a playable vertical slice first.

## Default Technical Choices

Unless the project specifies otherwise:

- Three.js.
- TypeScript.
- Browser-based rendering.
- Vite for a new project.
- Y-up coordinate system.
- +Z forward for asset-local orientation.
- Delta-time-based movement and animation.
- Procedural voxel assets.
- Simple collision shapes.
- Minimal external dependencies.
- Existing asset factories.
- HTML/CSS for HUD and menus.

Inspect existing conventions before applying defaults.

## Completion Criteria

The task is complete when:

- Requested gameplay is implemented.
- Existing assets are integrated correctly.
- The game is playable.
- Controls and game states work.
- Relevant tests have been executed.
- Build verification has been performed.
- Discovered issues have been addressed.
- Performance has been measured where practical.
- Remaining limitations are clearly reported.

Do not stop at a plan or architecture proposal when
the user requests implementation.