
"""Execute SQL queries from the shopping_queries.sql file."""

from sqlalchemy import text
from database import engine


def run_queries() -> None:
    """Execute SQL queries and display their results."""
    with engine.begin() as connection:
        with open(
            "queries/shopping_queries.sql",
            encoding="utf-8",
        ) as file:
            sql_script = file.read()

        queries = sql_script.split(";")

        for index, query in enumerate(queries, start=1):
            if not query.strip():
                continue

            result = connection.execute(text(query))

            print(f"\nQuery {index}:")

            if result.returns_rows:
                for row in result:
                    print(row)
            else:
                print(f"Rows affected: {result.rowcount}")


if __name__ == "__main__":
    run_queries()
