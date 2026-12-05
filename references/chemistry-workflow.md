# Drawing and checking reactions

## Choose the richest source

| Source | Approach |
| --- | --- |
| CDX or CDXML | Open in ChemDraw. Isolate the relevant reaction into a new document if the source contains multiple reactions. Save a working copy as CDXML. |
| PDF, Word, or image | Look for an embedded editable chemistry object or a companion file first. Otherwise transcribe the visible atom and bond graph into a new ChemDraw document. Review each reactant, product, and condition from the source. |
| LabArchives or another electronic notebook | Open the actual assessment, then inspect its canvas, attachments, and rich-text entries. Use the notebook's supported export controls when available. Treat observations separately from risk-assessment planning. |
| Supplied SMILES, MOL, or SDF | Import the supplied structures in ChemDraw and place them around the reaction arrow. Retain atom identity, stereochemistry, bond order, explicit charges, and isotopes. |

Use the installed ChemDraw application and a permitted local automation or computer-use surface when available. Work on copies. Save a separate `.cdxml` for each scheme and export a tightly framed `.png` or `.svg` in ChemDraw. The HTML builder embeds the supplied export and can bundle the CDXML files.

## Check before export

- Compare each side of the exported scheme with the source. Check substituent position, connectivity, bond orders, aromatic rings, stereobond direction, charges, isotopes, and arrow direction. Verify that labels and arrow annotations fit within the exported image.
- Preserve ambiguous structure details as unknown. A name, title, or proposed route can help describe a missing drawing, with the inference labelled. Keep disagreements between an assessment drawing and the prose visible in the table.
- A crop or screenshot can help read a source. For the final table, export the rebuilt artwork from ChemDraw. When rendering is blocked, flag affected rows and retain verified editable work. Report native rendering and visual verification separately from connectivity verification.
- Keep notebook images and unpublished chemistry local unless the user authorizes the destination and data for a remote recognition service.
