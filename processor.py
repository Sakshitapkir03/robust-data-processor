import json
import time
import boto3
import uuid

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("tenant_logs")

def handler(event, context):
    print("=== Processor invoked ===")
    print("Received event:", json.dumps(event))

    for record in event["Records"]:
        # Body is a JSON STRING → must be parsed
        raw_body = record["body"]
        print("Raw message body:", raw_body)

        body = json.loads(raw_body)   # <-- FIX

        tenant_id = body.get("tenant_id")
        log_id = body.get("log_id") or str(uuid.uuid4())
        text = body.get("text", "")

        print("Parsed Body:", body)

        # ---- Simulated CPU Load ----
        duration = 0.5
        print(f"Simulating CPU load for {duration} seconds...")
        time.sleep(duration)

        # ---- Write to DynamoDB ----
        print("Writing to DynamoDB...")

        table.put_item(
            Item={
                "tenant_id": tenant_id,   # Partition key
                "log_id": log_id,         # Sort key
                "text": text,
                "processed_at": str(time.time())
            }
        )

    return {
        "statusCode": 200,
        "body": json.dumps({"message": "Processed"})
    }