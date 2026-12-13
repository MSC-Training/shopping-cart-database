
import os

import psycopg
from psycopg import sql
from dotenv import load_dotenv


load_dotenv()

DB_USER: str = os.getenv("DB_USER")
DB_PASSWORD: str = os.getenv("DB_PASSWORD")
DB_HOST: str = os.getenv("DB_HOST")
DB_PORT: str = os.getenv("DB_PORT")
DB_NAME: str = os.getenv("DB_NAME")


def create_database() -> None:
    """Create the shopping cart database if it does not already exist."""

    with psycopg.connect(
        dbname="postgres",
        user=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=DB_PORT
    ) as connection:

        connection.autocommit = True

        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT 1 FROM pg_database WHERE datname = %s",
                (DB_NAME,)
            )

            database_exists = cursor.fetchone()

            if database_exists:
                print(f"Database '{DB_NAME}' already exists.")
            else:
                cursor.execute(
                    sql.SQL("CREATE DATABASE {}").format(
                        sql.Identifier(DB_NAME)
                    )
                )
                print(f"Database '{DB_NAME}' created successfully!")


if __name__ == "__main__":
    create_database()

