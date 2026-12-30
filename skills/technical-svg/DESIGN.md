---
version: alpha
name: Technical SVG
description: A visual system for precise, compact diagrams and icon families in light and dark documentation.
omitted:
  - section: motion
    reason: Static illustrations
colors:
  light:
    paper: "#ffffff"
    text: "#18293c"
    connector: "#374b61"
    secondary: "#374b61"
    surface: "#f7f9fc"
    border: "#90a2b8"
    strong-border: "#708097"
    accent: "#2655bf"
    on-accent: "#ffffff"
    active: "#e4f7f1"
    active-border: "#0a8172"
    idle: "#eff1fb"
    idle-border: "#6571a3"
    focus: "#162e46"
    on-focus: "#ffffff"
    warning: "#9a4b12"
    warning-surface: "#fff2dc"
  dark:
    paper: "#0d1117"
    text: "#edf3fa"
    connector: "#afc1d5"
    secondary: "#cbd8eb"
    surface: "#151e2c"
    border: "#7088a4"
    strong-border: "#9eb1c9"
    accent: "#9abaff"
    on-accent: "#0b2046"
    active: "#103430"
    active-border: "#48c8b1"
    idle: "#21283e"
    idle-border: "#9ba9df"
    focus: "#1e3e62"
    on-focus: "#ffffff"
    warning: "#ffc07e"
    warning-surface: "#412b19"
typography:
  node:
    fontFamily: "Helvetica Neue, Arial, sans-serif"
    fontSize: 15px
    fontWeight: 600
  label:
    fontFamily: "Helvetica Neue, Arial, sans-serif"
    fontSize: 14px
    fontWeight: 500
  literal:
    fontFamily: "ui-monospace, Menlo, Consolas, monospace"
    fontSize: 14px
    fontWeight: 600
    letterSpacing: -0.2px
rounded:
  key: 4px
  node: 8px
spacing:
  unit: 4px
  inset: 12px
  gutter: 24px
components:
  keycap:
    typography: "{typography.literal}"
    rounded: "{rounded.key}"
  node:
    typography: "{typography.node}"
    rounded: "{rounded.node}"
    padding: "{spacing.inset}"
---

## Overview

Make the mechanism visible. A reader should be able to point to where a choice happens, which part changed or how two things fit. Use quiet surfaces, precise linework and enough open space to follow the connections. Map project tokens to the roles below and respect established notation.

## Visual benchmarks

[Architecture](references/examples/architecture.svg) sets the standard. The small keypad echoes the real device. The terminal has a prompt, the agent a pulse, and the monitor a stand. The dark script joins two command sources. Its uninterrupted central axis separates local and remote control, and dotted video paths arrive at their own ports. A reader can distinguish how the monitor is controlled from how it gets a picture before reading every label.

[Display states](references/examples/display-states.svg) and [verification](references/examples/verify.svg) carry one vocabulary across two different questions. The sun and moon identify power even without color. Key faces distinguish physical actions from state names. In the walk, shared arcs preserve repeated steps, the crossing gap excludes a junction, and the numbers sit beside the commands they qualify.

## Choose by relationship

Start with what stays fixed as the eye moves through the drawing. Give a port, row, instant in time or part outline a stable position or repeated mark. Use the strongest contrast for what the reader needs to find. Combine ideas at different scales when useful. A process can follow a single path while one step opens up to show aligned input and output records.

