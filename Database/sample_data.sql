USE hostel_db;

INSERT INTO students (name, department, year, contact, email) VALUES
('Ravi Kumar', 'CSE', 2, '9876543210', 'ravi@example.com'),
('Priya Sharma', 'ECE', 3, '7896541230', 'priya@example.com'),
('Arjun Reddy', 'MECH', 1, '9988776655', 'arjun@example.com'),
('Sneha Patel', 'CIVIL', 4, '8877665544', 'sneha@example.com'),
('Vikram Singh', 'ECE', 2, '7766554433', 'vikram@example.com');

INSERT INTO rooms (room_number, capacity, current_occupancy, status) VALUES
('A101', 2, 1, 'Available'),
('A102', 2, 2, 'Full'),
('B201', 1, 0, 'Available'),
('C301', 3, 2, 'Available'),
('D401', 2, 0, 'Available');

INSERT INTO allocations (student_id, room_id) VALUES
(1, 1),
(2, 2),
(3, 3),
(4, 4),
(5, 4);

INSERT INTO payments (student_id, amount, payment_status, payment_date) VALUES
(1, 5000.00, 'Completed', '2025-01-15'),
(2, 4800.00, 'Pending', '2025-02-20'),
(3, 5200.00, 'Completed', '2025-01-10'),
(4, 4900.00, 'Pending', '2025-03-05'),
(5, 5100.00, 'Completed', '2025-02-28'),
(1, 1000.00, 'Completed', '2025-03-10'),
(3, 1200.00, 'Pending', '2025-03-15');