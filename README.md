# Shopping Cart Database

A relational database project for an online shopping cart system, built with PostgreSQL and SQLAlchemy. The project manages customers, products, shopping carts, cart items, orders, and order items.

## Features

- Customer and product management.
- Shopping cart and cart item management.
- Order and order item management.
- SQLAlchemy ORM models and relationships.
- Database migrations using Alembic.
- Sample data generation using Python.
- SQL queries for retrieving and analyzing shopping cart data.
- Primary keys, foreign keys, unique constraints, and check constraints to maintain data integrity.

## Technologies Used

- Python
- PostgreSQL
- SQLAlchemy
- Alembic
- Psycopg
- python-dotenv

## ER Diagram

![Shopping Cart Database ER Diagram](./ERD.png)

## Database Schema

The database consists of six main tables:

| Table | Description |
|---|---|
| `customers` | Stores customer information, including names, email addresses, and registration dates. |
| `products` | Stores product information, descriptions, prices, and available stock quantities. |
| `carts` | Stores shopping carts associated with customers. |
| `cart_items` | Connects products to shopping carts and stores their quantities. |
| `orders` | Stores customer orders, including order dates, total amounts, and order statuses. |
| `order_items` | Connects products to orders and stores purchased quantities and unit prices. |

## Database Relationships

- One customer can have multiple shopping carts.
- One customer can place multiple orders.
- One shopping cart can contain multiple cart items.
- One product can appear in multiple cart items.
- One order can contain multiple order items.
- One product can appear in multiple order items.

## Getting Started

### Prerequisites

Make sure you have the following installed:

- Python 3.10+
- PostgreSQL
- Git

### Installation

Clone the repository:

```bash
git clone https://github.com/MSC-Training/shopping-cart-database.git

cd shopping-cart-database
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

On Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

### Environment Variables

Create a `.env` file in the project root and configure your PostgreSQL connection settings.

Use the environment variable names expected by `database.py`.

### Database Setup

Create the PostgreSQL database:

```bash
python create_database.py
```

Apply the database migrations:

```bash
alembic upgrade head
```

Check the current migration revision:

```bash
alembic current
```

## Insert Sample Data

Populate the database with sample customers, products, carts, cart items, orders, and order items:

```bash
python seed.py
```

## Running Queries

The project includes SQL queries in:

```text
queries/shopping_queries.sql
```

To execute the queries, run:

```bash
python run_queries.py
```

The script reads the SQL statements from the query file, executes them against the PostgreSQL database, and displays query results or the number of affected rows.

**Note:** Some queries modify database records using `INSERT`, `UPDATE`, and `DELETE`. Review these statements before running them. Repeated execution may change the database contents.

## Database Constraints

The database uses constraints to maintain data integrity:

- Primary keys uniquely identify records.
- Foreign keys maintain relationships between tables.
- Customer email addresses must be unique.
- Cart items cannot contain duplicate products within the same cart.
- Quantities must be greater than zero.
- Product prices and stock quantities cannot be negative.
- Cart and order statuses are restricted to valid values.

## Project Structure

```text
Shopping-Cart-Database/
│
├── alembic/
│   └── versions/
│
├── models/
├── queries/
├── services/
│
├── .env
├── .gitignore
├── alembic.ini
├── database.py
├── create_database.py
├── seed.py
├── run_queries.py
├── requirements.txt
└── README.md
```
