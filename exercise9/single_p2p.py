import queue
import threading
import time

# Create a queue for P2P messaging
p2p_queue = queue.Queue()

def producer():
    """Simulates a producer sending messages to the queue."""
    for i in range(1, 4):
        message = f"Order#{i}"
        print(f"[Producer] Sending: {message}")
        p2p_queue.put(message)
        time.sleep(1)

    print("[Producer] No more messages.")

def worker(name):
    """Simulates a worker processing messages from the queue."""
    while True:
        try:
            message = p2p_queue.get(timeout=5)  # Wait for messages
            print(f"[Worker {name}] Processing: {message}")
            time.sleep(2)
            p2p_queue.task_done()
        except queue.Empty:
            print(f"[Worker {name}] No more messages. Exiting.")
            break

# Run both in threads for demonstration
producer_thread = threading.Thread(target=producer)
worker1_thread = threading.Thread(target=worker, args=("Worker 1",))
worker2_thread = threading.Thread(target=worker, args=("Worker 2",))

producer_thread.start()
worker1_thread.start()
worker2_thread.start()

producer_thread.join()
worker1_thread.join()
worker2_thread.join()