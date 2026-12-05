# Interactive Reaction Table

A Codex skill for organising chemistry reaction records. Each reaction gets one row, with a ChemDraw scheme in the first column and editable fields for **isolated yield, Rf, and TLC eluent and ratio**. Generate a standalone HTML file or an interactive table for chat.

## Supported sources

| Source | How it is used |
| --- | --- |
| ChemDraw (CDX or CDXML) | Export schemes from editable structures and retain the CDXML files. |
| Images, PDFs, and lab documents | Redraw structural schemes and flag details that cannot be confirmed. |
| LabArchives and other electronic lab notebooks | Read schemes and results from the records you select and retain their sources. |
| SMILES, MOL, or SDF files you provide | Import known reactants and products into ChemDraw and arrange them as schemes. |

Proposed reactions and missing schemes are flagged. Stable reaction IDs preserve entries when you update or reorder the table, including fields you deliberately clear.

## Install in Codex

Clone this repository into your Codex skills directory as `interactive-reaction-table`.

```powershell
$skillRoot = if ($env:CODEX_HOME) { Join-Path $env:CODEX_HOME 'skills' } else { Join-Path $HOME '.codex/skills' }
New-Item -ItemType Directory -Path $skillRoot -Force | Out-Null
git clone https://github.com/doubob688-lgtm/interactive-reaction-table.git (Join-Path $skillRoot 'interactive-reaction-table')
```

```sh
skill_root="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$skill_root"
git clone https://github.com/doubob688-lgtm/interactive-reaction-table.git "$skill_root/interactive-reaction-table"
```

In a new Codex chat, try the following prompt.

> Use $interactive-reaction-table to organise the reaction images I provided. Put one reaction per row, with the ChemDraw scheme in the first column. Save a fillable HTML table and include editable CDXML files.

## Build a local table

The table builder requires **Python 3.9+**. Opening native files or exporting new ChemDraw artwork requires a local **ChemDraw** installation. The builder can embed existing ChemDraw PNG or SVG exports directly.

```sh
python scripts/build_table.py examples/sample.json reaction-table.html
```

- Open the HTML file in your browser to edit the three results fields. Entries are restored when you reopen the file if your browser supports local storage for that page.
- Add `--inline` to generate an HTML fragment for chat interfaces that support interactive HTML and a state API.
- When updating a table, keep its table ID and reaction IDs and use `--replace` to write to the same HTML path. This lets the page continue to read its saved entries.
- Include CDXML paths in the manifest and add `--cdxml-zip reaction-schemes.zip` to bundle the editable structure files.
- The sample uses fictional records and an illustrative SVG. Use it to try editing and restoring entries or bundling CDXML. Its second row shows how a missing scheme is flagged.

See the [manifest format](references/manifest.md) and [scheme drawing workflow](references/chemistry-workflow.md).
