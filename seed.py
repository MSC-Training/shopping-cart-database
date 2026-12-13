"""Populate the shopping cart database with sample data using SQLAlchemy ORM."""

from datetime import datetime, timedelta, timezone
from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Customer, Product, Cart, CartItem, Order, OrderItem


CUSTOMERS = [
    ("Ahmad Ali", "ahmad@example.com"),
    ("Omar Khaled", "omar@example.com"),
    ("Sara Mohammed", "sara@example.com"),
    ("Lina Hassan", "lina@example.com"),
    ("Yousef Ibrahim", "yousef@example.com"),
]

# Product name, price, stock quantity.
PRODUCTS = [
    ("Laptop", "850.00", 15),
    ("Mouse", "25.00", 50),
    ("Keyboard", "45.00", 30),
    ("Monitor", "200.00", 8),
    ("Headphones", "75.00", 20),
    ("USB Cable", "10.00", 100),
    ("Webcam", "60.00", 5),
    ("Speaker", "90.00", 12),
    ("Tablet", "350.00", 7),
    ("Charger", "30.00", 0),
]

# Customer email, cart status, and (product name, quantity) pairs.
CARTS = [
    ("ahmad@example.com", "Active", [("Laptop", 1), ("Mouse", 2)]),
    ("omar@example.com", "Active", [("Keyboard", 1), ("Monitor", 2)]),
    ("sara@example.com", "Active", [("Headphones", 1), ("USB Cable", 3)]),
    ("lina@example.com", "Completed", [("Tablet", 1), ("Mouse", 1)]),
    ("yousef@example.com", "Abandoned", [("Webcam", 1), ("USB Cable", 2)]),
]

# Customer email, order date, status, and (product name, quantity, unit price).
# Stable sample dates distinguish orders on repeated runs.
# They are adjusted below when a customer was registered more recently.
ORDERS = [
    ("ahmad@example.com", datetime(2026, 12, 1, 10, tzinfo=timezone.utc),
     "Paid", [("Laptop", 1, "850.00"), ("Mouse", 2, "25.00")]),
    ("ahmad@example.com", datetime(2026, 12, 3, 10, tzinfo=timezone.utc),
     "Paid", [("Mouse", 1, "25.00"), ("Headphones", 1, "75.00")]),
    ("lina@example.com", datetime(2026, 12, 5, 10, tzinfo=timezone.utc),
     "Paid", [("Tablet", 1, "350.00"), ("Mouse", 1, "25.00")]),
    ("omar@example.com", datetime(2026, 12, 7, 10, tzinfo=timezone.utc),
     "Pending", [("Keyboard", 1, "45.00"), ("Monitor", 1, "200.00")]),
]


def get_customer(db: Session, email: str) -> Customer:
    return db.execute(
        select(Customer).where(Customer.email == email)
    ).scalar_one()


def get_product(db: Session, name: str) -> Product:
    return db.execute(
        select(Product).where(Product.name == name)
        .order_by(Product.id).limit(1)
    ).scalar_one()


def find_cart(db: Session, customer: Customer, status: str) -> Cart | None:
    return db.scalar(
        select(Cart).where(
            Cart.customer_id == customer.id,
            Cart.status == status,
        ).order_by(Cart.id).limit(1)
    )


def sample_order_date(customer: Customer, preferred_date: datetime) -> datetime:
    # Keep orders at or after registration, even for newly seeded customers.
    created_at = customer.created_at
    if created_at.tzinfo is None:
        created_at = created_at.replace(tzinfo=timezone.utc)
    return max(preferred_date, created_at + timedelta(microseconds=preferred_date.day))


def find_order(db: Session, customer: Customer, order_date: datetime) -> Order | None:
    return db.scalar(
        select(Order).where(
            Order.customer_id == customer.id,
            Order.order_date == order_date,
        ).order_by(Order.id).limit(1)
    )

def seed_customers_and_products(db: Session) -> None:
    """Insert sample customers and products if they do not exist."""

    # Insert customers.
    for full_name, email in CUSTOMERS:
        existing_customer = db.scalar(
            select(Customer).where(Customer.email == email)
        )

        if existing_customer is None:
            customer = Customer(
                full_name=full_name,
                email=email,
            )
            db.add(customer)

    # Insert products.
    for name, price, stock_quantity in PRODUCTS:
        existing_product = db.scalar(
            select(Product).where(Product.name == name)
        )

        if existing_product is None:
            product = Product(
                name=name,
                price=Decimal(price),
                stock_quantity=stock_quantity,
            )
            db.add(product)

    db.flush()

def seed_carts(db: Session) -> None:
    """Insert sample shopping carts and their items if they do not exist."""

    for customer_email, status, items in CARTS:

        # Find the customer who owns this cart.
        customer = get_customer(db, customer_email)

        # Check whether this cart already exists.
        cart = find_cart(db, customer, status)

        # Create the cart if it does not exist.
        if cart is None:
            cart = Cart(
                customer_id=customer.id,
                status=status,
            )
            db.add(cart)
            db.flush()

        # Add products to the cart.
        for product_name, quantity in items:
            product = get_product(db, product_name)

            existing_item = db.scalar(
                select(CartItem).where(
                    CartItem.cart_id == cart.id,
                    CartItem.product_id == product.id,
                )
            )

            if existing_item is None:
                cart_item = CartItem(
                    cart_id=cart.id,
                    product_id=product.id,
                    quantity=quantity,
                )
                db.add(cart_item)

    db.flush()

def seed_orders(db: Session) -> None:
    """Insert sample orders and their items if they do not exist."""

    for customer_email, preferred_date, status, items in ORDERS:

        # Find the customer who placed the order.
        customer = get_customer(db, customer_email)

        # Adjust the order date if the customer was registered later.
        order_date = sample_order_date(customer, preferred_date)

        # Check whether this order already exists.
        order = find_order(db, customer, order_date)

        if order is not None:
            continue

        # Calculate the total order amount.
        total_amount = sum(
            quantity * Decimal(unit_price)
            for product_name, quantity, unit_price in items
        )

        # Create the order.
        order = Order(
            customer_id=customer.id,
            order_date=order_date,
            total_amount=total_amount,
            status=status,
        )

        db.add(order)
        db.flush()

        # Add products to the order.
        for product_name, quantity, unit_price in items:
            product = get_product(db, product_name)

            order_item = OrderItem(
                order_id=order.id,
                product_id=product.id,
                quantity=quantity,
                unit_price=Decimal(unit_price),
            )

            db.add(order_item)

def main() -> None:
    """Seed the database with sample customers, products, carts, and orders."""

    db = SessionLocal()

    try:
        seed_customers_and_products(db)
        seed_carts(db)
        seed_orders(db)

        db.commit()
        print("Sample data inserted successfully.")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    main()
    