# 🎓 Student Performance Analytics System

A menu-driven Python application for managing and analyzing student academic performance. The system stores student records, performs statistical analysis using NumPy, generates random student datasets, and saves records using file handling. It demonstrates Object-Oriented Programming (OOP), exception handling, and numerical computing.

---

## 📖 Project Overview

The Student Performance Analytics System helps users maintain student records and analyze academic performance efficiently. It supports adding, searching, displaying, and analyzing marks while providing statistical insights such as average, median, standard deviation, topper identification, and pass/fail classification.

---

## ✨ Features

- ➕ Add new student records
- 👀 View all student details
- 🔍 Search student by Roll Number
- 📊 Analyze marks using NumPy
  - Total Marks
  - Average Marks
  - Median
  - Standard Deviation
  - Minimum Marks
  - Maximum Marks
- 🎯 Apply grace marks to all students
- 🔢 Perform matrix operations
  - Matrix Transpose
  - Subject-wise Total Marks
- 🎲 Generate random student data
- ✅ Display Pass and Fail students
- 🏆 Find topper(s)
- 💾 Save and load records using text files
- ⚠️ Exception handling for invalid inputs

---

## 🛠️ Technologies Used

- Python 3
- NumPy
- Object-Oriented Programming (OOP)
- File Handling
- Exception Handling

---

## 📂 Files

StudentPerformanceAnalytics/

│── Student_Management.py

│── Employee_payroll.py

│── README.md & README2.md

---

## 📈 Statistical Analysis

The application calculates:

- Total Marks
- Average Marks
- Median
- Standard Deviation
- Maximum Marks
- Minimum Marks
- Subject-wise Total
- Pass/Fail Status
- Topper Identification

---

## 📚 Concepts Covered

- Python Classes & Objects
- Constructors
- Lists
- Loops
- Conditional Statements
- Functions
- NumPy Arrays
- Matrix Operations
- Random Data Generation
- File Handling
- Exception Handling

---

## ▶️ How to Run

1. Install Python 3.x
2. Install NumPy

```bash
pip install numpy





# 💼 README.md — Employee Payroll & Workforce Analytics System

````markdown
# 💼 Employee Payroll & Workforce Analytics System

A menu-driven Python application for managing employee information, performing payroll analysis, and generating workforce statistics. The system stores employee records, analyzes salary data using NumPy, supports random employee generation, and demonstrates Object-Oriented Programming, file handling, and exception handling.

---

## 📖 Project Overview

The Employee Payroll & Workforce Analytics System enables users to efficiently manage employee details, perform payroll-related calculations, analyze salary statistics, and organize employee records. The project demonstrates practical implementation of Python programming concepts and numerical data analysis.

---

## ✨ Features

- ➕ Add employee records
- 👀 View employee details
- 🔍 Search employee by Employee ID
- 📊 Salary analysis using NumPy
  - Mean Salary
  - Median Salary
  - Standard Deviation
  - Highest Salary
  - Lowest Salary
- 💰 Apply salary increment
- 🔢 Salary matrix operations
  - Matrix Creation
  - Matrix Transpose
  - Total Payroll Calculation
- 🎲 Generate random employee records
- 🔍 Filter employees by minimum salary
- 💾 Save and load employee records
- ⚠️ Exception handling for invalid input

---

## 🛠️ Technologies Used

- Python 3
- NumPy
- Object-Oriented Programming (OOP)
- File Handling
- Exception Handling

---

## 📂 Files

EmployeePayrollSystem/

│── main.py

│── employees.txt

│── README.md

---

## 📊 Payroll Analytics

The application provides:

- Mean Salary
- Median Salary
- Standard Deviation
- Highest Salary
- Lowest Salary
- Salary Matrix
- Total Payroll
- Salary Increment Analysis
- Employee Salary Filtering

---

## 📚 Concepts Covered

- Python Classes & Objects
- Constructors
- Lists
- NumPy Arrays
- Matrix Operations
- File Handling
- Random Data Generation
- Exception Handling
- Functions
- Loops
- Conditional Statements

---

## ▶️ How to Run

1. Install Python 3.x
2. Install NumPy

```bash
pip install numpy


# 📸 Sample Output

## 🎓 Student Performance Analytics System

```text
**************** STUDENT PERFORMANCE ANALYTICS SYSTEM ****************

================ MENU ================
1. ADD STUDENT
2. VIEW STUDENTS
3. SEARCH STUDENT
4. ANALYZE MARKS
5. APPLY GRACE MARKS
6. MATRIX OPERATIONS
7. GENERATE RANDOM DATA
8. PASS FAIL LIST
9. TOPPERS
10. SAVE RECORDS
11. EXIT

ENTER YOUR CHOICE : 1

ENTER ROLL NO : 101
ENTER NAME : Yogesh
ENTER MARKS OF SUBJECT 1 : 85
ENTER MARKS OF SUBJECT 2 : 90
ENTER MARKS OF SUBJECT 3 : 78
ENTER MARKS OF SUBJECT 4 : 88
ENTER MARKS OF SUBJECT 5 : 91

STUDENT ADDED SUCCESSFULLY
```

### 📊 Marks Analysis

```text
TOTAL MARKS

[432 389 465]

AVERAGE

[86.4 77.8 93.0]

MEDIAN

[88.0 78.0 94.0]

STANDARD DEVIATION

[4.88 8.12 3.16]

MINIMUM

[78 65 89]

MAXIMUM

[91 90 98]
```

### 🏆 Topper

```text
TOPPER

ROLL NO : 103
NAME : Riya
MARKS : [94, 95, 89, 98, 89]

TOTAL : 465
```

### ✅ Pass / Fail List

```text
PASS STUDENTS

Yogesh    86.4
Rahul     77.8
Riya      93.0

FAIL STUDENTS

None
```

---

## 💼 Employee Payroll & Workforce Analytics System

```text
**************** PAYROLL MANAGEMENT SYSTEM ****************

================ MENU ================
1. ADD EMPLOYEE
2. VIEW EMPLOYEES
3. SEARCH EMPLOYEE
4. SALARY ANALYSIS
5. APPLY INCREMENT
6. DEPARTMENT MATRIX
7. GENERATE RANDOM EMPLOYEES
8. FILTER EMPLOYEES
9. SAVE RECORDS
10. EXIT

ENTER YOUR CHOICE : 1

ENTER EMPLOYEE ID : 1001
ENTER EMPLOYEE NAME : Yogesh
ENTER DEPARTMENT : IT
ENTER SALARY : 55000

EMPLOYEE ADDED SUCCESSFULLY
```

### 📊 Salary Analysis

```text
SALARY LIST

[55000. 42000. 67000. 51000.]

MEAN : 53750.0
MEDIAN : 53000.0
STANDARD DEVIATION : 9051.24
HIGHEST : 67000.0
LOWEST : 42000.0
```

### 💰 Salary Increment

```text
ENTER INCREMENT AMOUNT : 5000

UPDATED SALARIES

[60000. 47000. 72000. 56000.]
```

### 📈 Department Matrix

```text
SALARY MATRIX

[[55000.]
 [42000.]
 [67000.]
 [51000.]]

TRANSPOSE MATRIX

[[55000. 42000. 67000. 51000.]]

TOTAL SALARY

215000.0
```

### 🔍 Employee Filter

```text
ENTER MINIMUM SALARY : 50000

EMPLOYEES HAVING SALARY >= 50000

EMPLOYEE ID : 1001
NAME : Yogesh
DEPARTMENT : IT
SALARY : 55000.0

EMPLOYEE ID : 1003
NAME : Rahul
DEPARTMENT : HR
SALARY : 67000.0
```
