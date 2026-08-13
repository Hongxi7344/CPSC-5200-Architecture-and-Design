import sys, asyncio
from collections import defaultdict

# Message queue for each topic
message_queues = defaultdict(list)
subscribers = []
publishers = []

async def broadcast_message(message, topic='default'):
    for subscriber in subscribers[:]:
        writer = subscriber.get('writer')
        if not writer:
            print(f"DEBUG: Found subscriber with None writer: {subscriber}")
            subscribers.remove(subscriber)
            continue
            
        try:
            # Get transport state before attempting to write
            if writer.transport is None or writer.transport.is_closing():
                print(f"DEBUG: Transport is None or closing")
                subscribers.remove(subscriber)
                continue
                
            # Ensure write operation returns a valid result
            write_result = writer.write(f"{message}\n".encode('utf8'))
            if write_result is not None:  # Some implementations might return None
                await write_result
            await writer.drain()
            
        except Exception as e:
            print(f"DEBUG: Error while broadcasting: {e}")
            print(f"DEBUG: Writer state: {writer}")
            print(f"DEBUG: Transport state: {writer.transport}")
            subscribers.remove(subscriber)

async def handle_publisher(reader, writer):
    publisher = {'reader': reader, 'writer': writer}
    publishers.append(publisher)
    print('New publisher connected... current # publishers: ', len(publishers))
    
    try:
        while True:
            line = (await reader.readline()).decode('utf8')
            if not line or line.strip() == 'quit': 
                break
            if line.strip() == '': 
                continue
            
            print(f'Published: {line.strip()}')
            # Broadcast message to all subscribers
            await broadcast_message(line.strip())
    finally:
        publishers.remove(publisher)
        writer.close()
        print('Publisher disconnected...')

async def handle_subscriber(reader, writer):
    subscriber = {'reader': reader, 'writer': writer}
    subscribers.append(subscriber)
    print(f'DEBUG: New subscriber connected. Total subscribers: {len(subscribers)}')
    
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
                print(f"DEBUG: Error in subscriber loop: {e}")
                break
    finally:
        print("DEBUG: Cleaning up subscriber connection")
        if subscriber in subscribers:
            subscribers.remove(subscriber)
        try:
            if not writer.is_closing() and writer.transport is not None:
                await writer.close()
        except Exception as e:
            print(f"DEBUG: Error closing writer: {e}")
        print('Subscriber disconnected...')

async def handle_client(reader, writer):
    print('New client connected...')
    line = (await reader.readline()).decode('utf8')
    
    if line.strip() == 'SUB':
        await handle_subscriber(reader, writer)
    elif line.strip() == 'PUB':
        await handle_publisher(reader, writer)
    else:
        writer.close()
        print('Invalid client type, disconnecting...')

async def run_server(host, port):
    server = await asyncio.start_server(handle_client, host, port)
    print(f'Listening on {host}:{port}...')
    async with server:
        await server.serve_forever()

asyncio.run(run_server(host='127.0.0.1', port=int(sys.argv[1])))