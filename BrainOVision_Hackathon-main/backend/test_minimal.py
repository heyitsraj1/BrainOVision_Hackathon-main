import os
from dotenv import load_dotenv
load_dotenv()
creds = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
print(f"CREDS TYPE: {type(creds)}")
print(f"CREDS VALUE: {repr(creds)}")
if creds:
    path = creds.strip('\"')
    print(f"STRIPPED: {repr(path)}")
    print(f"EXISTS: {os.path.exists(path)}")