| Reader’s question | How to arrange the drawing |
| --- | --- |
| Where does each connection go? | Put the source where its branches can leave cleanly. Attach lines to [device ports](references/examples/studio-network.svg) or the exact [matching fields](references/examples/library-schema.svg). Allow a route to change sides to reach its real endpoint. |
| Who receives what? | Use a shared line with separate taps for [multiple outputs](references/examples/transcription-outputs.svg). Label each format at its tap. For a [broadcast](references/examples/arrival-stream.svg), show the common event once and let each consumer connect independently. |
| What happens on a retry or return? | Give the usual path a straight run. Put a [retry](references/examples/release-gate.svg) in the side margin. Keep reciprocal actions close and give a [long return](references/examples/playback-states.svg) its own lane past the states it skips. |
| Do branches meet, and why? | Keep a continuing [branch](references/examples/git-merge.svg) straight and bring the other parent into the merge. Where work must wait for **all** inputs, draw and label a [synchronization bar](references/examples/parallel-build.svg). |
| Who acts next? | Keep participants in stable [lanes](references/examples/editorial-swimlanes.svg) for responsibility or [lifelines](references/examples/print-sequence.svg) for messages and replies. For an audit of order, align [numbered actions and owners](references/examples/editorial-handoffs.svg) in columns. |
| What belongs together? | Use [indentation](references/examples/project-tree.svg) for ownership, [aligned levels](references/examples/breadth-first-search.svg) for equal distance and a [shared parent](references/examples/vector-types.svg) for inherited behavior. A group boundary should convey something the spacing cannot. |
| What changed or stayed in place? | Hold the [payload](references/examples/packet-headers.svg) against one edge as headers accumulate. Keep [filtered rows](references/examples/distinct-rows.svg) in matching columns. Keep [addresses](references/examples/circular-buffer.svg) in order and show wraparound with a separate path. |
| What coincides or overlaps? | Align [samples](references/examples/serial-timing.svg) with the edges that capture them. Plot [durations](references/examples/request-waterfall.svg) on one scale with units. When only order is known, use event rows and omit the time scale. |
| How does a signal affect the result? | In the [delay mixer](references/examples/parallel-delay.svg), keep the routing small and give the input tracks and sum a shared time axis. In the [thermostat](references/examples/thermostat.svg), drop guides from threshold crossings to changes in heater state. |
| Which path is active? | Keep the unused branch visible in a [selector](references/examples/mux-selector.svg). Carry the selected input through the [gates](references/examples/mux-gates.svg) to the same output and mark the corresponding row in the table. |
| What is inside a part? | Mark the cut on the [outside view](references/examples/via-section.svg). Carry the openings and contact surfaces through the cut. Use an [exploded view](references/examples/via-exploded.svg) when the reader needs to follow how the layers connect. |
| How do parts fit or operate? | Align [controls](references/examples/transport-controller.svg) with their labels. Project the same mounting points through [exploded layers](references/examples/drive-exploded.svg) to explain fit. Use [flat views](references/examples/drive-parts.svg) to compare outlines and ports. |

For an unfamiliar subject, try changing one important fact. If a skipped step, different sample time or moved connector would only require editing a caption, find a way to show that fact in the geometry. Take shape names as hints. A ring suits a rotary dial where angle matters. A strip makes the physical addresses of a circular buffer easy to scan.

## Show the same facts two ways

Combine views when the reader needs to look back and forth. In a signal diagram, repeat a pulse at the same horizontal position wherever it occurs at the same time. Leave an empty interval where a component contributes nothing. For a continuous measurement controlling a switch, align the curve and the state strip in time. Keep their vertical scales independent. Test the same reading on the way up and down to see whether the previous state matters.

Choose the axis that lets the reader follow a sample without turning a corner. The slider in the [slider-crank](references/examples/slider-crank.svg) moves horizontally, so each pose shares a row with its point on the travel curve. The [cam follower](references/examples/eccentric-cam.svg) moves vertically, so each pose sits above its angle on the lift curve. The plot can magnify a small motion. Label its scale and keep the sample positions aligned. At 90° and 270° the follower has the same height, but the cam center changes sides and the slope reverses.

When two views explain the same event, keep a landmark fixed. In the [instruction schedule](references/examples/pipeline-instructions.svg) and [hardware schedule](references/examples/pipeline-stages.svg), cycle 3 occupies the same column number. The row changes from an instruction to a stage. Highlight the same cycle in both so the reader can check which instruction each stage holds.

Separate views when they answer different questions or need different geometry. Match the level of detail to the question.

- **Measurement or explanation.** A [divider schematic](references/examples/voltage-divider.svg) makes the voltage drops easy to add. A [probe view](references/examples/divider-probes.svg) shows exactly where each lead lands. Preserve the two measured nodes even if their locations change.
- **Shape or dimension.** A [plan](references/examples/flange-plan.svg) reveals true spacing. An [inclined view](references/examples/flange-oblique.svg) reveals depth. Project all holes with the same transform and keep dimensions in the part’s coordinate system.
- **Operation or location.** The [address lookup](references/examples/address-translation.svg) sends the changing field through a table and lets the unchanged field pass straight through. The [memory maps](references/examples/memory-maps.svg) place a mark at the same fractional depth in two different blocks. Choose the first to explain the calculation and the second to locate the result.
- **Contact or motion.** The [front view](references/examples/gear-reduction.svg) exposes tooth counts and the point of contact. The [angled view](references/examples/gear-shafts.svg) reveals the shafts and compares turns over one second. Apply one projection to the whole mechanism. Keep labels level and clear of the moving parts.

