# Installation

## Requirements

- **Unity 6000.0.85f2 or newer.** Tested on 6000.0, 6000.3 and 6000.6.
- **Universal Render Pipeline (URP) 17.0.4 or newer**, with Render Graph enabled. Wormhole is URP only — the Built-in
  Render Pipeline and HDRP are not supported.
- **Burst, Collections and Mathematics** — installed automatically with the package.
- **Input System** and **AI Navigation** — installed automatically; used by the demo player and the NavMesh links.

### Rendering paths

Wormhole works in every rendering path of URP:

| Rendering path | Unity 6000.0 | Unity 6000.3 | Unity 6000.6 |
| --- | --- | --- | --- |
| Forward | Yes | Yes | Yes |
| Forward+ | Yes | Yes | Yes |
| Deferred | Yes | Yes | Yes |
| Deferred+ | Not in this Unity version | Yes | Yes |

Each combination was tested on Windows with the ten demo scenes: every path draws the same picture as Forward (under 1%
of the pixels differ) and the [Seam Validator](seam-validator.md) measures the same within one pose.

!!! note "Tested platforms"
    Wormhole is tested on **Windows** (Mono and IL2CPP) and **Android** (IL2CPP, Vulkan). **VR is tested only in
    simulation** (Unity Mock HMD, single-pass instanced and multiview); **real headsets are not verified yet**. Other
    URP platforms (macOS, iOS, Linux, console) are expected to work but have not been verified yet.

## Import

1. In Unity, open **Window > Package Manager > My Assets** and **Download / Import** Wormhole.
2. The dependencies above are added for you. Let the package compile.
3. (Optional) Import the **Demos** sample from the package page to see every feature in a scene.

## First portal in three steps

1. Add the **Portal Camera** component to the camera that looks through portals.
2. Create a pair: **GameObject > Wormhole > Portal Pair** (or **Tools > Wormhole > Create Portal Pair**), and place
   the two portals in your scene.
3. Add **Portal Traveller** to the player, and to anything else that should go through.

Choose a quality profile on the Portal Camera (desktop, mobile or XR) — see [Phones and tablets](mobile.md).

That's it. Look through a portal and you see the other side; walk, throw, shoot, push or drive through without a seam.
