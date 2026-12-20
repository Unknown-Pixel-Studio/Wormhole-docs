# Connecting any character controller to Wormhole

This is the exact, step-by-step recipe for making **any** character controller walk through Wormhole
portals seamlessly — Unity's Starter Assets, Invector, Opsive, Kinematic Character Controller, a
Rigidbody controller, or one you wrote yourself. It is written to be followed literally (by a person
or an AI agent): every type, field and method named below exists in the shipped package.

Namespace: `UnknownPixel.Wormhole`. The only script you ever add is
[`PortalTraveller`](../Runtime/PortalTraveller.cs); you implement
[`IPortalTraveller`](../Runtime/IPortalTraveller.cs) **only** when the controller keeps state of its own.

---

## 1. The one decision that decides everything

A traveller crosses when a probe point passes the portal opening. What has to happen at that instant
depends on how your controller stores its state:

| Your controller… | What to do | Code to write |
|---|---|---|
| Non-kinematic **Rigidbody** (physics props, ragdolls, a physics character) | Add `PortalTraveller`. | **None.** |
| Moves a **transform / CharacterController** and reads its pose back every frame (no cached angles) | Add `PortalTraveller`. | **None** — the default teleport moves the transform (and safely toggles a `CharacterController`). |
| Caches **yaw / pitch / target rotation / velocity** in its own fields (most FPS/TPS controllers, incl. Starter Assets, Cinemachine-driven rigs) | Add `PortalTraveller` **and** a small `IPortalTraveller` adapter. | ~30 lines (template in §4). |

If you are not sure, start with no code. Walk through a portal. If the view/aim/velocity jumps or the
character snaps back, your controller caches state → add the adapter.

---

## 2. Scene setup (always, ~1 minute)

1. **Camera that renders the view** → add **Portal Camera** (`PortalCamera`). One per rendering camera.
2. **Create a pair**: `GameObject > Wormhole > Portal Pair`, place the two portals. Keep them
   **upright (wall portals)** for any controller that only turns around the vertical axis (see §6).