Cross-check the views with one shared quantity. A byte keeps its offset and a pulse keeps its arrival time. For rates and totals, name the interval in each view. The [belt drive](references/examples/belt-drive.svg) shows two turns of the small pulley. The [travel comparison](references/examples/belt-travel.svg) shows one. Compare distances per turn before checking the totals.

## Move between the whole and a detail

Pick a feature the reader can recognize at both scales. In the [radial engine](references/examples/radial-engine.svg), repeat the fins and paired covers around the crankcase. Keep that profile in the [section](references/examples/cylinder-section.svg) so the reader can place the piston inside one of the seven cylinders. Enlarge the part until the smallest relevant joint is clear. Labels stay at reading size.

Change viewpoint when the outline hides the answer. The [excavator profile](references/examples/excavator.svg) exposes the bucket hinge. Looking into the [bucket](references/examples/excavator-bucket.svg) separates all five teeth. Keep the attachment points, relative sizes and wear surfaces consistent. At the new angle, check which edges disappear behind the near face.

Use the setting to explain an interaction. The river and tug show what the [bridge](references/examples/bascule-bridge.svg) clears. Its pier gives both positions one fixed pivot. Draw the current pose in full, keep only the earlier outlines needed for comparison and distinguish them by line pattern. Trace each arc from its own moving feature about the common pivot. Keep leaders clear of both poses and the space swept between them.

## Choose a view that exposes the contact

Ask where two surfaces first touch. In a [valve section](references/examples/ball-valve-section.svg) one straight cut shows both seats against the ball and the passage between them. An inclined view earns its depth when it separates features that coincide head on. The [chuck face](references/examples/chuck-face.svg) shows three contacts. The [raised jaws](references/examples/chuck-jaws.svg) show how far the jaws stand above their guides. Project every part and its mounting points together.

Keep scale consistent within a view. If a small part needs more room, mark the region on the whole object and enlarge it as a unit. The [stern detail](references/examples/stern-detail.svg) scales the hull, shaft, propeller and rudder together. The gap above the blade tip survives the enlargement. Set type and line weights for the final reading size.

Use flat fills to separate materials and a narrow second tone to distinguish a lip, recess or turned edge. Reserve contrast for the working boundary. In the [brake section](references/examples/brake-clearance.svg), the small gaps beside the disc need to read more clearly than the caliper housing. Keep reflections, gradients and background detail off that boundary. If a gap is exaggerated, say so.

## Keep the viewpoint consistent

Choose one viewing direction for each drawing. A [dashboard elevation](references/examples/dashboard.svg) shows which controls sit above one another. A [cabin plan](references/examples/cabin-plan.svg) shows which sit ahead of the seats. The wheel looks round from the front and foreshortened from above. If some parts need a second viewing direction to read clearly, give them a separate view with a shared landmark.

In an exploded view, move each layer as a unit along a common axis. Imagine sliding the layers back together. In the [coupe plan](references/examples/coupe-plan.svg), all four battery mounts must meet their holes at once. A matching outline alone can hide a reversed part.

Let the question set the extent of a scene. In the [charging scene](references/examples/charging-rear.svg), the ground line makes the cable clearance visible. The post and the plug establish the two endpoints. Leave open space around the bend so the eye can follow the whole cable.

## Keep track of the same item

- **Choose what to hold still.** If links change but order survives, give each item a fixed column. In the [tree rotation](references/examples/tree-rotation.svg), one quiet band runs through both copies of key 25. The incoming arrow switches sides. If order itself changes, keep the slots fixed and carry the item’s mark with it.
- **Fix the viewing direction.** Give the reader a landmark before asking them to compare sides. The [connector keys](references/examples/connector-faces.svg) stay at the top while pin 1 changes sides. In the [robot grid](references/examples/robot-coordinates.svg), the arrow on the chassis defines forward. Put the displacement on that same grid.
- **Show a local change in context.** Keep enough of the original structure to identify the changed field. The [copied page](references/examples/copy-on-write.svg) retains the same slot in both rows. The [convolution window](references/examples/convolution-overlap.svg) moves while the input stays fixed. Leave the partial overlaps at both ends visible.
- **Give equal values distinct identities.** Carry a suffix, notch or other persistent mark through a tie. In the [stable merge](references/examples/stable-merge.svg), the labels 4a and 4b reveal which input arrived first even if the colors disappear. Use the [cursor view](references/examples/merge-cursors.svg) to inspect the decision.
- **Pair the physical view with a different way to check it.** Follow one tooth in the [pinion](references/examples/rack-pinion.svg) and compare its motion with [rack travel](references/examples/rack-travel.svg). When a reader can already verify the result on the object, put the marks there and leave out a redundant conversion table.

