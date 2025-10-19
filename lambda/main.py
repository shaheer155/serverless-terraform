import os
import json
import boto3

dynamodb = boto3.resource('dynamodb')
TABLE = os.environ.get('TABLE_NAME')

def handler(event, context):
    table = dynamodb.Table(TABLE)
    method = event.get('httpMethod', '')

    if method == 'POST':
        body = json.loads(event['body'])
        item = {
            'id': body['id'],
            'data': body.get('data', '')
        }
        table.put_item(Item=item)
        return {
            'statusCode': 201,
            'body': json.dumps({'message': 'Item added', 'item': item})
        }

    elif method == 'GET':
        response = table.scan()
        items = response['Items']
        return {
            'statusCode': 200,
            'body': json.dumps(items)
        }

    return {'statusCode': 400, 'body': json.dumps({'message': 'Invalid method'})}
