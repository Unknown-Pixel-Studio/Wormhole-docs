# API reference

The public types and their members, with the summaries of the sources. Components are added from **Add Component > Wormhole**,
or from the **GameObject > Wormhole** and **Tools > Wormhole** menus.

## CinemachinePortalWarp

*class*, namespace `UnknownPixel.Wormhole.Integrations`

Cinemachine 3 support. Put it next to a `PortalTraveller` followed by Cinemachine cameras: when the traveller goes through a portal, the cameras tracking it are warped by the same offset, so their damping continues smoothly instead of swinging across the level. Combine with a `PortalCamera` whose follow pivot is the tracked target, so the camera is rendered through the portal until it crosses too.

## ImpossibleSpace

*class*, namespace `UnknownPixel.Wormhole`

Root of a space built by `ImpossibleSpaces`: what kind it is and its portals. The pieces under it are plain objects: move, restyle or replace them, keeping each portal's wall colliders around its opening.

- `Kind`
- `Portals`: The space's portals: the one you walk into from the space's origin side first.

## ImpossibleSpaceKind

*enum*, namespace `UnknownPixel.Wormhole`

The kinds of space `ImpossibleSpaces` builds.

- `BiggerOnTheInside`: A small hut whose door opens into a large room.
- `LoopingCorridor`: A corridor whose far end leads back to its start, forever.
- `OverlappingRooms`: Two rooms in the same place, behind two doors of one hallway.

## ImpossibleSpaceOptions

*class*, namespace `UnknownPixel.Wormhole`

Sizes and materials of the spaces `ImpossibleSpaces` builds.

- `Floor`: Floors. Empty: the Walls material.
- `Walls`: Walls, roofs and ceilings. Empty: the render pipeline's default material.
- `Accent`: Walls of the second place (the large room, the second of two overlapping rooms). Empty: Walls.
- `DoorSize`: Width and height of doors, in metres.
- `OuterSize`: Bigger on the inside: the hut's width, height and depth.
- `InnerSize`: Bigger on the inside: the room's width, height and depth.
- `CorridorSize`: Looping corridor: length, height and width.
- `RoomSize`: Overlapping rooms: each room's width, height and depth.
- `FarOffset`
- `Ceilings`

## ImpossibleSpaces

*class*, namespace `UnknownPixel.Wormhole`

Builds impossible spaces out of boxes and portals, ready to walk through: a hut bigger on the inside, a corridor that loops forever, two rooms in the same place. Each is a new object with an `ImpossibleSpace` at its root; the pieces are plain primitives (replace them with your own art, keeping the portals and their wall colliders). Also in the editor: GameObject > Wormhole > Impossible Spaces.

- `Build()`: Builds a space of the given kind at a pose.
- `BiggerOnTheInside()`: A hut (`ImpossibleSpaceOptions.OuterSize`), its door facing -z at the origin's side, opening into a room (`ImpossibleSpaceOptions.InnerSize`) built at `ImpossibleSpaceOptions.FarOffset`. The way out is the same door.
- `LoopingCorridor()`: A corridor (`ImpossibleSpaceOptions.CorridorSize`) along z, centred on the origin, open at both ends: walking out of either end brings you back in at the other. Through its ends, the corridor goes on and on.
- `OverlappingRooms()`: A hallway along x, its north wall at the origin with two doors. The left door opens into a room (`ImpossibleSpaceOptions.RoomSize`) behind it; the right door opens into another room in the very same place, built at `ImpossibleSpaceOptions.FarOffset`.

## IPortalTraveller

*interface*, namespace `UnknownPixel.Wormhole`

Implement on the same GameObject as a `PortalTraveller` to move a controller through a portal yourself (character controllers that keep their own look angles or velocity). When present, it replaces the default teleport. For rigidbodies the pose and velocities are already mapped when it is called.

- `OnPortalTeleport()`

## Portal

*class*, namespace `UnknownPixel.Wormhole`

A portal: an opening of `Shape` inside a rectangle of `Size` in this transform's XY plane, whose front (the side you look and walk through) is the local +Z axis. Everything that goes in through this portal comes out of `LinkedPortal`, which is usually linked back (see `Link`). The surface is a child renderer that shows the view through the portal; it is created when missing.

