# Input manifest

The builder reads UTF-8 JSON. All assets are local paths relative to the manifest directory. Keep editable and rendered files together with the manifest when moving inputs between computers.

| Key | Required | Purpose |
| --- | --- | --- |
| `table_id` | Yes | Stable ID for browser storage, such as `reaction-series-2026`. Reuse it when regenerating the same table. |
| `title` | Yes | Human-readable title. |
| `rows` | Yes | Array of reactions in display order. |
| `rows[].id` | Yes | Stable, unique ID for this reaction. Use a source ID and add a suffix if the source contains multiple distinct reactions. IDs permit ASCII letters, digits, underscores, dots, and hyphens, and start with a letter or digit. |
| `rows[].reaction` | Yes | Concise reaction label. |
| `rows[].experiment` | No | Folder, trial, or experiment name shown with the reaction. |
| `rows[].status` | No | For example, `Proposed` or `Source drawing clipped`. |
| `rows[].source` | No | Provenance label, such as an assessment name or local file and page. |
| `rows[].source_url` | No | HTTP(S) source link. |
| `rows[].note` | No | Source discrepancy, missing drawing or rendering status, or other relevant annotation. |
| `rows[].scheme` | No | Path to a native ChemDraw PNG or SVG export. Rows without it show a missing-render label. |
| `rows[].cdxml` | No | Path to an editable CDXML file. Included with the supplied row ID as filename when a ZIP is requested. |
| `rows[].yield`, `rows[].rf`, `rows[].eluent` | No | Text defaults from the source. Missing keys default to empty text. Browser or chat state takes precedence if the field has already been edited. |

Use a distinct `table_id` for each unrelated table and preserve `rows[].id` during revisions. The standalone output works offline and stores entries in the browser on a best-effort basis. Browser storage for local files varies by browser and opening location. The inline version uses chat widget state when the host supports it.
