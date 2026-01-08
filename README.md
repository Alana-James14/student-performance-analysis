# Student Performance Analysis System

A comprehensive Python-based system for analyzing student performance using SQL database storage and Pandas for data analysis.

## Features

- Store and manage student information, marks, and attendance
- Analyze student performance across subjects
- Identify top performers and weak subjects
- Generate detailed performance reports
- Calculate averages, pass/fail rates, and attendance statistics

## Technology Stack

- **Python 3.8+**
- **SQLite/MySQL** for database management
- **Pandas** for data analysis
- **Tabulate** for formatted reports

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/student-performance-analysis.git
cd student-performance-analysis
```

2. Install required packages:
```bash
pip install -r requirements.txt
```

3. Initialize the database:
```bash
python main.py --init-db
```

## Usage

### Run the complete analysis:
```bash
python main.py
```

### Available Commands:

```bash
# Add a new student
python main.py --add-student

# Add marks for a student
python main.py --add-marks

# Record attendance
python main.py --add-attendance

# Generate reports
python main.py --generate-reports

# View top performers
python main.py --top-students
```

## Database Schema

### Students Table
- student_id (Primary Key)
- name
- class
- section
- roll_number

### Marks Table
- mark_id (Primary Key)
- student_id (Foreign Key)
- subject
- marks
- max_marks
- exam_type
- exam_date

### Attendance Table
- attendance_id (Primary Key)
- student_id (Foreign Key)
- date
- status (Present/Absent)

## Sample Reports

The system generates the following reports:
1. Overall Class Performance
2. Subject-wise Analysis
3. Top Performers List
4. Students Requiring Attention
5. Attendance Summary

## Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

## License

MIT License