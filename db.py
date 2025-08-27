from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

# when connecting to an existing database example "ATLAS"
mongo_client = MongoClient(os.getenv("MONGO_URI"))

# Accessing a database in a mongo database
task_manager_db = mongo_client["task_manager_db"]

# pick a collection to operate on
tasks =task_manager_db["tasks"]