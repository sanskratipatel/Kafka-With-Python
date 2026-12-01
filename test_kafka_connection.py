
from confluent_kafka.admin import AdminClient

# Kafka broker configuration
conf = {
    "bootstrap.servers": "localhost:9092"
}

# Create Kafka admin client
admin_client = AdminClient(conf)

try:
    metadata = admin_client.list_topics(timeout=10)

    print("Kafka connection successful!")
    print("Kafka broker:", metadata.brokers)

    print("\nAvailable topics:")
    for topic in metadata.topics:
        print("-", topic)

except Exception as e:
    print("Kafka connection failed:", e)
