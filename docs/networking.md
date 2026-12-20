# Multiplayer: hooks for any netcode

Wormhole does not depend on a networking package. It gives the hooks a network layer needs to keep portals and
travellers in step on every machine; Netcode for GameObjects, Mirror, Fish-Net or your own layer send the messages.
The **Netcode for GameObjects** sample (Package Manager > Wormhole > Samples) does all of it, with a two-player demo
and tests; the pattern below fits any other layer.

## Naming portals and travellers

Every **Portal** and **Portal Traveller** has an **Id**, saved with the scene and the same on every machine that loads
it. Send it to name the object, and find it on the other side with `Portal.FindById(id)` or
`PortalTraveller.FindById(id)`.

- Objects placed in a scene get their Id in the editor (when added, duplicated or instantiated from a prefab). Save
  the scene so it keeps them; the validator reports a missing or shared Id.
- Objects created at runtime get a new Id when they wake up. When other machines must find them by it (a portal shot
  by a player), set `Id` from your spawn message before enabling them.

## Who teleports

Teleports are decided where the traveller is simulated: its owner (the server, or the client with authority).

- On the owner, the traveller detects its crossings as usual. Subscribe to `PortalTraveller.TeleportCompleted`, which
  gives a `PortalTeleport` with `From`, `To` and `Sequence` (the traveller's teleport count, 1 for its first), and
  send the portal's Id with the sequence.
- On the other machines, untick **Detect Crossings** on the networked copy (`DetectCrossings = false`): its pose comes
  from the owner, and a pose interpolated across a portal must not teleport it a second time. When the message
  arrives, call `portal.Teleport(traveller, sequence)`: the copy goes through as if it had crossed (pose, velocity,
  scale, cameras that follow it, events, with `PortalTeleport.Replayed` set). A sequence already reached is skipped,
  so a message received twice, or after a full state update, applies once.
- Slicing and the clone on the far side follow the copy's pose whether it detects crossings or not.

Send the teleport message on the same channel as the pose updates, and apply it before the poses that follow it, so
the interpolation does not slide the copy across the level between the two portals. Most layers also let you reset
the interpolation of the copy after the teleport (`PortalTraveller.LastTeleportDelta` gives the jump).

## Opening and closing

`Portal.OpennessChanged` is raised when the openness is set (duration 0) and when `Open`, `Close` or
`AnimateOpenness` start an animation (target, duration). Send it, and call `AnimateOpenness(target, duration)` on
the other machines. For a player joining late, send `Openness`, `OpenTarget` and `OpenTimeLeft`: set the openness,
then animate to the target over the time left.

## Animated outlines

Organic outlines move with `WormholeClock.Now` (namespace `UnknownPixel.Wormhole.Core`), which can be set: send the server's value when a player joins (and
now and then) so the outlines, and Live Edge crossings that follow the drawn edge, match everywhere.

## What is not replicated

Physics ghosts, the cut copies and the views through portals are local: each machine builds them from the poses it
has. Portals that move at runtime are moved by your layer like any other object.

## What to send

| What | When | Hook |
| --- | --- | --- |
| Traveller pose, teleport count, last portal's Id | every network tick | `TeleportSequence`, `TeleportCompleted` (`From.Id`) |
| Portal openness target and end time | when it changes, and to players joining | `OpennessChanged`, `OpenTarget`, `OpenTimeLeft` |
| `WormholeClock.Now` | to players joining, then every few seconds | `WormholeClock.Now` |
| Ids of portals and travellers spawned at runtime | in the spawn message | `Portal.Id`, `PortalTraveller.Id` |

## A traveller, step by step

The pattern of the sample, for any layer: put the teleport count in every pose message, and never blend two poses
that lie on either side of a teleport.

```csharp
// Owner (the server, or the client with authority), every network tick:
Send(new TravellerState
{
    Time = serverTime,
    Position = transform.position,
    Rotation = transform.rotation,
    Sequence = traveller.TeleportSequence,   // teleports so far
    From = lastFromId,                        // set in traveller.TeleportCompleted: teleport.From.Id
});

// Other machines (DetectCrossings = false, Rigidbody kinematic), each frame, playing states back in the past:
State a = StateBefore(renderTime), b = StateAfter(renderTime);
Reach(a);                                     // replays a's teleport if not done yet
Vector3 target = b.Position;
if (b.Sequence > a.Sequence)                  // a teleport lies between a and b:
{
    Portal exit = Portal.FindById(b.From).LinkedPortal;
    target = exit.TransformPoint(target);     // bring b back through the portal
}
transform.position = Vector3.Lerp(a.Position, target, t);

void Reach(State s)
{
    if (s.Sequence > applied)
    {
        Portal.FindById(s.From).Teleport(traveller, s.Sequence);   // pose, velocity, events, cameras
        applied = s.Sequence;
    }
}
```

The copy then crosses the opening like the original (it is sliced and shows its clone on the far side), goes
through once when playback reaches the teleport, and the next poses continue from there.

## Pitfalls

- **Interpolating across a teleport** slides the copy through the level between the two portals. Hand-written
  interpolation must stop at the teleport, as above. A stock network transform must be told: reset its
  interpolation right after `Teleport` (most have a teleport or snap call), or replace it on travellers.
- **Teleporting twice**: a copy that detects crossings itself, plus the replayed message, goes through twice. Untick
  **Detect Crossings** on every copy that does not own its traveller.
- **Message order**: a teleport sent on another channel than the poses can arrive after them. Send the count inside
  the pose message (as above), or on the same ordered channel, before the poses that follow it.
- **Physics on copies**: a copy whose Rigidbody still simulates fights the poses it receives. Make it kinematic on
  the machines that do not own it.
- **Runtime portals**: a portal created at runtime gets a new Id on each machine. Set `Id` from the spawn message
  before enabling it, or `FindById` finds nothing.
- **Players joining late**: send the portals' openness and the clock when they join. Their copies start at the
  current teleport count: do not replay earlier teleports.
