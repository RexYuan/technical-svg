# technical-svg

A personal Codex skill for drawing and refining editable SVG diagrams, technical illustrations and icon families. Bring a sketch, a transition table, a README or a codebase. The skill preserves approved layouts, checks relationships against the source and previews the result on light and dark backgrounds.

<p align="center">
  <img src="skills/technical-svg/references/examples/tools.svg" width="208" alt="Align, connect and stack icons drawn on a shared grid.">
</p>

## Use it

> Use $technical-svg to diagram the request path in this repository. Distinguish control flow from data transfer. Keep it legible at 640 and 360 pixels.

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

The first four examples come from [uwu-display](https://github.com/RexYuan/uwu-display). They are bundled here so the skill works without a second checkout.

## Check a drawing

The scripts use the Python 3 standard library. Previews also need a local Chrome or Chromium browser. Set `CHROME_BIN` to the executable if discovery fails.

```sh
skill=skills/technical-svg
python3 "$skill/scripts/validate-svg.py" "$skill"/references/examples/*.svg
python3 "$skill/scripts/preview-svg.py" "$skill/references/examples/display-states.svg" \
  --widths 432 360 --out "$(mktemp -d)"
```

Each PNG shows light on the left and dark on the right. The checker flags structural problems such as duplicate IDs and missing references. Inspect the renders for clipped text, arrow placement and contrast. Use trusted input. The checker does not sanitize untrusted files.
