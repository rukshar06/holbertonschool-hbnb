#!/usr/bin/python3
"""PlaceRepository for HBnB."""

from models.place import Place
from persistence.sqlalchemy_repository import SQLAlchemyRepository


class PlaceRepository(SQLAlchemyRepository):
    """Repository for Place database operations."""

    def __init__(self):
        super().__init__(Place)
