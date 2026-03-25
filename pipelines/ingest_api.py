import requests
import json
from datetime import datetime

def fetch_data():
    url = "https://jsonplaceholder.typicode.com/posts"
    response = requests.get(url)
    
    if response.status_code == 200:
        return response.json()
    else:
        print("Erro ao buscar dados")
        return None

def save_data(data):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"data/raw_posts_{timestamp}.json"
    
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def run_pipeline():
    data = fetch_data()
    if data:
        save_data(data)
        print("Pipeline executado com sucesso!")

if __name__ == "__main__":
    run_pipeline()
