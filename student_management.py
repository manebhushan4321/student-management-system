menu = [
    "1. Add Student",
    "2. View Students",
    "3. Search Student",
    "4. Delete Student",
    "5. Exit"
]

students = [
    {"id": 101, "name": "Bhushan", "marks": 85},
    {"id": 102, "name": "Vivek", "marks": 75},
    {"id": 103, "name": "Sarthak", "marks": 72},
    {"id": 104, "name": "Yogesh", "marks": 82},
    {"id": 105, "name": "Sanket", "marks": 68}
]

while True:
    print("\n===== Student Management System =====")

    for item in menu:
        print(item)

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\nAdd Student")

        student_id = int(input("Enter ID: "))
        student_name = input("Enter Name: ")
        student_marks = int(input("Enter Marks: "))

        new_student = {
            "id": student_id,
            "name": student_name,
            "marks": student_marks
        }

        students.append(new_student)
        print("Student Added Successfully!")

    elif choice == "2":
        print("\nStudent List")

        if len(students) == 0:
            print("No students found.")
        else:
            for student in students:
                print(student)

    elif choice == "3":
        print("\nSearch Student")

        search_id = int(input("Enter Student ID: "))
        found = False

        for student in students:
            if student["id"] == search_id:
                print(student)
                found = True
                break

        if not found:
            print("Student Not Found")

    elif choice == "4":
        print("\nDelete Student")

        delete_id = int(input("Enter Student ID to Delete: "))
        found = False

        for student in students:
            if student["id"] == delete_id:
                students.remove(student)
                found = True
                print("Student Deleted Successfully!")
                break

        if not found:
            print("Student Not Found")

    elif choice == "5":
        print("Exiting Program...")
        break

    else:
        print("Invalid Choice. Try Again.") 
