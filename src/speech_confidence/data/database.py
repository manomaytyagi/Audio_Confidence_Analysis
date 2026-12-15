"""Database operations."""

import sqlite3
from pathlib import Path



PROJECT_ROOT = Path(__file__).resolve().parents[3]
DATABASE_DIR = PROJECT_ROOT / "data"
DATABASE_PATH = DATABASE_DIR / "participants.db"


def initialize_database():
    DATABASE_DIR.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)

    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS participants (
                participant_id TEXT PRIMARY KEY,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.commit()

    finally:
        connection.close()
        
def add_participant(participant_id):
    connection = sqlite3.connect(DATABASE_PATH)

    try:
        connection.execute("""
            INSERT INTO participants (participant_id)
            VALUES (?)
        """, (participant_id,))

        connection.commit()

    finally:
        connection.close()
        
def get_participants():
    connection = sqlite3.connect(DATABASE_PATH)

    try:
        cursor = connection.execute("""
            SELECT participant_id, created_at
            FROM participants
            ORDER BY created_at DESC
        """)
        participants = cursor.fetchall()

    finally:
        connection.close()

    return participants

def get_participant(participant_id):
    connection = sqlite3.connect(DATABASE_PATH)

    try:
        cursor = connection.execute("""
            SELECT participant_id, created_at
            FROM participants
            WHERE participant_id = ?
        """, (participant_id,))
        participant = cursor.fetchone()

    finally:
        connection.close()

    return participant

if __name__ == "__main__":
    initialize_database()
    print(f"Database initialized at: {DATABASE_PATH}")