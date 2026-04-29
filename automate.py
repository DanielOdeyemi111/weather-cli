import requests
import os
from dotenv import load_dotenv


load_dotenv()
api_key = os.getenv("OPENWEATHERAPI_KEY")

print(f"Your API_KEY is {api_key}")
print(os.path.exists(".env"))
