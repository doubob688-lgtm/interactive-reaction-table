"""Build an offline reaction table from a JSON manifest and native exports."""

import argparse
import base64
import html
import json
import re
import sys
from tempfile import NamedTemporaryFile
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree
from zipfile import ZIP_DEFLATED, ZipFile


TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "table.html"
IDENTIFIER = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,79}")
FIELDS = (("yield", "Isolated yield (%)"), ("rf", "Rf"), ("eluent", "TLC eluent and ratio"))


def identifier(value, label):
    if not isinstance(value, str) or not IDENTIFIER.fullmatch(value):
        raise ValueError(f"Invalid {label}: {value!r}")
    return value


def string(mapping, key, *, required=False):
    value = mapping.get(key, "")
    if not isinstance(value, str) or (required and not value.strip()):
        raise ValueError(f"{key} must be {'non-empty ' if required else ''}text")
    return value


def asset(directory, name, suffixes):
    path = (directory / name).resolve(strict=True)
    if Path(name).is_absolute() or not path.is_relative_to(directory) or path.suffix.lower() not in suffixes:
        raise ValueError(f"Expected a local {', '.join(suffixes)} asset inside the manifest directory: {name}")
    return path


def embed_scheme(directory, name, reaction):
    path = asset(directory, name, (".png", ".svg"))
    data = path.read_bytes()
    if path.suffix.lower() == ".png":
        if not data.startswith(b"\x89PNG\r\n\x1a\n"):
            raise ValueError(f"Invalid PNG: {name}")
        mime = "image/png"
    else:
        if b"<!ENTITY" in data.upper():
            raise ValueError(f"SVG entity declarations are unsupported: {name}")
        root = ElementTree.fromstring(data)
        if root.tag.rsplit("}", 1)[-1] != "svg":
            raise ValueError(f"Invalid SVG: {name}")
        mime = "image/svg+xml"
    encoded = base64.b64encode(data).decode("ascii")
    return f'<img src="data:{mime};base64,{encoded}" alt="{html.escape(reaction)}">'


def source_markup(row):
    source = html.escape(string(row, "source"))
    url = string(row, "source_url")
    if not url:
        return source
    parts = urlsplit(url)
    if parts.scheme not in {"http", "https"} or not parts.hostname or parts.username is not None:
        raise ValueError(f"Invalid source_url for {row['id']}")
    return f'<a href="{html.escape(url)}" rel="noreferrer">{source or "Source assessment"}</a>'


def row_markup(row, directory):
    reaction = string(row, "reaction", required=True)
    label = " · ".join(filter(None, (string(row, "experiment"), reaction)))
    metadata = [f"<strong>{html.escape(label)}</strong>"]
    status = string(row, "status")
    if status:
        metadata.append(f'<div class="text-small">{html.escape(status)}</div>')
    scheme = string(row, "scheme")
    metadata.append(embed_scheme(directory, scheme, reaction) if scheme else "<div>Scheme unavailable</div>")
    for detail in (html.escape(string(row, "note")), source_markup(row)):
        if detail:
            metadata.append(f'<div class="text-small">{detail}</div>')
    parts = ['<tr><th scope="row">', *metadata, "</th>"]
    for key, field in FIELDS:
        parts.append(
            f'<td><input type="text" class="form-control" maxlength="200" '
            f'data-field="{row["id"]}:{key}" aria-label="{html.escape(f"{field} for {label}")}" '
            f'value="{html.escape(string(row, key))}"></td>'
        )
    return "\n".join(parts + ["</tr>"])


def build(manifest, *, inline=False):
    table = json.loads(manifest.read_text(encoding="utf-8-sig"))
    if not isinstance(table, dict) or not isinstance(table.get("rows"), list) or not table["rows"]:
        raise ValueError("The manifest must contain a non-empty rows array")
    name = identifier(table.get("table_id"), "table_id")
    title = html.escape(string(table, "title", required=True))
    ids, rows, cdxml = set(), [], {}
    for row in table["rows"]:
        if not isinstance(row, dict):
            raise ValueError("Every row must be an object")
        key = identifier(row.get("id"), "row id")
        if key.lower() in ids:
            raise ValueError(f"Duplicate row ID: {key}")
        ids.add(key.lower())
        rows.append(row_markup(row, manifest.parent))
        editable = string(row, "cdxml")
        if editable:
            path = asset(manifest.parent, editable, (".cdxml",))
            data = path.read_bytes()
            if b"<!ENTITY" in data.upper() or ElementTree.fromstring(data).tag.rsplit("}", 1)[-1] != "CDXML":
                raise ValueError(f"Invalid CDXML: {editable}")
            cdxml[key] = data
    template = TEMPLATE.read_text(encoding="utf-8")
    replacements = {"ID": name, "TITLE": title, "ROWS": "\n".join(rows), "MODE": "inline" if inline else "standalone"}
    fragment = re.sub(r"@@(ID|TITLE|ROWS|MODE)@@", lambda match: replacements[match[1]], template)
    if inline:
        if len(fragment.encode("utf-8")) > 1_000_000:
            raise ValueError("Inline output is over 1 MB. Use smaller native exports or standalone HTML.")
        return fragment, cdxml
    return (
        f'<!doctype html>\n<html lang="en"><head><meta charset="utf-8">\n'
        f'<meta name="viewport" content="width=device-width, initial-scale=1"><title>{title}</title>\n'
        f'</head><body>\n{fragment}\n</body></html>\n',
        cdxml,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--inline", action="store_true")
    parser.add_argument("--cdxml-zip", type=Path)
    parser.add_argument("--replace", action="store_true", help="Replace an existing HTML output after a successful build")
    args = parser.parse_args()
    try:
        if args.output.suffix.lower() != ".html":
            raise ValueError("Output must have a .html extension")
        if args.cdxml_zip and args.cdxml_zip.suffix.lower() != ".zip":
            raise ValueError("Editable bundle must have a .zip extension")
        for path in filter(None, (args.output, args.cdxml_zip)):
            if path.exists() and not (path == args.output and args.replace):
                raise FileExistsError(f"Output already exists: {path}")
            if not path.parent.is_dir():
                raise ValueError(f"Output parent directory does not exist: {path.parent}")
        document, cdxml = build(args.manifest.resolve(), inline=args.inline)
        if args.cdxml_zip and not cdxml:
            raise ValueError("No CDXML files were supplied for the requested bundle")
        if args.cdxml_zip:
            with ZipFile(args.cdxml_zip, mode="x", compression=ZIP_DEFLATED) as archive:
                for row_id, content in cdxml.items():
                    archive.writestr(f"{row_id}.cdxml", content)
        if args.replace:
            with NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n",
                                    dir=args.output.parent, delete=False) as stream:
                staged = Path(stream.name)
                stream.write(document)
            try:
                staged.replace(args.output)
            finally:
                staged.unlink(missing_ok=True)
        else:
            with args.output.open("x", encoding="utf-8", newline="\n") as stream:
                stream.write(document)
    except (OSError, ValueError, ElementTree.ParseError) as exc:
        parser.exit(1, f"Error: {exc}\n")
    print(args.output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
