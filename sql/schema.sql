-- =====================================================
-- SMART INVENTORY & SALES MANAGEMENT SYSTEM
-- Database Schema
-- Description: Structure only (no sample data)
-- MySQL Version: 8.0
-- =====================================================

CREATE DATABASE IF NOT EXISTS inventory_management;

USE inventory_management;


-- =====================================================
-- TABLE 1: USERS
-- =====================================================

CREATE TABLE IF NOT EXISTS users (
    user_id INT NOT NULL AUTO_INCREMENT,
    username VARCHAR(50) NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    full_name VARCHAR(150) NOT NULL,
    email VARCHAR(150) DEFAULT NULL,
    role ENUM('ADMIN','MANAGER','EMPLOYEE') NOT NULL,
    is_active TINYINT(1) DEFAULT 1,
    failed_login_attempts INT DEFAULT 0,
    last_login TIMESTAMP NULL DEFAULT NULL,
    created_at TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
    locked_until DATETIME DEFAULT NULL,
    PRIMARY KEY (user_id),
    UNIQUE KEY username (username),
    UNIQUE KEY email (email)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_0900_ai_ci;



-- =====================================================
-- TABLE 2: CATEGORIES
-- =====================================================

CREATE TABLE IF NOT EXISTS categories (
    category_id INT NOT NULL AUTO_INCREMENT,
    category_name VARCHAR(100) NOT NULL,
    description VARCHAR(255) DEFAULT NULL,
    created_at TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
    is_active TINYINT(1) NOT NULL DEFAULT 1,
    PRIMARY KEY (category_id),
    UNIQUE KEY category_name (category_name)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_0900_ai_ci;



-- =====================================================
-- TABLE 3: SUPPLIERS
-- =====================================================

CREATE TABLE IF NOT EXISTS suppliers (
    supplier_id INT NOT NULL AUTO_INCREMENT,
    supplier_name VARCHAR(150) NOT NULL,
    contact_person VARCHAR(100) DEFAULT NULL,
    phone VARCHAR(20) DEFAULT NULL,
    email VARCHAR(150) DEFAULT NULL,
    address TEXT,
    is_active TINYINT(1) DEFAULT 1,
    created_at TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (supplier_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_0900_ai_ci;




-- =====================================================
-- TABLE 4: PRODUCTS
-- =====================================================

CREATE TABLE IF NOT EXISTS products (
    product_id INT NOT NULL AUTO_INCREMENT,
    product_name VARCHAR(150) NOT NULL,
    sku VARCHAR(50) NOT NULL,
    category_id INT NOT NULL,
    supplier_id INT DEFAULT NULL,
    description TEXT,
    purchase_price DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    selling_price DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    quantity_in_stock INT NOT NULL DEFAULT 0,
    reorder_level INT NOT NULL DEFAULT 5,
    is_active TINYINT(1) DEFAULT 1,
    created_at TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (product_id),
    UNIQUE KEY sku (sku),
    KEY fk_products_category (category_id),
    KEY fk_products_supplier (supplier_id),
    CONSTRAINT fk_products_category
        FOREIGN KEY (category_id) REFERENCES categories (category_id),
    CONSTRAINT fk_products_supplier
        FOREIGN KEY (supplier_id) REFERENCES suppliers (supplier_id),
    CONSTRAINT chk_purchase_price CHECK (purchase_price >= 0),
    CONSTRAINT chk_selling_price CHECK (selling_price >= 0),
    CONSTRAINT chk_stock CHECK (quantity_in_stock >= 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_0900_ai_ci;



-- =====================================================
-- TABLE 5: CUSTOMERS
-- =====================================================

CREATE TABLE IF NOT EXISTS customers (
    customer_id INT NOT NULL AUTO_INCREMENT,
    customer_name VARCHAR(150) NOT NULL,
    phone VARCHAR(20) DEFAULT NULL,
    email VARCHAR(150) DEFAULT NULL,
    address TEXT,
    is_active TINYINT(1) DEFAULT 1,
    created_at TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (customer_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_0900_ai_ci;




-- =====================================================
-- TABLE 6: PURCHASES
-- =====================================================

CREATE TABLE IF NOT EXISTS purchases (
    purchase_id INT NOT NULL AUTO_INCREMENT,
    supplier_id INT NOT NULL,
    user_id INT NOT NULL,
    purchase_date TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
    total_amount DECIMAL(12,2) NOT NULL DEFAULT 0.00,
    status ENUM('PENDING','COMPLETED','CANCELLED') DEFAULT 'PENDING',
    notes TEXT,
    PRIMARY KEY (purchase_id),
    KEY fk_purchases_supplier (supplier_id),
    KEY fk_purchases_user (user_id),
    CONSTRAINT fk_purchases_supplier
        FOREIGN KEY (supplier_id) REFERENCES suppliers (supplier_id),
    CONSTRAINT fk_purchases_user
        FOREIGN KEY (user_id) REFERENCES users (user_id),
    CONSTRAINT chk_purchase_total CHECK (total_amount >= 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_0900_ai_ci;




-- =====================================================
-- TABLE 7: PURCHASE ITEMS
-- =====================================================

CREATE TABLE IF NOT EXISTS purchase_items (
    purchase_item_id INT NOT NULL AUTO_INCREMENT,
    purchase_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    unit_cost DECIMAL(10,2) NOT NULL,
    subtotal DECIMAL(12,2)
        GENERATED ALWAYS AS (quantity * unit_cost) STORED,
    PRIMARY KEY (purchase_item_id),
    KEY fk_purchase_items_purchase (purchase_id),
    KEY fk_purchase_items_product (product_id),
    CONSTRAINT fk_purchase_items_product
        FOREIGN KEY (product_id) REFERENCES products (product_id),
    CONSTRAINT fk_purchase_items_purchase
        FOREIGN KEY (purchase_id) REFERENCES purchases (purchase_id),
    CONSTRAINT chk_purchase_quantity CHECK (quantity > 0),
    CONSTRAINT chk_purchase_unit_cost CHECK (unit_cost >= 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_0900_ai_ci;




-- =====================================================
-- TABLE 8: SALES
-- =====================================================

CREATE TABLE IF NOT EXISTS sales (
    sale_id INT NOT NULL AUTO_INCREMENT,
    customer_id INT DEFAULT NULL,
    user_id INT NOT NULL,
    sale_date TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
    total_amount DECIMAL(12,2) NOT NULL DEFAULT 0.00,
    payment_method ENUM('CASH','CARD','UPI','BANK_TRANSFER') NOT NULL,
    status ENUM('COMPLETED','CANCELLED','REFUNDED') DEFAULT 'COMPLETED',
    notes TEXT,
    PRIMARY KEY (sale_id),
    KEY fk_sales_customer (customer_id),
    KEY fk_sales_user (user_id),
    CONSTRAINT fk_sales_customer
        FOREIGN KEY (customer_id) REFERENCES customers (customer_id),
    CONSTRAINT fk_sales_user
        FOREIGN KEY (user_id) REFERENCES users (user_id),
    CONSTRAINT chk_sales_total CHECK (total_amount >= 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_0900_ai_ci;




-- =====================================================
-- TABLE 9: SALE ITEMS
-- =====================================================

CREATE TABLE IF NOT EXISTS sale_items (
    sale_item_id INT NOT NULL AUTO_INCREMENT,
    sale_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    unit_price DECIMAL(10,2) NOT NULL,
    subtotal DECIMAL(10,2)
        GENERATED ALWAYS AS (quantity * unit_price) STORED,
    PRIMARY KEY (sale_item_id),
    KEY fk_sale_items_sale (sale_id),
    KEY fk_sale_items_product (product_id),
    CONSTRAINT fk_sale_items_product
        FOREIGN KEY (product_id) REFERENCES products (product_id),
    CONSTRAINT fk_sale_items_sale
        FOREIGN KEY (sale_id) REFERENCES sales (sale_id),
    CONSTRAINT chk_sale_quantity CHECK (quantity > 0),
    CONSTRAINT chk_sale_unit_price CHECK (unit_price >= 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_0900_ai_ci;




-- =====================================================
-- TABLE 10: STOCK MOVEMENTS
-- =====================================================

CREATE TABLE IF NOT EXISTS stock_movements (
    movement_id INT NOT NULL AUTO_INCREMENT,
    product_id INT NOT NULL,
    user_id INT NOT NULL,
    movement_type ENUM('PURCHASE','SALE','ADJUSTMENT','RETURN') NOT NULL,
    quantity INT NOT NULL,
    reference_id INT DEFAULT NULL,
    notes TEXT,
    movement_date TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (movement_id),
    KEY fk_stock_product (product_id),
    KEY fk_stock_user (user_id),
    CONSTRAINT fk_stock_product
        FOREIGN KEY (product_id) REFERENCES products (product_id),
    CONSTRAINT fk_stock_user
        FOREIGN KEY (user_id) REFERENCES users (user_id),
    CONSTRAINT chk_movement_quantity CHECK (quantity <> 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_0900_ai_ci;




-- =====================================================
-- TABLE 11: SALES RETURNS
-- =====================================================

CREATE TABLE IF NOT EXISTS sales_returns (
    return_id INT NOT NULL AUTO_INCREMENT,
    sale_id INT NOT NULL,
    user_id INT NOT NULL,
    return_date TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
    total_refund DECIMAL(12,2) NOT NULL DEFAULT 0.00,
    refund_method ENUM('CASH','CARD','UPI','BANK_TRANSFER') NOT NULL,
    status ENUM('COMPLETED','CANCELLED') NOT NULL DEFAULT 'COMPLETED',
    reason VARCHAR(255) DEFAULT NULL,
    notes TEXT,
    PRIMARY KEY (return_id),
    KEY fk_return_sale (sale_id),
    KEY fk_return_user (user_id),
    CONSTRAINT fk_return_sale
        FOREIGN KEY (sale_id) REFERENCES sales (sale_id),
    CONSTRAINT fk_return_user
        FOREIGN KEY (user_id) REFERENCES users (user_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_0900_ai_ci;




-- =====================================================
-- TABLE 12: SALES RETURN ITEMS
-- =====================================================

CREATE TABLE IF NOT EXISTS sales_return_items (
    return_item_id INT NOT NULL AUTO_INCREMENT,
    return_id INT NOT NULL,
    sale_item_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    unit_price DECIMAL(10,2) NOT NULL,
    subtotal DECIMAL(12,2)
        GENERATED ALWAYS AS (quantity * unit_price) STORED,
    PRIMARY KEY (return_item_id),
    KEY fk_return_item_return (return_id),
    KEY fk_return_item_sale_item (sale_item_id),
    KEY fk_return_item_product (product_id),
    CONSTRAINT fk_return_item_product
        FOREIGN KEY (product_id) REFERENCES products (product_id),
    CONSTRAINT fk_return_item_return
        FOREIGN KEY (return_id) REFERENCES sales_returns (return_id),
    CONSTRAINT fk_return_item_sale_item
        FOREIGN KEY (sale_item_id) REFERENCES sale_items (sale_item_id),
    CONSTRAINT chk_return_quantity CHECK (quantity > 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_0900_ai_ci;




-- =====================================================
-- TABLE 13: INVENTORY ADJUSTMENTS
-- =====================================================

CREATE TABLE IF NOT EXISTS inventory_adjustments (
    adjustment_id INT NOT NULL AUTO_INCREMENT,
    product_id INT NOT NULL,
    user_id INT NOT NULL,
    adjustment_type ENUM('INCREASE','DECREASE') NOT NULL,
    quantity INT NOT NULL,
    reason VARCHAR(255) NOT NULL,
    notes TEXT,
    adjustment_date TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (adjustment_id),
    KEY fk_adjustment_product (product_id),
    KEY fk_adjustment_user (user_id),
    CONSTRAINT fk_adjustment_product
        FOREIGN KEY (product_id) REFERENCES products (product_id),
    CONSTRAINT fk_adjustment_user
        FOREIGN KEY (user_id) REFERENCES users (user_id),
    CONSTRAINT chk_adjustment_quantity CHECK (quantity > 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_0900_ai_ci;





-- =====================================================
-- TABLE 14: AUDIT LOGS
-- =====================================================

CREATE TABLE IF NOT EXISTS audit_logs (
    log_id INT NOT NULL AUTO_INCREMENT,
    user_id INT DEFAULT NULL,
    action VARCHAR(100) NOT NULL,
    table_name VARCHAR(100) DEFAULT NULL,
    record_id INT DEFAULT NULL,
    old_values JSON DEFAULT NULL,
    new_values JSON DEFAULT NULL,
    ip_address VARCHAR(45) DEFAULT NULL,
    action_time TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (log_id),
    KEY fk_audit_user (user_id),
    CONSTRAINT fk_audit_user
        FOREIGN KEY (user_id) REFERENCES users (user_id)
        ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_0900_ai_ci;




-- =====================================================
-- TABLE 15: LOGIN ATTEMPTS
-- =====================================================

CREATE TABLE IF NOT EXISTS login_attempts (
    attempt_id INT NOT NULL AUTO_INCREMENT,
    user_name VARCHAR(50) NOT NULL,
    ip_address VARCHAR(45) DEFAULT NULL,
    attempt_time TIMESTAMP NULL DEFAULT CURRENT_TIMESTAMP,
    success TINYINT(1) NOT NULL,
    failure_reason VARCHAR(255) DEFAULT NULL,
    PRIMARY KEY (attempt_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
  COLLATE=utf8mb4_0900_ai_ci;




