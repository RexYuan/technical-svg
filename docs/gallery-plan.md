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

## Accepted work · 25–80 and standalone examples

**138 files cover 90 scenarios.** The remaining shortfalls total 10. The LED matrix and audio loop each count once under their file stems, outside the numbered reviews.

The combined slider-crank replaces both earlier alternatives. Only the separate robot poses were selected for scenario 33.

| Discipline | Accepted IDs | Covered | Still needed |
| --- | --- | ---: | ---: |
| Software architecture and behavior | 48A + 48B, 56A + 56B, 64A + 64B | 11 | 1 |
| Algorithms and data structures | 39A + 39B, 47A + 47B, 65A + 65B | 8 | 2 |
| Computer architecture | 28A + 28B, 29B, 40A + 40B, 57A + 57B, 58A + 58B, 61B, 62A + 62B, 63A + 63B | 9 | 1 |
| Networking and distributed systems | 46A + 46B, 59A + 59B, 67A + 67B | 9 | 1 |
| Digital electronics | 27A + 27B, 36A + 36B, 43A + 43B, 44A, 68A + 68B, 69A + 69B, 70A + 70B | 8 | 2 |
| Electrical engineering | 25A + 25B, 26A + 26B, 35A + 35B, 41B, 42B, 50A, 53A + 53B, 71A + 71B, 72A + 72B | 9 | 1 |
| Mechanical engineering | 30C, 31A + 31B, 34A + 34B, 45A + 45B, 52A + 52B, 60A + 60B, 73A + 73B, 74A + 74B | 10 | 0 |
| Embedded systems and hardware | 32A + 32B, 37A + 37B, 49A, 75A + 75B, 76A + 76B, `led-matrix` | 8 | 0 |
| Control systems and robotics | 33B, 51A + 51B, 77A + 77B, 78A | 5 | 1 |
| Mathematics and signal processing | 38A + 38B, 54A + 54B, 55A + 55B, 79B, `loop-selection` | 6 | 0 |
| Developer workflows | — | 4 | 0 |
| Technical illustration and icons | 80A | 3 | 1 |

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
| 33 | Two-link robot arm | Reach (100, 100) mm with two 100 mm links. Show both signed joint solutions separately. |
| 34 | Radial ball bearing | Align eight balls at 45° intervals with the cage pockets in face and exploded views. |
| 35 | NPN inverter | Compare cutoff and saturation with a 5 V pull-up. Align the input pulse with the low output. |
| 36 | Rising-edge D flip-flop | Start Q low. Sample 1, 0, 0, 1. Add a pulse between the second and third rising edges. |
| 37 | Quadrature encoder | Count every transition in 00 → 10 → 11 → 01 → 00 and reverse the sequence. |
| 38 | Aliasing | Sample 1 Hz and 5 Hz sine waves at 4 Hz from the same zero phase. Compare their phase advances. |
| 39 | Min-heap insertion | Append 2 to [3, 7, 5, 10, 9, 8]. Check the swaps at indices 6, 2 and 0. |
| 40 | Byte order | Store 0x12345678 at 0x100 in both byte orders. Follow each byte to its address. |
| 41 | Amplifier | In an ideal non-inverting amplifier, a 2 kΩ feedback resistor and 1 kΩ resistor to ground return one third of the output. A 1 V input yields 3 V. Assume operation within the supply rails. |
| 42 | Rectifier | An ideal diode bridge feeds a resistive load. A and B alternate polarity. Whichever AC terminal is positive feeds the top of the load, so both half cycles give a positive output. |
| 43 | Binary addition | Four-bit unsigned addition of 0111 and 0001 yields 1000. With carry-in zero, bits 0, 1 and 2 each send a carry to the next stage. Final carry-out is zero. |
| 44 | PWM control | Two ideal 0 to 4 V pulse trains repeat every 4 ms. On-times of 1 and 3 ms produce averages of 1 and 3 V, respectively. |
| 45 | Lifting mechanism | In an ideal movable pulley the strands each support 50 N of a 100 N load. Pulling the free end up 200 mm lifts the load 100 mm. |
| 46 | Routing | In this illustrative eight-bit address space, destination 10110110 matches 10, 101 and 1011. The longest matching prefix selects port C. |
| 47 | Binary search | A lower-bound search of 1, 4, 4, 4, 6, 8, 9 probes indices 3, 1 and 0. Equality keeps the left half. The first 4 is at index 1. |
| 48 | Concurrent requests | A starts fetching key K. B and C request K before the reply and share the pending work. One backend reply supplies the same result to all three callers. |
| 49 | Serial framing | An idle-high 8N1 serial link sends a low start bit, 0x53 least significant bit first, and one high stop bit. The eight data samples in time order are 1 1 0 0 1 0 1 0. |
| 50 | Motor control | In an ideal H-bridge, close only Q1 and Q4 to drive from A to B. With only Q2 and Q3 closed, current flows from B to A. The two drawings show steady states. |
| 51 | Mobile robot | The left and right wheels move forward at 2 and 4 m/s. With 2 m between the wheels and no slip, the robot turns left at 1 rad/s. Its center follows a 3 m radius at 3 m/s. |
| 52 | Static balance | A 3 N force acts 4 m left of a pivot. A 6 N force acts 2 m to the right. Both moments are 12 N·m and oppose each other. The beam is ideal and weightless. |
| 53 | Bridge balance | A 6 V source feeds two unloaded dividers. With upper and lower resistors of 1 and 2 kΩ on the left and 2 and 4 kΩ on the right, both midpoint voltages are 4 V. An ideal voltmeter reads zero. |
| 54 | Quantization | An ideal two-bit converter partitions 0 to 4 V into four equal bins. Each lower bound is included. Input 2.6 V falls in the third bin and encodes as 10. |
| 55 | Signal processing | For 1, 4, 7, 7, 1 the three complete windows have means 4, 6 and 5. Each result is assigned to the newest sample in its window. No padding is used. |
| 56 | File systems | Two hard links called notes and copy point to inode 42. Removing notes reduces the link count from two to one. The same data remains reachable through copy. |
| 57 | Allocation | A buddy allocator halves 32 KiB twice. It allocates the lowest 8 KiB block, with 2 KiB unused inside. Aligned free blocks of 8 and 16 KiB remain. |
| 58 | CPU scheduling | A, B and C arrive together in that order needing 5, 3 and 1 ms. With a 2 ms quantum and no switching overhead, C finishes at 5 ms, B at 8 ms and A at 9 ms. |
| 59 | Network recovery | Frames 1, 2 and 3 are sent in order. Frame 2 is lost. The receiver delivers 1, holds 3 and delivers 2 then 3 when the retry arrives. Acknowledgments are omitted. |
| 60 | Precision measurement | Ten vernier divisions span nine millimeters. The zero is 0.4 mm past 12 mm and mark 4 aligns at 16 mm. The measured length is 12.4 mm. |
| 61 | Copy-on-write | Processes A and B share frame 7 containing 4. On a write by B, the system copies the page into frame 9 and changes its value to 8. A still reads 4 from frame 7. |
| 62 | Interrupts | At time 2 the timer interrupts the main task. At 3 the higher priority sensor interrupts the timer, then returns at 5. The timer finishes at 6. Overhead is ignored. |
| 63 | Cache lines | A four-byte load starts at byte address 6 in memory with 8-byte cache lines. Bytes 6 and 7 belong to line 0, bytes 8 and 9 to line 1. The example shows byte coverage. |
| 64 | Deadlock | Thread A holds X and waits for Y. Thread B holds Y and waits for X. Locks are exclusive, and neither thread releases its lock until it acquires both. |
| 65 | Stable merge | Merge sorted runs [1, 4a, 7] and [2, 4b, 6]. Keys 4a and 4b compare equal. Taking the left run first on ties preserves the original order. |
| 67 | Rate limiting | A bucket holds three tokens and starts full. At time zero four packets arrive in order. Each accepted packet spends one token. Packet 4 is dropped. One token arrives at 1 s before packet 5, which passes. |
| 68 | SR latch | An ideal active-high NOR latch starts reset. Set S is high from 1 to 2, then reset R from 4 to 5. Q stays high between the pulses. S and R never overlap. |
| 69 | Karnaugh map | Rows AB and columns CD follow Gray order. Only minterms 0, 2, 8 and 10 are true. Wrapping both axes groups the four corners. A and C vary while B and D stay zero. |
| 70 | Shift register | Start with four zero bits. On each rising edge the register shifts right. Serial input enters the leftmost stage in order 1, 0, 1, 1. After four edges the register reads 1101 from left to right. |
| 71 | Transformer | An ideal transformer has eight primary turns and four secondary turns. With a resistive load, 12 V and 1 A on the primary correspond to 6 V and 2 A on the secondary. All readings are RMS. |
| 72 | Low-pass filter | For an unloaded RC low-pass, cutoff is 1/(2πRC). At cutoff a sinusoid has output amplitude 1/√2 of the input and lags by 45 degrees. The frequency axis uses multiples of cutoff. |
| 73 | Rack and pinion | A 16-tooth pinion engages a straight rack with 5 mm pitch. One clockwise quarter turn moves the rack left by four pitches, or 20 mm. The drawing uses schematic tooth profiles. |
| 74 | Lead screw | A single-start screw has a 4 mm lead. The nut cannot rotate. It travels 4 mm per revolution and 12 mm in three turns. Positive turns advance it to the right. |
| 75 | Switch debounce | At 1 ms intervals the contact reads 0, 1, 0, 1, 1, 0, 1, 1, 1. Starting low, the output changes only after three consecutive high samples, at 8 ms. |
| 76 | Seven-segment display | An active-high driver uses bits 6 through 0 for segments g through a. The mask 0x6D lights a, c, d, f and g. Segments b and e stay off. There is no decimal point. |
| 77 | Control response | A damped system starts at 0, peaks at 1.20 after 1 s, dips to 0.96 at 2 s and approaches a final value of 1. Peak overshoot is 0.20 of the unit change. |
| 78 | Robot coordinates | On a square grid the robot is at (4, 2) facing north. Its local axes are forward and left. A point two units forward and one left is at (3, 4) in world coordinates, with east positive x and north positive y. |
| 79 | Discrete convolution | Full discrete convolution of [1, 2, 1] with [1, 1, 1] gives [1, 3, 4, 3, 1]. Indices start at zero and values beyond each sequence are zero. |
| 80 | Keyed connectors | Illustrative circular connector with a key at the top. Viewed into each mating face, pins 1 and 2 swap left and right between plug and socket. Pin 3 remains on the centerline. Looking at the socket from the rear reverses its face view. |
| [led-matrix](../skills/technical-svg/references/examples/led-matrix.svg) | LED matrix addressing | Select R2 and C3 on a 4 × 4 display. Only their intersection lights up. Check all 15 other LEDs. |
| [loop-selection](../skills/technical-svg/references/examples/loop-selection.svg) | Audio selection and playback | Keep all eight source beats intact. Repeat beats 3 and 4 three times at their original spacing. |

