import boto3
import os
from botocore.exceptions import ClientError

class SectionRepository:
    def __init__(self):
        self.dynamodb = boto3.resource('dynamodb')
        self.table_name = os.environ.get('SECTIONS_TABLE', 'iam-portafolio-sections-pdn')
        print(f"REPOSITORY INIT: Table Name resolved to: {self.table_name}")
        self.table = self.dynamodb.Table(self.table_name)
        print(f"REPOSITORY INIT: Table object created: {self.table}")

    def create_section(self, section_data):
        print(f"REPOSITORY: create_section called")
        try:
            print(f"SAVING TO TABLE {self.table_name}: {section_data}")
            response = self.table.put_item(Item=section_data)
            print(f"DYNAMODB RESPONSE: {response}")
            print("SAVE SUCCESSFUL")
            return section_data
        except ClientError as e:
            print(f"Error creating section: {e}")
            raise e
