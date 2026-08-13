from flask import Flask, jsonify, request
from flasgger import Swagger

app = Flask(__name__)


# Configure Swagger
swagger = Swagger(app)

# In-memory storage for to-do items
items = []
item_id_counter = 1


@app.route("/items", methods=["POST"])
def add_item():
    """
    Add a new item to the list.
    ---
    tags:
      - Items
    consumes:
      - application/json
    parameters:
      - in: body
        name: body
        required: true
        description: JSON object containing the description and completion status of the item.
        schema:
          type: object
          properties:
            description:
              type: string
              description: The description of the to-do item.
              example: "Buy groceries"
            completed:
              type: boolean
              description: Whether the item is completed (default is false).
              example: false
          required:
            - description
    responses:
      201:
        description: Item successfully added.
        content:
          application/json:
            schema:
              type: object
              properties:
                success:
                  type: boolean
                message:
                  type: string
      400:
        description: Bad Request - Invalid input.
        content:
          application/json:
            schema:
              type: object
              properties:
                success:
                  type: boolean
                message:
                  type: string
    """
    global item_id_counter
    data = request.get_json()

    if not data or "description" not in data or not data["description"].strip():
        return jsonify({"success": False, "message": "Description cannot be empty."}), 400

    completed = data.get("completed", False)
    item = {
        "id": item_id_counter,
        "description": data["description"],
        "completed": completed
    }
    items.append(item)
    item_id_counter += 1

    return jsonify({"success": True, "message": f"Item added: {data['description']} - Status: {'Completed' if completed else 'To Do'}"}), 201


@app.route("/items", methods=["GET"])
def list_items():
    """
    List all items.
    ---
    tags:
      - Items
    responses:
      200:
        description: A list of to-do items.
        content:
          application/json:
            schema:
              type: array
              items:
                type: object
                properties:
                  id:
                    type: integer
                    description: The unique ID of the item.
                  description:
                    type: string
                    description: The description of the item.
                  completed:
                    type: boolean
                    description: Whether the item is completed.
    """
    return jsonify(items), 200

@app.route('/item/<int:id>/status', methods=['PATCH'])
def set_status(id):
    """
    Update the completion status of a to-do item.
    ---
    tags:
      - Items
    parameters:
      - in: path
        name: id
        required: true
        description: The unique ID of the item to be updated.
        schema:
          type: integer
      - in: body
        name: body
        required: true
        description: JSON object containing the new completion status.
        schema:
          type: object
          properties:
            completed:
              type: boolean
              description: The new completion status.
              example: true
    responses:
      200:
        description: Status updated successfully.
        content:
          application/json:
            schema:
              type: object
              properties:
                success:
                  type: boolean
                message:
                  type: string
      404:
        description: Item not found.
        content:
          application/json:
            schema:
              type: object
              properties:
                success:
                  type: boolean
                message:
                  type: string
    """
    data = request.get_json()
    if "completed" not in data:
        return jsonify({"success": False, "message": "Missing 'completed' field."}), 400

    for item in items:
        if item["id"] == id:
            item["completed"] = data["completed"]
            return jsonify({"success": True, "message": f"Item ID {id} status updated to {'Completed' if data['completed'] else 'To Do'}."}), 200

    return jsonify({"success": False, "message": f"Item ID {id} not found."}), 404

@app.route('/item/<int:id>', methods=['DELETE'])
def delete_item(id):
    """
    Delete a to-do item by ID.
    ---
    tags:
      - Items
    parameters:
      - in: path
        name: id
        required: true
        description: The unique ID of the item to be deleted.
        schema:
          type: integer
    responses:
      200:
        description: Item deleted successfully.
        content:
          application/json:
            schema:
              type: object
              properties:
                success:
                  type: boolean
                message:
                  type: string
      404:
        description: Item not found.
        content:
          application/json:
            schema:
              type: object
              properties:
                success:
                  type: boolean
                message:
                  type: string
    """
    global items
    for item in items:
        if item["id"] == id:
            items = [i for i in items if i["id"] != id]
            return jsonify({"success": True, "message": f"Item ID {id} deleted successfully."}), 200

    return jsonify({"success": False, "message": f"Item ID {id} not found."}), 404



if __name__ == "__main__":
    app.run(debug=True)