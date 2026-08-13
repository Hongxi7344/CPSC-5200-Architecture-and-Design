import socket
import sys
import asyncio

if len(sys.argv) < 3:
    print("Usage: python order_status_subscriber.py <port> <id>")
    sys.exit(1)

subscriber_id = sys.argv[2]
HOST = '127.0.0.1'
PORT = int(sys.argv[1])  # Pub/Sub server port

async def subscribe():
    try:
        reader, writer = await asyncio.open_connection(HOST, PORT)
        
        # Send subscription message
        writer.write("SUB\n".encode('utf8'))
        await writer.drain()
        
        print(f"[Subscriber {subscriber_id}] Connected to server")
        
        while True:
            message = (await reader.readline()).decode('utf8').strip()
            if not message:
                break
                
            # Parse the message
            parts = message.split(':')
            print(f"[Subscriber {subscriber_id}] Received raw message: {message}")
            if len(parts) < 2:
                continue
                
            msg_type = parts[0]
            
            if msg_type == "PUBLISH":
                # Format: PUBLISH:publisher_id:status:timestamp:message
                if len(parts) >= 5:
                    _, publisher_id, status, timestamp, *message_parts = parts
                    message_content = ':'.join(message_parts)  # Rejoin message parts in case they contained colons
                    print(f"[Subscriber {subscriber_id}] Received from Publisher {publisher_id}")
                    print(f"  Status: {status}")
                    print(f"  Time: {timestamp}")
                    print(f"  Message: {message_content}")
            else:
                print(f"[Subscriber {subscriber_id}] Received unknown message type: {msg_type}")
                
    except KeyboardInterrupt:
        print(f"\n[Subscriber {subscriber_id}] Shutting down...")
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
        asyncio.run(subscribe())
    except KeyboardInterrupt:
        print("\nShutting down subscriber...")