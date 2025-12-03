import sys
import json
from unittest.mock import patch
from services.section_service import SectionService
from repositories.section_repository import SectionRepository

# Test with all fields - this is the one that seems to be failing
print("Test: With all fields (detailed)")
with patch.object(SectionRepository, 'create_section') as mock_create:
    new_section = {
        'id': '1', 
        'title': 'Iam Alejandro Fernández', 
        'subtitle': 'Desarrollador Web, Mobile y Cloud',
        'content': 'Desarrollador con experiencia en AWS...',
        'image_url': 'https://example.com/photo.jpg',
        'buttons': [{'text': 'Ver proyectos', 'link': '/proyectos'}]
    }
    mock_create.return_value = new_section
    
    service = SectionService()
    response = service.create_section(new_section)
    
    print(f"Status Code: {response['statusCode']}")
    print(f"Status Code == 201: {response['statusCode'] == 201}")
    print(f"\nBody type: {type(response['body'])}")
    print(f"Body length: {len(response['body'])}")
    print(f"\nFull Body:\n{response['body']}")
    print(f"\nChecking for 'Iam Alejandro Fernández':")
    print(f"  In body: {'Iam Alejandro Fernández' in response['body']}")
    
    # Try to parse the JSON
    try:
        parsed = json.loads(response['body'])
        print(f"\nParsed JSON:")
        print(f"  Type: {type(parsed)}")
        print(f"  Keys: {parsed.keys() if isinstance(parsed, dict) else 'N/A'}")
        print(f"  Title: {parsed.get('title', 'NOT FOUND')}")
    except Exception as e:
        print(f"\nError parsing JSON: {e}")
