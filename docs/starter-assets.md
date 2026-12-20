# Unity Starter Assets players

Wormhole works with Unity's Starter Assets First Person and Third Person controllers without changing them. The
demo scenes have a small player of their own (`DemoFirstPersonPlayer`), so they run without Starter Assets.

## Setting up a First Person player

1. Import Unity's **Starter Assets - First Person** into the project and drop `PlayerCapsule` into the scene, with
   its `MainCamera` and `PlayerFollowCamera` (or a camera of your own on `PlayerCameraRoot`).
2. On `PlayerCapsule`, add **Portal Traveller** and set its **Probe** to the camera, or to `PlayerCameraRoot`: the
   crossing is detected at the eye, so the view never sees behind the portal.
3. Add **Wormhole > Integrations > Starter Assets Portal Traveller**. It moves the capsule through the portal, turns
   it by the portal's yaw and keeps its speed: the player walks out of the exit at the speed it walked in.
4. Add **Portal Camera** to the camera that renders the scene. With Cinemachine, also add **Cinemachine Portal Warp**
   to the player, so the virtual camera jumps with it instead of blending across the level.

The Third Person controller (`PlayerArmature`) is set up the same way; its probe is a child at the capsule's centre.

## Limits

- The controllers only turn around the vertical axis: use upright (wall) portals for Starter Assets players.
  Floor, ceiling and tilted portals need a controller that can take any rotation.
- A portal smaller than the capsule cannot be walked through: the default capsule is 1 m wide and 2 m tall, so
  openings of 1.5 x 2.4 m or more are comfortable.
