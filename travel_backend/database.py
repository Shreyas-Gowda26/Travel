from pymongo import MongoClient
MONGO_URL = "mongodb://localhost:27017/"
client = MongoClient(MONGO_URL)

db = client["travel_db"]
bus_stands_collection = db["bus_stands"]

