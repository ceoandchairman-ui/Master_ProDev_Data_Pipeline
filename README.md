# Document Processing Pipeline

A visual document processing pipeline built with Apache Airflow that extracts, chunks, and processes documents from various formats (PDF, DOCX, TXT).

## Features

- **Visual Pipeline Orchestration**: Apache Airflow DAG with separate tasks for each processing step
- **Multi-format Support**: PDF, DOCX, and TXT document processing
- **Intelligent Chunking**: Configurable text chunking with deduplication
- **Container-based Deployment**: Docker Compose for local development
- **Cloud-ready**: Prepared for AWS MWAA deployment

## Architecture

### Task Flow
1. **Setup Environment** → 2. **Scan Files** → 3. **Process Documents** → 4. **Generate Summary**

### Components
- `pipeline.py`: Original monolithic pipeline (local testing)
- `airflow/dags/pipeline_dag.py`: Visual Airflow DAG with 4 separate tasks
- `scripts/`: Modular processing components
- `docker-compose.yml`: Local Airflow environment

## Local Development

### Prerequisites
- Python 3.7+
- Docker & Docker Compose
- Git

### Quick Start
1. Clone repository
2. Run `docker-compose up -d`
3. Access Airflow UI at http://localhost:8080 (admin/admin)
4. Trigger the `local_retriever_pipeline` DAG

### Project Structure
```
project/
├── airflow/dags/           # Airflow DAG definitions
├── scripts/                # Processing modules
├── data/                   # Input and output data
├── logs/                   # Processing logs and manifests
├── config.yaml            # Pipeline configuration
└── docker-compose.yml     # Local deployment
```

## Cloud Deployment

Coming soon: AWS MWAA deployment guide

## Configuration

Edit `config.yaml` to customize:
- Input/output directories
- Chunk size (characters)
- Supported file extensions
- Processing parameters