import pandas as pd
import numpy as np
import sqlite3
import csv
from datetime import date
from pathlib import Path

DATABASE_FILE = "employee_management.db"

def connect_to_database(database_file):
    """Create and return a connection to the SQLite database."""
    connection = sqlite3.connect(database_file)
    # Enforce foreign-key constraints in SQLite.
    connection.execute("PRAGMA foreign_keys = ON")
    return connection

 
def create_tables(connection):
    """Create department and employee tables."""
    cursor = connection.cursor()

    # Create Departments table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS departments (
            department_id INTEGER PRIMARY KEY,
            department_name TEXT NOT NULL UNIQUE,
            location TEXT NOT NULL
        )
    """)

    # Create Employees table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            employee_id INTEGER PRIMARY KEY,
            employee_name TEXT NOT NULL,
            department_id INTEGER,
            salary REAL,
            experience INTEGER,
            rating REAL,
            FOREIGN KEY (department_id)
                REFERENCES departments(department_id)
        )
    """)

    connection.commit()
    print("Tables created successfully.")

def insert_departments(connection):
    """Insert department records using executemany."""
    departments = [
        (1, "IT", "Bangalore"),
        (2, "HR", "Chennai"),
        (3, "Finance", "Hyderabad"),
        (4, "Sales", "Mumbai"),
    ]

    connection.executemany(
        """
        INSERT OR IGNORE INTO departments
        (department_id, department_name, location)
        VALUES (?, ?, ?)
        """,
        departments,
    )
    connection.commit()
    print("Department records inserted successfully.")

 
def insert_employees(connection):
    """Insert employee records using a parameterized query."""
    employees = [
        (101, "Alice", 1, 45000, 2, 4.5),
        (102, "Bob", 2, 60000, 5, 3.8),
        (103, "Charlie", 3, 80000, 8, 4.9),
        (104, "David", 1, 50000, 3, 4.2),
        (105, "Eva", 4, 70000, 6, 3.5),
        (106, "Frank", 1, 100000, 10, 4.8),
    ]
    connection.executemany(
        """
        INSERT OR IGNORE INTO employees
        (
            employee_id,
            employee_name,
            department_id,
            salary,
            experience,
            rating
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        employees,
    )
    connection.commit()


 
    print("Employee records inserted successfully.")

 
def display_all_employees(connection):
    """Display all employee records."""
    query = """
        SELECT
            employee_id,
            employee_name,
            department_id,
            salary,
            experience,
            rating
        FROM employees
        ORDER BY employee_id
    """
    employee_df = pd.read_sql_query(query, connection)
    print("\nAll Employees")
    print("-" * 70)
    print(employee_df.to_string(index=False))

def display_employee_details_with_department(connection):
    """Join employees and departments."""
    query = """
        SELECT
            e.employee_id,
            e.employee_name,
            d.department_name,
            d.location,
            e.salary,
            e.experience,
            e.rating
        FROM employees AS e
        INNER JOIN departments AS d
            ON e.department_id = d.department_id
        ORDER BY e.employee_id
    """
    result_df = pd.read_sql_query(query, connection)
    print("\nEmployee Details with Department")
    print("-" * 70)
    print(result_df.to_string(index=False))

 
def filter_employees_by_salary(connection, minimum_salary):
    """Find employees earning more than the specified salary."""
    query = """
        SELECT
            employee_id,
            employee_name,
            salary,
            rating
        FROM employees
        WHERE salary > ?
        ORDER BY salary DESC
    """
    result_df = pd.read_sql_query(
        query,
        connection,
        params=(minimum_salary,),
    )
    print(f"\nEmployees Earning More Than {minimum_salary:,.2f}")
    print("-" * 70)
    print(result_df.to_string(index=False))

def update_employee_salary(connection, employee_id, increment_percentage):
    """Increase an employee's salary."""
    cursor = connection.cursor()
    cursor.execute(
        """
        UPDATE employees
        SET salary = salary + (salary * ? / 100)
        WHERE employee_id = ?
        """,
        (increment_percentage, employee_id),
    )
    connection.commit()
    if cursor.rowcount > 0:
        print(
            f"\nSalary updated for employee {employee_id} "
            f"by {increment_percentage}%."
        )
    else:
        print("\nEmployee not found. No salary was updated.")

 
def update_employee_rating(connection, employee_id, new_rating):
    """Update an employee's performance rating."""
    if not 1 <= new_rating <= 5:
        raise ValueError("Rating must be between 1 and 5.")
    cursor = connection.cursor()
    cursor.execute(
        """
        UPDATE employees
        SET rating = ?
        WHERE employee_id = ?
        """,
        (new_rating, employee_id),
    )
    connection.commit()
    print(f"Rating updated for employee {employee_id}.")



     


if __name__ == "__main__":

    connection = connect_to_database(DATABASE_FILE)

    create_tables(connection)

    insert_departments(connection)

    insert_employees(connection)

    display_all_employees(connection)

    display_employee_details_with_department(connection)

    filter_employees_by_salary(connection, 50000)

    update_employee_salary(connection, 101, 10)

    connection.close()     


