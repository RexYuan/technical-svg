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

Follow the same field through [copy-on-write](../../skills/technical-svg/references/examples/copy-on-write.svg). Which process still sees the original value?

<p align="center">
  <img src="../../skills/technical-svg/references/examples/copy-on-write.svg" width="360" alt="A keeps 4 in frame 7. B writes 8 in its private copy in frame 9.">
</p>

Match each break in the [execution lanes](../../skills/technical-svg/references/examples/interrupt-lanes.svg) to the top of the [interrupt stack](../../skills/technical-svg/references/examples/interrupt-stack.svg).

<p align="center">
  <img src="../../skills/technical-svg/references/examples/interrupt-lanes.svg" width="360" alt="A sensor interrupts the timer at 3 ms. The timer resumes at 5 ms and returns to the main task at 6 ms.">
  <img src="../../skills/technical-svg/references/examples/interrupt-stack.svg" width="360" alt="The main task stays at the bottom while two handlers enter and return in reverse order.">
</p>

Find where a [four-byte load](../../skills/technical-svg/references/examples/cache-span.svg) crosses a cache line. Check the [offsets](../../skills/technical-svg/references/examples/cache-offsets.svg) on either side of the boundary.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/cache-span.svg" width="360" alt="Bytes 6 and 7 lie in the first line and bytes 8 and 9 in the next.">
  <img src="../../skills/technical-svg/references/examples/cache-offsets.svg" width="360" alt="The offsets wrap from 7 to 0 when the line number advances.">
</p>

Compare a row and a column of [interleaved memory](../../skills/technical-svg/references/examples/memory-banks.svg). How many banks can serve each request group?

<p align="center">
  <img src="../../skills/technical-svg/references/examples/memory-banks.svg" width="360" alt="Words 0, 1, 2 and 3 use four banks. Words 0, 4, 8 and 12 all use bank 0.">
</p>

Locate chunk 7 in a [striped array](../../skills/technical-svg/references/examples/disk-striping.svg) and check the [quotient and remainder](../../skills/technical-svg/references/examples/stripe-lookup.svg).

<p align="center">
  <img src="../../skills/technical-svg/references/examples/disk-striping.svg" width="360" alt="The third stripe holds chunks 6, 7 and 8 on disks 0, 1 and 2 respectively.">
  <img src="../../skills/technical-svg/references/examples/stripe-lookup.svg" width="360" alt="Dividing 7 by 3 gives stripe 2 with remainder 1, selecting disk 1.">
</p>

[Back to top](#processors) · [← SVG gallery](../../GALLERY.md#processors) · [README](../../README.md)
