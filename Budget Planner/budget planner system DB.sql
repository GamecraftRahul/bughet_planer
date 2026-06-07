

-- CREATE NEW DATABASE
CREATE DATABASE budget_management;
USE budget_management;

-- ========================= USERS TABLE =========================
CREATE TABLE user (
    user_id INT PRIMARY KEY,
    full_name VARCHAR(100),
    username VARCHAR(50),
    password VARCHAR(100)
);

-- SINGLE DEFAULT USER
INSERT INTO user (user_id, full_name, username, password) VALUES
(1, 'Default Student User', 'student', 'admin123');


-- ========================= PRODUCT TABLE =========================
CREATE TABLE products (
    product_id INT AUTO_INCREMENT PRIMARY KEY,
    product_name VARCHAR(100),
    category VARCHAR(50),
    price DECIMAL(10,2)
);

-- SAMPLE PRODUCTS (COMMON COLLEGE ITEMS)
INSERT INTO products (product_name, category, price) VALUES
('Notebook - 200 pages', 'Stationery', 60),
('Blue Pen', 'Stationery', 10),
('Geometry Box', 'Stationery', 120),
('Maggi Pack', 'Food', 15),
('Parle-G Biscuit', 'Food', 10),
('Shampoo Sachet', 'Daily Use', 3),
('Soap - Medium', 'Daily Use', 25),
('Milk - 500ml', 'Food', 30),
('Local Bus Ticket', 'Travel', 15),
('Mobile Recharge Pack', 'Recharge', 199);


-- ========================= EXPENSE TABLE =========================
CREATE TABLE expenses (
    expense_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    category VARCHAR(50),
    description VARCHAR(150),
    amount DECIMAL(10,2),
    date DATE,
    FOREIGN KEY (user_id) REFERENCES user(user_id)
);

-- ========================= EXPENSE DATA (LAST 5 MONTHS) =========================
-- College student lifestyle expenses
INSERT INTO expenses (user_id, category, description, amount, date) VALUES

-- JANUARY
(1, 'Food', 'Canteen lunch', 70, '2025-01-03'),
(1, 'Travel', 'Local bus pass', 300, '2025-01-05'),
(1, 'Recharge', 'Mobile recharge pack', 199, '2025-01-10'),
(1, 'Stationery', 'New notebook purchase', 60, '2025-01-12'),
(1, 'Other', 'Haircut', 80, '2025-01-15'),
(1, 'Food', 'Snacks & tea', 40, '2025-01-20'),

-- FEBRUARY
(1, 'Food', 'Hostel mess monthly', 2200, '2025-02-01'),
(1, 'Travel', 'Auto fare to college', 50, '2025-02-04'),
(1, 'Stationery', 'Pens and markers', 40, '2025-02-07'),
(1, 'Recharge', 'Data booster pack', 50, '2025-02-15'),
(1, 'Other', 'Movie with friends', 200, '2025-02-22'),

-- MARCH
(1, 'Food', 'Canteen breakfast', 35, '2025-03-03'),
(1, 'Travel', 'Monthly bus pass', 300, '2025-03-05'),
(1, 'Stationery', 'Project file & printed pages', 80, '2025-03-12'),
(1, 'Food', 'Evening snacks', 30, '2025-03-18'),
(1, 'Recharge', 'Mobile recharge pack', 199, '2025-03-25'),

-- APRIL
(1, 'Food', 'Groceries + fruits', 450, '2025-04-02'),
(1, 'Travel', 'Auto to coaching', 80, '2025-04-09'),
(1, 'Stationery', 'Practical journal', 90, '2025-04-11'),
(1, 'Food', 'Canteen lunch', 75, '2025-04-17'),
(1, 'Other', 'Gift for friend', 150, '2025-04-22'),

-- MAY
(1, 'Food', 'Hostel mess monthly', 2200, '2025-05-01'),
(1, 'Stationery', 'Exam pens & calculator battery', 120, '2025-05-05'),
(1, 'Travel', 'College auto fare', 60, '2025-05-14'),
(1, 'Recharge', 'Data pack', 100, '2025-05-18'),
(1, 'Food', 'Snacks & cold drink', 50, '2025-05-26');
