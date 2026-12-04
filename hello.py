import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.environ.get("API_KEY")
database_url = os.environ.get("DATABASE_URL")
debug = os.environ.get("DEBUG", "False") == "True"

print(api_key, database_url, debug)