# app/models/user.py

from extensions import bcrypt, db
from models.base_model import BaseModel


class User(BaseModel):
    __tablename__ = "users"

    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(120), nullable=False, unique=True)
    password = db.Column(db.String(128), nullable=False)
    is_admin = db.Column(db.Boolean, default=False, nullable=False)

    # One-to-many: one user can own many places
    places = db.relationship(
        'Place',
        backref='owner',
        lazy=True
    )

    # One-to-many: one user can write many reviews
    reviews = db.relationship(
        'Review',
        backref='user',
        lazy=True
    )

    def __init__(self, first_name, last_name, email, password, is_admin=False):
        super().__init__()
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.hash_password(password)
        self.is_admin = is_admin

    def hash_password(self, password):
        """Hash the password before storing it."""
        self.password = bcrypt.generate_password_hash(password).decode("utf-8")

    def verify_password(self, password):
        """Verify a plaintext password against the stored hash."""
        return bcrypt.check_password_hash(self.password, password)

    def update(self, data):
        payload = dict(data)
        if "password" in payload and payload["password"]:
            self.hash_password(payload.pop("password"))
        super().update(payload)
