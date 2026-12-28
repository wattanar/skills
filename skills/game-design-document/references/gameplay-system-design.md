# Gameplay System Design

For each system define purpose, ownership, entities, inputs, outputs, rules, parameters, states and transitions. Use transition tables with source, event, guard, action and destination. Include invalid transitions, simultaneous events, interruption, reset and failure recovery. Example: Reloading + switch weapon -> Idle, cancel pending ammo transfer; ammo conservation is invariant. Define timing units, event ordering and deterministic behavior where relevant. Link observable tests to each critical rule.
