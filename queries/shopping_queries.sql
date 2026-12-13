-- Query 1: Retrieve all available products.
SELECT *
FROM products
WHERE stock_quantity > 0;

-- Query 2: Retrieve products with a price greater than 50.
SELECT name
FROM products
WHERE price > 50;

-- Query 3: Retrieve products with stock quantity less than 10.
SELECT name, stock_quantity
FROM products
WHERE stock_quantity < 10;

-- Query 4: Retrieve customers ordered by registration date.
SELECT full_name, created_at
FROM customers
ORDER BY created_at ASC;

-- Query 5: Retrieve each customer and their active cart.
SELECT customers.full_name, carts.status
FROM customers
JOIN carts
    ON customers.id = carts.customer_id
WHERE carts.status = 'Active';

-- Query 6: Retrieve products in a specific cart.
SELECT
    p.name,
    p.price,
    ci.quantity
FROM carts AS c
JOIN cart_items AS ci
    ON c.id = ci.cart_id
JOIN products AS p
    ON ci.product_id = p.id
WHERE c.id = 1;

-- Query 7: Retrieve customers who have never placed an order.
SELECT c.full_name
FROM customers AS c
WHERE NOT EXISTS (
    SELECT 1
    FROM orders AS o
    WHERE o.customer_id = c.id
);

-- Query 8: Retrieve all orders with customer names and details.
SELECT
    c.full_name,
    o.*
FROM customers AS c
INNER JOIN orders AS o
    ON c.id = o.customer_id;

-- Query 9: Calculate the total quantity of products in each cart.
SELECT
    ct.cart_id,
    SUM(ct.quantity) AS total_products
FROM cart_items AS ct
JOIN products AS p
    ON ct.product_id = p.id
GROUP BY ct.cart_id;

-- Query 10: Calculate the total price of each cart.
SELECT
    c.id AS cart_id,
    SUM(ci.quantity * p.price) AS total_price
FROM carts AS c
JOIN cart_items AS ci
    ON c.id = ci.cart_id
JOIN products AS p
    ON ci.product_id = p.id
GROUP BY c.id;

-- Query 11: Calculate the total quantity purchased for each product.
SELECT
    p.name,
    SUM(oi.quantity) AS total_purchased
FROM products AS p
JOIN order_items AS oi
    ON p.id = oi.product_id
JOIN orders AS o
    ON oi.order_id = o.id
WHERE o.status = 'Paid'
GROUP BY p.id, p.name
ORDER BY total_purchased DESC;

-- Query 12: Calculate the total amount spent by each customer.
SELECT
    c.full_name,
    COALESCE(SUM(o.total_amount), 0) AS total_spent
FROM customers AS c
LEFT JOIN orders AS o
    ON c.id = o.customer_id
    AND o.status = 'Paid'
GROUP BY c.id
ORDER BY total_spent DESC;

-- Query 13: Retrieve customers who have placed more than one order.
SELECT
    c.full_name,
    COUNT(o.id) AS total_orders
FROM customers AS c
JOIN orders AS o
    ON c.id = o.customer_id
GROUP BY c.id
HAVING COUNT(o.id) > 1;

-- Query 14: Insert a new product into the products table.
INSERT INTO products (
    name,
    description,
    price,
    stock_quantity
)
VALUES (
    'Product Name',
    'Product Description',
    25,
    10
);


-- Query 15: Update the price of an existing product.
UPDATE products
SET price = 60
WHERE id = 12;

-- Query 16: Increase the stock quantity of an existing product.
UPDATE products
SET stock_quantity = stock_quantity + 10
WHERE id = 3;

-- Query 17: Remove a specific product from a cart.
DELETE FROM cart_items
WHERE cart_id = 1
AND product_id = 3;

-- Query 18: Delete abandoned carts and their items.
DELETE FROM cart_items
WHERE cart_id IN (
    SELECT id
    FROM carts
    WHERE status = 'Abandoned'
);

DELETE FROM carts
WHERE status = 'Abandoned';

-- Query 19: Retrieve the customer with the highest total spending.
SELECT
    c.full_name,
    SUM(o.total_amount) AS total_spent
FROM customers AS c
JOIN orders AS o
    ON c.id = o.customer_id
WHERE o.status = 'Paid'
GROUP BY c.id
ORDER BY total_spent DESC
LIMIT 1;

-- Query 20: Retrieve the top 3 most expensive products.
SELECT
    name,
    price
FROM products
ORDER BY price DESC
LIMIT 3;

-- Query 21: Retrieve products that have never been added to any cart.
SELECT
    p.id,
    p.name,
    p.price
FROM products AS p
WHERE NOT EXISTS (
    SELECT 1
    FROM cart_items AS ci
    WHERE ci.product_id = p.id
);

-- Query 22: Calculate the average order value for each order status.
SELECT
    status,
    AVG(total_amount) AS average_order_value
FROM orders
GROUP BY status;

-- Query 23: Calculate the total revenue generated from paid orders.
SELECT
    COALESCE(SUM(oi.quantity * oi.unit_price), 0) AS total_revenue
FROM orders AS o
JOIN order_items AS oi
    ON o.id = oi.order_id
WHERE o.status = 'Paid';

