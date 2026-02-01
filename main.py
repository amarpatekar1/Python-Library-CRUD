from flask import Flask, render_template, request, redirect, url_for
import os
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, Integer, Float


app = Flask(__name__)
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'books-collection.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

class Base(DeclarativeBase):
    pass

db = SQLAlchemy(app, model_class=Base)


class Book(Base):
    __tablename__ = 'books'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(250), nullable=False)
    author: Mapped[str] = mapped_column(String(250), nullable=False)
    rating: Mapped[float] = mapped_column(Float, nullable=False)


@app.route('/', methods=["GET"])
def home():
    all_books = db.session.query(Book).all()
    return render_template("index.html", books=all_books)



@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        book_title = request.form["title"]
        book_author = request.form["author"]
        book_rating = request.form["rating"]
        with app.app_context():
            new_book = Book(
                title=book_title,
                author=book_author,
                rating=book_rating
            )
            db.session.add(new_book)
            db.session.commit()
        return redirect(url_for('home'))
    return render_template("add.html")

@app.route("/edit/<int:book_id>", methods=["GET", "POST"])
def edit(book_id):
    book_to_edit = db.session.get(Book, book_id)
    if request.method == "POST":
        new_rating = request.form["rating"]
        book_to_edit.rating = new_rating
        db.session.commit()
        return redirect(url_for('home'))
    return render_template("edit.html", book=book_to_edit)

@app.route("/delete/<int:book_id>", methods=["GET"])
def delete(book_id):
    book_to_delete = db.session.get(Book, book_id)
    db.session.delete(book_to_delete)
    db.session.commit()
    return redirect(url_for('home'))


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)

