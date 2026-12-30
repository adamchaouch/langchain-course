from dotenv import load_dotenv
from langsmith import Client

load_dotenv()

client = Client()
print("Adresse :", client.api_url)
print("Projets :", [p.name for p in client.list_projects(limit=5)])