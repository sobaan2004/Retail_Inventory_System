# Intelligent Retail Inventory Billing Sales Analytics System

## Project Description

The Intelligent Retail Inventory Billing Sales Analytics System is a console-based Python application developed to manage retail inventory, record sales, generate customer bills, view stock information, and maintain compressed sales backups.

This project helps simplify basic retail store operations through a menu-driven interface.

## Features

1. **Add New Product** – Add product details such as product ID, name, category, price, and quantity.
2. **View All Products** – Display all available product records.
3. **Search Product** – Search for a product using its product ID.
4. **Update Product Details** – Modify product price or quantity.
5. **Delete Product** – Remove a product from the inventory.
6. **Record a Sale** – Record a product sale, calculate the total amount, and automatically update the available stock.
7. **Generate Customer Bill** – Generate a bill using the recorded Sale ID.
8. **View Available Stock** – Check the available product quantities
9. **View Sales Report** – Display previously recorded sales.
10. **Exit** – Close the application.

## Technologies Used

- Python 3
- Python Standard Library
- File Handling
- Data Structures (Dictionaries)

## Project Structure

```text
Intelligent Retail Inventory Billing Sales Analytics System/
│
├── menu.py
├── operations.py
├── sales.py
├── file_handling.py
│
├── prod_data.txt
├── sales_data.txt
│
└── README.md
```

## How to Run the Project

1. Make sure Python 3 is installed on your system.
2. Open the project folder in Visual Studio Code.
3. Open the terminal.
4. Run the following command:

```bash
python menu.py
```

5. Select the required option from the menu and follow the instructions.

## Data Storage

The application uses text files to store product and sales information.

- `prod_data.txt` – Stores product and inventory details.
- `sales data.txt` – Stores recorded sales information.

No database or SQL is required for this project.

## Conclusion

This project demonstrates the use of Python to develop a basic retail management application. It provides essential inventory management, sales recording, billing, stock viewing, and backup functionalities using file handling and modular programming.
