"""Read the documented Markdown conventions. Never import code from a data directory."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ID = re.compile(r"\b[A-Z]+-[1-9]\d*\b")
KINDS = {
    "JOB": "job",
    "OUT": "outcome",
    "REQ": "requirement",
    "SCN": "scenario",
    "DEC": "decision",
    "CON": "contract",
    "INV": "investigation",
    "OBS": "evidence",
    "HYP": "hypothesis",
    "INIT": "initiative",
    "EPIC": "epic",
    "DONE": "completion",
    "EVAL": "evaluation",
}
STATES = {
    "REQ": ("accepted", "proposed", "rejected", "superseded"),
    "DEC": ("accepted", "rejected", "superseded", "proposed"),
    "INV": ("decision needed", "open", "inconclusive", "proposed", "resolved"),
    "EPIC": ("candidate", "planned", "in progress", "completed", "unplanned"),
}


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key {key}")
        result[key] = value
    return result


def read(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"Expected a regular file at {path}")
    text = path.read_text(encoding="utf-8")
    if re.search(
        r"-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----|gh[pousr]_[\w]{30,}|"
        r"(?:/(?:Users|home)/|[A-Za-z]:\\Users\\)\w+",
        text,
    ):
        raise ValueError(f"Possible credential or local path in {path.name}")
    return text


def definitions(lines):
    """Yield ID, line number, source excerpt, state label and optional parent."""
    # A completed single-record template uses a level-one heading.
    title = re.match(r"# ([A-Z]+-\d+)\b", lines[0]) if lines else None
    if title:
        fields = [
            s
            for s in lines
            if s.startswith(("- Authority — ", "- State — ", "- Delivery state — "))
        ]
        if len(fields) > 1:
            raise ValueError(f"{title[1]} has conflicting state fields")
        label = fields[0].split(" — ", 1)[1] if fields else ""
        yield title[1], 1, "\n".join(lines), label, None
    parent = None
    for pos, line in enumerate(lines):
        if line.startswith("#"):
            parent = title[1] if title and title[1].startswith("REQ-") else None
        heading = re.match(r"## ((?:REQ|INV)-\d+)\b", line)
        if heading:
            key = heading[1]
            body = []
            for part in lines[pos + 1 :]:
                if part.startswith(("#", "|")):
                    break
                if part.strip():
                    body.append(part)
            if not body:
                raise ValueError(f"{key} has no body")
            if key.startswith("REQ-"):
                parent = key
                fields = body[-1].split(" · ")
                if len(fields) != 5 or len(body) < 2:
                    raise ValueError(f"{key} needs behaviour and five metadata fields")
                label = fields[2]
            else:
                label = body[0].lstrip("*")
            yield key, pos + 1, "\n".join([line] + body), label, None
        elif line.startswith("|"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if len(cells) < 2:
                continue
            # The customer table puts the job after the customer situation.
            match = ID.match(cells[0]) or re.match(r"JOB-\d+\b", cells[1])
            if not match:
                continue
            key = match[0]
            if any(not cell for cell in cells):
                raise ValueError(f"{key} has an empty cell")
            label = cells[2] if key.startswith("EPIC-") and len(cells) == 5 else cells[1]
            if key.startswith("SCN-") and len(cells) != (4 if parent else 3):
                raise ValueError(f"{key} has an incomplete scenario")
            yield key, pos + 1, line, label, parent if key.startswith("SCN-") else None
        elif line.startswith("**"):
            match = ID.match(line, 2)
            if match:
                yield match[0], pos + 1, line, line.partition(" · ")[2], None
        for match in re.finditer(r"\bhypothesis (HYP-\d+)\b", line):
            yield match[1], pos + 1, line, "", None


def load(directory):
    if directory.is_symlink() or not directory.is_dir():
        raise ValueError("Expected a regular context directory")
    config = json.loads(read(directory / "index.json"), object_pairs_hook=unique)
    if not isinstance(config, dict) or set(config) != {"aliases", "links"}:
        raise ValueError("index.json needs aliases and links")
    records = {}
    mentions = set()
    for path in sorted(directory.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"Unsupported link {path}")
        if path.is_dir() or path == directory / "index.json":
            continue
        if path.suffix != ".md":
            raise ValueError(f"Unexpected context file {path}")
        source = read(path)
        mentions.update(ID.findall(source))
        for key, line, excerpt, label, parent in definitions(source.splitlines()):
            prefix = key.split("-")[0]
            if key in records or prefix not in KINDS or not ID.fullmatch(key):
                raise ValueError(f"{path}:{line} duplicate or invalid ID {key}")
            refs = set(ID.findall(excerpt)) - {key}
            if parent:
                refs.add(parent)
            item = {
                "id": key,
                "kind": KINDS[prefix],
                "file": path.relative_to(directory).as_posix(),
                "line": line,
                "text": excerpt,
                "references": sorted(refs),
            }
            if prefix in STATES:
                state = next(
                    (s for s in STATES[prefix] if re.match(s + r"\b", label.lower())), None
                )
                if not state:
                    raise ValueError(f"{key} has an unknown state")
                item["state"] = state
            records[key] = item
    if not records:
        raise ValueError("No records found")
    for field, entries in config.items():
        if not isinstance(entries, dict):
            raise TypeError(f"Expected a mapping for {field}")
        for key, values in entries.items():
            if (
                key not in records
                or not isinstance(values, list)
                or not values
                or not all(isinstance(v, str) and v.strip() for v in values)
                or len(set(values)) != len(values)
            ):
                raise ValueError(f"Invalid {field} for {key}")
            if field == "links":
                if key in values:
                    raise ValueError(f"Self link on {key}")
                mentions.update(values)
                item = records[key]
                item["references"] = sorted(set(item["references"]).union(values))
    missing = mentions - records.keys()
    if missing:
        raise ValueError("Unknown references: " + ", ".join(sorted(missing)))
    return records, config


def validate(records):
    errors = []
    for key, item in records.items():
        refs = [records[r] for r in item["references"]]
        if item["kind"] == "requirement" and item["state"] in ("accepted", "rejected"):
            decisions = [r for r in refs if r["kind"] == "decision" and r["state"] == item["state"]]
            if not decisions:
                errors.append(f"{key} needs a matching decision")
            if not any(r["kind"] == "job" for r in refs):
                errors.append(f"{key} needs a job")
        if item["kind"] == "scenario" and not any(r["kind"] == "requirement" for r in refs):
            errors.append(f"{key} needs a requirement")
        if item["kind"] == "epic" and item["state"] == "planned":
            for kind in ("initiative", "completion"):
                if not any(r["kind"] == kind for r in refs):
                    errors.append(f"{key} needs a {kind} reference")
        if item["kind"] == "decision" and item["state"] == "superseded":
            seen = set()
            current = item
            while current.get("state") == "superseded":
                match = re.search(r"Superseded by (DEC-\d+)\b", current["text"], re.IGNORECASE)
                if not match or current["id"] in seen:
                    errors.append(f"{key} has a missing or cyclic replacement")
                    break
                seen.add(current["id"])
                target = match[1].upper()
                if target not in records:
                    errors.append(f"{key} has unknown replacement {target}")
                    break
                current = records[target]
    return errors
