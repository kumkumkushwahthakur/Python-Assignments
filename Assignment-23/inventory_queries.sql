
-- 1. Add two new items
INSERT INTO items (id, item, category, price, stock)
VALUES
(15, 'Paratha', 'Meal', 40, 25),
(16, 'Thali', 'Meal', 90, 4);


-- 2. Increase price of every Snack by 1
UPDATE items
SET price = price + 1
WHERE category = 'Snack';


-- 3. Record sales
UPDATE items
SET stock = stock - 5
WHERE id = 15;

UPDATE items
SET stock = stock - 4
WHERE id = 16;


-- 4. Check items whose stock is 0
SELECT *
FROM items
WHERE stock = 0;


-- 5. Delete items whose stock is 0
DELETE FROM items
WHERE stock = 0;


-- 6. Display all items sorted by category and item
SELECT item, category, price, stock
FROM items
ORDER BY category ASC, item ASC;
