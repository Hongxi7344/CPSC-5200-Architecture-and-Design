import queue
import threading
import time

# Create a dictionary of queues for different topics
pubsub_queues = {}

def subscribe(topic):
    """Creates a queue for a subscriber on a topic."""
    if topic not in pubsub_queues:
        pubsub_queues[topic] = []
    q = queue.Queue()
    pubsub_queues[topic].append(q)
    return q

def publisher(topic, messages):
    """Publishes messages to a topic."""
    if topic not in pubsub_queues:
        print(f"[Publisher] No subscribers for topic: {topic}")
        return

    for msg in messages:
        print(f"[Publisher] Publishing to {topic}: {msg}")
        for q in pubsub_queues[topic]:
            q.put(msg)
        time.sleep(1)

def subscriber(name, topic):
    """Receives messages from a topic queue."""
    q = subscribe(topic)
    while True:
        try:
            message = q.get(timeout=5)  # Wait for messages
            print(f"[{name}] Received: {message}")
            q.task_done()
        except queue.Empty:
            print(f"[{name}] No more messages. Exiting.")
            break

# Set up subscribers
sub1 = threading.Thread(target=subscriber, args=("Subscriber 1", "news"))
sub2 = threading.Thread(target=subscriber, args=("Subscriber 2", "news"))

sub1.start()
sub2.start()

# Publisher sends messages
publisher_thread = threading.Thread(target=publisher, args=("news", ["Breaking News!", "Weather Update", "Sports Headlines"]))
publisher_thread.start()

publisher_thread.join()
sub1.join()
sub2.join()