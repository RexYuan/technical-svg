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

## Publish each release to GitHub and Rex Yuan’s marketplace

Use this sequence for every version. Ordinary pushes to main leave the marketplace pin unchanged. Start from a clean, tested release commit on main with [RexYuan/skills](https://github.com/RexYuan/skills) checked out alongside this repository.

1. Build the ZIP and run the full tests above against the release commit. Publish that exact commit and attach its package. Review the generated notes or supply your own.

```sh
version=$(python3 -c 'import json; print(json.load(open("plugin.json"))["version"])')
tag="v$version"
sha=$(git rev-parse HEAD)
git tag -a "$tag" "$sha" -m "Technical SVG $tag"
git push --atomic origin main "refs/tags/$tag"
gh release create "$tag" "dist/technical-svg-$version.zip" --verify-tag --title "Technical SVG $tag" --generate-notes
echo "$sha"
```

2. In the marketplace [catalog](https://github.com/RexYuan/skills/blob/main/.agents/plugins/marketplace.json), set the Technical SVG entry’s `source.sha` to the printed commit ID. Keep other entries unchanged. Continue in the same shell, stopping on any failure.

```sh
cd ../skills
python3 scripts/check_install.py
git diff -- .agents/plugins/marketplace.json
git add .agents/plugins/marketplace.json
git commit -m "Publish technical-svg $tag"
git push origin main
python3 scripts/check_install.py --published
```

3. Confirm both install checks report the expected version and full commit ID. If the public check fails, investigate the catalog and restore the previous working pin if needed. Leave published tags in place.

## Submit for OpenAI review

Follow the [OpenAI submission guide](https://developers.openai.com/plugins/deploy/submission) and [plugin guidelines](https://developers.openai.com/plugins/plugin-guidelines). Use the [Plugins dashboard](https://platform.openai.com/plugins) with the intended verified publisher. Upload the generated ZIP with `plugin.json` at its root. Resolve automated findings, review the listing and complete the required attestations before submitting. Publish the approved version when ready.

For subsequent versions, upload the complete ZIP to the existing listing. Pushing a Git commit does not update the directory.
