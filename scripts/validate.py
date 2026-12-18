"""Check a product context without running any code from it."""

import argparse
import re
from pathlib import Path

from context_index import ROOT, load, read, validate


def links(root):
    errors = []
    pages = {p.resolve() for p in root.rglob("*.md") if not p.is_symlink()}
    queue = [root.resolve() / "README.md"]
    seen = set()
    while queue:
        page = queue.pop()
        if page in seen:
            continue
        seen.add(page)
        for target in re.findall(r"\]\(([^)]*)\)", read(page)):
            if target.startswith(("https://", "http://")):
                continue
            path, _, anchor = target.partition("#")
            dest = (page.parent / path).resolve() if path else page
            # The bundled example also links to the project's framework guides.
            if (
                root.resolve() == ROOT / "example"
                and dest.is_relative_to(ROOT / "framework")
                and dest.suffix == ".md"
                and dest.is_file()
                and not anchor
            ):
                continue
            if dest not in pages or not dest.is_relative_to(root.resolve()):
                errors.append(f"{page.name}: invalid local target {target}")
                continue
            if anchor:
                headings = re.findall(r"^#+ (.+)$", read(dest), re.MULTILINE)
                if anchor not in {
                    re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings
                }:
                    errors.append(f"{page.name}: unknown heading {target}")
            queue.append(dest)
    errors.extend(f"Unreachable page {page}" for page in sorted(pages - seen))
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--context", type=Path, default=ROOT / "example")
    parser.add_argument("--schemas", action="store_true", help="Also check JSON Schema contracts")
    args = parser.parse_args()
    try:
        records, config = load(args.context)
        errors = validate(records) + links(args.context)
        if args.schemas:
            import json

            try:
                from jsonschema import Draft202012Validator
            except ImportError:
                parser.error("--schemas needs jsonschema 4.18 or newer")
            for name, data in [("index", config), ("records", list(records.values()))]:
                schema = json.loads(read(ROOT / "schemas" / (name + ".schema.json")))
                Draft202012Validator.check_schema(schema)
                errors.extend(
                    f"{e.json_path}: {e.message}"
                    for e in Draft202012Validator(schema).iter_errors(data)
                )
    except (OSError, TypeError, ValueError) as exc:
        parser.error(str(exc))
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Checked {len(records)} records and local navigation.")


if __name__ == "__main__":
    main()
