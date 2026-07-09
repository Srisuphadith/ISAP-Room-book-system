-- ==========================================
-- Extensions
-- ==========================================

CREATE EXTENSION IF NOT EXISTS btree_gist;

-- ==========================================
-- Roles
-- ==========================================

CREATE TABLE roles (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) NOT NULL UNIQUE,

    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NULL,
    deleted_at TIMESTAMP NULL
);

-- ==========================================
-- Users
-- ==========================================

CREATE TABLE users (
    id SERIAL PRIMARY KEY,

    role_id INTEGER NOT NULL,

    staff_id VARCHAR(20) UNIQUE,
    username VARCHAR(255) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,

    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NULL,
    deleted_at TIMESTAMP NULL,

    CONSTRAINT fk_users_role
        FOREIGN KEY (role_id)
        REFERENCES roles(id)
);

-- ==========================================
-- Admin Registration Tokens
-- ==========================================

CREATE TABLE admin_registration_tokens (
    id SERIAL PRIMARY KEY,

    staff_id VARCHAR(20) NOT NULL UNIQUE,
    is_used BOOLEAN NOT NULL DEFAULT FALSE,

    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NULL,
    deleted_at TIMESTAMP NULL
);

-- ==========================================
-- Room Types
-- ==========================================

CREATE TABLE room_types (
    id SERIAL PRIMARY KEY,

    name VARCHAR(50) NOT NULL UNIQUE,

    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NULL,
    deleted_at TIMESTAMP NULL
);

-- ==========================================
-- Rooms
-- ==========================================

CREATE TABLE rooms (
    id SERIAL PRIMARY KEY,

    name VARCHAR(255) NOT NULL,
    room_type_id INTEGER NOT NULL,

    location VARCHAR(255) NOT NULL,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,

    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NULL,
    deleted_at TIMESTAMP NULL,

    CONSTRAINT fk_rooms_room_type
        FOREIGN KEY (room_type_id)
        REFERENCES room_types(id)
);

-- ==========================================
-- Reservations
-- ==========================================

CREATE TABLE reservations (
    id SERIAL PRIMARY KEY,

    room_id INTEGER NOT NULL,
    user_id INTEGER NOT NULL,

    title VARCHAR(255) NOT NULL,
    description TEXT NULL,

    start_at TIMESTAMP NOT NULL,
    end_at TIMESTAMP NOT NULL,

    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NULL,
    deleted_at TIMESTAMP NULL,

    CONSTRAINT fk_reservations_room
        FOREIGN KEY (room_id)
        REFERENCES rooms(id),

    CONSTRAINT fk_reservations_user
        FOREIGN KEY (user_id)
        REFERENCES users(id),

    CONSTRAINT chk_reservation_time
        CHECK (start_at < end_at)
);

-- ==========================================
-- Prevent overlapping reservations
-- Supports Soft Delete
-- Prevents race conditions at DB level
-- ==========================================

ALTER TABLE reservations
ADD CONSTRAINT no_room_overlap
EXCLUDE USING gist (
    room_id WITH =,
    tsrange(start_at, end_at, '[)') WITH &&
)
WHERE (deleted_at IS NULL);

-- ==========================================
-- Seed Data
-- ==========================================

INSERT INTO roles (name)
VALUES
    ('ADMIN'),
    ('USER');

INSERT INTO room_types (name)
VALUES
    ('Meeting Room'),
    ('Conference Room'),
    ('Training Room');