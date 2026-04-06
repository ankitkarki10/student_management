# Add Student
# ✅ View Students
# ✅ Search Student by ID
# ✅ Update Student
# ✅ Delete Student
# ✅ Menu Driven Program

students = []

def add_student():
    name = input("Enter student name: ")
    age = input("Enter student age: ")
    id= input("Enter student ID: ")
    student = {"name": name, "age": age, "id": id}
    students.append(student)
    print("Student added successfully!")

def view_students():
    if not students:
        print("No students found.")
    else:
        for student in students:
            print(f"ID: {student['id']}, Name: {student['name']}, Age: {student['age']}")

def search_student():
    id = input("Enter student ID to search: ")
    for student in students:
        if students:
            print(f"ID: {students[0]['id']}, Name: {students[0]['name']}, Age: {students[0]['age']}")
            return
    else:
        print("Student not found.")

def update_student():
    id = input("Enter student ID to update: ")
    for student in students:
        if student['id'] == id:
            name = input("Enter new name: ")
            age = input("Enter new age: ")
            student['name'] = name
            student['age'] = age
            print("Student updated successfully!")
            return
    else:
        print("Student not found.")

def delete_student():
    id = input("Enter student ID to delete: ")
    for student in students:
        if student['id'] == id:
            students.remove(student)
            print("Student deleted successfully!")
            return
    else:
        print("Student not found.")


def menu():
    while True:
        print("\nMenu:")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student by ID")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ")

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
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    menu()  
