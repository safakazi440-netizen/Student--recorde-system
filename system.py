# Student Record Management System - Module 02
import json
import os

FILE_NAME = "students.json"

def load_data():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        try:
            return json.load(file)
        except:
            return []

def save_data(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)
    print("Data saved!")

def add_student(students):
    roll = input("Roll No: ")
    name = input("Name: ")
    marks = float(input("Marks: "))
    student = {"roll": roll, "name": name, "marks": marks}
    students.append(student)
    save_data(students)
    print("Student added!")

def view_students(students):
    if not students:
        print("No student found!")
        return
    print("\n--- All Students ---")
    for s in students:
        print(f"{s['roll']} - {s['name']} - {s['marks']}")

def update_student(students):
    roll = input("Which Roll No to update? ")
    for s in students:
        if s["roll"] == roll:
            s["name"] = input("New Name: ")
            s["marks"] = float(input("New Marks: "))
            save_data(students)
            print("Updated!")
            return
    print("Student not found!")

def delete_student(students):
    roll = input("Which Roll No to delete? ")
    new_list = [s for s in students if s["roll"] != roll]
    if len(new_list) != len(students):
        save_data(new_list)
        print("Deleted!")
        return new_list
    else:
        print("Student not found!")
        return students

def main():
    students = load_data()
    while True:
        print("\n1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")
        try:
            choice = int(input("Enter your choice (1-5): "))
            if choice == 1:
                add_student(students)
            elif choice == 2:
                view_students(students)
            elif choice == 3:
                update_student(students)
            elif choice == 4:
                students = delete_student(students)
            elif choice == 5:
                print("Bye Bye!")
                break
            else:
                print("Wrong number! Enter 1 to 5")
        except ValueError:
            print("Please enter a number, not name!")
        except Exception as e:
            print(f"Something went wrong: {e}")

main()