## Make the result readable

- **Show why the tempting choice loses.** Put costs on the edges of a [weighted graph](references/examples/shortest-path.svg). Keep both two-hop paths legible so a reader can check why three hops cost less. On a [priority encoder](references/examples/priority-encoder.svg), distinguish the losing high input from both the winner and the inactive inputs. Use a second view for a question the first leaves open, such as the order of evaluation.
- **Keep the evidence in view.** To read a [serial byte](references/examples/uart-frame.svg), put the samples directly on the waveform. To reverse a [motor](references/examples/h-bridge.svg), leave all four contacts visible in both states. A decoded value or a direction arrow works as a check after the reader has traced the cause.
- **Give a small consequence a small plot.** The [amplifier](references/examples/amplifier-feedback.svg) uses the space inside the bend of the feedback path for a gain plot. The [rectifier](references/examples/bridge-rectifier.svg) needs two full traces to compare half cycles, so they share the width beneath the circuit. Size each view by the marks the reader must distinguish.
- **Match the scale to the question.** Equal rows show successive [dispatch decisions](references/examples/ready-queue.svg). Proportional lengths show [elapsed time](references/examples/round-robin.svg). Mark which side of an event the snapshot represents. Check a short interval or a partly filled slot to catch misleading spacing.
- **Make a comparison measurable.** Two [lever arms](references/examples/lever-balance.svg) have different lengths and forces. In the [area view](references/examples/moment-areas.svg), each cell stands for the same product of units. Count cells to recover the equal moments. For a close coincidence, [enlarge the gap](references/examples/vernier-detail.svg) and keep a shared reference tick.

## Compare causes and results

- **Same constraint, different effects.** Choose a mark for the shared quantity and let the rest vary. A guided plate gives two [springs](references/examples/parallel-springs.svg) the same extension. Read all three [forces](references/examples/spring-forces.svg) at one horizontal coordinate. For [pistons](references/examples/piston-volume.svg), equal volume means a wider piston moves a shorter distance. Preserve the product of area and travel.
- **Same result, different geometry.** Repeat the subject at the same scale and orientation when an overlay would hide either silhouette. Keep the origin and target in the same place within each view. In the [robot arm](references/examples/robot-arm.svg), the elbow moves to the opposite corner while the two joint readings stay in aligned columns.
- **Same readings, different histories.** Put the observations on shared guides. Let the unsampled interval show what the readings leave out. In the [sampling comparison](references/examples/sampling-alias.svg), both sets of dots agree even though the curves differ. Draw a continuous path between measurements only when the source or a stated model supports it.
- **Same items, different order.** Keep positions fixed and move the values. For [swaps](references/examples/heap-swaps.svg), each row shows the result of one operation. For [byte order](references/examples/byte-routes.svg), only the endpoints represent stored layouts. Separate crossing lines with a small gap and omit intermediate cells unless they represent real states.

## Colors

Start with ink and paper. Use blue for a sequence or selected path, teal and indigo for contrasting states, and amber for heat or an exception such as a rejected row. Assign each color one meaning within the drawing. Carry it from a mark to its label and route. Pair color with a word, symbol, pattern or shape.

When a controller, decision or transformation dominates, give its actual shape the navy `focus` fill. Set the primary label directly on it in white (`on-focus`) in **both** themes. Check the usable width at the text baseline inside a taper. Equal peers can share a quieter treatment with no dominant block. Use `strong-border` for essential boundaries and `border` for secondary outlines. Match arrowheads to their edges and crossing gaps to the paper.

Define light defaults and override semantic classes in `@media (prefers-color-scheme: dark)` inside the SVG. Adapt the cutouts, badge text and keycaps too. Physical objects may keep material colors in both themes. Inline glyphs can inherit `currentColor`. An external image cannot depend on its host's CSS variables.

