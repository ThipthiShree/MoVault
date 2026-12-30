# MoVault

MoVault is a cloud-based movie discovery and review web application.

## Features
- Browse movies
- Search movies by title
- Filter movies by genre
- View movie details
- Submit and view movie reviews

## Technologies Used
- Frontend: HTML, CSS, JavaScript
- Backend: Python Flask
- Database: SQLite
- Cloud Platform: AWS
- CI/CD: GitHub Actions

## Run Locally

1. Install Python.
2. Install dependencies:

   pip install -r requirements.txt

3. Initialize the database:

   python init_db.py

4. Create the reviews table:

   python create_reviews.py

5. Start the application:

   python app.py

6. Open http://127.0.0.1:5000