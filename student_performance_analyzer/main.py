import csv
import numpy as np
import matplotlib.pyplot as plt

FILE = "data.csv"

def calculate_results(m1, m2, m3, m4, m5):
    total = m1 + m2 + m3 + m4 + m5
    percentage = round((total / 500) * 100, 2)

    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 45:
        grade = "D"
    elif percentage >= 30:
        grade = "E"
    else:
        grade = "F"

    return total, percentage, grade

#----add students----
def add_student():
    sid = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    
    m1 = int(input("Enter Subject 1 Marks: "))
    m2 = int(input("Enter Subject 2 Marks: "))
    m3 = int(input("Enter Subject 3 Marks: "))
    m4 = int(input("Enter Subject 4 Marks: "))
    m5 = int(input("Enter Subject 5 Marks: "))

    total, percentage, grade = calculate_results(m1, m2, m3, m4, m5)

    with open(FILE, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([sid, name, m1, m2, m3, m4, m5, total, percentage, grade])

    print("Student record added successfully!")

#----view students----
def view_students():
    print("\n--- All Students ---")

    with open(FILE, 'r') as f:
        reader = csv.reader(f)
        next(reader)  # skip header

        for row in reader:
            print(row)

#----search students----     
def search_student():
    sid = input("Enter ID to search: ")

    with open(FILE, 'r') as f:
        reader = csv.reader(f)
        next(reader)

        for row in reader:
            if row[0] == sid:
                print("\nStudent Found:")
                print(row)
                return
    
    print("Student Not Found!")

#----sort students----       
def sort_students():
    data = []

    with open(FILE, 'r') as f:
        reader = csv.reader(f)
        header = next(reader)

        for row in reader:
            data.append(row)

    data.sort(key=lambda x: float(x[7]), reverse=True)  # sort by total/percentage

    print("\n--- Students Sorted by Percentage ---")
    for row in data:
        print(row)

#----update----
def update_student():
    sid = input("Enter Student ID to update: ")
    rows = []
    found = False

    with open(FILE, 'r') as f:
        reader = csv.reader(f)
        header = next(reader)

        for row in reader:
            if row[0] == sid:
                found = True
                print("\nEnter new details for the student:")
                
                name = input("Enter new name: ")
                m1 = int(input("Enter new marks for subject 1: "))
                m2 = int(input("Enter new marks for subject 2: "))
                m3 = int(input("Enter new marks for subject 3: "))
                m4 = int(input("Enter new marks for subject 4: "))
                m5 = int(input("Enter new marks for subject 5: "))

                total, perc, grade = calculate_results(m1, m2, m3, m4, m5)

                # Updated row
                rows.append([sid, name, m1, m2, m3, m4, m5, total, perc, grade])
            else:
                rows.append(row)

    if not found:
        print("Student not found!")
        return

    # Rewrite full CSV
    with open(FILE, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["id","name","m1","m2","m3","m4","m5","total","percentage","grade"])
        writer.writerows(rows)

    print("Student updated successfully!")

#----delete----
def delete_student():
    sid = input("Enter Student ID to delete: ")
    rows = []
    found = False

    with open(FILE, 'r') as f:
        reader = csv.reader(f)
        header = next(reader)

        for row in reader:
            if row[0] == sid:
                found = True
                continue
            rows.append(row)

    if not found:
        print("Student not found!")
        return

    with open(FILE, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["id","name","m1","m2","m3","m4","m5","total","percentage","grade"])
        writer.writerows(rows)

    print("Student deleted successfully!")


#----analysis----
def class_analysis():
    percentages = []
    names = []

    with open(FILE, 'r') as f:
        reader = csv.reader(f)
        next(reader)

        for row in reader:
            names.append(row[1])
            percentages.append(float(row[8]))

    topper_index = np.argmax(percentages)
    lowest_index = np.argmin(percentages)
    avg = round(np.mean(percentages), 2)

    print("\nTopper:", names[topper_index], percentages[topper_index], "%")
    print("Lowest:", names[lowest_index], percentages[lowest_index], "%")
    print("Class Average:", avg, "%")

#----plotting marks----
def plot_marks():
    sid = input("Enter ID to plot marks: ")

    with open(FILE, 'r') as f:
        reader = csv.reader(f)
        next(reader)

        for row in reader:
            if row[0] == sid:
                marks = list(map(int, row[2:7]))  # m1 to m5
                subjects = ["Sub1", "Sub2", "Sub3", "Sub4", "Sub5"]

                plt.bar(subjects, marks)
                plt.title("Marks of " + row[1])
                plt.xlabel("Subjects")
                plt.ylabel("Marks")
                plt.show()
                return
    
    print("Student not found!")

#----comparing total marks----    
def plot_total_marks_pie():
    names = []
    totals = []

    with open(FILE, 'r') as f:
        reader = csv.reader(f)
        next(reader)

        for row in reader:
            names.append(row[1])           # name
            totals.append(float(row[7]))   # total marks

    plt.figure(figsize=(8,8))
    plt.pie(totals, labels=names, autopct="%0.1f%%", startangle=140)
    plt.title("Total Marks Distribution Among Students")
    plt.show()



def menu():
    while True:
        print("\n===== STUDENT PERFORMANCE ANALYZER =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Sort Students")
        print("5. Update Student")
        print("6. Delete Student")
        print("7. Class Analysis")
        print("8. Plot Marks")
        print("9. Plot Total Marks")
        print("10. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            sort_students()
        elif choice == "5":
            update_student()
        elif choice == "6":
            delete_student()        
        elif choice == "7":
            class_analysis()
        elif choice == "8":
            plot_marks()
        elif choice == "9":
            plot_total_marks_pie()    
        elif choice == "10":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

menu()



