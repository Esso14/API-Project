from motor.motor_asyncio import AsyncIOMotorClient
from odmantic import AIOEngine
from pydantic import Field, SecretStr
#from pydantic.types import SecretStr
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    SECRET_KEY: SecretStr = Field(...)
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    #ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=30)

    MONGO_DETAILS: str = "mongodb://localhost:27017"
    #MONGO_DETAILS: str = Field(default="mongodb://localhost:27017")
    MONGO_DB_NAME: str = "MyTutorium_DB"
    #MONGO_DB_NAME: str = Field(default="MyTutorium_DB")

    class Config:
        env_file = ".env"
        extra = "ignore"

SETTINGS = Settings()

client = AsyncIOMotorClient(SETTINGS.MONGO_DETAILS)
engine = AIOEngine(client=client, database=SETTINGS.MONGO_DB_NAME)