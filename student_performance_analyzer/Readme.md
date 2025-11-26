# Student Performance Analyzer (Python)

A complete **Python-based Student Performance Analyzer** using:

- Python (Core Programming)
- CSV File Handling
- Lists & Dictionaries
- NumPy (Analysis)
- Matplotlib (Data Visualization)

This project performs **full CRUD operations**, **analysis**, and **graph plotting** for student performance based on their marks.

---

## Features

### 1. Add Student
- Accepts: ID, Name, 5 Subject Marks  
- Automatically calculates:
  - Total (out of 500)
  - Percentage (2 decimal places)
  - Grade (A–F)

### 2. View All Students
- Displays all records from CSV in a clean list format.

### 3. Search Student
- Search by **Student ID**
- Shows complete details if found.

### 4. Sort Students
- Sort based on **percentage (descending)**
- Uses Python’s `sort()` with lambda function.

### 5. Update Student
- Update:
  - Name  
  - 5 Subject Marks  
- Automatically recalculates total, percentage, and grade.

### 6. Delete Student
- Delete student record using ID.
- Safely rewrites CSV file.

### 7. Class Analysis (NumPy)
- Finds:
  - **Topper**
  - **Lowest Scorer**
  - **Class Average**

### 8. Plot Marks of a Student (Matplotlib)
- Bar chart of 5 subject marks.

### 9. Plot Total Marks (Pie Chart)
- Pie chart showing share of total marks.

---

## Tech Stack

- **Python 3+**
- **NumPy**
- **Matplotlib**
- **CSV File I/O**
- **Procedural + Functional Programming**
- **Data Visualization**

---

## Project Structure
Student_Performance_Analyzer/
├── main.py
├── data.csv
├── README.md

---

## How to Run

### Install required libraries:
- pip install numpy matplotlib

### Run the program:
- python main.py

---

## CSV format 
- id,name,m1,m2,m3,m4,m5,total,percentage,grade
- The program automatically appends, updates, and rewrites data in this format.

