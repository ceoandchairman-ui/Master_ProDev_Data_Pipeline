import csv, hashlib, datetime, logging
from pathlib import Path

def init_logger(logfile_path: str):
    logfile = Path(logfile_path)
    logfile.parent.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        filename=logfile,
        level=logging.INFO,
        format="%(asctime)s\t%(levelname)s\t%(message)s",
        force=True
    )

def log_info(msg: str):
    logging.info(msg)
    print(msg)

def file_hash(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        chunk = f.read(8192)
        while chunk:
            h.update(chunk)
            chunk = f.read(8192)
    return h.hexdigest()

def write_manifest(manifest_path: str, row: dict):
    manifest = Path(manifest_path)
    manifest.parent.mkdir(parents=True, exist_ok=True)

    with manifest.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            row["chunk_id"],
            row["source_file"],
            row["chunk_path"],
            row["chunk_hash"],
            row["size_chars"],
            row["created_at"],
            row["status"]
        ])