- `Enabled`: Every enabled portal (in edit mode too).
- `TravellerEntered`: A traveller entered the zone around this portal (wall collisions ignored from here).
- `TravellerExited`: A traveller left the zone around this portal.
- `TravellerTeleported`: A traveller went through this portal; the second argument is the portal it came out of.
- `OpennessChanged`: The openness was set, or an animation towards a target started: (portal, target openness, duration in seconds, 0 when set at once). What a network layer replicates: replay it with `AnimateOpenness` on the other machines.
- `Id`: Stable identifier, saved with the scene (portals created at runtime get a new one: set it from the spawn message before enabling them when other machines must find them by it).
- `FindById()`: The enabled portal with this `Id`, or null.
- `Teleport()`: Teleports `traveller` through this portal now, as if it had crossed it: replays a teleport decided by another machine (send the portal's `Id` and the teleport's `PortalTeleport.Sequence`; a sequence already reached is skipped). False when skipped or when this portal leads nowhere.
- `LinkedPortal`
- `Size`: Size of the opening rectangle; on a portal that takes its shape from the linked one, the leader's.
- `Form`: Takes size, shape and openness from the linked portal, mirrored, so both ends show the same opening.
- `Crossing`: How organic outlines are crossed (see `PortalCrossing`).
- `ShapeFromLinked`
- `Surface`
- `WallColliders`
- `CastShadows`: The opening casts the shadow of the wall it is cut into (light does not go through portals).
- `RefreshClipping()`: Rebuilds the cut copies of the geometry crossing every portal's plane. Called automatically when scenes load or unload and when a portal moves; call it after adding, removing or moving such geometry by script.
- `ObliqueClipping`: See the inspector tooltip: oblique clipping of the views coming out of this portal.
- `Shape`: Shape of the opening. After changing the returned object, call `RefreshShape`. On a portal that takes its shape from the linked one, this is the leader's shape (set it there).
- `Openness`: 0 closed .. 1 open (the shape scaled around its centre). See `Open` and `Close`.
- `IsAnimating`: True while `Open` or `Close` animates the openness.
- `OpenTarget`: Openness the portal is animating towards (its openness when not animating).
- `OpenTimeLeft`: Seconds left in the running openness animation (0 when not animating).
- `EdgeWidth`
- `EdgeColor`
- `Rim`
- `Plate`: The plate filling the rectangle around the shape, if one was generated.
- `RimColliders`: Root of the generated rim colliders, if any.
- `Shutter`: Collider closing the whole opening while the portal is closed, if a rim was generated.
- `Open()`: Opens the portal over `duration` seconds (scaled time).
- `Close()`: Closes the portal over `duration` seconds: it is no longer drawn nor crossed.
- `AnimateOpenness()`: Animates the openness to `target` over `duration` seconds from where it is now (0: at once). With the values of `OpennessChanged`, `OpenTarget` and `OpenTimeLeft`, replicates an animation on another machine (late joiners: set `Openness` first, then animate over the time left).
- `ContainsLocalPoint()`: True when the local point (metres, in the portal plane) is inside the opening as it is now.
- `ContainsOpenLocalPoint()`: True when the local point is inside the fully open opening (with an organic outline: inside the shape grown by the noise amplitude, where crossing is allowed). Used to build the rim colliders.
- `RefreshShape()`: Applies changes made to `Shape` (outline, type, mask outline).
- `IsLinked`: True when the portal is enabled and leads to an enabled portal.
- `PortalTransform`: World transform taking a pose in front of this portal to the matching pose in front of the linked one.
- `TransformPoint()`: Maps a world point through the portal.
- `TransformDirection()`: Maps a world direction through the portal.
- `TransformRotation()`: Maps a world rotation through the portal.
- `ScaleToLinked`: Scale applied to what crosses (the linked portal's transform scale over this one's).
- `Link()`: Links two portals both ways.
- `IsMoving`: Whether the portal moved, turned or scaled since the previous frame. A moving portal takes what it moves onto through (crossings are found relative to the portal), and bodies come out with their velocity relative to the entry portal, made relative to the exit (a portal moving onto a body at rest flings it out).
- `VelocityAt()`: Velocity of the point of the portal's space at `world`, from the portal's motion over the last frame (zero for a still portal). Character controllers add it to what they keep after a crossing.
- `Warp()`: Moves the portal to a new pose as a jump, not a motion: nothing between the old pose and the new one is taken through. Moves over 2 m (or the opening's size), turns over 30° and scale changes over 1.5x in one step count as jumps anyway.

## PortalAudioSource

*class*, namespace `UnknownPixel.Wormhole`

Lets an AudioSource be heard through portals. For each portal near the listener whose linked portal is near the source, a copy of the source plays where the listener would see it through that portal. It is as loud as the path through the opening is short, and quieter when the opening is not between the listener and that image. When a path through a portal is shorter than the direct one, the source itself is turned down (Direct Gain): two rooms far apart but joined by a portal sound joined. Copies follow the source's clip, play state, time, volume and pitch. For one-shot sounds, call `PlayOneShot` on this component instead of the AudioSource.

- `Volume`: Volume of the source itself, before `DirectGain` (the AudioSource's volume is driven by this component).
- `DirectGain`
- `MaxPortals`
- `Listener`
- `Source`
- `Audible`: Number of copies playing through portals now.
- `CopyThrough()`: The copy heard through `portal` (the portal near the listener), or null.
- `GainThrough()`: Gain of the copy heard through `portal` (0 when none).
- `PlayOneShot()`: Plays a one-shot sound from the source and from its copies.
- `TryPath()`: Where a source at `source` (on the side of `near`'s linked portal) is heard through `near` by a listener at `listener`: its image seen through the portal, the length of the path through the opening, and the gain (1 when the opening lies between the listener and the image, fading beyond its edge).

## PortalCamera

*class*, namespace `UnknownPixel.Wormhole`

Renders the portals this camera sees (add it to the main camera). For a follow camera, give the `FollowPivot` (the point it orbits, usually on the player): when the arm from the pivot to the camera passes through a portal, the camera is rendered from the other side of that portal, so the view stays seamless while the player crosses first. Gameplay code keeps reading the pose it set.

- `Profile`
- `MobileProfile`: Profile used instead of `Profile` on phones and tablets; empty: Profile everywhere.
- `XRProfile`: Profile used when the camera renders to a headset (stereo); empty: the mobile or default profile.
- `ActiveProfile`: The profile in use: `XRProfile` in a headset, else `MobileProfile` on phones, tablets and standalone headsets, else `Profile` (each only if set).
- `FollowPivot`
- `RenderedViews`: Portal views rendered last frame (all depths).
- `ReusedViews`: Small portals that showed their previous view last frame instead of a new one (Small View Interval).
- `ObliqueViews`: Views of the last frame that fell back to an oblique near plane, because geometry that cannot be cut at the exit plane (a terrain, a non-readable mesh) stood between the view and the exit. Ideally 0.
- `VisiblePortals`: Portals seen directly by the camera last frame.
- `RenderCpuMs`: Main-thread time spent building and issuing the portal views last frame, in ms.
- `CarriedThrough`: Portal the camera is rendered through this frame (follow cameras), or null.

## PortalCrossing

*enum*, namespace `UnknownPixel.Wormhole`

How travellers cross an organic (moving) outline.

- `Envelope`: Anywhere inside the base shape grown by the noise amplitude: never caught by the moving edge.
- `LiveEdge`: Only inside the edge as drawn; what pokes through between the edge and the envelope is pushed back.

## PortalForm

*enum*, namespace `UnknownPixel.Wormhole`

Form of a portal's opening.

- `Plane`: A flat opening of `Portal.Shape` in the transform's XY plane, front +Z.
- `Sphere`: A sphere of diameter `Portal.Size`.x around the transform, entered from outside. The inside of the sphere is the inside of the linked sphere, which can stand in a much larger space ("bigger on the inside"). Usually linked one way: the far end is a sphere portal with no link of its own.

## PortalLaser

*class*, namespace `UnknownPixel.Wormhole`

A beam along this object's forward axis that goes through portals (see `PortalRaycast`), drawn with one LineRenderer per straight piece: the line given here for the first, copies of it for the pieces beyond.

- `Hit`: The last cast.
- `HasHit`: True when the last cast hit a collider.
- `Segments`: Pieces of the last cast.
- `HitSomething`: Raised after each cast that hits something.
- `Line`
- `Range`
- `Layers`
- `MaxPortals`
- `Cast()`: Casts the beam now and updates the lines.

## PortalLight

*class*, namespace `UnknownPixel.Wormhole`

Makes a light shine through portals: a point or spot light in front of a portal, or a directional light falling into it, lights the other side through the opening, in the opening's shape. Each portal the light reaches adds a spot light on the other side (see the quality profile's Max Lights Through Portals). Shadows follow the source light's setting. What is behind the exit's wall stays out of the light: adding the component adds the 'Behind Portal' Rendering Layer to the project (see the documentation).

- `DirectionalReach`
- `PortalsLit`: Portals this light shone through last frame.

## PortalMover

*class*, namespace `UnknownPixel.Wormhole`

Moves a portal (or anything) along a path of points and spins it, as a function of time: physics steps see the pose at the fixed time and frames the pose at the frame's time, so the portal moves smoothly on screen and pushes bodies through at its true speed. Portals take what they move onto through, and fling bodies out of the linked portal at the speed they hit them (see `Portal.IsMoving`).

- `Path`
- `Speed`
- `Loop`
- `Ease`
- `Spin`
- `PlayOnStart`
- `Playing`
- `Elapsed`: Seconds of motion so far.
- `Length`: Length of the path, start included (and back to the start for `PortalMoverLoop.Loop`).
- `Play()`: Starts or resumes the motion.
- `Pause()`: Stops where it is.
- `Rewind()`: Back to the start pose (as a jump, not a motion), stopped.
- `Pose()`: The pose `seconds` into the motion.

## PortalMoverLoop

*enum*, namespace `UnknownPixel.Wormhole`

How a `PortalMover` goes along its path.

- `PingPong`: To the last point and back.
- `Loop`: To the last point, then straight back to the start, and round again.
- `Once`: To the last point, then stops.

## PortalNavAgent

*class*, namespace `UnknownPixel.Wormhole`

Takes a NavMeshAgent through portals on its path (see `PortalNavLink`): at the link, the agent walks into the opening at its own speed, goes through, and carries on to its destination on the far side. With a `PortalTraveller` on the same object, the traveller does the crossing (slicing, clone, events); without one, the agent is moved through when it reaches the opening. Other NavMesh links are crossed as Unity does by default.

- `IsCrossing`: True while the agent is going through a portal.
- `Crossings`: Number of portals this agent went through.
- `Agent`

## PortalNavLink

*class*, namespace `UnknownPixel.Wormhole`

Lets AI navigation find paths through a pair of portals: a NavMesh link joins the ground in front of this portal to the ground in front of the linked one, so NavMesh.CalculatePath and NavMeshAgent paths go through the opening when it is the shorter way. Agents cross it with `PortalNavAgent`. One component per pair and agent type is enough (two for the same agent type add a single link). Upright flat portals only; the link is off while the portal is less than half open.

- `AgentTypeID`
- `Area`
- `StepOut`
- `Cost`
- `Portal`: The portal agents enter at `StartPoint`.
- `StartPoint`: End of the link in front of this portal (on the NavMesh when one is there).
- `EndPoint`: End of the link in front of the linked portal.
- `HasLink`: True while a link is registered with the NavMesh.
- `Rebuild()`: Adds (or replaces) the link from the portals' current poses.

## PortalParticles

*class*, namespace `UnknownPixel.Wormhole`

Sends the particles of a ParticleSystem through portals: a particle whose last step went through an opening (or into a sphere portal) comes out of the linked portal with its position, velocity, rotation and size mapped through. The system must simulate in world space. Particles collide before this runs: with the Collision module on World, keep the walls portals are cut into out of its collision layers, or the particles bounce off the wall behind the opening.

- `Crossings`: Particles sent through a portal since the system started.
- `Portals`

## PortalPhysics

*class*, namespace `UnknownPixel.Wormhole`

Physics queries that continue through portals.

- `Raycast()`: Raycast that goes through portals: when the ray enters a portal opening from the front before hitting anything, it continues from the linked portal. Up to `maxPortals` portals are crossed.

## PortalPlacement

*class*, namespace `UnknownPixel.Wormhole`

Places portals at run time, as a portal gun does: from a raycast hit, finds the pose of an opening lying flat on the surface, shifted away from its edges and from other portals when needed, then moves the portal there with the surface as its wall collider. Works on walls with no hole: travellers go through the surface near the opening, and the rim colliders keep them from slipping through outside the shape.

- `TryShoot()`: Raycasts from `origin` and puts `portal` where it hits, if it fits. Travellers and portals' own colliders are not surfaces.
- `Raycast()`: The first surface hit by the ray, skipping travellers and portals.
- `TryFit()`: Finds where `portal` fits around `hit`, without moving it. `shotDirection` orients it on floors and ceilings (its top points along the shot).
- `Place()`: Moves the portal to `fit`, with its surfaces as wall colliders.
- `Orientation()`: Rotation of a portal facing out of a surface of normal `normal`.

## PortalPlacement.Fit

*struct*, namespace `UnknownPixel.Wormhole`

A spot found for a portal.

- `Pose`: Pose of the portal: on the surface (plus the offset), facing out of it.
- `Surfaces`: Colliders under the opening (the portal's wall colliders once placed).
- `Shift`: How far the spot was moved from the aimed point to fit.
- `Failure`
- `Instance`
- `Compare()`

## PortalPlacementFailure

*enum*, namespace `UnknownPixel.Wormhole`

Why `PortalPlacement.TryFit(Portal, RaycastHit, Vector3, PortalPlacementSettings, out PortalPlacement.Fit)` refused a spot.

- `None`
- `SurfaceRefused`: The surface is not on `PortalPlacementSettings.Surfaces`, or Accepts refused it.
- `NoRoom`: The surface is too small (or too uneven) for the opening, even after shifting it.
- `Overlaps`: The spot is taken by another portal, even after shifting it.

## PortalPlacementSettings

*class*, namespace `UnknownPixel.Wormhole`

Settings of `PortalPlacement`.

- `Surfaces`
- `Offset`
- `EdgeMargin`
- `MaxShift`
- `Flatness`
- `FloorAngle`
- `BuildRim`
- `OpenDuration`
- `Accepts`: Extra test of each surface collider (for example, a tag for surfaces that refuse portals).

## PortalRaycast

*class*, namespace `UnknownPixel.Wormhole`

Raycasts that go through portals: lasers, line of sight, bullets. The ray crosses a portal where it passes through the opening as drawn (shape and openness included; spheres from outside), and goes on from the linked portal. Lengths are in metres of the space the ray starts in: through a portal twice as large, the rest of the ray is twice as long.

- `Raycast()`: Casts a ray through up to `maxPortals` portals. Returns true when it hits a collider. `segments`, when given, is cleared and filled with the pieces of the path.
- `Enters()`: True when the ray enters the portal: through the front of the opening, or into a sphere from outside.

## PortalRaycastHit

*struct*, namespace `UnknownPixel.Wormhole`

A raycast hit that may have gone through portals.

- `Hit`: The physics hit, in the world where it happened.
- `Distance`: Distance travelled along the ray, through every portal.
- `PortalCount`: Portals crossed before the hit.
- `LastPortal`: Last portal crossed (null when the ray went through none).
- `FinalRay`: The ray segment that hit, in the world where it happened.
- `Transform`: Maps the original ray's space to the hit's space (product of the portal transforms crossed).

## PortalRayHit

*struct*, namespace `UnknownPixel.Wormhole`

Result of `PortalRaycast.Raycast`.

- `Hit`: The physics hit at the end of the last piece (collider null when nothing was hit).
- `Point`: Where the ray ends: the hit point, or the end of its length.
- `Direction`: Direction of the ray in the space of the last piece.
- `Distance`: Length of the path, in metres of the space the ray started in.
- `Portals`: Number of portals the ray went through.
- `Scale`: Scale of the last piece's space relative to the first (scale portals).
- `Collider`

## PortalRaySegment

*struct*, namespace `UnknownPixel.Wormhole`

One straight piece of a ray that goes through portals.

- `Start`
- `End`
- `Through`: The portal the ray enters at `End`, or null for the last piece.

## PortalRimBuilder

*class*, namespace `UnknownPixel.Wormhole`

Builds the rim of a shaped portal from its outline. Walls are cut with a rectangular opening; travellers near the portal ignore the wall colliders (`Portal.WallColliders`), and the rim takes over: box colliders covering the rectangle (plus a margin) everywhere outside the shape, a shutter collider closing the whole opening while the portal is closed, and optionally a plate drawn over the rectangle outside the shape.

- `Build()`: Replaces the portal's rim colliders and plate. Returns the created objects (rim root, then the plate if any) so editor code can register them for undo.
- `Clear()`: Removes the generated rim and plate.
- `OutsideBoxes()`: Rectangles (portal-local metres) covering the rectangle of the opening grown by `margin`, outside the fully open shape: a grid of cells, a cell kept when it lies entirely outside the shape, then rows of cells merged into as few boxes as possible.

## PortalRimSettings

*class*, namespace `UnknownPixel.Wormhole`

Settings of the rim generated around a portal's shape (see `PortalRimBuilder`).

- `Margin`
- `Depth`
- `CellSize`
- `Plate`
- `PlateMaterial`

## PortalShape

*class*, namespace `UnknownPixel.Wormhole`

Shape of a portal's opening, inside the rectangle of the portal's `Portal.Size`. The same shape drives the rendering (the surface is masked to it), the crossing tests and the rim colliders. Outlines are in normalized coordinates: -1..1 across the width and height of the opening.

- `Type`
- `NoiseAmplitude`
- `NoiseFrequency`
- `NoiseOctaves`
- `NoiseSpeed`
- `NoiseSeed`
- `Points`: Polygon points (Polygon shapes), -1..1.
- `Mask`
- `MaskThreshold`
- `MaskOutline`: Outline traced from `Mask`, -1..1 (see `TraceMask`).
- `Outline`: The outline the shape uses (Polygon and Mask shapes), -1..1; empty for Rectangle and Ellipse.
- `Rectangle()`
- `Ellipse()`
- `Polygon()`
- `FromMask()`: A mask shape with an outline already traced (see `TraceMask`).
- `Clone()`
- `Mirrored()`: True when normalized point `p` (-1..1) is inside the fully open shape.
- `Contains()`
- `Arch()`: A pointed (gothic) arch filling the opening: straight sides up to the springing line, then two circular arcs meeting at the apex. `segments` points per arc.
- `Regular()`: A regular polygon inscribed in the opening.
- `TraceMask()`: Traces the outline of the largest region of a coverage grid (row-major, bottom row first, values 0..1) above `threshold` by marching squares, then simplifies it to at most `maxPoints` points. Returns -1..1 coordinates (empty when nothing is above the threshold).

## PortalShape.ShapeType

*enum*, namespace `UnknownPixel.Wormhole`

- `Rectangle`: The whole rectangle.
- `Ellipse`: The ellipse inscribed in the rectangle (a circle when the size is square).
- `Polygon`: A closed polygon, given by its points.
- `Mask`: Traced from a texture: opaque (or bright) pixels are the opening.
- `_`
- `m_Type`
- `m_Points`
- `m_Mask`
- `m_MaskThreshold`
- `m_MaskOutline`
- `m_NoiseAmplitude`
- `m_NoiseFrequency`
- `m_NoiseOctaves`
- `m_NoiseSpeed`
- `m_NoiseSeed`
- `_`

## PortalTeleport

*struct*, namespace `UnknownPixel.Wormhole`

A teleport through a portal: where from, where to, and how poses map.

- `Sequence`: Number of this teleport in the traveller's history (1 for its first). Send it with a replicated teleport: `Portal.Teleport(PortalTraveller, int)` skips sequences already applied.
- `Replayed`: True when the teleport was asked for (`Portal.Teleport(PortalTraveller, int)`, a networked replay) rather than detected from the traveller's crossing.
- `From`: Portal entered.
- `To`: Portal exited.
- `Transform`: World transform from in front of `From` to in front of `To`.
- `Rotation`: Rotation added by the portal.
- `Scale`: Uniform scale applied through the portal (1 unless the two portals have different scales). Points and directions mapped with `Transform` are scaled already; the traveller's transform is scaled after `IPortalTraveller.OnPortalTeleport` returns.
- `TransformPoint()`
- `TransformDirection()`
- `TransformRotation()`
- `YawDelta`: Yaw added by the portal, in degrees (for controllers that store a yaw angle).

## PortalTrails

*class*, namespace `UnknownPixel.Wormhole`

Keeps the TrailRenderers of a traveller continuous through portals. Without it, a trail joins the last point before the portal to the first point after it with a long line across the level. With it, the trail is cut at the portal: the part behind stays at the entry, ending at the opening, and fades as it would have; the trail starts again from the exit. A trail on a child object keeps its exact fading (the child is left behind and replaced by a copy). A trail on the traveller's own object is copied instead, and that copy fades over the trail's whole time. Keep a trail's child free of colliders and other renderers: it is duplicated.

- `Trails`

## PortalTraveller

*class*, namespace `UnknownPixel.Wormhole`

Makes an object go through portals. With a non-kinematic Rigidbody it is a physics traveller: stepped with the physics, it crosses when its centre of mass passes the opening and keeps a physical presence on the exit side while it straddles a portal. Otherwise (CharacterController, kinematic or plain transform) it crosses when its `Probe` passes the opening, after Update; give the camera as probe for a first-person player. With slicing on, its renderers are cut by the portal plane and a clone shows the part that came out. Implement `IPortalTraveller` on the same object to move a controller yourself.

- `Teleported`: Raised after a teleport: (traveller, portal entered, portal exited).
- `TeleportCompleted`: Raised after a teleport with its details (sequence number, replayed or detected).
- `Id`: Stable identifier, saved with the scene (travellers created at runtime get a new one: set it from the spawn message before enabling them when other machines must find them by it).
- `FindById()`: The enabled traveller with this `Id`, or null.
- `DetectCrossings`: Detect crossings and teleport (default). Off for a networked copy whose pose is driven by its owner: it then teleports only through `Portal.Teleport(PortalTraveller, int)`; slicing still follows it.
- `TeleportSequence`: Number of teleports so far (the `PortalTeleport.Sequence` of the last one).
- `EnteredPortalZone`: Entered the zone of a portal (its wall is ignored from here).
- `ExitedPortalZone`: Left the zone of a portal.
- `Probe`
- `Slice`: Cut renderers by the portal plane and show a clone on the exit side. Set before enabling.
- `LastSpeedBefore`: Speed (rigidbodies) before and after the last teleport.
- `LastSpeedAfter`
- `StraddledPortal`: Portal the traveller straddles right now (null when clear of every portal).
- `LastTeleportFrame`: Frame of the last teleport (-1: never).
- `LastTeleportDelta`: Position change of the last teleport (for camera rigs that need to warp).
- `LastTeleport`: The last teleport (portals and transform).
- `ResetCrossing()`: Forgets the previous position: call after moving the traveller by hand so the move is not a crossing.
- `TeleportThrough()`: Teleports through `portal` now, as if the traveller had crossed it: to replay a teleport decided by another machine. With `sequence` (the `PortalTeleport.Sequence` received), a sequence already reached is skipped, so a replay is applied once. False when skipped, or when the portal leads nowhere.
- `RefreshBounds()`: Measures the traveller again from its colliders (or renderers): the centre and size used to find the portals it is near. Done when it is enabled and on its first frame; call it after resizing its colliders by script.

## PortalTraveller.SkinnedClone

*enum*, namespace `UnknownPixel.Wormhole`

- `BoneCopy`: Clone bones follow the originals (GPU skinning, cheapest on the CPU).
- `BakeMesh`: The mesh is baked on the CPU every frame.
- `get`
- `set`
- `get`
- `set`
- `get`
- `set`
- `get`
- `set`
- `m_Replaying`
- `m_ReplaySequence`
- `try`
- `finally`
- `m_Handler`
- `m_OriginalMaterials`
- `m_OriginalMaterials`
- `TeleportSequence`
- `LastTeleport`
- `LastTeleportFrame`
- `LastTeleportDelta`
- `else`
- `LastSpeedBefore`
- `LastSpeedAfter`
- `else`

## StarterAssetsPortalTraveller

*class*, namespace `UnknownPixel.Wormhole.Integrations`

Unity Starter Assets support (Third Person and First Person controllers), without modifying them and without a compile-time dependency: Starter Assets ship as project assets, not as a package, so the controller is found by name. The controllers keep their look angles in private fields: they are turned by the portal's yaw so the character and its camera keep facing the same way relative to the portal. Wall portals (upright) only: pitch and roll of the portal rotation are not applied to the controllers.

- `HasThirdPersonController`: True when a Third Person controller was found on this object.
- `OnPortalTeleport()`

## WormholeClock

*class*, namespace `UnknownPixel.Wormhole.Core`

Time of the animated portal outlines, shared by every portal (so both ends of a pair move together) and by the shaders and the crossing code. Follows the scaled game time: it stops when Time.timeScale is 0 or while `Paused`, and can be set (replays, network sync). Advanced once per frame, on first use.

- `Paused`: Stops the outlines without stopping the game.
- `Now`: Seconds of outline animation so far. Setting it jumps every outline to that time.

## WormholeDiagnostics

*class*, namespace `UnknownPixel.Wormhole`

Read-only statistics of the Wormhole systems, for debug overlays and profiling. Per-camera rendering statistics are on `PortalCamera`.

- `TraversalCpuMs`: Main-thread CPU time of the last crossing update (transform travellers), in milliseconds.
- `TraversalCount`: Transform travellers handled by the last crossing update.
- `TraversalUsedJobs`: True when the last crossing update ran as Burst jobs (many travellers).
- `ManagedBytesAllocated`: Managed memory allocated by Wormhole's own updates and render callbacks since start, in bytes (main thread). Constant in steady state; it grows only when portals, travellers or cameras are added. Counted in the editor only: 0 in a built player.
- `RenderTargetBytes`: GPU memory held by the portal render target pool, in bytes.
- `PortalCount`: Portals registered (enabled) in the loaded scenes.
- `TravellerCount`: Travellers registered (enabled) in the loaded scenes.
- `PortalZones()`: Adds to `into` the portals whose zone the traveller is in: near enough to an opening that the portal's wall colliders are ignored for it.

## WormholeQualityProfile

*class*, namespace `UnknownPixel.Wormhole`

Rendering quality of the portal views, per camera (see `PortalCamera`).

- `ResolutionScale`
- `RecursionDepth`
- `MaxViewsPerFrame`
- `ActivationDistance`
- `Shadows`
- `CropToScreenRect`
- `PreviousFrameAtLastDepth`
- `TargetsWithDepth`
- `FallbackColor`
- `MaxLightsThroughPortals`
- `LightMaskSize`
- `DeepViewResolution`
- `SmallViewInterval`
- `SmallViewCoverage`
- `CreateDesktop()`: A new profile with the defaults, for desktops and consoles: full resolution, 3 levels deep.
- `CreateMobile()`: A new profile for phones and tablets: views at 60% resolution, 2 levels deep, at most 4 views a frame, portals rendered within 40 m. Shadows stay on: turned off, a seam shows where shadows cross the opening.
- `CreateXR()`: A new profile for headsets: every view is rendered once per eye, so views at 70% resolution, 2 levels deep, at most 4 views a frame per eye, portals rendered within 30 m.

## WormholeQualityProfile.ShadowMode

*enum*, namespace `UnknownPixel.Wormhole`

- `On`: Portal views render shadows like the main camera.
- `Off`: No shadows in portal views (cheaper; shadows seen through portals disappear).
