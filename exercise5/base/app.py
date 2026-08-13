from api import TodoListAPI

class TodoListApp:
    def __init__(self):
        self.api = TodoListAPI()

    def run(self):
        print("Welcome to the To-Do List App!")
        while True:
            print("\nOptions:")
            print("1. Add Item")
            print("2. List Items")
            print("3. Set Item Status")
            print("4. Delete Item")
            print("5. Exit")
            choice = input("Enter your choice (1-5): ").strip()

            if choice == "1":
                description = input("Enter item description: ").strip()
                completed_input = input("Is this item completed? (yes/no): ").strip().lower()
                if completed_input in {"yes", "y"}:
                    print(self.api.add_item(description, completed=True))
                elif completed_input in {"no", "n"}:
                    print(self.api.add_item(description, completed=False))
                else:
                    print("Invalid input. Adding item with default status (To Do).")
                    print(self.api.add_item(description))
            elif choice == "2":
                items = self.api.list_items()
                if not items:
                    print("No items available.")
                else:
                    print("\nCurrent To-Do List:")
                    for item in items:
                        status = "Completed" if item["completed"] else "To Do"
                        print(f"[{item['id']}] {item['description']} - {status}")
            elif choice == "3":
                try:
                    item_id = int(input("Enter item ID to update status: ").strip())
                    completed_input = input("Mark as completed? (yes/no): ").strip().lower()
                    if completed_input in {"yes", "y"}:
                        print(self.api.set_status(item_id, True))
                    elif completed_input in {"no", "n"}:
                        print(self.api.set_status(item_id, False))
                    else:
                        print("Invalid input. Please enter 'yes' or 'no'.")
                except ValueError:
                    print("Invalid item ID. Please enter a number.")
            elif choice == "4":
                try:
                    item_id = int(input("Enter item ID to delete: ").strip())
                    print(self.api.delete_item(item_id))
                except ValueError:
                    print("Invalid item ID. Please enter a number.")
            elif choice == "5":
                print("Exiting the To-Do List App. Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 5.")


# Run the app
if __name__ == "__main__":
    app = TodoListApp()
    app.run()