---
name: technical-svg
description: Design, redraw or review editable SVG architecture diagrams, state machines, flows, sequence diagrams, technical illustrations and icon families for READMEs, documentation and interfaces. Use when the task calls for precise vector geometry, visual polish or light and dark variants. Leave unrelated UI, photography and ordinary data plotting to their own workflows.
---

# Technical SVG

Make the relationship or silhouette easy to recognize at the size the reader will see. Preserve the user's chosen layout, terminology and existing visual identity. Use the bundled style for unspecified choices.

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
