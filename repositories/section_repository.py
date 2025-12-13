import boto3
import os
from botocore.exceptions import ClientError

class SectionRepository:
    def __init__(self):
        self.dynamodb = boto3.resource('dynamodb')
        self.table_name = os.environ.get('SECTIONS_TABLE', 'iam-portafolio-sections-pdn')
        self.table = self.dynamodb.Table(self.table_name)

    def create_section(self, section_data):
        try:
            print(f"SAVING TO TABLE {self.table_name}: {section_data}")
            self.table.put_item(Item=section_data)
            print("SAVE SUCCESSFUL")
            return section_data
        except ClientError as e:
            print(f"Error creating section: {e}")
            raise e
