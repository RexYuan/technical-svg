# SVG gallery

[← Back to technical-svg](README.md) · [Installation](README.md#install-in-codex) · [Design guide](skills/technical-svg/DESIGN.md)

Each example name opens the editable SVG. Start with [the original drawings](#the-uwu-display-originals) or jump to [general-purpose examples](#general-purpose-examples).

## The uwu-display originals

These four drawings come from [uwu-display](https://github.com/RexYuan/uwu-display), the project that inspired Technical SVG. A Mac and a Windows PC share one monitor. Two keys on a USB keypad select the computer, and the middle key puts the display to sleep or wakes it. The drawings trace a keypress from the keypad to the screen and show how to test every transition.

The [text guide](skills/technical-svg/references/compact.md) covers the signal paths and every verification step on narrow screens.

Follow the [shared monitor architecture](skills/technical-svg/references/examples/architecture.svg) from either command source to the monitor. Each video cable ends at its own port.

<p align="center">
  <img src="skills/technical-svg/references/examples/architecture.svg" width="640" alt="The keypad and Terminal control one monitor. The central DDC path stays separate from the two HDMI video paths.">
</p>

The [keypad](skills/technical-svg/references/examples/uwu-layout.svg) shows where the keys sit.

<p align="center">
  <img src="skills/technical-svg/references/examples/uwu-layout.svg" width="528" alt="Three primary keys select Windows, toggle sleep and select Mac. Three smaller keys remain available.">
</p>

The [state overview](skills/technical-svg/references/examples/display-states.svg) shows what they do from each starting state.

<p align="center">
  <img src="skills/technical-svg/references/examples/display-states.svg" width="360" alt="F16 selects PC, F18 selects Mac and F17 toggles power on the selected display.">
</p>

Follow the blue numbers in the [verification walk](skills/technical-svg/references/examples/verify.svg). Several steps share a path, and the gap between the diagonals marks a crossing.

<p align="center">
  <img src="skills/technical-svg/references/examples/verify.svg" width="768" alt="Sixteen numbered transitions between four states start and end at mac:on. The outer arcs sleep the display and the inner arcs wake it.">
</p>

## General-purpose examples

[Systems and routing](#systems-and-routing) · [States and workflows](#states-and-workflows) · [Data and memory](#data-and-memory) · [Processors](#processors) · [Circuits and logic](#circuits-and-logic) · [Signals and timing](#signals-and-timing) · [Mechanisms and parts](#mechanisms-and-parts) · [Hardware and icons](#hardware-and-icons)

### Systems and routing

The [studio network](skills/technical-svg/references/examples/studio-network.svg) distinguishes wired and wireless links. In the [arrival stream](skills/technical-svg/references/examples/arrival-stream.svg), two subscribers receive the same event independently.

<p align="center">
  <img src="skills/technical-svg/references/examples/studio-network.svg" width="360" alt="A phone uses Wi-Fi while a switch connects the router, laptop and network storage.">
  <img src="skills/technical-svg/references/examples/arrival-stream.svg" width="360" alt="The arrival of train R7 updates the platform board and sends a phone alert.">
</p>

Trace two file formats from the [transcription worker](skills/technical-svg/references/examples/transcription-outputs.svg), then compare the rows above and below the [duplicate filter](skills/technical-svg/references/examples/distinct-rows.svg).

<p align="center">
  <img src="skills/technical-svg/references/examples/transcription-outputs.svg" width="360" alt="One recording produces a WAV file and VTT captions.">
  <img src="skills/technical-svg/references/examples/distinct-rows.svg" width="360" alt="The filter removes a duplicate A1 reading and sends one A1 and one B2 row to storage.">
</p>

A hit in the [map tile cache](skills/technical-svg/references/examples/tile-cache.svg) bypasses rendering. A failed check in the [release gate](skills/technical-svg/references/examples/release-gate.svg) returns the author to a fresh push.

<p align="center">
  <img src="skills/technical-svg/references/examples/tile-cache.svg" width="360" alt="A cache hit reads the saved map tile. A miss renders and caches it. Both paths return the same PNG.">
  <img src="skills/technical-svg/references/examples/release-gate.svg" width="360" alt="A successful test publishes the build. A failure leads to a fix and another push.">
</p>

### States and workflows

Compare the return paths in [playback controls](skills/technical-svg/references/examples/playback-states.svg) and [seat reservations](skills/technical-svg/references/examples/reservation.svg). The ticket keeps its seat number as its status changes.

<p align="center">
  <img src="skills/technical-svg/references/examples/playback-states.svg" width="360" alt="Play starts playback. Pause and resume switch states. Stop returns from either state to idle.">
  <img src="skills/technical-svg/references/examples/reservation.svg" width="360" alt="Seat B12 can be held, renewed, released or sold. Payment ends the reservation process.">
</p>

The [parallel build](skills/technical-svg/references/examples/parallel-build.svg) waits for both checks. The [merge graph](skills/technical-svg/references/examples/git-merge.svg) shows which two commits are parents of the merge.

<p align="center">
  <img src="skills/technical-svg/references/examples/parallel-build.svg" width="360" alt="Test and build run independently. Both must succeed before deployment.">
  <img src="skills/technical-svg/references/examples/git-merge.svg" width="360" alt="The fix branch splits from A. Main reaches B, and the fix reaches D through C. Both join at M.">
</p>

The same editorial revision appears as [swimlanes](skills/technical-svg/references/examples/editorial-swimlanes.svg) for ownership and [numbered handoffs](skills/technical-svg/references/examples/editorial-handoffs.svg) for order.

<p align="center">
  <img src="skills/technical-svg/references/examples/editorial-swimlanes.svg" width="360" alt="The author and reviewer exchange a draft, requested edits and a revision.">
  <img src="skills/technical-svg/references/examples/editorial-handoffs.svg" width="360" alt="Six actions from first draft to approval, each labeled with its owner.">
</p>

A [print sequence](skills/technical-svg/references/examples/print-sequence.svg) separates the queue receipt from completion.

<p align="center">
  <img src="skills/technical-svg/references/examples/print-sequence.svg" width="360" alt="The spooler replies Queued, waits for the printer to finish and then sends Complete.">
</p>

The [compact export](skills/technical-svg/references/examples/export-compact.svg) splits the sequence after job acceptance. The queue appears in both phases.

<p align="center">
  <img src="skills/technical-svg/references/examples/export-compact.svg" width="360" alt="Job 42 is accepted, delivered, retried and acknowledged across two phases.">
</p>

The [full export sequence](skills/technical-svg/references/examples/export.svg) keeps all four participants visible. Check both layouts against the [same eight events](skills/technical-svg/references/diagrams.md#sequence-diagrams).

<p align="center">
  <img src="skills/technical-svg/references/examples/export.svg" width="640" alt="The client receives 202 Accepted before the worker requests a retry and acknowledges the second delivery.">
</p>

### Data and memory

The [vector editor hierarchy](skills/technical-svg/references/examples/vector-types.svg) illustrates the differences between subclasses. The [library schema](skills/technical-svg/references/examples/library-schema.svg) connects matching keys directly.

<p align="center">
  <img src="skills/technical-svg/references/examples/vector-types.svg" width="360" alt="Path and Text inherit draw() from Shape. One stores control points and the other stores a string.">
  <img src="skills/technical-svg/references/examples/library-schema.svg" width="360" alt="A book has many copies and each copy can have many loans.">
</p>

The [project tree](skills/technical-svg/references/examples/project-tree.svg) uses indentation for ownership. The [breadth-first traversal](skills/technical-svg/references/examples/breadth-first-search.svg) puts nodes at the same distance on one level.

<p align="center">
  <img src="skills/technical-svg/references/examples/project-tree.svg" width="360" alt="Only main.ts and audio.ts belong to src. README.md and package.json belong to the project root.">
  <img src="skills/technical-svg/references/examples/breadth-first-search.svg" width="360" alt="From A, visit B and C first, then D, E and F.">
</p>

Follow 2 up the [min-heap](skills/technical-svg/references/examples/heap-tree.svg), then check the [array after each swap](skills/technical-svg/references/examples/heap-swaps.svg). The values it passes move down into its old positions.

<p align="center">
  <img src="skills/technical-svg/references/examples/heap-tree.svg" width="360" alt="The new value 2 rises from the last leaf past 5 and 3 to the root.">
  <img src="skills/technical-svg/references/examples/heap-swaps.svg" width="360" alt="The insertion moves from index 6 to 2 to 0. The final array is 2, 7, 3, 10, 9, 8, 5.">
</p>

The [circular buffer](skills/technical-svg/references/examples/circular-buffer.svg) keeps addresses in order while reads wrap around. The [packet stack](skills/technical-svg/references/examples/packet-headers.svg) holds the payload in place as headers accumulate.

<p align="center">
  <img src="skills/technical-svg/references/examples/circular-buffer.svg" width="360" alt="Read A through D from slots 4, 5, 0 and 1. Write next at slot 2.">
  <img src="skills/technical-svg/references/examples/packet-headers.svg" width="360" alt="UDP, IPv4 and Ethernet headers are prepended in turn. Widths are schematic and the trailer is omitted.">
</p>

The [address lookup](skills/technical-svg/references/examples/address-translation.svg) shows which bits change. The [memory maps](skills/technical-svg/references/examples/memory-maps.svg) locate the same byte in two address spaces.

<p align="center">
  <img src="skills/technical-svg/references/examples/address-translation.svg" width="360" alt="Page 2 maps to frame 5 while offset A5 passes through unchanged.">
  <img src="skills/technical-svg/references/examples/memory-maps.svg" width="360" alt="Address 0x2A5 maps to 0x5A5 at the same depth within a 256-byte block.">
</p>

### Processors

Track one instruction across the [pipeline](skills/technical-svg/references/examples/pipeline-instructions.svg), then read the same cycles by [hardware stage](skills/technical-svg/references/examples/pipeline-stages.svg). In cycle 3, all three instructions are in flight.

<p align="center">
  <img src="skills/technical-svg/references/examples/pipeline-instructions.svg" width="360" alt="A executes, B decodes and C enters fetch in cycle 3.">
  <img src="skills/technical-svg/references/examples/pipeline-stages.svg" width="360" alt="The write stage completes A, B and C in cycles 4, 5 and 6.">
</p>

Both reads in the [cache](skills/technical-svg/references/examples/cache-replacement.svg) use line 1. The second replaces the entire four-byte block.

<p align="center">
  <img src="skills/technical-svg/references/examples/cache-replacement.svg" width="360" alt="In a four-line direct-mapped cache, reading 0x34 after 0x24 replaces tag 2 with tag 3 and leaves addresses 0x34 through 0x37 in line 1.">
</p>

Read [byte order](skills/technical-svg/references/examples/byte-order.svg) by address or [trace each byte](skills/technical-svg/references/examples/byte-routes.svg) between the two layouts of the same word.

<p align="center">
  <img src="skills/technical-svg/references/examples/byte-order.svg" width="360" alt="For 0x12345678, address 0x100 contains 78 in little-endian order and 12 in big-endian order.">
  <img src="skills/technical-svg/references/examples/byte-routes.svg" width="360" alt="At ascending addresses the hex bytes 12, 34, 56, 78 become 78, 56, 34, 12.">
</p>

### Circuits and logic

Find the 2 V tap on the [voltage divider](skills/technical-svg/references/examples/voltage-divider.svg). Follow the [meter leads](skills/technical-svg/references/examples/divider-probes.svg) to the same two nodes on the board.

<p align="center">
  <img src="skills/technical-svg/references/examples/voltage-divider.svg" width="360" alt="With no load, 1 mA flows through 3 kΩ and 2 kΩ in series. The voltage drops are 3 V and 2 V.">
  <img src="skills/technical-svg/references/examples/divider-probes.svg" width="360" alt="The red probe touches the tap. The common probe touches the return. The meter reads 2.00 V.">
</p>

At 1 ms, the [charging capacitor](skills/technical-svg/references/examples/rc-charging.svg) reaches 3.16 V. The [initial tangent](skills/technical-svg/references/examples/rc-tangent.svg) reaches the full 5 V at that same instant.

<p align="center">
  <img src="skills/technical-svg/references/examples/rc-charging.svg" width="360" alt="A 5 V step charges a 1 µF capacitor through 1 kΩ. The time constant is 1 ms.">
  <img src="skills/technical-svg/references/examples/rc-tangent.svg" width="360" alt="At one time constant, the exponential curve reaches 63.2% of the final voltage.">
</p>

Trace the selected input through the [multiplexer](skills/technical-svg/references/examples/mux-selector.svg) and its [logic gates](skills/technical-svg/references/examples/mux-gates.svg). Both views use the same truth table.

<p align="center">
  <img src="skills/technical-svg/references/examples/mux-selector.svg" width="360" alt="A is low and B is high. S selects A at 0 and B at 1.">
  <img src="skills/technical-svg/references/examples/mux-gates.svg" width="360" alt="With S high, the inverter disables the A path and the B path drives Y high.">
</p>

Compare the [NPN switch](skills/technical-svg/references/examples/npn-inverter.svg) in cutoff and saturation. The [timing diagram](skills/technical-svg/references/examples/npn-timing.svg) shows how a high input pulls the collector low.

<p align="center">
  <img src="skills/technical-svg/references/examples/npn-inverter.svg" width="360" alt="With the transistor off, the pull-up holds the output at 5 V. In saturation it falls near zero.">
  <img src="skills/technical-svg/references/examples/npn-timing.svg" width="360" alt="The input pulse coincides with a low output for the duration of conduction.">
</p>

The [D flip-flop](skills/technical-svg/references/examples/flip-flop-timing.svg) misses a pulse. Check the [four rising edges](skills/technical-svg/references/examples/flip-flop-edges.svg) to see why Q stays low at the third edge.

<p align="center">
  <img src="skills/technical-svg/references/examples/flip-flop-timing.svg" width="360" alt="The D pulse falls entirely between rising clock edges two and three.">
  <img src="skills/technical-svg/references/examples/flip-flop-edges.svg" width="360" alt="Q starts low and takes the values 1, 0, 0, 1 at consecutive rising edges.">
</p>

### Signals and timing

Read a bit on each rising edge in the [serial trace](skills/technical-svg/references/examples/serial-timing.svg). In the [request waterfall](skills/technical-svg/references/examples/request-waterfall.svg), use the shared time axis to see which operations overlap.

<p align="center">
  <img src="skills/technical-svg/references/examples/serial-timing.svg" width="360" alt="Four rising edges capture the bits 1, 0, 1 and 1.">
  <img src="skills/technical-svg/references/examples/request-waterfall.svg" width="360" alt="An illustrative 80 ms request includes a 20 ms cache lookup concurrent with a 50 ms query.">
</p>

The [audio delay](skills/technical-svg/references/examples/parallel-delay.svg) lines up each echo with its place in the mix. The [thermostat](skills/technical-svg/references/examples/thermostat.svg) lines up temperature thresholds with heater switches.

<p align="center">
  <img src="skills/technical-svg/references/examples/parallel-delay.svg" width="360" alt="The mixed signal contains one direct pulse followed by three fading echoes.">
  <img src="skills/technical-svg/references/examples/thermostat.svg" width="360" alt="The heater switches on at 19 °C and off at 21 °C. Between thresholds it keeps its prior state.">
</p>

Read the [encoder channels](skills/technical-svg/references/examples/encoder-phases.svg) in time order, then walk the [state ring](skills/technical-svg/references/examples/encoder-states.svg) forward and backward.

<p align="center">
  <img src="skills/technical-svg/references/examples/encoder-phases.svg" width="360" alt="A leads B in forward motion. B leads A in reverse.">
  <img src="skills/technical-svg/references/examples/encoder-states.svg" width="360" alt="Forward motion visits 00, 10, 11, 01 and 00. Reversing the order subtracts one count per edge.">
</p>

The [sampled waves](skills/technical-svg/references/examples/sampling-alias.svg) agree at every dot. The [phase comparison](skills/technical-svg/references/examples/sampling-phase.svg) reveals the extra turn between samples.

<p align="center">
  <img src="skills/technical-svg/references/examples/sampling-alias.svg" width="360" alt="At four samples per second, 1 Hz and 5 Hz sine waves both yield 0, 1, 0, −1, 0 in one second.">
  <img src="skills/technical-svg/references/examples/sampling-phase.svg" width="360" alt="The two waves advance 90 and 450 degrees per sample, ending at the same phase.">
</p>

### Mechanisms and parts

Compare two poses of a [robot arm](skills/technical-svg/references/examples/robot-arm.svg). Each pair of joint angles brings the tip to the same point.

<p align="center">
  <img src="skills/technical-svg/references/examples/robot-arm.svg" width="360" alt="Two 100 mm links reach (100, 100) mm with shoulder and elbow angles of 90° and −90° or 0° and 90°.">
</p>

Read the [slider-crank](skills/technical-svg/references/examples/slider-crank.svg) across each row. At 90° and 270° the pin sits 16.6 mm from full retraction, moving in opposite directions.

<p align="center">
  <img src="skills/technical-svg/references/examples/slider-crank.svg" width="360" alt="A 20 mm crank and 60 mm rod give 40 mm of travel at 0°, zero at 180° and 40 mm at 360°. Each pose aligns with the travel curve.">
</p>

Count the balls in the [bearing](skills/technical-svg/references/examples/bearing-face.svg), then match them to the cage pockets in the [exploded view](skills/technical-svg/references/examples/bearing-exploded.svg).

<p align="center">
  <img src="skills/technical-svg/references/examples/bearing-face.svg" width="360" alt="Eight balls spaced 45 degrees apart run between an inner and outer ring.">
  <img src="skills/technical-svg/references/examples/bearing-exploded.svg" width="360" alt="The outer ring, cage, eight balls and inner ring separate along their common axis.">
</p>

Locate the six holes in the [flange plan](skills/technical-svg/references/examples/flange-plan.svg). Check the central bore and hole pattern in the [oblique view](skills/technical-svg/references/examples/flange-oblique.svg).

<p align="center">
  <img src="skills/technical-svg/references/examples/flange-plan.svg" width="360" alt="Six 8 mm holes are spaced 60 degrees apart on a 60 mm bolt circle around a 24 mm bore.">
  <img src="skills/technical-svg/references/examples/flange-oblique.svg" width="360" alt="The same pitch circle projects as an ellipse on the upper face of the flange.">
</p>

Compare the [gear teeth](skills/technical-svg/references/examples/gear-reduction.svg) face on, then use the [angled shafts](skills/technical-svg/references/examples/gear-shafts.svg) to compare turns per second.

<p align="center">
  <img src="skills/technical-svg/references/examples/gear-reduction.svg" width="360" alt="A clockwise input at 120 rpm drives a counterclockwise output at 60 rpm.">
  <img src="skills/technical-svg/references/examples/gear-shafts.svg" width="360" alt="A 12-tooth gear turns twice while the meshing 24-tooth gear turns once in the opposite direction.">
</p>

The [exploded drive](skills/technical-svg/references/examples/drive-exploded.svg) lines up the screw holes through the assembly. The [flat parts view](skills/technical-svg/references/examples/drive-parts.svg) exposes the individual outlines.

<p align="center">
  <img src="skills/technical-svg/references/examples/drive-exploded.svg" width="360" alt="The cover, three-chip board and base share mounting points.">
  <img src="skills/technical-svg/references/examples/drive-parts.svg" width="360" alt="Separate top views show the cover, circuit board and connector in the base.">
</p>

### Hardware and icons

Follow the [plated via](skills/technical-svg/references/examples/via-section.svg) through the board. The [exploded view](skills/technical-svg/references/examples/via-exploded.svg) isolates the copper that joins the traces.

<p align="center">
  <img src="skills/technical-svg/references/examples/via-section.svg" width="360" alt="Section A–A shows plating on the wall of a drilled opening between two copper layers.">
  <img src="skills/technical-svg/references/examples/via-exploded.svg" width="360" alt="A hollow copper barrel joins the top and bottom pads.">
</p>

The [transport controller](skills/technical-svg/references/examples/transport-controller.svg) aligns each key with its binding.

<p align="center">
  <img src="skills/technical-svg/references/examples/transport-controller.svg" width="360" alt="A USB-C port sits above the play, pause and stop keys.">
</p>

The [editor tools](skills/technical-svg/references/examples/tools.svg) share a stroke weight across three different silhouettes.

<p align="center">
  <img src="skills/technical-svg/references/examples/tools.svg" width="208" alt="Align left, connect nodes and stack layers.">
</p>

The [download glyph](skills/technical-svg/references/examples/download.svg) inherits its host color. This preview [simulates two host colors](skills/technical-svg/references/icons.md#preview-an-inline-glyph) at 32 px.

<p align="center">
  <img src="docs/download-preview.png" width="480" alt="The same download glyph in dark ink on white and light ink on a dark background.">
</p>

[Back to top](#svg-gallery) · [Return to README](README.md)
