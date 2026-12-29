# Processors

[← SVG gallery](../../GALLERY.md#processors) · [README](../../README.md)

Track one instruction across the [pipeline](../../skills/technical-svg/references/examples/pipeline-instructions.svg), then read the same cycles by [hardware stage](../../skills/technical-svg/references/examples/pipeline-stages.svg). In cycle 3, all three instructions are in flight.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/pipeline-instructions.svg" width="360" alt="A executes, B decodes and C enters fetch in cycle 3.">
  <img src="../../skills/technical-svg/references/examples/pipeline-stages.svg" width="360" alt="The write stage completes A, B and C in cycles 4, 5 and 6.">
</p>

Both reads in the [cache](../../skills/technical-svg/references/examples/cache-replacement.svg) use line 1. The second replaces the entire four-byte block.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/cache-replacement.svg" width="360" alt="In a four-line direct-mapped cache, reading 0x34 after 0x24 replaces tag 2 with tag 3 and leaves addresses 0x34 through 0x37 in line 1.">
</p>

Read [byte order](../../skills/technical-svg/references/examples/byte-order.svg) by address or [trace each byte](../../skills/technical-svg/references/examples/byte-routes.svg) between the two layouts of the same word.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/byte-order.svg" width="360" alt="For 0x12345678, address 0x100 contains 78 in little-endian order and 12 in big-endian order.">
  <img src="../../skills/technical-svg/references/examples/byte-routes.svg" width="360" alt="At ascending addresses the hex bytes 12, 34, 56, 78 become 78, 56, 34, 12.">
</p>

Trace the [buddy splits](../../skills/technical-svg/references/examples/buddy-tree.svg), then measure the unused space inside the [allocated block](../../skills/technical-svg/references/examples/buddy-blocks.svg).

<p align="center">
  <img src="../../skills/technical-svg/references/examples/buddy-tree.svg" width="360" alt="Splitting 32 KiB twice leaves an 8 KiB allocation and two free blocks.">
  <img src="../../skills/technical-svg/references/examples/buddy-blocks.svg" width="360" alt="A 6 KiB request leaves 2 KiB unused within the first block and 24 KiB free outside.">
</p>

Read [CPU time](../../skills/technical-svg/references/examples/round-robin.svg) by task and the [ready queue](../../skills/technical-svg/references/examples/ready-queue.svg) by dispatch. Watch the queue shrink when a task finishes early.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/round-robin.svg" width="360" alt="C finishes at 5 ms, B at 8 ms and A at 9 ms.">
  <img src="../../skills/technical-svg/references/examples/ready-queue.svg" width="360" alt="The queue dispatches A, B, C, A, B and A with a maximum of 2 ms each.">
</p>

[Back to top](#processors) · [← SVG gallery](../../GALLERY.md#processors) · [README](../../README.md)
