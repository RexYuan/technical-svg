# Data and memory

[← SVG gallery](../../GALLERY.md#data-and-memory) · [README](../../README.md)

The [vector editor hierarchy](../../skills/technical-svg/references/examples/vector-types.svg) illustrates the differences between subclasses. The [library schema](../../skills/technical-svg/references/examples/library-schema.svg) connects matching keys directly.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/vector-types.svg" width="360" alt="Path and Text inherit draw() from Shape. One stores control points and the other stores a string.">
  <img src="../../skills/technical-svg/references/examples/library-schema.svg" width="360" alt="A book has many copies and each copy can have many loans.">
</p>

The [project tree](../../skills/technical-svg/references/examples/project-tree.svg) uses indentation for ownership. The [breadth-first traversal](../../skills/technical-svg/references/examples/breadth-first-search.svg) puts nodes at the same distance on one level.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/project-tree.svg" width="360" alt="Only main.ts and audio.ts belong to src. README.md and package.json belong to the project root.">
  <img src="../../skills/technical-svg/references/examples/breadth-first-search.svg" width="360" alt="From A, visit B and C first, then D, E and F.">
</p>

Follow 2 up the [min-heap](../../skills/technical-svg/references/examples/heap-tree.svg), then check the [array after each swap](../../skills/technical-svg/references/examples/heap-swaps.svg). The values it passes move down into its old positions.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/heap-tree.svg" width="360" alt="The new value 2 rises from the last leaf past 5 and 3 to the root.">
  <img src="../../skills/technical-svg/references/examples/heap-swaps.svg" width="360" alt="The insertion moves from index 6 to 2 to 0. The final array is 2, 7, 3, 10, 9, 8, 5.">
</p>

The [circular buffer](../../skills/technical-svg/references/examples/circular-buffer.svg) keeps addresses in order while reads wrap around. The [packet stack](../../skills/technical-svg/references/examples/packet-headers.svg) holds the payload in place as headers accumulate.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/circular-buffer.svg" width="360" alt="Read A through D from slots 4, 5, 0 and 1. Write next at slot 2.">
  <img src="../../skills/technical-svg/references/examples/packet-headers.svg" width="360" alt="UDP, IPv4 and Ethernet headers are prepended in turn. Widths are schematic and the trailer is omitted.">
</p>

The [address lookup](../../skills/technical-svg/references/examples/address-translation.svg) shows which bits change. The [memory maps](../../skills/technical-svg/references/examples/memory-maps.svg) locate the same byte in two address spaces.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/address-translation.svg" width="360" alt="Page 2 maps to frame 5 while offset A5 passes through unchanged.">
  <img src="../../skills/technical-svg/references/examples/memory-maps.svg" width="360" alt="Address 0x2A5 maps to 0x5A5 at the same depth within a 256-byte block.">
</p>

Find the first 4 in the [shrinking range](../../skills/technical-svg/references/examples/lower-bound.svg). The [probe sequence](../../skills/technical-svg/references/examples/search-probes.svg) explains why the search continues after a match.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/lower-bound.svg" width="360" alt="The search narrows from seven elements to three to one and returns index 1.">
  <img src="../../skills/technical-svg/references/examples/search-probes.svg" width="360" alt="The probes at indices 3 and 1 both find 4. Index 0 holds 1.">
</p>

Follow two [file names](../../skills/technical-svg/references/examples/hard-links.svg) to the same inode. Check which path survives [removing one name](../../skills/technical-svg/references/examples/unlink.svg).

<p align="center">
  <img src="../../skills/technical-svg/references/examples/hard-links.svg" width="360" alt="Both notes and copy refer to inode 42 and share its data.">
  <img src="../../skills/technical-svg/references/examples/unlink.svg" width="360" alt="Removing notes leaves copy linked to inode 42 with a link count of one.">
</p>

Follow equal keys through a [stable merge](../../skills/technical-svg/references/examples/stable-merge.svg). Compare the [two cursors](../../skills/technical-svg/references/examples/merge-cursors.svg) at the tie.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/stable-merge.svg" width="360" alt="The merged run is 1, 2, 4a, 4b, 6, 7.">
  <img src="../../skills/technical-svg/references/examples/merge-cursors.svg" width="360" alt="When both keys are 4, the merge takes 4a from the left run first.">
</p>

Follow key 25 through a [right rotation](../../skills/technical-svg/references/examples/tree-rotation.svg). How does its parent change while the sorted order stays the same?

<p align="center">
  <img src="../../skills/technical-svg/references/examples/tree-rotation.svg" width="360" alt="Key 25 changes from the right child of 20 to the left child of 30 as 20 becomes the root.">
</p>

Which [route from S to T](../../skills/technical-svg/references/examples/shortest-path.svg) costs less than either two-hop path?

<p align="center">
  <img src="../../skills/technical-svg/references/examples/shortest-path.svg" width="360" alt="S to B to A to T costs 2 + 1 + 2 = 5. The two-hop routes cost 7 and 8.">
</p>

Find the one parent link that changes in a [union by size](../../skills/technical-svg/references/examples/union-by-size.svg).

<p align="center">
  <img src="../../skills/technical-svg/references/examples/union-by-size.svg" width="360" alt="D joins the larger tree under A. E still points to D. The new set has five members.">
</p>

[Back to top](#data-and-memory) · [← SVG gallery](../../GALLERY.md#data-and-memory) · [README](../../README.md)
