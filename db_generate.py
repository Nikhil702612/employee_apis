from app.db_handler import DBHandler


def create_tables():
    db = DBHandler()
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            department TEXT,
            role TEXT,
            date_joined DATE DEFAULT CURRENT_DATE
        )
        """
    )
