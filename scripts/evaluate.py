"""Prepare one Harbour evaluation packet in a fresh directory."""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "example"
PAGES = ("product", "concepts", "architecture", "investigations", "decisions", "roadmap")
INSTRUCTIONS = (
    "Answer this fictional product question in at most 120 words. "
    "Cite supporting records or sections if available. Distinguish agreed behaviour, "
    "uncertainty and the appropriate next action. State when evidence is missing. "
    "Use only the supplied packet. Do not modify files or use the network."
)


def materials(condition):
    if condition == "task":
        return {}
    # Omit the exercise list, review exchange, hints and other worked answers.
    intro = (CASES / "README.md").read_text(encoding="utf-8").split("## Try a change")[0]
    pages = {"README.md": intro}
    for name in PAGES:
        page = f"{name}/README.md"
        pages[page] = (CASES / page).read_text(encoding="utf-8")
    for name, body in pages.items():
        pages[name] = body.split("Use the [review procedure]")[0]
    if condition == "notes":
        # Keep identifiers and wording. Collapse tables into lines in one document.
        lines = []
        for body in pages.values():
            for line in body.splitlines():
                if re.fullmatch(r"[| -]+", line):
                    continue
                line = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", line)
                lines.append(line.strip("|").replace(" | ", " — ").strip())
            lines.append("")
        return {"notes.md": "\n".join(lines)}
    packet = {f"example/{name}": text for name, text in pages.items()}
    packet["example/index.json"] = (CASES / "index.json").read_text(encoding="utf-8")
    if condition == "cli":
        for name in ("context_index.py", "lookup.py"):
            packet[f"scripts/{name}"] = (ROOT / "scripts" / name).read_text(encoding="utf-8")
    return packet


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scenario", required=True)
    parser.add_argument("--condition", choices=["task", "notes", "structured", "cli"], required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    table = (CASES / "evaluations/README.md").read_text(encoding="utf-8")
    tasks = dict(re.findall(r"^\| (EVAL-\d+) \| (.+?) \|$", table, re.MULTILINE))
    if args.scenario not in tasks:
        parser.error("Choose one of " + ", ".join(tasks))
    packet = materials(args.condition)
    prompt = INSTRUCTIONS + "\n\n" + tasks[args.scenario] + "\n"
    if args.condition == "cli":
        prompt += "\nYou can run python3 -B scripts/lookup.py with an ID or --topic from this folder.\n"
    packet["TASK.md"] = prompt
    try:
        args.output.mkdir()
    except FileExistsError:
        parser.error("Use an output directory that does not exist")
    for name, text in packet.items():
        target = args.output / name
        target.parent.mkdir(exist_ok=True)
        target.write_text(text, encoding="utf-8")
    print(args.output / "TASK.md")


if __name__ == "__main__":
    main()
