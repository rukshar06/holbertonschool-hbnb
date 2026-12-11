#!/usr/bin/python3
"""Amenity class for HBnB."""

from extensions import db
from models.base_model import BaseModel


class Amenity(BaseModel):
    """Map Amenity entity to SQLAlchemy."""

    __tablename__ = 'amenities'

    name = db.Column(db.String(50), nullable=False)

    def __init__(self, name, **kwargs):
        super().__init__(**kwargs)

        if type(name) is not str or not name.strip():
            raise ValueError("Name is required")

        if len(name) > 50:
            raise ValueError("Name is too long")

        self.name = name

    def update(self, amenity_data):
        """Update amenity information."""

        if 'name' in amenity_data:
            name = amenity_data['name']

            if type(name) is not str or not name.strip():
                raise ValueError("Name is required")

            if len(name) > 50:
                raise ValueError("Name is too long")

            self.name = name
