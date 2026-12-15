erDiagram
    USER {
        char36 id PK
        varchar255 first_name
        varchar255 last_name
        varchar255 email UK
        varchar255 password
        boolean is_admin
    }

    PLACE {
        char36 id PK
        varchar255 title
        text description
        decimal10_2 price
        float latitude
        float longitude
        char36 owner_id FK
    }

    REVIEW {
        char36 id PK
        text text
        int rating
        char36 user_id FK
        char36 place_id FK
    }

    AMENITY {
        char36 id PK
        varchar255 name UK
    }

    PLACE_AMENITY {
        char36 place_id PK, FK
        char36 amenity_id PK, FK
    }

    USER ||--o{ PLACE : owns
    USER ||--o{ REVIEW : writes
    PLACE ||--o{ REVIEW : receives
    PLACE ||--o{ PLACE_AMENITY : has
    AMENITY ||--o{ PLACE_AMENITY : includes
