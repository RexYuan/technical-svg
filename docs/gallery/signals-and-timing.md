# Signals and timing

[← SVG gallery](../../GALLERY.md#signals-and-timing) · [README](../../README.md)

Read a bit on each rising edge in the [serial trace](../../skills/technical-svg/references/examples/serial-timing.svg). In the [request waterfall](../../skills/technical-svg/references/examples/request-waterfall.svg), use the shared time axis to see which operations overlap.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/serial-timing.svg" width="360" alt="Four rising edges capture the bits 1, 0, 1 and 1.">
  <img src="../../skills/technical-svg/references/examples/request-waterfall.svg" width="360" alt="An illustrative 80 ms request includes a 20 ms cache lookup concurrent with a 50 ms query.">
</p>

The [audio delay](../../skills/technical-svg/references/examples/parallel-delay.svg) lines up each echo with its place in the mix. The [thermostat](../../skills/technical-svg/references/examples/thermostat.svg) lines up temperature thresholds with heater switches.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/parallel-delay.svg" width="360" alt="The mixed signal contains one direct pulse followed by three fading echoes.">
  <img src="../../skills/technical-svg/references/examples/thermostat.svg" width="360" alt="The heater switches on at 19 °C and off at 21 °C. Between thresholds it keeps its prior state.">
</p>

Find beats 3 and 4 in the original recording, then follow the [audio loop selection](../../skills/technical-svg/references/examples/loop-selection.svg) into playback. The same two waveform peaks recur in each pass.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/loop-selection.svg" width="360" alt="The eight-beat recording stays intact while playback repeats beats 3 and 4 three times in order.">
</p>

Read the [encoder channels](../../skills/technical-svg/references/examples/encoder-phases.svg) in time order, then walk the [state ring](../../skills/technical-svg/references/examples/encoder-states.svg) forward and backward.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/encoder-phases.svg" width="360" alt="A leads B in forward motion. B leads A in reverse.">
  <img src="../../skills/technical-svg/references/examples/encoder-states.svg" width="360" alt="Forward motion visits 00, 10, 11, 01 and 00. Reversing the order subtracts one count per edge.">
</p>

The [sampled waves](../../skills/technical-svg/references/examples/sampling-alias.svg) agree at every dot. The [phase comparison](../../skills/technical-svg/references/examples/sampling-phase.svg) reveals the extra turn between samples.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/sampling-alias.svg" width="360" alt="At four samples per second, 1 Hz and 5 Hz sine waves both yield 0, 1, 0, −1, 0 in one second.">
  <img src="../../skills/technical-svg/references/examples/sampling-phase.svg" width="360" alt="The two waves advance 90 and 450 degrees per sample, ending at the same phase.">
</p>

Use the dashed mean lines to compare [pulse widths](../../skills/technical-svg/references/examples/pwm-duty.svg) at a fixed period.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/pwm-duty.svg" width="360" alt="For 4 V pulses, increasing duty from 25% to 75% raises the mean from 1 V to 3 V.">
</p>

Read the [UART frame](../../skills/technical-svg/references/examples/uart-frame.svg) at the sample dots. The bracket isolates the data bits.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/uart-frame.svg" width="360" alt="Between a low start and high stop, 11001010 in transmission order encodes 0x53 least significant bit first.">
</p>

Locate 2.6 V on the [transfer curve](../../skills/technical-svg/references/examples/adc-steps.svg) and count the [thresholds](../../skills/technical-svg/references/examples/adc-thresholds.svg) it passes.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/adc-steps.svg" width="360" alt="The interval from 2 V inclusive to 3 V exclusive maps to binary 10.">
  <img src="../../skills/technical-svg/references/examples/adc-thresholds.svg" width="360" alt="The input reaches the 1 V and 2 V thresholds and falls short of 3 V.">
</p>

Slide a [three-sample window](../../skills/technical-svg/references/examples/averaging-windows.svg) along the input. Read each mean at the last contributing sample in the [aligned traces](../../skills/technical-svg/references/examples/moving-average.svg).

<p align="center">
  <img src="../../skills/technical-svg/references/examples/averaging-windows.svg" width="360" alt="The sums 12, 18 and 15 give means 4, 6 and 5.">
  <img src="../../skills/technical-svg/references/examples/moving-average.svg" width="360" alt="Output starts at sample 3 and ends at sample 5.">
</p>

[Back to top](#signals-and-timing) · [← SVG gallery](../../GALLERY.md#signals-and-timing) · [README](../../README.md)
