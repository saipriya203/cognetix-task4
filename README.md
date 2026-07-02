# Employee Management System

A comprehensive Python-based Employee Management System with full CRUD operations and database integration. This application is designed for managing employee records with a menu-driven console interface.

## Overview

This is an internship project that demonstrates:
- **Database Integration**: SQLite for data persistence
- **CRUD Operations**: Create, Read, Update, Delete functionality
- **Input Validation**: Comprehensive validation for all user inputs
- **Error Handling**: Try-except blocks for robust error management
- **Modular Code**: Well-organized functions for maintainability
- **Console UI**: User-friendly menu-driven interface

## Features

### 1. Add Employee
- Enter employee details (ID, Name, Email, Department, Salary)
- **Validations**:
  - Unique Employee ID (prevents duplicates)
  - Unique Email (prevents duplicates)
  - Valid email format (must contain "@")
  - Non-empty name and department
  - Positive numeric salary

### 2. View All Employees
- Display all employees in formatted table
- Shows: ID, Name, Email, Department, Salary
- Displays total employee count

### 3. Search Employee
- Search by Employee ID
- Displays complete employee record if found
- Shows "Not Found" message if no match

### 4. Update Employee
- Update specific fields: Name, Email, Department, Salary
- Update only changed fields (partial update)
- Confirmation before applying changes
- All validations apply to updated fields

### 5. Delete Employee
- Delete employee record by ID
- Confirmation required before deletion
- Shows employee details before deletion
- Displays success message after deletion

## Project Structure

```
employee_management/
│
├── app.py                 # Main application with menu-driven UI
├── database.py            # Database setup and CRUD functions
├── employees.db           # SQLite database (auto-created)
└── README.md             # Project documentation
```

## Database Schema

### Table: employees

| Field      | Type              | Description                    |
|-----------|-------------------|--------------------------------|
| emp_id    | INTEGER PRIMARY KEY | Unique employee identifier   |
| name      | TEXT NOT NULL     | Employee's full name          |
| email     | TEXT UNIQUE NOT NULL | Unique email address       |
| department| TEXT NOT NULL     | Employee's department         |
| salary    | REAL NOT NULL     | Monthly salary                |

## Technical Requirements

### System Requirements
- **Python**: 3.9 or higher
- **Database**: SQLite (included with Python)
- **OS**: Windows, macOS, or Linux

### Dependencies
- `sqlite3` (built-in with Python)
- `re` (built-in for email validation)
- Standard library modules

No external packages required!

## Installation & Setup

### Step 1: Clone or Extract the Project
```bash
cd employee_management
```

### Step 2: Verify Python Installation
```bash
python --version
```
Should show Python 3.9 or higher.

### Step 3: Run the Application
```bash
python app.py
```

The application will:
1. Automatically create `employees.db` if it doesn't exist
2. Initialize the `employees` table with proper constraints
3. Display the main menu

## Usage Guide

### Running the Application
```bash
python app.py
```

### Main Menu Options
```
==============================================================================================
EMPLOYEE MANAGEMENT SYSTEM
==============================================================================================

Total Employees in System: X

-----------------------------------------------------------------------------------------------
MAIN MENU
-----------------------------------------------------------------------------------------------
1. Add Employee
2. View All Employees
3. Search Employee (by ID)
4. Update Employee
5. Delete Employee
6. Exit
-----------------------------------------------------------------------------------------------
```

### Example Operations

#### Adding an Employee
```
Select an option (1-6): 1

-----------------------------------------------------------------------------------------------
ADD NEW EMPLOYEE
-----------------------------------------------------------------------------------------------
Enter Employee ID: 101
Enter Full Name: John Doe
Enter Email: john.doe@company.com
Enter Department: IT
Enter Monthly Salary ($): 50000

✓ Employee John Doe added successfully (ID: 101)
```

#### Viewing All Employees
```
Select an option (1-6): 2

==========================================================================================
ID       Name                 Email                    Department      Salary    
==========================================================================================
101      John Doe             john.doe@company.com     IT              $50,000.00
102      Jane Smith           jane.smith@company.com   HR              $45,000.00
==========================================================================================
Total employees: 2
```

#### Searching for an Employee
```
Select an option (1-6): 3

Enter Employee ID: 101

==========================================================================================
ID       Name                 Email                    Department      Salary    
==========================================================================================
101      John Doe             john.doe@company.com     IT              $50,000.00
==========================================================================================
```

#### Updating an Employee
```
Select an option (1-6): 4

Enter Employee ID: 101

--- Current Employee Information ---
ID: 101
Name: John Doe
Email: john.doe@company.com
Department: IT
Salary: $50,000.00

--- Update Fields ---
Update Name? (y/n): n
Update Email? (y/n): y
Enter Email: john.doe.new@company.com
Update Department? (y/n): y
Enter Department: Senior IT
Update Salary? (y/n): n

--- Confirm Changes ---
email: john.doe.new@company.com
department: Senior IT

Confirm update? (y/n): y
✓ Employee 101 updated successfully
```

#### Deleting an Employee
```
Select an option (1-6): 5

Enter Employee ID: 101

--- Employee to be deleted ---
ID: 101
Name: John Doe
Email: john.doe@company.com
Department: IT
Salary: $50,000.00

Are you sure you want to delete this employee? (y/n): y
✓ Employee John Doe (ID: 101) deleted successfully
```

