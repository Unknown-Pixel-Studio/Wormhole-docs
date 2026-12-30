# Seam Validator: measure the crossing

**Tools > Wormhole > Seam Validator** checks your own scenes for seams: places where the view changes when a traveller
crosses a portal.

![The Seam Validator window, which measures seams at 25 poses per portal](img/shots/09_editor.png)

## How it measures

In Play Mode, for each linked portal of the open scenes (or the selected ones), a copy of the scene's camera, with its
Portal Camera settings, takes two frames:

- just before the opening, looking through it (what the player sees in the last frame before crossing);
- just past the linked portal, with the same view carried through (the first frame after crossing).

It does this at five points of the opening (the centre and towards the four corners), looking straight in, turned left
and right, up and down: 25 poses per portal. The two frames are compared where the opening covers the first one. A pose
has a **visible seam** when more than **Visible above** percent of those pixels differ by more than **Pixel threshold**
(0 to 255, on any colour channel).

Each pixel is compared with the closest of the 3 x 3 pixels around it: a shift of one pixel is not a seam.

Enter Play Mode and press **Measure**. Tick **Selected portals only** to limit it to the selection.

The window lists the poses, with the share of differing pixels, the mean difference and the 99.9th percentile.
**Frame** moves the Scene view to the pose, and **Image** opens the saved picture: the frame before, the frame after,
and their difference (x4) inside the opening. The eight worst poses are saved with `seam_report.txt` in the
`WormholeSeamReport` folder at the root of the project (ignore it in version control).

## Reading the results

- **Lighting or fog** that differ on the two sides show as a difference over the whole opening. Lights and fog must
  match around both portals of a pair.
- **Post-processing**: color grading that differs is corrected by **Match Post-Processing** (see
  [Post-processing through portals](post-processing.md)); screen effects (bloom, vignette...) stay the camera's: the
  Post-Processing Fade (on by default) makes both sides meet at the opening, and with the fade at 0 they must match.
- **Geometry** that is not the same on both sides near the opening (a wall that continues on one side only, a floor at
  another height) shows as shapes in the difference image.
- **Frames around the portals** are lit by their own side and differ by design: **Ignore frames** (on by default)
  hides the renderers under the portals while measuring.
- **Shadow edges** that move by a texel or two are expected: the shadow maps of the two sides do not line up on the
  same texel grid. They show as thin lines along shadow edges, usually under 2% of the opening.

## Settings

| Setting | Default | Meaning |
| --- | --- | --- |
| Distance (m) | 0.0001 (0.1 mm) | How far before and past the opening the two frames are taken. Larger values add parallax. |
| Settle frames | 3 | Frames rendered at each pose before reading (temporal anti-aliasing, auto exposure). |
| Pixel threshold | 16 | Difference, 0 to 255, from which a pixel counts as different. |
| Visible above | 0.1% | Share of differing pixels that makes a seam visible. |
| Width, Height | 960 x 540 | Size of the frames. |

## Known limit

Through a pair of portals of different scales, looked at from the large portal towards the small one, shadows cast by
objects close behind the small portal are missing in the view. The validator reports it on such pairs.
