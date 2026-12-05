---
name: interactive-reaction-table
description: Create or revise a fillable chemistry reaction table from CDX or CDXML, reaction images, PDF or document schemes, LabArchives, or supplied verified structures. Use for one reaction per row with native ChemDraw scheme exports, editable isolated yield, Rf, and TLC eluent and ratio, and optional editable CDXML files.
---

# Interactive Reaction Table

Build one editable table from the reactions in scope. Put the reaction scheme first, with its name, experiment ID, status, and relevant source flags. Keep yield, Rf, and TLC eluent and ratio as free-text fields.

## Read the sources

1. Inventory the requested sources. Use the scoped signed-in browser session for LabArchives or another connected notebook. Check the associated observation pages when they are in scope and likely to record results.
2. Prefer CDX/CDXML or other supplied structure data. Read embedded schemes in PDFs, images, and form canvases where necessary. Give distinct reactions separate stable IDs, including multiple reactions in one document. Consolidate duplicate versions within the same experiment only when the transformation agrees, and retain their provenance.
3. Follow the drawing for reaction identity and annotate discrepancies with the title or prose. Mark proposed reactions and missing, clipped, or unreadable schemes. Distinguish measured results from planned conditions. Preserve recorded zeroes and leave unrecorded fields empty.

## Prepare the schemes

Follow [the drawing workflow](references/chemistry-workflow.md). Use native ChemDraw exports for the table and retain editable CDXML where possible. Keep screenshots as source evidence. If native output is unavailable, report that limitation and show a clearly labelled missing-render status for affected rows.

## Build and verify the table

1. Create a manifest using [the input format](references/manifest.md). Give the table and rows stable IDs that survive relabelling and reorderings. Use the existing IDs when revising a table.
2. Run `python scripts/build_table.py manifest.json reaction-table.html` from this skill directory, using the actual manifest and output paths. Add `--inline` for a chat HTML fragment and `--cdxml-zip reaction-schemes.zip` to bundle editable files. When asked to update an existing HTML table, use `--replace` at its original path so browser storage stays associated with it. Present a chat fragment through the available inline HTML surface and follow its delivery rules. If that surface is unavailable, give the standalone file.
3. Verify the row and asset counts, inspect the final drawings, and test edit, clear, and restore behaviour. Preserve saved edits over imported defaults, including intentionally blank values. Report unresolved source problems and native rendering limitations.
