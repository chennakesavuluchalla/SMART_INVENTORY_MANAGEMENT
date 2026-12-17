# Smart Inventory & Sales Management System

A console-based Inventory and Sales Management System developed using **Python 3.12** and **MySQL 8.0**.

This application helps businesses manage products, inventory, suppliers, customers, purchases, sales, returns, and stock adjustments through a structured, role-based management system.

The project emphasizes database integrity, transaction management, security, and reliable inventory tracking.

## Features

- **User Authentication:** Secure login with password hashing and account lockout.
- **Role-Based Access Control:** Separate permissions for Admin, Manager, and Employee.
- **Product Management:** Add, update, search, and manage products.
- **Category Management:** Organize products into categories.
- **Supplier Management:** Maintain supplier information.
- **Customer Management:** Manage customer records and guest sales.
- **Purchase Management:** Record purchases and update stock.
- **Sales Management:** Process sales with stock validation.
- **Invoice Generation:** View sales invoices and generate PDF invoices.
- **Sales Returns:** Process returns and restore inventory.
- **Inventory Adjustments:** Record manual stock increases and decreases.
- **Reports:** Generate sales, purchase, and inventory reports.
- **Business Dashboard:** View important business metrics.
- **Audit Logs:** Track important user and inventory activities.
- **Transaction Management:** Use database transactions and rollback for data consistency.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Application development |
| MySQL 8.0 | Relational database |
| mysql-connector-python | Database connectivity |
| ReportLab | PDF invoice generation |
| MySQL Workbench | Database management |
| VS Code / Python IDLE | Development environment |

## Project Structure

```text
SMART_INVENTORY_MANAGEMENT/
├── models/
├── repositories/
├── services/
├── operations/
├── utils/
├── reports/
├── sql/
│   ├── schema.sql
│   └── schema_test.sql
├── tests/
├── db_connection.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

**Note:** Generated invoice PDFs are stored locally in the `invoices/` directory and are excluded from GitHub.

## Directory Description

- `models/` – Defines application data models.
- `repositories/` – Handles database operations.
- `services/` – Contains business logic and validation.
- `operations/` – Handles console-based user interactions.
- `utils/` – Contains reusable utility functions.
- `reports/` – Reporting package.
- `sql/` – Contains database schema scripts.
- `tests/` – Contains automated tests and manual test scripts.
- `db_connection.py` – Handles MySQL database connectivity.
- `main.py` – Application entry point.

## Database Setup

1. Install MySQL Server 8.0 and MySQL Workbench.
2. Connect to your MySQL server.
3. Open `sql/schema.sql` in MySQL Workbench.
4. Execute the script to create the database and tables.

The database name is:

```sql
inventory_management
```

The `schema_test.sql` file creates a separate database named `inventory_schema_test` for schema testing.

**Note:** The schema scripts define the database structure. They do not populate the application with ready-to-use accounts or sample business records.

## Installation

### 1. Install Python

Install Python 3.12 or a compatible version.

### 2. Clone the Repository

```bash
git clone https://github.com/chennakesavuluchalla/SMART_INVENTORY_MANAGEMENT.git
cd SMART_INVENTORY_MANAGEMENT
```

### 3. Install Required Packages

```bash
pip install -r requirements.txt
```

### 4. Configure Database Password

The application reads the MySQL password from the environment variable:

```text
INVENTORY_DB_PASSWORD
```

In Windows PowerShell, configure it for the current terminal session:

```powershell
$env:INVENTORY_DB_PASSWORD = "YOUR_MYSQL_PASSWORD"
```

Replace the placeholder with your own MySQL password.

Do not commit passwords, environment files, or other credentials to GitHub.

### 5. Run the Application

```bash
python main.py
```

Log in using an active application account.

## Security and Reliability

The application incorporates the following security and reliability practices:

- Password hashing using PBKDF2-HMAC-SHA256 with random salts.
- Parameterized SQL queries to help prevent SQL injection.
- Role-based access control.
- Login attempt tracking and temporary account lockout.
- Database transactions using COMMIT and ROLLBACK.
- Row-level locking to help prevent overselling.
- Foreign key constraints for referential integrity.
- CHECK constraints for data validation.
- Audit logging for important operations.

## Testing

Selected automated test suites have been executed successfully, covering authentication, password security, authorization, and several management operations.

Manual application checks have also been performed across the major management modules, reports, dashboard, and PDF invoice generation.

## Project Status

The core modules of the Smart Inventory & Sales Management System have been implemented.

Implemented modules include:

- Authentication and user management
- Product, category, supplier, and customer management
- Purchase and sales management
- Invoice generation
- Sales returns
- Inventory adjustments
- Sales, purchase, and inventory reports
- Business dashboard
- Audit logs
- Database schema

## Future Enhancements

- Automated database backups.
- Graphical user interface.
- Advanced analytics and visual reporting.
- Export reports to Excel.
- Improved concurrent user management.

## Author

Developed as a Python and MySQL project demonstrating database management, software architecture, security, and business application development.

## License

This project is developed for educational and demonstration purposes.
