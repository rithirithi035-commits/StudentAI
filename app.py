import csv
import os

FILE_NAME = 'students.csv'
FIELDS = ['ID', 'Name', 'Age', 'Grade']

def initialize_csv():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(FIELDS)

def add_student():
    print("\n--- Add Student ---")
    student_id = input("Enter Student ID: ")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    grade = input("Enter Grade: ")
    
    with open(FILE_NAME, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([student_id, name, age, grade])
    print(f"Student {name} added successfully!")

def view_students():
    print("\n--- All Students ---")
    with open(FILE_NAME, mode='r', newline='') as file:
        reader = csv.reader(file)
        for row in reader:
            print(" | ".join(row))

def search_student():
    print("\n--- Search Student ---")
    search_id = input("Enter Student ID to search: ")
    found = False
    with open(FILE_NAME, mode='r', newline='') as file:
        reader = csv.reader(file)
        for row in reader:
            if row and row[0] == search_id:
                print("Student Found:")
                print(" | ".join(row))
                found = True
                break
    if not found:
        print("Student not found.")

def update_student():
    print("\n--- Update Student ---")
    update_id = input("Enter Student ID to update: ")
    students = []
    updated = False
    
    with open(FILE_NAME, mode='r', newline='') as file:
        reader = csv.reader(file)
        students = list(reader)
        
    for i, row in enumerate(students):
        if row and row[0] == update_id:
            print("Current Details:", " | ".join(row))
            name = input("Enter New Name: ")
            age = input("Enter New Age: ")
            grade = input("Enter New Grade: ")
            students[i] = [update_id, name, age, grade]
            updated = True
            break
            
    if updated:
        with open(FILE_NAME, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(students)
        print("Student updated successfully!")
    else:
        print("Student not found.")

def delete_student():
    print("\n--- Delete Student ---")
    delete_id = input("Enter Student ID to delete: ")
    students = []
    deleted = False
    
    with open(FILE_NAME, mode='r', newline='') as file:
        reader = csv.reader(file)
        students = list(reader)
        
    new_students = [row for row in students if not row or row[0] != delete_id]
    
    if len(new_students) < len(students):
        deleted = True
        
    if deleted:
        with open(FILE_NAME, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(new_students)
        print("Student deleted successfully!")
    else:
        print("Student not found.")

def main_menu():
    initialize_csv()
    while True:
        print("\n=== Student Management System ===")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ")
        
        if choice == '1':
            add_student()
        elif choice == '2':
            view_students()
        elif choice == '3':
            search_student()
        elif choice == '4':
            update_student()
        elif choice == '5':
            delete_student()
        elif choice == '6':
            print("Exiting application. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main_menu()
