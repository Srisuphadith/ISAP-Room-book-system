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

    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMPTZ,
    deleted_at TIMESTAMPTZ
);

-- ==========================================
-- Users
-- ==========================================

CREATE TABLE users (
    id SERIAL PRIMARY KEY,

    role_id INTEGER NOT NULL,

    staff_id VARCHAR(20),
    username VARCHAR(255) NOT NULL,
    password_hash VARCHAR(255) NOT NULL,

    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMPTZ,
    deleted_at TIMESTAMPTZ,

    CONSTRAINT fk_users_role
        FOREIGN KEY (role_id)
        REFERENCES roles(id)
);

CREATE UNIQUE INDEX uq_users_username
ON users(username)
WHERE deleted_at IS NULL;

CREATE UNIQUE INDEX uq_users_staff_id
ON users(staff_id)
WHERE deleted_at IS NULL
  AND staff_id IS NOT NULL;

CREATE INDEX idx_users_role_id
ON users(role_id);

-- ==========================================
-- Admin Registration Tokens
-- ==========================================

CREATE TABLE admin_registration_tokens (
    id SERIAL PRIMARY KEY,

    staff_id VARCHAR(20) NOT NULL,
    is_used BOOLEAN NOT NULL DEFAULT FALSE,

    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMPTZ,
    deleted_at TIMESTAMPTZ
);

CREATE UNIQUE INDEX uq_admin_registration_tokens_staff_id
ON admin_registration_tokens(staff_id)
WHERE deleted_at IS NULL;

-- ==========================================
-- Room Types
-- ==========================================

CREATE TABLE room_types (
    id SERIAL PRIMARY KEY,

    name VARCHAR(50) NOT NULL UNIQUE,

    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMPTZ,
    deleted_at TIMESTAMPTZ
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

    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMPTZ,
    deleted_at TIMESTAMPTZ,

    CONSTRAINT fk_rooms_room_type
        FOREIGN KEY (room_type_id)
        REFERENCES room_types(id)
);

CREATE INDEX idx_rooms_room_type_id
ON rooms(room_type_id);

-- ==========================================
-- Reservations
-- ==========================================

CREATE TABLE reservations (
    id SERIAL PRIMARY KEY,

    room_id INTEGER NOT NULL,
    user_id INTEGER NOT NULL,

    title VARCHAR(255) NOT NULL,
    description TEXT,

    start_at TIMESTAMPTZ NOT NULL,
    end_at TIMESTAMPTZ NOT NULL,

    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMPTZ,
    deleted_at TIMESTAMPTZ,

    CONSTRAINT fk_reservations_room
        FOREIGN KEY (room_id)
        REFERENCES rooms(id),

    CONSTRAINT fk_reservations_user
        FOREIGN KEY (user_id)
        REFERENCES users(id),

    CONSTRAINT chk_reservation_time
        CHECK (start_at < end_at)
);

CREATE INDEX idx_reservations_room_id
ON reservations(room_id);

CREATE INDEX idx_reservations_user_id
ON reservations(user_id);

CREATE INDEX idx_reservations_start_at
ON reservations(start_at);

CREATE INDEX idx_reservations_end_at
ON reservations(end_at);

-- ==========================================
-- Prevent Overlapping Reservations
-- Supports Soft Delete
-- Prevents Race Conditions
-- ==========================================

ALTER TABLE reservations
ADD CONSTRAINT no_room_overlap
EXCLUDE USING gist (
    room_id WITH =,
    tstzrange(start_at, end_at, '[)') WITH &&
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