## Typography

Use semibold names and lighter relationship labels. Put a verb beside the segment it explains and a value beside the mark it measures. Use the literal face for commands, aliases, filenames, state identifiers and data values. Use tabular numerals on step badges. Leave room for fallback fonts and position multiline text with explicit tspan offsets.

Check the smallest essential type at the narrowest embed, including step numbers and overrides at each breakpoint. For a proportional, width-constrained view, estimate `font size × displayed width / viewBox width`. Include local transforms. If height constrains the view, use the actual rendered scale.

Use 12 CSS px as a review trigger when the project has no minimum. Check the actual render even above this size. At 360 px, a 14 px label in a 640-unit canvas becomes 7.9 px. The [two-phase export](references/examples/export-compact.svg) keeps 14 px labels by splitting time into two panels. Compare the ordered events before and after. For a fixed layout, state the supported width and offer a [narrow companion](references/compact.md).

## Layout and spacing

Block out a compact drawing at its narrowest useful width. At 360 px, let it grow taller when another column would squeeze names or routes. Use the 4 px rhythm at the primary design width. Allow 12–16 px inside nodes. Align geometry, then center asymmetric glyphs and visible text by eye. Keep the outer margin at least as wide as the largest marker or keycap overhang.

In the filter, Input and Store share the left margin so the rows and funnel have one uninterrupted axis. The last arrow goes back left. Use that fold when it preserves a comparison or shortens a route. If it could be mistaken for feedback, keep the destination ahead. Reserve clear lanes for labels and turns before placing secondary artwork.

Where several connections converge, give the endpoint a precise meaning. A line aimed at a register, contact or field must reach that feature. When an entire range moves as a unit, bracket the range first, as in [cache replacement](references/examples/cache-replacement.svg). A line leaving the last byte alone can imply that only that byte moves.

Use spacing to group peers. Keep the canvas open around the subject. Add a frame, heading or legend inside the drawing only when it contributes information the surrounding page and nearby labels cannot supply.

## Shapes

Choose a silhouette that explains the operation. A funnel narrows where fewer rows emerge. A waveform on a worker reappears in its audio output. For abstract relationships, the trace, tree or join can carry the whole idea. Use circles for states and softly rounded rectangles for components when the domain has no more informative form. Leave standalone objects on the paper when their outlines already identify them.

For a new object, draw the profile and the feature that distinguishes it from its closest neighbor. The studio switch has a row of notched sockets. The router has antennas, and its radio waves repeat on the phone. Derive these details from the subject. Skip generic icons added just to fill space.

Keep the distinguishing detail as you reduce visual weight. In the vector hierarchy, Path keeps its control points and Text its selection handles. The miniatures span roughly a third of the parent’s width apiece. Their labels share a baseline. Size a new pair by visible mass, simplify interior detail first and keep labels full size. Avoid making every object an equally prominent card.

Aim for 1.5–2 px strokes at the intended size. Use consistent caps and joins, crisp bends for precise branches and smooth arcs for returns. Reuse the same geometry for a recurring object. Change only the parts that change meaning.

## Components

For a key binding in a diagram, place the monospace label on a small rounded face over a base 2 px taller. Center it on the face. Add the action beside an unfamiliar binding. For physical hardware, preserve the actual engraving and proportions. Give code literals a quieter flat background to distinguish them from keys. Reuse geometry with `defs` and `use`.

## Do's and Don'ts

- At a glance, check what draws the eye first. If a secondary illustration wins, reduce its area or fill. If the drawing could explain an unrelated process by swapping names, bring a real part, value or operation into the geometry. Preserve standard notation where it already explains the relationship.
- At actual size, follow the least obvious route or compare a specific pair of marks. Check the exact endpoint, direction, scale and any implied wait or dependency. Count both the repeated features and the spaces between them. Six [fins](references/examples/fin-spacing.svg) leave five internal gaps. Verify reading order without relying on color.
- Compare light and dark previews side by side. Check boundary joins, marker tips, crossings, label contrast, margins and cropped content.
- Do not shrink dense labels to fit a phone. Reflow the arrangement or provide a compact companion view. Preserve the full semantics.
- Avoid external fonts, scripts, bitmap artwork and foreignObject in portable SVGs.
