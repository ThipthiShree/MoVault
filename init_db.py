import sqlite3

connection = sqlite3.connect("database/movault.db")

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS movies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    genre TEXT NOT NULL,
    year INTEGER,
    rating REAL,
    description TEXT,
    poster_url TEXT
)
""")

movies = [
    ("Interstellar", "Sci-Fi", 2014, 8.7,
     "A journey beyond the stars to save humanity.", ""),

    ("Inception", "Sci-Fi", 2010, 8.8,
     "A thief enters people's dreams to steal secrets.", ""),

    ("The Dark Knight", "Action", 2008, 9.0,
     "Batman faces a dangerous criminal in Gotham.", ""),

    ("Titanic", "Romance", 1997, 7.9,
     "A love story aboard a legendary ship.", ""),

    ("The Conjuring", "Horror", 2013, 7.5,
     "A family experiences terrifying supernatural events.", ""),

    ("3 Idiots", "Comedy", 2009, 8.4,
     "Three friends discover the true meaning of success.", ""),

    ("Joker", "Drama", 2019, 8.3,
     "A troubled man transforms into a notorious figure.", ""),

    ("Avengers: Endgame", "Action", 2019, 8.4,
     "Heroes unite for their final battle.", ""),

    ("Parasite", "Thriller", 2019, 8.5,
     "Two families become connected in unexpected ways.", ""),

    ("The Notebook", "Romance", 2004, 7.8,
     "A couple's love story spans several years.", ""),

    ("Coco", "Animation", 2017, 8.4,
     "A young boy discovers the importance of family.", ""),

    ("Get Out", "Horror", 2017, 7.8,
     "A visit to meet a girlfriend's family turns unsettling.", "")
]

cursor.execute("DELETE FROM movies")

cursor.executemany("""
INSERT INTO movies
(title, genre, year, rating, description, poster_url)
VALUES (?, ?, ?, ?, ?, ?)
""", movies)

connection.commit()
connection.close()

print("12 movies added successfully!")