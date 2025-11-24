import json
import boto3

ddb = boto3.resource('dynamodb')
table = ddb.Table('portfolio_items')

def lambda_handler(event, context):
    method = event.get('requestContext', {}).get('http', {}).get('method', '')
    body_str = event.get('body') or "{}"
    try:
        body = json.loads(body_str)
    except json.JSONDecodeError:
        body = {}

    if method == "POST":
        table.put_item(Item=body)
        return {
            "statusCode": 200,
            "body": json.dumps({"message": "Item created", "item": body})
        }

    if method == "GET":
        params = event.get('queryStringParameters') or {}
        item_id = params.get('id')
        if not item_id:
            return {"statusCode": 400, "body": json.dumps({"message": "id required"})}

        resp = table.get_item(Key={"id": item_id})
        item = resp.get("Item")
        if not item:
            return {"statusCode": 404, "body": json.dumps({"message": "not found"})}

        return {
            "statusCode": 200,
            "body": json.dumps(item)
        }

    return {
        "statusCode": 400,
        "body": json.dumps({"message": f"Unsupported method {method}"})
    }
