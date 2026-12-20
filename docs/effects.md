# Lasers, trails and particles through portals

Three components and one query keep effects continuous through portals. They work with flat portals of any shape,
scale portals and sphere portals.

![Lasers and sound through portals](img/shots/06_effects_sound.png)

## Rays: PortalRaycast

`PortalRaycast.Raycast` is `Physics.Raycast` through portals. It is for lasers, line of sight, bullets and AI
perception.

```csharp
using System.Collections.Generic;
using UnityEngine;
using UnknownPixel.Wormhole;

var pieces = new List<PortalRaySegment>();
if (PortalRaycast.Raycast(eye.position, eye.forward, 50f, out PortalRayHit hit, pieces))
{
    Debug.Log($"{hit.Collider.name} at {hit.Point}, through {hit.Portals} portal(s), {hit.Distance:0.0} m away");
}
```

- A ray enters a portal where it crosses the opening as drawn: its shape and openness count, and only the front side
  enters. Sphere portals are entered from outside.
- It goes on from the linked portal, up to `maxPortals` times (8 by default).
- `PortalRayHit` gives the physics hit, the end point, the direction in the last space, the number of portals and the
  scale of the last space.
- Lengths are in metres of the space the ray starts in. Beyond a portal twice as large, the rest of the ray is twice
  as long.
- `segments` gets the straight pieces of the path. Each piece names the portal it enters (`Through`), or null for the
  last one.

## Portal Laser

**Portal Laser** casts a beam along the object's forward axis each frame and draws it. Give it a **LineRenderer** for
the first piece; copies of it draw the pieces beyond portals. Their width follows the scale of each space.
`HitSomething` is raised for each frame the beam hits a collider. `Hit` and `Segments` hold the last cast.

## Portal Trails

Add **Portal Trails** to a traveller that has TrailRenderers. Without it, the trail draws a long line across the level
from the entry to the exit. With it, the trail is cut at the portal: the part behind stays at the entry, ends on the
opening and fades out, and the trail starts again from the exit.

- Put each trail on a child object with no collider or other renderer. The child is left behind and replaced by a copy,
  so the part behind fades exactly as it would have.
- A trail on the traveller's own object is copied instead. The copy fades over the trail's whole **Time**.

## Portal Particles

Add **Portal Particles** to a ParticleSystem that simulates in **World** space. A particle whose last step went
through an opening, or into a sphere portal, comes out of the linked portal. Its position, velocity, 3D rotation and
size are mapped through.

- **Portals** limits the portals it checks. Empty means every enabled portal.
- `Crossings` counts the particles sent through.
- The script maps only the particle's own velocity. Speed added by modules (Velocity over Lifetime, Noise, Force) is
  not turned with it.
- Particles collide before they are sent through. With the **Collision** module on World, leave the walls that
  portals are cut into out of its collision layers, or particles bounce off the wall behind the opening.
- The crossing test runs as a Burst job on the worker threads: about 0.9 ms per frame for 8,000 particles and four
  portals on a desktop CPU limited to four cores, against about 30 ms for the same test on the main thread.

## Demo

`Demo_Effects` shows each effect twice: through a pair of gates, and into a sphere portal whose inside is a hall far
away. A laser lights a target beyond each portal, a shuttle leaves a trail through it, and a fountain throws sparks
into it.
