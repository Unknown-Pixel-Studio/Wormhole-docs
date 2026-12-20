# A free-form portal in under a minute

1. **Create the pair.** *Tools > Wormhole > Create Portal Pair* (or right-click in the Hierarchy: *Wormhole > Portal
   Pair*). Two linked portals, A and B, appear in front of the Scene view. B takes its size and shape from A (Shape
   From Linked), mirrored: both ends are one sheet of paper. Edit A only.
2. **Put them on walls.** Select A, press *Place On Surface* in its inspector (or pick the tool in the Scene view
   toolbar) and click a wall. The portal faces out of the wall, its bottom edge on the floor, and the wall's collider
   is added to *Wall Colliders*. Do the same for B. Cut a rectangular hole in each wall the size of the portal (or
   use a free-standing gate).
3. **Size.** Drag the dots on the right and top edges in the Scene view, or set *Size*.
4. **Shape.** In *Shape*, pick *Ellipse*, *Polygon* (points in -1..1) or *Mask* (any texture; press *Bake Mask*).
5. **Make it organic (optional).** In *Shape*, set *Noise Amplitude* to a few centimetres (0.05 to 0.1), then tune
   *Frequency*, *Octaves*, *Speed* and *Seed*. The edge moves on both ends together. *Crossing* chooses between
   *Envelope* (travellers cross anywhere inside the shape grown by the amplitude: nothing ever catches on the moving
   edge) and *Live Edge* (only inside the edge as drawn; what pokes through between the edge and the envelope is
   pushed softly back).
6. **Build the rim.** Press *Build Rim*: colliders around the shape inside the wall's hole, and a plate drawing the
   wall over the rectangle outside the shape. Rebuild after changing the size or the shape.
7. **Check.** The inspector lists set-up problems (unlinked, scaled transform, missing rim, unbaked mask, amplitude
   too large...). *Tools > Wormhole > Validate Scene* checks every portal of the open scenes.

![Rectangle, ellipse, arch or your own polygon](img/shots/11_shapes.png)

8. **Camera and player.** Add **Portal Camera** to the camera that renders the scene, and **Portal Traveller** to the
   player (for a first-person player, set its **Probe** to the camera).

Press Play and walk through. Everything above is undoable.

The outline animation runs on `WormholeClock` (namespace `UnknownPixel.Wormhole.Core`): pause it with `WormholeClock.Paused = true`, or set
`WormholeClock.Now` to put every portal at the same time (replays, networking).
