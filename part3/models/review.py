#!/usr/bin/python3
"""Review class for HBnB."""

from extensions import db
from models.base_model import BaseModel


class Review(BaseModel):
    """Map Review entity to SQLAlchemy."""

    __tablename__ = 'reviews'

    text = db.Column(db.String(1024), nullable=False)
    rating = db.Column(db.Integer, nullable=False)

    user_id = db.Column(
        db.String(36),
        db.ForeignKey('users.id'),
        nullable=False
    )

    place_id = db.Column(
        db.String(36),
        db.ForeignKey('places.id'),
        nullable=False
    )

    def __init__(self, text, rating, **kwargs):
        super().__init__(**kwargs)

        if type(text) is not str or not text.strip():
            raise ValueError("Text is required")

        if type(rating) is not int or isinstance(rating, bool):
            raise TypeError("Rating must be an integer")

        if rating < 1 or rating > 5:
            raise ValueError("Rating must be between 1 and 5")

        self.text = text
        self.rating = rating

    def update(self, review_data):
        """Update review information."""
        if 'text' in review_data:
            text = review_data['text']
            if type(text) is not str or not text.strip():
                raise ValueError("Text is required")
            self.text = text

        if 'rating' in review_data:
            rating = review_data['rating']
            if type(rating) is not int or isinstance(rating, bool):
                raise TypeError("Rating must be an integer")
            if rating < 1 or rating > 5:
                raise ValueError("Rating must be between 1 and 5")
            self.rating = rating

        self.save()
