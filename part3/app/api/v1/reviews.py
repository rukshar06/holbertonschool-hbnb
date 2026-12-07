#!/usr/bin/python3
"""Review API endpoints."""

from flask_restx import Namespace, Resource, fields
from flask_jwt_extended import jwt_required, get_jwt_identity
from services import facade

api = Namespace('reviews', description='Review operations')

# Model for creating a review
review_model = api.model('Review', {
    'text': fields.String(required=True, description='Text of the review'),
    'rating': fields.Integer(required=True, description='Rating (1-5)'),
    'place_id': fields.String(required=True, description='ID of the place')
})

# Model for updating a review
review_update_model = api.model('ReviewUpdate', {
    'text': fields.String(description='Text of the review'),
    'rating': fields.Integer(description='Rating (1-5)')
})


def review_to_dict(review):
    """Convert a review into a dictionary."""

    return {
        'id': review.id,
        'text': review.text,
        'rating': review.rating,
        'user_id': review.user.id,
        'place_id': review.place.id
    }


@api.route('/')
class ReviewList(Resource):

    @jwt_required()
    @api.expect(review_model, validate=True)
    @api.response(201, 'Review successfully created')
    @api.response(400, 'Invalid input data')
    def post(self):
        """Register a new review."""

        current_user = get_jwt_identity()
        review_data = api.payload

        place = facade.get_place(review_data['place_id'])

        if not place:
            return {'error': 'Place not found'}, 404

        if place.owner.id == current_user:
            return {
                'error': 'You cannot review your own place.'
            }, 400

        reviews = facade.get_all_reviews()

        for review in reviews:
            if (review.user.id == current_user and
                    review.place.id == review_data['place_id']):
                return {
                    'error': 'You have already reviewed this place.'
                }, 400

        review_data['user_id'] = current_user

        try:
            review = facade.create_review(review_data)
        except (ValueError, TypeError, KeyError) as error:
            return {'error': str(error)}, 400

        return review_to_dict(review), 201

    @api.response(200, 'List of reviews retrieved successfully')
    def get(self):
        """Retrieve a list of all reviews."""

        reviews = facade.get_all_reviews()

        return [review_to_dict(review) for review in reviews], 200


@api.route('/<review_id>')
class ReviewResource(Resource):

    @api.response(200, 'Review details retrieved successfully')
    @api.response(404, 'Review not found')
    def get(self, review_id):
        """Get review details by ID."""

        review = facade.get_review(review_id)

        if not review:
            return {'error': 'Review not found'}, 404

        return review_to_dict(review), 200

    @jwt_required()
    @api.expect(review_update_model, validate=True)
    @api.response(200, 'Review updated successfully')
    @api.response(403, 'Unauthorized action')
    @api.response(404, 'Review not found')
    @api.response(400, 'Invalid input data')
    def put(self, review_id):
        """Update a review."""

        current_user = get_jwt_identity()
        review = facade.get_review(review_id)

        if not review:
            return {'error': 'Review not found'}, 404

        if review.user.id != current_user:
            return {'error': 'Unauthorized action'}, 403

        review_data = api.payload

        try:
            review = facade.update_review(review_id, review_data)
        except (ValueError, TypeError) as error:
            return {'error': str(error)}, 400

        return {'message': 'Review updated successfully'}, 200

    @jwt_required()
    @api.response(200, 'Review deleted successfully')
    @api.response(403, 'Unauthorized action')
    @api.response(404, 'Review not found')
    def delete(self, review_id):
        """Delete a review."""

        current_user = get_jwt_identity()
        review = facade.get_review(review_id)

        if not review:
            return {'error': 'Review not found'}, 404

        if review.user.id != current_user:
            return {'error': 'Unauthorized action'}, 403

        facade.delete_review(review_id)

        return {'message': 'Review deleted successfully'}, 200
