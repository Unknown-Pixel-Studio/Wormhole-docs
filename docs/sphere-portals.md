# Bigger on the inside: sphere portals

A sphere portal is a ball you look into and walk into. Its inside is the inside of another sphere, which can stand in
the middle of a space much larger than the ball: a 3 m sphere in a meadow that holds a 24 m hall.

![A whole world inside a snow globe](img/shots/05_sphere.png)

## Set up

1. Add a **Portal** where the ball stands, set **Form** to **Sphere** and **Size.x** to the diameter. Untick
   **Cast Shadows** if it stands in the open.
2. Add a second **Portal** with Form **Sphere** and the same diameter in the middle of the large space: the far end.
   Its floor should be at the same height relative to the centre as the floor around the first ball, so the floor
   seen through the ball meets the ground around it.
3. Set the first portal's **Linked Portal** to the far end only. Leave the far end unlinked: it is a place, not
   drawn and not entered.
4. Give the large space its own way out, for example a door portal pair that comes out next to the ball.

Travellers enter when their probe (the camera, for players) crosses the sphere from outside; they keep their pose
relative to the centre. A ball of a different transform scale from the far end scales what enters, as with
[scale portals](scale-portals.md).

## What to know

- **Clipping of the view.** The view through the ball draws only what is inside the far sphere, or seen through it:
  geometry between the viewer and the far sphere is discarded per pixel, so objects right beside the far sphere
  never show at the ball's edge. Shadows, SSAO and the other screen-space effects stay those of the regular view.
  This needs the Wormhole clip in the shaders of what stands near the far sphere: URP Lit and Unlit materials are
  converted for the view automatically, the Wormhole sliced shaders and URP Lit terrains clip as they are. Your
  own shaders can clip too, see below. When geometry in
  front of the far sphere uses another shader, that view falls back to the plane touching the far sphere on the viewer's side (geometry beside the
  sphere, nearer than it, can then show at the ball's edge). **Oblique Clipping** on the far end forces the
  fallback.
- **Your own shaders.** In a Shader Graph, add a **Custom Function** node: Type *File*, Source
  `Packages/com.unknownpixel.wormhole/Shaders/ShaderGraph/WormholeClipNode.hlsl`, Name `WormholeClip`, input
  `PositionWS` (Vector3, from a Position node in World space), output `Mask` (Float). Multiply Alpha by Mask, with Alpha
  Clipping on and a threshold of 0.5. A hand-written shader calls `WormholeClip` and `WormholeSphereClip` from
  Wormhole.hlsl. Either way, declare a Float property whose reference is `_WormholeClipping`.
- **Objects crossing the surface** are cut by the sphere: the part still outside stays in place, the part inside
  shows in the far space (a copy cut by the far sphere), before and after the object's centre crosses. Bodies get a
  ghost in the far space while they cross: what the part inside hits there (the floor, other bodies) pushes the
  body back, scaled as with [scale portals](scale-portals.md).
- **Edge Width** and **Edge Color** draw a rim light around the ball's silhouette.
- Spheres have no wall colliders and no static collider copies: the ghost carries the contacts of the far space.
- The far sphere's surface is not a portal from the inside: walking out of the far sphere leads into the rest of the
  large space. Looking from right at the ball's surface along it, what is outside the ball changes from the
  outside world to the large space when you enter: the inside is bigger than the outside.
- The validator reports a far end that links back (it would be drawn and entered too) and a sphere linked to a flat
  portal.

The Demo_BiggerInside scene shows the setup: the ball in the meadow, the hall, and the door back out.
