CREATE DATABASE IF NOT EXISTS hostel_db;
USE hostel_db;

-- Students Table
CREATE TABLE students (
    student_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    department VARCHAR(100),
    year INT,
    contact VARCHAR(15),
    email VARCHAR(100) UNIQUE,
    CONSTRAINT chk_email_format CHECK (email REGEXP '^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'),
    CONSTRAINT chk_year CHECK (year BETWEEN 1 AND 5)
);

-- Rooms Table
CREATE TABLE rooms (
    room_id INT AUTO_INCREMENT PRIMARY KEY,
    room_number VARCHAR(10) NOT NULL UNIQUE,
    capacity INT NOT NULL,
    current_occupancy INT DEFAULT 0,
    status ENUM('Available', 'Full') DEFAULT 'Available',
    CONSTRAINT chk_capacity CHECK (capacity > 0 AND capacity <= 8)
);

-- Allocations Table
CREATE TABLE allocations (
    allocation_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT,
    room_id INT,
    allocation_date DATE DEFAULT (CURRENT_DATE),
    FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE,
    FOREIGN KEY (room_id) REFERENCES rooms(room_id) ON DELETE CASCADE
);

-- Payments Table
CREATE TABLE payments (
    payment_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT,
    amount DECIMAL(10,2),
    payment_date DATE DEFAULT (CURRENT_DATE),
    payment_status ENUM('Pending', 'Completed') DEFAULT 'Pending',
    FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE
);

-- Add indexes for better performance
CREATE INDEX idx_allocations_student_id ON allocations(student_id);
CREATE INDEX idx_allocations_room_id ON allocations(room_id);
CREATE INDEX idx_payments_student_id ON payments(student_id);

-- Add triggers for automatic occupancy updates
DELIMITER $$

CREATE TRIGGER update_room_occupancy_after_allocation 
AFTER INSERT ON allocations
FOR EACH ROW
BEGIN
    UPDATE rooms 
    SET current_occupancy = current_occupancy + 1,
        status = IF(current_occupancy + 1 >= capacity, 'Full', 'Available')
    WHERE room_id = NEW.room_id;
END$$

CREATE TRIGGER update_room_occupancy_after_deallocation 
AFTER DELETE ON allocations
FOR EACH ROW
BEGIN
    UPDATE rooms 
    SET current_occupancy = current_occupancy - 1,
        status = IF(current_occupancy - 1 < capacity, 'Available', 'Full')
    WHERE room_id = OLD.room_id;
END$$

DELIMITER ;