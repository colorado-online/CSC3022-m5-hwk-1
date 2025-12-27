-- Filename: m5_hwk_1.sql
-- Author: Colorado Online
-- Student Name: [Enter your full name here]

CREATE DATABASE m5hwk1db;
USE m5hwk1db;

CREATE TABLE offshore_accounts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    owner_name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    bank_name VARCHAR(100) NOT NULL,
    balance DECIMAL(15,2) NOT NULL DEFAULT 0.00
);

INSERT INTO offshore_accounts (owner_name, email, bank_name, balance) VALUES
('Alice Johnson', 'alice.johnson@example.com', 'Swiss Bank Corp', 1250000.50),
('Robert Smith', 'robert.smith@example.com', 'Cayman Financial', 850000.00),
('Maria Lopez', 'maria.lopez@example.com', 'Panama Trust', 432500.75),
('James Carter', 'james.carter@example.com', 'Bermuda Holdings', 2100000.00),
('Sophia Nguyen', 'sophia.nguyen@example.com', 'Luxembourg Private', 1000250.25);

-- TODO: modify how this user is created by adding an account lockout policy
CREATE USER 'm5hwk1'@'%' IDENTIFIED BY 'Easy123';

GRANT ALL PRIVILEGES ON m5hwk1db.* TO 'm5hwk1'@'%';
