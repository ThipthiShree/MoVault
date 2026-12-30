import sqlite3

connection = sqlite3.connect("database/movault.db")

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS reviews (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    movie_id INTEGER,
    username TEXT NOT NULL,
    review TEXT NOT NULL,
    rating INTEGER NOT NULL,
    FOREIGN KEY (movie_id) REFERENCES movies(id)
)
""")

connection.commit()
connection.close()

print("Reviews table created successfully!")