# Diagram construction

## Architecture and flows

Sketch a directed list of producers, transformations and consumers. Place the most important join on a central axis. Let parallel sources enter through separate ports. Align peers to a common edge, even when one needs two lines of type. In [architecture.svg](examples/architecture.svg), the central path is vertical, leaving the two side paths free for device-specific labels. Typeset the hostname `diy` as a literal and keep “via” in the surrounding prose. [Narrow companions](compact.md) show how to preserve the paths when the layout is fixed.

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

Keep peer order stable across related views when possible. The existing overview puts PC on the left and the walk puts Mac there. Preserve approved layouts and compare by state name. Trace the numbers in order. The destination of step i must be the source of step i+1. Cross-check each pair against the source table. A repeated step is meaningful even when its arrow is shared.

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

## Systems and routing

- In the [transcription pipeline](examples/transcription-outputs.svg), the same waveform identifies the worker and its audio output. Use separate taps on a shared route when a producer emits several formats. Label the formats at the taps.
- In the [studio network](examples/studio-network.svg), the router serves a phone over Wi-Fi and a wired switch over Ethernet. Attach each line to its device and pair the wireless dash pattern with a label.
- Use the [arrival stream](examples/arrival-stream.svg) when independent consumers see the same event. The platform board and phone alert each connect directly to the stream. Neither waits for the other.
- In [distinct rows](examples/distinct-rows.svg), align the columns above and below the funnel so readers can spot the missing duplicate. Placing Store beneath Input on the left keeps the rows together. Use a white label on the dark funnel in both themes.
- In the [packet stack](examples/packet-headers.svg), keep the payload in place and prepend each header. The widths illustrate nesting and order. Use measured widths and include trailers for a byte layout.
- In [switch failover](examples/switch-failover.svg), repeat the same triangle of ports. Give a blocked link and a broken link different marks. Trace the working path after convergence.
- For a [patch panel](examples/patch-panel.svg), keep both rows in physical order and break the lower cable at each crossing. In the [source list](examples/patch-sources.svg), reorder the destination labels so each connection can be checked independently.

## Decisions and handoffs

- In the [release gate](examples/release-gate.svg), success runs straight down. A failed test sends the author back to a fresh push. For concurrent requirements, the [build graph](examples/parallel-build.svg) uses a join bar to show that both checks must finish successfully.
- Use the [merge graph](examples/git-merge.svg) to show ancestry. Follow both branches from the split and check that both parent lines meet the same merge commit.
- In the [print sequence](examples/print-sequence.svg), Queued and Complete reach the client at different times. Give each response a separate row and show the printer’s reply before the final notification.
- In the [playback machine](examples/playback-states.svg), separate the short Pause and Resume arcs. Route the longer Stop transition around the intermediate state to show that playback can end directly from Paused.
- Use [editorial swimlanes](examples/editorial-swimlanes.svg) to inspect responsibility and [numbered handoffs](examples/editorial-handoffs.svg) to check order. Match each action and its owner across both views, including consecutive steps by the same person.

## Structure and timing

- In the [vector editor hierarchy](examples/vector-types.svg), reserve the filled box for the class that defines the shared method. Give each subclass a small illustration of what makes it distinct, like the Bézier handles on Path and the selection box on Text.
- In the [library schema](examples/library-schema.svg), alternate the sides of the key connections. Check the one and many ends, and anchor each line at the matching field row.
- The [circular buffer](examples/circular-buffer.svg) keeps physical indices in order. Read from slot 4 across the wrap to slot 1. The next write goes to slot 2. Use separate pointers when the two positions matter.
- In the [project tree](examples/project-tree.svg), return the branch to the root indentation after the last source file. In the [breadth-first traversal](examples/breadth-first-search.svg), peers at the same depth instead share a horizontal level.
- For [serial timing](examples/serial-timing.svg), align each rising edge, sample dot and decoded bit on one vertical guide. Verify the word in time order.
- In the [request waterfall](examples/request-waterfall.svg), align starts and ends on the same millisecond scale. The 20 ms cache lookup overlaps the 50 ms query, so the illustrated request takes 80 ms in total.
- Trace the same byte in the [address translation](examples/address-translation.svg) and [memory maps](examples/memory-maps.svg). With 256-byte pages, the low eight bits stay fixed. Page 2 maps to frame 5, so `0x2A5` becomes `0x5A5`. Measure the offset from the top of each block. Recalculate the field split and mark positions if page size changes.

