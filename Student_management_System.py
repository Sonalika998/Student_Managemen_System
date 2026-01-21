import os
FILENAME = "students.txt"
# ------------------ Utility Functions ------------------
def load_students():
    students = []
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as file:
            for line in file:
                roll, name, marks = line.strip().split(",")
                students.append({
                    "roll": roll,
                    "name": name,
                    "marks": marks
                })
    return students

def save_students(students):
    with open(FILENAME, "w") as file:
        for s in students:
            file.write(f"{s['roll']},{s['name']},{s['marks']}\n")

# ------------------ CRUD Operations ------------------
def add_student():
    students = load_students()
    roll = input("Enter Roll Number: ")

    for s in students:
        if s["roll"] == roll:
            print(" Roll number already exists!")
            return

    name = input("Enter Name: ")
    marks = input("Enter Marks: ")

    students.append({
        "roll": roll,
        "name": name,
        "marks": marks
    })

    save_students(students)
    print(" Student added successfully!")

def view_students():
    students = load_students()
    if not students:
        print(" No student records found.")
        return

    print("\nRoll\tName\tMarks")
    print("-" * 25)
    for s in students:
        print(f"{s['roll']}\t{s['name']}\t{s['marks']}")


def search_student():
    roll = input("Enter Roll Number to search: ")
    students = load_students()

    for s in students:
        if s["roll"] == roll:
            print("\n Student Found")
            print("Roll:", s["roll"])
            print("Name:", s["name"])
            print("Marks:", s["marks"])
            return

    print(" Student not found!")


def update_student():
    roll = input("Enter Roll Number to update: ")
    students = load_students()

    for s in students:
        if s["roll"] == roll:
            s["name"] = input("Enter New Name: ")
            s["marks"] = input("Enter New Marks: ")
            save_students(students)
            print(" Student updated successfully!")
            return

    print(" Student not found!")


def delete_student():
    roll = input("Enter Roll Number to delete: ")
    students = load_students()
    new_students = [s for s in students if s["roll"] != roll]

    if len(new_students) == len(students):
        print(" Student not found!")
    else:
        save_students(new_students)
        print("Student deleted successfully!")


# ------------------ Main Menu ------------------

def main():
    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Exiting program. Thank you!")
            break
        else:
            print("Invalid choice! Try again.")


main()
