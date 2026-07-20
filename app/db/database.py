from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
import os
from pymongo import MongoClient


load_dotenv()

uri = os.getenv("uri")

client = MongoClient(uri)

db = client["student_portal"]

students_collection = db["students"]
courses_collection = db["courses"]
role_base_registration=db["registration"]

print("URI:", uri)
print("Collection:", students_collection)

































# from sqlalchemy import create_engine
# from sqlalchemy.orm import sessionmaker, declarative_base
# from dotenv import load_dotenv
# import os

# load_dotenv()

# DATABASE_URL = os.getenv("DATABASE_URL")

# engine = create_engine(DATABASE_URL)
# SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# Base = declarative_base()

# # Dependency — this is FastAPI's dependency injection pattern
# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()