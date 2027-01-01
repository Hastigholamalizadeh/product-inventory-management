
-- Product Inventory Management System
-- Academic Project | Database Laboratory
-- SQL dialect: SQLite

-- Recreate the table for this demonstration.
DROP TABLE IF EXISTS Products;

-- Create the Products table.
CREATE TABLE Products (
    proId INTEGER PRIMARY KEY AUTOINCREMENT,
    proName TEXT NOT NULL,
    proCount INTEGER NOT NULL CHECK (proCount >= 0),
    proPrice REAL NOT NULL CHECK (proPrice >= 0),
    proCountry TEXT NOT NULL,
    proSerial TEXT NOT NULL UNIQUE,
    isActive INTEGER NOT NULL DEFAULT 1 CHECK (isActive IN (0, 1))
);

-- Insert sample product records.
INSERT INTO Products (proName, proCount, proPrice, proCountry, proSerial, isActive)
VALUES
    ('Laptop-Lenovo', 100, 1000, 'Iran', 'Ir-850', 1),
    ('Mouse-Faraso', 20, 10, 'Iran', 'Ir-3856', 1),
    ('Mobile-Apple', 10, 2000, 'Us', 'Us-653', 1),
    ('Case-Lenovo', 30, 100, 'Iran', 'Ir-79666', 1);

-- Search products by serial number
SELECT *
FROM Products
WHERE proSerial LIKE '%Ir%';

-- Show products sorted by quantity
SELECT *
FROM Products
ORDER BY proCount DESC;

-- Find products priced above 200 and sort by price.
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
