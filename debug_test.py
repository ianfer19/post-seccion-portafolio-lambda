import sys
import json
from unittest.mock import patch
from services.section_service import SectionService
from repositories.section_repository import SectionRepository

# Test 1: Create section success
print("Test 1: Create section success")
with patch.object(SectionRepository, 'create_section') as mock_create:
    new_section = {'title': 'New Section', 'content': 'Content'}
    mock_create.return_value = new_section
    
    service = SectionService()
    response = service.create_section(new_section)
    
    print(f"Status Code: {response['statusCode']}")
    print(f"Body: {response['body']}")
    print(f"Expected: 201, Got: {response['statusCode']}")
    print(f"Pass: {response['statusCode'] == 201}")
    print()

# Test 2: Missing title
print("Test 2: Missing title")
service = SectionService()
response = service.create_section({'content': 'Missing Title'})
print(f"Status Code: {response['statusCode']}")
print(f"Body: {response['body']}")
print(f"Expected: 400, Got: {response['statusCode']}")
print(f"Pass: {response['statusCode'] == 400}")
print()

# Test 3: Error handling
print("Test 3: Error handling")
with patch.object(SectionRepository, 'create_section') as mock_create:
    mock_create.side_effect = Exception("DynamoDB Error")
    
    service = SectionService()
    response = service.create_section({'title': 'Test'})
    
    print(f"Status Code: {response['statusCode']}")
    print(f"Body: {response['body']}")
    print(f"Expected: 500, Got: {response['statusCode']}")
    print(f"Pass: {response['statusCode'] == 500}")
    print()

# Test 4: With all fields
print("Test 4: With all fields")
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
    print(f"Body type: {type(response['body'])}")
    print(f"Body: {response['body'][:100]}...")
    print(f"Expected: 201, Got: {response['statusCode']}")
    print(f"'Iam Alejandro Fernández' in body: {'Iam Alejandro Fernández' in response['body']}")
    print(f"Pass: {response['statusCode'] == 201 and 'Iam Alejandro Fernández' in response['body']}")
