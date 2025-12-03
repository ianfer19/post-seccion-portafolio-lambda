import sys
import json
from unittest.mock import patch
from services.section_service import SectionService
from repositories.section_repository import SectionRepository

output = []

# Test with all fields - this is the one that seems to be failing
output.append("Test: With all fields (detailed)")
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
    
    output.append(f"Status Code: {response['statusCode']}")
    output.append(f"Status Code == 201: {response['statusCode'] == 201}")
    output.append(f"\nBody type: {type(response['body'])}")
    output.append(f"Body length: {len(response['body'])}")
    output.append(f"\nFull Body:\n{response['body']}")
    output.append(f"\nChecking for 'Iam Alejandro Fernández':")
    output.append(f"  In body: {'Iam Alejandro Fernández' in response['body']}")
    output.append(f"  Encoded check: {'Iam Alejandro Fern' in response['body']}")
    
    # Check the actual bytes
    output.append(f"\nBody as bytes: {response['body'].encode('utf-8')[:200]}")
    
    # Try to parse the JSON
    try:
        parsed = json.loads(response['body'])
        output.append(f"\nParsed JSON:")
        output.append(f"  Type: {type(parsed)}")
        output.append(f"  Keys: {list(parsed.keys()) if isinstance(parsed, dict) else 'N/A'}")
        output.append(f"  Title: {parsed.get('title', 'NOT FOUND')}")
    except Exception as e:
        output.append(f"\nError parsing JSON: {e}")

# Write to file
with open('debug_output.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(output))

print("Output written to debug_output.txt")
