# Post-processing through portals

A camera's post-processing applies to its whole image, the portal openings included. When the two ends of a pair stand
in places graded differently (a local Volume around one of them, or a different global Volume per scene), the other
side would be seen with this side's grading, and the image would change as the camera crosses.

**Match Post-Processing** (on by default, in every quality profile preset) corrects that: each opening shows the
other side as that side's Volumes grade it. The correction is a 32 x 32 x 32 table built from URP's own grading
tables of both places, once per pair of gradings: 2 to 6 ms of GPU time on a desktop the first time a pair is seen,
then nothing. The portal surface applies it with one texture lookup.

Volumes that blend (Blend Distance) give a new grading at every step of the blend. A table is built again only once
the grading has drifted from the last one by a visible amount (0.04 stop of exposure, about 1 % of a color channel or
of a setting's range); while the grading keeps changing, tables are built at 24 x 24 x 24 (2.4 times less work, a
little coarser), and at full size again once it settles. Walking 3 m through a blend at 5 cm a frame builds 17 small
tables and one full one, against a full table every frame before (61): about 7 times less GPU work in the blend. Up
to 16 tables are kept and reused.

## What it covers

- Color grading, as URP builds its grading table: Post Exposure, Contrast, Color Filter, Hue Shift, Saturation, White
  Balance, Channel Mixer, Lift Gamma Gain, Shadows Midtones Highlights, Split Toning, Color Curves, and Tonemapping.
- HDR and LDR grading modes, HDR and LDR camera buffers.
- Views seen through other views: each is graded as the place it is seen from.
- Forward, Forward+, Deferred and Deferred+ (Unity 6.1 or newer), per-eye views in VR, and the mobile and headset
  quality presets.
- Volumes are read at the camera's Volume Trigger (or the camera when there is none) and at the matching point past
  each portal, with the camera's Volume Mask.

## What it does not cover

- **Screen effects** stay the camera's: Bloom, Vignette, Depth of Field, Motion Blur, Chromatic Aberration, Lens
  Distortion, Film Grain, Panini Projection. The Post-Processing Fade (below, on by default) spreads their change
  over the approach instead of letting it happen at once at the crossing; keep them alike on both sides when they
  must not change at all.
- **Bloom reads the corrected view.** Bloom works on the image before the camera's grading, where the view holds
  the correction: around bright areas seen through the portal, its glow can differ slightly from what you see once
  across, even with the same Bloom on both sides.
- **Color Lookup** (the user lookup texture) is not corrected.
- **Very saturated colors** can keep a slight difference. The camera's own grading table gives colors between its
  points by interpolation, which the correction cannot fully undo for the most saturated ones: on a small share of
  the opening, a saturated blue seen through a portal with a color filter can differ by a few levels.
- **Out of reach colors.** The correction works through the camera's own grading, which can only give what its
  settings allow: it cannot go below zero on a channel. Where the camera's grade adds contrast or removes saturation,
  the most saturated colors of the other side are out of its reach; with an LDR camera buffer (HDR off), the scene is
  clipped at 1 before grading, so a darker side cannot give back the brightest colors of a brighter one. Those colors
  are given as close as the camera's grading can.

Measured with the Seam Validator's method on a scene whose two places differ by +0.8 exposure, +20 contrast, -15
saturation, a warm color filter, +25 white balance temperature and a gamma shift: exposure, saturation, color filter,
white balance and gamma each leave no visible seam; contrast alone, and all of them together, leave a mean difference
under 4 / 255 (48 / 255 without the correction), on the most saturated colors.

## Turning it off

Untick **Match Post-Processing** in the camera's quality profile (or set
`WormholeQualityProfile.MatchPostProcessing = false`) when both sides are graded alike anyway, or when you prefer the
camera's grading over the whole image. With both places graded alike the correction is skipped on its own.

## Post-Processing Fade

**Post-Processing Fade** (quality profile, 2 m by default, 0 = off) blends the camera's whole post-processing, screen
effects included, towards the other side's as the camera nears an opening: over the given distance (in meters) in
front of a portal, the other side's Volumes weigh from 0 to one half at the opening, and the same on the way out. The
change of bloom, vignette or any other effect is spread over that distance instead of happening at once at the
crossing. A texture set on one side only, such as lens dirt, stays while its intensity fades. It costs one Volume
blend per camera and frame: nothing on the GPU.

It applies only within the outline of the portal approached, and only to the camera itself: the views keep their own
grading, still matched by Match Post-Processing. The default 2 m spreads the change over about three seconds for a camera walking at 1.5 m/s; a shorter distance makes it quicker. Set it to 0 to
keep the camera's post-processing unchanged up to the crossing.

Measured on a scene whose two places differ by bloom and a colored vignette, walking through at 5 cm a frame: the
largest change of the image from one frame to the next is 2.4 / 255 with a 0.5 m fade, 12 / 255 without.
