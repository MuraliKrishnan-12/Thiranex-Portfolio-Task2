
import sqlite3

def get_db_connection():
    connection = sqlite3.connect("portfolio.db")
    connection.row_factory = sqlite3.Row
    return connection

def create_table():
    connection = get_db_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT NOT NULL,
            technology TEXT NOT NULL
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS contact_messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            subject TEXT NOT NULL,
            message TEXT NOT NULL
        )
    """)

    columns = connection.execute(
        "PRAGMA table_info(contact_messages)"
    ).fetchall()

    if "subject" not in [column["name"] for column in columns]:
        connection.execute(
            "ALTER TABLE contact_messages ADD COLUMN subject TEXT NOT NULL DEFAULT ''"
        )

    connection.commit()
    connection.close()  
    
if __name__ == "__main__":
    create_table()
    print("Database and projects table created successfully!")
