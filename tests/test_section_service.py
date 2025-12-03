import unittest
from unittest.mock import patch
from services.section_service import SectionService
from repositories.section_repository import SectionRepository

class TestSectionService(unittest.TestCase):

    def setUp(self):
        self.mock_items = [
            {
                'id': '1', 
                'title': 'Iam Alejandro Fernández', 
                'subtitle': 'Desarrollador Web, Mobile y Cloud',
                'content': 'Desarrollador con experiencia en AWS...',
                'image_url': 'https://example.com/photo.jpg',
                'buttons': [{'text': 'Ver proyectos', 'link': '/proyectos'}]
            },
            {
                'id': '2', 
                'title': 'Skills', 
                'content': 'Node.js, Python, Java...'
            }
        ]

    @patch.object(SectionRepository, 'create_section')
    def test_create_section_success(self, mock_create_section):
        new_section = {
            'title': 'New Section',
            'content': 'Content'
        }
        mock_create_section.return_value = new_section
        
        service = SectionService()
        response = service.create_section(new_section)
        
        self.assertEqual(response['statusCode'], 201)
        self.assertIn('New Section', response['body'])

    @patch.object(SectionRepository, 'create_section')
    def test_create_section_with_all_fields(self, mock_create_section):
        new_section = self.mock_items[0]
        mock_create_section.return_value = new_section
        
        service = SectionService()
        response = service.create_section(new_section)
        
        self.assertEqual(response['statusCode'], 201)
        self.assertIn('Iam Alejandro Fernández', response['body'])

    def test_create_section_missing_title(self):
        service = SectionService()
        response = service.create_section({'content': 'Missing Title'})
        
        self.assertEqual(response['statusCode'], 400)
        self.assertIn('Title is required', response['body'])

    @patch.object(SectionRepository, 'create_section')
    def test_create_section_error(self, mock_create_section):
        mock_create_section.side_effect = Exception("DynamoDB Error")
        
        service = SectionService()
        response = service.create_section({'title': 'Test'})
        
        self.assertEqual(response['statusCode'], 500)
        self.assertIn('DynamoDB Error', response['body'])

if __name__ == '__main__':
    unittest.main()
