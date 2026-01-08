"""
Main application file for Student Performance Analysis System
"""

import argparse
import os
from datetime import datetime
from src.database import Database
from src.student_manager import StudentManager
from src.analyzer import PerformanceAnalyzer


def init_system():
    """Initialize the database and load sample data"""
    db = Database()
    
    print("Initializing Student Performance Analysis System...")
    
    if not os.path.exists("database"):
        os.makedirs("database")
    
    if not os.path.exists("reports"):
        os.makedirs("reports")
    
    db.init_database()
    
    if db.get_table_count("students") == 0:
        print("Loading sample data...")
        db.load_sample_data()
    
    db.close()
    print("System initialized successfully!\n")


def generate_all_reports(exam_type=None):
    """Generate all performance reports"""
    db = Database()
    analyzer = PerformanceAnalyzer(db)
    
    print("\n" + "="*80)
    print(f"STUDENT PERFORMANCE ANALYSIS REPORT")
    if exam_type:
        print(f"Exam Type: {exam_type}")
    print(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*80 + "\n")
    
    # 1. Overall Performance
    averages = analyzer.calculate_student_averages(exam_type)
    analyzer.print_report(averages, "OVERALL STUDENT PERFORMANCE")
    
    # 2. Top Performers
    top_students = analyzer.get_top_performers(5, exam_type)
    analyzer.print_report(top_students, "TOP 5 PERFORMERS")
    
    # 3. Students Needing Attention
    weak_students = analyzer.get_students_needing_attention(60.0, exam_type)
    analyzer.print_report(weak_students, "STUDENTS REQUIRING ATTENTION (Below 60%)")
    
    # 4. Subject-wise Analysis
    subject_stats = analyzer.analyze_subject_performance(exam_type)
    analyzer.print_report(subject_stats, "SUBJECT-WISE PERFORMANCE ANALYSIS")
    
    # 5. Subject Toppers
    subject_toppers = analyzer.get_subject_toppers(exam_type)
    analyzer.print_report(subject_toppers, "SUBJECT TOPPERS")
    
    # 6. Weak Subjects
    weak_subjects = analyzer.identify_weak_subjects(65.0, exam_type)
    analyzer.print_report(weak_subjects, "SUBJECTS REQUIRING IMPROVEMENT (Below 65% Average)")
    
    # 7. Attendance Summary
    attendance = analyzer.get_attendance_summary()
    analyzer.print_report(attendance, "ATTENDANCE SUMMARY")
    
    # 8. Low Attendance Students
    low_attendance = analyzer.get_low_attendance_students(75.0)
    analyzer.print_report(low_attendance, "LOW ATTENDANCE STUDENTS (Below 75%)")
    
    db.close()


def add_student_interactive():
    """Interactive mode to add a student"""
    db = Database()
    manager = StudentManager(db)
    
    print("\n=== Add New Student ===")
    name = input("Enter student name: ").strip()
    class_name = input("Enter class: ").strip()
    section = input("Enter section: ").strip()
    roll_number = input("Enter roll number: ").strip()
    dob = input("Enter date of birth (YYYY-MM-DD) [Optional, press Enter to skip]: ").strip()
    
    if not dob:
        dob = None
    
    try:
        student_id = manager.add_student(name, class_name, section, roll_number, dob)
        print(f"\nStudent added successfully with ID: {student_id}")
    except Exception as e:
        print(f"\nError adding student: {e}")
    
    db.close()


def add_marks_interactive():
    """Interactive mode to add marks"""
    db = Database()
    manager = StudentManager(db)
    
    print("\n=== Add Marks ===")
    
    # Show all students
    students = manager.get_all_students()
    print("\nAvailable Students:")
    for s in students:
        print(f"ID: {s['student_id']}, Name: {s['name']}, Roll: {s['roll_number']}")
    
    student_id = int(input("\nEnter student ID: "))
    subject = input("Enter subject: ").strip()
    marks = float(input("Enter marks obtained: "))
    max_marks = float(input("Enter maximum marks: "))
    exam_type = input("Enter exam type (e.g., Term1, Unit Test): ").strip()
    exam_date = input("Enter exam date (YYYY-MM-DD): ").strip()
    
    try:
        manager.add_marks(student_id, subject, marks, max_marks, exam_type, exam_date)
        print("\nMarks added successfully!")
    except Exception as e:
        print(f"\nError adding marks: {e}")
    
    db.close()


