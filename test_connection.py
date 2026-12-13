
"""
Database connection test module.

This module verifies that SQLAlchemy can connect
to the PostgreSQL database and execute a simple query.
"""

from sqlalchemy import text

from database import engine


def test_database_connection() -> None:
    """Test the database connection by executing SELECT 1."""

    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))

        print("Connection successful:", result.scalar())


if __name__ == "__main__":
    test_database_connection()

