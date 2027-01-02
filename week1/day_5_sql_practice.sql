CREATE TABLE products (
id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
name VARCHAR(150) NOT NULL,
category VARCHAR(80) NOT NULL,
description TEXT,
price NUMERIC(10,2) NOT NULL,
in_stock BOOLEAN NOT NULL DEFAULT TRUE,
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO products(name, category, description, price)
VALUES
('Red Rose Bouquet', 'Bouquets', 'Hand-crafted classic red rose bouquet wrapped in linen or a vase.',40.00),
('Blush Rose Bouquet', 'Bouquets', 'Soft pink roses arranged with seasonal greenery.', 65.00),
('Sunflower Arrangement', 'Bouquets', 'Bright sunflowers wrapped in natural kraft paper.', 35.00),
('White Lily Bouquet', 'Bouquets', 'Elegant white lilies with delicate foliage.', 85.00),
('Mini Succulent', 'Plants', 'Small potted succulent in a ceramic planter.', 18.00),
('Monstera Deliciosa', 'Plants', 'Tropical monstera plant in a decorative pot.', 55.00),
('Peace Lily', 'Plants', 'Indoor peace lily with lush green leaves.', 42.00),
('Scented Candle', 'Gifts', 'Hand-poured soy candle with a vanilla fragrance.', 24.00),
('Gift Basket', 'Gifts', 'Curated gift basket with candles and botanical treats.', 75.00),
('Floral Greeting Card Set', 'Gifts', 'Set of five illustrated floral greeting cards.', 15.00);

-- 1. Select all products
SELECT * FROM products;


-- 2. Select products under $100
SELECT * FROM products
WHERE price < 100;


-- 3. Select only products in stock
SELECT * FROM products
WHERE in_stock = TRUE;


-- 4. Sort products by price, highest to lowest
SELECT * FROM products
ORDER BY price DESC;

-- 5. Update a product's price and toggle its stock status
UPDATE products
SET price = 45.00,
	in_stock = NOT in_stock
WHERE name = 'Red Rose Bouquet';

-- 6. Check the updated product
SELECT * FROM products
WHERE name = 'Red Rose Bouquet';

-- 7. Insert a temporary test product
INSERT INTO products (name, category, description, price)
VALUES ('Test Product', 'Gifts', 'Temporary product for practice',1.00);

-- 8. Delete the temporary test product
DELETE FROM products
WHERE name = 'Test Product';

-- 9. Verify the test product was deleted
SELECT * FROM products
WHERE name = 'Test Product';

-- 10. Count all products
SELECT COUNT (*) FROM products;

-- 11. Calculate the average product price
SELECT AVG(price) FROM products;

-- 12. Find the lowest product price
SELECT MIN(price) FROM products;

-- 13. Find the highest product price
SELECT MAX(price) FROM products;

-- 14. Summarize product prices and count
SELECT
	COUNT(*) AS total_products,
	AVG(price) AS average_price,
	MIN(price) AS lowest_price,
	MAX(price) AS highest_price
FROM products;