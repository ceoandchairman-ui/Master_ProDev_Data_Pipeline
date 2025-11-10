import yaml
from pathlib import Path

from scripts.env_setup import setup_environment
from scripts.logger import init_logger, log_info
from scripts.ingest import scan_and_dedupe
from scripts.extract import extract_text
from scripts.chunk import make_chunks
from scripts.persist import save_chunks

def main():
    # Load config
    with open("config.yaml", "r") as f:
        cfg = yaml.safe_load(f)

    # Setup environment and logging
    setup_environment("config.yaml")
    init_logger(cfg["logfile"])
    log_info("Pipeline initialized ✅")

    # 1. Scan for new files (dedupe check)
    new_files = scan_and_dedupe(cfg)
    if not new_files:
        log_info("No new files to process. Exiting.")
        return

    # 2. Process each new file
    for file_path, file_hash_val in new_files:
        log_info(f"Processing file: {file_path.name}")

        # Extract text
        text = extract_text(file_path)
        if text.startswith("ERROR"):
            log_info(f"Extraction failed for {file_path.name}")
            continue

        # Chunk text
        chunks = make_chunks(text, cfg["chunk_size_chars"])
        log_info(f"Created {len(chunks)} chunks from {file_path.name}")

        # Save chunks + log manifest
        save_chunks(chunks, file_path, cfg)

    log_info("Pipeline run complete ✅")

if __name__ == "__main__":
    main()
