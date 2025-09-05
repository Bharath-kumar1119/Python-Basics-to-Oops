from flask import Flask,jsonify,request

app = Flask(__name__)

items = [
    {'id':1, 'name':'NewItem1', 'description':'This is Description'},
    {'id':2, 'name':'NewItem2', 'description':'This is Description2'}
]

@app.route('/')
def welcome():
    return "Welcome to FLask bharath Application"

#Get Method

@app.route('/items',methods=['GET'])
def getitems():
    return jsonify(items)

#Get by id

@app.route('/items/<int:item_id>',methods=['GET'])
def getbyId(item_id):
    item = next((item for item in items if item['id'] == item_id), None)
    if item  is None:
        return jsonify({"error":"Item is not found"})
    return jsonify[item]

#Post: Add new item to list

@app.route('/items',methods=['POST'])
def create_item():
    if not request.json or not 'name' in request.json:
        return jsonify({'error': "item not found"})
    new_item = {
        "id": items[-1]["id"]+1 if items else 1,
        "name": request.json['name'],
        "description": request.join["description"]
    }
    items.append(new_item)
    return jsonify(new_item)

## Put: Updating
@app.route('/items/<int:item_id>',methods=['PUT'])




if __name__ == "__main__":
    app.run(debug=True)