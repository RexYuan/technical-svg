# Diagram construction

## Architecture and flows

Sketch a directed list of producers, transformations and consumers. Place the most important join on a central axis. Let parallel sources enter through separate ports. Align peers to a common edge, even when one needs two lines of type. In [architecture.svg](examples/architecture.svg), the central path is vertical, leaving the two side paths free for device-specific labels.

In the [tile cache](examples/tile-cache.svg), the highlighted cell of the input map is the exact tile returned at the bottom. Both instances share one drawing. The hit and miss branches end at separate ports on the same return node. Only a miss writes to the cache. Trace both routes and check that the short path bypasses the write.

- Use a single reading direction for the primary flow. Give a decision a clear question and label the outgoing branches. Place retries and return paths in outer lanes.
- Reserve a distinct pattern for a different relationship, such as a dotted physical connection and solid control flow. Explain it in labels or a caption.
- Draw edges behind nodes. End a marker at the boundary by setting its refX to the tip coordinate, refY to the center, orient to auto and markerUnits to userSpaceOnUse. Allow space for the tip and border. A backwards end needs a reversed marker or auto-start-reverse.
- Prefer a label beside the longest segment. If a label must sit on an edge, create a deliberate gap with paper-colored backing and padding. Avoid painting through unrelated edges. Mark junctions explicitly and bridge crossings that do not join.

## Finite-state machines

Write one row per (source, input, destination). Check self-loops, parallel inputs, exceptional states and which transitions exist. If an overview and an ordered walkthrough are both requested, keep both.

[Overview](examples/display-states.svg) uses a dashed capsule for a universal rule. Use this only when the rule holds from every starting state. Standard initial and accepting notation has specific meaning. Add an incoming start arrow or double ring only when that meaning applies.

[Ordered walk](examples/verify.svg) uses the same state vocabulary in a two-by-two layout. Maintain an approved grid. Place a sequence number for every occurrence on its path. Share an edge only when endpoints and direction match and every input remains traceable. Put opposing directions on separate arcs when labels differ.

For a self-loop, pick two different points on the same circle. Draw the long external arc and aim its tip along the returning tangent. For a node centered at (100,100) with radius 40, try `M76 68 A30 30 0 1 1 124 68`. Reserve the space above for the arc and its label. Never leave an open stub.

For any shape, choose separate boundary points and extend the curve outside the node before returning. In [seat reservations](examples/reservation.svg), a fictional ticketing product uses amber, ticket silhouettes and Arial. Seat B12 stays on the same perforated stub while its status changes. Preserve those project conventions. The renewal loop enters the right side of Held, expiry and cancellation share a return to Free, and payment leads to Sold. The incoming start arrow is intentional.

Trace the numbers in order. The destination of step i must be the source of step i+1. Cross-check each pair against the source table. A repeated step is meaningful even when its arrow is shared.

## Sequence diagrams

Order participants by interaction and time from top to bottom. Give each message its own row, with a clear sender, receiver and verb. Keep replies distinct from calls and preserve event order across lanes. Make timeouts and alternatives explicit with labeled regions. Use activation bars only when execution duration matters. Verify a reader can identify who is waiting and which response releases them.

The [640 px export](examples/export.svg) uses solid calls and dashed replies. The same job identifier, `#42`, travels from the initial reply through both deliveries. This distinguishes a retry from a new job. The [360 px version](examples/export-compact.svg) splits after acceptance, repeats the queue as a visual anchor and drops inactive lanes. The client can stop waiting at step 4. Only the worker’s final acknowledgement ends delivery. Compare each arrow against this event list in both layouts.

| Step | Sender | Message | Receiver |
| ---: | --- | --- | --- |
| 1 | Client | Submit export | API |
| 2 | API | Enqueue job | Queue |
| 3 | Queue | Job ID | API |
| 4 | API | 202 Accepted | Client |
| 5 | Queue | Deliver job | Worker |
| 6 | Worker | Retry later | Queue |
| 7 | Queue | Redeliver job | Worker |
| 8 | Worker | Acknowledge | Queue |
