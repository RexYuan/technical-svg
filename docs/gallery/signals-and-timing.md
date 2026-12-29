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

At the low-pass filter’s cutoff, read the [gain](../../skills/technical-svg/references/examples/low-pass-gain.svg) and measure the [delay between peaks](../../skills/technical-svg/references/examples/low-pass-phase.svg).

<p align="center">
  <img src="../../skills/technical-svg/references/examples/low-pass-gain.svg" width="360" alt="The output amplitude is about 0.71 of the input at cutoff.">
  <img src="../../skills/technical-svg/references/examples/low-pass-phase.svg" width="360" alt="The output peak trails the input peak by one eighth of a period.">
</p>

Compare the [switch contact](../../skills/technical-svg/references/examples/debounce-trace.svg) with the [consecutive sample count](../../skills/technical-svg/references/examples/debounce-count.svg). Find the bounce that resets the count.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/debounce-trace.svg" width="360" alt="Three high samples confirm the press at 8 ms.">
  <img src="../../skills/technical-svg/references/examples/debounce-count.svg" width="360" alt="A low reading at 5 ms resets the count from two to zero.">
</p>

Measure the [first peak](../../skills/technical-svg/references/examples/overshoot.svg) relative to the target. Compare the [signed deviations](../../skills/technical-svg/references/examples/response-error.svg) at successive turning points.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/overshoot.svg" width="360" alt="The output peaks at 1.20 after one second, 20 percent above target.">
  <img src="../../skills/technical-svg/references/examples/response-error.svg" width="360" alt="The error alternates from +0.20 to −0.04 to +0.008.">
</p>

Slide the [convolution window](../../skills/technical-svg/references/examples/convolution-overlap.svg) past both ends of the input. Count only the samples inside the outline.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/convolution-overlap.svg" width="360" alt="A window of three ones crossing 1, 2, 1 yields 1, 3, 4, 3, 1.">
</p>

Follow a pulse from the [range sensor](../../skills/technical-svg/references/examples/range-sensor.svg) to its target and back. Read the turnaround time on the [distance plot](../../skills/technical-svg/references/examples/range-time.svg).

<p align="center">
  <img src="../../skills/technical-svg/references/examples/range-sensor.svg" width="360" alt="Light travels 3 m to the target and another 3 m back to the sensor.">
  <img src="../../skills/technical-svg/references/examples/range-time.svg" width="360" alt="The pulse reaches 3 m at 10 ns and returns to the sensor at 20 ns.">
</p>

Compare two targets in a [stereo camera pair](../../skills/technical-svg/references/examples/stereo-depth.svg). Measure how far the [image points](../../skills/technical-svg/references/examples/stereo-disparity.svg) shift as depth doubles.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/stereo-depth.svg" width="360" alt="With a 0.10 m baseline, disparity falls from 20 pixels at 1 m to 10 pixels at 2 m.">
  <img src="../../skills/technical-svg/references/examples/stereo-disparity.svg" width="360" alt="The near pair spans four 5-pixel ticks and the far pair spans two.">
</p>

[Back to top](#signals-and-timing) · [← SVG gallery](../../GALLERY.md#signals-and-timing) · [README](../../README.md)
