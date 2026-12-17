# Virtual reality

!!! warning "Tested in simulation only"
    VR is verified only on the **Unity Mock HMD** (single-pass instanced and multiview). It has **not been tested on a
    real headset** yet. Treat headset support as expected, not verified.

Wormhole renders portals in headsets with URP's single-pass instanced or multiview stereo modes. Each eye sees through a
portal from its own position, so what lies beyond an opening has the right depth.

## How it works

- In a stereo frame, every portal view is rendered once per eye, from the matrices the headset gives for that eye. The
  portal surface shader reads the view of the eye it is drawing.
- Rendering to a screen is unchanged: the stereo path only runs when the camera renders to a headset.
- Multi-pass stereo is not supported per eye: both eyes show the view of one eye. Use single-pass instanced (PC headsets)
  or multiview (Android headsets).

## Setup

1. Add a **Portal Camera** to the XR camera (the one with the Tracked Pose Driver).
2. Set its **Follow Pivot** to the player's body (the XR Origin, or a point at neck height under it). When the head leans
   through a portal while the body stays, the camera is carried to the other side for rendering. Head tracking moves the
   camera just before rendering; Wormhole checks again at that point.
3. Put the body on a **Portal Traveller** as usual. It crosses when the body crosses.
4. Create a profile with **Assets > Create > Wormhole > Quality Profile (XR)** and assign it to the camera's **XR Profile**.

## Cost

Each view is rendered twice, once per eye. The XR preset keeps this in check: views at 70% resolution, 2 levels deep,
at most 4 views a frame per eye, portals rendered within 30 m. In a headset the XR profile takes over from the mobile
profile, also on standalone headsets.

## Checks

- `StereoViewTests`: without a headset, each eye's view shows a marker past the exit where that eye sees it directly.
- `HeadLeanTests`: a head leaning through a portal ahead of the body is rendered from the other side.
- On the Unity Mock HMD (single-pass instanced), a marker 0.4 m past an exit, seen through the entry from 1 m, lands on
  the same pixel in each eye as a direct view would (0 px error, 96.5 px disparity at 1512 x 1680 per eye).