3. **On the controller root** → add **Portal Traveller** (`PortalTraveller`).
   - **Probe**: the point whose crossing triggers the teleport. For a **first-person** player set it to
     the **camera** (or `PlayerCameraRoot`) so the eye never slips behind the portal. For third-person
     or non-player travellers, leave it empty (the object's own transform) or set a child at the body
     centre.
   - Leave **Slice** on to get the sliced render + a clone of the part sticking out the other side.
4. Make the opening big enough for the body: a 1 m × 2 m capsule wants an opening of **≥ 1.5 × 2.4 m**.

That is the entire setup for the two "no code" rows of the table.

---

## 3. The exact API

### `PortalTraveller` (add this component)

Inspector / properties you will use:

| Member | Type | Use |
|---|---|---|
| `Probe` | `Transform` | Point whose crossing teleports a non-physics traveller. Settable at runtime. |
| `Slice` | `bool` | Cut renderers at the portal plane and show a clone on the far side. Set before enabling. |
| `DetectCrossings` | `bool` | Default `true`. Set `false` on a **networked copy** whose pose comes from its owner; it then only moves via `TeleportThrough`. |
| `Id` | `string` | Stable id, saved with the scene. Set it from the spawn message before enabling a runtime-spawned traveller that other machines must find. |
| `StraddledPortal` | `Portal` (get) | Portal the traveller overlaps right now, else `null`. |
| `LastTeleport` | `PortalTeleport` (get) | Details of the last teleport. |
| `LastTeleportDelta` | `Vector3` (get) | Position change of the last teleport — use it to warp a detached camera rig. |
| `LastTeleportFrame` | `int` (get) | `Time.frameCount` of the last teleport (`-1` = never). |
| `TeleportSequence` | `int` (get) | Count of teleports so far. |
| `LastSpeedBefore` / `LastSpeedAfter` | `float` (get) | Rigidbody speed around the last teleport. |

Events:

```csharp
event Action<PortalTraveller, Portal, Portal> Teleported;          // (traveller, entered, exited)
event Action<PortalTraveller, PortalTeleport> TeleportCompleted;   // same, with full detail
event Action<PortalTraveller, Portal> EnteredPortalZone;           // wall of that portal now ignored
event Action<PortalTraveller, Portal> ExitedPortalZone;
```

Methods:

```csharp
void ResetCrossing();                              // call after you move the traveller by hand,
                                                   // so that move is not mistaken for a crossing
bool TeleportThrough(Portal portal, int seq = -1); // force a teleport now (networking / scripted)
void RefreshBounds();                              // re-measure after resizing the colliders by script
static PortalTraveller FindById(string id);
```

### `IPortalTraveller` (implement only when the controller caches state)

Put it on the **same GameObject** as the `PortalTraveller`. When present it **replaces** the default
teleport — you now own moving the controller (except a non-kinematic Rigidbody, already moved when it is called).

```csharp
public interface IPortalTraveller
{
    void OnPortalTeleport(in PortalTeleport teleport);
}
```

### `PortalTeleport` (the struct you are handed)

Everything you need to remap pose, aim and velocity:

| Member | Meaning |
|---|---|
| `From` / `To` | `Portal` entered / exited. |
| `Transform` | `Matrix4x4` mapping a world pose in front of `From` to in front of `To`. |
| `Rotation` | `Quaternion` the portal adds. |
| `YawDelta` | Yaw added, **in degrees** — add this to a controller's stored look-yaw. |
| `Scale` | Uniform scale through the pair (`1` unless the two portals differ in size). |
| `Sequence`, `Replayed` | Teleport number; whether it was asked for (networking) vs detected. |
| `TransformPoint(Vector3)` | Map a world position. |
| `TransformDirection(Vector3)` | Map a world direction (e.g. velocity). |
| `TransformRotation(Quaternion)` | Map a world rotation. |

---

## 4. The adapter template (copy, rename, fill the marked lines)

This is the whole pattern. It works for **any** controller that exposes (or lets you reach) a cached
**look-yaw** and a **velocity**. The lines marked `// >>>` are the only project-specific part.

```csharp
using UnityEngine;
using UnknownPixel.Wormhole;

[RequireComponent(typeof(PortalTraveller), typeof(CharacterController))]
[DefaultExecutionOrder(-100)] // run before your controller so the frame starts corrected
public sealed class MyControllerPortalTraveller : MonoBehaviour, IPortalTraveller
{
    MyController m_Controller;          // >>> your controller type
    CharacterController m_Cc;
    Vector3? m_PendingVelocity;

    void Awake()
    {
        m_Controller = GetComponent<MyController>();
        m_Cc = GetComponent<CharacterController>();
    }

    public void OnPortalTeleport(in PortalTeleport teleport)
    {
        // 1. Move the body. A CharacterController fights a direct move, so disable it around the move.
        Vector3 position = teleport.TransformPoint(transform.position);
        float yaw = transform.eulerAngles.y + teleport.YawDelta;
        bool wasEnabled = m_Cc.enabled;
        m_Cc.enabled = false;
        transform.SetPositionAndRotation(position, Quaternion.Euler(0f, yaw, 0f));
        m_Cc.enabled = wasEnabled;

        // 2. Carry the look direction: add the portal's yaw to the controller's cached angle.
        m_Controller.LookYaw += teleport.YawDelta;        // >>> your controller's cached yaw field

        // 3. Carry momentum: rotate the velocity into the exit frame, reapply next frame
        //    (so walls around the exit don't eat it, and the controller doesn't read the warp as speed).
        Vector3 v = teleport.Transform.MultiplyVector(m_Controller.Velocity); // >>> your cached velocity
        m_PendingVelocity = wasEnabled ? v : (Vector3?)null;

        // 4. Scale portals: nothing to do here. PortalTraveller scales the transform after this returns, and v is
        //    already scaled. Multiply only the other speeds or sizes you cache by teleport.Scale.
    }

    void Update()
    {
        if (m_PendingVelocity is Vector3 v && m_Cc.enabled)
        {
            Vector3 p = transform.position;        // keep the frame's travel distance, not the warp
            m_Cc.Move(v * Time.deltaTime);
            m_Cc.enabled = false; transform.position = p; m_Cc.enabled = true;
            m_Controller.Velocity = v;             // >>> your cached velocity
        }
        m_PendingVelocity = null;
    }
}
```

### If your controller does **not** use a CharacterController

Drop the `m_Cc` toggling and just `transform.SetPositionAndRotation(position, rotation)`.

- **Kinematic Rigidbody**: also set `rb.position` and `rb.rotation`.
- **Non-kinematic Rigidbody**: its pose and velocity are already mapped when `OnPortalTeleport` is called; do not
  move it or touch its velocity. Add an adapter only if the controller caches its look angle, and only add
  `teleport.YawDelta` to that angle.

### If your controller exposes no settable state

If you cannot reach its cached yaw/velocity, do **not** add an adapter. Let the default teleport move
the transform, and instead subscribe to `PortalTraveller.Teleported` to nudge whatever the controller
reads (e.g. re-sync a look target). The default teleport already handles `CharacterController`.

---

## 5. Camera rigs

- A camera **parented** under the controller moves with it for free.
- A **detached** rig (Cinemachine, a smoothed follow camera) blends across the whole level on a
  teleport. Warp it on the same frame: with Cinemachine add **Cinemachine Portal Warp** to the player;
  otherwise read `PortalTraveller.LastTeleportDelta` (or `LastTeleport.Transform`) in `LateUpdate` and
  offset the rig by it.

---

## 6. Gotchas (all load-bearing)

- **Disable a `CharacterController` around `SetPositionAndRotation`** or the move is ignored. (The template does this.)
- **Re-apply velocity the next frame**, not inside `OnPortalTeleport`: the exit walls are still being
  resolved, and many controllers derive speed from `CharacterController.velocity`, which would read the
  teleport as a huge jump. (The `m_PendingVelocity` step.)
- **Yaw-only controllers ⇒ upright portals only.** The portal's full rotation is applied to the pose,
  but a controller that stores only a yaw cannot take pitch/roll. For floor/ceiling/tilted portals use
  a controller that accepts an arbitrary rotation and apply `teleport.Rotation` to it.
- **Scale portals**: the `PortalTraveller` scales the transform by `teleport.Scale` *after* your handler
  returns, so your colliders and child cameras follow; you only have to map your own cached speeds/sizes
  by `teleport.Scale`.
- **First-person probe = the camera.** Otherwise the eye can cross before the body and flash the far side.
- **Moving the traveller by script** (respawn, teleport pad): call `ResetCrossing()` afterwards so the
  jump is not detected as a portal crossing.

---

## 7. Checklist

1. Portal Camera on the rendering camera. ✔
2. A portal pair in the scene (upright, opening ≥ body). ✔
3. Portal Traveller on the controller; Probe = camera for FPS. ✔
4. Walk through with **no** code. ✔
5. If aim/velocity/position misbehaves → add the §4 adapter, wire the lines marked `// >>>`. ✔
6. Detached camera rig → Cinemachine Portal Warp, or warp by `LastTeleportDelta`. ✔

---

## 8. Worked, shipped reference

The shipped `StarterAssetsPortalTraveller`
(`Packages/com.unknownpixel.wormhole/Runtime/Integrations/StarterAssets/StarterAssetsPortalTraveller.cs`)
follows the same pattern for Unity's First/Third Person controllers. It reaches the Starter Assets controllers' private look fields by reflection (they ship
as project assets, not a package); when you own your controller you simply assign its public fields, as
in §4.

A self-contained, compile-checked example controller and adapter live beside this file at
`Packages/com.unknownpixel.wormhole/Documentation~/Examples/CustomControllerPortalTraveller` — a minimal
first-person controller that caches its own yaw and velocity, plus the adapter that carries both
through a portal.
