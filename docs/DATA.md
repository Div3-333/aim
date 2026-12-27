# Data guide

catalog/tests/NNN.json is the source of truth. The original 59 pilot tests and the ten later hypotheses now use the same format. The old intermediate pilot and additions formats are retired. Regenerate dist/operations.json instead of editing it.

| Key | Meaning |
|---|---|
| i | Positive integer ID, padded to three digits in filenames |
| n, a | Name and area |
| b | Explanation or diagnostic. English prompts may be proposed experiments. |
| s | D direct witness, R reusable rule, P partial match, G candidate gap, U open |
| t | Comparison target, possibly empty |
| l | Baseline witnesses or comparators, never an exhaustive negative list |
| r | Reading keys, resolved in catalog/reading.json |
| features | Optional related database IDs. No one-to-one correspondence is assumed. |
| m, z | Hypothesis and competing explanation or test, required for ID 60 onwards |

The archive data/snapshot.zip contains 11 inputs. The outer archive compresses large text tables to keep the Git checkout small. Extract a copy for inspection. The nested phones.zip is read in memory. Hashes apply to each original file before outer compression. Source commentaries, bibliography keys and dataset definitions are preserved. See data/CREDITS.md.

The atlas projects 441,663 Grambank rows, 76,475 WALS rows and 105,484 PHOIBLE inventory records. Its sound index groups by GlyphID. The 3,141 labels differ from the published PHOIBLE website because they come from a development snapshot. Segment presence alone does not show grammatical function. Database codes are interpreted within each feature. An explicit question mark, missing row and coded absence stay distinct.

When updating a source, archive old provenance and use a dedicated branch. Record the upstream revision and attribution, compare code definitions, regenerate the manifest deliberately, and audit baseline IDs, browser totals, front-page claims, evidence packets and expected counts in tests. Never silently recompute expected hashes during a normal build. The browser embeds selected values and has no external runtime dependency.
