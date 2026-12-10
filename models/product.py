
"""
Product model module.

This module defines the Product table and its columns.
"""

from decimal import Decimal

from sqlalchemy import String, Text, Numeric, Integer, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from models.base import Base


class Product(Base):
    """Represent a product available in the shopping cart."""

    __tablename__ = "products"

    # Ensure that product prices and stock quantities are not negative in DB
    __table_args__ = (
        CheckConstraint("price >= 0", name="check_product_price"),
        CheckConstraint(
            "stock_quantity >= 0",
            name="check_product_stock"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    name: Mapped[str] = mapped_column(String(150), nullable=False )

    description: Mapped[str | None] = mapped_column(Text, nullable=True )

    price: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False )

    stock_quantity: Mapped[int] = mapped_column(Integer, nullable=False,default=0 )
    
    cart_items: Mapped[list["CartItem"]] = relationship(back_populates="product")

    order_items: Mapped[list["OrderItem"]] = relationship(back_populates="product")
