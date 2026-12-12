
"""
Customer model module.

This module defines the Customer table and its columns.
"""

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from models.base import Base

class Customer(Base):
    """Represent a customer in the shopping cart database."""

    __tablename__ = "customers"

    full_name: Mapped[str] = mapped_column(String(100), nullable=False)

    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)

    carts: Mapped[list["Cart"]] = relationship(back_populates="customer")

    orders: Mapped[list["Order"]] = relationship(back_populates="customer")
