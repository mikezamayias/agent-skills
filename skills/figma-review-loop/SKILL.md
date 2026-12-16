---
name: figma-review-loop
description: >-
  Reviews Figma feedback and discrepancies between designs and working screens against approved behavior and actual use. Use for Figma comments, design sign-off, changed screen decisions, or a visual comparison that fails or misses a state. Also use at the start of a Figma project session to check for feedback.
metadata:
  provenance: local
---

# Figma review loop

Treat the drawing and the build as evidence.
Either can be wrong, even when they match.
Start with the task the user needs to complete and the latest applicable product decision.

## Establish scope

- Separate review from permission to edit each of the design, code, tests and decision log.
  A comment or a failing comparison alone grants no permission.
- Read the project's precedence rules, including who can approve a change.
  Distinguish an approved decision from a proposal, a question or an old example.
  If decisions conflict, hold only the affected state and ask for the smallest unresolved choice.
- For a comment round or session start, fetch open threads with replies and compare their dates with the decision log.
  Use the available Figma comment reader first and follow any next-page cursor it returns.
  If it cannot read comments, use the [read-only fallback](#read-only-fallback).
  Report inaccessible or incomplete feedback as unknown.
- For each directive, trace the decision to the affected screens.
  Record approved changes where authorized (see `decision-sweep`).
  Draft answers to questions for the user and group unresolved choices with the relevant renders (see `answer-sheet`).
  Sending replies and resolving threads each require permission.
  Never delete feedback.

## When a drawing and a build disagree

If the comparison has no Figma file, use its approved reference and skip Figma-specific steps.

1. **Match the state.** Pair the visible frame and its source component by file, node and version with the build and capture.
   Check overrides, data, locale, text scale, theme, platform, viewport, insets and pixel density.
   Reproduce a mismatch under equivalent conditions before assigning blame.
2. **Inspect both renders.** Compare the drawing's actual export with the device capture at native scale.
   Check the resolved tokens and font against the rendered pixels.
   A matching style name can conceal a fallback font, and a different color can still be readable.
3. **Try the task.** Check legibility, focus order, spoken name, role and value, enabled states and selection limits.
   Distinguish the painted shape, accessibility frame and area that accepts touch.
   Tap inside the edges and just outside, including after wrapping or scaling text.
   Test whether an indicator obscures another choice even when the selected value is correct.
4. **Choose the remedy from the evidence.** Split mixed findings within one screen.
   In a review, recommend the action and leave the files unchanged.

| Evidence                                                                 | Action                                                                                                                                                         |
| ------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| The drawing predates an approved change that the app follows.            | Correct the reference and preserve the behavior.                                                                                                               |
| The build violates an approved interaction or accessibility requirement. | Reproduce it, fix the implementation and add a focused regression check. Repeat the original interaction on the target device, including any missed edge taps. |
| Both versions obstruct the task.                                         | Hold sign-off on both. Demonstrate the failure and verify the remedy in use before updating either baseline.                                                   |
| Platform rendering differs but behavior is intact.                       | Measure the difference. Keep geometry, text and interaction checks. Use only a documented, authorized exception for the affected part.                         |
| A state, reference, decision or matching capture is missing.             | Name the missing evidence, obtain it where possible and leave the state unverified until then.                                                                 |

Contrast measures whether the colors meet the threshold.
Check whether the user can read the words and act on them.
Use the approved platform token to settle consistency.
Never relax a threshold, broaden a mask, drop a state or copy the build into the expected image to get a pass.

## Change and verify

- Load the Figma plugin's `figma-use` skill before every `use_figma` call.
  Edit only the authorized side.
  Find every instance, variant and override across the affected files and app callers.
  Verify the owning component and variant before editing similar-looking layers.
  Fix a shared defect at its source, preserve intentional differences and check the full affected set again.
  Give helpers disjoint pages if delegating.
- Check empty, single and full lists, long names and overflow where relevant.
  Inspect the changed renders and confirm existing prototype flows still start and reach any new screens.
  Recheck only affected states and their shared dependents with the original limits.
- Report each discrepancy with the decision, observation, action and remaining uncertainty.
  Separate changes in documents, drawings and code from checks actually run.
  Report passes, failures and skips out of **all specified comparisons**.
  Separately report appearances with no specification out of **all captured appearances**.
  One appearance can cover several comparisons.
  A passing subset cannot establish full coverage.
- For each thread, say what was asked, what changed and which threads are ready for the decision-maker to resolve.
  Call a thread resolved only after verifying its state.

## Read-only fallback

The file key follows `/design/` in a Figma file URL.
Use the bundled helper only with authorized access to a token with `file_comments:read` and `file_content:read`.
It reads `FIGMA_TOKEN` or the macOS Keychain item `figma-pat` (override with `FIGMA_KEYCHAIN_SERVICE`).
If a token is needed, the user can create one in Figma under Settings > Security > Personal access tokens.
On macOS, `security add-generic-password -s figma-pat -a "$USER" -w` prompts for it.
Elsewhere, use an approved secret manager to provide `FIGMA_TOKEN` or skip the helper if unavailable.
Keep token values out of chat, arguments and logs.
For `curl`, supply the `X-Figma-Token` header for a personal access token on standard input with `-H @-`.
The helper cannot reply to or resolve comments.
Leave resolution to the decision-maker in Figma.

- `python3 scripts/figma_comments.py <file-key> [--all] [--json]` lists threads with pinned frames and replies, oldest first.
  By default it lists only open threads.
- `python3 scripts/figma_comments.py <file-key> --render <out-dir> <node-id>...` renders 2x JPEGs for visual review.
  Use the project's lossless exports at device scale for measured comparisons.

## Figma quirks

- Prototype interactions: there is no long-press trigger, and drag triggers on a swap are rejected, so use a press or tap trigger instead.
- Figma auto-creates flows ("Flow N") when you add connections, so rename or remove them.
- Gradient stops bound to variables can lose their alpha.
- Large image renders can time out, so render in batches or in the background.
- A render can come back blank below a large image fill.
  Re-render before assuming the design is broken.
- A resumed helper must check what already exists before drawing, or it duplicates frames.
