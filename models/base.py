
"""
Base model module.

This module defines the declarative base class
used by all SQLAlchemy models in the project.
"""

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Base class for all database models."""

    pass
