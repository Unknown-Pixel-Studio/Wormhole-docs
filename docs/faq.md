# FAQ

## Which render pipelines are supported?

URP only (17.0.4+, Render Graph enabled). The Built-in Render Pipeline and HDRP are not supported.

## Which Unity versions?

6000.0.85f2 and newer, tested on 6000.0, 6000.3 and 6000.6.

## Which platforms are supported?

Tested on Windows (Mono and IL2CPP) and Android (IL2CPP, Vulkan). VR is tested only in simulation (Unity Mock HMD,
single-pass instanced and multiview); real headsets are not verified yet. Other URP platforms (macOS, iOS, Linux,
console) are expected to work but have not been verified yet.

## Do I need Cinemachine?

No. The core works with any camera through **Portal Camera**. Cinemachine 3 is only needed if you use the optional
`CinemachinePortalWarp` integration.

## Do I need the Input System?

The package installs it, because the demo scenes use it. Wormhole itself reads no input: your own controller can use any
input system.

## Can a static (non-player) camera show portals?

Yes. Add a **Portal Camera** component to any camera and leave **Follow Pivot** empty.

## What kinds of portals can I make?

Rectangles, ellipses, organic outlines and free-form shapes (with an animated opening), sphere portals ("bigger on the
inside"), and pairs of different scales. See [Rendering & shapes](free-form-portal.md).

## Do physics objects really go through?

Yes. Rigidbodies cross with their momentum, are sliced at the opening, and collide on both sides. Portals can also move
and sweep objects through — see [Moving portals](moving-portals.md).

## Does it work in multiplayer?

Wormhole exposes stable ids and replayable teleport and opening events for any netcode, with a tested Netcode for
GameObjects sample. See [Multiplayer](networking.md).

## Does my camera's post-processing apply to what is seen through a portal?

Yes. The portal views render without post-processing, and your camera applies its own post-processing (Volumes,
color grading, exposure, bloom, vignette) to its whole image, the inside of the opening included. What you see through
a portal is therefore graded with the Volumes active where the camera stands, not those around the other portal.

If the two sides of a pair use different Volumes (an outdoor grade on one side, a darker indoor grade on the other),
the view through the opening changes look at the moment the camera crosses. Keep the same post-processing around both
portals of a pair, or blend the local Volumes towards a shared setting as the camera gets close to the portal, for
example with local Volumes and a blend distance, so both sides look the same when it crosses. The
[Seam Validator](seam-validator.md) shows such a difference over the whole opening.

## How is performance?

Traversal, slicing, particles and mesh cuts run on Burst jobs, render targets are pooled, and there is no per-frame
allocation in steady state. Views of portals that are small on screen can be reused from one frame to the next. Tune with quality profiles and the
[Diagnostics window](diagnostics.md).

## Is the source included?

The core ships as a compiled assembly; the integrations, samples, tools and everything you wire up are in source.
