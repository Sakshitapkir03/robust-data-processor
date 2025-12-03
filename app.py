import json
import uuid
import os
import boto3

QUEUE_URL = os.environ["QUEUE_URL"]
sqs = boto3.client("sqs")

def handler(event, context):
    # Handle JSON body or plain text

    if event.get("headers", {}).get("content-type", "") == "application/json":
        body = json.loads(event["body"])
        tenant_id = body["tenant_id"]
        log_id = body.get("log_id") or str(uuid.uuid4())
        text = body["text"]

    else:
        # text/plain
        tenant_id = event["headers"].get("x-tenant-id")
        log_id = str(uuid.uuid4())
        text = event["body"]

    message = {
        "tenant_id": tenant_id,
        "log_id": log_id,
        "text": text
    }

    sqs.send_message(
        QueueUrl=QUEUE_URL,
        MessageBody=json.dumps(message)
    )

    return {
        "statusCode": 200,
        "body": json.dumps({"status": "accepted"})
    }