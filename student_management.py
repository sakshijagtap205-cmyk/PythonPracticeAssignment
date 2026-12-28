import json
import os

FILE_NAME = "students.json"

def load_students():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return {}

def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)

def add_student(students):
    roll = input("Enter Roll Number: ")
    name = input("Enter Student Name: ")
    marks = float(input("Enter Marks: "))

    students[roll] = {
        "name": name,
        "marks": marks
    }

    save_students(students)
    print("Student Added Successfully!")

def view_students(students):
    if not students:
        print("No student records found.")
        return

    for roll, details in students.items():
        print(f"\nRoll No: {roll}")
        print(f"Name: {details['name']}")
        print(f"Marks: {details['marks']}")

def search_student(students):
    roll = input("Enter Roll Number: ")
    if roll in students:
        print(students[roll])
    else:
        print("Student Not Found!")

def main():
    students = load_students()

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Exit")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            print("Thank You!")
            break
        else:
            print("Invalid Choice!")

if __name__ == "__main__":
    main()