## Input Validation

### Employee ID
- Must be a positive integer
- Must be unique (no duplicates)
- Cannot be empty

### Name
- Cannot be empty
- Can contain letters and spaces only
- Whitespace is automatically trimmed

### Email
- Cannot be empty
- Must contain "@" symbol (basic validation)
- Must be unique (no duplicates)
- Automatically converted to lowercase

### Department
- Cannot be empty
- Whitespace is automatically trimmed

### Salary
- Must be a positive number (integer or decimal)
- Automatically converted to float
- Displayed with 2 decimal places

## Error Handling

The application handles the following errors gracefully:

### Database Errors
```python
try:
    # Database operation
except Error as e:
    print(f"✗ Database error: {e}")
```

### Input Validation Errors
- Duplicate ID: "✗ Error: Employee ID already exists"
- Duplicate Email: "✗ Error: Email already registered"
- Invalid Email: "✗ Error: Invalid email format (must contain '@')"
- Invalid Salary: "✗ Salary must be a positive number"
- Empty Fields: "✗ [Field] cannot be empty"

### Connection Errors
- Database connection failures are caught and reported
- User is notified if database operations fail

## Code Structure

### database.py Functions

#### Database Setup
- `create_connection()`: Establishes SQLite connection
- `create_table()`: Creates employees table with constraints

#### CRUD Operations
- `add_employee()`: INSERT new employee record
- `view_employees()`: SELECT all employees
- `search_employee()`: SELECT by employee ID
- `update_employee()`: UPDATE specific fields
- `delete_employee()`: DELETE employee record

#### Validation Functions
- `validate_email()`: Check email format
- `validate_salary()`: Check salary is numeric and positive
- `is_duplicate_id()`: Check if ID exists
- `is_duplicate_email()`: Check if email exists

#### Utility Functions
- `get_employee_count()`: Get total employees in database

### app.py Functions

#### Menu Functions
- `main()`: Main application loop
- `display_menu()`: Show main menu options
- `print_header()`: Display application header

#### Operation Menus
- `add_employee_menu()`: Handle add employee workflow
- `view_employees_menu()`: Handle view employees workflow
- `search_employee_menu()`: Handle search workflow
- `update_employee_menu()`: Handle update workflow
- `delete_employee_menu()`: Handle delete workflow

#### Input Functions
- `input_employee_id()`: Get valid employee ID
- `input_name()`: Get valid name
- `input_email()`: Get valid email
- `input_department()`: Get valid department
- `input_salary()`: Get valid salary

## Testing Checklist

✓ Test adding multiple employees
✓ Test duplicate ID prevention
✓ Test duplicate email prevention
✓ Test invalid email format rejection
✓ Test viewing all employees
✓ Test searching for existing employee
✓ Test searching for non-existent employee
✓ Test updating employee name only
✓ Test updating multiple fields
✓ Test updating with invalid data
✓ Test deleting existing employee
✓ Test delete confirmation
✓ Test data persistence across sessions
✓ Test empty database view
✓ Test salary formatting with decimals

## Database Viewing (Optional)

### Using SQLite DB Browser
1. Download SQLite DB Browser: https://sqlitebrowser.org/
2. Open `employees.db`
3. Navigate to "Browse Data" tab
4. Select "employees" table

### Using Command Line
```bash
sqlite3 employees.db
sqlite> SELECT * FROM employees;
sqlite> .quit
```

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'database'"
**Solution**: Ensure `database.py` is in the same directory as `app.py`

### Issue: "OperationalError: table employees already exists"
**Solution**: This is normal. The application creates the table if it doesn't exist.

### Issue: "IntegrityError: UNIQUE constraint failed"
**Solution**: This employee ID or email already exists. Try different values.

### Issue: "Unable to open database file"
**Solution**: 
- Check write permissions in the project folder
- Try running from the project directory
- Ensure `employees.db` is not corrupted

## Performance Notes

- SQLite is fast for small to medium datasets (< 100,000 records)
- All queries use parameterized statements to prevent SQL injection
- Indexes are not needed for this small-scale application
- Database is stored locally, no network latency

## Security Features

1. **SQL Injection Prevention**: Uses parameterized queries (`?` placeholders)
2. **Input Validation**: All inputs are validated before database operations
3. **Constraint Enforcement**: Database constraints (UNIQUE, PRIMARY KEY) prevent invalid data
4. **Error Messages**: Generic error messages for database issues (no sensitive info leaked)

## Future Enhancements

Possible improvements for future versions:
- [ ] Add employee role/designation field
- [ ] Add employee joining date
- [ ] Export data to CSV/Excel
- [ ] Import data from CSV
- [ ] Generate salary reports
- [ ] Add employee performance ratings
- [ ] Implement user authentication
- [ ] Add backup/restore functionality
- [ ] Migrate to MySQL for multi-user access
- [ ] Web-based interface with Flask/Django

## License

This is an internship project created for educational purposes.

## Support

For issues or questions:
1. Check the Troubleshooting section
2. Review the error messages displayed
3. Ensure all files are in the correct directory
4. Verify Python version is 3.9 or higher

## Author

Created as an internship project for demonstrating:
- Python programming skills
- Database management concepts
- CRUD operations
- Software development best practices
- Error handling and validation

---

**Last Updated**: 2026-07-02
**Version**: 1.0.0
**Status**: Production Ready
