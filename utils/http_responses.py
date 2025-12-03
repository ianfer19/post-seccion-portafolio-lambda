import json

def build_response(status_code, body=None):
    response = {
        'statusCode': status_code,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*'
        }
    }
    if body is not None:
        response['body'] = json.dumps(body, ensure_ascii=False)
    return response

def success(body):
    return build_response(200, body)

def created(body):
    return build_response(201, body)

def bad_request(message):
    return build_response(400, {'message': message})

def not_found(message):
    return build_response(404, {'message': message})

def server_error(message):
    return build_response(500, {'message': message})
