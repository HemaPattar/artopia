DROP TABLE IF EXISTS profiles;
DROP TABLE IF EXISTS users;

CREATE TABLE users (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    username      TEXT NOT NULL UNIQUE,
    email         TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    created_at    TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE profiles (
    user_id      INTEGER PRIMARY KEY,
    display_name TEXT,
    bio          TEXT,
    avatar_path  TEXT,
    FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
);