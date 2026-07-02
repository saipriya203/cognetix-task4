import database
import os
from datetime import datetime

def clear_screen():
    """Clear the console screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    """Print application header."""
    print("\n" + "="*90)
    print(" "*20 + "EMPLOYEE MANAGEMENT SYSTEM")
    print("="*90 + "\n")

def display_menu():
    """Display main menu options."""
    print("\n" + "-"*90)
    print("MAIN MENU")
    print("-"*90)
    print("1. Add Employee")
    print("2. View All Employees")
    print("3. Search Employee (by ID)")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Exit")
    print("-"*90)

def input_employee_id():
    """Get valid employee ID from user."""
    while True:
        try:
            emp_id = int(input("\nEnter Employee ID: ").strip())
            if emp_id <= 0:
                print("✗ Employee ID must be a positive number")
                continue
            return emp_id
        except ValueError:
            print("✗ Invalid input. Please enter a valid number")

def input_name():
    """Get valid employee name from user."""
    while True:
        name = input("Enter Full Name: ").strip()
        if not name or not name.replace(" ", "").replace("-", "").isalpha():
            print("✗ Name cannot be empty and should contain only letters")
            continue
        return name

def input_email():
    """Get valid email from user."""
    while True:
        email = input("Enter Email: ").strip().lower()
        if not email:
            print("✗ Email cannot be empty")
            continue
        if not database.validate_email(email):
            print("✗ Invalid email format (must contain '@')")
            continue
        return email

def input_department():
    """Get valid department from user."""
    while True:
        dept = input("Enter Department: ").strip()
        if not dept:
            print("✗ Department cannot be empty")
            continue
        return dept

def input_salary():
    """Get valid salary from user."""
    while True:
        salary = input("Enter Monthly Salary ($): ").strip()
        if not database.validate_salary(salary):
            print("✗ Salary must be a positive number")
            continue
        return float(salary)

def add_employee_menu():
    """Menu for adding a new employee."""
    print("\n" + "-"*90)
    print("ADD NEW EMPLOYEE")
    print("-"*90)
    
    try:
        emp_id = input_employee_id()
        
        # Check for duplicate ID first
        if database.is_duplicate_id(emp_id):
            print(f"✗ Employee ID {emp_id} already exists. Please use a different ID.")
            return
        
        name = input_name()
        email = input_email()
        
        # Check for duplicate email during input
        while database.is_duplicate_email(email):
            print(f"✗ Email {email} already registered. Please use a different email.")
            email = input_email()
        
        department = input_department()
        salary = input_salary()
        
        database.add_employee(emp_id, name, email, department, salary)
    except KeyboardInterrupt:
        print("\n✗ Operation cancelled")
    except Exception as e:
        print(f"✗ Unexpected error: {e}")

def view_employees_menu():
    """Menu for viewing all employees."""
    print("\n" + "-"*90)
    print("VIEW ALL EMPLOYEES")
    print("-"*90)
    
    try:
        database.view_employees()
    except Exception as e:
        print(f"✗ Unexpected error: {e}")

def search_employee_menu():
    """Menu for searching employee."""
    print("\n" + "-"*90)
    print("SEARCH EMPLOYEE")
    print("-"*90)
    
    try:
        emp_id = input_employee_id()
        database.search_employee(emp_id)
    except KeyboardInterrupt:
        print("\n✗ Operation cancelled")
    except Exception as e:
        print(f"✗ Unexpected error: {e}")

def update_employee_menu():
    """Menu for updating employee information."""
    print("\n" + "-"*90)
    print("UPDATE EMPLOYEE")
    print("-"*90)
    
    try:
        emp_id = input_employee_id()
        
        # Check if employee exists
        import sqlite3
        conn = database.create_connection()
        if conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM employees WHERE emp_id = ?', (emp_id,))
            employee = cursor.fetchone()
            conn.close()
            
            if not employee:
                print(f"✗ Employee with ID {emp_id} not found")
                return
        
        # Display current information
        print("\n--- Current Employee Information ---")
        print(f"ID: {employee[0]}")
        print(f"Name: {employee[1]}")
        print(f"Email: {employee[2]}")
        print(f"Department: {employee[3]}")
        print(f"Salary: ${employee[4]:,.2f}")
        
        # Ask which fields to update
        print("\n--- Update Fields ---")
        update_data = {}
        
        update_name = input("Update Name? (y/n): ").strip().lower()
        if update_name == 'y':
            update_data['name'] = input_name()
        
        update_email = input("Update Email? (y/n): ").strip().lower()
        if update_email == 'y':
            email = input_email()
            # Check for duplicate email
            while database.is_duplicate_email(email) and email != employee[2]:
                print(f"✗ Email {email} already registered. Please use a different email.")
                email = input_email()
            update_data['email'] = email
        
        update_dept = input("Update Department? (y/n): ").strip().lower()
        if update_dept == 'y':
            update_data['department'] = input_department()
        
        update_salary = input("Update Salary? (y/n): ").strip().lower()
        if update_salary == 'y':
            update_data['salary'] = input_salary()
        
        if update_data:
            # Confirm update
            print("\n--- Confirm Changes ---")
            for field, value in update_data.items():
                if field == 'salary':
                    print(f"{field}: ${value:,.2f}")
                else:
                    print(f"{field}: {value}")
            
            confirm = input("\nConfirm update? (y/n): ").strip().lower()
            if confirm == 'y':
                database.update_employee(emp_id, **update_data)
            else:
                print("✗ Update cancelled")
        else:
            print("✗ No fields selected for update")
    except KeyboardInterrupt:
        print("\n✗ Operation cancelled")
    except Exception as e:
        print(f"✗ Unexpected error: {e}")

def delete_employee_menu():
    """Menu for deleting an employee."""
    print("\n" + "-"*90)
    print("DELETE EMPLOYEE")
    print("-"*90)
    
    try:
        emp_id = input_employee_id()
        
        # Show employee details before deletion
        import sqlite3
        conn = database.create_connection()
        if conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM employees WHERE emp_id = ?', (emp_id,))
            employee = cursor.fetchone()
            conn.close()
            
            if not employee:
                print(f"✗ Employee with ID {emp_id} not found")
                return
            
            # Display employee details
            print("\n--- Employee to be deleted ---")
            print(f"ID: {employee[0]}")
            print(f"Name: {employee[1]}")
            print(f"Email: {employee[2]}")
            print(f"Department: {employee[3]}")
            print(f"Salary: ${employee[4]:,.2f}")
            
            # Confirm deletion
            confirm = input("\nAre you sure you want to delete this employee? (y/n): ").strip().lower()
            if confirm == 'y':
                database.delete_employee(emp_id)
            else:
                print("✗ Deletion cancelled")
    except KeyboardInterrupt:
        print("\n✗ Operation cancelled")
    except Exception as e:
        print(f"✗ Unexpected error: {e}")

def show_statistics():
    """Show database statistics."""
    count = database.get_employee_count()
    print(f"\nTotal Employees in System: {count}")

def main():
    """Main application loop."""
    # Initialize database
    print("\nInitializing Employee Management System...")
    database.create_table()
    
    while True:
        clear_screen()
        print_header()
        show_statistics()
        display_menu()
        
        try:
            choice = input("Select an option (1-6): ").strip()
            
            if choice == '1':
                add_employee_menu()
            elif choice == '2':
                view_employees_menu()
            elif choice == '3':
                search_employee_menu()
            elif choice == '4':
                update_employee_menu()
            elif choice == '5':
                delete_employee_menu()
            elif choice == '6':
                print("\n" + "="*90)
                print(" "*25 + "Thank you for using Employee Management System")
                print(" "*30 + f"Goodbye! ({datetime.now().strftime('%Y-%m-%d %H:%M:%S')})")
                print("="*90 + "\n")
                break
            else:
                print("✗ Invalid option. Please select 1-6")
            
            input("\nPress Enter to continue...")
        except KeyboardInterrupt:
            print("\n\n✗ Application terminated by user")
            break
        except Exception as e:
            print(f"✗ Unexpected error: {e}")
            input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
