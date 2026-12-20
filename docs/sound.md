# Sound through portals

Add **Portal Audio Source** next to an AudioSource (3D, Spatial Blend 1) to hear it through portals.

![Raycasts and audio go through portals](img/shots/06_effects_sound.png)

## How it works

For each portal near the listener whose linked portal is near the source, a copy of the source plays at the source's
**image**: where the listener would see it through that portal. Unity's own distance rolloff, panning and doppler then
do the rest.

- **Path length.** The image is as far from the listener as the path through the opening. A radio 4 m in front of
  one portal, heard 3 m in front of the other, sounds 7 m away, even if the portals are 90 m apart.
- **Gain.** A copy plays at full volume when the opening lies between the listener and the image. Beyond the opening's
  edge it halves every **Edge Softness** metres (0.6 by default, at the portal's scale). A closed or half-open portal
  lets proportionally less through.
- **Direct sound.** When a path through a portal is shorter than the direct one, the source itself is turned down to
  **Direct Gain** (0.3). Two rooms far apart but joined by portals sound joined.
- **Which portals.** Only the front sides count, as for travellers. Sphere portals work from outside: a sound in the
  large space inside is heard through the ball, closer in proportion to the ball's scale.
- **Max Portals** (2) limits the copies to the shortest paths. **Max Distance** (0: the source's own) ignores longer
  paths.

## What to know

- The component drives the AudioSource's volume while it runs. Set the starting volume on the AudioSource; to change it
  in play, set `PortalAudioSource.Volume` from a script, not `AudioSource.volume`.
- Copies follow the clip, play state, time (within 50 ms), volume, pitch, rolloff, spread, priority and mixer group.
- For one-shot sounds, call `PortalAudioSource.PlayOneShot` instead of `AudioSource.PlayOneShot`, so the copies play
  them too.
- `GainThrough(portal)` and `CopyThrough(portal)` tell what is heard through a given portal. `TryPath` is the
  calculation itself, for your own audio system.
- The listener is the first enabled AudioListener unless one is set.
- Sound goes through one portal, not chains of them. Walls do not block sound: Unity has no occlusion.

## Demo

`Demo_Sound`: a radio beside gate A is heard through gate B, 90 m away and out of direct earshot. It is clear in front
of the opening, faint beside it, and silent when gate A closes. A chime in the hall inside the ball is heard from
outside through the ball. The tones are generated in code.
