"""Database connection and schema for the CRM assistant."""

import sqlite3

DB_PATH = "crm.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY, name TEXT NOT NULL, company TEXT, email TEXT,
    phone TEXT, city TEXT, created_at TEXT DEFAULT CURRENT_DATE
);

CREATE TABLE IF NOT EXISTS leads (
    id INTEGER PRIMARY KEY, 
    customer_id INTEGER NOT NULL REFERENCES customers(id), 
    title TEXT NOT NULL, 
    stage TEXT NOT NULL CHECK ( stage  IN
    ('new', 'contacted', 'qualified', 'proposal', 'won', 'lost')), 
    value REAL DEFAULT 0, 
    last_contacted TEXT, 
    created_at TEXT DEFAULT CURRENT_DATE
);

CREATE TABLE IF NOT EXISTS follow_ups (
    id INTEGER PRIMARY KEY, 
    customer_id INTEGER NOT NULL REFERENCES customers(id), 
    lead_id INTEGER REFERENCES leads(id), 
    type TEXT NOT NULL CHECK ( type IN ('call', 'email', 'meeting')), 
    due_date TEXT NOT NULL, 
    status TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending','done')), 
    notes TEXT
);
"""


def get_conn(path=None):
    """Open a connection to the database and return it."""
    conn = sqlite3.connect(path if path is not None else DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def init_db(conn):
    conn.executescript(SCHEMA)
    conn.commit()