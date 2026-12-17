# Diagnostics window

**Tools > Wormhole > Diagnostics** shows every portal, traveller and portal camera of the open scenes on one page,
with every set-up problem found. Click a name to select the object.

## What it shows

- **Problems**: everything the portal inspector reports (links, scale, shape, wall colliders, identifiers), plus
  checks on travellers:
  - a traveller bigger than every linked portal opening, which cannot pass through any of them (a character
    controller is measured with its skin width);
  - a first-person traveller whose probe is empty, so it crosses at its feet after the camera has already seen behind
    the portal;
  - a probe that is not part of the traveller;
  - a Starter Assets controller without its Starter Assets Portal Traveller adapter;
  - portals in the scene but no Portal Camera to draw them.

  Notes (such as "no wall colliders") are hidden until you press **Show notes**.
- **Portals**: opening size in metres, the portal it leads to, and in Play Mode its openness and whether it moves.
- **Travellers**: how each crosses (physics, or the probe it watches). In Play Mode, also:
  - its number of crossings and the last one (from, to, how long ago; speed in and out for physics travellers);
  - the portals whose zone it is in. Inside a zone the portal's wall colliders are ignored for it. A traveller that
    bumps into a portal while outside every zone has its wall colliders or its size to check.
- **Portal cameras**: in Play Mode, the views rendered in the last frame (and how many used oblique clipping), the
  portals visible, the CPU time of portal rendering, and the portal the camera is carried through, if any.
- **Systems** (Play Mode): CPU time of the crossing update and whether it ran as Burst jobs, memory held by portal
  render targets, and managed memory allocated by Wormhole since start.

The page refreshes four times a second in Play Mode, and whenever the hierarchy changes in Edit Mode.

## Copy Report

**Copy Report** puts the whole page on the clipboard as plain text: the Unity version, every object with its state,
and every problem. Paste it into a bug report.

## From scripts

`WormholeDiagnostics` (run time) gives the same statistics, and `WormholeDiagnostics.PortalZones` gives the zones a
traveller is in. In the editor, `WormholeDiagnosticsReport.Collect()` takes the page, and `ToText()` writes the report.
