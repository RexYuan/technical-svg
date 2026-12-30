# SVG gallery

[← Back to technical-svg](README.md) · [Installation](README.md#install-in-codex) · [Design guide](skills/technical-svg/DESIGN.md)

Explore **218 illustrations across 134 scenarios**. Each example name opens the editable SVG. Start with [the original drawings](#the-uwu-display-originals) or jump to [general-purpose examples](#general-purpose-examples).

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

Trace requests, routes, cache hits and retries. **[Browse all 17 illustrations →](docs/gallery/systems-and-routing.md)**

<p align="center">
  <a href="docs/gallery/systems-and-routing.md"><img src="skills/technical-svg/references/examples/request-coalescing.svg" width="360" alt="Three requests for K share one fetch and receive V."></a>
</p>

### States and workflows

Compare states, handoffs, branches and message order. **[Browse all 13 illustrations →](docs/gallery/states-and-workflows.md)**

<p align="center">
  <a href="docs/gallery/states-and-workflows.md"><img src="skills/technical-svg/references/examples/reservation.svg" width="360" alt="Seat B12 can be held, renewed, released or sold. Payment ends the reservation process."></a>
</p>

### Data and memory

Follow records through trees, buffers and lookups. **[Browse all 19 illustrations →](docs/gallery/data-and-memory.md)**

<p align="center">
  <a href="docs/gallery/data-and-memory.md"><img src="skills/technical-svg/references/examples/heap-tree.svg" width="360" alt="The new value 2 rises from the last leaf past 5 and 3 to the root."></a>
</p>

### Processors

Inspect pipelines, byte layouts, scheduling and storage. **[Browse all 17 illustrations →](docs/gallery/processors.md)**

<p align="center">
  <a href="docs/gallery/processors.md"><img src="skills/technical-svg/references/examples/byte-routes.svg" width="360" alt="At ascending addresses the hex bytes 12, 34, 56, 78 become 78, 56, 34, 12."></a>
</p>

### Circuits and logic

Trace current, voltage and logic through real symbols. **[Browse all 30 illustrations →](docs/gallery/circuits-and-logic.md)**

<p align="center">
  <a href="docs/gallery/circuits-and-logic.md"><img src="skills/technical-svg/references/examples/h-bridge.svg" width="360" alt="Q1 and Q4 drive from A to B. Q2 and Q3 reverse the current."></a>
</p>

### Signals and timing

Read waveforms, audio loops, sampling events, thresholds and sensor readings. **[Browse all 26 illustrations →](docs/gallery/signals-and-timing.md)**

<p align="center">
  <a href="docs/gallery/signals-and-timing.md"><img src="skills/technical-svg/references/examples/uart-frame.svg" width="360" alt="Between a low start and high stop, 11001010 in transmission order encodes 0x53 least significant bit first."></a>
</p>

### Mechanisms and parts

Inspect motion, dimensions and assemblies, from a [watch balance to a bascule bridge](docs/gallery/mechanisms-and-parts.md#machines-and-their-parts). Compare [contact and clearance](docs/gallery/mechanisms-and-parts.md#contact-clearance-and-motion) or explore [three vehicles](docs/gallery/mechanisms-and-parts.md#vehicles). **[Browse all 77 illustrations →](docs/gallery/mechanisms-and-parts.md)**

<p align="center">
  <a href="docs/gallery/mechanisms-and-parts.md"><img src="skills/technical-svg/references/examples/bearing-exploded.svg" width="360" alt="The outer ring, cage, eight balls and inner ring separate along their common axis."></a>
</p>

### Hardware and icons

Explore board layers, LED matrices, controls and small interface symbols. **[Browse all 15 illustrations →](docs/gallery/hardware-and-icons.md)**

<p align="center">
  <a href="docs/gallery/hardware-and-icons.md"><img src="skills/technical-svg/references/examples/via-section.svg" width="360" alt="Section A–A shows plating on the wall of a drilled opening between two copper layers."></a>
</p>

[Back to top](#svg-gallery) · [Return to README](README.md)
