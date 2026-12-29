# States and workflows

[← SVG gallery](../../GALLERY.md#states-and-workflows) · [README](../../README.md)

Compare the return paths in [playback controls](../../skills/technical-svg/references/examples/playback-states.svg) and [seat reservations](../../skills/technical-svg/references/examples/reservation.svg). The ticket keeps its seat number as its status changes.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/playback-states.svg" width="360" alt="Play starts playback. Pause and resume switch states. Stop returns from either state to idle.">
  <img src="../../skills/technical-svg/references/examples/reservation.svg" width="360" alt="Seat B12 can be held, renewed, released or sold. Payment ends the reservation process.">
</p>

The [parallel build](../../skills/technical-svg/references/examples/parallel-build.svg) waits for both checks. The [merge graph](../../skills/technical-svg/references/examples/git-merge.svg) shows which two commits are parents of the merge.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/parallel-build.svg" width="360" alt="Test and build run independently. Both must succeed before deployment.">
  <img src="../../skills/technical-svg/references/examples/git-merge.svg" width="360" alt="The fix branch splits from A. Main reaches B, and the fix reaches D through C. Both join at M.">
</p>

The same editorial revision appears as [swimlanes](../../skills/technical-svg/references/examples/editorial-swimlanes.svg) for ownership and [numbered handoffs](../../skills/technical-svg/references/examples/editorial-handoffs.svg) for order.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/editorial-swimlanes.svg" width="360" alt="The author and reviewer exchange a draft, requested edits and a revision.">
  <img src="../../skills/technical-svg/references/examples/editorial-handoffs.svg" width="360" alt="Six actions from first draft to approval, each labeled with its owner.">
</p>

A [print sequence](../../skills/technical-svg/references/examples/print-sequence.svg) separates the queue receipt from completion.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/print-sequence.svg" width="360" alt="The spooler replies Queued, waits for the printer to finish and then sends Complete.">
</p>

The [compact export](../../skills/technical-svg/references/examples/export-compact.svg) splits the sequence after job acceptance. The queue appears in both phases.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/export-compact.svg" width="360" alt="Job 42 is accepted, delivered, retried and acknowledged across two phases.">
</p>

The [full export sequence](../../skills/technical-svg/references/examples/export.svg) keeps all four participants visible. Check both layouts against the [same eight events](../../skills/technical-svg/references/diagrams.md#sequence-diagrams).

<p align="center">
  <img src="../../skills/technical-svg/references/examples/export.svg" width="640" alt="The client receives 202 Accepted before the worker requests a retry and acknowledges the second delivery.">
</p>

Walk the [deadlock cycle](../../skills/technical-svg/references/examples/lock-cycle.svg) and find the two [lock requests](../../skills/technical-svg/references/examples/lock-order.svg) that block each other.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/lock-cycle.svg" width="360" alt="A holds X and waits for Y. B holds Y and waits for X.">
  <img src="../../skills/technical-svg/references/examples/lock-order.svg" width="360" alt="Both threads acquire one lock before either asks for the other.">
</p>

Watch the last stroke disappear from the [canvas](../../skills/technical-svg/references/examples/undo-canvas.svg) and find it in the [undo and redo stacks](../../skills/technical-svg/references/examples/undo-stacks.svg).

<p align="center">
  <img src="../../skills/technical-svg/references/examples/undo-canvas.svg" width="360" alt="Undo removes the line and leaves the square and circle. Redo restores the line.">
  <img src="../../skills/technical-svg/references/examples/undo-stacks.svg" width="360" alt="The line moves from the top of the undo stack to the redo stack and back.">
</p>

[Back to top](#states-and-workflows) · [← SVG gallery](../../GALLERY.md#states-and-workflows) · [README](../../README.md)
