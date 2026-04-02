import os
from dotenv import load_dotenv
from google.cloud import dialogflowcx_v3beta1 as dialogflow

load_dotenv()

PROJECT_ID = os.getenv("DIALOGFLOW_PROJECT_ID", "aarogya-saathi-cbkb")
LOCATION   = os.getenv("DIALOGFLOW_LOCATION", "global")
AGENT_ID   = os.getenv("DIALOGFLOW_AGENT_ID", "f6b5db02-7a99-45c7-9ff2-3d5a0739241c")
CREDS      = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")

print(f"Project: {PROJECT_ID}")
print(f"Location: {LOCATION}")
print(f"Agent ID: {AGENT_ID}")
print(f"Credentials Path: {CREDS}")

if CREDS:
    clean_creds = CREDS.strip('\"')
    print(f"File exists: {os.path.exists(clean_creds)}")

def test_df():
    session_id = "test-session"
    session_path = f"projects/{PROJECT_ID}/locations/{LOCATION}/agents/{AGENT_ID}/sessions/{session_id}"
    
    client_options = None
    if LOCATION != "global":
        api_endpoint = f"{LOCATION}-dialogflow.googleapis.com:443"
        client_options = {"api_endpoint": api_endpoint}
    
    try:
        from google.oauth2 import service_account
        credentials = None
        if CREDS:
            credentials = service_account.Credentials.from_service_account_file(CREDS.strip('\"'))
            
        session_client = dialogflow.SessionsClient(
            client_options=client_options,
            credentials=credentials
        )
        text_input = dialogflow.TextInput(text="Hi")
        query_input = dialogflow.QueryInput(text=text_input, language_code="en")
        request = dialogflow.DetectIntentRequest(
            session=session_path, query_input=query_input
        )
        print("Sending request...")
        response = session_client.detect_intent(request=request)
        print("Response received!")
        for message in response.query_result.response_messages:
            if message.text:
                print(f"Reply: {message.text.text[0]}")
    except Exception as e:
        print(f"ERROR: {e}")

if __name__ == "__main__":
    test_df()
