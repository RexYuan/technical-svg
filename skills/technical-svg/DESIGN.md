---
version: alpha
name: Technical SVG
description: A visual system for precise, compact diagrams and icon families in light and dark documentation.
omitted:
  - section: motion
    reason: Static illustrations
colors:
  light:
    paper: "#ffffff"
    text: "#18293c"
    connector: "#374b61"
    secondary: "#374b61"
    surface: "#f7f9fc"
    border: "#90a2b8"
    accent: "#2655bf"
    on-accent: "#ffffff"
    active: "#e4f7f1"
    active-border: "#0a8172"
    idle: "#eff1fb"
    idle-border: "#6571a3"
    focus: "#162e46"
  dark:
    paper: "#0d1117"
    text: "#edf3fa"
    connector: "#afc1d5"
    secondary: "#cbd8eb"
    surface: "#151e2c"
    border: "#7088a4"
    accent: "#9abaff"
    on-accent: "#0b2046"
    active: "#103430"
    active-border: "#48c8b1"
    idle: "#21283e"
    idle-border: "#9ba9df"
    focus: "#1e3e62"
typography:
  node:
    fontFamily: "Helvetica Neue, Arial, sans-serif"
    fontSize: 15px
    fontWeight: 600
  label:
    fontFamily: "Helvetica Neue, Arial, sans-serif"
    fontSize: 14px
    fontWeight: 500
  literal:
    fontFamily: "ui-monospace, Menlo, Consolas, monospace"
    fontSize: 14px
    fontWeight: 600
    letterSpacing: -0.2px
rounded:
  key: 4px
  node: 8px
spacing:
  unit: 4px
  inset: 12px
  gutter: 24px
components:
  keycap:
    typography: "{typography.literal}"
    rounded: "{rounded.key}"
  node:
    typography: "{typography.node}"
    rounded: "{rounded.node}"
    padding: "{spacing.inset}"
---

## Overview

Give the main relationship the clearest silhouette. Use quiet surfaces, dark type, generous routing space and one focal point. The examples from uwu-display share these roles across different compositions. Map existing project tokens to these roles first.

## Colors

Use blue to call out the sequence or a special path. Teal and indigo distinguish active and idle states. Pair each with a word, symbol, pattern or shape. For a central controller use a focus fill with light type. Match arrowheads to their edges and crossing gaps to the paper.

Define light defaults and override semantic classes in `@media (prefers-color-scheme: dark)` inside the SVG. Adapt the cutouts, badge text and keycaps too. Physical objects may keep material colors in both themes. Inline glyphs can inherit `currentColor`. An external image cannot depend on its host's CSS variables.

## Typography

Use the literal face for commands, aliases, filenames and state names. Distinguish the word “via” from an actual hostname. Use tabular numerals on step badges. Estimate the displayed type size as font size × displayed width / viewBox width. Leave room for fallback fonts and position multiline text with explicit tspan offsets.

## Layout and spacing

Use the 4 px rhythm at final display size. Allow 12–16 px inside nodes. Leave extra space for labels between peers. Align geometry, then center asymmetric glyphs and visible text by eye. Keep the outer margin at least as wide as the largest marker or keycap overhang.

## Shapes

Use circles for states, softly rounded rectangles for components and distinct outlines for annotations. Aim for 1.5–2 px strokes at the intended size. Keep line caps, joins and corner treatments consistent.

## Components

For a physical key, place the monospace label on a small rounded face over a base 2 px taller. Center it on the face. Add the action beside an unfamiliar binding. Give code literals a quieter flat background to distinguish them from keys. Reuse geometry with `defs` and `use`.

## Do's and Don'ts

- Check the silhouette first, then boundary joins, marker tips, crossings, type, margins and cropped content at actual size. Compare light and dark previews side by side.
- Count repeated elements, trace every edge and verify reading order without relying on color.
- Do not shrink dense labels to fit a phone. Reflow the arrangement or provide a compact companion view. Preserve the full semantics.
- Avoid external fonts, scripts, bitmap artwork and foreignObject in portable SVGs.
