#!/usr/bin/python3
"""Protected API endpoint."""

from flask_restx import Namespace, Resource
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt


api = Namespace('protected', description='Protected operations')


@api.route('/')
class ProtectedResource(Resource):
    @jwt_required()
    def get(self):
        """Get protected information using a valid JWT."""

        current_user = get_jwt_identity()
        claims = get_jwt()

        return {
            'message': f'Hello, user {current_user}',
            'is_admin': claims.get('is_admin', False)
        }, 200