---
name: technical-svg
description: Draw, refine and review editable SVG diagrams, technical illustrations and icons. Use for architecture, state machines, flows, sequence diagrams and light/dark variants. Also use when the user asks to save a selected or recently created SVG as a reusable reference, for example “save this as a reference”.
---

# Technical SVG

Make the relationship or silhouette easy to recognize at the size the reader will see. Preserve the user's chosen layout, terminology and existing visual identity. Use the bundled style for unspecified choices.

## Save a reference

When the user says **“save this as a reference”** about an SVG or **“$technical-svg save this”**, follow this workflow instead of redrawing the artwork. Praise alone, saving a project file and using an image as inspiration for the current task do not request a library update.

1. Use the selected SVG or the clear latest result. Resolve the editable source from the conversation and files. If several candidates remain, ask which one. Respect requests to save only a lesson.
2. Resolve any symlinks to this SKILL.md and locate the skill's own Git checkout. If there is no editable checkout, ask where to save it. Check Git status before editing. Leave the source project untouched. Inspect the SVG, including metadata, for private details and reuse restrictions. If unsuitable for a public library, keep only a generic lesson and explain why.
3. Compare the rendering with existing examples. For a distinct example, copy the original SVG to `references/examples/` with a descriptive, unused filename. Reuse an existing match. Never overwrite another example or add an identical copy.
4. Link the example from the relevant guide below and describe what works, when to use it and what is specific to this example. Keep the repository README's gallery current. Update DESIGN.md only for a general visual rule and SKILL.md only for workflow changes. Preserve approved conventions.
5. Follow [the output checks](#check-the-output) for new artwork. Verify links and run the skill repository's tests. Review and locally commit only this update in the skill repository unless the user says otherwise. Leave unrelated staged edits alone. Skip empty commits. Push only on explicit request.

Report what was saved, the reusable lesson and the local commit, or say what prevented the save.

## Start from the subject

- Identify the reader's question, target dimensions and embedding context. Read the relevant code, data or spec. List the connections, states or distinguishing details that the drawing must preserve.
- For a revision, look at the rendered original. Separate changes to content, layout and styling. When asked for polish, keep the topology, ordering and approved composition. If a new layout would help, explain the constraint before discarding an approved one.
- Read any applicable `DESIGN.md` in the target project and use [the bundled DESIGN.md](DESIGN.md) for unspecified choices. Leave the project’s design file untouched unless asked to change it. Choose the closest example below and inspect its source and rendering. Adapt its conventions to the current subject. Keep example-specific labels, device shapes, paths and brand marks out of unrelated work.

| Work | Guidance and examples |
| --- | --- |
| Architecture, flowcharts, sequence diagrams | [Diagram construction](references/diagrams.md) and [shared monitor architecture](references/examples/architecture.svg) |
| State machines, numbered walks | [Diagram construction](references/diagrams.md), [summary](references/examples/display-states.svg) and [complete walk](references/examples/verify.svg) |
| Icons and hardware | [Icon construction](references/icons.md), [icon family](references/examples/tools.svg) and [keypad](references/examples/uwu-layout.svg) |

## Draw and deliver

1. Block out the content at the intended rendered width. Reserve space for labels, ports, loops and outer margins before routing. Keep the main path obvious at a glance.
2. Author the requested vector source. Default to standalone SVG using a viewBox, editable text, internal CSS and descriptive groups. Respect source formats and build systems already in use. Keep related art consistent across files.
3. For standalone diagrams include a meaningful title, short description and accessible name. In a README add useful alt text and a relative image path. Include a text equivalent nearby if following the drawing is essential. For inline icons, label the control and hide a redundant glyph from assistive technology.
4. Run the checks below. Inspect the PNGs visually, correct the source, and rerender affected views. Trace every connector and verify labels against the original content. If small versions fail, simplify or split the view without losing information.
5. Return the editable files and requested integration. Keep temporary renders out of the user's repository unless requested. State what was actually checked, any missing visual checks and important assumptions.

## Check the output

Resolve script paths from this skill's directory. Replace the sample input with the actual file. Run from the target project with `SKILL_DIR` set to the directory containing this SKILL.md.

```sh
python3 "$SKILL_DIR/scripts/validate-svg.py" diagram.svg
preview_dir=$(mktemp -d)
python3 "$SKILL_DIR/scripts/preview-svg.py" diagram.svg --out "$preview_dir" --widths 720 360
```

Use the real embed width in place of 720. For standalone icons try `--widths 16 24 32`. The checker uses Python 3 and checks a portable static subset. It cannot establish rendering quality or semantic correctness. The preview tool uses local Chrome or Chromium with a disposable profile. Set `CHROME_BIN` if needed. If unavailable, use another available SVG renderer and check both themes where supported. See [review criteria](DESIGN.md#dos-and-donts) before signing off.
