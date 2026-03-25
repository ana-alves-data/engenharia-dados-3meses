import sqlite3

conn = sqlite3.connect("../data/database.db")

cursor = conn.cursor()

query = """
SELECT user_id, COUNT(*) as total_posts
FROM posts
GROUP BY user_id
ORDER BY total_posts DESC
LIMIT 5
"""

cursor.execute(query)

results = cursor.fetchall()

for row in results:
    print(row)

conn.close()
