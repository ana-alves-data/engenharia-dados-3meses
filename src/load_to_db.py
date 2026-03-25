import pandas as pd
import sqlite3

def load_data():
    df = pd.read_csv("data/processed_posts.csv")
    
    conn = sqlite3.connect("data/database.db")
    
    df.to_sql("posts", conn, if_exists="replace", index=False)
    
    print("Dados carregados no banco com sucesso!")

    conn.close()

if __name__ == "__main__":
    load_data()
