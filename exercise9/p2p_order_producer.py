import asyncio
import sys

if len(sys.argv) < 3:
    print("Usage: python order_producer.py <port> <id>")
    sys.exit(1)

producer_id = sys.argv[2]
HOST = '127.0.0.1'
PORT = int(sys.argv[1])

orders = [f"Order#{producer_id}-1", f"Order#{producer_id}-2", f"Order#{producer_id}-3", f"Order#{producer_id}-4", f"Order#{producer_id}-5"]

async def produce_orders():
    try:
        reader, writer = await asyncio.open_connection(HOST, PORT)
        
        # Identify as a producer
        writer.write("PRO\n".encode())
        await writer.drain()
        
        for order in orders:
            try:
                print(f"[Producer {producer_id}] Sending: {order}")
                writer.write(f"{order}\n".encode())  # Added newline delimiter
                await writer.drain()
                
                # Remove response handling since it's not part of p2p implementation
                await asyncio.sleep(1)
                
            except ConnectionError as e:
                print(f"[Producer {producer_id}] Error sending order: {e}")
                break
        
        # Send quit signal instead of STOP
        try:
            writer.write("quit\n".encode())
            await writer.drain()
        except ConnectionError as e:
            print(f"[Producer {producer_id}] Error sending quit signal: {e}")
        
        writer.close()
        await writer.wait_closed()
        
    except ConnectionRefusedError:
        print(f"[Producer {producer_id}] Connection refused. Is the server running?")
    except Exception as e:
        print(f"[Producer {producer_id}] Error: {e}")

if __name__ == "__main__":
    asyncio.run(produce_orders())