
import sqlite3

def get_db_connection():
    connection = sqlite3.connect("solvesphere.db")
    connection.row_factory = sqlite3.Row
    return connection

def init_db():
    connection = get_db_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS problems (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT NOT NULL
        )
    """)

    # Add new columns without deleting existing data
    existing_columns = {
        row["name"]
        for row in connection.execute(
            "PRAGMA table_info(problems)"
        ).fetchall()
    }

    new_columns = {
        "state": "TEXT NOT NULL DEFAULT ''",
        "district": "TEXT NOT NULL DEFAULT ''",
        "taluka": "TEXT NOT NULL DEFAULT ''",
        "city": "TEXT NOT NULL DEFAULT ''",
        "building_name": "TEXT NOT NULL DEFAULT ''",
        "locality": "TEXT NOT NULL DEFAULT ''",
        "landmark": "TEXT NOT NULL DEFAULT ''",
        "pincode": "TEXT NOT NULL DEFAULT ''",
        "urgency": "TEXT NOT NULL DEFAULT ''",
        "image_filename": "TEXT",
        "status": "TEXT NOT NULL DEFAULT 'Submitted'",
        "created_at": "TEXT NOT NULL DEFAULT ''"
    }

    for column, definition in new_columns.items():
        if column not in existing_columns:
            connection.execute(
                f"ALTER TABLE problems ADD COLUMN {column} {definition}"
            )


    connection.commit()
    connection.close()

def check_db():
    connection = get_db_connection()

    tables = connection.execute(
        "SELECT name FROM sqlite_master WHERE type='table'"
    ).fetchall()

    for table in tables:
        print(table["name"])

    connection.close()
