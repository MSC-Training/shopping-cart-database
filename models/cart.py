
"""
Cart model module.

This module defines the Cart table and its columns.
"""

from sqlalchemy import CheckConstraint, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from models.base import Base


class Cart(Base):
    """Represent a shopping cart belonging to a customer."""

    __tablename__ = "carts"

    __table_args__ = (
        CheckConstraint(
            "status IN ('Active', 'Completed', 'Abandoned')",
            name="check_cart_status",
        ),
    )

    customer_id: Mapped[int] = mapped_column(
        ForeignKey("customers.id"),
        nullable=False,
    )

    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="Active",
    )

    customer: Mapped["Customer"] = relationship(back_populates="carts")

    items: Mapped[list["CartItem"]] = relationship(back_populates="cart")
