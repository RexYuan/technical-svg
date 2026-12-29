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

[Systems and routing](#systems-and-routing) · [States and workflows](#states-and-workflows) · [Data and memory](#data-and-memory) · [Signals and timing](#signals-and-timing) · [Hardware and icons](#hardware-and-icons)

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

### Hardware and icons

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
