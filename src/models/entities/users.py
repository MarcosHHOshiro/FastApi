from src.models.settings.metadata import metaData
from sqlalchemy import Column, Integer, String, Table

Users = Table(
    "users",
    metaData,
    Column("id", Integer, primary_key=True),
    Column("user_name", String(255), nullable=True),
    Column("age", Integer, nullable=True),
    Column("uf", String(255), nullable=True)
)
