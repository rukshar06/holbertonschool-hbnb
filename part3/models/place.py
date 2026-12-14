#!/usr/bin/python3
"""Place class for HBnB."""

from extensions import db
from models.base_model import BaseModel


place_amenity = db.Table(
    'place_amenity',
    db.Column('place_id', db.String(36),
              db.ForeignKey('places.id'), primary_key=True),
    db.Column('amenity_id', db.String(36),
              db.ForeignKey('amenities.id'), primary_key=True)
)


class Place(BaseModel):
    """Map Place entity to SQLAlchemy."""

    __tablename__ = 'places'

    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(1024), nullable=False, default="")
    price = db.Column(db.Float, nullable=False)
    latitude = db.Column(db.Float, nullable=False)
    longitude = db.Column(db.Float, nullable=False)

    user_id = db.Column(
        db.String(36),
        db.ForeignKey('users.id'),
        nullable=False
    )

    reviews = db.relationship(
        'Review',
        backref='place',
        lazy=True
    )

    amenities = db.relationship(
        'Amenity',
        secondary=place_amenity,
        lazy='subquery',
        backref=db.backref('places', lazy=True)
    )

    def __init__(self, title, description="", price=0.0, latitude=0.0,
                 longitude=0.0, **kwargs):
        super().__init__(**kwargs)

        if type(title) is not str or not title.strip():
            raise ValueError("Title is required")
        if len(title) > 100:
            raise ValueError("Title is too long")

        if type(description) is not str:
            raise TypeError("Description must be a string")

        if type(price) is not int and type(price) is not float:
            raise TypeError("Price must be a number")
        if price < 0:
            raise ValueError("Price cannot be negative")

        if type(latitude) is not int and type(latitude) is not float:
            raise TypeError("Latitude must be a number")
        if latitude < -90 or latitude > 90:
            raise ValueError("Invalid latitude")

        if type(longitude) is not int and type(longitude) is not float:
            raise TypeError("Longitude must be a number")
        if longitude < -180 or longitude > 180:
            raise ValueError("Invalid longitude")

        self.title = title
        self.description = description
        self.price = float(price)
        self.latitude = float(latitude)
        self.longitude = float(longitude)

    def update(self, place_data):
        """Update place information."""
        if 'title' in place_data:
            title = place_data['title']
            if type(title) is not str or not title.strip():
                raise ValueError("Title is required")
            if len(title) > 100:
                raise ValueError("Title is too long")
            self.title = title

        if 'description' in place_data:
            description = place_data['description']
            if type(description) is not str:
                raise TypeError("Description must be a string")
            self.description = description

        if 'price' in place_data:
            price = place_data['price']
            if type(price) is not int and type(price) is not float:
                raise TypeError("Price must be a number")
            if price < 0:
                raise ValueError("Price cannot be negative")
            self.price = float(price)

        if 'latitude' in place_data:
            latitude = place_data['latitude']
            if type(latitude) is not int and type(latitude) is not float:
                raise TypeError("Latitude must be a number")
            if latitude < -90 or latitude > 90:
                raise ValueError("Invalid latitude")
            self.latitude = float(latitude)

        if 'longitude' in place_data:
            longitude = place_data['longitude']
            if type(longitude) is not int and type(longitude) is not float:
                raise TypeError("Longitude must be a number")
            if longitude < -180 or longitude > 180:
                raise ValueError("Invalid longitude")
            self.longitude = float(longitude)

        self.save()
