import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI")
MONGODB_DB = os.getenv("MONGODB_DB", "universidade_nosql")

client = MongoClient(MONGODB_URI)
db = client[MONGODB_DB]

if __name__ == "__main__":
    client.admin.command("ping")
    print("Ligação feita com sucesso ao MongoDB!")
