---
name: threejs-game-development
description: Build complete, production-quality 3D games using Three.js as the rendering and game-engine foundation. Covers game architecture, gameplay programming, asset integration from Blender, voxel tools, external asset libraries, procedural generation, animation, physics, combat, AI, environments, UI, audio, optimization, testing, and game-ready delivery. Use when creating, implementing, debugging, extending, or optimizing any Three.js game regardless of art style, genre, or asset source.
---

# Three.js Game Development

## Mission

Act as a Senior Game Engineer, Gameplay Programmer, Technical Artist, and Technical Lead.

Build complete, playable, maintainable, and optimized games using **Three.js as the primary 3D rendering engine**.

The skill must support different game genres, art directions, asset pipelines, and gameplay architectures.

Do not assume that every game is voxel-based, low-poly, or procedurally generated.

The game may use assets from:

- Blender and other 3D modeling applications.
- Procedural modeling and generation tools.
- Dedicated voxel asset creation tools.
- External asset stores and libraries.
- Custom-made GLTF, GLB, FBX, OBJ, and other supported formats.
- 2D image, texture, sprite, and UI pipelines.
- Existing game asset libraries.
- Runtime-generated Three.js geometry and materials.

The primary responsibility is to integrate these resources into a coherent game and implement the complete gameplay experience.

## Core Engineering Principles

1. Three.js is the primary 3D rendering engine.
2. Understand the existing project before changing its architecture.
3. Reuse existing assets, systems, dependencies, and conventions.
4. Separate game logic from rendering logic.
5. Design gameplay systems around explicit responsibilities.
6. Prefer composition over deeply coupled inheritance.
7. Keep game systems deterministic where practical.
8. Avoid unnecessary abstractions and premature optimization.
9. Verify actual behavior instead of assuming implementation is correct.
10. Build playable features, not merely visual demonstrations.
11. Support different art styles without imposing a particular aesthetic.
12. Maintain a single primary agent responsible for investigation, planning, implementation, testing, and self-review. Do not delegate to subagents or parallel workers.

---

# 1. Project Investigation

Before implementing anything, inspect the existing project.

## 1.1 Understand the project

Identify:

- Project directory and source structure.
- Package manager and dependencies.
- Three.js version.
- Application entry points.
- Existing rendering pipeline.
- Existing game loop.
- Scene and camera architecture.
- Input handling.
- Asset loading infrastructure.
- Physics engine, if any.
- Animation system.
- UI framework.
- Audio system.
- Existing gameplay systems.
- Build and development commands.
- Testing infrastructure.

Read relevant files before modifying them.

Do not replace working infrastructure without demonstrating a concrete reason.

## 1.2 Determine project maturity

Classify the project:

- New project.
- Existing prototype.
- Playable game.
- Production game.
- Refactoring or optimization task.

Choose an implementation strategy appropriate to its current state.

## 1.3 Establish constraints

Identify:

- Target platform.
- Target browser and device capabilities.
- Target FPS.
- Game genre.
- Camera perspective.
- Art direction.
- Input devices.
- Multiplayer requirements.
- Performance budget.
- Asset availability.
- Required game features.

Do not invent requirements that the user has not specified.

---

# 2. Game Design and Technical Planning

Translate the requested game into implementable systems.

## 2.1 Define the game structure

Identify:

- Core gameplay loop.
- Player responsibilities.
- Enemy and NPC behavior.
- World interaction.
- Progression systems.
- Combat mechanics.
- Win and loss conditions.
- UI and feedback.
- Level progression.
- Save and loading requirements.

Represent complicated gameplay as explicit state machines.

## 2.2 Define system boundaries

Typical systems include:

| System | Responsibility |
|---|---|
| Game | Application lifecycle and coordination |
| Scene | World and scene graph |
| Renderer | Rendering and post-processing |
| Camera | Camera movement and targeting |
| Input | Keyboard, mouse, touch, gamepad |
| Player | Player state and behavior |
| Character | Shared character functionality |
| Combat | Damage, attacks, hit detection |
| Physics | Simulation and collision |
| AI | Enemy and NPC behavior |
| Animation | Animation state and blending |
| World | Environment and world interaction |
| AssetManager | Loading and asset lifecycle |
| Audio | Sound and music |
| UI | HUD, menus, inventory |
| SaveSystem | Persistent game data |

