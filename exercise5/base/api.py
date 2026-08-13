class TodoListAPI:
    def __init__(self):
        self.items = []
        self.item_id_counter = 1

    def add_item(self, item_description, completed=False):
        """Add a new item to the list with a description and optional completed status."""
        item = {
            "id": self.item_id_counter,
            "description": item_description,
            "completed": completed
        }
        self.items.append(item)
        self.item_id_counter += 1
        return f"Item added: {item_description} - Status: {'Completed' if completed else 'To Do'}"

    def list_items(self):
        """Return all items in the to-do list."""
        return self.items

    def set_status(self, item_id, completed):
        """Update the status of an item by ID."""
        for item in self.items:
            if item["id"] == item_id:
                item["completed"] = completed
                return f"Item [{item_id}] marked as {'Completed' if completed else 'To Do'}."
        return f"Item with ID [{item_id}] not found."

    def delete_item(self, item_id):
        """Delete an item by ID."""
        for item in self.items:
            if item["id"] == item_id:
                self.items.remove(item)
                return f"Item [{item_id}] deleted."
        return f"Item with ID [{item_id}] not found."