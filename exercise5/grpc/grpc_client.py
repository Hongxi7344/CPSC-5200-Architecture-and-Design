import grpc
import todo_pb2
import todo_pb2_grpc


def run():
    with grpc.insecure_channel("localhost:50051") as channel:
        stub = todo_pb2_grpc.TodoListStub(channel)


        # Add a valid item
        stub.AddItem(todo_pb2.AddItemRequest(description="Buy groceries", completed=True))

        # Set Status
        response = stub.SetStatus(todo_pb2.SetStatusRequest(id=3, completed=False))

        # response = stub.AddItem(todo_pb2.AddItemRequest(description=None, completed=True))
        print(response.message)

        # List items
        response = stub.ListItems(todo_pb2.Empty())
        print("\nCurrent To-Do List:")
        for item in response.items:
            status = "Completed" if item.completed else "To Do"
            print(f"[{item.id}] {item.description} - {status}")


if __name__ == "__main__":
    run()