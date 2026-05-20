from pymongo import MongoClient
from pymongo.errors import ServerSelectionTimeoutError
from app.config import get_settings
import logging

logger = logging.getLogger(__name__)

class MongoDB:
    """MongoDB connection handler"""
    client = None
    db = None

    @classmethod
    def connect_db(cls):
        settings = get_settings()
        try:
            cls.client = MongoClient(settings.MONGODB_URL, serverSelectionTimeoutMS=5000)
            cls.client.admin.command('ping')
            cls.db = cls.client[settings.DATABASE_NAME]
            logger.info("✓ Connected to MongoDB successfully")
        except ServerSelectionTimeoutError:
            logger.error("✗ Failed to connect to MongoDB")
            raise

    @classmethod
    def close_db(cls):
        if cls.client:
            cls.client.close()
            logger.info("✓ Disconnected from MongoDB")

    @classmethod
    def get_db(cls):
        return cls.db

def get_database():
    """Dependency for getting database instance"""
    db = MongoDB.get_db()
    if db is None:
        raise Exception("Database not connected")
    return db
