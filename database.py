import sqlite3
from sqlite3 import Error
import re

# Database configuration
DB_NAME = 'employees.db'

def create_connection():
    """Create a database connection to SQLite database."""
    try:
        conn = sqlite3.connect(DB_NAME)
        return conn
    except Error as e:
        print(f"Database connection error: {e}")
        return None

def create_table():
    """Create the employees table if it doesn't exist."""
    try:
        conn = create_connection()
        if conn is None:
            print("Error: Could not create database connection")
            return False
        
        cursor = conn.cursor()
        
        # Create table with constraints
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS employees (
                emp_id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                department TEXT NOT NULL,
                salary REAL NOT NULL
            )
        ''')
        
        conn.commit()
        print("✓ Database table initialized successfully")
        return True
    except Error as e:
        print(f"Error creating table: {e}")
        return False
    finally:
        if conn:
            conn.close()

def validate_email(email):
    """Validate email format."""
    pattern = r'^[^@]+@[^@]+$'
    return re.match(pattern, email) is not None

def validate_salary(salary):
    """Validate that salary is numeric and positive."""
    try:
        salary_float = float(salary)
        return salary_float > 0
    except ValueError:
        return False

def is_duplicate_id(emp_id):
    """Check if employee ID already exists."""
    try:
        conn = create_connection()
        if conn is None:
            return False
        
        cursor = conn.cursor()
        cursor.execute('SELECT emp_id FROM employees WHERE emp_id = ?', (emp_id,))
        result = cursor.fetchone()
        return result is not None
    except Error as e:
        print(f"Error checking duplicate ID: {e}")
        return False
    finally:
        if conn:
            conn.close()

def is_duplicate_email(email):
    """Check if email already exists."""
    try:
        conn = create_connection()
        if conn is None:
            return False
        
        cursor = conn.cursor()
        cursor.execute('SELECT email FROM employees WHERE email = ?', (email,))
        result = cursor.fetchone()
        return result is not None
    except Error as e:
        print(f"Error checking duplicate email: {e}")
        return False
    finally:
        if conn:
            conn.close()

def add_employee(emp_id, name, email, department, salary):
    """Add a new employee to the database."""
    # Validate inputs
    if not name or not name.strip():
        print("✗ Error: Name cannot be empty")
        return False
    
    if not email or not email.strip():
        print("✗ Error: Email cannot be empty")
        return False
    
    if not validate_email(email):
        print("✗ Error: Invalid email format (must contain '@')")
        return False
    
    if not department or not department.strip():
        print("✗ Error: Department cannot be empty")
        return False
    
    if not validate_salary(salary):
        print("✗ Error: Salary must be a positive number")
        return False
    
    # Check for duplicate ID
    if is_duplicate_id(emp_id):
        print(f"✗ Error: Employee ID {emp_id} already exists")
        return False
    
    # Check for duplicate email
    if is_duplicate_email(email):
        print(f"✗ Error: Email {email} already registered")
        return False
    
    try:
        conn = create_connection()
        if conn is None:
            print("Error: Could not create database connection")
            return False
        
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO employees (emp_id, name, email, department, salary)
            VALUES (?, ?, ?, ?, ?)
        ''', (emp_id, name.strip(), email.strip(), department.strip(), float(salary)))
        
        conn.commit()
        print(f"✓ Employee {name} added successfully (ID: {emp_id})")
        return True
    except Error as e:
        print(f"✗ Database error while adding employee: {e}")
        return False
    finally:
        if conn:
            conn.close()

def view_employees():
    """Display all employees in table format."""
    try:
        conn = create_connection()
        if conn is None:
            print("Error: Could not create database connection")
            return False
        
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM employees ORDER BY emp_id')
        employees = cursor.fetchall()
        
        if not employees:
            print("\n✗ No employees found in the database")
            return False
        
        # Display in table format
        print("\n" + "="*90)
        print(f"{'ID':<8} {'Name':<20} {'Email':<25} {'Department':<15} {'Salary':<10}")
        print("="*90)
        
        for emp in employees:
            emp_id, name, email, department, salary = emp
            print(f"{emp_id:<8} {name:<20} {email:<25} {department:<15} ${salary:,.2f}")
        
        print("="*90)
        print(f"Total employees: {len(employees)}")
        return True
    except Error as e:
        print(f"✗ Database error while fetching employees: {e}")
        return False
    finally:
        if conn:
            conn.close()

