# Sprite animation

## Plan the motion
Identify action, direction, duration, loop behavior and gameplay events. Sketch key poses first: anticipation, action, contact and recovery as appropriate. Use a stable ground anchor and consistent volume. Timing is in milliseconds; distinguish playback speed from frame count.

## Production
Use consistent frame dimensions and pivot. Add in-betweens where motion needs them; use holds and spacing for weight. Keep feet planted during contact and avoid unintended jitter. For loops, inspect the last-to-first transition. Keep effects separate when useful.

## Validation
Preview at intended speed and scale, then frame-step. Verify frame order, durations, directional consistency and no clipping. Export a sheet plus metadata or individual frames according to the project. Document event frames (e.g. impact) without assuming the engine's event system.
