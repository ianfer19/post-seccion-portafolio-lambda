import json
from services.section_service import SectionService
from utils.http_responses import bad_request, server_error

def lambda_handler(event, context):
    try:
        print("EVENT RECEIVED:", json.dumps(event))
        http_method = event.get('httpMethod')
        
        if http_method == 'POST':
            service = SectionService()
            body = json.loads(event.get('body', '{}'))
            print("BODY PARSED:", body)
            return service.create_section(body)
        else:
            return bad_request(f"Unsupported method: {http_method}")

    except Exception as e:
        print("LAMBDA ERROR:", str(e))
        return server_error(str(e))