def search_employee(emp_id):
    """Search for an employee by ID."""
    try:
        conn = create_connection()
        if conn is None:
            print("Error: Could not create database connection")
            return False
        
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM employees WHERE emp_id = ?', (emp_id,))
        employee = cursor.fetchone()
        
        if not employee:
            print(f"\n✗ Employee with ID {emp_id} not found")
            return False
        
        # Display employee details
        emp_id, name, email, department, salary = employee
        print("\n" + "="*90)
        print(f"{'ID':<8} {'Name':<20} {'Email':<25} {'Department':<15} {'Salary':<10}")
        print("="*90)
        print(f"{emp_id:<8} {name:<20} {email:<25} {department:<15} ${salary:,.2f}")
        print("="*90)
        return True
    except Error as e:
        print(f"✗ Database error while searching employee: {e}")
        return False
    finally:
        if conn:
            conn.close()

def update_employee(emp_id, **kwargs):
    """Update employee details. Only update provided fields."""
    try:
        conn = create_connection()
        if conn is None:
            print("Error: Could not create database connection")
            return False
        
        cursor = conn.cursor()
        
        # Check if employee exists
        cursor.execute('SELECT * FROM employees WHERE emp_id = ?', (emp_id,))
        employee = cursor.fetchone()
        
        if not employee:
            print(f"✗ Employee with ID {emp_id} not found")
            return False
        
        # Validate inputs if provided
        if 'name' in kwargs and (not kwargs['name'] or not kwargs['name'].strip()):
            print("✗ Error: Name cannot be empty")
            return False
        
        if 'email' in kwargs:
            if not kwargs['email'] or not kwargs['email'].strip():
                print("✗ Error: Email cannot be empty")
                return False
            if not validate_email(kwargs['email']):
                print("✗ Error: Invalid email format (must contain '@')")
                return False
            if is_duplicate_email(kwargs['email']):
                print(f"✗ Error: Email {kwargs['email']} already registered")
                return False
        
        if 'department' in kwargs and (not kwargs['department'] or not kwargs['department'].strip()):
            print("✗ Error: Department cannot be empty")
            return False
        
        if 'salary' in kwargs and not validate_salary(kwargs['salary']):
            print("✗ Error: Salary must be a positive number")
            return False
        
        # Build dynamic update query
        update_fields = []
        values = []
        
        if 'name' in kwargs:
            update_fields.append('name = ?')
            values.append(kwargs['name'].strip())
        
        if 'email' in kwargs:
            update_fields.append('email = ?')
            values.append(kwargs['email'].strip())
        
        if 'department' in kwargs:
            update_fields.append('department = ?')
            values.append(kwargs['department'].strip())
        
        if 'salary' in kwargs:
            update_fields.append('salary = ?')
            values.append(float(kwargs['salary']))
        
        if not update_fields:
            print("✗ No fields to update")
            return False
        
        # Execute update
        values.append(emp_id)
        query = f"UPDATE employees SET {', '.join(update_fields)} WHERE emp_id = ?"
        cursor.execute(query, values)
        conn.commit()
        
        print(f"✓ Employee {emp_id} updated successfully")
        return True
    except Error as e:
        print(f"✗ Database error while updating employee: {e}")
        return False
    finally:
        if conn:
            conn.close()

def delete_employee(emp_id):
    """Delete an employee from the database."""
    try:
        conn = create_connection()
        if conn is None:
            print("Error: Could not create database connection")
            return False
        
        cursor = conn.cursor()
        
        # Check if employee exists
        cursor.execute('SELECT name FROM employees WHERE emp_id = ?', (emp_id,))
        employee = cursor.fetchone()
        
        if not employee:
            print(f"✗ Employee with ID {emp_id} not found")
            return False
        
        # Delete the employee
        cursor.execute('DELETE FROM employees WHERE emp_id = ?', (emp_id,))
        conn.commit()
        
        print(f"✓ Employee {employee[0]} (ID: {emp_id}) deleted successfully")
        return True
    except Error as e:
        print(f"✗ Database error while deleting employee: {e}")
        return False
    finally:
        if conn:
            conn.close()

def get_employee_count():
    """Get total number of employees."""
    try:
        conn = create_connection()
        if conn is None:
            return 0
        
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) FROM employees')
        count = cursor.fetchone()[0]
        return count
    except Error as e:
        print(f"Error getting employee count: {e}")
        return 0
    finally:
        if conn:
            conn.close()
