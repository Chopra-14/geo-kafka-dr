from confluent_kafka import Producer
import json
import time
import random

us_config = {
    'bootstrap.servers': 'kafka-us:9092'
}

eu_config = {
    'bootstrap.servers': 'kafka-eu:9092'
}

us_producer = Producer(us_config)
eu_producer = Producer(eu_config)

orders_topic = "orders"
user_events_topic = "user-events"

def delivery_report(err, msg):
    if err is not None:
        print(f"Delivery failed: {err}")
    else:
        print(
            f"Delivered to {msg.topic()} "
            f"partition [{msg.partition()}]"
        )

while True:

    order_message = {
        "order_id": random.randint(1000, 9999),
        "amount": random.randint(100, 1000),
        "region": "US"
    }

    user_event_message = {
        "user_id": random.randint(1, 100),
        "event": "login",
        "region": "EU"
    }

    us_producer.produce(
        orders_topic,
        json.dumps(order_message),
        callback=delivery_report
    )

    eu_producer.produce(
        user_events_topic,
        json.dumps(user_event_message),
        callback=delivery_report
    )

    us_producer.flush()
    eu_producer.flush()

    print("Messages sent successfully")

    time.sleep(5)