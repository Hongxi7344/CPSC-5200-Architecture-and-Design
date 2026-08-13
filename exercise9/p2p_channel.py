import sys, asyncio
from collections import defaultdict

# Message queue for each topic
message_queues = defaultdict(list)
consumers = []
producers = []

async def send_message(message):
    if not consumers:
        return
        
    # Get the first available consumer (round-robin style)
    consumer = consumers[0]
    # Rotate the consumers list for basic load balancing
    consumers.append(consumers.pop(0))
    
    writer = consumer.get('writer')
    if not writer:
        print(f"DEBUG: Found consumer with None writer: {consumer}")
        consumers.remove(consumer)
        return
        
    try:
        # Get transport state before attempting to write
        if writer.transport is None or writer.transport.is_closing():
            print(f"DEBUG: Transport is None or closing")
            consumers.remove(consumer)
            return
            
        # Ensure write operation returns a valid result
        write_result = writer.write(f"{message}\n".encode('utf8'))
        if write_result is not None:  # Some implementations might return None
            await write_result
        await writer.drain()
        
    except Exception as e:
        print(f"DEBUG: Error while sending: {e}")
        print(f"DEBUG: Writer state: {writer}")
        print(f"DEBUG: Transport state: {writer.transport}")
        consumers.remove(consumer)

async def handle_producer(reader, writer):
    producer = {'reader': reader, 'writer': writer}
    producers.append(producer)
    print('New producer connected... current # producers: ', len(producers))
    
    try:
        while True:
            line = (await reader.readline()).decode('utf8')
            if not line or line.strip() == 'quit': 
                break
            if line.strip() == '': 
                continue
            
            print(f'Produced: {line.strip()}')
            # Send message to one consumer
            await send_message(line.strip())
    finally:
        producers.remove(producer)
        writer.close()
        print('Producer disconnected...')

async def handle_consumer(reader, writer):
    consumer = {'reader': reader, 'writer': writer}
    consumers.append(consumer)
    print(f'DEBUG: New consumer connected. Total consumers: {len(consumers)}')
    
    try:
        while True:
            try:
                line = await reader.readline()
                if not line:
                    print("DEBUG: Empty line received - connection closed by client")
                    break
                line = line.decode('utf8')
                if line.strip() == 'quit':
                    print("DEBUG: Quit message received")
                    break
            except Exception as e:
                print(f"DEBUG: Error in consumer loop: {e}")
                break
    finally:
        print("DEBUG: Cleaning up consumer connection")
        if consumer in consumers:
            consumers.remove(consumer)
        try:
            if not writer.is_closing() and writer.transport is not None:
                await writer.close()
        except Exception as e:
            print(f"DEBUG: Error closing writer: {e}")
        print('Consumer disconnected...')

async def handle_client(reader, writer):
    print('New client connected...')
    line = (await reader.readline()).decode('utf8')
    
    if line.strip() == 'CON':
        await handle_consumer(reader, writer)
    elif line.strip() == 'PRO':
        await handle_producer(reader, writer)
    else:
        writer.close()
        print('Invalid client type, disconnecting...')

async def run_server(host, port):
    server = await asyncio.start_server(handle_client, host, port)
    print(f'Listening on {host}:{port}...')
    async with server:
        await server.serve_forever()

asyncio.run(run_server(host='127.0.0.1', port=int(sys.argv[1])))