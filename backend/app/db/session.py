"""SQLite connection and schema initialization.

This lab uses a single SQLite file (`vulnerable_app.db` at the repo root) as
its only datastore. The file is auto-created on first launch by init_db(),
which runs once from main.py at startup.
"""

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "..", "vulnerable_app.db")


def get_db():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create tables if they do not already exist."""
    conn = get_db()
    
    # Users table
    conn.execute(
        """CREATE TABLE IF NOT EXISTS users (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            email    TEXT,
            password TEXT
        )"""
    )
    
    # Reset tokens table for Forgot Password feature
    conn.execute(
        """CREATE TABLE IF NOT EXISTS reset_tokens (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            token       TEXT UNIQUE NOT NULL,
            user_id     INTEGER NOT NULL,
            expires_at  REAL NOT NULL,
            used        INTEGER DEFAULT 0,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )"""
    )
    
    conn.commit()
    conn.close()
