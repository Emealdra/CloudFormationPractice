import json

def lambda_handler(event, context):
    print("Event Received")
    print(json.dumps(event, indent=2))

    return "ok"