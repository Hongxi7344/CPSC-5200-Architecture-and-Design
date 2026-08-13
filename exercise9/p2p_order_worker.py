import asyncio
import sys

if len(sys.argv) < 3:
    print("Usage: python order_worker.py <port> <id>")
    sys.exit(1)

worker_id = sys.argv[2]
HOST = '127.0.0.1'
PORT = int(sys.argv[1])

async def process_orders():
    try:
        reader, writer = await asyncio.open_connection(HOST, PORT)
        print(f"[Worker {worker_id}] Connected to server")
        
        # Identify as a consumer
        writer.write("CON\n".encode())
        await writer.drain()
        
        while True:
            try:
                line = await reader.readline()
                if not line:
                    print(f"[Worker {worker_id}] Connection closed by server")
                    break
                    
                order_str = line.decode().strip()
                if order_str == "quit":
                    print(f"[Worker {worker_id}] Received quit signal")
                    break
                
                print(f"[Worker {worker_id}] Processing: {order_str}")
                # No need to send acknowledgment in p2p implementation
                await asyncio.sleep(1)  # Simulate processing time
                
            except ConnectionError as e:
                print(f"[Worker {worker_id}] Error receiving order: {e}")
                break
        
        # Send quit signal before closing
        try:
            writer.write("quit\n".encode())
            await writer.drain()
        except ConnectionError:
            pass  # Ignore error if connection is already broken
        
        writer.close()
        await writer.wait_closed()
        
    except ConnectionRefusedError:
        print(f"[Worker {worker_id}] Connection refused. Is the server running?")
    except Exception as e:
        print(f"[Worker {worker_id}] Error: {e}")

    print(f"[Worker {worker_id}] Shutting down")

if __name__ == "__main__":
    asyncio.run(process_orders())