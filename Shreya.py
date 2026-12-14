students = []

def add():
    print("\n--- Add New Student ---")

    name = input("Enter Student Name: ")
    address = input("Enter Address: ")
    student_class = input("Enter Class: ")
    contact = input("Enter Contact Number: ")

    student = {
        "name": name,
        "address": address,
        "class": student_class,
        "contact": contact
    }

    students.append(student)
    print("Student added successfully!")


def update():
    print("\n--- Update Student ---")
    contact = input("Enter Contact Number: ")

    for s in students:
        if s["contact"] == contact:
            s["name"] = input("Enter New Name: ")
            s["address"] = input("Enter New Address: ")
            s["class"] = input("Enter New Class: ")
            s["contact"] = input("Enter New Contact Number: ")

            print("Student updated successfully!")
            return

    print("Student not found!")


def view():
    def view():
      print("\n--- Student Details ---")

    if len(students) == 0:
        print("No student records found!")
    else:
        print(f"{'Name':<20}{'Address':<15}{'Class':<15}{'Contact':<15}")
        print("-" * 65)

        for s in students:
            print(f"{s['name']:<20}{s['address']:<15}{s['class']:<15}{s['contact']:<15}")


def delete():
    print("\n--- Delete Student ---")
    contact = input("Enter Contact Number: ")

    for s in students:
        if s["contact"] == contact:
            students.remove(s)
            print("Student deleted successfully!")
            return

    print("Student not found!")


def menu():
    while True:
        print("\n===== WELCOME TO Student Management System =====")
        print("1. Add New Student")
        print("2. Update Student")
        print("3. View Students")
        print("4. Delete Student")
        print("5. Exit")

        ch = input("Enter your choice (1 to 5): ")

        if ch == "1":
            add()

        elif ch == "2":
            update()

        elif ch == "3":
            view()

        elif ch == "4":
            delete()

        elif ch == "5":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Please enter a valid choice!")


menu()
