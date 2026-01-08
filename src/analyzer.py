"""
Analysis module using Pandas for student performance analysis
"""

import pandas as pd
from typing import Dict, List, Any, Optional
from datetime import datetime, date
from src.database import Database
from tabulate import tabulate


class PerformanceAnalyzer:
    """Analyzes student performance data using Pandas"""
    
    def __init__(self, db: Database):
        """Initialize analyzer
        
        Args:
            db: Database instance
        """
        self.db = db
    
    def get_all_marks_df(self, exam_type: Optional[str] = None) -> pd.DataFrame:
        """Get all marks as a Pandas DataFrame
        
        Args:
            exam_type: Optional filter by exam type
            
        Returns:
            DataFrame with all marks data
        """
        if exam_type:
            query = """
                SELECT s.student_id, s.name, s.class, s.section, s.roll_number,
                       m.subject, m.marks, m.max_marks, m.exam_type, m.exam_date
                FROM students s
                JOIN marks m ON s.student_id = m.student_id
                WHERE m.exam_type = ?
                ORDER BY s.roll_number, m.subject
            """
            results = self.db.execute_query(query, (exam_type,))
        else:
            query = """
                SELECT s.student_id, s.name, s.class, s.section, s.roll_number,
                       m.subject, m.marks, m.max_marks, m.exam_type, m.exam_date
                FROM students s
                JOIN marks m ON s.student_id = m.student_id
                ORDER BY s.roll_number, m.subject
            """
            results = self.db.execute_query(query)
        
        df = pd.DataFrame([dict(row) for row in results])
        if not df.empty:
            df['percentage'] = (df['marks'] / df['max_marks']) * 100
        return df
    
    def calculate_student_averages(self, exam_type: Optional[str] = None) -> pd.DataFrame:
        """Calculate average marks for each student
        
        Args:
            exam_type: Optional filter by exam type
            
        Returns:
            DataFrame with student averages
        """
        df = self.get_all_marks_df(exam_type)
        
        if df.empty:
            return pd.DataFrame()
        
        averages = df.groupby(['student_id', 'name', 'roll_number']).agg({
            'marks': 'sum',
            'max_marks': 'sum',
            'percentage': 'mean'
        }).reset_index()
        
        averages.columns = ['student_id', 'name', 'roll_number', 'total_marks', 
                           'total_max_marks', 'average_percentage']
        averages = averages.sort_values('average_percentage', ascending=False)
        averages['rank'] = range(1, len(averages) + 1)
        
        return averages
    
    def get_top_performers(self, n: int = 5, exam_type: Optional[str] = None) -> pd.DataFrame:
        """Get top performing students
        
        Args:
            n: Number of top students to return
            exam_type: Optional filter by exam type
            
        Returns:
            DataFrame with top performers
        """
        averages = self.calculate_student_averages(exam_type)
        return averages.head(n)
    
    def get_students_needing_attention(self, threshold: float = 60.0, 
                                      exam_type: Optional[str] = None) -> pd.DataFrame:
        """Get students scoring below threshold
        
        Args:
            threshold: Percentage threshold
            exam_type: Optional filter by exam type
            
        Returns:
            DataFrame with students needing attention
        """
        averages = self.calculate_student_averages(exam_type)
        if averages.empty:
            return pd.DataFrame()
        
        return averages[averages['average_percentage'] < threshold]
    
    def analyze_subject_performance(self, exam_type: Optional[str] = None) -> pd.DataFrame:
        """Analyze performance by subject
        
        Args:
            exam_type: Optional filter by exam type
            
        Returns:
            DataFrame with subject-wise analysis
        """
        df = self.get_all_marks_df(exam_type)
        
        if df.empty:
            return pd.DataFrame()
        
        subject_stats = df.groupby('subject').agg({
            'percentage': ['mean', 'median', 'min', 'max', 'std'],
            'student_id': 'count'
        }).reset_index()
        
        subject_stats.columns = ['subject', 'avg_percentage', 'median_percentage', 
                                'min_percentage', 'max_percentage', 'std_dev', 'student_count']
        subject_stats = subject_stats.sort_values('avg_percentage', ascending=False)
        
        return subject_stats
    
    def identify_weak_subjects(self, threshold: float = 65.0, 
                              exam_type: Optional[str] = None) -> pd.DataFrame:
        """Identify subjects with low average performance
        
        Args:
            threshold: Average percentage threshold
            exam_type: Optional filter by exam type
            
        Returns:
            DataFrame with weak subjects
        """
        subject_stats = self.analyze_subject_performance(exam_type)
        if subject_stats.empty:
            return pd.DataFrame()
        
        return subject_stats[subject_stats['avg_percentage'] < threshold]
    
    def get_subject_toppers(self, exam_type: Optional[str] = None) -> pd.DataFrame:
        """Get top scorer in each subject
        
        Args:
            exam_type: Optional filter by exam type
            
        Returns:
            DataFrame with subject toppers
        """
        df = self.get_all_marks_df(exam_type)
        
        if df.empty:
            return pd.DataFrame()
        
        toppers = df.loc[df.groupby('subject')['marks'].idxmax()]
        return toppers[['subject', 'name', 'marks', 'max_marks', 'percentage']].sort_values('subject')
    
    def get_attendance_summary(self) -> pd.DataFrame:
        """Get attendance summary for all students
        
        Returns:
            DataFrame with attendance statistics
        """
        query = """
            SELECT s.student_id, s.name, s.roll_number,
                   COUNT(a.attendance_id) as total_days,
                   SUM(CASE WHEN a.status = 'Present' THEN 1 ELSE 0 END) as present_days,
                   SUM(CASE WHEN a.status = 'Absent' THEN 1 ELSE 0 END) as absent_days,
                   SUM(CASE WHEN a.status = 'Late' THEN 1 ELSE 0 END) as late_days
            FROM students s
            LEFT JOIN attendance a ON s.student_id = a.student_id
            GROUP BY s.student_id, s.name, s.roll_number
            ORDER BY s.roll_number
        """
        results = self.db.execute_query(query)
        df = pd.DataFrame([dict(row) for row in results])
        
        if not df.empty and df['total_days'].sum() > 0:
            df['attendance_percentage'] = (df['present_days'] / df['total_days']) * 100
            df['attendance_percentage'] = df['attendance_percentage'].fillna(0)
        else:
            df['attendance_percentage'] = 0
        
        return df
    
    def get_low_attendance_students(self, threshold: float = 75.0) -> pd.DataFrame:
        """Get students with attendance below threshold
        
        Args:
            threshold: Attendance percentage threshold
            
        Returns:
            DataFrame with low attendance students
        """
        attendance_df = self.get_attendance_summary()
        if attendance_df.empty:
            return pd.DataFrame()
        
        return attendance_df[attendance_df['attendance_percentage'] < threshold]
    
    def generate_student_report(self, student_id: int, exam_type: Optional[str] = None) -> Dict[str, Any]:
        """Generate comprehensive report for a student
        
        Args:
            student_id: Student ID
            exam_type: Optional filter by exam type
            
        Returns:
            Dictionary with student report data
        """
        # Get student info
        query = "SELECT * FROM students WHERE student_id = ?"
        student = self.db.execute_query(query, (student_id,))
        if not student:
            return {}
        
        student_info = dict(student[0])
        
        # Get marks
        df = self.get_all_marks_df(exam_type)
        student_marks = df[df['student_id'] == student_id]
        
        # Get attendance
        attendance_df = self.get_attendance_summary()
        student_attendance = attendance_df[attendance_df['student_id'] == student_id]
        
        # Calculate overall performance
        averages = self.calculate_student_averages(exam_type)
        student_avg = averages[averages['student_id'] == student_id]
        
        return {
            'student_info': student_info,
            'marks': student_marks.to_dict('records'),
            'attendance': student_attendance.to_dict('records')[0] if not student_attendance.empty else {},
            'performance': student_avg.to_dict('records')[0] if not student_avg.empty else {}
        }
    
    def print_report(self, df: pd.DataFrame, title: str):
        """Print formatted report
        
        Args:
            df: DataFrame to print
            title: Report title
        """
        print("\n" + "="*80)
        print(f"{title:^80}")
        print("="*80)
        
        if df.empty:
            print("No data available")
        else:
            print(tabulate(df, headers='keys', tablefmt='grid', showindex=False, floatfmt='.2f'))
        print("="*80 + "\n")