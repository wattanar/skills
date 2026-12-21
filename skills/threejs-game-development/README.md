# Three.js Game Development

A general-purpose agent skill for building complete 3D games using **Three.js**.

This skill covers the entire game development process, from project investigation and architecture design to gameplay implementation, asset integration, physics, AI, animation, optimization, testing, and delivery.

It is not restricted to voxel games or a particular visual style.

## Features

- Three.js game architecture and rendering.
- Universal 3D asset integration.
- Blender and external modeling pipeline support.
- Procedural asset integration.
- Voxel asset integration.
- Character controllers and animation.
- Physics and collision.
- Combat and gameplay systems.
- Enemy AI and pathfinding.
- World and level development.
- Camera systems.
- UI, HUD, and menus.
- Audio and visual effects.
- Performance optimization.
- Automated and manual testing.
- Visual inspection and iterative refinement.

## Design Philosophy

Three.js is the primary game engine.

Asset creation and game implementation are separate responsibilities.

The game can use assets from any suitable source, including:

| Asset source | Integration |
|---|---|
| Blender | GLB, glTF, FBX |
| Voxel modeling tools | GLB, glTF, custom geometry |
| Procedural generation | Runtime geometry or exported models |
| Asset stores | Supported 3D formats |
| Custom modeling tools | Compatible exported formats |
| 2D tools | Textures, sprites, UI |
| Custom libraries | Existing project asset pipelines |

The skill focuses on integrating assets into functional gameplay rather than requiring a specific asset creation workflow.

## Installation

Install the skill in your agent skills directory:

```bash
mkdir -p ~/.agents/skills/threejs-game-development
```

Place the following file inside:

```text
~/.agents/skills/threejs-game-development/
└── SKILL.md
```

Your agent should be able to discover and use the skill from this directory.

## Requirements

Typical project dependencies:

- Node.js
- npm, pnpm, or yarn
- Three.js
- A supported modern browser

Optional integrations:

- Rapier for physics.
- Cannon-es for physics.
- A* pathfinding libraries.
- Post-processing libraries.
- Browser automation tools.
- External asset pipelines.

Use only dependencies that are appropriate for the project.

## Usage

### 1. Create a new game

```text
Use threejs-game-development.

Create a complete 3D action RPG using Three.js.

Requirements:
- Third-person camera.
- Player movement and combat.
- Enemy AI.
- Character animations.
- Physics and collision.
- Inventory and equipment.
- Health and stamina.
- Quest system.
- Game HUD.
- Save and load.

Use modular architecture.
Implement a playable vertical slice first.
Run the game and verify actual gameplay.
```

### 2. Build a game using Blender assets

```text
Use threejs-game-development.

Create a third-person action game using my existing Blender assets.

Asset directory:
./assets/models/

Requirements:
- Inspect the available GLB files.
- Identify character models and animation clips.
- Integrate materials and textures.
- Normalize model scale and orientation.
- Create collision proxies.
- Implement player movement and combat.
- Add enemy AI.
- Verify animations in-game.

Do not recreate existing assets.
```

### 3. Build a game using voxel assets

```text
Use threejs-game-development.

Build an isometric voxel RPG using my existing voxel assets.

Asset directory:
./assets/voxel/

Requirements:
- Integrate existing voxel characters and environments.
- Implement isometric camera controls.
- Add player movement.
- Implement enemy AI.
- Add combat and skill systems.
- Create an inventory and HUD.
- Optimize repeated voxel objects.

Reuse the existing assets instead of rebuilding them.
```

### 4. Build a realistic 3D game

```text
Use threejs-game-development.

Build a realistic third-person survival game.

Requirements:
- Realistic environment assets.
- Character animation.
- Physics-based interactions.
- Inventory.
- Survival mechanics.
- Enemy AI.
- Dynamic lighting.
- Environmental audio.

Prioritize rendering quality and stable performance.
```

### 5. Integrate external assets

```text
Use threejs-game-development.

Integrate the assets in:

./assets/external/

Inspect all available models, textures, and animations.

Requirements:
- Identify asset formats.
- Check model scale and orientation.
- Fix material and texture loading.
- Extract animation clips.
- Generate collision proxies.
- Create reusable asset-loading utilities.
- Verify everything inside the game.
```

### 6. Improve an existing game

```text
Use threejs-game-development.

Analyze the existing game architecture.

Find and fix:
- Gameplay bugs.
- Animation synchronization issues.
- Physics and collision problems.
- Asset loading bottlenecks.
- Memory leaks.
- Rendering performance problems.

Preserve working systems.
Prove fixes through relevant tests and actual gameplay verification.
```

## Recommended Development Workflow

```text
1. Project Investigation
          |
          v
2. Game Design
          |
          v
3. Architecture Planning
          |
          v
4. Asset Inspection
          |
          v
5. Asset Integration
          |
          v
6. Gameplay Implementation
          |
          v
7. Run and Inspect
          |
          v
8. Testing and Refinement
          |
          v
9. Performance Optimization
          |
          v
10. Final Delivery
```

## Suggested Project Structure

```text
my-game/
├── public/
│   └── assets/
│       ├── models/
│       ├── textures/
│       ├── animations/
│       ├── audio/
│       └── ui/
├── src/
│   ├── game/
│   ├── engine/
│   ├── entities/
│   ├── systems/
│   ├── world/
│   ├── assets/
│   ├── ui/
│   └── utils/
├── tests/
├── index.html
├── package.json
└── vite.config.js
```

Adapt the structure to project complexity.

## Asset Integration Guidelines

Prefer GLB/glTF for runtime 3D assets when suitable.

Inspect each asset before integration.

Important properties:

- Scale and dimensions.
- Origin and pivot.
- Forward direction.
- Materials.
- Textures.
- UV mapping.
- Skeleton.
- Animation clips.
- Polygon count.
- Collision requirements.

Keep gameplay systems independent of individual asset hierarchies.

For example, replacing a Blender character with a voxel character should not require rewriting the player controller or combat system.

## Recommended Technology Stack

| Responsibility | Technology |
|---|---|
| 3D engine | Three.js |
| Development server | Vite |
| 3D asset format | GLB / glTF |
| 3D asset creation | Blender |
| Physics | Rapier |
| Pathfinding | A* |
| Animation | Three.js AnimationMixer |
| UI | HTML / CSS |
| Audio | Three.js Audio |
| Testing | Vitest |
| Browser verification | Playwright |

These are recommendations, not mandatory dependencies.

## Quality Standards

Every substantial implementation should be checked for:

- Correct gameplay behavior.
- Correct asset integration.
- Animation quality.
- Collision accuracy.
- Camera behavior.
- Rendering quality.
- UI correctness.
- Performance.
- Memory management.
- Runtime errors.
- Test coverage.

Never consider a game complete simply because it compiles.

## Scope

This skill supports:

- Action RPGs.
- ARPGs.
- First-person games.
- Third-person games.
- Survival games.
- Adventure games.
- Platformers.
- Racing games.
- Strategy games.
- Simulation games.
- Sandbox games.
- Isometric games.
- Voxel games.
- Procedural games.
- Stylized and realistic 3D games.

## Important Principle

**Three.js defines the game engine. It does not define the art style or asset creation pipeline.**

The game should be able to use Blender models, voxel assets, procedural geometry, external asset libraries, and custom assets within the same project.

The ultimate objective is to create complete, playable, maintainable, and optimized games.
