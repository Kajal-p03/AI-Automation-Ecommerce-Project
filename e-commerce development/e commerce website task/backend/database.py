from motor.motor_asyncio import AsyncIOMotorClient

MONGO_DETAILS = "mongodb://localhost:27017"  # Local MongoDB URL

client = AsyncIOMotorClient(MONGO_DETAILS)
database = client.ecommerce_db
user_collection = database.get_collection("users")
