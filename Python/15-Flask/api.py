### put and delete -- HTTP verbs
## working with API's -- Json API

from flask import Flask, jsonify,request

app = Flask(__name__)

### INitial DATA in Todo list

items = [
    {"id": 1 , "name": "Item1", "description": "This is item 1"},
    {"id": 2 , "name": "Item2", "description": "This is item 2"}
]

@app.route('/')
def home():
    return " Welcome to Sample TODO list App"

## Get : retrive all items

@app.route("/items",methods = ['GET'])
def get_items():
    return jsonify(items) # here items will be return in JSonify pattern

### Get: Retrive specific item by id

@app.route("/items/<int:item_id>",methods=["GET"])
def get_item(item_id):
    item = next((item for item in items if item["id"] == item_id),None)
    if item is None:
        return jsonify({"error": "Item not found"})
    return jsonify(item)

### POST: Add new item to list

@app.route("/items",methods=["POST"])
def create_item():
    if not request.json or not 'name' in request.json:
        return jsonify({"error": "Item not found"})
    new_item ={
        "id": items[-1]["id"] + 1 if items else 1, # here we are taking the last id and increment with 1 to add a new element in items
        "name":request.json["name"],
        "description": request.json["description"]
    }
    items.append(new_item)
    return jsonify(new_item)

# Put: We update an existing item
@app.route('/items/<int:item_id>',methods=["PUT"])
def update_item(item_id):
    item = next((item for item in items if item['id'] == item_id),None)
    if item is None:
        return jsonify({"error": "Item not found"})
    item['name'] = request.json.get('name',item['name']) # when we give the put we have to give the post too
    item['description'] = request.json.get('description',item['description']) 
    return jsonify(item)

# Delete: delete an item

@app.route('/items/<int:item_id>',methods=['DELETE'])

def delete_item(item_id):
    global items
    items = [item for item in items if item['id'] != item_id]
    return jsonify({"result": "item is deleted "})

if __name__ == '__main__':
    app.run(debug=True)