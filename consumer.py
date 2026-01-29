from google.cloud import pubsub_v1
import glob
import json
import os

# Locate the service account credentials file and set it for authentication
files = glob.glob("*.json")
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = files[0]

# GCP project, topic, and subscription configuration
project_id = "cloud-comp-m1"
topic_name = "M1DesignTopic"
subscription_id = "M1DesignTopic-sub"

# Create a Pub/Sub subscriber client and subscription path
subscriber = pubsub_v1.SubscriberClient()
subscription_path = subscriber.subscription_path(project_id, subscription_id)

print(f"Listening for messages on {subscription_path}..\n")

# Callback function executed when a message is received
def callback(message: pubsub_v1.subscriber.message.Message) -> None:
    message_data = json.loads(message.data.decode("utf-8"))
    print("Consumed record:", message_data)
    message.ack()

# Start listening for messages using a streaming pull
with subscriber:
    streaming_pull_future = subscriber.subscribe(subscription_path, callback=callback)
    try:
        streaming_pull_future.result()
    except KeyboardInterrupt:
        streaming_pull_future.cancel()