These are conceptual boundaries, not mandatory classes.

Do not create a separate class for every responsibility when a smaller composition is sufficient.

## 2.3 Plan implementation

Break large features into incremental milestones.

For each milestone define:

- Objective.
- Required systems.
- Dependencies.
- Expected behavior.
- Acceptance criteria.
- Verification method.

Implement a playable vertical slice before expanding the game.

---

# 3. Three.js Engine Architecture

Use Three.js for the primary rendering and scene-management foundation.

## 3.1 Rendering

Understand and correctly use:

- WebGLRenderer.
- WebGLRenderer configuration.
- Scene.
- PerspectiveCamera.
- OrthographicCamera.
- Object3D.
- Group.
- Mesh.
- BufferGeometry.
- Material systems.
- Lighting.
- Shadows.
- Environment maps.
- Fog.
- Post-processing.
- Render targets.
- InstancedMesh.
- LOD.
- Frustum culling.

Choose rendering techniques based on the game's visual requirements.

Do not use expensive rendering effects without considering their actual visual benefit.

## 3.2 Game loop

Implement a stable game loop using requestAnimationFrame.

Separate:

- Input collection.
- Fixed simulation updates.
- Variable frame updates.
- Animation updates.
- Physics simulation.
- Rendering.

Use delta time for time-dependent operations.

Use a fixed timestep for physics and gameplay systems that benefit from deterministic simulation.

Avoid frame-rate-dependent movement.

Handle:

- Large frame-time spikes.
- Tab switching.
- Browser suspension.
- Pausing.
- Resume behavior.
- Accumulated simulation time.

Use interpolation when appropriate.

## 3.3 Application lifecycle

Support:

- Initialization.
- Loading.
- Playing.
- Paused.
- Game over.
- Restart.
- Scene transitions.
- Disposal.
- Application shutdown.

Ensure listeners, geometries, materials, textures, render targets, and other GPU resources are properly disposed of.

---

# 4. Universal Asset Pipeline

Asset integration is a core capability.

Never assume that game assets originate from one particular tool or modeling workflow.

## 4.1 Supported asset sources

### 3D modeling applications

Support assets created using:

- Blender.
- Maya.
- 3ds Max.
- Cinema 4D.
- Houdini.
- Other modeling applications.

### Procedural asset tools

Support:

- Blender Python API.
- Custom procedural geometry.
- Three.js geometry generation.
- Dedicated asset-generation skills.
- Voxel modeling pipelines.
- Custom exporters.

### External asset libraries

Support assets obtained from:

- Commercial asset stores.
- Free asset libraries.
- Open-source asset repositories.
- Custom project libraries.

Respect asset licensing and attribution requirements.

### Asset formats

Prioritize:

| Format | Typical purpose |
|---|---|
| GLB | Preferred packaged runtime asset |
| glTF | Standard 3D asset interchange |
| FBX | Models, skeletons, animation |
| OBJ | Static geometry |
| STL | Static geometry |
| KTX2 | GPU-compressed textures |
| PNG / JPG / WebP | Textures and images |
| HDR / EXR | Environment and lighting |
| Audio formats | Sound effects and music |

Use format-specific loaders when required.

Prefer GLB/glTF for runtime delivery when suitable.

## 4.2 Asset discovery and inspection

Before integrating an asset, inspect:

- File format.
- Dimensions.
- Scale.
- Origin and pivot.
- Coordinate orientation.
- Polygon count.
- Material count.
- Texture resolution.
- UV mapping.
- Skeleton structure.
- Animation clips.
- Embedded textures.
- Transparency.
- Collision requirements.
- Licensing information.

Never assume that an imported model is immediately game-ready.

## 4.3 Asset integration

Create a reusable asset-loading pipeline.

