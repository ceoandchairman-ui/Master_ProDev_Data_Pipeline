from pathlib import Path
from scripts.logger import file_hash, log_info
import csv

def scan_and_dedupe(cfg):
    raw_dir = Path(cfg["src_dir"])
    manifest = Path(cfg["manifest"])
    allowed = set(cfg["allowed_extensions"])

    # Load existing hashes from manifest
    seen_hashes = set()
    if manifest.exists():
        with manifest.open("r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                seen_hashes.add(row["hash"])  # using hash column from manifest

    to_process = []

    for file in raw_dir.iterdir():
        if file.suffix.lower() not in allowed:
            log_info(f"Skipping (unsupported type): {file.name}")
            continue

        h = file_hash(file)
        if h in seen_hashes:
            log_info(f"Skipping (duplicate): {file.name}")
        else:
            log_info(f"New file detected: {file.name}")
            to_process.append((file, h))

    log_info(f"Total new files queued: {len(to_process)}")
    return to_process
