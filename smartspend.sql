
CREATE DATABASE IF NOT EXISTS smartspend;

USE smartspend;

CREATE TABLE IF NOT EXISTS transactions (

    id INT AUTO_INCREMENT PRIMARY KEY,

    type VARCHAR(20) NOT NULL,

    category VARCHAR(100) NOT NULL,

    amount DECIMAL(10,2) NOT NULL,

    description TEXT,

    transaction_date DATE NOT NULL

);
