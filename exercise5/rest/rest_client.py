import requests

BASE_URL = "http://127.0.0.1:5000/items"


class TodoListClient:
    @staticmethod
    def add_item(description, completed=False):
        payload = {"description": description, "completed": completed}
        response = requests.post(BASE_URL, json=payload)
        if response.status_code == 201:
            print(response.json()["message"])
        else:
            print(f"Error: {response.json()['message']}")

    @staticmethod
    def list_items():
        response = requests.get(BASE_URL)
        if response.status_code == 200:
            items = response.json()
            if not items:
                print("No items found.")
            else:
                print("\nCurrent To-Do List:")
                for item in items:
                    status = "Completed" if item["completed"] else "To Do"
                    print(f"[{item['id']}] {item['description']} - {status}")
        else:
            print(f"Error: Unable to fetch items (Status Code: {response.status_code})")

    @staticmethod
    def set_status(item_id, completed):
        url = f"{BASE_URL}/{item_id}/status"
        payload = {"completed": completed}
        response = requests.patch(url, json=payload)
        if response.status_code == 200:
            print(response.json()["message"])
        elif response.status_code == 404:
            print(response.json()["message"])
        else:
            print(
                f"Error: Unable to update item status (Status Code: {response.status_code})")

    @staticmethod
    def delete_item(item_id):
        url = f"{BASE_URL}/{item_id}"
        response = requests.delete(url)
        if response.status_code == 200:
            print(response.json()["message"])
        elif response.status_code == 404:
            print(response.json()["message"])
        else:
            print(
                f"Error: Unable to delete item (Status Code: {response.status_code})")



if __name__ == "__main__":
    client = TodoListClient()

    client.add_item("Buy groceries", completed=True)
    client.list_items()
