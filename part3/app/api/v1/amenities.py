#!/usr/bin/python3
"""Amenity API endpoints."""

from flask_restx import Namespace, Resource, fields
from flask_jwt_extended import jwt_required, get_jwt
from services import facade

api = Namespace('amenities', description='Amenity operations')

amenity_model = api.model('Amenity', {
    'name': fields.String(
        required=True,
        description='Name of the amenity'
    )
})


@api.route('/')
class AmenityList(Resource):

    @jwt_required()
    @api.expect(amenity_model, validate=True)
    def post(self):
        """Create an amenity. Admin only."""

        claims = get_jwt()

        if not claims.get('is_admin', False):
            return {'error': 'Admin privileges required'}, 403

        amenity_data = api.payload

        try:
            amenity = facade.create_amenity(amenity_data)
        except ValueError as error:
            return {'error': str(error)}, 400

        return {
            'id': amenity.id,
            'name': amenity.name
        }, 201

    def get(self):
        """Retrieve all amenities."""

        amenities = facade.get_all_amenities()

        return [
            {
                'id': amenity.id,
                'name': amenity.name
            }
            for amenity in amenities
        ], 200


@api.route('/<amenity_id>')
class AmenityResource(Resource):

    def get(self, amenity_id):
        """Get an amenity by ID."""

        amenity = facade.get_amenity(amenity_id)

        if not amenity:
            return {'error': 'Amenity not found'}, 404

        return {
            'id': amenity.id,
            'name': amenity.name
        }, 200

    @jwt_required()
    @api.expect(amenity_model, validate=True)
    def put(self, amenity_id):
        """Update an amenity. Admin only."""

        claims = get_jwt()

        if not claims.get('is_admin', False):
            return {'error': 'Admin privileges required'}, 403

        amenity = facade.get_amenity(amenity_id)

        if not amenity:
            return {'error': 'Amenity not found'}, 404

        amenity_data = api.payload

        try:
            facade.update_amenity(amenity_id, amenity_data)
        except ValueError as error:
            return {'error': str(error)}, 400

        return {
            'id': amenity.id,
            'name': amenity.name
        }, 200