## Signals and feedback

- In the [audio loop](examples/loop-selection.svg), keep the full recording visible and align the first playback beat with the start of the selection. Define the excerpt once and reuse its waveform and beat labels at the same scale for each pass. Here three copies of beats 3 and 4 occupy exactly six beats.
- In the [parallel delay](examples/parallel-delay.svg), trace the direct path and the send into the summing point. The delay is fully wet, so the original pulse appears only once in the mix. Read down each time guide to check that the three fading echoes keep their timing and amplitude. The spacing is illustrative.
- In the [thermostat trace](examples/thermostat.svg), the heater starts off. It switches on at 19 °C at minutes 2 and 10 and off at 21 °C at minute 6. Follow the trace through 20 °C in both directions. The heater stays on while warming and off while cooling. Use the system’s actual thresholds and initial state when drawing a different controller.
- Trace both legs of a [range measurement](examples/range-sensor.svg). On the [time plot](examples/range-time.svg), distance from the sensor falls on the return even as total distance traveled increases. Divide round-trip travel by two for this stationary target.
- When a short [stereo baseline](examples/stereo-depth.svg) is exaggerated, dimension it explicitly. Measure [disparity](examples/stereo-disparity.svg) on matching pixel scales. With fixed cameras and rectified images, check that doubling depth halves the disparity.

## Circuits and logic

- Trace each electrical node before placing symbols. Put a dot at a connected branch and leave a clear gap at a crossing without a connection. In the [divider](examples/voltage-divider.svg), 5 V across 3 kΩ and 2 kΩ gives 1 mA with no load. In the [meter view](examples/divider-probes.svg), V touches the tap and COM touches the return. The ideal meter reads 2 V. Recheck the reading if the load or reference changes.
- Place a cursor at a value the reader can reproduce. The [charging circuit](examples/rc-charging.svg) uses an initially discharged capacitor and an ideal step. The [tangent](examples/rc-tangent.svg) reaches the final level at one time constant. The actual voltage there is only 63.2% of the step. Distinguish the construction line from the physical response by stroke pattern and label.
- In a [selector](examples/mux-selector.svg), use unlike input values so a swapped input is detectable. Keep the same input order and selection table in the [gate implementation](examples/mux-gates.svg). Follow both values of the select bit through the inverter, AND gates and OR gate.
- On a [priority encoder](examples/priority-encoder.svg), assert two inputs at once. Label the priority direction and check the valid bit separately from the winning index.
- For a [binary counter](examples/counter-timing.svg), put the initial value before the first edge. Read the bits in the order printed on the [state wheel](examples/counter-states.svg). Follow the last edge back to zero.
- For a [current divider](examples/current-divider.svg), check the common voltage across both loads. In the [flow view](examples/current-flow.svg), make widths proportional to current. Both branch widths together must match the incoming and returning widths.

## Processors and caches

- Decide what should remain stationary. Keep one [instruction](examples/pipeline-instructions.svg) on a row to inspect latency. Keep one [stage](examples/pipeline-stages.svg) on a row to inspect occupancy. Here three independent instructions take six cycles without stalls. A real stall would change the occupied cells. Leave unused slots visible.
- For a [direct-mapped cache](examples/cache-replacement.svg), derive the block number by integer division by the line size. The remainder after dividing that block number by the number of lines selects the line. The quotient is the tag. Here the reads at 0x24 and 0x34 both use line 1. Label the cells as byte addresses so readers can distinguish addresses from stored values.
- In [interleaved memory](examples/memory-banks.svg), give each bank a column. Outline two request groups of equal size and count distinct banks. State how many words each bank can serve per cycle before inferring latency.
- Label both coordinates in a [striped array](examples/disk-striping.svg). For the [lookup](examples/stripe-lookup.svg), check that stripe index times disk count plus disk index recovers the chunk number. This example uses zero-based indexing and no parity.

