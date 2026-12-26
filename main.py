import json
import os

FILE_NAME = "students.json"

# --- Data Load / Save ---
def load_students():
    try:
        if not os.path.exists(FILE_NAME):
            return []
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading file: {e}")
        return []

def save_students(students):
    try:
        with open(FILE_NAME, "w") as f:
            json.dump(students, f, indent=4)
        print("Data saved successfully!")
    except Exception as e:
        print(f"Error saving file: {e}")

# --- CRUD Functions ---
def add_student(students):
    try:
        roll = int(input("Enter Roll No: "))
        name = input("Enter Name: ")
        marks = float(input("Enter Marks: "))
        students.append({"roll": roll, "name": name, "marks": marks})
        save_students(students)
        print("Student Added!")
    except ValueError:
        print("Wrong input! Enter a number.")
    except Exception as e:
        print(f"Error: {e}")

def view_students(students):
    if not students:
        print("No students found!")
        return
    print("\n--- Student List ---")
    for s in students:
        print(f"Roll: {s['roll']} | Name: {s['name']} | Marks: {s['marks']}")

def update_student(students):
    try:
        roll = int(input("Enter Roll No to update: "))
        for s in students:
            if s['roll'] == roll:
                s['name'] = input("New Name: ")
                s['marks'] = float(input("New Marks: "))
                save_students(students)
                print("Updated!")
                return
        print("Student not found!")
    except ValueError:
        print("Enter a number!")

def delete_student(students):
    try:
        roll = int(input("Enter Roll No to delete: "))
        for s in students:
            if s['roll'] == roll:
                students.remove(s)
                save_students(students)
                print("Deleted!")
                return
        print("Student not found!")
    except ValueError:
        print("Enter a number!")

# --- Main Menu ---
def main():
    students = load_students()
    while True:
        print("\n1. Add  2. View  3. Update  4. Delete  5. Exit")
        try:
            choice = int(input("Choose: "))
            if choice == 1:
                add_student(students)
            elif choice == 2:
                view_students(students)
            elif choice == 3:
                update_student(students)
            elif choice == 4:
                delete_student(students)
            elif choice == 5:
                print("Bye!")
                break
            else:
                print("Choose 1-5!")
        except ValueError:
            print("Enter a number!")

if __name__ == "__main__":
    main()
