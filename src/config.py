from pathlib import Path

# Informações do projeto
PROJECT_NAME = "AI Data Analyst"
VERSION = "0.1.0"
AUTHOR = "fridrock21"

# Diretório principal do projeto
BASE_DIR = Path(__file__).resolve().parent.parent

# Diretórios de dados
DATA_DIR = BASE_DIR / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"
SAMPLES_DIR = DATA_DIR / "samples"

# Banco de dados
DATABASE_DIR = BASE_DIR / "database"
DATABASE_PATH = DATABASE_DIR / "analytics.db"