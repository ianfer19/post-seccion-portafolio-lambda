import json
from services.section_service import SectionService
from utils.http_responses import bad_request, server_error

def lambda_handler(event, context):
    print("--- LAMBDA HANDLER STARTED ---")
    print(f"Context: {context}")
    try:
        print("EVENT RECEIVED:", json.dumps(event))
        http_method = event.get('httpMethod')
        # Support for API Gateway HTTP API (v2)
        if not http_method and 'requestContext' in event:
            http = event['requestContext'].get('http')
            if http:
                http_method = http.get('method')
        
        if http_method == 'POST':
            service = SectionService()
            body = json.loads(event.get('body', '{}'))
            print("BODY PARSED:", body)
            print(f"BODY TYPE: {type(body)}")
            response = service.create_section(body)
            print("SERVICE RESPONSE:", response)
            return response
        else:
            print(f"METHOD NOT SUPPORTED: {http_method}")
            return bad_request(f"Unsupported method: {http_method}")

    except Exception as e:
        print("LAMBDA ERROR:", str(e))
        return server_error(str(e))

