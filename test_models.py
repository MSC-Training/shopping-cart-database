"""
Models test module.

This module verifies that all database models
are registered and their relationships are configured correctly.
"""

from sqlalchemy.orm import configure_mappers

from models import Base


def test_models_configuration() -> None:
    """Verify that all models and their relationships are configured."""

    # Configure all SQLAlchemy relationships.
    configure_mappers()

    # Define the expected database tables.
    expected_tables = {
        "customers",
        "products",
        "carts",
        "cart_items",
        "orders",
        "order_items",
    }

    # Get all registered tables.
    actual_tables = set(Base.metadata.tables.keys())

    # Check whether any expected tables are missing.
    missing_tables = expected_tables - actual_tables

    assert not missing_tables, f"Missing tables: {missing_tables}"

    print("All 6 models and their relationships are configured successfully!")


if __name__ == "__main__":
    test_models_configuration()

