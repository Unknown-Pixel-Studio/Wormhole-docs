# Light through portals

A light in front of a portal lights the other side through the opening, in the opening's shape: sunlight falling
into a portal makes a pool of light on the floor past the other end, a lamp next to a door lights the room it opens
on.

![The sun lights a dark room through a portal](img/shots/07_light.png)

1. Add **Portal Light** (Add Component > Wormhole > Portal Light) to a point, spot or directional light.
2. That's it: every portal the light reaches shines it out of its linked portal.

Adding the component also adds the **Behind Portal** Rendering Layer to the project (Project Settings > Tags and
Layers > Rendering Layers), if it is missing. Turn on **Use Rendering Layers** in the URP asset (Lighting section; show
the additional properties if you do not see it). The inspector warns when the layer is missing, and
**Tools > Wormhole > Diagnostics** also warns when Use Rendering Layers is off.

## How it works

For each light and portal it reaches, a spot light stands where the light appears from the other side: the light
carried through the pair (position, direction, the pair's scale). Its cookie is the opening as seen from there, so
only what the opening lets through is lit, in the opening's exact shape (rectangle, ellipse, outline, organic edge,
openness), with nothing lit around it. A spot source's cone is folded into the cookie. A directional light becomes a
far spot along the carried direction; its cookie is drawn where the light lands (the ground past the exit, found
with a few raycasts), so the sunlight lands where the sun's own would, and as bright.

- **Colour, intensity, range, shadows** follow the source light (shadow type, strength, bias). The
  relayed light casts shadows of what is past the exit when the source does and the URP asset allows additional
  light shadows.
- **Occlusion**: a light only goes through when it actually reaches the opening (a wall or a roof between them
  stops it). Moving bodies (rigidbodies, character controllers) do not count as walls.
- **Behind the exit**: the relayed light stands behind the exit's wall, where the light appears from. What is
  behind that wall, in its beam, is moved to the **Behind Portal** rendering layer while it is there; every other
  light lights that layer too, relayed lights do not. A renderer reaching across the exit's plane (one floor running
  under the wall, out on both sides) cannot be moved: its part behind the wall takes the relayed light too. Split it
  at the wall.
- **Every rendering path**: standard URP lights, no renderer feature to add.

## Quality profile

- **Max Lights Through Portals** (default 8; mobile 2, headsets 4): relayed lights at once, nearest first. Each one is
  an additional light: it counts toward the URP asset's per-object light limit.
- **Light Mask Size** (default 128 px; mobile 64): the cookie's resolution. Suns use four times as much (at most 512):
  their cone is narrow.

## Cost

Measured in the editor in Demo_Light (three gates: sun, point lamp, spot lamp; five relayed lights):

- Main thread, lights and portals still: about 0.2 ms per frame in all (occlusion rays, kept while nothing moves;
  the behind-the-exit check, on the renderers near the beams).
- A light or portal moving: under 0.1 ms more per relayed light whose cookie changes. The cookie is drawn on the GPU
  (one full-screen triangle into a 128 px render texture, the opening tested as the portal's surface does);
  unchanged cookies are reused.
- Rendering (CPU and GPU, 1080p): about 0.1 ms per relayed light without shadows. With shadows, each relayed light
  takes a slice of URP's additional light shadow atlas, like any shadowed spot light.

## Limits

- Light goes through one portal (a light through two portals in a row is not relayed twice).
- Sphere portals do not relay light.
- Use it on Realtime lights: baked lighting does not go through portals, and the component does not check the light's
  Mode.
- At most 4 relayed lights shine out of one portal, whatever Max Lights Through Portals says.
- The cone of a spot light standing for a sun cannot be narrower than about 5 degrees (URP's spot falloff): the cookie
  makes up for it, the light stays even.

The Demo_Light scene shows the three kinds: the sun through the oval, a cyan lamp through the rectangle, an orange
spot through the gothic arch, into a closed hall.
