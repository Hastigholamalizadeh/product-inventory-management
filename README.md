
# Product Inventory Management System

**Academic Project | Database Laboratory | Bachelor's Degree in Computer Engineering**

This project was developed as part of a Database Laboratory course during my Bachelor's degree in Computer Engineering. It combines SQL database operations with a Python console application to manage product inventory using a shared SQLite database.

## Project Description

The system manages product inventory information through a relational database and a Python console application.

The `Products` table stores the following information:

- Product ID
- Product name
- Stock quantity
- Price
- Country of origin
- Serial number
- Active status

The Python application allows users to add, view, search, update, and delete product records.

## Database Design

The project uses SQLite as its relational database management system.

The `Products` table includes:

- Primary key with auto-increment
- NOT NULL constraints
- UNIQUE constraint for product serial numbers
- CHECK constraints for non-negative quantities and prices
- CHECK constraint for active status (0 or 1)
- Default value for active status

Both the SQL script and Python application use the same `inventory.db` database file.

## SQL Features Demonstrated

- Creating tables using CREATE TABLE IF NOT EXISTS
- Inserting records using INSERT OR IGNORE
- Searching records using WHERE and LIKE
- Sorting records using ORDER BY
- Updating records using UPDATE
- Deleting records using DELETE
- Using primary keys, unique constraints, and check constraints

## How to Run

### 1. Database Setup

1. Install DB Browser for SQLite or use another SQLite-compatible application.
2. Create or open a database file named `inventory.db` in the project folder.
3. Open `product_database.sql` and execute the SQL script.
4. Save the database changes.

### 2. Python Application

1. Make sure Python is installed.
2. Open the project folder in VS Code or a terminal.
3. Run the application:

```bash
python inventory.py
```

4. Use the menu to add, view, search, update, or delete product records.

The Python application connects to the existing `inventory.db` file and creates the Products table if it does not already exist.

## Tools and Technologies

- Python
- SQL
- SQLite
- DB Browser for SQLite
- Visual Studio Code

