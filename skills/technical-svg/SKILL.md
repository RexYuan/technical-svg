---
name: technical-svg
license: MIT
description: Draw, refine and review editable SVG diagrams, technical illustrations and icons. Use for architecture, graphs, state machines, sequences, data structures, timing charts, circuits, mechanical assemblies, motion plots and light/dark variants. Also use when asked to save a selected or recently created SVG as a reusable reference.
---

# Technical SVG

Make the relationship or silhouette easy to recognize at the size the reader will see. Preserve the user's chosen layout, terminology and existing visual identity. Use the bundled style for unspecified choices. A technically correct drawing still needs a visual idea specific to its subject.

## Choose the task

- **Review only.** Follow the subject and output checks below on the existing artwork. Keep renders outside the project. Report findings in order of impact, with the affected file, width, theme, evidence and recommended fix. Separate observed problems from assumptions. Leave sources and the library untouched unless asked to edit.
- **Draw or refine.** Follow the workflow below. When an approved layout fails at a required width, preserve it and supply a companion view.
- **Save a reference.** For an explicit request such as “save this as a reference” or “$technical-svg save this”, follow [the library workflow](references/saving.md). Praise, project file saves and requests to use an image as inspiration do not trigger a library update.

## Start from the subject

- Identify the reader's question, target dimensions and embedding context. Read the relevant code, data or spec. List the connections, states or distinguishing details that the drawing must preserve.
- For a revision, look at the rendered original. Separate changes to content, layout and styling. When asked for polish, keep the topology, ordering and approved composition. If a new layout would help, explain the constraint before discarding an approved one.
- Read any applicable `DESIGN.md` in the target project and use [the bundled DESIGN.md](DESIGN.md) for unspecified choices. Leave the project’s design file untouched unless asked to change it. Keep example-specific labels, device shapes, paths and brand marks out of unrelated work.

## Choose the composition

