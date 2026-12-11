#!/usr/bin/python3
"""Place API endpoints."""

from flask_restx import Namespace, Resource, fields
from flask_jwt_extended import jwt_required, get_jwt_identity
from services import facade

api = Namespace('places', description='Place operations')


# Input model for creating a place
place_model = api.model('Place', {
    'title': fields.String(required=True, description='Title of the place'),
    'description': fields.String(description='Description of the place'),
    'price': fields.Float(required=True, description='Price per night'),
    'latitude': fields.Float(required=True, description='Latitude of the place'),
    'longitude': fields.Float(required=True, description='Longitude of the place'),
    'amenities': fields.List(
        fields.String,
        required=True,
        description='List of amenity IDs'
    )
})


# Input model for updating a place
place_update_model = api.model('PlaceUpdate', {
    'title': fields.String(description='Title of the place'),
    'description': fields.String(description='Description of the place'),
    'price': fields.Float(description='Price per night'),
    'latitude': fields.Float(description='Latitude of the place'),
    'longitude': fields.Float(description='Longitude of the place'),
    'amenities': fields.List(
        fields.String,
        description='List of amenity IDs'
    )
})


def place_to_dict(place):
    """Convert a place object into a dictionary."""

    return {
        'id': place.id,
        'title': place.title,
        'description': place.description,
        'price': place.price,
        'latitude': place.latitude,
        'longitude': place.longitude
    }


@api.route('/')
class PlaceList(Resource):

    @jwt_required()
    @api.expect(place_model, validate=True)
    @api.response(201, 'Place successfully created')
    @api.response(400, 'Invalid input data')
    def post(self):
        """Register a new place."""

        current_user = get_jwt_identity()
        place_data = api.payload.copy()

        # Set the authenticated user as the owner
        place_data['owner_id'] = current_user

        try:
            place = facade.create_place(place_data)
        except (ValueError, TypeError, KeyError) as error:
            return {'error': str(error)}, 400

        return place_to_dict(place), 201

    @api.response(200, 'List of places retrieved successfully')
    def get(self):
        """Retrieve a list of all places."""

        places = facade.get_all_places()

        return [
            place_to_dict(place)
            for place in places
        ], 200


@api.route('/<place_id>')
class PlaceResource(Resource):

    @api.response(200, 'Place details retrieved successfully')
    @api.response(404, 'Place not found')
    def get(self, place_id):
        """Get place details by ID."""

        place = facade.get_place(place_id)

        if not place:
            return {'error': 'Place not found'}, 404

        return place_to_dict(place), 200

    @jwt_required()
    @api.expect(place_update_model, validate=True)
    @api.response(200, 'Place updated successfully')
    @api.response(403, 'Unauthorized action')
    @api.response(404, 'Place not found')
    def put(self, place_id):
        """Update a place's information."""

        current_user = get_jwt_identity()

        place = facade.get_place(place_id)

        if not place:
            return {'error': 'Place not found'}, 404

        # Ownership cannot be checked until relationships are implemented
        return {
            'error': 'Place ownership cannot be verified yet.'
        }, 501


@api.route('/<place_id>/reviews')
class PlaceReviewList(Resource):

    @api.response(200, 'List of reviews for the place retrieved successfully')
    @api.response(404, 'Place not found')
    def get(self, place_id):
        """Get all reviews for a specific place."""

        place = facade.get_place(place_id)

        if not place:
            return {'error': 'Place not found'}, 404

        # Place-to-review relationship is added in a later task
        return [], 200
