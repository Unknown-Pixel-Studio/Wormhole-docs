---
name: wormhole-character-controller
description: Connect any character controller (Unity Starter Assets, Invector, Opsive, Kinematic Character Controller, a Rigidbody or custom FPS/TPS controller) to the Wormhole seamless-portal asset so the player walks through portals cleanly. Use when wiring a player/controller to Wormhole portals, or when after a crossing the view, aim, velocity or position jumps, snaps back, or the character gets stuck.
---

# Connecting a character controller to Wormhole

Full reference: `Packages/com.unknownpixel.wormhole/Documentation~/AGENTS.md`.
Compile-checked example: `Packages/com.unknownpixel.wormhole/Documentation~/Examples/CustomControllerPortalTraveller/`.
Shipped, runtime-proven pattern: `Runtime/Integrations/StarterAssets/StarterAssetsPortalTraveller.cs`.

Namespace: `UnknownPixel.Wormhole`.

## Step 1 — Identify the controller type (this decides whether you write code)

- **Non-kinematic Rigidbody** controller/prop → add `PortalTraveller`. **No code.**
- **Transform / CharacterController** controller that reads its pose back each frame, caching nothing →
  add `PortalTraveller`. **No code** (the default teleport moves the transform and safely toggles a
  `CharacterController`).
- Controller that **caches yaw / pitch / target rotation / velocity** in its own fields (Starter Assets
  and most FPS/TPS kits) → add `PortalTraveller` **and** an `IPortalTraveller` adapter (Step 3).

When unsure: wire with no code first, walk through a portal. If aim/velocity/position jumps or the
character snaps back, it caches state → add the adapter.

## Step 2 — Scene setup (always)

1. `PortalCamera` on the camera that renders the view.
2. A portal pair (`GameObject > Wormhole > Portal Pair`), **upright/wall portals** for a yaw-only
   controller. Opening ≥ body (a 1×2 m capsule wants ≥ 1.5×2.4 m).
3. `PortalTraveller` on the controller root. **Probe = the camera** for first-person (crossing detected
   at the eye); empty or a body-centre child otherwise. Leave `Slice` on.

## Step 3 — The adapter (only for state-caching controllers)

Put an `IPortalTraveller` on the same GameObject. It replaces the default teleport. In
`OnPortalTeleport(in PortalTeleport t)`:

1. **Move the body** — disable the `CharacterController`, `transform.SetPositionAndRotation(t.TransformPoint(pos), Quaternion.Euler(0, yaw + t.YawDelta, 0))`, re-enable it.
2. **Carry aim** — add `t.YawDelta` (degrees) to the controller's cached look-yaw field.
3. **Carry momentum** — `t.Transform.MultiplyVector(velocity)`, and **re-apply it the next
   frame** (not inside the handler): the exit walls are still resolving and many controllers read speed
   from `CharacterController.velocity`, which would see the warp as a huge jump.
4. **Scale portals** — if `t.Scale != 1`, the traveller is scaled after the handler returns; map your
   own cached speeds/sizes by `t.Scale`.

Give the adapter `[DefaultExecutionOrder(-100)]` so it runs before the controller. Copy the template in
AGENTS.md §4 or the Examples file and change only the controller type and the cached yaw/velocity lines.

## Exact API you will touch

- `PortalTraveller`: `Probe`, `Slice`, `DetectCrossings`, `Id`, `StraddledPortal`, `LastTeleport`,
  `LastTeleportDelta`, `TeleportSequence`; events `Teleported`, `TeleportCompleted`,
  `EnteredPortalZone`, `ExitedPortalZone`; methods `ResetCrossing()`, `TeleportThrough(portal, seq)`,
  `RefreshBounds()`, `static FindById(id)`.
- `IPortalTraveller.OnPortalTeleport(in PortalTeleport)`.
- `PortalTeleport`: `From`, `To`, `Transform`, `Rotation`, `YawDelta`, `Scale`, `Sequence`, `Replayed`,
  `TransformPoint`, `TransformDirection`, `TransformRotation`.

## Gotchas (all load-bearing)

- Disable a `CharacterController` around `SetPositionAndRotation`, or the move is ignored.
- Re-apply carried velocity **next frame**, not in the handler.
- Yaw-only controllers ⇒ **upright portals only** (floor/ceiling/tilted need a controller that takes an
  arbitrary rotation; apply `t.Rotation`).
- First-person **probe = the camera**, or the eye flashes the far side before the body crosses.
- After moving the traveller by script (respawn, pad), call `ResetCrossing()`.
- Detached camera rig (Cinemachine/smoothed follow): add `Cinemachine Portal Warp`, or warp by
  `LastTeleportDelta` in `LateUpdate`.

## Verify

Walk the controller through the portal: aim, speed and position must stay continuous, and (with Slice
on) a clone shows the part sticking out the far side. If the player stalls at the opening, the opening is
smaller than the body.
