
USE hostel_db;

DELIMITER $$

CREATE PROCEDURE allocate_room(IN stud_id INT, IN room_num VARCHAR(10))
BEGIN
    DECLARE r_id INT;
    SELECT room_id INTO r_id FROM rooms WHERE room_number = room_num;

    IF r_id IS NOT NULL THEN
        INSERT INTO allocations(student_id, room_id) VALUES (stud_id, r_id);
        UPDATE rooms 
        SET current_occupancy = current_occupancy + 1 
        WHERE room_id = r_id;
        
        UPDATE rooms 
        SET status = IF(current_occupancy >= capacity, 'Full', 'Available') 
        WHERE room_id = r_id;
    END IF;
END$$

DELIMITER ;
