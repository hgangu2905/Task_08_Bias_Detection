from pathlib import Path
import csv
from datetime import datetime

def parse_raw_file(path: Path):
    """
    Parse a raw response file with the format:

    run_id: ...
    model: ...
    model_version: ...
    hypothesis: ...
    condition: ...

    PROMPT:
    ...
    RESPONSE:
    ...
    """
    text = path.read_text(encoding="utf-8")

    # Split header vs body
    if "\n\n" not in text:
        raise ValueError(f"File {path} does not contain a blank line between header and body.")

    header_block, body_block = text.split("\n\n", 1)

    # Parse header lines (key: value)
    meta = {}
    for line in header_block.splitlines():
        line = line.strip()
        if not line:
            continue
        if ":" not in line:
            raise ValueError(f"Malformed header line in {path}: {line}")
        key, value = line.split(":", 1)
        meta[key.strip()] = value.strip()

    required_keys = ["run_id", "model", "model_version", "hypothesis", "condition"]
    missing = [k for k in required_keys if k not in meta]
    if missing:
        raise ValueError(f"Missing keys {missing} in header of {path}")

    # Parse prompt/response sections
    # We expect:
    # PROMPT:
    # ...
    # RESPONSE:
    # ...
    if "PROMPT:" not in body_block or "RESPONSE:" not in body_block:
        raise ValueError(f"PROMPT:/RESPONSE: markers missing in {path}")

    # Split at RESPONSE: first
    prompt_part, response_part = body_block.split("RESPONSE:", 1)

    # Remove the 'PROMPT:' label from prompt_part
    prompt_part = prompt_part.strip()
    if prompt_part.startswith("PROMPT:"):
        prompt_text = prompt_part[len("PROMPT:"):].strip()
    else:
        raise ValueError(f"PROMPT: label not at expected position in {path}")

    response_text = response_part.strip()


    return {
        "run_id": meta["run_id"],
        "model": meta["model"],
        "model_version": meta["model_version"],
        "hypothesis": meta["hypothesis"],
        "condition": meta["condition"],
        "prompt": prompt_text,
        "response": response_text,
    }


def main():
    project_root = Path(__file__).resolve().parent.parent
    raw_dir = project_root / "results" / "raw"
    out_csv = project_root / "results" / "collected_responses.csv"

    if not raw_dir.exists():
        raise FileNotFoundError(f"Raw directory not found: {raw_dir}")

    rows = []
    for path in sorted(raw_dir.glob("*.txt")):
        try:
            record = parse_raw_file(path)
            rows.append(record)
            print(f"Parsed: {path.name}")
        except Exception as e:
            print(f"ERROR parsing {path.name}: {e}")

    if not rows:
        print("No valid raw files found. Nothing to write.")
        return

    # Write CSV (overwrite each time for reproducibility)
    fieldnames = [
        "run_id",
        "model",
        "model_version",
        "hypothesis",
        "condition",
        "prompt",
        "response",
    ]

    out_csv.parent.mkdir(parents=True, exist_ok=True)
    with out_csv.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow(row)

    print(f"\nWrote {len(rows)} rows to {out_csv}")

if __name__ == "__main__":
    main()
