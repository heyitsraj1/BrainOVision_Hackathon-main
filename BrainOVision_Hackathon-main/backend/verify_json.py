import json
from google.oauth2 import service_account
import os
from dotenv import load_dotenv

load_dotenv()
CREDS_PATH = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")

def verify_json_integrity():
    print(f"Checking {CREDS_PATH}...")
    try:
        with open(CREDS_PATH, 'r') as f:
            data = json.load(f)
        
        print(f"Type: {data.get('type')}")
        print(f"Project ID: {data.get('project_id')}")
        print(f"Client Email: {data.get('client_email')}")
        
        pk = data.get('private_key', '')
        print(f"Private Key Starts with: {pk[:30]}...")
        print(f"Private Key Ends with: {pk[-30:]}...")
        
        # Try parsing it with google-auth
        scopes = ['https://www.googleapis.com/auth/cloud-platform']
        creds = service_account.Credentials.from_service_account_info(data, scopes=scopes)
        print("Credentials object created successfully from info.")
        
    except Exception as e:
        print(f"INTEGRITY ERROR: {e}")

if __name__ == "__main__":
    verify_json_integrity()
