# Releasing Technical SVG

The GitHub checkout is the source for the standalone skill and the skills-only plugin. The plugin needs no MCP server, account with the author or API key. Drawing and markup review can run without shell access. The Python checks and browser previews need a compatible execution environment.

## Build and verify

1. Update the version in [plugin.json](../plugin.json). Check the publisher, support link, icon, starter prompts and example count. Keep [the standalone license](../skills/technical-svg/LICENSE) identical to the [repository license](../LICENSE).
2. Review the [gallery](../GALLERY.md) for private details and confirm permission to distribute each example, including any third-party artwork. Use the [manual checks](../tests/workflows.md) when changing the reference workflow.
3. From the repository root, build and test with Python 3, the Codex CLI and Chrome or Chromium.

```sh
python3 scripts/package_plugin.py
CODEX_PLUGIN_TESTS=1 SVG_BROWSER_TESTS=1 python3 -m unittest discover -s tests -v
```

The build prints the ZIP path. The installation test creates a temporary marketplace and a separate Codex home, installs the package, validates the installed examples and renders the shared monitor. It leaves the active installation alone. The standard test suite also runs without Codex or Chrome when the two flags are omitted.

## Publish to Rex Yuan’s marketplace

Push the tested release to GitHub. In [RexYuan/skills](https://github.com/RexYuan/skills), set `source.sha` for `technical-svg` in [marketplace.json](https://github.com/RexYuan/skills/blob/main/.agents/plugins/marketplace.json) to the full release commit ID. Run the marketplace installation check before pushing the catalog change. After publishing, repeat the check against the public marketplace.

## Submit for OpenAI review

Follow the [OpenAI submission guide](https://developers.openai.com/plugins/deploy/submission) and [plugin guidelines](https://developers.openai.com/plugins/plugin-guidelines). Use the [Plugins dashboard](https://platform.openai.com/plugins) with the intended verified publisher. Upload the generated ZIP with `plugin.json` at its root. Resolve automated findings, review the listing and complete the required attestations before submitting. Publish the approved version when ready.

For subsequent versions, upload the complete ZIP to the existing listing. Pushing a Git commit does not update the directory.
