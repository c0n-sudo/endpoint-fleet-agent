# Referenzkopie des AWS Lambda Handlers - läuft in der Cloud, nicht lokal.
# Quelle der Wahrheit ist der Code in der AWS Lambda Konsole.
# Diese Datei dient nur der Dokumentation/Nachvollziehbarkeit im Repo.

import json
import time
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('endpoint-fleet')

def lambda_handler(event, context):
    try:
        body = json.loads(event.get('body', '{}'))
    except json.JSONDecodeError:
        return _response(400, {'error': 'invalid json'})

    required = ['device_id', 'hostname', 'os']
    missing = [f for f in required if f not in body]
    if missing:
        return _response(400, {'error': f'missing fields: {missing}'})

    item = {
        'device_id': body['device_id'],
        'timestamp': str(int(time.time())),
        'hostname': body['hostname'],
        'os': body['os'],
        'cpu_percent': body.get('cpu_percent'),
        'ram_percent': body.get('ram_percent'),
        'disk_percent': body.get('disk_percent'),
        'uptime_seconds': body.get('uptime_seconds'),
        'pending_updates': body.get('pending_updates'),
    }
    table.put_item(Item=item)
    return _response(200, {'status': 'ok'})


def _response(status_code, body_dict):
    return {
        'statusCode': status_code,
        'headers': {'Content-Type': 'application/json'},
        'body': json.dumps(body_dict)
    }