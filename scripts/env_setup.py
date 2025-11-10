import os, csv, datetime
from pathlib import Path
import yaml

def setup_environment(config_path:str):
    # loading the config file 
    with open(config_path,'r') as file:
        cfg=yaml.safe_load(file)

        SRC=Path(cfg['src_dir'])
        OUT=Path(cfg['out_dir'])
        LOGS=Path(cfg['logs_dir'])
        MANIFEST=Path(cfg['manifest'])
        LOGFILE=Path(cfg['logfile'])

        for d in [SRC, OUT, LOGS]:
            d.mkdir(parents=True,exist_ok=True)
        if not LOGFILE.exists():
            with open(LOGFILE,'w') as f:
                f.write(f"{datetime.datetime.now()}Z\tINFO\tLog initialized\n")
        if not MANIFEST.exists():
            with MANIFEST.open("w", newline="", encoding="utf-8") as f:
                writer=csv.writer(f)
                writer.writerow([
                "chunk_id","source_file","chunk_path",
                "chunk_hash","size_chars","created_at","status"
            ])
            
    return cfg


