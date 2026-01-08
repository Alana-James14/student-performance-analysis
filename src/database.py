"""
Database connection and management module for Student Performance Analysis System
"""

import sqlite3
import os
from typing import Optional, List, Dict, Any


class Database:
    """Handles all database operations"""
    
    def __init__(self, db_path: str = "student_performance.db"):
        """Initialize database connection
        
        Args:
            db_path: Path to SQLite database file
        """
        self.db_path = db_path
        self.connection: Optional[sqlite3.Connection] = None
        
    def connect(self) -> sqlite3.Connection:
        """Establish database connection
        
        Returns:
            SQLite connection object
        """
        if self.connection is None:
            self.connection = sqlite3.connect(self.db_path)
            self.connection.row_factory = sqlite3.Row
        return self.connection
    
    def close(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()
            self.connection = None
    
    def execute_query(self, query: str, params: tuple = ()) -> List[sqlite3.Row]:
        """Execute SELECT query and return results
        
        Args:
            query: SQL query string
            params: Query parameters
            
        Returns:
            List of result rows
        """
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute(query, params)
        results = cursor.fetchall()
        return results
    
    def execute_update(self, query: str, params: tuple = ()) -> int:
        """Execute INSERT, UPDATE, or DELETE query
        
        Args:
            query: SQL query string
            params: Query parameters
            
        Returns:
            Number of affected rows or last inserted row ID
        """
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute(query, params)
        conn.commit()
        return cursor.lastrowid if cursor.lastrowid else cursor.rowcount
    
    def execute_many(self, query: str, params_list: List[tuple]) -> int:
        """Execute query with multiple parameter sets
        
        Args:
            query: SQL query string
            params_list: List of parameter tuples
            
        Returns:
            Number of affected rows
        """
        conn = self.connect()
        cursor = conn.cursor()
        cursor.executemany(query, params_list)
        conn.commit()
        return cursor.rowcount
    
    def init_database(self, schema_file: str = "database/schema.sql"):
        """Initialize database with schema
        
        Args:
            schema_file: Path to SQL schema file
        """
        if not os.path.exists(schema_file):
            raise FileNotFoundError(f"Schema file not found: {schema_file}")
        
        with open(schema_file, 'r') as f:
            schema = f.read()
        
        conn = self.connect()
        cursor = conn.cursor()
        cursor.executescript(schema)
        conn.commit()
        print(f"Database initialized successfully at {self.db_path}")
    
    def load_sample_data(self, data_file: str = "database/sample_data.sql"):
        """Load sample data into database
        
        Args:
            data_file: Path to SQL data file
        """
        if not os.path.exists(data_file):
            raise FileNotFoundError(f"Data file not found: {data_file}")
        
        with open(data_file, 'r') as f:
            data = f.read()
        
        conn = self.connect()
        cursor = conn.cursor()
        cursor.executescript(data)
        conn.commit()
        print("Sample data loaded successfully")
    
    def table_exists(self, table_name: str) -> bool:
        """Check if a table exists in the database
        
        Args:
            table_name: Name of the table
            
        Returns:
            True if table exists, False otherwise
        """
        query = """
            SELECT name FROM sqlite_master 
            WHERE type='table' AND name=?
        """
        results = self.execute_query(query, (table_name,))
        return len(results) > 0
    
    def get_table_count(self, table_name: str) -> int:
        """Get number of records in a table
        
        Args:
            table_name: Name of the table
            
        Returns:
            Number of records
        """
        query = f"SELECT COUNT(*) as count FROM {table_name}"
        result = self.execute_query(query)
        return result[0]['count'] if result else 0


if __name__ == "__main__":
    # Test database connection
    db = Database()
    db.init_database()
    print("Database module test successful!")