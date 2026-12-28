# technical-svg

A personal Codex skill for drawing and refining editable SVG diagrams, technical illustrations and icon families. Bring a sketch, a transition table, a README or a codebase. The skill preserves approved layouts, checks relationships against the source and previews the result on light and dark backgrounds.

<p align="center">
  <img src="skills/technical-svg/references/examples/architecture.svg" width="560" alt="Two command sources control one shared monitor. A central DDC route runs between the two separate HDMI video paths.">
</p>

[Read the paths in text](skills/technical-svg/references/compact.md#shared-monitor)

## Use it

> Use $technical-svg to diagram the request path in this repository. Distinguish control flow from data transfer. Keep it legible at 640 and 360 pixels.

> Use $technical-svg to review this diagram at desktop and phone widths. Report findings before editing.

> Use $technical-svg to polish this state machine. Preserve the grid, numbered transitions and self-loops. Check both themes.

> Use $technical-svg to draw six toolbar icons that match our DESIGN.md. Show them at 16, 24 and 32 pixels.

## Save a favorite

> Save this as a reference.

Say this after an SVG you like, or select the file and type `$technical-svg save this`. Codex checks for duplicates, saves the example and its reusable lesson, and commits the update locally in the skill repository. It leaves the original in place. Ask separately to push. For sensitive material, say “save just the lesson” to keep the artwork out of the library.

## Install in Codex

For a personal installation on macOS or Linux, clone the repository and link the skill directory. Edit the checkout to update the installed copy.

```sh
git clone https://github.com/RexYuan/technical-svg.git
cd technical-svg
skills_dir="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$skills_dir"
ln -s "$PWD/skills/technical-svg" "$skills_dir/technical-svg"
```

If the name is already installed, inspect the existing entry before creating another link. Start a new Codex thread and use `$technical-svg`. To remove this installation, unlink only the symlink you created.

## How it works

[SKILL.md](skills/technical-svg/SKILL.md) describes the workflow and when to use it. [DESIGN.md](skills/technical-svg/DESIGN.md) holds the default palette, type, spacing, shape and component rules in the [Google Labs format](https://github.com/google-labs-code/design.md). The target project’s design guidance takes precedence over these defaults.

## Reference gallery

The [shared monitor architecture](skills/technical-svg/references/examples/architecture.svg) sets the visual standard. The state overview and verification walk show how the same visual language can answer different questions.

| Example | What to borrow |
| --- | --- |
| [Architecture](skills/technical-svg/references/examples/architecture.svg) | A central controller, separate signal paths and labeled ports |
| [State overview](skills/technical-svg/references/examples/display-states.svg) | Compact universal rules and keyboard labels |
| [Verification walk](skills/technical-svg/references/examples/verify.svg) | Sixteen numbered steps, shared edges and circular self-loops |
| [Hardware](skills/technical-svg/references/examples/uwu-layout.svg) | Physical proportions and keycap construction |
| [Icons](skills/technical-svg/references/examples/tools.svg) | Shared geometry, weight and adaptive accents |
| [Export](skills/technical-svg/references/examples/export.svg) and [compact export](skills/technical-svg/references/examples/export-compact.svg) | One retry sequence at 640 and 360 px, with [eight shared events](skills/technical-svg/references/diagrams.md#sequence-diagrams) |
| [Map tile cache](skills/technical-svg/references/examples/tile-cache.svg) | A highlighted cell that reappears as the returned map tile |
| [Seat reservation](skills/technical-svg/references/examples/reservation.svg) | A fixed seat stub, changing ticket status and a renewal loop |
| [Download](skills/technical-svg/references/examples/download.svg) | An inline glyph with [host color previews](skills/technical-svg/references/icons.md#preview-an-inline-glyph) |
| [Transcription](skills/technical-svg/references/examples/transcription-outputs.svg) | Route audio and captions along a shared output bus |
| [Parallel delay](skills/technical-svg/references/examples/parallel-delay.svg) | Trace the dry signal and echoes into the mix on a shared time axis |
| [Studio network](skills/technical-svg/references/examples/studio-network.svg) | Separate Wi-Fi from Ethernet with line patterns and device silhouettes |
| [Arrival stream](skills/technical-svg/references/examples/arrival-stream.svg) | Show one event reaching two independent subscribers |
| [Distinct rows](skills/technical-svg/references/examples/distinct-rows.svg) | Align rows above and below a filter to show which readings survive |
| [Packet headers](skills/technical-svg/references/examples/packet-headers.svg) | Align the payload as each layer adds its header |
| [Release gate](skills/technical-svg/references/examples/release-gate.svg) | Keep the successful path straight and route retries around the side |
| [Parallel build](skills/technical-svg/references/examples/parallel-build.svg) | Join the test and build branches before deployment |
| [Git merge](skills/technical-svg/references/examples/git-merge.svg) | Trace both parents of a merge on separate commit lanes |
| [Print sequence](skills/technical-svg/references/examples/print-sequence.svg) | Separate the queue receipt from the final acknowledgement |
| [Playback states](skills/technical-svg/references/examples/playback-states.svg) | Give Stop a clear route back to Idle |
| [Editorial swimlanes](skills/technical-svg/references/examples/editorial-swimlanes.svg) and [numbered handoffs](skills/technical-svg/references/examples/editorial-handoffs.svg) | Show the same revision by responsibility or by step |
| [Vector editor types](skills/technical-svg/references/examples/vector-types.svg) | Give the parent class visual weight and distinguish the subclasses with small editing handles |
| [Library schema](skills/technical-svg/references/examples/library-schema.svg) | Connect keys directly to the corresponding fields |
| [Circular buffer](skills/technical-svg/references/examples/circular-buffer.svg) | Distinguish address order from the order of unread values |
| [Address translation](skills/technical-svg/references/examples/address-translation.svg) and [memory maps](skills/technical-svg/references/examples/memory-maps.svg) | Follow one byte through a lookup and locate it in both address spaces |
| [Project tree](skills/technical-svg/references/examples/project-tree.svg) | Align connectors with the directory that owns each entry |
| [Breadth-first search](skills/technical-svg/references/examples/breadth-first-search.svg) | Group vertices by their distance from the starting vertex |
| [Serial timing](skills/technical-svg/references/examples/serial-timing.svg) | Project each clock edge through the data trace to its bit |
| [Request waterfall](skills/technical-svg/references/examples/request-waterfall.svg) | Compare overlapping spans on one time axis |
| [Thermostat](skills/technical-svg/references/examples/thermostat.svg) | Align threshold crossings with changes in heater state |
| [Gear reduction](skills/technical-svg/references/examples/gear-reduction.svg) and [angled shafts](skills/technical-svg/references/examples/gear-shafts.svg) | Compare tooth contact and turns per second across two projections |
| [Transport controller](skills/technical-svg/references/examples/transport-controller.svg) | Align key symbols, leader lines and action labels |
| [Exploded drive](skills/technical-svg/references/examples/drive-exploded.svg) and [drive parts](skills/technical-svg/references/examples/drive-parts.svg) | Compare assembled alignment with individual part outlines |

The first four examples come from [uwu-display](https://github.com/RexYuan/uwu-display). They are bundled here so the skill works without a second checkout. For narrow screens, see the [routing summary and ordered table](skills/technical-svg/references/compact.md).

## Check a drawing

The scripts use the Python 3 standard library. Previews also need a local Chrome or Chromium browser. Set `CHROME_BIN` to the executable if discovery fails.

```sh
skill=skills/technical-svg
python3 "$skill/scripts/validate-svg.py" "$skill"/references/examples/*.svg
python3 "$skill/scripts/preview-svg.py" "$skill/references/examples/display-states.svg" \
  --widths 432 360 --out "$(mktemp -d)"
```

Each PNG shows light on the left and dark on the right. The checker flags structural problems such as duplicate IDs and missing references. Inspect the renders for clipped text, arrow placement and contrast. Use trusted input. The checker does not sanitize untrusted files.

The preview uses external images with automatic height. It estimates the canvas from absolute SVG dimensions or the viewBox. Pass `--height 80` for a fixed 80 px host. Check CSS-dependent sizes and inline components in the actual host. Choose a fresh output directory on each run. Existing files are protected.

## Test the skill

Run these from the repository root. The first command works offline without a browser. The second also exercises headless Chrome with an isolated profile.

```sh
python3 -m unittest discover -s tests -v
SVG_BROWSER_TESTS=1 python3 -m unittest discover -s tests -v
```

See [manual workflow checks](tests/workflows.md) for evaluating reviews and reference saves in a disposable checkout.
