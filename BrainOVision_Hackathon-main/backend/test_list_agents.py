import os
from dotenv import load_dotenv
from google.cloud import dialogflowcx_v3beta1 as dialogflow
from google.oauth2 import service_account

load_dotenv()
PROJECT_ID = os.getenv("DIALOGFLOW_PROJECT_ID", "aarogya-saathi-cbkb")
LOCATION   = os.getenv("DIALOGFLOW_LOCATION", "global")
CREDS_PATH = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")

def list_agents():
    # Add explicit scopes to the service account credentials
    scopes = [
        'https://www.googleapis.com/auth/cloud-platform',
        'https://www.googleapis.com/auth/dialogflow'
    ]
    credentials = service_account.Credentials.from_service_account_file(
        CREDS_PATH, 
        scopes=scopes
    )
    client = dialogflow.AgentsClient(
        credentials=credentials,
        client_options={"api_endpoint": f"{LOCATION}-dialogflow.googleapis.com:443"} if LOCATION != "global" else None
    )
    parent = f"projects/{PROJECT_ID}/locations/{LOCATION}"
    print(f"Listing agents in {parent}...")
    try:
        response = client.list_agents(request={"parent": parent})
        for agent in response:
            print(f" - Found Agent: {agent.display_name} (ID: {agent.name})")
    except Exception as e:
        print(f"LIST ERROR: {e}")

if __name__ == "__main__":
    list_agents()