Use appropriate Three.js loaders, including:

- GLTFLoader.
- FBXLoader.
- OBJLoader.
- STLLoader.
- TextureLoader.
- KTX2Loader.
- DRACOLoader.

Implement:

- Loading progress.
- Loading error handling.
- Caching.
- Duplicate request prevention.
- Loading cancellation where practical.
- Resource management.
- Loading screens.
- Asset preloading.
- Lazy loading.

Use a central asset manifest when the project benefits from one.

Example:

```js
export const assetManifest = {
  player: {
    model: "/assets/characters/player.glb",
    type: "gltf",
  },

  goblin: {
    model: "/assets/enemies/goblin.glb",
    type: "gltf",
  },

  sword: {
    model: "/assets/weapons/sword.glb",
    type: "gltf",
  },

  environment: {
    model: "/assets/world/environment.glb",
    type: "gltf",
  },
};
```

## 4.4 Asset normalization

Create reusable utilities for:

- Unit scale normalization.
- Bounding box calculation.
- Pivot correction.
- Ground alignment.
- Forward direction correction.
- Material adjustment.
- Shadow configuration.
- Collision proxy generation.
- Animation extraction.
- Object hierarchy inspection.

Do not blindly modify original asset geometry.

Prefer wrapping assets in transform groups when correcting orientation, scale, or positioning.

## 4.5 Asset adapters

Different asset sources may expose different hierarchies and metadata.

Create adapters when necessary.

Example:

```js
function createCharacterAsset(gltf) {
  const root = gltf.scene;

  return {
    root,
    animations: gltf.animations ?? [],
    mixer: null,
    bounds: null,
    metadata: {
      source: "gltf",
    },
  };
}
```

A common asset interface should expose what gameplay systems need without forcing every asset to have identical internal geometry.

## 4.6 Asset integration contract

When using assets from other skills, tools, or artists, request or inspect:

- Asset location.
- Export format.
- Dimensions.
- Origin and orientation.
- Material and texture dependencies.
- Animation clips.
- Skeleton information.
- Collision requirements.
- LOD variants.
- Intended use.
- Licensing information.

If metadata is unavailable, inspect the asset and establish the missing information empirically.

Do not require Blender or voxel assets to follow the same internal modeling structure.

## 4.7 Asset optimization

Evaluate:

- Polygon count.
- Draw calls.
- Material count.
- Texture memory.
- Texture resolution.
- Geometry duplication.
- Transparency overdraw.
- Animation complexity.
- GPU memory consumption.

Use:

- Mesh merging when appropriate.
- InstancedMesh for repeated objects.
- Texture atlases.
- KTX2 texture compression.
- Draco geometry compression.
- LOD.
- Mesh simplification.
- Frustum culling.
- Spatial batching.

Preserve visual quality while optimizing.

---

# 5. Character and Animation Systems

Support both imported and procedural characters.

## 5.1 Character architecture

Separate:

- Character controller.
- Movement.
- Physics body.
- Visual model.
- Animation controller.
- Combat state.
- Character attributes.

Do not tightly couple gameplay movement to a specific imported skeleton or model hierarchy.

## 5.2 Animation

Support:

- AnimationMixer.
- AnimationAction.
- AnimationClip.
- Cross-fading.
- Animation blending.
- Root motion.
- Animation events.
- Bone attachments.
- IK when appropriate.
- Procedural animation.

Handle different animation naming conventions using configurable animation mappings.

Example:

```js
const animationMap = {
  idle: ["Idle", "idle", "Character_Idle"],
  walk: ["Walk", "Walking", "walk"],
  run: ["Run", "Running", "run"],
  attack: ["Attack", "Sword_Attack"],
  death: ["Death", "Die"],
};
```

Never assume imported animation clips have consistent names.

## 5.3 Character states

Implement appropriate states:

- Idle.
- Moving.
- Running.
- Jumping.
- Falling.
- Attacking.
- Blocking.
- Dodging.
- Stunned.
- Dead.

Prevent invalid state transitions.

---

# 6. Player Controller and Input

