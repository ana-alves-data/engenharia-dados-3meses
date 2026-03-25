import json
import pandas as pd
import os

def get_latest_file():
    files = os.listdir("data")
    files = [f for f in files if f.startswith("raw_posts")]
    latest = sorted(files)[-1]
    return f"data/{latest}"

def transform_data():
    file_path = get_latest_file()
    
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    df = pd.DataFrame(data)
    
    df["title_length"] = df["title"].apply(len)
    df["body_length"] = df["body"].apply(len)
    
    df = df.rename(columns={
        "userId": "user_id",
        "id": "post_id"
    })
    
    output_path = "data/processed_posts.csv"
    df.to_csv(output_path, index=False)
    
    print("Transformação concluída!")

if __name__ == "__main__":
    transform_data()
