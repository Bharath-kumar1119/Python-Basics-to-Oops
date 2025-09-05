from flask import Flask,jsonify,request

app = Flask(__name__)


books = [
    { 'id':321 , 'bookname':'think like a monk','author':'jayshetty'},
    { 'id':322 , 'bookname':'zero to one','authhor': 'peter thiel'}
]

@app.route('/')
def welcome():
    return "Welcome to Book details...!"

@app.route('/books',methods=['GET'])
def get_books():
    return jsonify(books)

@app.route('/books/<int:book_id>',methods=['GET'])
def one_book(book_id):
    book = next((book for book in books if book['id'] == book_id),None)
    if book is None:
        return jsonify({'error':'Book not found'})
    return jsonify(book)

@app.route('/books',methods=["POST"])
def add_book():
    if not request.json or not 'bookname' in request.json:
        return jsonify({'error':'Missing book name'})
    new_book = {
        'id': books[-1]["id"]+1 if books else 1,
        'bookname': request.json['bookname'],
        'author': request.json['author']
    }
    books.append(new_book)
    return jsonify(new_book)

@app.route('/books/<int:book_id>',methods=['PUT'])
def update_book(book_id):
    book = next((book for book in books if book['id'] == book_id),None)
    if book is None:
        return jsonify({'error':'Book not found'})
    book['bookname'] = request.json['bookname']
    book['author'] = request.json['author']
    return jsonify(book)
    
@app.route('/books/<int:book_id>',methods=['DELETE'])
def delete_book(book_id):
    global books
    books = [book for book in books if book['id'] != book_id]
    return jsonify({'message':'Book deleted'})

if __name__ == '__main__':
    app.run(debug=True)