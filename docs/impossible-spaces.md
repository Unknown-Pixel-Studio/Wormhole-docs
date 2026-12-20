# Impossible spaces kit

Ready-made spaces that cannot exist, built from boxes and portals. Create them from **GameObject > Wormhole >
Impossible Spaces**, or from code with `ImpossibleSpaces`.

![Bigger On The Inside: a hut that opens onto a vast hall](img/shots/01_bigger_inside.png)

| Space | What it is |
| --- | --- |
| **Bigger On The Inside** | A 3 m hut whose door opens into a 16 m room. The same door leads back out. |
| **Looping Corridor** | A corridor whose far end brings you back in at its start. Looking down it, it goes on forever. |
| **Overlapping Rooms** | A hallway with two doors. Behind them are two different rooms in the very same place. |

## From code

```csharp
var options = new ImpossibleSpaceOptions { Walls = myWalls, Floor = myFloor, Accent = myAccent };
ImpossibleSpace hut = ImpossibleSpaces.BiggerOnTheInside(position, rotation, options);
```

`ImpossibleSpaces.Build(kind, position, rotation, options)` does the same for any kind. Each call returns the new
object's `ImpossibleSpace`, which holds its `Kind` and its `Portals`. Building at runtime works too, for procedural
levels.

## Options

- **Floor, Walls, Accent**: materials. Accent is used for the second place: the large room, or room B. Empty
  Walls: the render pipeline's default material. Empty Floor or Accent: the Walls material.
- **WallThickness**, **DoorSize**.
- **OuterSize / InnerSize** (hut, room), **CorridorSize** (length, height, width), **RoomSize** (each overlapping
  room).
- **FarOffset**: where the places reached through portals are built, relative to the space (400 m along z by default).
  Keep it clear of the rest of the level.
- **Ceilings**: roofs over the rooms and a ceiling over the corridor. Rooms with roofs are darker inside: add lights.

## Making them yours

The pieces are plain primitives under the space's root, grouped by place. Move, restyle or replace them with your own
art. Keep each portal's **Wall Colliders**: they are the walls around the opening and the plug behind it, which
travellers pass through while crossing.

- Keep anything without a collider more than 5 cm behind an exit opening. Geometry in that band shows in the view.
- The far places are real places. Lights, sounds and physics there work as anywhere else, and they show through the
  doors.
- In the looping corridor, the view shows as many corridor lengths as the quality profile's recursion depth allows.

## Demo

`Demo_Impossible` has one of each.

- The corridor is striped, so you can see it repeat.
- The large room has a row of crates.
- Room A has a red pillar and room B a blue one, in the same spot.
