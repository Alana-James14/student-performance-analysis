"""
Student management module for CRUD operations
"""

from typing import List, Dict, Any, Optional
from datetime import date, datetime
from src.database import Database


class StudentManager:
    """Manages student-related database operations"""
    
    def __init__(self, db: Database):
        """Initialize student manager
        
        Args:
            db: Database instance
        """
        self.db = db
    
    def add_student(self, name: str, class_name: str, section: str, 
                   roll_number: str, date_of_birth: Optional[str] = None) -> int:
        """Add a new student to the database
        
        Args:
            name: Student name
            class_name: Class/grade
            section: Section
            roll_number: Unique roll number
            date_of_birth: Date of birth (YYYY-MM-DD format)
            
        Returns:
            Student ID of newly added student
        """
        query = """
            INSERT INTO students (name, class, section, roll_number, date_of_birth)
            VALUES (?, ?, ?, ?, ?)
        """
        student_id = self.db.execute_update(
            query, 
            (name, class_name, section, roll_number, date_of_birth)
        )
        print(f"Student added successfully with ID: {student_id}")
        return student_id
    
    def get_student(self, student_id: int) -> Optional[Dict[str, Any]]:
        """Get student details by ID
        
        Args:
            student_id: Student ID
            
        Returns:
            Dictionary of student details or None
        """
        query = "SELECT * FROM students WHERE student_id = ?"
        results = self.db.execute_query(query, (student_id,))
        return dict(results[0]) if results else None
    
    def get_all_students(self) -> List[Dict[str, Any]]:
        """Get all students
        
        Returns:
            List of student dictionaries
        """
        query = "SELECT * FROM students ORDER BY class, section, roll_number"
        results = self.db.execute_query(query)
        return [dict(row) for row in results]
    
    def add_marks(self, student_id: int, subject: str, marks: float, 
                  max_marks: float, exam_type: str, exam_date: str) -> int:
        """Add marks for a student
        
        Args:
            student_id: Student ID
            subject: Subject name
            marks: Marks obtained
            max_marks: Maximum marks
            exam_type: Type of exam (e.g., 'Term1', 'Term2', 'Unit Test')
            exam_date: Date of exam (YYYY-MM-DD)
            
        Returns:
            Mark ID
        """
        query = """
            INSERT INTO marks (student_id, subject, marks, max_marks, exam_type, exam_date)
            VALUES (?, ?, ?, ?, ?, ?)
        """
        mark_id = self.db.execute_update(
            query,
            (student_id, subject, marks, max_marks, exam_type, exam_date)
        )
        print(f"Marks added successfully with ID: {mark_id}")
        return mark_id
    
    def get_student_marks(self, student_id: int, exam_type: Optional[str] = None) -> List[Dict[str, Any]]:
        """Get marks for a specific student
        
        Args:
            student_id: Student ID
            exam_type: Optional filter by exam type
            
        Returns:
            List of marks records
        """
        if exam_type:
            query = """
                SELECT * FROM marks 
                WHERE student_id = ? AND exam_type = ?
                ORDER BY exam_date DESC
            """
            results = self.db.execute_query(query, (student_id, exam_type))
        else:
            query = """
                SELECT * FROM marks 
                WHERE student_id = ?
                ORDER BY exam_date DESC
            """
            results = self.db.execute_query(query, (student_id,))
        
        return [dict(row) for row in results]
    
    def add_attendance(self, student_id: int, date_str: str, status: str) -> int:
        """Record attendance for a student
        
        Args:
            student_id: Student ID
            date_str: Date (YYYY-MM-DD)
            status: Attendance status ('Present', 'Absent', 'Late')
            
        Returns:
            Attendance ID
        """
        query = """
            INSERT OR REPLACE INTO attendance (student_id, date, status)
            VALUES (?, ?, ?)
        """
        attendance_id = self.db.execute_update(query, (student_id, date_str, status))
        return attendance_id
    
    def add_bulk_attendance(self, date_str: str, attendance_records: List[Dict[str, Any]]) -> int:
        """Add attendance for multiple students on a date
        
        Args:
            date_str: Date (YYYY-MM-DD)
            attendance_records: List of dicts with 'student_id' and 'status'
            
        Returns:
            Number of records added
        """
        query = """
            INSERT OR REPLACE INTO attendance (student_id, date, status)
            VALUES (?, ?, ?)
        """
        params_list = [(r['student_id'], date_str, r['status']) for r in attendance_records]
        count = self.db.execute_many(query, params_list)
        print(f"{count} attendance records added for {date_str}")
        return count
    
    def get_student_attendance(self, student_id: int, start_date: Optional[str] = None, 
                              end_date: Optional[str] = None) -> List[Dict[str, Any]]:
        """Get attendance records for a student
        
        Args:
            student_id: Student ID
            start_date: Optional start date filter (YYYY-MM-DD)
            end_date: Optional end date filter (YYYY-MM-DD)
            
        Returns:
            List of attendance records
        """
        if start_date and end_date:
            query = """
                SELECT * FROM attendance 
                WHERE student_id = ? AND date BETWEEN ? AND ?
                ORDER BY date DESC
            """
            results = self.db.execute_query(query, (student_id, start_date, end_date))
        else:
            query = """
                SELECT * FROM attendance 
                WHERE student_id = ?
                ORDER BY date DESC
            """
            results = self.db.execute_query(query, (student_id,))
        
        return [dict(row) for row in results]
    
    def update_student(self, student_id: int, **kwargs) -> bool:
        """Update student information
        
        Args:
            student_id: Student ID
            **kwargs: Fields to update (name, class, section, roll_number, date_of_birth)
            
        Returns:
            True if successful, False otherwise
        """
        allowed_fields = ['name', 'class', 'section', 'roll_number', 'date_of_birth']
        updates = {k: v for k, v in kwargs.items() if k in allowed_fields}
        
        if not updates:
            return False
        
        set_clause = ", ".join([f"{k} = ?" for k in updates.keys()])
        query = f"UPDATE students SET {set_clause} WHERE student_id = ?"
        
        params = list(updates.values()) + [student_id]
        rows_affected = self.db.execute_update(query, tuple(params))
        
        return rows_affected > 0
    
    def delete_student(self, student_id: int) -> bool:
        """Delete a student (cascades to marks and attendance)
        
        Args:
            student_id: Student ID
            
        Returns:
            True if successful, False otherwise
        """
        query = "DELETE FROM students WHERE student_id = ?"
        rows_affected = self.db.execute_update(query, (student_id,))
        return rows_affected > 0