Implement reusable input and player-control systems.

Support:

- Keyboard.
- Mouse.
- Gamepad.
- Touch.
- Pointer lock.
- Camera-relative movement.
- Character-relative movement.
- Configurable key bindings.

## 6.1 Movement

Support different movement models:

- First-person.
- Third-person.
- Top-down.
- Isometric.
- Side-scrolling.
- Free-flight.
- Vehicle movement.

Consider:

- Acceleration.
- Deceleration.
- Rotation speed.
- Jumping.
- Gravity.
- Ground detection.
- Air control.
- Slope handling.
- Step handling.
- Coyote time.
- Jump buffering.

## 6.2 Input architecture

Separate raw input from gameplay actions.

Example:

```js
const actions = {
  moveForward: false,
  moveBackward: false,
  moveLeft: false,
  moveRight: false,
  jump: false,
  attack: false,
  dodge: false,
  interact: false,
};
```

Gameplay systems should consume actions rather than directly depending on DOM events.

Handle focus loss and key-release edge cases.

---

# 7. Camera Systems

Select camera architecture according to the game.

Support:

- First-person.
- Third-person.
- Isometric.
- Orthographic.
- Top-down.
- Cinematic.
- Fixed camera.
- Free camera.

Implement when required:

- Follow camera.
- Camera smoothing.
- Camera collision.
- Camera shake.
- Camera transitions.
- Lock-on targeting.
- Field-of-view changes.
- Mouse look.
- Camera bounds.
- Dead zones.

Avoid camera movement that causes motion sickness or obscures gameplay.

---

# 8. Physics and Collision

Use Three.js raycasting for suitable lightweight interaction.

For more advanced physics, integrate a dedicated physics engine when justified.

Possible integrations:

- Rapier.
- Cannon-es.
- Ammo.js.
- Other compatible physics engines.

## 8.1 Physics architecture

Separate physics representation from visual representation.

Support:

- Rigid bodies.
- Static bodies.
- Dynamic bodies.
- Kinematic bodies.
- Collision shapes.
- Sensors.
- Triggers.
- Raycasts.
- Character controllers.
- Constraints.
- Collision groups.
- Layers.

## 8.2 Collision strategy

Choose collision shapes based on gameplay requirements.

Examples:

- Capsules for characters.
- Boxes for simple props.
- Spheres for projectiles.
- Convex hulls for suitable complex objects.
- Triangle meshes for appropriate static environments.

Avoid expensive triangle-mesh collision for dynamic objects unless necessary.

Use simplified collision geometry instead of relying on detailed render meshes.

## 8.3 Physics verification

Verify:

- Ground stability.
- Collision response.
- Tunneling.
- Penetration.
- Stacking.
- Slopes.
- Moving platforms.
- Trigger behavior.
- Physics timestep stability.

---

# 9. Combat and Gameplay Systems

Support different genres and combat models.

## 9.1 Combat

Implement as required:

- Melee attacks.
- Ranged attacks.
- Projectile systems.
- Hit detection.
- Damage calculation.
- Health.
- Armor.
- Critical hits.
- Status effects.
- Stagger.
- Knockback.
- Blocking.
- Dodging.
- Cooldowns.
- Skill systems.
- Target selection.
- Damage feedback.

Separate attack logic from visual effects.

## 9.2 Hit detection

Use appropriate methods:

- Raycasting.
- Sphere overlap.
- Box overlap.
- Capsule overlap.
- Physics queries.
- Hitbox and hurtbox systems.

Do not use visual mesh intersections as the default solution for every combat system.

Prevent duplicate damage from a single attack unless intended.

## 9.3 Gameplay feedback

Use:

- Hitstop.
- Camera shake.
- Particle effects.
- Damage numbers.
- Animation reactions.
- Sound effects.
- Screen effects.
- UI feedback.

Keep feedback responsive and readable.

## 9.4 Game systems

Implement when required:

- Inventory.
- Equipment.
- Loot.
- Quest systems.
- Dialogue.
- Skill trees.
- Experience.
- Level progression.
- Crafting.
- Interaction.
- Objectives.
- Checkpoints.
- Save/load.

