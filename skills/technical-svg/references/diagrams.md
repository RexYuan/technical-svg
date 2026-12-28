# Diagram construction

## Architecture and flows

Sketch a directed list of producers, transformations and consumers. Place the most important join on a central axis. Let parallel sources enter through separate ports. Align peers to a common edge, even when one needs two lines of type. In [architecture.svg](examples/architecture.svg), the central path is vertical, leaving the two side paths free for device-specific labels.

- Use a single reading direction for the primary flow. Give a decision a clear question and label the outgoing branches. Place retries and return paths in outer lanes.
- Reserve a distinct pattern for a different relationship, such as a dotted physical connection and solid control flow. Explain it in labels or a caption.
- Draw edges behind nodes. End a marker at the boundary by setting its refX to the tip coordinate, refY to the center, orient to auto and markerUnits to userSpaceOnUse. Allow space for the tip and border. A backwards end needs a reversed marker or auto-start-reverse.
- Prefer a label beside the longest segment. If a label must sit on an edge, create a deliberate gap with paper-colored backing and padding. Avoid painting through unrelated edges. Mark junctions explicitly and bridge crossings that do not join.

## Finite-state machines

Write one row per (source, input, destination). Check self-loops, parallel inputs, exceptional states and which transitions exist. If an overview and an ordered walkthrough are both requested, keep both.

[Overview](examples/display-states.svg) uses a dashed capsule for a universal rule. Use this only when the rule holds from every starting state. Standard initial and accepting notation has specific meaning. Add an incoming start arrow or double ring only when that meaning applies.

[Ordered walk](examples/verify.svg) uses the same state vocabulary in a two-by-two layout. Maintain an approved grid. Place a sequence number for every occurrence on its path. Share an edge only when endpoints and direction match and every input remains traceable. Put opposing directions on separate arcs when labels differ.

For a self-loop, pick two different points on the same circle. Draw the long external arc and aim its tip along the returning tangent. For a node centered at (100,100) with radius 40, try `M76 68 A30 30 0 1 1 124 68`. Reserve the space above for the arc and its label. Never leave an open stub.

Trace the numbers in order. The destination of step i must be the source of step i+1. Cross-check each pair against the source table. A repeated step is meaningful even when its arrow is shared.

## Sequence diagrams

Order participants by interaction and time from top to bottom. Give each message its own row, with a clear sender, receiver and verb. Keep replies distinct from calls and preserve event order across lanes. Make timeouts and alternatives explicit with labeled regions. Use activation bars only when execution duration matters. Verify a reader can identify who is waiting and which response releases them.