## Sampling and direction

- The [NPN switch](examples/npn-inverter.svg) keeps the same collector node in both bias states. Trace the pull-up path when the transistor is off. In the [timing view](examples/npn-timing.svg), carry the conducting interval through both signals. The high input and low output share an interval. These are idealized levels.
- Mark exactly which edge captures a signal. The [flip-flop trace](examples/flip-flop-timing.svg) includes a pulse wholly between two rising edges. The [event rows](examples/flip-flop-edges.svg) show why the third sample holds the previous value. Retain repeated samples. Include delays if the specification gives them.
- Define channel order, direction and counting mode for a [quadrature encoder](examples/encoder-phases.svg). Here A leads B going forward. Check the [state ring](examples/encoder-states.svg) in both directions. Each legal edge changes one bit and contributes one signed count in this example.
- In the [aliasing example](examples/sampling-alias.svg), compare both signals at every sample time. At four samples per second, the [phase advances](examples/sampling-phase.svg) are 90° and 450° per sample. Show the extra revolution before reducing the angle to its final position.

## Swaps and permutations

- The [heap tree](examples/heap-tree.svg) shows which comparisons lead to the root. The [array](examples/heap-swaps.svg) shows what each swap displaces. With zero-based indices the parent is at `(i - 1) // 2` for i greater than zero. Check each intermediate row and the final heap order.
- For [byte order](examples/byte-order.svg), use distinct bytes and keep addresses ascending. The [routes](examples/byte-routes.svg) connect equal bytes across two representations of the same word. Check both middle bytes as well as the two ends. The bits inside each byte keep their order.

## Decisions and state changes

- Keep competing matches visible in a [prefix table](examples/prefix-table.svg). In the [trie](examples/prefix-trie.svg), mark the last matching port along the path. For [lower bound](examples/lower-bound.svg), include duplicates and show the [next probe](examples/search-probes.svg) after equality. Check which endpoint is excluded.
- For [coalesced requests](examples/request-coalescing.svg), count each caller once and draw only one backend fetch. Line up the [waiting intervals](examples/shared-fetch.svg) at the shared reply. For [hard links](examples/hard-links.svg), keep the inode fixed as [one name disappears](examples/unlink.svg). Count references separately from objects.
- Pair a [split tree](examples/buddy-tree.svg) with an [address strip](examples/buddy-blocks.svg) when size and adjacency both matter. Account for the entire pool. Distinguish unused space inside an allocation from free space.
- Draw the [ready queue](examples/ready-queue.svg) immediately before each dispatch. Mark the front. Compare each run with the [timeline](examples/round-robin.svg). For a [lost frame](examples/retransmission.svg), show the [buffer](examples/receive-buffer.svg) after each arrival. A missing frame leaves a hole until the retry releases the waiting data.
- In a [weighted graph](examples/shortest-path.svg), leave room for the weight on every edge, including the link between the two intermediate nodes. Add costs along each route. Here three hops cost 5 while the two-hop routes cost 7 and 8.
- In a [tree rotation](examples/tree-rotation.svg), fix columns by sorted order and draw arrows from parent to child. Trace the subtree that changes sides. In [union by size](examples/union-by-size.svg), arrows point toward the root. Attach only the smaller root and check its descendants retain their parents.
- Carry the same stroke from the [canvas](examples/undo-canvas.svg) into the [history stacks](examples/undo-stacks.svg). Mark the top of each stack. Keep the vacated slot visible so the reverse action has a clear destination.

