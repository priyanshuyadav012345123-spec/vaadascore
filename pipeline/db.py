"""SQLite database helpers for the VaadaScore backend."""

import os
import sqlite3

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(PROJECT_ROOT, "data", "vaadascore.db")


def get_connection():
    """Open a configured connection to the VaadaScore database."""
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    connection.execute("PRAGMA foreign_keys = ON")
    connection.execute("PRAGMA journal_mode = WAL")
    return connection


def init_db():
    """Create the VaadaScore tables if they do not already exist."""
    connection = get_connection()
    try:
        with connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS companies (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    symbol TEXT UNIQUE NOT NULL,
                    name TEXT NOT NULL,
                    exchange TEXT CHECK (exchange IN ('NSE', 'BSE', 'BOTH')) DEFAULT 'NSE',
                    sector TEXT,
                    credibility_score REAL DEFAULT NULL,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """
            )
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS filings (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    company_id INTEGER NOT NULL,
                    filing_type TEXT NOT NULL,
                    fiscal_period TEXT NOT NULL,
                    filing_date TEXT,
                    source_url TEXT,
                    parsed_status TEXT DEFAULT 'pending',
                    FOREIGN KEY (company_id) REFERENCES companies (id) ON DELETE CASCADE
                )
                """
            )
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS promises (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    company_id INTEGER NOT NULL,
                    filing_id INTEGER,
                    category TEXT,
                    statement TEXT NOT NULL,
                    target_value TEXT,
                    target_deadline TEXT,
                    status TEXT DEFAULT 'pending',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (company_id) REFERENCES companies (id) ON DELETE CASCADE,
                    FOREIGN KEY (filing_id) REFERENCES filings (id) ON DELETE SET NULL
                )
                """
            )
    finally:
        connection.close()


if __name__ == "__main__":
    init_db()
    print(f"VaadaScore database initialized at {DB_PATH}")
