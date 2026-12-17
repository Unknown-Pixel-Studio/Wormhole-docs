# API reference

Public components and types. Add a component in the Inspector via **Add Component > Wormhole**, or from the **GameObject > Wormhole** and **Tools > Wormhole** menus.

## CinemachinePortalWarp

*class*

Cinemachine 3 support. Put it next to a `PortalTraveller` followed by Cinemachine cameras: when the traveller goes through a portal, the cameras tracking it are warped by the same offset, so their damping continues smoothly instead of swinging across the level. Combine with a `PortalCamera` whose follow pivot is the tracked target, so the camera is rendered through the portal until it crosses too.

## ImpossibleSpace

*class*

Root of a space built by `ImpossibleSpaces`: what kind it is and its portals. The pieces under it are plain objects: move, restyle or replace them, keeping each portal's wall colliders around its opening.

## ImpossibleSpaceKind

*enum*

The kinds of space `ImpossibleSpaces` builds.

## IPortalTraveller

*interface*

Implement on the same GameObject as a `PortalTraveller` to move a controller through a portal yourself (character controllers that keep their own look angles or velocity). When present, it replaces the default teleport. For rigidbodies the pose and velocities are already mapped when it is called.

## PortalAudioSource

*class*

Lets an AudioSource be heard through portals. For each portal near the listener whose linked portal is near the source, a copy of the source plays where the listener would see it through that portal. It is as loud as the path through the opening is short, and quieter when the opening is not between the listener and that image. When a path through a portal is shorter than the direct one, the source itself is turned down (Direct Gain): two rooms far apart but joined by a portal sound joined. Copies follow the source's clip, play state, time, volume and pitch. For one-shot sounds, call `PlayOneShot` on this component instead of the AudioSource.

## PortalCamera

*class*

Renders the portals this camera sees (add it to the main camera). For a follow camera, give the `FollowPivot` (the point it orbits, usually on the player): when the arm from the pivot to the camera passes through a portal, the camera is rendered from the other side of that portal, so the view stays seamless while the player crosses first. Gameplay code keeps reading the pose it set.

## PortalCrossing

*enum*

How travellers cross an organic (moving) outline.

## PortalLaser

*class*

A beam along this object's forward axis that goes through portals (see `PortalRaycast`), drawn with one LineRenderer per straight piece: the line given here for the first, copies of it for the pieces beyond.

## PortalLight

*class*

Makes a light shine through portals: a point or spot light in front of a portal, or a directional light falling into it, lights the other side through the opening, in the opening's shape. Each portal the light reaches adds a spot light on the other side (see the quality profile's Max Lights Through Portals). Shadows follow the source light's setting. What is behind the exit's wall stays out of the light: adding the component adds the 'Behind Portal' Rendering Layer to the project (see the documentation).

## PortalMoverLoop

*enum*

How a `PortalMover` goes along its path.

## PortalNavAgent

*class*

Takes a NavMeshAgent through portals on its path (see `PortalNavLink`): at the link, the agent walks into the opening at its own speed, goes through, and carries on to its destination on the far side. With a `PortalTraveller` on the same object, the traveller does the crossing (slicing, clone, events); without one, the agent is moved through when it reaches the opening. Other NavMesh links are crossed as Unity does by default.

## PortalNavLink

*class*

Lets AI navigation find paths through a pair of portals: a NavMesh link joins the ground in front of this portal to the ground in front of the linked one, so NavMesh.CalculatePath and NavMeshAgent paths go through the opening when it is the shorter way. Agents cross it with `PortalNavAgent`. One component per pair and agent type is enough (two for the same agent type add a single link). Upright flat portals only; the link is off while the portal is less than half open.

## PortalParticles

*class*

Sends the particles of a ParticleSystem through portals: a particle whose last step went through an opening (or into a sphere portal) comes out of the linked portal with its position, velocity, rotation and size mapped through. The system must simulate in world space. Particles collide before this runs: with the Collision module on World, keep the walls portals are cut into out of its collision layers, or the particles bounce off the wall behind the opening.

## PortalPlacementSettings

*class*

Settings of `PortalPlacement`.

## PortalRaycastHit

*struct*

A raycast hit that may have gone through portals.

## PortalRaySegment

*struct*

One straight piece of a ray that goes through portals.

## PortalRimSettings

*class*

Settings of the rim generated around a portal's shape (see `PortalRimBuilder`).

## PortalShape

*class*

Shape of a portal's opening, inside the rectangle of the portal's `Portal.Size`. The same shape drives the rendering (the surface is masked to it), the crossing tests and the rim colliders. Outlines are in normalized coordinates: -1..1 across the width and height of the opening.

## PortalTrails

*class*

Keeps the TrailRenderers of a traveller continuous through portals. Without it, a trail joins the last point before the portal to the first point after it with a long line across the level. With it, the trail is cut at the portal: the part behind stays at the entry, ending at the opening, and fades as it would have; the trail starts again from the exit. A trail on a child object keeps its exact fading (the child is left behind and replaced by a copy). A trail on the traveller's own object is copied instead, and that copy fades over the trail's whole time. Keep a trail's child free of colliders and other renderers: it is duplicated.

## PortalTraveller

*class*

Makes an object go through portals. With a non-kinematic Rigidbody it is a physics traveller: stepped with the physics, it crosses when its centre of mass passes the opening and keeps a physical presence on the exit side while it straddles a portal. Otherwise (CharacterController, kinematic or plain transform) it crosses when its `Probe` passes the opening, after Update; give the camera as probe for a first-person player. With slicing on, its renderers are cut by the portal plane and a clone shows the part that came out. Implement `IPortalTraveller` on the same object to move a controller yourself.

## StarterAssetsPortalTraveller

*class*

Integration component (see the relevant guide).

## WormholeClock

*class*

Time of the animated portal outlines, shared by every portal (so both ends of a pair move together) and by the shaders and the crossing code. Follows the scaled game time: it stops when Time.timeScale is 0 or while `Paused`, and can be set (replays, network sync). Advanced once per frame, on first use.

## WormholeDiagnostics

*class*

Read-only statistics of the Wormhole systems, for debug overlays and profiling. Per-camera rendering statistics are on `PortalCamera`.

## WormholeQualityProfile

*class*

Rendering quality of the portal views, per camera (see `PortalCamera`).

