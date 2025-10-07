from flask import Flask, jsonify, request

app = Flask(__name__)

books = [
    {"id": 1, "title": "Абай жолы", "author": "М. Әуезов", "year": 1942},
    {"id": 2, "title": "Менің атым Қожа", "author": "Б. Соқпақбаев", "year": 1957}
]

next_id = 3

@app.route("/books", methods=["GET"])
def get_books():
    return jsonify(books)

@app.route("/books/<int:book_id>", methods=["GET"])
def get_book(book_id):
    for book in books:
        if book["id"] == book_id:
            return jsonify(book)
    return jsonify({"error": "Кітап табылмады"}), 404

@app.route("/books", methods=["POST"])
def add_book():
    global next_id
    data = request.get_json()
    new_book = {
        "id": next_id,
        "title": data.get("title"),
        "author": data.get("author"),
        "year": data.get("year")
    }
    books.append(new_book)
    next_id += 1
    return jsonify({"message": "Кітап қосылды", "book": new_book}), 201

@app.route("/books/<int:book_id>", methods=["PUT"])
def update_book(book_id):
    data = request.get_json()
    for book in books:
        if book["id"] == book_id:
            book.update({
                "title": data.get("title", book["title"]),
                "author": data.get("author", book["author"]),
                "year": data.get("year", book["year"])
            })
            return jsonify({"message": "Кітап жаңартылды", "book": book})
    return jsonify({"error": "Кітап табылмады"}), 404

@app.route("/books/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            return jsonify({"message": "Кітап жойылды"})
    return jsonify({"error": "Кітап табылмады"}), 404

if __name__ == "__main__":
    app.run(debug=True)

