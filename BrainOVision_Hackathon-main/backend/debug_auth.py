import os
from dotenv import load_dotenv
import google.auth

load_dotenv()
creds_path = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
print(f"ENV VAR: {creds_path}")

try:
    credentials, project = google.auth.default()
    print(f"Project: {project}")
    print(f"Credentials Type: {type(credentials)}")
    if hasattr(credentials, 'service_account_email'):
        print(f"Email: {credentials.service_account_email}")
    else:
        print("Not a service account (maybe user credentials?)")
except Exception as e:
    print(f"AUTH ERROR: {e}")
