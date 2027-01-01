# Product Inventory Management System

**Academic Project | Database Laboratory | Bachelor's Degree in Computer Engineering**

This project was developed as part of a Database Laboratory course during my Bachelor's degree in Computer Engineering. It combines SQL database operations with a Python-based application to manage product inventory. The project includes creating and managing a product table, inserting sample data, and performing operations such as searching, sorting, updating, and deleting product records.

## Project Description

This project manages product inventory information using a relational database and a Python console application.
The Products table stores the following information:

- Product ID
- Product name
- Stock quantity
- Price
- Country of origin
- Serial number
- Active status

The Python application allows users to add, view, search, update, and delete product records.

## SQL Features Demonstrated

- Creating tables using CREATE TABLE
- Inserting records using INSERT
- Searching records using WHERE and LIKE
- Sorting records using ORDER BY
- Updating records using UPDATE
- Deleting records using DELETE
- Using primary keys and auto-increment

## How to Run

**SQL Component**

1.Open product_database.sql in an SQLite-compatible application, such as DB Browser for SQLite.
2.Execute the SQL script.
3.Run the included queries to view and manage sample product records.

**Python Application**

1.Make sure Python is installed on your computer.
2.Open the project folder in VS Code or a terminal.
3.Run the following command:
python inventory.py
4.Use the menu to add, view, search, update, or delete product records.

**Note:** The SQL script begins by dropping and recreating the Products table. Use it only in a test database, as existing data in a table with this name will be deleted. The Python application creates its own SQLite database file (inventory.db) if it does not already exist.

**Note:** The script begins by dropping and recreating the `Products` table. Use it only in a test database, as existing data in a table with this name will be deleted.

## Tools

Python · SQL · SQLite · VS Code · DB Browser for SQLite
