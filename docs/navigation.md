# AI navigation through portals

Two components let NavMesh agents find and walk paths through portals. Unity's AI module is all they need; the AI
Navigation package (NavMeshSurface) is only one way to bake the NavMesh.

![NavMesh agents walking through portals](img/features/07_ai_navigation.png)

## Portal Nav Link

Add **Portal Nav Link** to one portal of a pair (**Add Component > Wormhole > Portal Nav Link**). In Play Mode it adds a
NavMesh link from the ground in front of this portal to the ground in front of the linked one. Paths from
`NavMesh.CalculatePath`, `NavMeshAgent.SetDestination` and the rest then go through the opening when it is the shorter
way, both ways.

| Setting | Default | Meaning |
| --- | --- | --- |
| Agent Type ID | 0 (Humanoid) | Agent type the link is for. For a second agent type, add a second link: Portal Nav Link on the other portal of the pair. |
| Area | 0 (Walkable) | Navigation area of the link. |
| Step Out | 0.6 m | How far in front of each portal the link ends. Keep it on the baked NavMesh. |
| Cost | 1 | Cost of going through, in metres of walking. The distance between the two portals is not counted. |
| Snap Radius | 1 m | Search radius to put each end on the NavMesh. |

- Bake the NavMesh as usual: the ground in front of each portal must be walkable. Leave the space behind the portals
  out (a wall, or nothing).
- The link follows portals that move, and is off while the portal is less than half open.
- Upright flat portals only. Floor, ceiling and sphere portals get no link.

## Portal Nav Agent

Add **Portal Nav Agent** next to the NavMeshAgent. When the agent's path reaches a portal link, it walks into the
opening at its own speed and turns as it goes, crosses, then goes on to its destination from the far side.

- With a **Portal Traveller** on the same object (recommended), the traveller does the crossing: the agent is cut at the
  opening, has its clone on the far side, and raises the teleport events like any other traveller.
- Without one, the agent is moved through when it reaches the portal plane.
- `IsCrossing` is true during the crossing, and `Crossings` counts the portals the agent has gone through.
- Other NavMesh links are crossed in a straight line, as Unity's automatic traversal would.

## Demo

`Demo_Navigation` has two rooms with no walkable way between them, joined by a pair of portals at a right angle. Three
agents follow a beacon that hops from room to room.

## Limits

- Portals of different scales: the agent is scaled with the crossing, but it keeps its NavMesh agent type. Bake an agent
  type for each size.
