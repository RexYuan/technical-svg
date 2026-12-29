# Engineering gallery plan

Grow the [gallery](../GALLERY.md) to **at least 100 distinct engineering scenarios**. Each discipline has its own minimum. Extra scenarios in one discipline cannot fill a gap in another. There is no upper limit on scenarios or SVG files.

## Keep the existing work

Keep all 38 original SVGs in place with stable links. Open the gallery with the four originals from [uwu-display](https://github.com/RexYuan/uwu-display). Use the architecture, state overview and verification walk as the quality benchmarks. Keep project names and markings in that case study.

## Counting coverage

- Assign each scenario to one primary discipline. A alone, B alone or both together earn one count. Neither earns zero. A later revision or extra view keeps the same scenario ID.
- Group earlier variants by the task they explain. The full and compact exports cover the same eight messages. The four uwu-display drawings cover different tasks — tracing connections, locating keys, predicting a state and checking an ordered test run.
- Keep every approved view that helps readers. Track SVG file totals separately for packaging. Theme variants and preview images add no coverage.

## Starting inventory

The 38 original SVGs cover 33 scenarios. A plus sign joins files that count together. Names are file stems in `skills/technical-svg/references/examples/`. This baseline stays fixed so later batches can be tracked separately.

| Discipline | Scenarios | Minimum | Gap | Existing examples |
| --- | ---: | ---: | ---: | --- |
| Software architecture and behavior | 8 | 12 | 4 | architecture, display-states, verify, playback-states, reservation, print-sequence, editorial-handoffs + editorial-swimlanes, transcription-outputs |
| Algorithms and data structures | 5 | 10 | 5 | breadth-first-search, circular-buffer, distinct-rows, library-schema, vector-types |
| Computer architecture | 1 | 10 | 9 | address-translation + memory-maps |
| Networking and distributed systems | 6 | 10 | 4 | studio-network, arrival-stream, packet-headers, tile-cache, request-waterfall, export + export-compact |
| Digital electronics | 1 | 10 | 9 | serial-timing |
| Electrical engineering | 0 | 10 | 10 | — |
| Mechanical engineering | 2 | 10 | 8 | gear-reduction + gear-shafts, drive-parts + drive-exploded |
| Embedded systems and hardware | 2 | 8 | 6 | uwu-layout, transport-controller |
| Control systems and robotics | 1 | 6 | 5 | thermostat |
| Mathematics and signal processing | 1 | 6 | 5 | parallel-delay |
| Developer workflows | 4 | 4 | 0 | git-merge, parallel-build, project-tree, release-gate |
| Technical illustration and icons | 2 | 4 | 2 | tools, download |
| **Total** | **33** | **100** | **67** | |

## Accepted work · 25–32

**52 files cover 41 scenarios.** The remaining shortfalls total 59. The picks below add 14 files and eight scenarios. The combined slider-crank replaces both earlier alternatives.

| Discipline | Accepted IDs | Covered | Still needed |
| --- | --- | ---: | ---: |
| Software architecture and behavior | — | 8 | 4 |
| Algorithms and data structures | — | 5 | 5 |
| Computer architecture | 28A + 28B, 29B | 3 | 7 |
| Networking and distributed systems | — | 6 | 4 |
| Digital electronics | 27A + 27B | 2 | 8 |
| Electrical engineering | 25A + 25B, 26A + 26B | 2 | 8 |
| Mechanical engineering | 30C, 31A + 31B | 4 | 6 |
| Embedded systems and hardware | 32A + 32B | 3 | 5 |
| Control systems and robotics | — | 1 | 5 |
| Mathematics and signal processing | — | 1 | 5 |
| Developer workflows | — | 4 | 0 |
| Technical illustration and icons | — | 2 | 2 |

### Reusable prompts and checks

Start with “Use $technical-svg to draw…” and the subject below. Include the verification details as illustrative inputs.

| ID | Subject | What a reader should be able to verify |
| --- | --- | --- |
| 25 | Unloaded voltage divider | A 5 V supply across 3 kΩ and 2 kΩ puts the tap at 2 V. |
| 26 | Capacitor charging | A 1 kΩ resistor and 1 µF capacitor give a 1 ms time constant. A 5 V step reaches about 3.16 V at that instant. |
| 27 | Two-input multiplexer | With A low and B high, changing the selector from 0 to 1 switches the output from A to B. |
| 28 | Instruction pipeline | Three independent instructions cross four stages in six cycles. Identify all three operations in cycle 3. |
| 29 | Direct-mapped cache | Two different blocks use the same line. The second access replaces the first block. |
| 30 | Slider-crank | A 20 mm crank radius produces 40 mm of slider travel. |
| 31 | Mounting flange | Six equally spaced holes sit on a 60 mm bolt circle. The central bore is separate. |
| 32 | Plated through via | Follow the copper from a top trace through the hole wall to a bottom trace. |

## Next review · 33–40

Compare a two-link robot arm, radial ball bearing, transistor switch, D flip-flop, quadrature encoder, sampled signals, binary heap and byte order. These drafts do not count until selected.

## Review and publication

1. Choose eight scenarios at a time from the remaining gaps. Next priorities include transistor switching, sequential logic, bearings, sensor feedback, robot joints and sampled signals. After each review, record accepted IDs and views by discipline. Sum the remaining shortfalls across disciplines, counting any surplus as zero shortfall.
2. Give each scenario a stable number and two genuinely different compositions. Keep candidates outside the skill. Check source facts, geometry, labels, both themes and narrow embeds. Present both at equal width.
3. Accept A, B, both or neither. Save approved views with descriptive filenames, a text equivalent, a reusable prompt and a short lesson. Add a test when a numerical or structural invariant can catch a plausible drawing error.
4. Put reusable construction lessons in the relevant reference guide. Promote a rule to DESIGN.md or SKILL.md only when it transfers across subjects. Try the rule on an unseen problem.
5. As the collection grows, feature six to eight drawings in the README. Turn the gallery into a visual index linking to discipline pages. Keep existing links working, verify every image and update gallery tests and the plugin listing before release.