## Circuits and measured results

- Follow the [amplifier](examples/amplifier-feedback.svg) output back to the inverting input. For a balanced [bridge](examples/wheatstone-bridge.svg), align equal potentials in the [drop diagram](examples/bridge-drops.svg) even when resistances differ. Check both nodes against the same reference.
- In the [rectifier](examples/bridge-rectifier.svg), align zero crossings across both traces. In the [H-bridge](examples/h-bridge.svg), follow each closed diagonal from supply to return through the motor. Keep inactive branches legible.
- Trace each [carry](examples/ripple-adder.svg) to the next more significant stage. Put it over the receiving [column](examples/binary-carries.svg). For a [UART frame](examples/uart-frame.svg), separate framing bits and name the first bit transmitted. Check the byte in wire order.
- For [pulse width](examples/pwm-duty.svg), hold period and amplitude fixed to isolate duty. For [quantization](examples/adc-steps.svg), mark inclusive and exclusive ends. Count [passed thresholds](examples/adc-thresholds.svg) at an exact boundary as well as inside a bin.
- Place each [window](examples/averaging-windows.svg) under the original sample indices. For a trailing [mean](examples/moving-average.svg) without padding, start the trace at the last sample of the first complete window. Leave earlier positions empty.

## Following one item across views

- In [copy-on-write](examples/copy-on-write.svg), show which address still reaches the original frame. For a [cache line boundary](examples/cache-span.svg), place the split between bytes. Reset the [offset](examples/cache-offsets.svg) when the line advances and count every requested byte once.
- Pair [interrupt lanes](examples/interrupt-lanes.svg) with the [return stack](examples/interrupt-stack.svg). The suspended task stays on the stack while its lane is empty. Check that the two returns unwind in reverse order.
- In a [lock cycle](examples/lock-cycle.svg), distinguish holding from waiting with direction, line style and words. Read the [interleaving](examples/lock-order.svg) to check that both first locks are already held.
- Trace equal keys through the [merge](examples/stable-merge.svg). In the [cursor trace](examples/merge-cursors.svg), advance only the chosen run. When the keys tie, check the source order against the output.
- In a [token bucket](examples/token-bucket.svg), draw a token for each unit available before the burst. In the [balance](examples/token-balance.svg), record the result after each event, including a rejection that leaves the count unchanged.

## Logic and signals

- Trace each output of the [NOR latch](examples/nor-latch.svg) back to the opposite input. Use a crossing gap. In the [timing view](examples/latch-timing.svg), compare the two low-input intervals on either side of reset.
- For the [Karnaugh map](examples/karnaugh-corners.svg), preserve Gray order across the seam. In the [reordered map](examples/karnaugh-row.svg), check that exactly the same four input combinations are true after changing the row and column variables.
- In the [shift register](examples/shift-register.svg), follow the first 1 across the stages. Compare each row with the levels just after the [clock edge](examples/shift-timing.svg). Keep every stage on its own line.
- The [ideal transformer](examples/transformer.svg) uses a resistive load. Count turns on both sides. Compare the [power areas](examples/transformer-power.svg) using equal units per cell. State the load assumption before equating volt-amperes with watts.
- Read [low-pass gain](examples/low-pass-gain.svg) on a logarithmic frequency axis. At the same frequency measure the [lag](examples/low-pass-phase.svg) as a fraction of a cycle. Use a linear time axis for that measurement.
- In the [debounce trace](examples/debounce-trace.svg), show sample dots even when the level repeats. Follow the [streak](examples/debounce-count.svg) through a reset one sample short of confirmation.
- Measure [overshoot](examples/overshoot.svg) above the final level as a fraction of the step. Give the [signed deviations](examples/response-error.svg) a zero baseline and retain each turning time.
- For [convolution](examples/convolution-overlap.svg), label the weights and show where the window extends beyond the data. Here the weights are symmetric. For an asymmetric kernel reverse its order before sliding and verify both end samples.
