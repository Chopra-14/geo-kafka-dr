from confluent_kafka import Consumer, KafkaException
import time

US_BOOTSTRAP = "kafka-us:9092"
EU_BOOTSTRAP = "kafka-eu:9092"

TOPICS = [
    "orders",
    "us.orders",
    "user-events",
    "us.user-events",
    "eu.user-events"
]

current_cluster = "US"

def create_consumer(bootstrap_servers):

    consumer_config = {
    'bootstrap.servers': bootstrap_servers,

    'group.id': 'geo-dr-consumer-group',

    'auto.offset.reset': 'earliest',

    'enable.auto.commit': False,

    'session.timeout.ms': 6000
}

    consumer = Consumer(consumer_config)

    consumer.subscribe(TOPICS)

    return consumer

consumer = create_consumer(US_BOOTSTRAP)

print("Connected to US cluster")

while True:

    try:

        msg = consumer.poll(1.0)

        if msg is None:
            continue

        if msg.error():
            raise KafkaException(msg.error())

        print(
            f"[{current_cluster}] "
            f"Topic: {msg.topic()} | "
            f"Message: {msg.value().decode('utf-8')}"
        )
        consumer.commit(msg)

    except Exception as e:

        print(f"Cluster failure detected: {e}")

        if current_cluster == "US":

            print("Switching to EU cluster...")

            try:
                consumer.close()
            except:
                pass

            time.sleep(5)

            consumer = create_consumer(EU_BOOTSTRAP)

            current_cluster = "EU"

            print("Connected to EU cluster")

        else:

            print("EU cluster also unavailable")

            time.sleep(5)