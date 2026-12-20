# Phones and tablets

Wormhole runs on URP's mobile renderers. Each portal seen renders the scene once more, so on phones the portal
views are the first thing to budget.

![58 to 60 fps on a Huawei P20 Pro](img/shots/10_performance.png)

## Mobile quality profile

**Assets > Create > Wormhole > Quality Profile (Mobile)** creates the mobile preset:

| Setting | Desktop default | Mobile preset |
| --- | --- | --- |
| Resolution Scale | 1 | 0.6 |
| Recursion Depth | 3 | 2 |
| Max Views Per Frame | 8 | 4 |
| Activation Distance | 80 m | 40 m |
| Shadows | On | On |

Give it to **Portal Camera > Mobile Profile**. On phones and tablets (Android, iOS) the camera uses it in place of
**Profile**. Elsewhere, and when Mobile Profile is empty, it uses Profile. `PortalCamera.ActiveProfile` tells which
one is in use. From scripts, `WormholeQualityProfile.CreateMobile()` and `CreateDesktop()` make the presets.

Shadows stay on in the preset: with them off, shadows stop at the edge of the opening and the seam shows. If a scene
still needs the time, lower Max Views Per Frame or Resolution Scale first.

## Cheaper views

Two profile settings trade a little image quality for time. Both are off by default, in every preset.

- **Small View Interval** (1 to 8, default 1): a portal that covers less than **Small View Coverage** of the screen
  (default 5%) is rendered only every this many frames, the portals taking turns. In between it shows its last
  view, reprojected like the views past the last depth, so what moves behind a small, distant portal updates less
  often. Measured with eight distant portals at 1080p on a desktop CPU limited to four cores: 12.9 ms a frame at 1,
  8.0 ms at 2, 5.0 ms at 4. Not used in stereo. `PortalCamera.ReusedViews` counts the views shown again.
- **Deep View Resolution** (0.25 to 1, default 1): views seen through other views (depth 2 on) are rendered at this
  fraction of the resolution of the view they are seen in. It saves GPU fill rate only: on a desktop whose frame
  is limited by the CPU it changed nothing measurable. Try it on a phone whose GPU is the limit.

## Measuring on a device

On the device, read the figures from scripts: `PortalCamera.RenderedViews` and `RenderCpuMs` for each camera,
`WormholeDiagnostics.RenderTargetBytes` for the memory of the views. Show them in an on-screen overlay, or log them
and read the log with `adb logcat`. The Unity Profiler shows the portal views as extra camera renders.
