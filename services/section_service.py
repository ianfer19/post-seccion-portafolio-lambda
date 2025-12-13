from repositories.section_repository import SectionRepository
from utils.http_responses import created, bad_request, server_error
import uuid

class SectionService:
    def __init__(self):
        self.repository = SectionRepository()

    def create_section(self, data):
        print(f"SERVICE: create_section called with data type: {type(data)}")
        print("SERVICE RECEIVED DATA:", data)
        if not data or 'title' not in data:
            print("VALIDATION ERROR: Title is required")
            return bad_request("Title is required")
        
        if 'section' not in data:
            print("VALIDATION ERROR: Section is required")
            return bad_request("Section is required")
        
        # Generate ID if not present or empty
        if 'id' not in data or not data['id']:
            data['id'] = str(uuid.uuid4())
            print(f"SERVICE: Generated new ID: {data['id']}")
        else:
            print(f"SERVICE: ID already present: {data['id']}")
            
        try:
            print("SERVICE: Calling repository...")
            new_section = self.repository.create_section(data)
            print("SERVICE: Repository returned:", new_section)
            return created(new_section)
        except Exception as e:
            print("SERVICE ERROR:", str(e))
            return server_error(str(e))