def view_student_report():
    """View individual student report"""
    db = Database()
    manager = StudentManager(db)
    analyzer = PerformanceAnalyzer(db)
    
    # Show all students
    students = manager.get_all_students()
    print("\n=== Available Students ===")
    for s in students:
        print(f"ID: {s['student_id']}, Name: {s['name']}, Roll: {s['roll_number']}, Class: {s['class']}-{s['section']}")
    
    student_id = int(input("\nEnter student ID to view report: "))
    
    report = analyzer.generate_student_report(student_id)
    
    if not report:
        print("Student not found!")
        db.close()
        return
    
    # Print student report
    info = report['student_info']
    print("\n" + "="*80)
    print(f"STUDENT REPORT: {info['name']}")
    print("="*80)
    print(f"Roll Number: {info['roll_number']}")
    print(f"Class: {info['class']}-{info['section']}")
    print(f"Date of Birth: {info.get('date_of_birth', 'N/A')}")
    
    if report['performance']:
        perf = report['performance']
        print(f"\nOverall Performance:")
        print(f"  Total Marks: {perf['total_marks']:.2f}/{perf['total_max_marks']:.2f}")
        print(f"  Average Percentage: {perf['average_percentage']:.2f}%")
        print(f"  Class Rank: {perf['rank']}")
    
    if report['attendance']:
        att = report['attendance']
        print(f"\nAttendance:")
        print(f"  Present: {att['present_days']} days")
        print(f"  Absent: {att['absent_days']} days")
        print(f"  Total: {att['total_days']} days")
        print(f"  Attendance Percentage: {att['attendance_percentage']:.2f}%")
    
    if report['marks']:
        print("\nSubject-wise Marks:")
        for mark in report['marks']:
            print(f"  {mark['subject']}: {mark['marks']:.2f}/{mark['max_marks']:.2f} ({mark['percentage']:.2f}%)")
    
    print("="*80 + "\n")
    db.close()


def main():
    """Main application entry point"""
    parser = argparse.ArgumentParser(description='Student Performance Analysis System')
    parser.add_argument('--init-db', action='store_true', help='Initialize database with schema and sample data')
    parser.add_argument('--generate-reports', action='store_true', help='Generate all performance reports')
    parser.add_argument('--add-student', action='store_true', help='Add a new student')
    parser.add_argument('--add-marks', action='store_true', help='Add marks for a student')
    parser.add_argument('--view-student', action='store_true', help='View individual student report')
    parser.add_argument('--exam-type', type=str, help='Filter by exam type (e.g., Term1, Term2)')
    
    args = parser.parse_args()
    
    # If no arguments, show menu
    if not any(vars(args).values()):
        print("\n" + "="*80)
        print("STUDENT PERFORMANCE ANALYSIS SYSTEM".center(80))
        print("="*80)
        print("\n1. Initialize Database")
        print("2. Generate All Reports")
        print("3. Add New Student")
        print("4. Add Marks")
        print("5. View Student Report")
        print("6. Exit")
        
        choice = input("\nEnter your choice (1-6): ").strip()
        
        if choice == '1':
            init_system()
        elif choice == '2':
            generate_all_reports()
        elif choice == '3':
            add_student_interactive()
        elif choice == '4':
            add_marks_interactive()
        elif choice == '5':
            view_student_report()
        elif choice == '6':
            print("Exiting... Goodbye!")
        else:
            print("Invalid choice!")
        return
    
    # Handle command line arguments
    if args.init_db:
        init_system()
    
    if args.generate_reports:
        generate_all_reports(args.exam_type)
    
    if args.add_student:
        add_student_interactive()
    
    if args.add_marks:
        add_marks_interactive()
    
    if args.view_student:
        view_student_report()


if __name__ == "__main__":
    main()