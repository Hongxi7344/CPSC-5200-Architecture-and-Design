from concurrent import futures
import grpc
import todo_pb2
import todo_pb2_grpc


class TodoListServicer(todo_pb2_grpc.TodoListServicer):
    def __init__(self):
        self.items = []
        self.item_id_counter = 1

    def AddItem(self, request, context):
        if not request.description.strip():
            return todo_pb2.AddItemResponse(
                success=False,
                message="Description cannot be empty."
            )

        item = {
            "id": self.item_id_counter,
            "description": request.description,
            "completed": request.completed
        }
        self.items.append(item)
        self.item_id_counter += 1

        return todo_pb2.AddItemResponse(
            success=True,
            message=f"Item added: {request.description} - Status: {'Completed' if request.completed else 'To Do'}"
        )

    def ListItems(self, request, context):
        response = todo_pb2.ListItemsResponse()
        for item in self.items:
            response.items.add(
                id=item["id"],
                description=item["description"],
                completed=item["completed"]
            )
        return response

    def SetStatus(self, request, context):
        for item in self.items:
            if item["id"] == request.id:
                item["completed"] = request.completed
                return todo_pb2.SetStatusResponse(
                    success=True,
                    message=f"Status updated for item {request.id} to {'Completed' if request.completed else 'To Do'}."
                )
        return todo_pb2.SetStatusResponse(
            success=False,
            message=f"Item with ID {request.id} not found."
        )

    def DeleteItem(self, request, context):
        for item in self.items:
            if item["id"] == request.id:
                self.items.remove(item)
                return todo_pb2.DeleteItemResponse(
                    success=True,
                    message=f"Item {request.id} deleted successfully."
                )
        return todo_pb2.DeleteItemResponse(
            success=False,
            message=f"Item with ID {request.id} not found."
        )


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    todo_pb2_grpc.add_TodoListServicer_to_server(TodoListServicer(), server)
    server.add_insecure_port("[::]:50051")
    print("gRPC server running on port 50051...")
    server.start()
    server.wait_for_termination()


if __name__ == "__main__":
    serve()