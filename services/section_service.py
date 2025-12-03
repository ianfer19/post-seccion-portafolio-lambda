from repositories.section_repository import SectionRepository
from utils.http_responses import created, bad_request, server_error
import uuid

class SectionService:
    def __init__(self):
        self.repository = SectionRepository()

    def create_section(self, data):
        if not data or 'title' not in data:
            return bad_request("Title is required")
        
        # Generate ID if not present
        if 'id' not in data:
            data['id'] = str(uuid.uuid4())
            
        try:
            new_section = self.repository.create_section(data)
            return created(new_section)
        except Exception as e:
            return server_error(str(e))
