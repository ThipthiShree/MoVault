import sqlite3

from flask import Flask, render_template, request, redirect

app = Flask(__name__)


def get_db_connection():
    connection = sqlite3.connect("database/movault.db")

    connection.row_factory = sqlite3.Row

    return connection


@app.route("/")
def home():

    search_query = request.args.get("search", "")

    selected_genre = request.args.get("genre", "")

    connection = get_db_connection()

    genres = connection.execute(
        "SELECT DISTINCT genre FROM movies ORDER BY genre"
    ).fetchall()

    query = "SELECT * FROM movies WHERE 1=1"

    params = []

    if search_query:

        query += " AND title LIKE ?"

        params.append("%" + search_query + "%")

    if selected_genre:

        query += " AND genre = ?"

        params.append(selected_genre)

    movies = connection.execute(
        query, params
    ).fetchall()

    connection.close()

    return render_template(
        "index.html",
        movies=movies,
        genres=[g["genre"] for g in genres],
        search_query=search_query,
        selected_genre=selected_genre
    )
@app.route("/movie/<int:movie_id>", methods=["GET", "POST"])
def movie_details(movie_id):

    connection = get_db_connection()

    movie = connection.execute(
        "SELECT * FROM movies WHERE id = ?",
        (movie_id,)
    ).fetchone()

    if movie is None:
        connection.close()
        return "Movie not found", 404

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        review = request.form.get("review", "").strip()
        rating = request.form.get("rating", type=int)

        if username and review and rating in [1, 2, 3, 4, 5]:

            connection.execute("""
                INSERT INTO reviews
                (movie_id, username, review, rating)
                VALUES (?, ?, ?, ?)
            """, (movie_id, username, review, rating))

            connection.commit()

        connection.close()

        return redirect(f"/movie/{movie_id}")

    reviews = connection.execute(
        "SELECT * FROM reviews WHERE movie_id = ? ORDER BY id DESC",
        (movie_id,)
    ).fetchall()

    connection.close()

    return render_template(
        "movie_details.html",
        movie=movie,
        reviews=reviews
    )
if __name__ == "__main__":
    app.run(debug=True)