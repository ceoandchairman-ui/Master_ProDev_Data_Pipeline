import os
import sys
import yaml
sys.path.insert(0, '/opt/airflow')
from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator
from datetime import datetime

# Import pipeline functions
from scripts.env_setup import setup_environment
from scripts.logger import init_logger, log_info
from scripts.ingest import scan_and_dedupe
from scripts.extract import extract_text
from scripts.chunk import make_chunks
from scripts.persist import save_chunks

# Load config once at module level
with open("/opt/airflow/config.yaml", "r") as f:
    cfg = yaml.safe_load(f)

# Task Functions for DAG
def setup_env_task():
    """Initialize environment and logging"""
    setup_environment("/opt/airflow/config.yaml")
    # Ensure log path is container-relative
    log_path = cfg["logfile"].replace("logs/", "/opt/airflow/logs/")
    init_logger(log_path)
    log_info("Environment setup complete ✅")

def scan_files_task():
    """Scan for new files and check duplicates"""
    new_files = scan_and_dedupe(cfg)
    log_info(f"Found {len(new_files)} new files to process")
    
    return len(new_files)

def process_files_task():
    """Extract, chunk, and persist all files"""
    new_files = scan_and_dedupe(cfg)
    if not new_files:
        log_info("No new files to process")
        return
    
    total_chunks = 0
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
        
        # Save chunks
        save_chunks(chunks, file_path, cfg)
        total_chunks += len(chunks)
    log_info("Pipeline DAG setup complete.")
    
    log_info(f"Pipeline complete! Total chunks: {total_chunks} ✅")

with DAG(
    dag_id="local_retriever_pipeline",
    start_date=datetime(2025, 1, 1),
    schedule_interval="@daily",
    catchup=False,
    tags=["DE", "local", "retriever", "document-processing"]
) as dag:

    # Task 1: Environment Setup
    setup_environment_task = PythonOperator(
        task_id="setup_environment",
        python_callable=setup_env_task
    )

    # Task 2: File Discovery  
    scan_new_files = PythonOperator(
        task_id="scan_new_files",
        python_callable=scan_files_task
    )

    # Task 3: Process Documents
    process_documents = PythonOperator(
        task_id="process_documents", 
        python_callable=process_files_task
    )

    # Task 4: Cleanup Summary
    pipeline_summary = BashOperator(
        task_id="pipeline_summary",
        bash_command="echo 'Pipeline completed!' && ls /opt/airflow/data/processed_chunks | wc -l"
    )

    # All done
    

    # Define task flow: setup → scan → process → summary
    setup_environment_task >> scan_new_files >> process_documents >> pipeline_summary
