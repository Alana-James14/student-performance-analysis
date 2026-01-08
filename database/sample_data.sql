-- Sample data for testing the Student Performance Analysis System

-- Insert sample students
INSERT INTO students (name, class, section, roll_number, date_of_birth) VALUES
('Rahul Sharma', '10', 'A', 'R001', '2008-05-15'),
('Priya Singh', '10', 'A', 'R002', '2008-07-22'),
('Amit Kumar', '10', 'A', 'R003', '2008-03-10'),
('Sneha Patel', '10', 'B', 'R004', '2008-09-18'),
('Vikram Reddy', '10', 'B', 'R005', '2008-11-25'),
('Ananya Gupta', '10', 'B', 'R006', '2008-01-30'),
('Rohan Verma', '10', 'A', 'R007', '2008-06-12'),
('Kavya Nair', '10', 'A', 'R008', '2008-08-05'),
('Arjun Mehta', '10', 'B', 'R009', '2008-04-20'),
('Ishita Joshi', '10', 'B', 'R010', '2008-10-15');

-- Insert sample marks for Term 1 Exam
INSERT INTO marks (student_id, subject, marks, max_marks, exam_type, exam_date) VALUES
-- Student 1 - Rahul Sharma
(1, 'Mathematics', 85, 100, 'Term1', '2024-10-15'),
(1, 'Science', 78, 100, 'Term1', '2024-10-16'),
(1, 'English', 72, 100, 'Term1', '2024-10-17'),
(1, 'Social Studies', 80, 100, 'Term1', '2024-10-18'),
(1, 'Hindi', 75, 100, 'Term1', '2024-10-19'),

-- Student 2 - Priya Singh
(2, 'Mathematics', 92, 100, 'Term1', '2024-10-15'),
(2, 'Science', 88, 100, 'Term1', '2024-10-16'),
(2, 'English', 85, 100, 'Term1', '2024-10-17'),
(2, 'Social Studies', 90, 100, 'Term1', '2024-10-18'),
(2, 'Hindi', 82, 100, 'Term1', '2024-10-19'),

-- Student 3 - Amit Kumar
(3, 'Mathematics', 65, 100, 'Term1', '2024-10-15'),
(3, 'Science', 70, 100, 'Term1', '2024-10-16'),
(3, 'English', 68, 100, 'Term1', '2024-10-17'),
(3, 'Social Studies', 72, 100, 'Term1', '2024-10-18'),
(3, 'Hindi', 66, 100, 'Term1', '2024-10-19'),

-- Student 4 - Sneha Patel
(4, 'Mathematics', 78, 100, 'Term1', '2024-10-15'),
(4, 'Science', 82, 100, 'Term1', '2024-10-16'),
(4, 'English', 80, 100, 'Term1', '2024-10-17'),
(4, 'Social Studies', 85, 100, 'Term1', '2024-10-18'),
(4, 'Hindi', 79, 100, 'Term1', '2024-10-19'),

-- Student 5 - Vikram Reddy
(5, 'Mathematics', 55, 100, 'Term1', '2024-10-15'),
(5, 'Science', 60, 100, 'Term1', '2024-10-16'),
(5, 'English', 58, 100, 'Term1', '2024-10-17'),
(5, 'Social Studies', 62, 100, 'Term1', '2024-10-18'),
(5, 'Hindi', 56, 100, 'Term1', '2024-10-19'),

-- Student 6 - Ananya Gupta
(6, 'Mathematics', 95, 100, 'Term1', '2024-10-15'),
(6, 'Science', 92, 100, 'Term1', '2024-10-16'),
(6, 'English', 88, 100, 'Term1', '2024-10-17'),
(6, 'Social Studies', 93, 100, 'Term1', '2024-10-18'),
(6, 'Hindi', 90, 100, 'Term1', '2024-10-19'),

-- Student 7 - Rohan Verma
(7, 'Mathematics', 72, 100, 'Term1', '2024-10-15'),
(7, 'Science', 75, 100, 'Term1', '2024-10-16'),
(7, 'English', 70, 100, 'Term1', '2024-10-17'),
(7, 'Social Studies', 74, 100, 'Term1', '2024-10-18'),
(7, 'Hindi', 71, 100, 'Term1', '2024-10-19'),

-- Student 8 - Kavya Nair
(8, 'Mathematics', 88, 100, 'Term1', '2024-10-15'),
(8, 'Science', 85, 100, 'Term1', '2024-10-16'),
(8, 'English', 82, 100, 'Term1', '2024-10-17'),
(8, 'Social Studies', 87, 100, 'Term1', '2024-10-18'),
(8, 'Hindi', 84, 100, 'Term1', '2024-10-19'),

-- Student 9 - Arjun Mehta
(9, 'Mathematics', 68, 100, 'Term1', '2024-10-15'),
(9, 'Science', 72, 100, 'Term1', '2024-10-16'),
(9, 'English', 65, 100, 'Term1', '2024-10-17'),
(9, 'Social Studies', 70, 100, 'Term1', '2024-10-18'),
(9, 'Hindi', 67, 100, 'Term1', '2024-10-19'),

-- Student 10 - Ishita Joshi
(10, 'Mathematics', 80, 100, '