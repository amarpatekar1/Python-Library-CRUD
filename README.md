 # Library CRUD App (Flask + SQLAlchemy)

  A simple Flask app to manage a personal book collection with full CRUD (Create, Read, Update, Delete).

  ## Features
  - Add new books with title, author, and rating
  - Edit a book’s rating
  - Delete books
  - Persistent storage using SQLite
  - Clean UI with Jinja templates

  ## Tech Stack
  - Python
  - Flask
  - SQLAlchemy
  - SQLite
  - Jinja2 (HTML templates)

  ## Screenshots
  ![Home Page](screenshots/home.png)
  ![Edit Page](screenshots/edit.png)

  ## Setup & Run
  ```bash
  python -m venv .venv
  source .venv/bin/activate
  pip install -r requirements.txt
  python main.py

  ## Usage

  - Open: http://127.0.0.1:5000
  - Add a book, edit rating, or delete a book

  ## What I Learned

  - Creating and connecting SQLite DB
  - Defining models and data types with SQLAlchemy
  - Building CRUD routes in Flask
  - Using Jinja templates for dynamic HTML

  ## Future Improvements

  - Add form validation
  - Add search/filter
  - Improve UI styling