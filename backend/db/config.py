from pymongo import AsyncMongoClient
from pymongo.asynchronous.collection import AsyncCollection
from pymongo.asynchronous.database import AsyncDatabase

client: AsyncMongoClient = AsyncMongoClient("mongodb://localhost:27017")

db: AsyncDatabase = client.get_database("job_db")

coll: AsyncCollection = db.get_collection("job_data")
