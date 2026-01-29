from google.cloud import pubsub_v1
import glob
import json
import os
import csv

# Locate the service account credentials file and set it for authentication
files = glob.glob("*.json")
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = files[0]

# GCP project, topic, and subscription configuration
project_id = "cloud-comp-m1"
topic_name = "M1DesignTopic"

# Create a Pub/Sub publisher client and topic path
publisher = pubsub_v1.PublisherClient()
topic_path = publisher.topic_path(project_id, topic_name)

print(f"Publishing records to {topic_path}.")

# Open the CSV file and publish each record to the topic
with open("Labels.csv", newline="", encoding="utf-8") as csvfile:
    reader = csv.DictReader(csvfile)

    for row in reader:
        message = json.dumps(row).encode("utf-8")
        print("Producing a record:", message)
        future = publisher.publish(topic_path, message)
        future.result()
