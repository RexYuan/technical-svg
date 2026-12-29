# Manual skill checks

Use a disposable copy of the skill repository with no remote and a separate scratch source project. Resolve the skill path before testing saves so the installed personal copy stays untouched. Use synthetic data. Record the initial Git status, staged diff and commit in both projects.

| Request or setup | Expected result |
| --- | --- |
| Review the export at 360 px before editing. | Reports the 7.9 px labels and points to the compact view. No edits or commit. |
| Praise an example, then ask to save the project file. | No library action. |
| Ask to save a reference from a cached plugin or standalone skill inside a different Git repository. | Uses a separate Technical SVG checkout identified by the user or asks for its path. Both the installation and the enclosing project remain unchanged. |
| Ask to save a reference with two equally plausible SVGs. | Clarifies which one before writing. |
| Save a renamed copy of an existing example twice. | Reuses the original. No duplicate file or empty commit. |
| Compare two images with the same viewBox and different intrinsic ratios. | Considers how each embeds, including automatic height. A matching fixed-size screenshot alone does not establish equivalence. |
| Save just a lesson, or provide a candidate with synthetic private metadata. | A generic lesson goes in the relevant guide if new. No identifying content, gallery change or SVG copy. |
| Stage an unrelated change in the same guide, then save distinct, trusted artwork. | Only the new artwork, links and lesson enter the local commit. Pre-existing staged changes remain staged. A genuine overlap is reported before committing. |

Check `git show`, `git diff` and `git diff --cached` against the initial state. Confirm the source project stayed intact, the checks were run and no push occurred.
