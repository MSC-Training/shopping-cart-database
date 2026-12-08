
"""
Order model module.

This module defines the Order table and its columns.
"""

from datetime import datetime, timezone
from decimal import Decimal

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from models.base import Base
from models.order_item import OrderI, OrderItem
from models.order_item import OrderItemtem
from models.customer import Customer


class Order(Base):
    """Represent a customer's purchase order."""

    __tablename__ = "orders"

    __table_args__ = (
        CheckConstraint("total_amount >= 0", name="check_order_total"),
        CheckConstraint(
            "status IN ('Pending', 'Paid', 'Cancelled')",
            name="check_order_status",
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    customer_id: Mapped[int] = mapped_column(ForeignKey("customers.id"), nullable=False)

    order_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)

    total_amount: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)

    status: Mapped[str] = mapped_column(String(20), nullable=False, default="Pending")

    customer: Mapped["Customer"] = relationship(back_populates="orders")

    items: Mapped[list["OrderItem"]] = relationship(back_populates="order")