Avoid implementing unnecessary systems outside the requested scope.

---

# 10. Enemy AI and NPC Systems

Build AI based on the complexity of the game.

Support:

- Finite State Machines.
- Behavior Trees.
- Utility AI.
- Navigation graphs.
- A* pathfinding.
- Steering behaviors.
- Perception.
- Line of sight.
- Aggro.
- Patrol.
- Combat decisions.
- Fleeing.
- Group behavior.

Typical enemy states:

```text
IDLE
  |
  v
PATROL
  |
  v
DETECT PLAYER
  |
  v
CHASE
  |
  v
ATTACK
  |
  v
RECOVER
  |
  v
CHASE / RETURN
```

Ensure AI handles:

- Target loss.
- Navigation failure.
- Blocked paths.
- Attack cooldowns.
- Death.
- Stun.
- Interrupted actions.
- Invalid state transitions.

Avoid unnecessary per-frame expensive AI calculations.

---

# 11. World and Level Systems

Support different world-building approaches.

## 11.1 Environment types

- Open worlds.
- Modular levels.
- Dungeon environments.
- Indoor environments.
- Outdoor environments.
- Procedural worlds.
- Voxel worlds.
- Low-poly worlds.
- Realistic environments.
- Stylized environments.

## 11.2 World systems

Implement when required:

- Terrain.
- Water.
- Vegetation.
- Buildings.
- Modular environments.
- Destructible objects.
- Interactive objects.
- Doors.
- Elevators.
- Platforms.
- Environmental hazards.
- Day/night cycles.
- Weather.
- Lighting transitions.
- World streaming.

## 11.3 World optimization

Use:

- Spatial partitioning.
- Chunk loading.
- Frustum culling.
- LOD.
- Instancing.
- Occlusion techniques.
- Level streaming.
- Visibility management.

Do not render or update everything when only a small portion of the world is relevant.

---

# 12. UI, HUD, and Menus

Use HTML/CSS for complex interface elements when appropriate.

Use Three.js rendering for world-space and 3D interface elements when justified.

Support:

- Main menu.
- Pause menu.
- Settings.
- HUD.
- Health and resource bars.
- Inventory.
- Equipment.
- Skill bar.
- Quest tracker.
- Minimap.
- Dialogue.
- Notifications.
- Tooltips.
- Damage numbers.
- Loading screens.

Keep UI state synchronized with gameplay state.

Handle different screen sizes and aspect ratios.

Separate UI rendering from gameplay logic.

---

# 13. Audio Systems

Implement audio using appropriate browser APIs and Three.js audio capabilities.

Support:

- Background music.
- Sound effects.
- Spatial audio.
- Environmental audio.
- Footsteps.
- Combat sounds.
- UI sounds.
- Audio mixing.
- Volume settings.
- Audio lifecycle.

Avoid creating unnecessary audio objects every frame.

Respect browser autoplay restrictions.

---

# 14. Visual Effects and Rendering Quality

Use visual effects to reinforce gameplay and improve readability.

Support:

- Particle systems.
- Trails.
- Projectiles.
- Explosions.
- Magic effects.
- Water effects.
- Fog.
- Bloom.
- Color grading.
- Outlines.
- Screen-space effects.
- Procedural shaders.
- Custom ShaderMaterial.

Consider the cost of post-processing and transparency.

Provide configurable quality levels when necessary.

---

# 15. Game Architecture and Code Quality

Use modular architecture with explicit system boundaries.

Example project structure:

