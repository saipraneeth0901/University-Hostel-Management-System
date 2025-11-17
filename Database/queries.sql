USE hostel_db;

-- List all students with their room numbers
SELECT s.name, r.room_number 
FROM students s 
JOIN allocations a ON s.student_id = a.student_id
JOIN rooms r ON a.room_id = r.room_id;

-- List all rooms with availability
SELECT room_number, capacity, current_occupancy, status FROM rooms;

-- Check pending payments
SELECT s.name, p.amount, p.payment_status 
FROM students s 
JOIN payments p ON s.student_id = p.student_id 
WHERE p.payment_status = 'Pending';
