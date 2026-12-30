-- Product Database Management
-- Academic Project | Database Laboratory
-- SQL dialect: SQLite

-- Recreate the table for this demonstration.
DROP TABLE IF EXISTS Products;

-- Create a table for product inventory information.
CREATE TABLE Products (
    proId INTEGER PRIMARY KEY AUTOINCREMENT,
    proName TEXT,
    proCount INTEGER,
    proPrice REAL,
    proCountry TEXT,
    proSerial TEXT,
    isActive INTEGER DEFAULT 1
);

-- Insert sample product records.
INSERT INTO Products (proName, proCount, proPrice, proCountry, proSerial, isActive)
VALUES
    ('Laptop-Lenovo', 100, 1000, 'Iran', 'Ir-850', 1),
    ('Mouse-Faraso', 20, 10, 'Iran', 'Ir-3856', 1),
    ('Mobile-Apple', 10, 2000, 'Us', 'Us-653', 1),
    ('Case-Lenovo', 30, 100, 'Iran', 'Ir-79666', 1);

-- Query 1: Find products whose serial number contains "Ir".
SELECT *
FROM Products
WHERE proSerial LIKE '%Ir%';

-- Query 2: Sort products by quantity in descending order.
SELECT *
FROM Products
ORDER BY proCount DESC;

-- Query 3: Find products priced above 200 and sort by price in descending order.
SELECT *
FROM Products
WHERE proPrice > 200
ORDER BY proPrice DESC;

-- Example data update:
-- UPDATE Products
-- SET proPrice = 950
-- WHERE proSerial = 'Ir-850';

-- Example data deletion:
-- DELETE FROM Products
-- WHERE proSerial = 'Ir-3856';
