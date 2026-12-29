# <img src="assets/technical-svg.svg" width="36" height="36" alt=""> Technical SVG

Turn a code path, state table or sketch into an editable SVG for a README, manual or interface. Technical SVG is a Codex skill that checks connections against your source, draws subject-specific details and previews the result in light and dark themes.

**[Browse the full SVG gallery →](GALLERY.md)** · [Install in Codex](#install-in-codex) · [Try a prompt](#use-it) · [MIT license](LICENSE)

<p align="center">
  <img src="skills/technical-svg/references/examples/architecture.svg" width="560" alt="The keypad and Terminal control one monitor. The central DDC path stays separate from the two HDMI video paths.">
</p>

In the [shared monitor](skills/technical-svg/references/examples/architecture.svg), solid arrows carry commands and dotted lines carry video. [Read the paths in text](skills/technical-svg/references/compact.md#shared-monitor).

<p align="center">
  <img src="skills/technical-svg/references/examples/display-states.svg" width="324" alt="F16 selects PC, F18 selects Mac and F17 toggles power on the selected display.">
  <img src="skills/technical-svg/references/examples/gear-shafts.svg" width="360" alt="A 12-tooth gear turns twice while the meshing 24-tooth gear turns once in the opposite direction.">
</p>

The [display controls](skills/technical-svg/references/examples/display-states.svg) map each key to a state change. The [gear pair](skills/technical-svg/references/examples/gear-shafts.svg) shows how two input turns produce one output turn.

## Install in Codex

Run these commands in your terminal with the Codex CLI. Add [Rex Yuan’s marketplace](https://github.com/RexYuan/skills) once, then install the plugin.

```sh
codex plugin marketplace add RexYuan/skills
codex plugin add technical-svg@rexyuan
```

Start a new Codex thread and try one of the prompts below. If you already use a standalone or linked copy, keep just one installation active. See [other installation options](#other-installation-options) for development and standalone use.

## Use it

> Use $technical-svg to draw a 12-tooth gear driving a 24-tooth gear. The input turns clockwise at 120 rpm. Show both speeds and directions in an editable SVG.

> Use $technical-svg to diagram the request path in this repository. Distinguish control flow from data transfer. Keep it legible at 640 and 360 pixels.

> Use $technical-svg to review this diagram at desktop and phone widths. Report findings before editing.

> Use $technical-svg to polish this state machine. Preserve the grid, numbered transitions and self-loops. Check both themes.

> Use $technical-svg to draw six toolbar icons that match our DESIGN.md. Show them at 16, 24 and 32 pixels.

## Save a favorite

> Save this as a reference.

Use this after choosing a drawing. Codex checks for duplicates, adds the SVG and a short design lesson to your Technical SVG checkout, then commits locally. The original stays in place. For sensitive material, say “save just the lesson” to keep the artwork out of the library.

Saving requires a writable Git checkout of this project. If you installed a plugin or a standalone copy, point Codex to your separate clone. Plugin updates can replace cached files.

## Other installation options

For a standalone copy, paste this into Codex.

> $skill-installer install https://github.com/RexYuan/technical-svg/tree/main/skills/technical-svg

If you plan to edit the skill or save new references, use a linked checkout instead. On macOS or Linux, run the following commands.

```sh
git clone https://github.com/RexYuan/technical-svg.git
cd technical-svg
skills_dir="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$skills_dir"
if [ ! -e "$skills_dir/technical-svg" ] && [ ! -L "$skills_dir/technical-svg" ]; then
  ln -s "$PWD/skills/technical-svg" "$skills_dir/technical-svg"
else
  echo "Existing installation at $skills_dir/technical-svg"
fi
```

If the skill name already exists, inspect that entry before linking. Start a new Codex thread and try `$technical-svg`. To remove a linked installation, unlink only the symlink you created.

## How it works

[SKILL.md](skills/technical-svg/SKILL.md) describes the workflow and when to use it. [DESIGN.md](skills/technical-svg/DESIGN.md) holds the default palette, type, spacing, shape and component rules in the [Google Labs format](https://github.com/google-labs-code/design.md). The target project’s design guidance takes precedence over these defaults.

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

## Package the plugin

Run `python3 scripts/package_plugin.py` from a clean checkout to build the versioned ZIP in `dist/`. The [plugin manifest](plugin.json) supplies the listing, icon and starter prompts. The package includes the skill, examples and checks. It runs without a hosted service or API key. See the [release checklist](docs/release.md) for installation and review steps.

## License

[MIT](LICENSE) © 2026 Rex Yuan. The display examples use product names and platform marks to identify the equipment shown.
