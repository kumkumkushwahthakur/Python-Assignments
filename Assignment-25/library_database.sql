
-- Report 1: Pune customers' orders
-- INNER JOIN

SELECT customers.name, orders.item
FROM customers
INNER JOIN orders
ON customers.id = orders.customer_id
WHERE customers.city = 'Pune'
ORDER BY customers.name ASC, orders.item ASC;


-- Report 2: Customers who never ordered
-- LEFT JOIN + IS NULL

SELECT customers.name, customers.city
FROM customers
LEFT JOIN orders
ON customers.id = orders.customer_id
WHERE orders.customer_id IS NULL
ORDER BY customers.name ASC;


-- Report 3: Orders with no customer
-- RIGHT JOIN + IS NULL

SELECT orders.id, orders.item, orders.amount
FROM customers
RIGHT JOIN orders
ON customers.id = orders.customer_id
WHERE customers.id IS NULL
ORDER BY orders.amount ASC;


-- Report 4: Every customer with their orders
-- LEFT JOIN

SELECT customers.name, orders.item, orders.amount
FROM customers
LEFT JOIN orders
ON customers.id = orders.customer_id
ORDER BY customers.name ASC, orders.amount ASC;
