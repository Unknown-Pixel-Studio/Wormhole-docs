# Placing portals at run time (portal gun)

`PortalPlacement` puts a portal where a ray hits, as a portal gun does. It works on plain walls, floors and ceilings
with no hole cut in them.


```csharp
using UnityEngine;
using UnknownPixel.Wormhole;

[SerializeField] Portal m_Blue;
[SerializeField] PortalPlacementSettings m_Settings = new PortalPlacementSettings();

void Shoot()
{
    Transform eye = Camera.main.transform;
    if (!PortalPlacement.TryShoot(m_Blue, eye.position, eye.forward, 80f, m_Settings, out PortalPlacement.Fit fit))
    {
        Debug.Log($"No portal: {fit.Failure}");   // SurfaceRefused, NoRoom or Overlaps
    }
}
```

## What it does

- **Pose.** The portal faces out of the surface and sits `Offset` (3 mm) in front of it. On walls its top points up.
  On floors and ceilings (within `Floor Angle` of horizontal) its top points away from the shooter.
- **Fit.** The whole opening, plus `Edge Margin`, must lie on flat surface. If it does not, the portal moves away from
  the edges, corners and anything standing on the surface, up to `Max Shift` from the aimed point. Surfaces made of
  several colliders work if they are flush (within `Flatness`).
- **The other portal.** The portal being placed is moved aside when it would overlap the linked one on the same surface
  (`Overlaps` when there is no room within `Max Shift`).
- **Refused surfaces.** Only layers in `Surfaces` take portals. For finer rules, set `Accepts` to your own test, for
  example `settings.Accepts = c => !c.CompareTag("NoPortal")`.
- **Placing.** The surface's colliders become the portal's **Wall Colliders**: travellers go through the surface near
  the opening. If the portal has no rim colliders, they are built (without a plate). They keep travellers from slipping
  through the surface outside the shape. The portal then opens over `Open Duration`.

To split the steps, call `PortalPlacement.Raycast`, then `TryFit` (finds the spot, moves nothing), then `Place`.

## Settings

| Setting | Default | Meaning |
| --- | --- | --- |
| Surfaces | Everything | Layers that take portals. |
| Offset | 0.003 m | Distance from the surface, so the two never flicker. |
| Edge Margin | 0.05 m | Free space kept around the opening. |
| Max Shift | 1.5 m | How far the portal may move from the aimed point to fit. |
| Flatness | 0.02 m | Largest step the opening may cover. |
| Floor Angle | 30° | Surfaces this close to horizontal are floors or ceilings. |
| Build Rim | on | Build the rim colliders when the portal has none. |
| Open Duration | 0.25 s | Opening animation once placed (0: at once). |

## Tips

- Give portals for a gun an oval shape and an edge colour. Build their rim once in the editor with **Plate** off, for
  solid walls.
- Link the pair with `Portal.Link(a, b, false)` if each portal should open on its own. With a shared shape, placing one
  replays the opening of both.
- Portals that move by script keep working: travellers near the opening take the new wall colliders.

## Demo

`Demo_PortalGun`: left click places the blue portal and right click the orange one. Dark surfaces refuse portals. The
ledge 4 m up can only be reached through portals, and crates can be dropped through floor portals.
