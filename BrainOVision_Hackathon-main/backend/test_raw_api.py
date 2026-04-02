import os
import requests
from dotenv import load_dotenv
from google.oauth2 import service_account
from google.auth.transport.requests import Request

load_dotenv()
PROJECT_ID = os.getenv("DIALOGFLOW_PROJECT_ID", "aarogya-saathi-cbkb")
LOCATION   = os.getenv("DIALOGFLOW_LOCATION", "global")
CREDS_PATH = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")

def test_raw_api():
    print(f"Testing project {PROJECT_ID} at {LOCATION}...")
    scopes = ['https://www.googleapis.com/auth/cloud-platform']
    credentials = service_account.Credentials.from_service_account_file(CREDS_PATH, scopes=scopes)
    
    print("Refreshing token...")
    credentials.refresh(Request())
    token = credentials.token
    print(f"Token acquired: {token[:10]}...")

    url = f"https://{LOCATION}-dialogflow.googleapis.com/v3/projects/{PROJECT_ID}/locations/{LOCATION}/agents"
    if LOCATION == "global":
        url = f"https://dialogflow.googleapis.com/v3/projects/{PROJECT_ID}/locations/global/agents"
    
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    print(f"GET {url}")
    r = requests.get(url, headers=headers)
    print(f"Status: {r.status_code}")
    print(f"Response: {r.text}")

if __name__ == "__main__":
    test_raw_api()
