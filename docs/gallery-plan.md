# Engineering gallery plan

**All 12 disciplines meet their minimums.** The [gallery](../GALLERY.md) covers 134 distinct engineering scenarios in 218 SVG files. The target is at least 100 scenarios. Extra scenarios in one discipline cannot fill a gap in another. There is no upper limit on scenarios or SVG files.

## Keep the existing work

Keep all 38 original SVGs in place with stable links. Open the gallery with the four originals from [uwu-display](https://github.com/RexYuan/uwu-display). Use the architecture, state overview and verification walk as the quality benchmarks. Keep project names and markings in that case study.

## Counting coverage

- Assign each scenario to one primary discipline. All approved views of the same subject earn one count together, even when they come from different rounds (116E and 116B). If neither view is accepted, leave the scenario out of the totals. A later revision or extra view keeps the same scenario ID.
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

## Accepted work · 25–123 and standalone examples

The original 33 scenarios, 99 numbered scenarios and two standalone examples bring the total to **134**. The LED matrix and audio loop each count once under their file stems. The revised tree (66C) and combined mechanisms (30C, 93C and 110C) each replace their earlier candidates.

Covered totals include the starting inventory. A plus sign joins views of one scenario. The gallery groups drawings by what readers want to see, so its topic pages can span disciplines.

| Discipline | Accepted IDs | Covered | Minimum | Still needed |
| --- | --- | ---: | ---: | ---: |
| Software architecture and behavior | 48A + 48B, 56A + 56B, 64A + 64B, 81A + 81B | 12 | 12 | 0 |
| Algorithms and data structures | 39A + 39B, 47A + 47B, 65A + 65B, 66C, 82A, 83A | 11 | 10 | 0 |
| Computer architecture | 28A + 28B, 29B, 40A + 40B, 57A + 57B, 58A + 58B, 61B, 62A + 62B, 63A + 63B, 84A, 99A + 99B | 11 | 10 | 0 |
| Networking and distributed systems | 46A + 46B, 59A + 59B, 67A + 67B, 85A | 10 | 10 | 0 |
| Digital electronics | 27A + 27B, 36A + 36B, 43A + 43B, 44A, 68A + 68B, 69A + 69B, 70A + 70B, 86A, 87A + 87B | 10 | 10 | 0 |
| Electrical engineering | 25A + 25B, 26A + 26B, 35A + 35B, 41B, 42B, 50A, 53A + 53B, 71A + 71B, 72A + 72B, 88A + 88B | 10 | 10 | 0 |
| Mechanical engineering | 30C, 31A + 31B, 34A + 34B, 45A + 45B, 52A + 52B, 60A + 60B, 73A + 73B, 74A + 74B, 91A + 91B, 92A + 92B, 93C, 94A + 94B, 97A + 97B, 98A + 98B, 101A + 101B, 102A + 102B, 103A + 103B, 104A + 104B, 105A + 105B, 106A + 106B, 107A + 107B, 108A + 108B, 109A + 109B, 110C, 111E + 111F, 112E + 112F, 113E + 113G, 114E + 114F, 115E + 115F, 116E + 116B, 117E + 117G, 118E + 118F, 119E + 119F, 120E + 120F, 121C + 121D, 122E + 122F, 123E + 123F | 39 | 10 | 0 |
| Embedded systems and hardware | 32A + 32B, 37A + 37B, 49A, 75A + 75B, 76A + 76B, 95A + 95B, 100A + 100B, `led-matrix` | 10 | 8 | 0 |
| Control systems and robotics | 33B, 51A + 51B, 77A + 77B, 78A, 89A + 89B, 96A + 96B | 7 | 6 | 0 |
| Mathematics and signal processing | 38A + 38B, 54A + 54B, 55A + 55B, 79B, `loop-selection` | 6 | 6 | 0 |
| Developer workflows | — | 4 | 4 | 0 |
| Technical illustration and icons | 80A, 90A + 90B | 4 | 4 | 0 |
| **Total** | | **134** | **100** | **0** |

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
| 66 | Binary search tree rotation | A binary search tree with root 30 has children 20 and 40. Node 20 has children 10 and 25. After a right rotation 20 becomes root, 30 becomes its right child and 25 is now the left child of 30. The sorted order stays fixed. |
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
| 81 | Undo history | A drawing contains a square, then a circle, then a line. Undo removes the line and makes it available to redo. Redo restores the same line. No edit occurs in between. |
| 82 | Shortest path | Undirected edges S–A, S–B, A–B, A–T and B–T cost 5, 2, 1, 2 and 6. Route S–B–A–T costs 5, beating both two-hop routes at 7 and 8. |
| 83 | Union by size | A, B and C form a set rooted at A. D and E form a smaller set rooted at D. Union by size makes D a child of A. E still points to D. The combined size is five. |
| 84 | Memory banks | Word address modulo four selects the bank. Each bank serves one word per cycle. Requests 0, 1, 2, 3 take one cycle. Requests 0, 4, 8, 12 all use bank 0 and take four cycles. |
| 85 | Redundant links | Three switches form a triangle. Initially AB and AC forward traffic and BC is blocked. After AC fails and the network converges, BC forwards traffic and the path from A to C runs via B. |
| 86 | Priority encoder | A four-input priority encoder selects the highest numbered active input. D3 through D0 read 0110. D2 wins over D1, so the two-bit output is 10 and valid is high. |
| 87 | Binary counter | A three-bit up counter starts at zero. On every rising edge it adds one modulo eight. After 111 the next state is 000. The timing diagram ignores propagation delay. |
| 88 | Current divider | An ideal 6 V supply drives parallel resistors of 2 kΩ and 3 kΩ. They draw 3 mA and 2 mA respectively. The current entering and leaving the pair is 5 mA. |
| 89 | Range sensing | In this ideal time-of-flight example a light pulse travels 0.30 m per ns to a target and back. At 20 ns it has traveled 6 m, so the target is 3 m away. |
| 90 | Camera controls | Illustrative camera controls use a framed dot for focus, a split circle for exposure compensation and a segmented aperture for iris. The same glyphs appear on three rear buttons. |
| 91 | Open belt drive | An open belt connects pulleys with pitch diameters 40 and 80 mm. With no slip, two clockwise turns of the small pulley turn the large one clockwise once. Each rim travels 80π mm. Over one small-pulley turn the large pulley makes half a turn and the belt travels 40π mm. |
| 92 | Counterbore | A 10 mm thick block has a centered 6 mm through hole. The upper 4 mm is bored to 12 mm diameter, leaving a flat annular shoulder and 6 mm of material below. Dimensions in mm. |
| 93 | Eccentric cam | A circular cam turns about a shaft 5 mm from its center. A flat follower stays in contact. Starting at minimum lift, the readings at 0°, 90°, 180°, 270° and 360° are 0, 5, 10, 5 and 0 mm. The two 5 mm readings occur on opposite strokes. |
| 94 | Heat sink | Six parallel fins are 2 mm thick with 4 mm clear gaps. With no margins the fin pack spans 32 mm. Air can travel along five internal channels. |
| 95 | Board header | A two-row board header has ten pins. Viewed from the component side the odd row runs 1 to 9 from left to right. Flip about a vertical axis to inspect the solder side. Pin 7 is second from the left in that view. |
| 96 | Stereo depth | In a rectified stereo pair the cameras are 0.10 m apart with a focal length of 200 pixels. A point straight ahead at 1 m has 20 px disparity. At 2 m it has 10 px. The drawing exaggerates the baseline. |
| 97 | Hydraulic lift | Two pistons enclose an ideal incompressible fluid. With areas 1 and 4 cm², a 10 N input balances 40 N at the output. An input stroke of 20 mm pushes the output up 5 mm. Losses, weight and elevation effects are ignored. Pressure is 10 N/cm² and each piston displaces 2 cm³. |
| 98 | Parallel springs | A guided plate stretches two parallel linear springs by 4 mm each. At stiffnesses of 2 and 3 N/mm the springs carry 8 and 12 N, sharing the 20 N load. Both begin unstretched. |
| 99 | Disk striping | A zero-based stripe distributes equal chunks in order over three disks without parity. Chunk 7 lands on disk 1 in stripe 2. The disk is the remainder of division by three, the stripe the integer quotient. |
| 100 | Patch panel | Three sources feed three inputs. The microphone goes to input 2, the keyboard to 3, and the guitar to 1. The blue and teal leads stay separate from the amber lead at the crossings. |
| 101 | Watch balance | The inner coil attaches to a collet on the balance staff. The outer end is fixed to a stud. Three spokes carry the rim. |
| 102 | Roller chain | An outer plate carries two pins. Each pin passes through a bushing in an adjacent inner link. A cover plate closes the pair. |
| 103 | Parallel key | Illustrative 30 mm shaft with an 8 mm wide parallel key. The key projects above the shaft to engage the mating hub. |
| 104 | Adjustable wrench | The fixed jaw and handle form one piece. Rotating the worm slides the toothed rack and movable jaw along the guide. |
| 105 | Coilover | A coil spring bears on two seats around a damper. The upper eye drives the rod and piston. The lower eye connects to the damper body. |
| 106 | Centrifugal pump | Viewed from the inlet, the impeller turns clockwise. Six backward-curved vanes guide fluid from the central eye toward the widening casing and tangential outlet. |
| 107 | Radial engine | A single bank of seven air-cooled cylinders surrounds a central crankcase. Each finned barrel houses a piston connected to a rod by a wrist pin. |
| 108 | Tracked excavator | The boom carries the stick. The bucket hinges at the stick tip and a short linkage controls its angle. Five teeth span the cutting edge. |
| 109 | Offshore turbine | A three-blade offshore wind turbine stands on a single pile. Inside the nacelle a low-speed shaft drives a gearbox and a faster shaft turns a generator. |
| 110 | Bascule bridge | A single leaf rotates through 60° about a fixed trunnion. A counterweight rides on the short arm. The tip and weight sweep concentric arcs on opposite sides of the pivot. |
| 111 | Fountain pen | Align the slit over the feed channel. Follow ink from the breather hole to the point on the paper. |
| 112 | External retaining ring | Show the plier holes and the part of the ring that projects from the groove into the collar’s path. |
| 113 | Ball valve | The lever and bore turn together from 0° to 90°. Cut through the pipe axis and stem to check both seats against the open ball. |
| 114 | Camera iris | Keep all eight pivots fixed. Compare the effective diameters at f/4 and f/8 for the same focal length. |
| 115 | Disc brake | Locate the caliper over the swept band of a six-bolt rotor. In section hold the rotor still and close both gaps equally. |
| 116 | Lathe chuck | Three jaws at 120° intervals move the same distance toward the spindle axis. Show where they touch a centered bar. |
| 117 | Marine propeller | Locate a four-blade propeller ahead of the rudder. Enlarge the stern sixfold, keeping the shaft axis and hull clearance. |
| 118 | Scissor lift | For a 170 mm arm, check the span and rise at 150 × 80 mm and 80 × 150 mm. Both diagonals share a midpoint. |
| 119 | Rail bogie | Follow the bolster load to two wheelsets. Turn to face one axle and verify the tread contacts and inward flanges. |
| 120 | Tower crane | Move the trolley from 12 to 24 m along a 36 m jib. Then rotate 90° with the hook radius fixed. Distinguish the two paths. |
| 121 | Electric coupe assembly | Separate the shell, chassis and pack. Line up both wheel arches with the axles. Match all four pack mounts to the frame and count two rows of four modules. |
| 122 | Charging a city hatchback | Trace the cable from the post to the inlet behind the left rear wheel. Check the side of the connection and the cable’s ground clearance from behind. |
| 123 | Utility 4×4 interior | Locate the dials, center vents and passenger grab bar in elevation. In plan, align the wheel with the left seat and place both levers ahead of the two cup holders. |
| [led-matrix](../skills/technical-svg/references/examples/led-matrix.svg) | LED matrix addressing | Select R2 and C3 on a 4 × 4 display. Only their intersection lights up. Check all 15 other LEDs. |
| [loop-selection](../skills/technical-svg/references/examples/loop-selection.svg) | Audio selection and playback | Keep all eight source beats intact. Repeat beats 3 and 4 three times at their original spacing. |

## Review and publication

1. Review 20 scenarios at a time by default, each with an A and B candidate. Use any extra slots for new relationships even if a discipline has reached its minimum. After each review, record accepted IDs and views by discipline. Sum the remaining shortfalls across disciplines, counting any surplus as zero shortfall.
2. Give each scenario a stable number and two genuinely different compositions. Keep candidates outside the skill. Check source facts, geometry, labels, both themes and narrow embeds. Present both at equal width.
3. Accept A, B, both or neither. Save approved views with descriptive filenames, a text equivalent, a reusable prompt and a short lesson. Add a test when a numerical or structural invariant can catch a plausible drawing error.
4. Put reusable construction lessons in the relevant reference guide. Promote a rule to DESIGN.md or SKILL.md only when it transfers across subjects. Try the rule on an unseen problem.
5. Keep the README showcase curated and the gallery index linked to topic pages. Keep existing links working, verify every image and update gallery tests and the plugin listing before release.
