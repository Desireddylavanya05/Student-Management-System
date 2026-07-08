from student_manager import (
    add_student,
    view_students,
    search_student,
    update_student,
    delete_student,
    total_students,
    show_topper,
    search_student_by_name
)


def menu():
    print("\n" + "=" * 40)
    print("    STUDENT MANAGEMENT SYSTEM")
    print("=" * 40)
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student by ID")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Total Students")
    print("7. Show Topper")
    print("8. Search Student by Name")
    print("9. Exit")

while True:
    menu()

    choice = input("\nEnter your choice (1-9): ")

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
        total_students()

    elif choice == "7":
        show_topper()

    elif choice == "8":
        search_student_by_name()

    elif choice == "9":
        print("\nThank you for using Student Management System!")
        break

    else:
        print("Invalid Choice! Please try again.")