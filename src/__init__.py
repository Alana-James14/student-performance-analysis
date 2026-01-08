"""
Student Performance Analysis System
A comprehensive system for managing and analyzing student performance data
"""

__version__ = "1.0.0"
__author__ = "Your Name"
__email__ = "your.email@example.com"

from src.database import Database
from src.student_manager import StudentManager
from src.analyzer import PerformanceAnalyzer

__all__ = ['Database', 'StudentManager', 'PerformanceAnalyzer']