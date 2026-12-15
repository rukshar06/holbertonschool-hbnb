
-- Insert administrator
INSERT INTO users (
    id,
    first_name,
    last_name,
    email,
    password,
    is_admin
)
VALUES (
    '36c9050e-ddd3-4c3b-9731-9f487208bbc1',
    'Admin',
    'HBnB',
    'admin@hbnb.io',
    '$2b$12$3.60B7KSvaekYg9PGCtK8uT.vqpAZ/gNAY5lpEfYjhADhSxhCDyZW',
    TRUE
);

-- Insert initial amenities
INSERT INTO amenities (id, name)
VALUES (
    '1ed264b1-0c74-481c-9891-324ee017198f',
    'WiFi'
);

INSERT INTO amenities (id, name)
VALUES (
    '6621c02e-5128-4a84-a2cd-779e5933e831',
    'Swimming Pool'
);

INSERT INTO amenities (id, name)
VALUES (
    '8925376b-95c8-4ffa-b58b-cd4fd41bc1e0',
    'Air Conditioning'
);
