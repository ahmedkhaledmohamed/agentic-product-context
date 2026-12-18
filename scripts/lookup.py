"""Find one record with its neighbours, or search for a topic."""

import argparse
import json
from pathlib import Path

from context_index import ROOT, load, validate


def lookup(records, aliases, key=None, topic=None):
    if key is not None:
        item = records.get(key.strip().upper())
        if not item:
            raise ValueError(f"Unknown ID {key}")
        related = [
            r
            for r in records.values()
            if r["id"] in item["references"] or item["id"] in r["references"]
        ]
        return {"matches": [item], "related": related}

    words = topic.casefold().split()
    if not words:
        raise ValueError("Enter a nonempty topic")
    matches = []
    for item in records.values():
        text = " ".join([item["text"]] + aliases.get(item["id"], [])).casefold()
        if all(word in text for word in words):
            matches.append(item)
    if not matches:
        raise ValueError(f"No matches for {topic}")
    return {"matches": matches, "related": []}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("id", nargs="?")
    parser.add_argument("--topic")
    parser.add_argument("--format", choices=["text", "json"], default="text")
    parser.add_argument("--context", type=Path, default=ROOT / "example")
    args = parser.parse_args()
    if (args.id is None) == (args.topic is None):
        parser.error("Supply one ID or --topic")
    try:
        records, config = load(args.context)
        errors = validate(records)
        if errors:
            parser.error("\n".join(errors))
        result = lookup(records, config["aliases"], args.id, args.topic)
    except (ValueError, TypeError, OSError) as exc:
        parser.error(str(exc))
    if args.format == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return
    prefix = "example/" if args.context.resolve() == ROOT / "example" else ""
    for group, rows in result.items():
        if rows:
            print(group.upper())
        for item in rows:
            state = item.get("state", item["kind"])
            print(f"{item['id']} [{state}] {prefix}{item['file']}:{item['line']}")
            print(item["text"], end="\n\n")


if __name__ == "__main__":
    main()
