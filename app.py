from flask import Flask, abort, render_template, request

app = Flask(__name__)

BOOKS = [
    {"id": 1, "title": "Cloud Computing Basics", "author": "A. Khan", "price": 1200,
     "summary": "Service models, deployment models and virtualisation."},
    {"id": 2, "title": "Python Web Development", "author": "S. Ahmed", "price": 1500,
     "summary": "Routes, templates and forms with Flask."},
    {"id": 3, "title": "DevOps in Practice", "author": "M. Ali", "price": 1800,
     "summary": "Version control, CI/CD pipelines and monitoring."},
]


@app.route("/")
def home():
    query = request.args.get("q", "").strip()
    books = [b for b in BOOKS if query.lower() in b["title"].lower()]
    return render_template("index.html", books=books, query=query)


@app.route("/book/<int:book_id>")
def book_detail(book_id):
    book = next((b for b in BOOKS if b["id"] == book_id), None)
    if book is None:
        abort(404)
    return render_template("book.html", book=book)


@app.route("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    # Used only for local testing. On Azure, Gunicorn imports "app" instead.
    app.run(host="127.0.0.1", port=5000, debug=True)
