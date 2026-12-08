
"""
Customer model module.

This module defines the Customer table and its columns.
"""

from datetime import datetime, timezone

from sqlalchemy import String, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship

from models.base import Base
from models.order import Order


class Customer(Base):
    """Represent a customer in the shopping cart database."""

    __tablename__ = "customers"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    full_name: Mapped[str] = mapped_column(String(100), nullable=False)

    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

    carts: Mapped[list["Cart"]] = relationship(back_populates="customer")
    
    orders: Mapped[list["Order"]] = relationship(back_populates="customer")
