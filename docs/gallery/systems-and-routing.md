# Systems and routing

[← SVG gallery](../../GALLERY.md#systems-and-routing) · [README](../../README.md)

The [studio network](../../skills/technical-svg/references/examples/studio-network.svg) distinguishes wired and wireless links. In the [arrival stream](../../skills/technical-svg/references/examples/arrival-stream.svg), two subscribers receive the same event independently.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/studio-network.svg" width="360" alt="A phone uses Wi-Fi while a switch connects the router, laptop and network storage.">
  <img src="../../skills/technical-svg/references/examples/arrival-stream.svg" width="360" alt="The arrival of train R7 updates the platform board and sends a phone alert.">
</p>

Trace two file formats from the [transcription worker](../../skills/technical-svg/references/examples/transcription-outputs.svg), then compare the rows above and below the [duplicate filter](../../skills/technical-svg/references/examples/distinct-rows.svg).

<p align="center">
  <img src="../../skills/technical-svg/references/examples/transcription-outputs.svg" width="360" alt="One recording produces a WAV file and VTT captions.">
  <img src="../../skills/technical-svg/references/examples/distinct-rows.svg" width="360" alt="The filter removes a duplicate A1 reading and sends one A1 and one B2 row to storage.">
</p>

A hit in the [map tile cache](../../skills/technical-svg/references/examples/tile-cache.svg) bypasses rendering. A failed check in the [release gate](../../skills/technical-svg/references/examples/release-gate.svg) returns the author to a fresh push.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/tile-cache.svg" width="360" alt="A cache hit reads the saved map tile. A miss renders and caches it. Both paths return the same PNG.">
  <img src="../../skills/technical-svg/references/examples/release-gate.svg" width="360" alt="A successful test publishes the build. A failure leads to a fix and another push.">
</p>

Find the longest match in a [routing table](../../skills/technical-svg/references/examples/prefix-table.svg) or follow the destination bits through the [prefix tree](../../skills/technical-svg/references/examples/prefix-trie.svg).

<p align="center">
  <img src="../../skills/technical-svg/references/examples/prefix-table.svg" width="360" alt="Three prefixes match 10110110. Port C matches the first four bits.">
  <img src="../../skills/technical-svg/references/examples/prefix-trie.svg" width="360" alt="The path passes 10 and 101 before reaching 1011 at port C.">
</p>

Follow the reply to all three [callers](../../skills/technical-svg/references/examples/request-coalescing.svg) or compare their [waiting times](../../skills/technical-svg/references/examples/shared-fetch.svg).

<p align="center">
  <img src="../../skills/technical-svg/references/examples/request-coalescing.svg" width="360" alt="Three requests for K share one fetch and receive V.">
  <img src="../../skills/technical-svg/references/examples/shared-fetch.svg" width="360" alt="B and C join A while its lookup is still pending. All three finish together.">
</p>

Follow the [lost frame](../../skills/technical-svg/references/examples/retransmission.svg) on the wire and inspect the [receive buffer](../../skills/technical-svg/references/examples/receive-buffer.svg) while the receiver waits.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/retransmission.svg" width="360" alt="Frame 2 is lost and retried after frame 3 arrives.">
  <img src="../../skills/technical-svg/references/examples/receive-buffer.svg" width="360" alt="The receiver holds 3 until 2 arrives, then delivers both in order.">
</p>

Send a burst through the [token bucket](../../skills/technical-svg/references/examples/token-bucket.svg), then check the [balance](../../skills/technical-svg/references/examples/token-balance.svg) before and after the refill.

<p align="center">
  <img src="../../skills/technical-svg/references/examples/token-bucket.svg" width="360" alt="Three tokens admit the first three packets. The fourth is dropped and the fifth passes after a refill.">
  <img src="../../skills/technical-svg/references/examples/token-balance.svg" width="360" alt="Packet 4 leaves the bucket at zero. One new token arrives before packet 5.">
</p>

Trace the surviving route from A to C after a [switch link fails](../../skills/technical-svg/references/examples/switch-failover.svg).

<p align="center">
  <img src="../../skills/technical-svg/references/examples/switch-failover.svg" width="360" alt="The blocked B–C link begins forwarding after A–C fails. Traffic from A reaches C through B.">
</p>

Trace the cables across a [patch panel](../../skills/technical-svg/references/examples/patch-panel.svg) and check each destination against the [source list](../../skills/technical-svg/references/examples/patch-sources.svg).

<p align="center">
  <img src="../../skills/technical-svg/references/examples/patch-panel.svg" width="360" alt="The microphone reaches input 2, the keyboard input 3 and the guitar input 1. Cables cross without joining.">
  <img src="../../skills/technical-svg/references/examples/patch-sources.svg" width="360" alt="Input 1 receives guitar, input 2 receives the microphone and input 3 receives the keyboard.">
</p>

[Back to top](#systems-and-routing) · [← SVG gallery](../../GALLERY.md#systems-and-routing) · [README](../../README.md)
