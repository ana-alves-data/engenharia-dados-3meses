import sys
import os

# Adiciona caminhos das pastas
sys.path.append(os.path.abspath("pipelines"))
sys.path.append(os.path.abspath("src"))

from ingest_api import run_pipeline
from transform import transform_data
from load_to_db import load_data

def run_all():
    print("Iniciando pipeline...")

    run_pipeline()
    print("Ingestão concluída")

    transform_data()
    print("Transformação concluída")

    load_data()
    print("Carga no banco concluída")

    print("Pipeline finalizado com sucesso!")

if __name__ == "__main__":
    run_all()
