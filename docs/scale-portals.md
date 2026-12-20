# Portals of different scales

Give the two portals of a pair different uniform scales (the scale of the portal's Transform) and what crosses
changes size: a 0.5-scale portal linked to a 2-scale portal makes everything coming out four times bigger, and
everything going back four times smaller.

![Giant on one side, die-sized on the other](img/shots/04_scale.png)

- Keep the scale uniform (x = y = z). Set the opening itself with **Size**; the opening in the world is
  Size x scale. The validator reports a non-uniform scale as an error.
- The view through the portal is the other world seen at the pair's scale, with no seam on the outline.
- **Rigidbodies**: size, mass (volume: scale cubed) and velocity are scaled when the centre of mass crosses.
  Collisions on the far side while straddling are relayed back with the matching factor.
- **Character controllers and other travellers**: the traveller's transform is scaled after the teleport, so
  its colliders, CharacterController and child cameras follow. A custom `IPortalTraveller` handler places the
  traveller as before; `PortalTeleport.Scale` gives the factor, to scale its own speeds, heights or look
  values. The near and far clip planes of the traveller's cameras are scaled with it.
- `Portal.ScaleToLinked` gives the factor from scripts.

Gravity, jump height and walking speeds are game values: scale them in your controller with
`PortalTeleport.Scale` if the game needs it (the demo player's height and eyes follow its transform; its walking speed
does not change).

The Demo_Shapes scene has a scale pair: the small golden arch (0.5) on the main path opens on the giant arch (2)
in the second courtyard.
