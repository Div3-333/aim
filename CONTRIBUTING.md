# Contributing

Work on a branch for one question at a time. Suggested names are review/001-opus, review/001-helium and edit/001-adjudication. Independent reviewers should receive the generated packet rather than a checkout containing other submissions.

## Reviews
Use the [template](rounds/001/review-template.json) and [assignment](rounds/001/START.md). Preserve reviewer files verbatim once accepted. Ask for a replacement if a file fails validation. Commit corrections separately to preserve history. Keep private conversation logs and credentials out of the project. The two IDs refer to reviewers, without implying model versions or endorsement. Record an exact model/version in additional_sources if provided.

The comparison command is `python project.py check`. It prints pending until both files exist for an ID. Divergent decisions print disagree. This is a valid research result and does not block CI. Identical recommendations can still rely on conflicting evidence or the same source. Nothing is promoted automatically.

## Editorial decisions
Once both files exist for a test, create decisions/001-060.json or decisions/001-061.json. Example structure only

```json
{
  "test_id": 60,
  "editor": "editor identifier",
  "decision": "open",
  "rationale": "Explain which evidence was independently verified, what remains unresolved and what could reverse this decision."
}
```

Use open, keep, merge, split or reject. For merges name the surviving test. For splits identify the new tests. Keep IDs stable. Retain old records and document their successors. Make any catalogue change in a separate editorial commit. Status in the browser describes overlap with the learner’s language set, not acceptance of a proposal. Decisions are tracked separately.

## New work
Open a proposed change describing the smallest contrast, scope, source and rival analysis. Coordinate the next available integer ID with the editor. The file 070.json is the first available at release. Add a named reading in catalog/reading.json or a relevant database feature. A new question needs its own prediction and possible refutation. Update the template only for layout or browser changes.

For a new review cycle create a fresh rounds/NNN folder, update project.py and tools/packets.py to accept the new round, participants, targets and source rows, and extend tests. The current packet builder targets round 001 only.

## Checks
Run the commands in [docs/GRAMMAR-ATLAS.md](docs/GRAMMAR-ATLAS.md) from a fresh checkout. Include any changed counts and uncertainties in the pull request. Review all links manually before relying on them. Automated checks verify internal keys and file structure, not linguistic accuracy. Optional browser smoke test requires Playwright with Chromium installed. Run python tools/browser.py after building. The CHROMIUM_PATH environment variable can specify an existing browser.
