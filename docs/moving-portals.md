# Moving portals

Portals can move, turn and change scale while the game runs: on platforms, doors, vehicles, or with **Portal Mover**.

![Moving portals](img/features/04_moving_portals.png)

## What moving changes

- **Crossings are relative to the portal.** A traveller is taken through when it goes from the front of the opening to
  the back *relative to the portal*. So a portal moving onto a traveller at rest takes it through, just like a
  traveller walking into a still portal. A portal moving away from what is behind it takes nothing.
- **Bodies keep their speed relative to the portals.** A Rigidbody's velocity relative to the entry portal comes out
  relative to the exit portal. A portal moving at 2 m/s onto a crate at rest flings the crate out of the linked portal
  at 2 m/s. A crate thrown into a portal moving away from it comes out slower.
- **Views, rays, sound and effects** follow the portal's pose every frame; nothing else to do.

## Jumps

A portal that moves more than 2 m (or more than its opening's size, if larger), turns more than 30°, or changes scale
more than 1.5x in one step has jumped. Nothing between the old pose and the new one is taken through. To move a
portal a short distance as a jump (re-placing it, not sliding it), call `portal.Warp(position, rotation)`.
`PortalPlacement.Place` does this already.

## Portal Mover

**Portal Mover** moves its object along a path and spins it, as a function of time.

- **Path**: points as offsets from the start position, in world axes.
- **Speed** in metres per second. **Loop**: PingPong, Loop (back to the start and round) or Once. **Ease** slows down
  into each point.
- **Spin**: degrees per second about the start pose's axes.
- `Play`, `Pause` and `Rewind` (back to the start as a jump). `Pose(seconds, …)` gives the pose at any time.

Physics steps see the pose at the fixed time and frames see the pose at the frame's time. The portal moves smoothly on
screen and pushes bodies at its true speed.

## Moving portals yourself

- For physics, move the portal in `FixedUpdate`, or in a way that gives its true pose at each fixed step (an animator
  in Animate Physics mode, or Portal Mover). A portal moved only in `Update` is seen by physics at the frame rate, and
  the speed it gives bodies is less exact.
- `portal.IsMoving` tells whether it moved since the previous frame. `portal.VelocityAt(point)` is the velocity of the
  portal's space at a point. Character controllers can add it to the velocity they keep after a crossing.
  Rigidbodies get it automatically.

## Limits

- What is carried through is decided at the traveller's probe (CharacterController) or centre of mass (Rigidbody). A
  portal sliding sideways along its own plane takes nothing, as nothing goes from its front to its back.
- While a body straddles a moving portal, the part out of the exit touches what is there. A crate pushed out onto a
  floor is slowed by friction, as it would be. Out into the air, it keeps its speed.

## Demo

`Demo_Moving`:

- A frameless portal slides back and forth over the floor. It takes crates at rest through, flinging them out of a
  raised gate at its own speed, and takes the player standing in its way.
- A portal spins on the spot. A laser shining through it sweeps a curved wall beyond its exit, like a lighthouse.
