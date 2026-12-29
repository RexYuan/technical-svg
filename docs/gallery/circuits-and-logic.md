# Circuits and logic

[← SVG gallery](../../GALLERY.md#circuits-and-logic) · [README](../../README.md)

Find the 2 V tap on the [voltage divider](../../skills/technical-svg/references/examples/voltage-divider.svg). Follow the [meter leads](../../skills/technical-svg/references/examples/divider-probes.svg) to the same two nodes on the board.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/voltage-divider.svg" width="360" alt="With no load, 1 mA flows through 3 kΩ and 2 kΩ in series. The voltage drops are 3 V and 2 V.">
  <img src="../../skills/technical-svg/references/examples/divider-probes.svg" width="360" alt="The red probe touches the tap. The common probe touches the return. The meter reads 2.00 V.">
</p>

At 1 ms, the [charging capacitor](../../skills/technical-svg/references/examples/rc-charging.svg) reaches 3.16 V. The [initial tangent](../../skills/technical-svg/references/examples/rc-tangent.svg) reaches the full 5 V at that same instant.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/rc-charging.svg" width="360" alt="A 5 V step charges a 1 µF capacitor through 1 kΩ. The time constant is 1 ms.">
  <img src="../../skills/technical-svg/references/examples/rc-tangent.svg" width="360" alt="At one time constant, the exponential curve reaches 63.2% of the final voltage.">
</p>

Trace the selected input through the [multiplexer](../../skills/technical-svg/references/examples/mux-selector.svg) and its [logic gates](../../skills/technical-svg/references/examples/mux-gates.svg). Both views use the same truth table.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/mux-selector.svg" width="360" alt="A is low and B is high. S selects A at 0 and B at 1.">
  <img src="../../skills/technical-svg/references/examples/mux-gates.svg" width="360" alt="With S high, the inverter disables the A path and the B path drives Y high.">
</p>

Compare the [NPN switch](../../skills/technical-svg/references/examples/npn-inverter.svg) in cutoff and saturation. The [timing diagram](../../skills/technical-svg/references/examples/npn-timing.svg) shows how a high input pulls the collector low.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/npn-inverter.svg" width="360" alt="With the transistor off, the pull-up holds the output at 5 V. In saturation it falls near zero.">
  <img src="../../skills/technical-svg/references/examples/npn-timing.svg" width="360" alt="The input pulse coincides with a low output for the duration of conduction.">
</p>

The [D flip-flop](../../skills/technical-svg/references/examples/flip-flop-timing.svg) misses a pulse. Check the [four rising edges](../../skills/technical-svg/references/examples/flip-flop-edges.svg) to see why Q stays low at the third edge.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/flip-flop-timing.svg" width="360" alt="The D pulse falls entirely between rising clock edges two and three.">
  <img src="../../skills/technical-svg/references/examples/flip-flop-edges.svg" width="360" alt="Q starts low and takes the values 1, 0, 0, 1 at consecutive rising edges.">
</p>

Trace the 1 V input through the [amplifier](../../skills/technical-svg/references/examples/amplifier-feedback.svg). Match the return voltage at the resistor tap to the input on the gain plot.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/amplifier-feedback.svg" width="360" alt="The 3 V output sends 1 V back through a two-to-one resistor divider.">
</p>

The [rectifier](../../skills/technical-svg/references/examples/bridge-rectifier.svg) keeps the load polarity steady through both halves of the input cycle.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/bridge-rectifier.svg" width="360" alt="The negative half of the sine wave appears above zero at the bridge output.">
</p>

Trace a carry between [adder stages](../../skills/technical-svg/references/examples/ripple-adder.svg), then read the same carry above the receiving [binary column](../../skills/technical-svg/references/examples/binary-carries.svg).

<p align="center">
  <img src="../../skills/technical-svg/references/examples/ripple-adder.svg" width="360" alt="Three carries travel left through four full adders.">
  <img src="../../skills/technical-svg/references/examples/binary-carries.svg" width="360" alt="Adding 0111 and 0001 gives 1000 with no final carry.">
</p>

Trace the closed switches through the motor in each [H-bridge state](../../skills/technical-svg/references/examples/h-bridge.svg).

<p align="center">
  <img src="../../skills/technical-svg/references/examples/h-bridge.svg" width="360" alt="Q1 and Q4 drive from A to B. Q2 and Q3 reverse the current.">
</p>

Read the meter in the [Wheatstone bridge](../../skills/technical-svg/references/examples/wheatstone-bridge.svg). Compare the heights of the [voltage drops](../../skills/technical-svg/references/examples/bridge-drops.svg) on both sides.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/wheatstone-bridge.svg" width="360" alt="The meter spans two 4 V taps and reads zero.">
  <img src="../../skills/technical-svg/references/examples/bridge-drops.svg" width="360" alt="Both branches drop 2 V above the tap and 4 V below it despite different resistances.">
</p>

Trace the feedback in a [NOR latch](../../skills/technical-svg/references/examples/nor-latch.svg). Find the [hold interval](../../skills/technical-svg/references/examples/latch-timing.svg) between the two input pulses.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/nor-latch.svg" width="360" alt="Q stays high and its complement stays low with both inputs low after set.">
  <img src="../../skills/technical-svg/references/examples/latch-timing.svg" width="360" alt="Q rises with set at 1 and stays high until reset at 4.">
</p>

Group the [four corners](../../skills/technical-svg/references/examples/karnaugh-corners.svg) of a Karnaugh map. Reordering the variables puts the same terms in [one row](../../skills/technical-svg/references/examples/karnaugh-row.svg).

<p align="center">
  <img src="../../skills/technical-svg/references/examples/karnaugh-corners.svg" width="360" alt="The four ones touch across the horizontal and vertical boundaries.">
  <img src="../../skills/technical-svg/references/examples/karnaugh-row.svg" width="360" alt="With BD on the rows, all four ones occupy row 00.">
</p>

Read each stage of the [shift register](../../skills/technical-svg/references/examples/shift-register.svg) immediately after the corresponding [clock edge](../../skills/technical-svg/references/examples/shift-timing.svg).

<p align="center">
  <img src="../../skills/technical-svg/references/examples/shift-register.svg" width="360" alt="The register shifts through 1000, 0100, 1010 and 1101.">
  <img src="../../skills/technical-svg/references/examples/shift-timing.svg" width="360" alt="The first 1 moves from Q3 to Q0 on successive rising edges.">
</p>

Count the [transformer windings](../../skills/technical-svg/references/examples/transformer.svg) and compare the [power](../../skills/technical-svg/references/examples/transformer-power.svg) on both sides under an ideal resistive load.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/transformer.svg" width="360" alt="Eight primary turns and four secondary turns convert 12 V to 6 V.">
  <img src="../../skills/technical-svg/references/examples/transformer-power.svg" width="360" alt="Both rectangles cover 12 W as current doubles from 1 A to 2 A.">
</p>

Two inputs are high. Read the winning index at the [priority encoder](../../skills/technical-svg/references/examples/priority-encoder.svg) output.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/priority-encoder.svg" width="360" alt="D2 outranks D1. The encoder outputs binary 10 and raises Valid.">
</p>

Match the eighth rising edge in the [counter timing diagram](../../skills/technical-svg/references/examples/counter-timing.svg) to the wraparound on the [state wheel](../../skills/technical-svg/references/examples/counter-states.svg).

<p align="center">
  <img src="../../skills/technical-svg/references/examples/counter-timing.svg" width="360" alt="The three bits start at zero, reach seven after seven rising edges and return to zero on the eighth.">
  <img src="../../skills/technical-svg/references/examples/counter-states.svg" width="360" alt="The counter advances through all eight states from 000 to 111 and back to 000.">
</p>

Trace the branches of a [current divider](../../skills/technical-svg/references/examples/current-divider.svg). Compare the [flow widths](../../skills/technical-svg/references/examples/current-flow.svg) before and after the split.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/current-divider.svg" width="360" alt="Across 6 V, the 2 kΩ branch draws 3 mA and the 3 kΩ branch draws 2 mA.">
  <img src="../../skills/technical-svg/references/examples/current-flow.svg" width="360" alt="A 5 mA flow splits in a 3 to 2 ratio and rejoins at 5 mA.">
</p>

[Back to top](#circuits-and-logic) · [← SVG gallery](../../GALLERY.md#circuits-and-logic) · [README](../../README.md)
