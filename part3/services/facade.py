#!/usr/bin/python3
"""Define the HBnB Facade."""

from persistence.user_repository import UserRepository
from persistence.amenity_repository import AmenityRepository
from persistence.place_repository import PlaceRepository
from persistence.review_repository import ReviewRepository
from models.user import User
from models.amenity import Amenity
from models.place import Place
from models.review import Review


class HBnBFacade:
    """Facade for managing HBnB operations."""

    def __init__(self):
        self.user_repo = UserRepository()
        self.amenity_repo = AmenityRepository()
        self.place_repo = PlaceRepository()
        self.review_repo = ReviewRepository()

    # USER METHODS

    def create_user(self, user_data):
        user = User(
            first_name=user_data["first_name"],
            last_name=user_data["last_name"],
            email=user_data["email"],
            password=user_data["password"],
            is_admin=user_data.get("is_admin", False)
        )

        self.user_repo.add(user)
        return user

    def get_user(self, user_id):
        return self.user_repo.get(user_id)

    def update_user(self, user_id, user_data):
        user = self.user_repo.get(user_id)

        if not user:
            return None

        user.update(user_data)
        return user

    def get_user_by_email(self, email):
        return self.user_repo.get_user_by_email(email)

    def get_all_users(self):
        return self.user_repo.get_all()

    # AMENITY METHODS

    def create_amenity(self, amenity_data):
        amenity = Amenity(name=amenity_data["name"])
        self.amenity_repo.add(amenity)
        return amenity

    def get_amenity(self, amenity_id):
        return self.amenity_repo.get(amenity_id)

    def get_all_amenities(self):
        return self.amenity_repo.get_all()

    def update_amenity(self, amenity_id, amenity_data):
        amenity = self.amenity_repo.get(amenity_id)

        if not amenity:
            return None

        amenity.update(amenity_data)
        return amenity

    # PLACE METHODS

    def create_place(self, place_data):
        place_data = place_data.copy()

        owner_id = place_data.pop("owner_id", None)
        amenity_ids = place_data.pop("amenities", [])

        # Check that the owner exists
        if not owner_id or not self.user_repo.get(owner_id):
            raise ValueError("Owner not found")

        # Check that every amenity exists
        for amenity_id in amenity_ids:
            if not self.amenity_repo.get(amenity_id):
                raise ValueError("Amenity not found")

        # Only save the Place's own attributes
        place = Place(
            title=place_data["title"],
            description=place_data.get("description", ""),
            price=place_data["price"],
            latitude=place_data["latitude"],
            longitude=place_data["longitude"]
        )

        self.place_repo.add(place)
        return place

    def get_place(self, place_id):
        return self.place_repo.get(place_id)

    def get_all_places(self):
        return self.place_repo.get_all()

    def update_place(self, place_id, place_data):
        place = self.place_repo.get(place_id)

        if not place:
            return None

        place_data = place_data.copy()

        owner_id = place_data.pop("owner_id", None)
        amenity_ids = place_data.pop("amenities", None)

        if owner_id and not self.user_repo.get(owner_id):
            raise ValueError("Owner not found")

        if amenity_ids is not None:
            for amenity_id in amenity_ids:
                if not self.amenity_repo.get(amenity_id):
                    raise ValueError("Amenity not found")

        place.update(place_data)
        return place

    # REVIEW METHODS

    def create_review(self, review_data):
        review_data = review_data.copy()

        user_id = review_data.pop("user_id", None)
        place_id = review_data.pop("place_id", None)

        # Check that the user exists
        if not user_id or not self.user_repo.get(user_id):
            raise ValueError("User not found")

        # Check that the place exists
        if not place_id or not self.place_repo.get(place_id):
            raise ValueError("Place not found")

        # Only save the Review's own attributes
        review = Review(
            text=review_data["text"],
            rating=review_data["rating"]
        )

        self.review_repo.add(review)
        return review

    def get_review(self, review_id):
        return self.review_repo.get(review_id)

    def get_all_reviews(self):
        return self.review_repo.get_all()

    def get_reviews_by_place(self, place_id):
        # Place-to-review relationship is added in a later task
        return []

    def update_review(self, review_id, review_data):
        review = self.review_repo.get(review_id)

        if not review:
            return None

        review_data = review_data.copy()
        review_data.pop("user_id", None)
        review_data.pop("place_id", None)

        review.update(review_data)
        return review

    def delete_review(self, review_id):
        review = self.review_repo.get(review_id)

        if not review:
            return False

        self.review_repo.delete(review_id)
        return True