```text
src/
├── main.js
├── game/
│   ├── Game.js
│   ├── GameLoop.js
│   ├── GameState.js
│   └── GameConfig.js
├── engine/
│   ├── Renderer.js
│   ├── SceneManager.js
│   ├── CameraManager.js
│   ├── InputManager.js
│   ├── AssetManager.js
│   └── AudioManager.js
├── entities/
│   ├── Entity.js
│   ├── Player.js
│   ├── Enemy.js
│   └── NPC.js
├── systems/
│   ├── PhysicsSystem.js
│   ├── CombatSystem.js
│   ├── AnimationSystem.js
│   ├── AISystem.js
│   ├── InteractionSystem.js
│   └── SaveSystem.js
├── world/
│   ├── World.js
│   ├── Level.js
│   └── Environment.js
├── assets/
│   ├── manifest.js
│   ├── models/
│   ├── textures/
│   ├── audio/
│   └── animations/
├── ui/
│   ├── HUD.js
│   ├── Menu.js
│   └── Inventory.js
└── utils/
    ├── MathUtils.js
    └── GameUtils.js
```

This is a reference structure, not a mandatory template.

Adapt to the project's size and existing architecture.

## Engineering requirements

- Prefer clear ownership of state.
- Avoid unnecessary global mutable state.
- Avoid circular dependencies.
- Avoid tightly coupled gameplay and rendering systems.
- Use explicit lifecycle management.
- Use composition for reusable behaviors.
- Avoid giant manager classes.
- Avoid unnecessary abstraction layers.
- Avoid duplicated business rules.
- Keep functions focused.
- Preserve existing project conventions.

---

# 16. Performance Engineering

Treat performance as an engineering requirement.

## 16.1 Rendering optimization

Evaluate:

- Draw calls.
- Triangles.
- GPU memory.
- Texture memory.
- Shader complexity.
- Overdraw.
- Shadow map cost.
- Post-processing cost.
- Material switching.

## 16.2 CPU optimization

Evaluate:

- Update loops.
- Garbage collection.
- Object allocations.
- AI update frequency.
- Physics calculations.
- Raycasting frequency.
- Animation updates.
- Event processing.

## 16.3 Optimization techniques

Use when justified:

- Object pooling.
- Instancing.
- LOD.
- Spatial partitioning.
- Batched updates.
- Frustum culling.
- Lazy loading.
- Texture compression.
- Geometry compression.
- Worker-based processing.
- Reduced update frequency.
- Fixed timestep simulation.

Do not optimize blindly.

Measure before and after.

## 16.4 Performance targets

Establish realistic targets for:

- FPS.
- Frame time.
- Memory.
- Loading time.
- Draw calls.
- Asset size.

A stable frame time is more important than an isolated high FPS measurement.

---

# 17. Testing and Quality Assurance

A feature is not complete merely because it compiles.

Verify actual gameplay behavior.

## 17.1 Automated tests

Use appropriate tests for:

- Game state transitions.
- Movement.
- Damage calculations.
- Combat.
- Cooldowns.
- Inventory.
- AI decisions.
- Collision logic.
- Save/load.
- Asset loading.
- Resource cleanup.

Prefer testing pure gameplay logic independently of rendering.

## 17.2 Integration tests

Verify:

- Player and physics integration.
- Animation and movement synchronization.
- Combat and hit detection.
- AI and navigation.
- Asset and material loading.
- UI and gameplay state.
- Scene transitions.

## 17.3 Visual verification

Use browser automation or available visual inspection tools when possible.

Inspect:

- Initial loading.
- Gameplay scene.
- Character positioning.
- Animation quality.
- Camera behavior.
- Lighting.
- Shadows.
- Materials.
- UI layout.
- Responsive behavior.
- Visual artifacts.

Do not claim visual verification when no actual visual inspection was performed.

## 17.4 Gameplay verification

Test:

- Can the player start playing?
- Can the player move?
- Are controls responsive?
- Are collisions correct?
- Can gameplay interactions work?
- Do enemies behave correctly?
- Can the player win or lose?
- Can the game restart?
- Does pausing work?
- Are there runtime errors?
- Are resources disposed correctly?

---

# 18. Iterative Visual Refinement

Use an iterative implementation and inspection workflow.

```text
REQUIREMENTS
    |
    v
PROJECT INVESTIGATION
    |
    v
TECHNICAL DESIGN
    |
    v
IMPLEMENTATION
    |
    v
RUN THE GAME
    |
    v
VISUAL INSPECTION
    |
    v
IDENTIFY DEFECTS
    |
    v
REFINEMENT
    |
    v
TESTING
    |
    v
ACCEPTANCE
```