Use [architecture.svg](references/examples/architecture.svg) as the primary quality benchmark. For states and walks, study [display-states.svg](references/examples/display-states.svg) and [verify.svg](references/examples/verify.svg) together. Inspect the relevant source and rendering before drawing. Match the care in their [silhouettes, routes and labels](DESIGN.md#visual-benchmarks) across subjects.

For a new diagram, decide what the reader should be able to **trace, compare or locate**. Use the [composition guide](DESIGN.md#choose-by-relationship) to find a reference with a similar relationship, even in a different field. Borrow the geometry that answers the question. A revision history can use merge lanes to show ancestry or aligned text lines to show exactly what changed.

When the layout is open, compare plausible arrangements using one concrete case from the source. Follow a signal into the result, track a value through a lookup or check how far a part moves in one second. Favor the view where the reader can verify the hardest case directly. Preserve measurements, notation and physical order. Label sample values as illustrative.

For measured or simulated behavior, choose a **checkable case** before drawing. Identify the reference point, units, inputs and assumptions. Compute a boundary and an interior case. Use the same values to place the artwork, plot points and labels. When combining views, align the common variable and check that a reader can follow one sample across them. See the [slider-crank](references/examples/slider-crank.svg).

When similar outcomes could hide different causes, choose a case that exposes the difference. Two arms can reach the same target with different joint angles. A pulse can occur between readings and leave no trace in the sampled data. Decide what the reader can observe and which details require a second view. [Choose a comparison](DESIGN.md#compare-causes-and-results) before adding more labels.

Identify the evidence the reader needs. For timing, preserve the intervals. For connectivity, keep the actual paths and switch positions. For a decision, try marking the choice on the original structure first. Include a plausible rival and the evidence that rules it out. Cover the answer label. Can the reader still recover the result from the [marks and scale](DESIGN.md#make-the-result-readable)?

For a before-and-after comparison, list what changes and what stays put. Lock the unchanged order, viewpoint or port positions before routing the changed links. [Track one item](DESIGN.md#keep-track-of-the-same-item) that could easily be misplaced, such as the middle key in a [tree rotation](references/examples/tree-rotation.svg). Check its neighbors in both views.

For an object or scene, sketch the recognizable outline and the working connection first. Choose a viewing direction that exposes that connection. If the decisive detail disappears at the intended size, [change scale](DESIGN.md#move-between-the-whole-and-a-detail). Follow a shaft, hinge, cable or other landmark from the whole object into the close-up. Check that both views still describe the same assembly.

For a series, decide which drawings show the same object. Within each pair, pick a physical landmark and check its position from [each viewing direction](DESIGN.md#keep-the-viewpoint-consistent). Across independent examples, choose a form that suits each task. Keep the linework and type consistent. Hide the scenery once and restore only the cues needed to explain location, scale or clearance.

Deliver one view by default. In an A/B review, give each view a different question about [the same case](DESIGN.md#show-the-same-facts-two-ways). One can show what happened and the other why. Show options at equal width and let the user select either, both or neither.

When asked to combine candidates, identify the comparison that requires switching between them. Build one layout around the shared variable. If the same scene repeats, try one fixed background and [overlay the changing parts](references/examples/bascule-bridge.svg). For a cycle, include a return sample and verify that the final state matches the start, as in the [cam and lift curve](references/examples/eccentric-cam.svg). Remove repeated labels and check for collisions at the target width.

Keep scenario IDs across rounds. Give revisions fresh letters. When restoring an approved view, reuse the original file and ID. A pair can span rounds. A blank choice leaves the question open.

Before revising a batch, compare one drawing with an approved neighbor at the same width. Name what failed first. For a hidden contact, [choose a clearer view](DESIGN.md#choose-a-view-that-exposes-the-contact). For a tiny part, enlarge the region around it. For a style mismatch, compare outlines, fills and label weight. Check the correction on that drawing before applying it to the rest.

Before styling, place the feature that makes the subject recognizable. It might be a real connector, a repeated slice of data or the precise point where paths rejoin. Draw it directly. Use the construction notes for the parts you need.

| Work | Guidance and examples |
| --- | --- |
| Architecture, networks and pipelines | [Flows and ports](references/diagrams.md#architecture-and-flows), [systems and routing](references/diagrams.md#systems-and-routing) and [cache decision](references/examples/tile-cache.svg) |
| Circuits, logic and measurement | [Nodes, probes, gates and responses](references/diagrams.md#circuits-and-logic) |
| Processor timing and memory | [Stage occupancy and cache replacement](references/diagrams.md#processors-and-caches) |
| Searches, queues and shared resources | [Decisions and state changes](references/diagrams.md#decisions-and-state-changes) |
| Parts, cutaways and motion | [Projection, section planes and travel](references/icons.md#sections-and-motion), [joints and assemblies](references/icons.md#joints-and-assemblies), [machines and close-ups](references/icons.md#machines-and-close-ups), [contact and clearance](references/icons.md#contact-and-clearance) |
| Vehicles, scenes and interiors | [Exploded layers, connections and control layouts](references/icons.md#vehicles-and-interiors) |
| Signals and feedback | [Aligned traces and switching thresholds](references/diagrams.md#signals-and-feedback), [sampling and direction](references/diagrams.md#sampling-and-direction) |
| Branches, dependencies and ownership | [Decisions and handoffs](references/diagrams.md#decisions-and-handoffs) |
| Hierarchies, records, memory and traces | [Structure and timing](references/diagrams.md#structure-and-timing), [swaps and permutations](references/diagrams.md#swaps-and-permutations) |
| Sequence diagrams | [Event list](references/diagrams.md#sequence-diagrams), [full sequence](references/examples/export.svg) and [compact sequence](references/examples/export-compact.svg) |
| State machines, numbered walks | [Transitions and loops](references/diagrams.md#finite-state-machines) and [custom project style](references/examples/reservation.svg) |
| Icons, hardware and mechanisms | [Icon construction](references/icons.md), [physical layout and motion](references/icons.md#hardware-illustrations), [icon family](references/examples/tools.svg), [inline glyph](references/examples/download.svg) and [keypad](references/examples/uwu-layout.svg) |

## Draw and deliver

1. Block out the content at the intended width and check the narrowest embed. If essential type falls below the project’s minimum (default review trigger of 12 CSS px), review the layout using [the sizing guidance](DESIGN.md#typography). Reserve space for labels, ports, loops and outer margins before routing. Keep the main path obvious at a glance.
2. Author the requested vector source. Default to standalone SVG using a viewBox, editable text, internal CSS and descriptive groups. Respect source formats and build systems already in use. Keep related art consistent across files.
3. For standalone diagrams give the title and description separate IDs. Use `role="img"`, `aria-labelledby` for the title and `aria-describedby` for the description. In a README add useful alt text and a relative image path. Include a text equivalent nearby if following the drawing is essential. For inline icons, label the control and hide a redundant glyph from assistive technology.
4. Run the checks below. Inspect the PNGs beside the relevant reference at the intended scale. Apply the [visual review](DESIGN.md#dos-and-donts) and answer the reader’s question from the drawing alone. Trace every connector and verify labels against the source. Check the chosen case in every view, including the inactive path, return stroke or empty slot where applicable. For rearrangements, follow one item end to end, then account for every item at the destination. Correct and rerender affected views. If small versions fail, simplify or split the view without losing information.
5. Return the editable files and requested integration. Keep temporary renders out of the user's repository unless requested. State what was actually checked, any missing visual checks and important assumptions.

## Check the output

Use the checks available in the current environment. With Python 3, run the bundled checker. With a compatible browser, also render both themes. If execution is unavailable, inspect the markup and geometry directly, deliver the editable source and report the checks you could not run.

Resolve script paths from this skill's directory. Replace the sample input with the actual file. Run from the target project with `SKILL_DIR` set to the directory containing this SKILL.md.

```sh
python3 "$SKILL_DIR/scripts/validate-svg.py" diagram.svg
preview_dir=$(mktemp -d)
python3 "$SKILL_DIR/scripts/preview-svg.py" diagram.svg --out "$preview_dir" --widths 720 360
```

Use the actual embed widths. The preview assumes an external image with automatic height. For a fixed-height host, pass `--height`. For inline icons, [simulate the host colors](references/icons.md#preview-an-inline-glyph) and check the real component. A sprite needs a visible `use` instance.

Use trusted artwork. The Python 3 checker lints a portable static subset. It cannot establish safety, geometry or semantic correctness. The preview uses local Chrome or Chromium with a disposable profile. Set `CHROME_BIN` if needed. If unavailable, use another SVG renderer and check both themes where supported.

On macOS, the preview script stops before starting Chrome under Codex Seatbelt because Chrome can crash during startup there. Use an authorized browser environment or another renderer. Let the preview process exit on its own. If startup fails, stop the batch and diagnose the first failure before retrying.
