import socket
import time
import sys
import asyncio

if len(sys.argv) < 3:
    print("Usage: python order_status_publisher.py <port> <id>")
    sys.exit(1)

publisher_id = sys.argv[2]
HOST = '127.0.0.1'
PORT = int(sys.argv[1])  # Pub/Sub server port

messages = [
    {
        "publisher_id": publisher_id,
        "status": "SHIPPED",
        "timestamp": time.time(),
        "message": f"[Publisher {publisher_id}] Order shipped!"
    },
    {
        "publisher_id": publisher_id,
        "status": "DELIVERED",
        "timestamp": time.time(),
        "message": f"[Publisher {publisher_id}] Order delivered!"
    }
]

async def publish():
    try:
        reader, writer = await asyncio.open_connection(HOST, PORT)
        
        # Send registration message
        writer.write("PUB\n".encode('utf8'))
        await writer.drain()
        print(f"[Publisher {publisher_id}] Connected to server")
        
        # Publish messages
        for message in messages:
            print(f"[Publisher {publisher_id}] Publishing: {message['message']}")
            # Format: PUBLISH:topic:publisher_id:status:timestamp:message
            publish_msg = f"PUBLISH:{message['publisher_id']}:{message['status']}:{message['timestamp']}:{message['message']}\n"
            writer.write(publish_msg.encode('utf8'))
            await writer.drain()
            await asyncio.sleep(1)  # Wait between messages
        
        # Send quit message
        writer.write("quit\n".encode('utf8'))
        await writer.drain()
        
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if 'writer' in locals():
            writer.close()
            await writer.wait_closed()

if __name__ == "__main__":
    try:
        asyncio.run(publish())
    except KeyboardInterrupt:
        print("\nShutting down publisher...")