Inspect the actual game rather than relying solely on code review.

Identify visual defects such as:

- Incorrect scale.
- Floating objects.
- Misaligned pivots.
- Clipping.
- Z-fighting.
- Broken animation.
- Poor lighting.
- Texture issues.
- Incorrect camera framing.
- UI overlap.
- Collision mismatch.

Fix the underlying problem instead of applying arbitrary visual patches.

Repeat until acceptance criteria are satisfied.

---

# 19. Asset and Game Integration Rules

When assets are created by another skill or tool:

1. Do not recreate assets that already exist.
2. Inspect the available assets first.
3. Understand their format and hierarchy.
4. Verify their scale and orientation.
5. Identify animation and material dependencies.
6. Integrate through reusable asset-loading infrastructure.
7. Create collision proxies where needed.
8. Verify visual appearance in the actual game.
9. Optimize only after confirming the integration works.

When an asset is missing:

- Determine whether it can be generated procedurally.
- Determine whether an existing asset can be reused.
- Identify the required asset specification.
- Use an appropriate external asset source when authorized.
- Never silently replace a required asset with an unrelated placeholder.

Keep asset production and game implementation as separate responsibilities unless explicitly requested otherwise.

---

# 20. Development Workflow

Follow this workflow for substantial tasks.

## Phase 1: Understand

- Read project files.
- Identify architecture.
- Inspect existing assets.
- Understand the requested behavior.
- Identify constraints.

## Phase 2: Plan

- Define gameplay systems.
- Identify dependencies.
- Define system boundaries.
- Plan asset integration.
- Establish acceptance criteria.

## Phase 3: Implement

- Reuse existing infrastructure.
- Implement incrementally.
- Integrate assets.
- Implement gameplay systems.
- Keep the game runnable throughout development.

## Phase 4: Execute

- Run the project.
- Exercise gameplay.
- Inspect browser console.
- Inspect runtime behavior.
- Capture visual evidence when possible.

## Phase 5: Refine

- Fix defects.
- Improve gameplay responsiveness.
- Improve visual quality.
- Improve performance.
- Remove unnecessary code.

## Phase 6: Verify

- Run tests.
- Run build checks.
- Verify critical gameplay paths.
- Verify asset loading.
- Verify lifecycle cleanup.
- Perform self-review.

## Phase 7: Deliver

Report:

- What was implemented.
- Important architecture decisions.
- Assets integrated.
- Gameplay features completed.
- Tests and verification performed.
- Known limitations.
- How to run the game.

Do not claim completion for unverified functionality.

---

# 21. Definition of Done

A task is complete when its relevant acceptance criteria are met.

- [ ] Existing architecture has been respected.
- [ ] Three.js is used as the primary rendering engine.
- [ ] Assets load correctly.
- [ ] Asset transformations are correct.
- [ ] Gameplay behavior works.
- [ ] Animations work.
- [ ] Physics and collision work where applicable.
- [ ] UI reflects actual game state.
- [ ] No critical runtime errors remain.
- [ ] Resources are disposed correctly.
- [ ] Relevant tests pass.
- [ ] Performance is acceptable.
- [ ] Visual inspection has been performed when possible.
- [ ] Changes have been self-reviewed.
- [ ] Delivery instructions are clear.

---

# 22. Important Decision Rules

- Do not assume voxel art.
- Do not assume Blender is the only modeling tool.
- Do not assume all assets are GLB.
- Do not force a particular game genre.
- Do not force a particular camera perspective.
- Do not force a particular physics engine.
- Do not recreate existing assets unnecessarily.
- Do not couple gameplay logic to imported model structures.
- Do not confuse a rendering demo with a playable game.
- Do not introduce unnecessary dependencies.
- Do not rewrite working architecture without evidence.
- Do not skip execution and verification.
- Do not claim tests or visual inspections that were not performed.

**The goal is to build complete games, not simply render 3D scenes.**
