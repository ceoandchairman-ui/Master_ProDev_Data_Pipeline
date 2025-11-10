from pathlib import Path
from datetime import datetime
from scripts.logger import write_manifest, file_hash

def save_chunks(chunks, src_file: Path, cfg):
    out_dir = Path(cfg["out_dir"])
    out_dir.mkdir(exist_ok=True, parents=True)

    for ch in chunks:
        # Define chunk file path
        chunk_filename = f"{src_file.stem}_{ch['chunk_id']}.txt"
        chunk_path = out_dir / chunk_filename

        # Write chunk content to file
        chunk_path.write_text(ch["content"], encoding="utf-8")

        # Compute hash of chunk file
        ch_hash = file_hash(chunk_path)

        # Write manifest entry
        write_manifest(cfg["manifest"], {
            "chunk_id": ch["chunk_id"],
            "source_file": src_file.name,
            "chunk_path": str(chunk_path),
            "chunk_hash": ch_hash,
            "size_chars": ch["size"],
            "created_at": datetime.now(),
            "status": "PROCESSED"
        })