## Next review · 66 and 81–100

Neither original view of the tree rotation (66) was selected. Review 66C and 66D under the same ID. It remains outside the totals until approved.

Scenarios 81–90 address all ten remaining gaps even if 66 needs another revision.

| Discipline | Candidates |
| --- | --- |
| Software architecture and behavior | 81 Undo and redo |
| Algorithms and data structures | 82 Shortest path, 83 Union by size |
| Computer architecture | 84 Interleaved memory banks |
| Networking and distributed systems | 85 Redundant links |
| Digital electronics | 86 Priority encoder, 87 Binary counter |
| Electrical engineering | 88 Parallel current paths |
| Control systems and robotics | 89 Range sensing |
| Technical illustration and icons | 90 Camera controls |

Scenarios 91–100 broaden the collection with a belt drive, a counterbore, an eccentric cam, a heat sink, a board header, stereo vision, hydraulic pistons, parallel springs, disk striping and a patch panel. Keep all drafts outside the counts until selected.

## Review and publication

1. Review 20 scenarios at a time, each with an A and B candidate. Use any extra slots for new relationships even if a discipline has reached its minimum. After each review, record accepted IDs and views by discipline. Sum the remaining shortfalls across disciplines, counting any surplus as zero shortfall.
2. Give each scenario a stable number and two genuinely different compositions. Keep candidates outside the skill. Check source facts, geometry, labels, both themes and narrow embeds. Present both at equal width.
3. Accept A, B, both or neither. Save approved views with descriptive filenames, a text equivalent, a reusable prompt and a short lesson. Add a test when a numerical or structural invariant can catch a plausible drawing error.
4. Put reusable construction lessons in the relevant reference guide. Promote a rule to DESIGN.md or SKILL.md only when it transfers across subjects. Try the rule on an unseen problem.
5. As the collection grows, feature six to eight drawings in the README. Turn the gallery into a visual index linking to discipline pages. Keep existing links working, verify every image and update gallery tests and the plugin listing before release.
