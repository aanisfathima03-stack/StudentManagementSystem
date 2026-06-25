students = []

while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter Name: ")
        roll = input("Enter Roll No: ")
        students.append({"Name": name, "Roll": roll})
        print("Student Added Successfully!")

    elif choice == "2":
        if len(students) == 0:
            print("No Students Found")
        else:
            for s in students:
                print(s)

    elif choice == "3":
        search = input("Enter Name to Search: ")
        found = False
        for s in students:
            if s["Name"].lower() == search.lower():
                print(s)
                found = True
        if not found:
            print("Student Not Found")

    elif choice == "4":
        delete = input("Enter Name to Delete: ")
        students = [s for s in students if s["Name"].lower() != delete.lower()]
        print("Student Deleted")

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")