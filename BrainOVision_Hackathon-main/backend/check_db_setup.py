import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()
db_url = os.getenv("POSTGRES_URL") # Not in .env? Using individual vars
user = os.getenv("POSTGRES_USER", "postgres")
password = os.getenv("POSTGRES_PASSWORD", "postgres")
server = os.getenv("POSTGRES_SERVER", "localhost")
port = os.getenv("POSTGRES_PORT", "5432")
db_name = os.getenv("POSTGRES_DB", "aarogya_saathi")

# First connect without database to see if it exists
engine = create_engine(f"postgresql://{user}:{password}@{server}:{port}/postgres")

def check_db():
    print(f"Connecting to {server}...")
    try:
        with engine.connect() as conn:
            # We must use text() for select queries
            result = conn.execute(text(f"SELECT 1 FROM pg_database WHERE datname='{db_name}'"))
            exists = result.scalar() == 1
            print(f"Database {db_name} exists: {exists}")
            return exists
    except Exception as e:
        print(f"DB CHECK ERROR: {e}")
        return False

if __name__ == "__main__":
    check_db()
