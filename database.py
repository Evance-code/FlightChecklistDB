# database.py
# Creates the SQLite database for FlightChecklistDB and its two tables.
import sqlite3

# The name of the database file (it is created in this folder)
DB_NAME = "flight_checklists.db"


def get_connection():
    """Open the database file and turn on foreign key checks."""
    connection = sqlite3.connect(DB_NAME)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def create_tables():
    """Create the checklists and tasks tables if they do not exist yet."""
    connection = get_connection()

    # One row for each checklist
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS checklists (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE
        )
        """
    )

    # One row for each task; checklist_id links a task to its checklist
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            checklist_id INTEGER NOT NULL,
            description TEXT NOT NULL,
            priority TEXT NOT NULL DEFAULT 'normal',
            is_done INTEGER NOT NULL DEFAULT 0,
            FOREIGN KEY (checklist_id) REFERENCES checklists (id) ON DELETE CASCADE
        )
        """
    )

    connection.commit()
    connection.close()


# This part runs only when I start this file directly
if __name__ == "__main__":
    create_tables()
    print("Database and tables are ready.")