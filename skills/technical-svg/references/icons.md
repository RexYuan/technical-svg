# Icon and hardware construction

## Icon families

Start with the distinguishing silhouette. Sketch all family members on a shared grid before adding detail. A useful starting point for a 24-unit box is a 2-unit inset and 1.75-unit strokes with round caps. Give horizontal and vertical lines crisp pixel alignment at the main size. Let circular shapes overshoot a flat peer slightly if they appear smaller.

Use compound paths, arcs and simple primitives. Prefer a few continuous paths over many adjacent fragments. Ensure holes show the actual background. Test a filled variant on both light and dark surfaces. Avoid letters, emoji, icon fonts and tiny decorative details unless lettering carries essential meaning.

In [tools.svg](examples/tools.svg) the three silhouettes use the same stroke and accent, with different amounts of negative space. Compare visual weight at 16, 24 and 32 px per icon. If strokes merge, redraw a simpler small size. Scaling the entire sample row to 16 px would test the wrong thing.

For delivery, keep each reusable glyph in its own viewBox or use the project's sprite system. If inserting several SVGs inline, namespace IDs and fragment references. For icon-only buttons, put the action name on the control. When an adjacent label already conveys the action, hide the glyph from assistive technology.

## Preview an inline glyph

The [download glyph](examples/download.svg) uses `currentColor`. Embed its SVG markup inside a button labeled “Download” and keep the glyph hidden from assistive technology. Check the actual button in both themes. An external image has its own color context.

For a quick approximation, supply the two host colors. The preview sets a fallback `color` on in-memory copies and leaves explicit root colors in place. This does not reproduce host selectors, inherited variables or sprite styling.

```sh
python3 "$SKILL_DIR/scripts/preview-svg.py" "$SKILL_DIR/references/examples/download.svg" \
  --widths 16 24 32 --current-color '#18293c' '#edf3fa' --out "$(mktemp -d)"
```

For a sprite, inspect a real `use` instance. To isolate a glyph from the tools row, make a temporary copy with the original styles and shared group, retain just one glyph, remove its placement transform and set the root to a 24 × 24 viewBox and dimensions.

## Hardware illustrations

Read the physical layout from the supplied device, photos or specifications. Preserve the ordering, proportions and count of controls. Keep a consistent projection. Use a base, inset and top face with a small vertical offset for depth. Place each symbol by visible mass and align the label baselines.

[Keypad](examples/uwu-layout.svg) keeps the case neutral and separates the auxiliary buttons by shape and color. Its platform marks are specific to that device setup. Reuse the spacing and construction principles for other equipment. Verify every depicted control against the key map.

In the [transport controller](examples/transport-controller.svg), align each key, leader and action on one vertical axis. Trace the connector separately from the controls. Preserve the device’s physical ordering and use the symbols that match its bindings.

The [exploded drive](examples/drive-exploded.svg) shows how the cover, board and base align. Use the same projection for every layer and check the mounting holes. The [orthographic parts view](examples/drive-parts.svg) makes individual outlines and connector positions easier to compare. Keep the same components and labeling order in both views.

For rotating parts, lay out the [gear pair face on](examples/gear-reduction.svg) before drawing the [angled shafts](examples/gear-shafts.svg). Space the centers by the sum of the pitch radii and turn one gear so its teeth meet gaps in the other. Check the opposing arrows on these external gears. Here 12 teeth at two turns per second and 24 teeth at one turn per second both pass 24 teeth per second at the mesh. Use the actual counts and rates for a new mechanism.
